#!/usr/bin/env python3
"""
Populate Semantic Farm prefixes on KG-Registry resources.

Semantic Farm (https://semantic.farm/registry/) is a prefix registry and
metaregistry built on the Bioregistry codebase. Today it carries the same
prefixes as the Bioregistry, so a ``semantic_farm_prefixes`` value is also a
valid Bioregistry prefix.

This script:
1. Downloads the full Semantic Farm registry from its API
   (https://semantic.farm/api/registry) into ``cache/`` (skipped when cached,
   unless --force-download).
2. Gathers candidate prefixes for each resource: an exact id match, a family of
   ``<id>.<something>`` prefixes, prefixes sharing the resource's homepage
   host, and prefixes sharing its FAIRsharing ID.
3. Writes ``semantic_farm_prefixes`` (and sets ``last_modified_date`` to today
   on each page it changes) only for candidates that pass the match
   gate (see ``accept_reasons``). Everything else is listed in
   ``reports/semantic_farm_candidates.tsv`` for review, with a status of
   ``likely`` (homepage host and name both agree, but the prefix is not the
   resource id), ``deprecated`` (would match, but Semantic Farm deprecates
   it), ``candidate`` (weaker evidence), or ``*_not_in_registry``.

Curated decisions live in ``util/semantic_farm_overrides.yaml``: ``include``
pairs are always written, ``exclude`` pairs are never written or reported.

Values already on a page are kept (curation wins; nothing is ever removed);
newly accepted or included prefixes are appended, and values that are no
longer in the registry are reported.

The page is edited by a text splice, not a YAML round-trip, so no other line
of the page changes.

Matching helpers are side-effect free so they can be unit tested offline.
"""

import argparse
import csv
import datetime
import json
import pathlib
import re
import sys
import urllib.parse
import urllib.request
from typing import Dict, Iterable, List, Optional, Set, Tuple

import frontmatter
import yaml

__author__ = "kg-registry-team"

HERE = pathlib.Path(__file__).parent.resolve()
ROOT = HERE.parent.resolve()
RESOURCE_DIRECTORY = ROOT.joinpath("resource").resolve()

CACHE_PATH = ROOT.joinpath("cache", "semantic_farm_registry.json")
OVERRIDES_PATH = HERE.joinpath("semantic_farm_overrides.yaml")
REPORT_PATH = ROOT.joinpath("reports", "semantic_farm_candidates.tsv")

REGISTRY_URL = "https://semantic.farm/api/registry"
PAGE_URL = "https://semantic.farm/registry/{prefix}"
USER_AGENT = "KG-Registry Semantic Farm sync (+https://kghub.org)"
HTTP_TIMEOUT = 120

FIELD = "semantic_farm_prefixes"

# External registries whose records inside a Semantic Farm entry carry a
# homepage and name we can compare against.
SOURCE_KEYS = (
    "obofoundry", "ols", "miriam", "n2t", "fairsharing", "bioportal", "agroportal",
    "ecoportal", "aberowl", "ontobee", "prefixcommons", "wikidata", "go", "ncbi",
    "cellosaurus", "re3data", "biolink", "biocontext", "integbio", "togoid",
    "uniprot", "cheminf", "edam", "hl7", "bartoc", "tib.ts", "lov", "zazuko",
    "rrid", "pathguide", "dalia",
)

# Hosts shared by many unrelated resources; a host match on these means nothing.
SHARED_HOSTS = {
    "github.com", "gitlab.com", "bitbucket.org", "sourceforge.net", "code.google.com",
    "sites.google.com", "docs.google.com", "drive.google.com",
    "obofoundry.org", "purl.obolibrary.org", "ontobee.org", "w3id.org", "purl.org",
    "identifiers.org", "doi.org", "zenodo.org", "figshare.com", "osf.io",
    "bioportal.bioontology.org", "data.bioontology.org", "ebi.ac.uk",
    "ncbi.nlm.nih.gov", "nlm.nih.gov", "nih.gov", "raw.githubusercontent.com",
    "genome.jp", "uniprot.org", "fairsharing.org", "wikidata.org", "bioregistry.io",
    "semantic.farm", "nfdi4culture.de", "cdc.gov", "fda.gov", "epa.gov",
    "ec.europa.eu", "data.europa.eu", "europa.eu", "who.int",
}
SHARED_HOST_SUFFIXES = (".github.io", ".readthedocs.io", ".gitlab.io")

# Words too generic to make two names "the same" on their own.
GENERIC_TOKENS = {
    "the", "of", "and", "for", "a", "an", "in", "on", "to",
    "database", "db", "ontology", "project", "resource", "data", "knowledge",
    "base", "kb", "graph", "kg", "portal", "system", "information",
}


# ---------------------------------------------------------------------------
# Pure helpers (unit tested offline)
# ---------------------------------------------------------------------------

def url_host(url: Optional[str]) -> str:
    """Lower-cased host of a URL, without 'www.' or a port; '' if none."""
    if not url or not isinstance(url, str):
        return ""
    text = url.strip()
    if "://" not in text:
        text = "http://" + text
    host = urllib.parse.urlparse(text).netloc.lower().split("@")[-1].split(":")[0]
    return host[4:] if host.startswith("www.") else host


def is_shared_host(host: str) -> bool:
    return not host or host in SHARED_HOSTS or host.endswith(SHARED_HOST_SUFFIXES)


def normalize_name(name: Optional[str]) -> str:
    """Lower-case a name and collapse everything but letters and digits."""
    return re.sub(r"[^a-z0-9]+", "", (name or "").lower())


def entry_hosts(entry: Dict) -> Set[str]:
    """All homepage hosts an entry carries, top level and per source record."""
    hosts = {url_host(entry.get("homepage"))}
    for key in SOURCE_KEYS:
        record = entry.get(key)
        if isinstance(record, dict):
            hosts.add(url_host(record.get("homepage")))
    return {h for h in hosts if h}


def entry_names(entry: Dict, include_prefix: bool = True) -> Set[str]:
    """Normalized names, synonyms and abbreviations an entry carries."""
    values = [entry.get("name")]
    if include_prefix:
        values.append(entry.get("prefix"))
    values.extend(entry.get("synonyms") or [])
    for key in SOURCE_KEYS:
        record = entry.get(key)
        if isinstance(record, dict):
            values.append(record.get("name"))
            values.append(record.get("abbreviation"))
    return {n for n in (normalize_name(v) for v in values if isinstance(v, str)) if n}


def normalize_repository(url: Optional[str]) -> str:
    """'host/path' of a repository URL, lower-cased, without '.git' or a trailing '/'."""
    if not url or not isinstance(url, str):
        return ""
    host = url_host(url)
    path = urllib.parse.urlparse(url.strip()).path.lower().rstrip("/")
    if path.endswith(".git"):
        path = path[:-4]
    return f"{host}{path}" if host and path else ""


def entry_repositories(entry: Dict) -> Set[str]:
    repos = {normalize_repository(entry.get("repository"))}
    for key in SOURCE_KEYS:
        record = entry.get(key)
        if isinstance(record, dict):
            repos.add(normalize_repository(record.get("repository")))
    return {r for r in repos if r}


def entry_fairsharing(entry: Dict) -> str:
    return ((entry.get("mappings") or {}).get("fairsharing") or "").lower()


def resource_names(resource: Dict) -> Set[str]:
    """Normalized name and synonyms of a resource; not its id (KG-Registry ids
    are local page keys, so an id equal to a prefix is no evidence on its own)."""
    values = [resource.get("name")]
    values.extend(resource.get("synonyms") or [])
    return {n for n in (normalize_name(v) for v in values if isinstance(v, str)) if n}


def build_indexes(registry: Dict[str, Dict]) -> Tuple[Dict[str, str], Dict[str, Set[str]],
                                                      Dict[str, Set[str]]]:
    """Index the registry by lower-cased key, homepage host and FAIRsharing ID."""
    by_key = {key.lower(): key for key in registry}
    by_host: Dict[str, Set[str]] = {}
    by_fairsharing: Dict[str, Set[str]] = {}
    for key, entry in registry.items():
        for host in entry_hosts(entry):
            if not is_shared_host(host):
                by_host.setdefault(host, set()).add(key)
        fs = entry_fairsharing(entry)
        if fs:
            by_fairsharing.setdefault(fs, set()).add(key)
    return by_key, by_host, by_fairsharing


def candidate_prefixes(resource: Dict, registry: Dict[str, Dict], by_key: Dict[str, str],
                       by_host: Dict[str, Set[str]],
                       by_fairsharing: Dict[str, Set[str]]) -> Set[str]:
    rid = str(resource.get("id") or "").lower()
    found: Set[str] = set()
    if rid in by_key:
        found.add(by_key[rid])
    family = rid + "."
    found.update(key for low, key in by_key.items() if low.startswith(family))
    host = url_host(resource.get("homepage_url"))
    if not is_shared_host(host):
        found.update(by_host.get(host, set()))
    fs = str(resource.get("fairsharing_id") or "").lower()
    if fs:
        found.update(by_fairsharing.get(fs, set()))
    return found


def accept_reasons(resource: Dict, prefix: str, entry: Dict) -> Tuple[bool, List[str]]:
    """
    Decide whether ``prefix`` belongs on ``resource``.

    Returns (accepted, evidence). Accepted when:
    - the FAIRsharing IDs agree; or
    - the prefix equals the resource id and at least one of: a shared
      (non-generic) homepage host, the same repository URL, an OBO Foundry
      record with the same id on an ``obo-foundry`` page, or an equal
      normalized name/synonym; or
    - the prefix is ``<id>.<something>`` and the homepage host or a
      normalized name is shared.
    Any other prefix is never accepted on host or name evidence alone (e.g.
    ``gro`` shares a host and a name with ``gramene.growthstage``).
    """
    rid = str(resource.get("id") or "").lower()
    low = prefix.lower()
    evidence: List[str] = []

    fs = str(resource.get("fairsharing_id") or "").lower()
    fs_match = bool(fs) and fs == entry_fairsharing(entry)
    if fs_match:
        evidence.append("fairsharing")

    host = url_host(resource.get("homepage_url"))
    host_match = not is_shared_host(host) and host in entry_hosts(entry)
    if host_match:
        evidence.append("homepage_host")

    repo = normalize_repository(resource.get("repository"))
    repo_match = bool(repo) and repo in entry_repositories(entry)
    if repo_match:
        evidence.append("repository")

    obo = entry.get("obofoundry") or {}
    obo_match = ("obo-foundry" in (resource.get("collection") or [])
                 and str(obo.get("prefix") or "").lower() == rid)
    if obo_match:
        evidence.append("obofoundry")

    # When the prefix is our id, the bare prefix key is no evidence: acronyms
    # collide (our 'cameo'/'npo' are not Semantic Farm's). Require one of the
    # entry's names or synonyms instead.
    names = entry_names(entry, include_prefix=low != rid)
    name_match = bool(resource_names(resource) & names)
    if name_match:
        evidence.append("name")

    if low == rid:
        evidence.insert(0, "id")
        accepted = fs_match or host_match or repo_match or obo_match or name_match
    elif low.startswith(rid + "."):
        evidence.insert(0, "id_family")
        accepted = fs_match or host_match or repo_match or name_match
    else:
        accepted = fs_match
    return accepted, evidence


def load_overrides(path: pathlib.Path = OVERRIDES_PATH) -> Tuple[Dict[str, List[str]],
                                                                 Set[Tuple[str, str]]]:
    """Read curated include/exclude pairs as ({resource: [prefix]}, {(resource, prefix)})."""
    if not path.exists():
        return {}, set()
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    include = {str(k): [str(p) for p in (v or [])] for k, v in (data.get("include") or {}).items()}
    exclude = {(str(k), str(p)) for k, v in (data.get("exclude") or {}).items()
               for p in (v or [])}
    return include, exclude


_TOP_LEVEL_KEY = re.compile(r"^([A-Za-z0-9_]+):")


def splice_list_field(text: str, field: str, values: Iterable[str]) -> str:
    """
    Add values to a top-level list field in a page's YAML frontmatter as plain text.

    A new block goes in at the alphabetically-correct top-level key position.
    If the field is already present as a block list, values not yet in it are
    appended at its end. Every other byte is left as it was.
    """
    values = list(values)
    if not values:
        return text
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        raise ValueError("file does not start with YAML frontmatter")
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        raise ValueError("unterminated YAML frontmatter")

    insert_at = end
    for i in range(1, end):
        match = _TOP_LEVEL_KEY.match(lines[i])
        if not match:
            continue
        key = match.group(1)
        if key == field:
            j = i + 1
            present = set()
            while j < end and lines[j].startswith("- "):
                present.add(lines[j][2:].strip().strip("'\""))
                j += 1
            if lines[i].strip() != f"{field}:":
                raise ValueError(f"{field} is not a block list")
            new = [f"- {value}" for value in values if value not in present]
            lines[j:j] = new
            return "\n".join(lines)
        if key.lower() > field:
            insert_at = i
            break

    block = [f"{field}:"] + [f"- {value}" for value in values]
    lines[insert_at:insert_at] = block
    return "\n".join(lines)


_LAST_MODIFIED = re.compile(r"^last_modified_date:.*$", re.MULTILINE)


def set_last_modified(text: str, date: str) -> str:
    """Set ``last_modified_date`` (format 'YYYY-MM-DDT00:00:00Z') by text splice."""
    line = f"last_modified_date: '{date}T00:00:00Z'"
    if _LAST_MODIFIED.search(text):
        return _LAST_MODIFIED.sub(line, text, count=1)
    lines = text.split("\n")
    end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    insert_at = end
    for i in range(1, end):
        match = _TOP_LEVEL_KEY.match(lines[i])
        if match and match.group(1).lower() > "last_modified_date":
            insert_at = i
            break
    lines.insert(insert_at, line)
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# I/O
# ---------------------------------------------------------------------------

def load_registry(force_download: bool = False, path: pathlib.Path = CACHE_PATH) -> Dict:
    if force_download or not path.exists():
        print(f"Downloading {REGISTRY_URL} ...", flush=True)
        request = urllib.request.Request(REGISTRY_URL, headers={"User-Agent": USER_AGENT,
                                                                "Accept": "application/json"})
        with urllib.request.urlopen(request, timeout=HTTP_TIMEOUT) as response:
            payload = response.read()
        data = json.loads(payload)
        if not isinstance(data, dict) or len(data) < 1000:
            raise RuntimeError(f"Unexpected registry payload from {REGISTRY_URL}")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(payload)
    return json.loads(path.read_text(encoding="utf-8"))


def get_all_resource_files() -> List[pathlib.Path]:
    files = []
    for resource_dir in RESOURCE_DIRECTORY.iterdir():
        if resource_dir.is_dir():
            resource_file = resource_dir / f"{resource_dir.name}.md"
            if resource_file.exists():
                files.append(resource_file)
    return sorted(files)


def write_report(rows: List[Dict], path: pathlib.Path = REPORT_PATH) -> pathlib.Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = ["resource_id", "resource_name", "status", "prefix", "prefix_name",
                  "evidence", "homepage_url", "prefix_homepage", "semantic_farm_url"]
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, delimiter="\t",
                                lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    return path


def _report_row(resource: Dict, status: str, prefix: str, entry: Optional[Dict],
                evidence: List[str]) -> Dict:
    entry = entry or {}
    homepage = entry.get("homepage") or next(
        (rec.get("homepage") for key in SOURCE_KEYS
         if isinstance(rec := entry.get(key), dict) and rec.get("homepage")), "")
    name = entry.get("name") or next(
        (rec.get("name") for key in SOURCE_KEYS
         if isinstance(rec := entry.get(key), dict) and rec.get("name")), "")
    return {
        "resource_id": resource.get("id", ""),
        "resource_name": resource.get("name", ""),
        "status": status,
        "prefix": prefix,
        "prefix_name": name,
        "evidence": ",".join(evidence),
        "homepage_url": resource.get("homepage_url", ""),
        "prefix_homepage": homepage,
        "semantic_farm_url": PAGE_URL.format(prefix=prefix),
    }


def process_resource(resource: Dict, registry: Dict, indexes, include: Dict[str, List[str]],
                     exclude: Set[Tuple[str, str]]) -> Tuple[List[str], List[Dict]]:
    """
    Return (prefixes to add, report rows) for one resource.

    Prefixes already on the page are kept and never re-reported; new accepted
    or included prefixes are returned for appending. Nothing is ever removed.
    """
    rid = str(resource.get("id") or "")
    rows: List[Dict] = []

    existing = set(resource.get(FIELD) or [])
    for prefix in sorted(existing):
        if prefix not in registry:
            rows.append(_report_row(resource, "existing_not_in_registry", prefix, None, []))

    accepted: Set[str] = set()
    for prefix in include.get(rid, []):
        if prefix in registry:
            accepted.add(prefix)
        else:
            rows.append(_report_row(resource, "override_not_in_registry", prefix, None, []))

    for prefix in sorted(candidate_prefixes(resource, registry, *indexes)):
        if (rid, prefix) in exclude or prefix in accepted or prefix in existing:
            continue
        entry = registry[prefix]
        ok, evidence = accept_reasons(resource, prefix, entry)
        if ok and entry.get("deprecated"):
            rows.append(_report_row(resource, "deprecated", prefix, entry, evidence))
        elif ok:
            accepted.add(prefix)
        else:
            likely = {"homepage_host", "name"} <= set(evidence)
            status = "likely" if likely else "candidate"
            rows.append(_report_row(resource, status, prefix, entry, evidence))
    return sorted(accepted - existing), rows


def main() -> int:
    parser = argparse.ArgumentParser(description="Populate Semantic Farm prefixes in KG-Registry")
    parser.add_argument("--dry-run", action="store_true",
                        help="Show what would be changed without modifying files")
    parser.add_argument("--force-download", action="store_true",
                        help="Re-download the Semantic Farm registry even if cached")
    parser.add_argument("--resource", help="Process only a specific resource (by ID)")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")
    args = parser.parse_args()

    registry = load_registry(args.force_download)
    indexes = build_indexes(registry)
    include, exclude = load_overrides()

    files = get_all_resource_files()
    if args.resource:
        files = [f for f in files if f.parent.name == args.resource]
        if not files:
            print(f"ERROR: Resource '{args.resource}' not found")
            return 1

    print(f"Semantic Farm registry: {len(registry)} prefixes; "
          f"{'DRY RUN on' if args.dry_run else 'processing'} {len(files)} resource(s)")

    today = datetime.date.today().isoformat()
    written = 0
    rows: List[Dict] = []
    for path in files:
        resource = frontmatter.load(path).metadata
        prefixes, resource_rows = process_resource(resource, registry, indexes, include, exclude)
        rows.extend(resource_rows)
        if not prefixes:
            continue
        written += 1
        if args.verbose or args.dry_run:
            print(f"  {path.parent.name}: {', '.join(prefixes)}")
        if not args.dry_run:
            text = path.read_text(encoding="utf-8")
            text = splice_list_field(text, FIELD, prefixes)
            path.write_text(set_last_modified(text, today), encoding="utf-8")

    print(f"{'Would write' if args.dry_run else 'Wrote'} {FIELD} on {written} resource(s)")
    if not args.resource:
        order = {"likely": 0, "existing_not_in_registry": 1, "override_not_in_registry": 1,
                 "deprecated": 2, "candidate": 3}
        rows.sort(key=lambda row: (order.get(row["status"], 9), row["resource_id"], row["prefix"]))
        report = write_report(rows)
        print(f"{len(rows)} row(s) for review -> {report.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
