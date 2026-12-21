"""Tests for Translator release synchronization."""

import json
from datetime import datetime, timedelta, timezone

from util.sync_translator import TranslatorSync


def test_build_product_uses_latest_url_and_concrete_versions():
    syncer = TranslatorSync(cache_ttl_hours=1)
    product = syncer.build_product(
        release_key="bindingdb",
        summary={
            "release_version": "2026_03_06",
            "build_version": "bindingdb_202603_2f3418c8_2025sep1_4.3.6",
            "source_version": "202603",
            "biolink_version": "4.3.6",
            "node_norm_version": "2025sep1",
        },
        graph_metadata={
            "version": "bindingdb_202603_2f3418c8_2025sep1_4.3.6",
            "license": "MIT",
            "schema": {
                "nodes_summary": {"total_count": 736988},
                "edges_summary": {"total_count": 1045781},
            },
            "isBasedOn": [{"id": "bindingdb"}],
        },
    )

    assert product["id"] == "translator.bindingdb.graph"
    assert product["name"] == "Translator BindingDB KGX Graph"
    assert product["format"] == "kgx-jsonl"
    assert product["product_url"] == "https://kgx-storage.ci.transltr.io/releases/bindingdb/latest/"
    assert product["latest_version"] == "2026_03_06"
    assert product["versions"] == [
        "2026_03_06",
        "bindingdb_202603_2f3418c8_2025sep1_4.3.6",
    ]
    assert product["original_source"] == [
        {"source": "bindingdb", "relation_type": "prov:hadPrimarySource"},
        {"source": "translator", "relation_type": "prov:hadPrimarySource"},
        {"source": "node-normalizer", "relation_type": "prov:wasInfluencedBy"},
    ]
    assert "secondary_source" not in product
    assert product["node_count"] == 736988
    assert product["edge_count"] == 1045781
    assert product["compatibility"] == [{"standard": "biolink", "version": "4.3.6"}]
    assert product["license"] == {
        "id": "https://opensource.org/license/mit/",
        "label": "MIT",
    }


def test_build_product_maps_translator_aggregate_sources_to_registry_ids():
    syncer = TranslatorSync(cache_ttl_hours=1)
    product = syncer.build_product(
        release_key="translator_kg",
        summary={
            "release_version": "2026_03_27",
            "build_version": "2026_03_27",
            "biolink_version": "4.3.6",
            "node_norm_version": "2025sep1",
        },
        graph_metadata={
            "version": "2026_03_27",
            "schema": {
                "nodes_summary": {"total_count": 1696790},
                "edges_summary": {"total_count": 29243943},
            },
            "isBasedOn": [
                {"id": "alliance"},
                {"id": "dakp"},
                {"id": "drug_rep_hub"},
                {"id": "go_cam"},
                {"id": "hpoa"},
                {"id": "icees"},
                {"id": "ncbi_gene"},
                {"id": "tmkp"},
            ],
        },
    )

    assert product["id"] == "translator.translator_kg.graph"
    assert product["name"] == "Translator Aggregate KGX Graph"
    assert product["original_source"] == [
        {"source": "alliance", "relation_type": "prov:hadPrimarySource"},
        {"source": "drug-approvals-kp", "relation_type": "prov:hadPrimarySource"},
        {"source": "repohub", "relation_type": "prov:hadPrimarySource"},
        {"source": "go-cam", "relation_type": "prov:hadPrimarySource"},
        {"source": "hp", "relation_type": "prov:hadPrimarySource"},
        {"source": "icees-kg", "relation_type": "prov:hadPrimarySource"},
        {"source": "ncbigene", "relation_type": "prov:hadPrimarySource"},
        {"source": "text-mining-kp", "relation_type": "prov:hadPrimarySource"},
        {"source": "translator", "relation_type": "prov:hadPrimarySource"},
        {"source": "node-normalizer", "relation_type": "prov:wasInfluencedBy"},
    ]
    assert product["latest_version"] == "2026_03_27"
    assert product["versions"] == ["2026_03_27"]


def _current_format_record(release_key, sources):
    """Build a record shaped like the 2026-10 release metadata."""
    return {
        "release_key": release_key,
        "summary": {
            "release_version": "1.0.2",
            "build_version": f"{release_key}_build",
            "source_version": "2026.3.1",
            "biolink_version": "4.4.4",
            "babel_version": "2025sep1",
        },
        "graph_metadata": {
            "version": "1.0.2",
            "license": "",
            "translator:biolinkVersion": "4.4.4",
            "translator:babelVersion": "2025sep1",
            "isBasedOn": sources,
        },
    }


def test_build_product_reads_current_metadata_format():
    syncer = TranslatorSync(cache_ttl_hours=1)
    record = _current_format_record(
        "gtopdb",
        [
            {
                "identifier": "gtopdb",
                "license": {
                    "license_name": "Creative Commons Attribution 4.0 International (CC BY 4.0)",
                    "license_url": "https://creativecommons.org/licenses/by/4.0/legalcode",
                },
            }
        ],
    )
    product = syncer.build_product(**record)

    assert product["original_source"][0]["source"] == "gtopdb"
    assert product["license"] == {
        "id": "https://creativecommons.org/licenses/by/4.0/",
        "label": "CC BY 4.0",
    }
    assert (
        "source version 2026.3.1; Biolink 4.4.4; Node Normalizer data 2025sep1"
        in product["description"]
    )
    assert product["versions"] == ["1.0.2", "gtopdb_build"]


def test_license_is_omitted_when_source_terms_are_unclear_or_mixed():
    syncer = TranslatorSync(cache_ttl_hours=1)
    cc0 = {
        "license_name": "CC0",
        "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
    }
    unclear = [
        "Free text about terms",
        {"license_name": "CC BY 4.0"},
        {"license_url": cc0["license_url"]},
        {"license_name": "Two", "license_url": "https://example.org/a, https://example.org/b"},
    ]
    for value in unclear:
        assert syncer._license_for_product({"isBasedOn": [{"license": value}]}) is None

    mixed = {"isBasedOn": [{"license": cc0}, {"license": cc0}]}
    assert syncer._license_for_product(mixed) is None


def test_open_aggregate_is_described_as_an_aggregate():
    syncer = TranslatorSync(cache_ttl_hours=1)
    record = _current_format_record(
        "translator_kg_open", [{"identifier": "alliance"}, {"identifier": "geneticskp"}]
    )
    product = syncer.build_product(**record)

    assert product["name"] == "Translator Open Aggregate KGX Graph"
    assert "combining 2 Translator release sources" in product["description"]
    assert "restrictive licenses" in product["description"]
    assert product["original_source"][1]["source"] == "genetics-kp"


def test_build_products_keeps_products_owned_by_other_resources():
    syncer = TranslatorSync(cache_ttl_hours=1)
    foreign = {"id": "retriever.api", "name": "Retriever TRAPI API"}
    existing = {"products": [{"id": "translator.gone.graph", "name": "Gone"}, foreign]}
    products = syncer.build_products(
        [_current_format_record("alliance", [{"identifier": "alliance"}])], existing
    )

    assert [product["id"] for product in products] == ["translator.alliance.graph", "retriever.api"]
    assert products[1] == foreign


# ------------------------------------------------------------------------ cache


def _cache_syncer(tmp_path):
    syncer = TranslatorSync(cache_ttl_hours=24)
    syncer.cache_dir = tmp_path
    syncer.cache_file = tmp_path / "translator_release_cache.json"
    return syncer


def _hours_ago(hours):
    stamp = datetime.now(timezone.utc) - timedelta(hours=hours)
    return stamp.strftime("%Y-%m-%dT%H:%M:%SZ")


RELEASES = [{"release_key": "bindingdb", "summary": {}, "graph_metadata": {}}]


def test_cache_in_old_list_format_counts_as_expired(tmp_path):
    syncer = _cache_syncer(tmp_path)
    syncer.cache_file.write_text(json.dumps(RELEASES))
    assert syncer._is_cache_valid() is False
    assert syncer._load_from_cache() == RELEASES


def test_cache_freshness_uses_recorded_fetch_time_not_mtime(tmp_path):
    syncer = _cache_syncer(tmp_path)
    syncer.cache_file.write_text(
        json.dumps({"fetched_at": _hours_ago(24 * 30), "releases": RELEASES})
    )
    assert syncer._is_cache_valid() is False

    syncer.cache_file.write_text(json.dumps({"fetched_at": _hours_ago(1), "releases": RELEASES}))
    assert syncer._is_cache_valid() is True


def test_save_records_fetch_time_and_round_trips(tmp_path):
    syncer = _cache_syncer(tmp_path)
    syncer._save_to_cache(RELEASES)
    saved = json.loads(syncer.cache_file.read_text())
    assert saved["fetched_at"]
    assert saved["source"] == syncer.SUMMARY_URL
    assert syncer._is_cache_valid() is True
    assert syncer._load_from_cache() == RELEASES
