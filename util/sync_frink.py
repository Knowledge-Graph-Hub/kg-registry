#!/usr/bin/env python3
"""
Sync script for FRINK OKN knowledge graphs.

This script fetches the FRINK OKN registry manifest and creates or updates
KG-Registry resource pages for registered graphs. Existing pages are merged
conservatively so manually curated metadata and graph product inventories are
preserved while FRINK-managed discovery metadata stays current.
"""

from __future__ import annotations

import argparse
import copy
import logging
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

import frontmatter  # type: ignore
import yaml

try:
    from util.source_associations import make_original_source_associations
except ModuleNotFoundError:
    from source_associations import make_original_source_associations


logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)


# Some FRINK shortnames map onto an existing KG-Registry id that differs from the
# raw shortname -- e.g. a duplicate that has been merged into a canonical entry.
# Mapping them here makes the sync update the canonical page instead of recreating
# the duplicate resource directory on the next run.
SHORTNAME_ALIASES = {
    "ufokn": "uf-okn",
    # BiomarkerKB KG (FRINK shortname "biomarkerkg") has been merged into the
    # BiomarkerKB resource ("biomarker") to avoid confusion between the
    # knowledgebase and its knowledge-graph representation. Syncing updates the
    # "biomarker" page (e.g. its SPARQL/TPF endpoint URLs) instead of recreating
    # a separate "biomarkerkg" resource directory.
    "biomarkerkg": "biomarker",
}


# Graph pages on the OKN registry, named by FRINK shortname (not by
# documentation-path). Used as the homepage only when neither FRINK nor the
# page gives one.
OKN_REGISTRY_KG_PAGE = "https://registry.okn.us/registry/kgs/{shortname}/"
# The fallback this script used before, named by documentation-path;
# frink.renci.org now redirects to the OKN registry's front page. A page
# holding it has no curated homepage.
LEGACY_FRINK_KG_PAGE = "https://frink.renci.org/registry/kgs/{path}/"


class FRINKSync:
    """Synchronize FRINK OKN registry entries with KG-Registry.

    Synced fields use a three-way merge against the values FRINK gave at the
    last sync (``cache/frink_sync_state.yml``): a field takes the FRINK value
    only when FRINK changed it since then, so local corrections survive. A
    field changed on both sides keeps the local value and is reported in
    ``self.conflicts``.
    """

    # Page fields that FRINK supplies.
    SYNCED_FIELDS = ("name", "description", "homepage_url", "activity_status", "category", "layout")
    # The same rule applied to each synced product (the SPARQL and TPF endpoints).
    SYNCED_PRODUCT_FIELDS = ("name", "description", "category", "product_url")
    STATE_VERSION = 1

    def __init__(
        self,
        registry_root: Optional[str] = None,
        cache_ttl_hours: int = 24,
        state_path: Optional[str] = None,
    ):
        script_dir = Path(__file__).resolve().parent
        self.registry_root = (
            Path(registry_root)
            if registry_root is not None
            else script_dir.parent / "resource"
        )
        self.frink_registry_url = (
            "https://raw.githubusercontent.com/frink-okn/okn-registry/main/"
            "docs/registry/kgs.yaml"
        )
        self.cache_ttl_hours = cache_ttl_hours
        self.cache_dir = script_dir.parent / "cache"
        self.cache_file = self.cache_dir / "frink_registry_cache.yaml"
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.existing_resources = self._load_existing_resources()

        # What FRINK said for each graph at the last sync. Comparing it with
        # the incoming record tells us which side changed a field.
        self.state_path = (
            Path(state_path)
            if state_path is not None
            else script_dir.parent / "cache" / "frink_sync_state.yml"
        )
        self.state = self._load_state()
        self.conflicts: List[Dict[str, Any]] = []

    def _load_state(self) -> Dict[str, Any]:
        """Load the last-synced FRINK values, or an empty state."""
        if not self.state_path.exists():
            return {"version": self.STATE_VERSION, "kgs": {}}
        try:
            data = yaml.safe_load(self.state_path.read_text(encoding="utf-8")) or {}
        except Exception as exc:
            logger.warning("Failed to load sync state from %s: %s", self.state_path, exc)
            data = {}
        data.setdefault("version", self.STATE_VERSION)
        data["kgs"] = data.get("kgs") or {}
        return data

    def save_state(self) -> None:
        """Write the last-synced FRINK values."""
        self.state_path.parent.mkdir(parents=True, exist_ok=True)
        kgs = {key: self.state["kgs"][key] for key in sorted(self.state["kgs"])}
        self.state_path.write_text(
            yaml.safe_dump(
                {"version": self.STATE_VERSION, "kgs": kgs},
                default_flow_style=False,
                sort_keys=False,
                allow_unicode=True,
            ),
            encoding="utf-8",
        )

    def snapshot(self, synced_metadata: Dict[str, Any]) -> Dict[str, Any]:
        """Record what FRINK said for one graph."""
        fields = {
            field: copy.deepcopy(synced_metadata[field])
            for field in self.SYNCED_FIELDS
            if synced_metadata.get(field) is not None
        }
        products: Dict[str, Any] = {}
        for product in synced_metadata.get("products") or []:
            product_id = product.get("id") if isinstance(product, dict) else None
            if not isinstance(product_id, str):
                continue
            entry = {
                field: copy.deepcopy(product[field])
                for field in self.SYNCED_PRODUCT_FIELDS
                if product.get(field) is not None
            }
            if product.get("original_source"):
                entry["original_source"] = copy.deepcopy(product["original_source"])
            products[product_id] = entry
        return {"fields": fields, "products": products}

    def seed_state(self, entries: List[Dict[str, Any]]) -> int:
        """Record current FRINK values as the baseline without touching any page."""
        seeded = 0
        for entry in entries:
            try:
                synced = self.transform_frink_to_kg_registry(entry)
            except ValueError as exc:
                logger.warning("Skipping FRINK entry while seeding: %s", exc)
                continue
            self.state["kgs"][synced["id"]] = self.snapshot(synced)
            seeded += 1
        return seeded

    def _record_conflict(
        self, resource_id: str, field: str, local: Any, base: Any, incoming: Any
    ) -> None:
        self.conflicts.append(
            {
                "resource": resource_id,
                "field": field,
                "local": local,
                "last_synced": base,
                "incoming": incoming,
            }
        )
        if base is None:
            logger.warning(
                "Kept local %s for %s: no sync record to compare, and FRINK has %r (local %r)",
                field,
                resource_id,
                incoming,
                local,
            )
        else:
            logger.warning(
                "Kept local %s for %s: FRINK changed it to %r, but it was edited locally (%r)",
                field,
                resource_id,
                incoming,
                local,
            )

    def _three_way(
        self,
        resource_id: str,
        field: str,
        local: Any,
        incoming: Any,
        baseline: Optional[Dict[str, Any]],
        label: Optional[str] = None,
    ) -> Any:
        """Pick a field value, keeping local edits unless FRINK changed the field.

        ``baseline`` is the dict of last-synced values for this graph or
        product, or None when there is no record yet.
        """
        label = label or field
        if incoming is None:
            return local
        if local is None:
            return copy.deepcopy(incoming)
        if local == incoming:
            return local
        if baseline is None:
            # No record of what we last synced, so we cannot tell which side
            # moved. Keep the page and report the difference.
            self._record_conflict(resource_id, label, local, None, incoming)
            return local
        base = baseline.get(field)
        if incoming == base:
            return local
        if local == base:
            return copy.deepcopy(incoming)
        self._record_conflict(resource_id, label, local, base, incoming)
        return local

    @staticmethod
    def _source_key(source: Any) -> Tuple[str, str]:
        if isinstance(source, dict):
            return (str(source.get("source", "")), str(source.get("relation_type", "")))
        return (str(source), "")

    def _merge_sources(self, local: Any, incoming: Any, base: Any) -> List[Any]:
        """Apply upstream source additions and removals to the local list.

        A source FRINK added since the last sync is added; one it dropped is
        removed. Sources curated locally are left alone.
        """
        local = [copy.deepcopy(s) for s in local or []]
        incoming = list(incoming or [])
        base_keys = {self._source_key(s) for s in base or []}
        incoming_keys = {self._source_key(s) for s in incoming}
        removed = base_keys - incoming_keys
        merged = [s for s in local if self._source_key(s) not in removed]
        merged_keys = {self._source_key(s) for s in merged}
        for source in incoming:
            key = self._source_key(source)
            if key not in base_keys and key not in merged_keys:
                merged.append(copy.deepcopy(source))
                merged_keys.add(key)
        return merged

    def _load_existing_resources(self) -> Dict[str, Path]:
        resources: Dict[str, Path] = {}
        if not self.registry_root.exists():
            return resources

        for resource_dir in self.registry_root.iterdir():
            if not resource_dir.is_dir():
                continue
            resource_file = resource_dir / f"{resource_dir.name}.md"
            if resource_file.exists():
                resources[resource_dir.name] = resource_file
        return resources

    def _today_iso(self) -> str:
        return datetime.now(timezone.utc).strftime("%Y-%m-%dT00:00:00Z")

    def _read_cache(self) -> Tuple[Optional[List[Dict[str, Any]]], Optional[datetime]]:
        """Return the cached entries and when they were fetched.

        The fetch time is stored in the file, not taken from its mtime: a fresh
        git checkout gives the committed cache a new mtime, which made it look
        fresh on every CI build so FRINK was never fetched again. A cache in the
        old format (a bare list) has no fetch time and counts as expired.
        """
        if not self.cache_file.exists():
            return None, None
        try:
            data = yaml.safe_load(self.cache_file.read_text(encoding="utf-8"))
        except Exception as exc:
            logger.warning("Failed to load FRINK cache: %s", exc)
            return None, None

        if isinstance(data, list):
            return data, None
        if isinstance(data, dict) and isinstance(data.get("kgs"), list):
            fetched_at = data.get("fetched_at")
            try:
                when = (
                    datetime.fromisoformat(str(fetched_at).replace("Z", "+00:00"))
                    if fetched_at
                    else None
                )
            except ValueError:
                when = None
            if when is not None and when.tzinfo is None:
                when = when.replace(tzinfo=timezone.utc)
            return data["kgs"], when
        return None, None

    def _is_cache_valid(self) -> bool:
        entries, fetched_at = self._read_cache()
        if entries is None:
            return False
        if fetched_at is None:
            logger.info("FRINK cache has no fetch time; treating it as expired")
            return False

        cache_age_hours = (datetime.now(timezone.utc) - fetched_at).total_seconds() / 3600
        is_valid = cache_age_hours < self.cache_ttl_hours
        logger.info(
            "FRINK cache %s (fetched %s, age: %.1f hours, TTL: %s hours)",
            "is valid" if is_valid else "expired",
            fetched_at.strftime("%Y-%m-%dT%H:%M:%SZ"),
            cache_age_hours,
            self.cache_ttl_hours,
        )
        return is_valid

    def _load_from_cache(self) -> Optional[List[Dict[str, Any]]]:
        entries, _ = self._read_cache()
        if entries is not None:
            logger.info("Loaded %s FRINK registry entries from cache", len(entries))
        return entries

    def _save_to_cache(self, data: List[Dict[str, Any]]) -> None:
        try:
            payload = {
                "fetched_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                "source": self.frink_registry_url,
                "kgs": data,
            }
            self.cache_file.write_text(
                yaml.safe_dump(payload, default_flow_style=False, sort_keys=False),
                encoding="utf-8",
            )
            logger.info("Cached %s FRINK registry entries to %s", len(data), self.cache_file)
        except Exception as exc:
            logger.warning("Failed to save FRINK cache: %s", exc)

    def fetch_frink_data(self) -> List[Dict[str, Any]]:
        if self._is_cache_valid():
            cached_data = self._load_from_cache()
            if cached_data is not None:
                return cached_data

        logger.info("Fetching fresh FRINK registry data from %s", self.frink_registry_url)
        try:
            with urlopen(self.frink_registry_url, timeout=30) as response:  # noqa: S310
                text = response.read().decode("utf-8")
            data = yaml.safe_load(text)
            if isinstance(data, dict) and isinstance(data.get("kgs"), list):
                entries = data["kgs"]
            elif isinstance(data, list):
                entries = data
            else:
                raise ValueError("Expected FRINK registry YAML with a top-level 'kgs' list")

            self._save_to_cache(entries)
            logger.info("Successfully fetched %s FRINK registry entries", len(entries))
            return entries
        except (HTTPError, URLError, ValueError, yaml.YAMLError) as exc:
            logger.error("Failed to fetch FRINK registry data: %s", exc)
            if self.cache_file.exists():
                logger.warning("Attempting to use expired FRINK cache as fallback")
                cached_data = self._load_from_cache()
                if cached_data is not None:
                    return cached_data
            raise

    def transform_frink_to_kg_registry(self, frink_kg: Dict[str, Any]) -> Dict[str, Any]:
        resource_id = str(frink_kg.get("shortname", "")).strip()
        if not resource_id:
            raise ValueError("FRINK entry is missing shortname")
        resource_id = SHORTNAME_ALIASES.get(resource_id, resource_id)

        resource_name = str(frink_kg.get("title", resource_id)).strip()
        description = str(frink_kg.get("description", "")).strip() or "Description unavailable."

        # Only FRINK's own homepage counts as a synced value. The OKN registry
        # page is a default for pages with none (see default_homepage).
        homepage = str(frink_kg.get("homepage") or "").strip() or None

        contacts = self._transform_contacts(frink_kg.get("contact"))
        for contact_data in frink_kg.get("contacts") or []:
            contacts.extend(self._transform_contacts(contact_data))
        products = self._build_products(resource_id=resource_id,
                                        resource_name=resource_name, data=frink_kg)

        resource = {
            "id": resource_id,
            "name": resource_name,
            "description": description,
            "activity_status": "active",
            "homepage_url": homepage,
            "contacts": contacts,
            "products": products,
            "collection": ["okn"],
            "domains": ["general"],
            "layout": "resource_detail",
            "category": "KnowledgeGraph",
        }
        return {k: v for k, v in resource.items() if v not in (None, [], "")}

    def default_homepage(self, frink_kg: Dict[str, Any], resource_id: str) -> str:
        """The graph's OKN registry page, for pages without any homepage."""
        shortname = str(frink_kg.get("shortname") or "").strip() or resource_id
        return OKN_REGISTRY_KG_PAGE.format(shortname=shortname)

    def _documentation_path(self, frink_kg: Dict[str, Any], resource_id: str) -> str:
        return (frink_kg.get("frink-options", {}) or {}).get("documentation-path") or resource_id

    def is_fallback_homepage(self, url: Any, frink_kg: Dict[str, Any], resource_id: str) -> bool:
        """Whether a homepage is one this script filled in, not a curated one."""
        path = self._documentation_path(frink_kg, resource_id)
        return url in (
            self.default_homepage(frink_kg, resource_id),
            OKN_REGISTRY_KG_PAGE.format(shortname=path),
            LEGACY_FRINK_KG_PAGE.format(path=path),
        )

    def _transform_contacts(self, contact_data: Any) -> List[Dict[str, Any]]:
        if not isinstance(contact_data, dict):
            return []

        contact: Dict[str, Any] = {"category": "Individual"}
        if contact_data.get("label"):
            contact["label"] = str(contact_data["label"]).strip()

        details: List[Dict[str, str]] = []
        if contact_data.get("email"):
            details.append({"contact_type": "email", "value": str(contact_data["email"]).strip()})
        if contact_data.get("github"):
            github_value = str(contact_data["github"]).strip()
            if github_value:
                details.append({"contact_type": "github", "value": github_value})

        if details:
            contact["contact_details"] = details

        return [contact] if len(contact) > 1 else []

    def _build_products(
        self, resource_id: str, resource_name: str, data: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        products: List[Dict[str, Any]] = []

        sparql = data.get("sparql")
        if sparql:
            products.append(
                {
                    "id": f"{resource_id}.sparql",
                    "name": f"{resource_name} SPARQL",
                    "description": f"SPARQL endpoint for {resource_name}",
                    "category": "ProgrammingInterface",
                    "product_url": sparql,
                    "original_source": make_original_source_associations([resource_id]),
                }
            )

        tpf = data.get("tpf")
        if tpf:
            products.append(
                {
                    "id": f"{resource_id}.tpf",
                    "name": f"{resource_name} TPF",
                    "description": f"Triple Pattern Fragments endpoint for {resource_name}",
                    "category": "ProgrammingInterface",
                    "product_url": tpf,
                    "original_source": make_original_source_associations([resource_id]),
                }
            )

        return products

    def _load_existing_post(self, resource_file: Path) -> Tuple[Dict[str, Any], str]:
        if not resource_file.exists():
            return {}, ""

        try:
            post = frontmatter.load(resource_file)
            metadata = dict(post.metadata) if isinstance(post.metadata, dict) else {}
            return metadata, post.content
        except Exception as exc:
            logger.warning("Failed to load existing metadata from %s: %s", resource_file, exc)
            return {}, resource_file.read_text(encoding="utf-8")

    def _contact_identity(self, contact: Dict[str, Any]) -> Tuple[str, str, str]:
        email = ""
        github = ""
        for detail in contact.get("contact_details", []) or []:
            if not isinstance(detail, dict):
                continue
            if detail.get("contact_type") == "email":
                email = str(detail.get("value", "")).strip().lower()
            if detail.get("contact_type") == "github":
                github = str(detail.get("value", "")).strip().lower()
        label = str(contact.get("label", "")).strip().lower()
        return label, email, github

    def merge_contacts(
        self, existing_contacts: Any, synced_contacts: Any
    ) -> List[Dict[str, Any]]:
        """Keep the page's contacts and add FRINK contacts the page lacks.

        A FRINK contact is the same person as a page contact when the label or
        the email matches. The page's version wins, so a corrected detail (such
        as a GitHub handle) is not replaced or duplicated by the FRINK one.
        """
        existing = [copy.deepcopy(c) for c in existing_contacts or [] if isinstance(c, dict)]
        synced = [copy.deepcopy(c) for c in synced_contacts or [] if isinstance(c, dict)]
        if not existing:
            return synced

        merged = existing[:]
        labels = set()
        emails = set()
        for contact in existing:
            label, email, _ = self._contact_identity(contact)
            if label:
                labels.add(label)
            if email:
                emails.add(email)
        for contact in synced:
            label, email, _ = self._contact_identity(contact)
            if (label and label in labels) or (email and email in emails):
                continue
            merged.append(contact)
            if label:
                labels.add(label)
            if email:
                emails.add(email)
        return merged

    def merge_products(
        self,
        existing_products: Any,
        synced_products: Any,
        resource_id: str,
        baseline_products: Optional[Dict[str, Any]] = None,
    ) -> List[Dict[str, Any]]:
        """Merge FRINK endpoint products into the page's products.

        Synced fields follow the same rule as page fields: a locally edited
        value is kept unless FRINK changed it since the last sync.
        ``baseline_products`` maps product id to its last-synced values, or is
        None when the graph has no sync record.
        """
        existing = [copy.deepcopy(p) for p in existing_products or [] if isinstance(p, dict)]
        synced = [copy.deepcopy(p) for p in synced_products or [] if isinstance(p, dict)]
        if not existing:
            return synced
        if not synced:
            return existing

        synced_by_id = {
            product.get("id"): product for product in synced if isinstance(product.get("id"), str)
        }
        merged: List[Dict[str, Any]] = []
        seen_ids = set()

        for product in existing:
            product_id = product.get("id")
            if isinstance(product_id, str) and product_id in synced_by_id:
                incoming = synced_by_id[product_id]
                base = (
                    None if baseline_products is None else baseline_products.get(product_id, {})
                )
                updated = copy.deepcopy(product)
                for field, value in incoming.items():
                    if field == "original_source":
                        updated[field] = self._merge_sources(
                            product.get(field), value, (base or {}).get(field)
                        )
                    elif field in self.SYNCED_PRODUCT_FIELDS:
                        updated[field] = self._three_way(
                            resource_id,
                            field,
                            product.get(field),
                            value,
                            base,
                            label=f"products[{product_id}].{field}",
                        )
                    elif field not in updated:
                        updated[field] = copy.deepcopy(value)
                if not updated.get("original_source"):
                    updated["original_source"] = make_original_source_associations([resource_id])
                merged.append(updated)
                seen_ids.add(product_id)
            else:
                merged.append(product)

        for product in synced:
            product_id = product.get("id")
            if product_id in seen_ids:
                continue
            if baseline_products is not None and product_id in baseline_products:
                # Synced before and gone from the page now: a curator removed it.
                logger.info("Not re-adding product %s, removed locally", product_id)
                continue
            merged.append(product)

        return merged

    def merge_resource_metadata(
        self,
        existing_metadata: Dict[str, Any],
        synced_metadata: Dict[str, Any],
        preserve_identity: bool = False,
        baseline: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """Merge a FRINK record into a page's metadata.

        ``baseline`` is this graph's entry in the sync state (``fields`` and
        ``products`` as FRINK gave them at the last sync), or None when there
        is no record. A synced field takes the FRINK value only when FRINK
        changed it since then; with no record, a differing local value is kept
        and reported.
        """
        if not existing_metadata:
            return copy.deepcopy(synced_metadata)

        merged = copy.deepcopy(existing_metadata)
        resource_id = str(existing_metadata.get("id") or synced_metadata.get("id") or "")
        baseline_fields = None if baseline is None else (baseline.get("fields") or {})
        baseline_products = None if baseline is None else (baseline.get("products") or {})

        for field in self.SYNCED_FIELDS:
            incoming = synced_metadata.get(field) or None
            if incoming is None:
                continue
            # When a FRINK entry has been aliased onto a canonical, curated
            # resource (see SHORTNAME_ALIASES), the synced entry describes only
            # one facet of that resource. Never let it overwrite the canonical
            # resource's own identity fields; only backfill when missing.
            if preserve_identity and merged.get(field):
                continue
            value = self._three_way(
                resource_id, field, existing_metadata.get(field), incoming, baseline_fields
            )
            if value is not None:
                merged[field] = value

        merged["collection"] = self._merge_unique_lists(
            existing_metadata.get("collection"), synced_metadata.get("collection")
        )
        merged["domains"] = self._merge_domains(
            existing_metadata.get("domains"), synced_metadata.get("domains")
        )
        merged["contacts"] = self.merge_contacts(
            existing_metadata.get("contacts"), synced_metadata.get("contacts")
        )
        merged["products"] = self.merge_products(
            existing_metadata.get("products"),
            synced_metadata.get("products"),
            synced_metadata["id"],
            baseline_products=baseline_products,
        )

        return merged

    def _merge_unique_lists(self, existing: Any, synced: Any) -> List[Any]:
        merged: List[Any] = []
        for item in (existing or []) + (synced or []):
            if item not in merged:
                merged.append(item)
        return merged

    def _merge_domains(self, existing: Any, synced: Any) -> List[str]:
        existing_domains = [domain for domain in existing or [] if isinstance(domain, str)]
        synced_domains = [domain for domain in synced or [] if isinstance(domain, str)]

        if existing_domains:
            # Treat FRINK's fallback "general" domain as a backfill for missing data,
            # not as a domain to append to curated resource annotations.
            if synced_domains == ["general"]:
                cleaned_existing = [domain for domain in existing_domains if domain != "general"]
                return cleaned_existing or ["general"]
            return self._merge_unique_lists(existing_domains, synced_domains)

        return synced_domains

    def _metadata_for_compare(self, metadata: Dict[str, Any]) -> Dict[str, Any]:
        comparable = copy.deepcopy(metadata)
        comparable.pop("last_modified_date", None)
        return comparable

    def _content_for_compare(self, content: str) -> str:
        return content.strip()

    def _serialize_resource(self, metadata: Dict[str, Any], content: str) -> str:
        yaml_content = yaml.safe_dump(
            metadata,
            default_flow_style=False,
            sort_keys=False,
            allow_unicode=True,
        ).strip()
        body = content.rstrip()
        if body:
            return f"---\n{yaml_content}\n---\n{body}\n"
        return f"---\n{yaml_content}\n---\n"

    def _default_content(self, resource_data: Dict[str, Any]) -> str:
        return (
            f"{resource_data['name']}\n\n"
            "## Description\n\n"
            f"{resource_data['description']}\n\n"
            "*This resource was automatically synchronized from the FRINK OKN registry.*"
        )

    def sync_kg(self, frink_kg: Dict[str, Any], dry_run: bool = False) -> str:
        synced_metadata = self.transform_frink_to_kg_registry(frink_kg)
        resource_id = synced_metadata["id"]
        raw_shortname = str(frink_kg.get("shortname", "")).strip()
        is_alias = SHORTNAME_ALIASES.get(raw_shortname, raw_shortname) != raw_shortname
        resource_dir = self.registry_root / resource_id
        resource_file = resource_dir / f"{resource_id}.md"

        existing_metadata, existing_content = self._load_existing_post(resource_file)
        baseline = self.state["kgs"].get(resource_id)
        # A homepage this script filled in is not curation: drop it so FRINK's
        # homepage (or the current default) takes its place.
        to_merge = existing_metadata
        if self.is_fallback_homepage(existing_metadata.get("homepage_url"), frink_kg, resource_id):
            to_merge = {k: v for k, v in existing_metadata.items() if k != "homepage_url"}
        merged_metadata = self.merge_resource_metadata(
            to_merge, synced_metadata, preserve_identity=is_alias, baseline=baseline
        )
        if not merged_metadata.get("homepage_url"):
            merged_metadata["homepage_url"] = self.default_homepage(frink_kg, resource_id)
        if not synced_metadata.get("homepage_url"):
            # The default homepage also feeds new pages' body text.
            synced_metadata["homepage_url"] = merged_metadata["homepage_url"]

        if not dry_run:
            # Record what FRINK said this time, whether or not the page
            # changes, so the next sync can tell which side moved.
            self.state["kgs"][resource_id] = self.snapshot(
                self.transform_frink_to_kg_registry(frink_kg)
            )

        today_iso = self._today_iso()
        if existing_metadata.get("creation_date"):
            merged_metadata["creation_date"] = existing_metadata["creation_date"]
        else:
            merged_metadata["creation_date"] = today_iso

        content = existing_content if self._content_for_compare(existing_content) else self._default_content(
            synced_metadata
        )

        is_new = not resource_file.exists()
        has_changed = is_new or (
            self._metadata_for_compare(existing_metadata)
            != self._metadata_for_compare(merged_metadata)
            or self._content_for_compare(existing_content) != self._content_for_compare(content)
        )

        if not has_changed:
            logger.info("No FRINK changes detected for %s", resource_id)
            return "skipped"

        merged_metadata["last_modified_date"] = today_iso
        if dry_run:
            logger.info("[DRY RUN] Would %s resource: %s",
                        "create" if is_new else "update", resource_id)
            return "created" if is_new else "updated"

        resource_dir.mkdir(parents=True, exist_ok=True)
        resource_file.write_text(
            self._serialize_resource(merged_metadata, content),
            encoding="utf-8",
        )
        logger.info("%s resource: %s", "Created" if is_new else "Updated", resource_id)
        return "created" if is_new else "updated"

    def sync_all(self, dry_run: bool = False, limit: Optional[int] = None) -> Dict[str, int]:
        logger.info("Starting FRINK OKN sync")
        stats = {
            "processed": 0,
            "created": 0,
            "updated": 0,
            "failed": 0,
            "skipped": 0,
            "conflicts": 0,
        }

        entries = self.fetch_frink_data()
        if limit:
            entries = entries[:limit]

        for entry in entries:
            resource_id = entry.get("shortname", "<missing>")
            logger.info("Processing FRINK entry: %s", resource_id)
            stats["processed"] += 1
            try:
                status = self.sync_kg(entry, dry_run=dry_run)
                stats[status] += 1
            except Exception as exc:
                logger.error("Failed to sync FRINK entry %s: %s", resource_id, exc)
                stats["failed"] += 1

        stats["conflicts"] = len(self.conflicts)
        if not dry_run:
            self.save_state()
        logger.info("FRINK sync completed. Stats: %s", stats)
        return stats


def write_conflicts_report(conflicts: List[Dict[str, Any]], path: str) -> None:
    """Write sync conflicts as TSV: resource, field, local, last synced, incoming."""
    import csv
    import json

    def _cell(value: Any) -> str:
        if value is None:
            return ""
        if isinstance(value, str):
            return value
        return json.dumps(value, sort_keys=True)

    with open(path, "w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t")
        writer.writerow(["resource", "field", "local", "last_synced", "incoming"])
        for conflict in conflicts:
            writer.writerow(
                [
                    conflict["resource"],
                    conflict["field"],
                    _cell(conflict["local"]),
                    _cell(conflict["last_synced"]),
                    _cell(conflict["incoming"]),
                ]
            )


def main() -> None:
    parser = argparse.ArgumentParser(description="Sync FRINK OKN resources to KG-Registry")
    parser.add_argument(
        "--dry-run", action="store_true", help="Show what would be done without writing files"
    )
    parser.add_argument(
        "--registry-root",
        type=str,
        help="Path to resource directory (default: ../resource)",
    )
    parser.add_argument("--verbose", "-v", action="store_true", help="Enable verbose logging")
    parser.add_argument(
        "--limit",
        type=int,
        help="Limit number of FRINK entries to process (for testing)",
    )
    parser.add_argument(
        "--no-cache", action="store_true", help="Disable cache and fetch fresh data"
    )
    parser.add_argument(
        "--cache-ttl",
        type=int,
        default=24,
        help="Cache time-to-live in hours (default: 24)",
    )
    parser.add_argument(
        "--state",
        type=str,
        help="Path to the last-synced FRINK values (default: cache/frink_sync_state.yml)",
    )
    parser.add_argument(
        "--seed-state",
        action="store_true",
        help="Record current FRINK values as the sync baseline without changing any "
        "resource page, then exit",
    )
    parser.add_argument(
        "--conflicts-report",
        type=str,
        help="Write fields that differ locally and upstream (local value kept) to this TSV file",
    )

    args = parser.parse_args()
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)

    cache_ttl = 0 if args.no_cache else args.cache_ttl
    try:
        syncer = FRINKSync(
            registry_root=args.registry_root, cache_ttl_hours=cache_ttl, state_path=args.state
        )

        if args.seed_state:
            seeded = syncer.seed_state(syncer.fetch_frink_data())
            syncer.save_state()
            print(f"Seeded sync state for {seeded} FRINK graphs at {syncer.state_path}")
            return

        stats = syncer.sync_all(dry_run=args.dry_run, limit=args.limit)

        if args.conflicts_report:
            write_conflicts_report(syncer.conflicts, args.conflicts_report)

        print("\nSync Summary:")
        print(f"  Processed: {stats['processed']}")
        print(f"  Created: {stats['created']}")
        print(f"  Updated: {stats['updated']}")
        print(f"  Failed: {stats['failed']}")
        print(f"  Skipped: {stats['skipped']}")
        print(f"  Conflicts (local value kept): {stats['conflicts']}")
        for conflict in syncer.conflicts:
            print(
                f"    {conflict['resource']} {conflict['field']}: "
                f"local={conflict['local']!r} incoming={conflict['incoming']!r}"
            )

        if stats["processed"] == 0 or (
            stats["created"] == 0 and stats["updated"] == 0 and stats["failed"] == stats["processed"]
        ):
            sys.exit(1)
    except Exception as exc:
        logger.error("FRINK sync failed: %s", exc)
        sys.exit(1)


if __name__ == "__main__":
    main()
