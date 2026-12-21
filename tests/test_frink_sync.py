"""Test FRINK registry transformation and merge behavior."""

import copy

from util.sync_frink import SHORTNAME_ALIASES


def test_transform_frink_entry_to_resource(frink_syncer, frink_entry_example):
    resource = frink_syncer.transform_frink_to_kg_registry(frink_entry_example)

    assert resource["id"] == "prokn"
    assert resource["name"] == "Protein Knowledge Network"
    assert resource["description"] == "Protein-centric graph."
    assert resource["homepage_url"] == "https://example.org/prokn"
    assert resource["category"] == "KnowledgeGraph"
    assert resource["collection"] == ["okn"]
    assert resource["domains"] == ["general"]
    assert resource["contacts"] == [
        {
            "category": "Individual",
            "label": "Chuming Chen",
            "contact_details": [
                {"contact_type": "email", "value": "chenc@udel.edu"},
                {"contact_type": "github", "value": "chenchuming"},
            ],
        }
    ]
    assert resource["products"] == [
        {
            "id": "prokn.sparql",
            "name": "Protein Knowledge Network SPARQL",
            "description": "SPARQL endpoint for Protein Knowledge Network",
            "category": "ProgrammingInterface",
            "product_url": "https://frink.apps.renci.org/prokn/sparql",
            "original_source": [{"source": "prokn", "relation_type": "prov:hadPrimarySource"}],
        },
        {
            "id": "prokn.tpf",
            "name": "Protein Knowledge Network TPF",
            "description": "Triple Pattern Fragments endpoint for Protein Knowledge Network",
            "category": "ProgrammingInterface",
            "product_url": "https://frink.apps.renci.org/ldf/prokn",
            "original_source": [{"source": "prokn", "relation_type": "prov:hadPrimarySource"}],
        },
    ]


def test_merge_preserves_existing_graph_products_and_adds_frink_endpoints(
    frink_syncer,
    frink_existing_resource_example,
    frink_synced_resource_example,
    frink_baseline_example,
):
    """FRINK changed its values since the last sync, so they replace the page's."""
    merged = frink_syncer.merge_resource_metadata(
        frink_existing_resource_example,
        frink_synced_resource_example,
        baseline=frink_baseline_example,
    )

    assert merged["name"] == "Protein Knowledge Network"
    assert merged["description"] == "Protein-centric graph."
    assert merged["homepage_url"] == "https://example.org/prokn"
    assert merged["domains"] == ["proteomics"]
    assert len(merged["contacts"]) == 2
    assert frink_syncer.conflicts == []

    merged_products = {product["id"]: product for product in merged["products"]}
    assert set(merged_products) == {"prokn.graph", "prokn.sparql", "prokn.tpf"}
    assert merged_products["prokn.graph"]["category"] == "GraphProduct"
    assert (
        merged_products["prokn.sparql"]["product_url"]
        == "https://frink.apps.renci.org/prokn/sparql"
    )
    # A curated source on a synced product is kept.
    assert merged_products["prokn.sparql"]["original_source"] == [
        {"source": "prokn", "relation_type": "prov:hadPrimarySource"},
        {"source": "legacy", "relation_type": "prov:hadPrimarySource"},
    ]
    assert merged_products["prokn.tpf"]["product_url"] == "https://frink.apps.renci.org/ldf/prokn"


def test_merge_keeps_local_edit_when_frink_unchanged(
    frink_syncer, frink_existing_resource_example, frink_synced_resource_example
):
    """A local correction survives when FRINK still has the value it had last time."""
    existing = copy.deepcopy(frink_existing_resource_example)
    existing["homepage_url"] = "https://corrected.example.org"
    baseline = frink_syncer.snapshot(frink_synced_resource_example)

    merged = frink_syncer.merge_resource_metadata(
        existing, frink_synced_resource_example, baseline=baseline
    )

    assert merged["homepage_url"] == "https://corrected.example.org"
    assert merged["name"] == "Old ProKN"
    assert frink_syncer.conflicts == []


def test_merge_without_baseline_keeps_local_and_reports(
    frink_syncer, frink_existing_resource_example, frink_synced_resource_example
):
    """With no sync record, a differing local value is kept and reported."""
    merged = frink_syncer.merge_resource_metadata(
        frink_existing_resource_example, frink_synced_resource_example
    )

    assert merged["name"] == "Old ProKN"
    assert merged["homepage_url"] == "https://old.example.org"
    merged_products = {product["id"]: product for product in merged["products"]}
    assert merged_products["prokn.sparql"]["product_url"] == "https://old.example.org/sparql"
    reported = {conflict["field"] for conflict in frink_syncer.conflicts}
    assert {"name", "description", "homepage_url", "products[prokn.sparql].product_url"} <= (
        reported
    )
    assert all(conflict["last_synced"] is None for conflict in frink_syncer.conflicts)


def test_merge_changed_on_both_sides_keeps_local_and_reports(
    frink_syncer,
    frink_existing_resource_example,
    frink_synced_resource_example,
    frink_baseline_example,
):
    existing = copy.deepcopy(frink_existing_resource_example)
    existing["description"] = "Curated description."

    merged = frink_syncer.merge_resource_metadata(
        existing, frink_synced_resource_example, baseline=frink_baseline_example
    )

    assert merged["description"] == "Curated description."
    assert merged["name"] == "Protein Knowledge Network"
    assert frink_syncer.conflicts == [
        {
            "resource": "prokn",
            "field": "description",
            "local": "Curated description.",
            "last_synced": "Old description.",
            "incoming": "Protein-centric graph.",
        }
    ]


def test_merge_does_not_readd_product_removed_locally(
    frink_syncer,
    frink_existing_resource_example,
    frink_synced_resource_example,
    frink_baseline_example,
):
    baseline = copy.deepcopy(frink_baseline_example)
    baseline["products"]["prokn.tpf"] = {"product_url": "https://frink.apps.renci.org/ldf/prokn"}

    merged = frink_syncer.merge_resource_metadata(
        frink_existing_resource_example, frink_synced_resource_example, baseline=baseline
    )

    assert {product["id"] for product in merged["products"]} == {"prokn.graph", "prokn.sparql"}


def test_merge_contacts_keeps_corrected_details_without_duplicates(frink_syncer):
    """A page contact matching FRINK's by name keeps its corrected GitHub handle."""
    existing = [
        {
            "category": "Individual",
            "label": "Jinlian Wang",
            "contact_details": [
                {"contact_type": "email", "value": "jinlian.wang@uth.tmc.edu"},
                {"contact_type": "github", "value": "wangjl99"},
            ],
        }
    ]
    synced = frink_syncer._transform_contacts(
        {"label": "Jinlian Wang", "email": "jinlian.wang@uth.tmc.edu", "github": "wnagjl99"}
    )

    assert frink_syncer.merge_contacts(existing, synced) == existing


def test_transform_reads_contacts_list(frink_syncer, frink_entry_example):
    entry = copy.deepcopy(frink_entry_example)
    entry.pop("contact")
    entry["contacts"] = [
        {"label": "A Person", "email": "a@example.org"},
        {"label": "B Person", "github": "bperson"},
    ]

    resource = frink_syncer.transform_frink_to_kg_registry(entry)

    assert [contact["label"] for contact in resource["contacts"]] == ["A Person", "B Person"]


def _write_page(registry_root, resource_id, metadata, body="Body text.\n"):
    import yaml

    page_dir = registry_root / resource_id
    page_dir.mkdir(parents=True)
    page = page_dir / f"{resource_id}.md"
    page.write_text(f"---\n{yaml.safe_dump(metadata, sort_keys=False)}---\n{body}")
    return page


def test_default_homepage_only_when_page_has_none(tmp_path, frink_entry_example):
    import frontmatter

    from util.sync_frink import FRINKSync

    registry_root = tmp_path / "resource"
    registry_root.mkdir()
    entry = copy.deepcopy(frink_entry_example)
    entry.pop("homepage")
    syncer = FRINKSync(registry_root=str(registry_root), state_path=str(tmp_path / "state.yml"))

    assert syncer.transform_frink_to_kg_registry(entry).get("homepage_url") is None

    # A new page gets the OKN registry page.
    syncer.sync_kg(entry)
    page = frontmatter.load(registry_root / "prokn" / "prokn.md")
    assert page["homepage_url"] == "https://registry.okn.us/registry/kgs/prokn/"

    # A curated homepage is kept.
    other = copy.deepcopy(entry)
    other["shortname"] = "otherkg"
    other["frink-options"] = {"documentation-path": "otherkg"}
    _write_page(
        registry_root,
        "otherkg",
        {
            "id": "otherkg",
            "name": "Protein Knowledge Network",
            "homepage_url": "https://curated.example.org/",
        },
    )
    syncer.sync_kg(other)
    page = frontmatter.load(registry_root / "otherkg" / "otherkg.md")
    assert page["homepage_url"] == "https://curated.example.org/"
    assert syncer.conflicts == []


def test_old_fallback_homepage_is_replaced(tmp_path, frink_entry_example):
    """The dead frink.renci.org fallback gives way to the default or to FRINK's homepage."""
    import frontmatter

    from util.sync_frink import FRINKSync

    registry_root = tmp_path / "resource"
    registry_root.mkdir()
    old_fallback = "https://frink.renci.org/registry/kgs/prokn/"
    _write_page(
        registry_root,
        "prokn",
        {"id": "prokn", "name": "Protein Knowledge Network", "homepage_url": old_fallback},
    )
    entry = copy.deepcopy(frink_entry_example)
    entry.pop("homepage")
    syncer = FRINKSync(registry_root=str(registry_root), state_path=str(tmp_path / "state.yml"))
    syncer.save_state()

    # No FRINK homepage: the page gets the OKN registry page.
    syncer.sync_kg(entry)
    page_file = registry_root / "prokn" / "prokn.md"
    assert (
        frontmatter.load(page_file)["homepage_url"] == "https://registry.okn.us/registry/kgs/prokn/"
    )

    # FRINK later adds a homepage: it replaces the default without a conflict.
    syncer = FRINKSync(registry_root=str(registry_root), state_path=str(tmp_path / "state.yml"))
    syncer.sync_kg(frink_entry_example)
    assert frontmatter.load(page_file)["homepage_url"] == "https://example.org/prokn"
    assert [c for c in syncer.conflicts if c["field"] == "homepage_url"] == []


def test_default_homepage_uses_shortname_not_documentation_path(frink_syncer):
    """registry.okn.us names graph pages by shortname; documentation-path pages 404."""
    entry = {"shortname": "ruralkg", "frink-options": {"documentation-path": "rural-kg"}}

    assert (
        frink_syncer.default_homepage(entry, "ruralkg")
        == "https://registry.okn.us/registry/kgs/ruralkg/"
    )
    # Both the old frink.renci.org fallback and a documentation-path guess count
    # as filled in by the sync, not curated.
    for url in (
        "https://frink.renci.org/registry/kgs/rural-kg/",
        "https://registry.okn.us/registry/kgs/rural-kg/",
        "https://registry.okn.us/registry/kgs/ruralkg/",
    ):
        assert frink_syncer.is_fallback_homepage(url, entry, "ruralkg")
    assert not frink_syncer.is_fallback_homepage("https://example.org/", entry, "ruralkg")


def test_seeded_state_then_sync_keeps_local_edits(tmp_path, frink_entry_example):
    import frontmatter

    from util.sync_frink import FRINKSync

    registry_root = tmp_path / "resource"
    registry_root.mkdir()
    state_path = tmp_path / "state.yml"
    syncer = FRINKSync(registry_root=str(registry_root), state_path=str(state_path))

    syncer.sync_kg(frink_entry_example)
    syncer.save_state()
    assert state_path.exists()
    page_file = registry_root / "prokn" / "prokn.md"

    # A curator corrects the homepage; FRINK has not changed.
    text = page_file.read_text().replace(
        "https://example.org/prokn", "https://corrected.example.org/prokn"
    )
    page_file.write_text(text)

    syncer = FRINKSync(registry_root=str(registry_root), state_path=str(state_path))
    assert syncer.sync_kg(frink_entry_example) == "skipped"
    assert frontmatter.load(page_file)["homepage_url"] == "https://corrected.example.org/prokn"
    assert syncer.conflicts == []


def test_dry_run_writes_no_state(tmp_path, frink_entry_example):
    from util.sync_frink import FRINKSync

    registry_root = tmp_path / "resource"
    registry_root.mkdir()
    syncer = FRINKSync(registry_root=str(registry_root), state_path=str(tmp_path / "state.yml"))

    syncer.sync_kg(frink_entry_example, dry_run=True)

    assert syncer.state["kgs"] == {}
    assert not (registry_root / "prokn").exists()


def test_merge_backfills_missing_domains_from_frink_sync(
    frink_syncer,
    frink_existing_resource_example,
    frink_synced_resource_example,
):
    existing_without_domains = copy.deepcopy(frink_existing_resource_example)
    existing_without_domains.pop("domains", None)

    merged = frink_syncer.merge_resource_metadata(
        existing_without_domains,
        frink_synced_resource_example,
    )

    assert merged["domains"] == ["general"]


def test_aliased_shortname_transforms_to_canonical_id(frink_syncer):
    """A FRINK shortname aliased to a merged resource resolves to the canonical id."""
    assert SHORTNAME_ALIASES.get("biomarkerkg") == "biomarker"

    entry = {
        "shortname": "biomarkerkg",
        "title": "BiomarkerKB KG",
        "description": "The BiomarkerKB knowledge graph.",
        "homepage": "https://biomarkerkb.org/home/",
        "sparql": "https://apps.okn.us/biomarkerkg/sparql",
        "tpf": "https://apps.okn.us/ldf/biomarkerkg",
        "contact": {"label": "Jeet Vora", "email": "jeetvora@gwu.edu", "github": "jeet-vora"},
    }
    resource = frink_syncer.transform_frink_to_kg_registry(entry)

    # Targets the canonical resource, not a new "biomarkerkg" directory.
    assert resource["id"] == "biomarker"
    # Endpoint product ids use the canonical id so they merge in place.
    assert {p["id"] for p in resource["products"]} == {"biomarker.sparql", "biomarker.tpf"}


def test_merge_preserve_identity_keeps_canonical_fields(
    frink_syncer, frink_existing_resource_example, frink_baseline_example
):
    """When a FRINK entry is aliased onto a curated resource, its identity fields
    (name/description/homepage) must not be overwritten, but products still merge."""
    synced = {
        "id": "prokn",
        "name": "BiomarkerKB KG",
        "description": "Different description from the merged duplicate.",
        "homepage_url": "https://biomarkerkb.org/home/",
        "activity_status": "active",
        "products": [
            {
                "id": "prokn.sparql",
                "name": "BiomarkerKB KG SPARQL",
                "description": "SPARQL endpoint for BiomarkerKB KG",
                "category": "ProgrammingInterface",
                "product_url": "https://apps.okn.us/biomarkerkg/sparql",
                "original_source": [{"source": "prokn", "relation_type": "prov:hadPrimarySource"}],
            }
        ],
    }

    merged = frink_syncer.merge_resource_metadata(
        frink_existing_resource_example,
        synced,
        preserve_identity=True,
        baseline=frink_baseline_example,
    )

    # Canonical identity preserved.
    assert merged["name"] == "Old ProKN"
    assert merged["description"] == "Old description."
    assert merged["homepage_url"] == "https://old.example.org"
    # Products still merged (endpoint url updated in place, no duplicate).
    merged_products = {p["id"]: p for p in merged["products"]}
    assert set(merged_products) == {"prokn.graph", "prokn.sparql"}
    assert (
        merged_products["prokn.sparql"]["product_url"] == "https://apps.okn.us/biomarkerkg/sparql"
    )


def test_merge_without_preserve_identity_takes_frink_changes(
    frink_syncer, frink_existing_resource_example, frink_baseline_example
):
    """Non-aliased entries take FRINK's values when FRINK changed them."""
    synced = {
        "id": "prokn",
        "name": "New Name",
        "description": "New description.",
        "homepage_url": "https://new.example.org",
    }
    merged = frink_syncer.merge_resource_metadata(
        frink_existing_resource_example,
        synced,
        preserve_identity=False,
        baseline=frink_baseline_example,
    )
    assert merged["name"] == "New Name"
    assert merged["description"] == "New description."
    assert merged["homepage_url"] == "https://new.example.org"


def _syncer_with_cache(tmp_path, ttl_hours=24):
    from util.sync_frink import FRINKSync

    syncer = FRINKSync(cache_ttl_hours=ttl_hours, state_path=str(tmp_path / "state.yml"))
    syncer.cache_file = tmp_path / "frink_registry_cache.yaml"
    return syncer


def test_cache_in_old_list_format_counts_as_expired(tmp_path):
    """A bare-list cache has no fetch time; a fresh file mtime must not make it valid."""
    import yaml

    syncer = _syncer_with_cache(tmp_path)
    syncer.cache_file.write_text(yaml.safe_dump([{"shortname": "prokn"}]))

    assert not syncer._is_cache_valid()
    # Still usable as the fallback when a fetch fails.
    assert syncer._load_from_cache() == [{"shortname": "prokn"}]


def test_cache_freshness_uses_recorded_fetch_time_not_mtime(tmp_path):
    import yaml

    syncer = _syncer_with_cache(tmp_path)
    syncer.cache_file.write_text(
        yaml.safe_dump({"fetched_at": "2026-06-01T00:00:00Z", "kgs": [{"shortname": "prokn"}]})
    )
    # The file was just written, so its mtime is now; the recorded time is old.
    assert not syncer._is_cache_valid()

    syncer._save_to_cache([{"shortname": "prokn"}])
    saved = yaml.safe_load(syncer.cache_file.read_text())
    assert saved["kgs"] == [{"shortname": "prokn"}]
    assert saved["fetched_at"].endswith("Z")
    assert syncer._is_cache_valid()
    assert syncer._load_from_cache() == [{"shortname": "prokn"}]


def test_fetch_falls_back_to_expired_cache_when_offline(tmp_path, monkeypatch):
    from urllib.error import URLError

    import yaml

    import util.sync_frink as sync_frink

    syncer = _syncer_with_cache(tmp_path)
    syncer.cache_file.write_text(
        yaml.safe_dump({"fetched_at": "2026-06-01T00:00:00Z", "kgs": [{"shortname": "prokn"}]})
    )

    def offline(*args, **kwargs):
        raise URLError("offline")

    monkeypatch.setattr(sync_frink, "urlopen", offline)
    assert syncer.fetch_frink_data() == [{"shortname": "prokn"}]
