"""Tests for the Semantic Farm prefix sync (util/populate_semantic_farm_prefixes.py).

All tests run offline against a small hand-built registry, so the default test
run never touches the network.
"""

import frontmatter

from util.populate_semantic_farm_prefixes import (
    accept_reasons,
    build_indexes,
    candidate_prefixes,
    process_resource,
    splice_list_field,
    url_host,
)

REGISTRY = {
    "ctd.gene": {"prefix": "ctd.gene", "name": "CTD Gene", "homepage": "http://ctdbase.org/"},
    "ctd.chemical": {"prefix": "ctd.chemical", "homepage": "http://ctdbase.org/"},
    "go": {
        "prefix": "go",
        "obofoundry": {
            "prefix": "go",
            "name": "Gene Ontology",
            "homepage": "http://geneontology.org/",
        },
        "mappings": {"fairsharing": "FAIRsharing.6xq0ee"},
    },
    "geo": {
        "prefix": "geo",
        "name": "Gene Expression Omnibus",
        "homepage": "https://www.ncbi.nlm.nih.gov/geo/",
    },
    "clinvar.variation": {
        "prefix": "clinvar.variation",
        "name": "ClinVar Variation",
        "synonyms": ["ClinVar"],
        "homepage": "https://www.ncbi.nlm.nih.gov/clinvar/",
    },
    "gramene.growthstage": {
        "prefix": "gramene.growthstage",
        "name": "Cereal Plant Gross Anatomy",
        "homepage": "http://www.gramene.org/",
    },
    "bind": {"prefix": "bind", "name": "BIND", "homepage": "http://bind.ca", "deprecated": True},
}
INDEXES = build_indexes(REGISTRY)


def run(resource, include=None, exclude=None):
    return process_resource(resource, REGISTRY, INDEXES, include or {}, exclude or set())


def test_url_host_strips_www_and_port():
    assert url_host("https://www.CTDbase.org:443/about") == "ctdbase.org"
    assert url_host("ctdbase.org/x") == "ctdbase.org"
    assert url_host(None) == ""


def test_family_accepted_on_shared_host():
    resource = {"id": "ctd", "homepage_url": "https://ctdbase.org"}
    prefixes, rows = run(resource)
    assert prefixes == ["ctd.chemical", "ctd.gene"]
    assert rows == []


def test_family_accepted_on_name_when_host_is_generic():
    resource = {
        "id": "clinvar",
        "name": "ClinVar",
        "homepage_url": "https://www.ncbi.nlm.nih.gov/clinvar/",
    }
    prefixes, _ = run(resource)
    assert prefixes == ["clinvar.variation"]


def test_exact_id_accepted_via_obofoundry_record():
    resource = {
        "id": "go",
        "name": "GO",
        "collection": ["obo-foundry"],
        "homepage_url": "https://example.org",
    }
    ok, evidence = accept_reasons(resource, "go", REGISTRY["go"])
    assert ok and evidence[0] == "id" and "obofoundry" in evidence


def test_exact_id_without_corroboration_is_only_a_candidate():
    # KG-Registry 'geo' is the Geographical Entity Ontology, not NCBI GEO.
    resource = {
        "id": "geo",
        "name": "Geographical Entity Ontology",
        "homepage_url": "https://github.com/ufbmi/geographical-entity-ontology",
    }
    prefixes, rows = run(resource)
    assert prefixes == []
    assert [(r["prefix"], r["status"]) for r in rows] == [("geo", "candidate")]


def test_host_and_name_on_other_prefix_is_likely_not_written():
    resource = {
        "id": "gro",
        "name": "Cereal Plant Gross Anatomy",
        "homepage_url": "http://www.gramene.org/plant_ontology/",
    }
    prefixes, rows = run(resource)
    assert prefixes == []
    assert [(r["prefix"], r["status"]) for r in rows] == [("gramene.growthstage", "likely")]


def test_overrides_include_and_exclude():
    resource = {"id": "geo", "name": "Geographical Entity Ontology"}
    prefixes, rows = run(resource, exclude={("geo", "geo")})
    assert prefixes == [] and rows == []
    resource = {"id": "gene-expression-omnibus", "name": "GEO"}
    prefixes, _ = run(resource, include={"gene-expression-omnibus": ["geo"]})
    assert prefixes == ["geo"]


def test_fairsharing_match_on_any_prefix():
    resource = {"id": "gene-ontology", "fairsharing_id": "FAIRsharing.6xq0ee"}
    assert "go" in candidate_prefixes(resource, REGISTRY, *INDEXES)
    prefixes, _ = run(resource)
    assert prefixes == ["go"]


def test_deprecated_match_reported_not_written():
    resource = {"id": "bind", "homepage_url": "http://bind.ca"}
    prefixes, rows = run(resource)
    assert prefixes == []
    assert rows[0]["status"] == "deprecated"


def test_existing_values_kept_missing_ones_added_stale_reported():
    resource = {
        "id": "ctd",
        "homepage_url": "https://ctdbase.org",
        "semantic_farm_prefixes": ["ctd.gene", "ctd.gone"],
    }
    prefixes, rows = run(resource)
    assert prefixes == ["ctd.chemical"]
    assert [(r["prefix"], r["status"]) for r in rows] == [("ctd.gone", "existing_not_in_registry")]


PAGE = """---
activity_status: active
id: ctd
name: CTD
products:
- id: ctd.tsv
  name: x
rrid: SCR_006530
---
Body text.
"""


def test_splice_inserts_sorted_block_and_preserves_rest():
    out = splice_list_field(PAGE, "semantic_farm_prefixes", ["ctd.chemical", "ctd.gene"])
    assert out == PAGE.replace(
        "rrid: SCR_006530\n",
        "rrid: SCR_006530\nsemantic_farm_prefixes:\n- ctd.chemical\n- ctd.gene\n",
    )
    assert frontmatter.loads(out).metadata["semantic_farm_prefixes"] == ["ctd.chemical", "ctd.gene"]


def test_splice_is_idempotent_and_skips_empty():
    out = splice_list_field(PAGE, "semantic_farm_prefixes", ["ctd.gene"])
    assert splice_list_field(out, "semantic_farm_prefixes", ["ctd.gene"]) == out
    assert splice_list_field(PAGE, "semantic_farm_prefixes", []) == PAGE


def test_rerun_appends_new_prefixes_to_existing_block():
    out = splice_list_field(PAGE, "semantic_farm_prefixes", ["ctd.gene"])
    out = splice_list_field(out, "semantic_farm_prefixes", ["ctd.gene", "ctd.zzz"])
    assert "semantic_farm_prefixes:\n- ctd.gene\n- ctd.zzz\n---" in out
    assert out.count("ctd.gene") == 1


def test_include_override_applies_to_page_with_existing_field():
    resource = {
        "id": "ctd",
        "homepage_url": "https://ctdbase.org",
        "semantic_farm_prefixes": ["ctd.chemical", "ctd.gene"],
    }
    prefixes, rows = run(resource, include={"ctd": ["go"]})
    assert prefixes == ["go"] and rows == []


def test_resource_id_does_not_count_as_a_name():
    entry = {"prefix": "nif.cell", "name": "Something Else"}
    ok, evidence = accept_reasons({"id": "nif.cell", "name": "Neuron Types"}, "nif.cell", entry)
    assert not ok and evidence == ["id"]


def test_resource_name_may_match_a_prefix_spelling():
    entry = {"prefix": "swiss-model", "name": "SWISS-MODEL Repository"}
    _, evidence = accept_reasons({"id": "swissmodel", "name": "SWISS-MODEL"}, "swiss-model", entry)
    assert "name" in evidence


def test_exact_id_accepted_on_same_repository():
    entry = {
        "prefix": "chr",
        "name": "Chromosome Ontology",
        "repository": "https://github.com/monarch-initiative/monochrom",
    }
    resource = {
        "id": "chr",
        "name": "Monochrom Ontology",
        "repository": "https://github.com/Monarch-Initiative/monochrom.git/",
    }
    ok, evidence = accept_reasons(resource, "chr", entry)
    assert ok and "repository" in evidence


def test_acronym_equal_to_own_id_prefix_is_not_name_evidence():
    entry = {"prefix": "npo", "name": "NanoParticle Ontology"}
    resource = {"id": "npo", "name": "Neuron Phenotype Ontology", "synonyms": ["NPO"]}
    ok, evidence = accept_reasons(resource, "npo", entry)
    assert not ok and evidence == ["id"]


def test_set_last_modified_replaces_or_inserts():
    from util.populate_semantic_farm_prefixes import set_last_modified

    page = "---\nid: x\nlast_modified_date: '2025-01-01T00:00:00Z'\nname: X\n---\nbody\n"
    assert "last_modified_date: '2026-12-03T00:00:00Z'\nname" in set_last_modified(
        page, "2026-12-03"
    )
    bare = "---\nid: x\nname: X\n---\n"
    assert set_last_modified(bare, "2026-12-03") == (
        "---\nid: x\nlast_modified_date: '2026-12-03T00:00:00Z'\nname: X\n---\n"
    )
