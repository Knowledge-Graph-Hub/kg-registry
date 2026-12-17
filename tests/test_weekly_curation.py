"""Tests for choosing, checking and describing the weekly curation run."""

import json
import subprocess
from datetime import date
from pathlib import Path

import pytest
import yaml

from util import weekly_curation as wc

ROOT = Path(__file__).resolve().parents[1]
TODAY = date(2026, 12, 17)
KNOWN = {"demo", "other"}


def make_page(body="# Demo\n", **changes):
    """Build a small valid page."""
    metadata = {
        "id": "demo",
        "name": "Demo",
        "category": "DataSource",
        "layout": "resource_detail",
        "creation_date": "2025-01-01T00:00:00Z",
        "last_modified_date": "2025-01-01T00:00:00Z",
        "products": [
            {"id": "demo.data", "original_source": [{"source": "demo"}]},
            {"id": "demo.kg-bioportal", "name": "synced"},
            {"id": "other.graph", "name": "copy"},
        ],
    }
    metadata.update(changes)
    return f"---\n{yaml.dump(metadata, sort_keys=False)}---\n{body}"


def check(**changes):
    """Check an edited page that carries today's date."""
    page = make_page(**{"last_modified_date": "2026-12-17T00:00:00Z", **changes})
    return wc.check_page("demo", page, make_page(), KNOWN, TODAY)


def products(*replacements):
    """Return the page's products with some replaced by position."""
    result = yaml.safe_load(make_page().split("---\n")[1])["products"]
    for index, product in replacements:
        result[index] = product
    return result


def test_select_is_repeatable_and_honours_exclusions():
    """The same seed gives the same pages, and excluded pages never appear."""
    known = {f"r{i}" for i in range(50)}
    excluded = {f"r{i}" for i in range(30)}
    first = wc.select_targets(known, excluded, 10, "seed")
    assert first == wc.select_targets(known, excluded, 10, "seed")
    assert len(set(first)) == 10 and not set(first) & excluded


def test_select_named_pages():
    """Named pages win over exclusions, and unknown names stop the run."""
    assert wc.select_targets(KNOWN, {"demo"}, 10, "s", ["demo", "demo"]) == ["demo"]
    with pytest.raises(SystemExit):
        wc.select_targets(KNOWN, set(), 1, "s", ["missing"])


@pytest.mark.parametrize("count", [0, 21])
def test_select_rejects_bad_counts(count):
    """The batch stays between 1 and 20 pages."""
    with pytest.raises(SystemExit):
        wc.select_targets({f"r{i}" for i in range(50)}, set(), count, "s")


def test_ids_in_pull_requests():
    """Open pull requests and earlier weekly runs count; other closed ones do not."""

    def pull(state, branch, *paths):
        return {"state": state, "headRefName": branch, "files": [{"path": p} for p in paths]}

    found = wc.ids_in_pull_requests(
        [
            pull("OPEN", "someone", "resource/a/a.md", "resource/b/b.data.md", "README.md"),
            pull("MERGED", "automated-curation/x", "resource/c/c.md"),
            pull("MERGED", "someone-else", "resource/d/d.md"),
        ]
    )
    assert found == {"a", "c"}


def test_edit_is_accepted_and_date_only_is_not_a_change():
    """A real edit passes; a new date alone is no change."""
    assert check(name="Demo database") is True
    assert check(body="# New text\n") is True
    assert check() is False


@pytest.mark.parametrize(
    "changes, message",
    [
        ({"id": "other"}, "id is"),
        ({"category": "Aggregator"}, "category"),
        ({"creation_date": "2026-12-17T00:00:00Z"}, "creation_date"),
        ({"curators": ["someone"]}, "curators"),
        ({"name": "x", "last_modified_date": "2020-01-01T00:00:00Z"}, "date of this run"),
        ({"body": "<script>alert(1)</script>"}, "script"),
        ({"body": "{{ site.data }}"}, "script"),
        ({"products": []}, "product of its own"),
        ({"products": products((2, {"id": "other.graph", "name": "edited"}))}, "another page"),
        (
            {"products": products((1, {"id": "demo.kg-bioportal", "name": "edited"}))},
            "another page",
        ),
        ({"products": products()[:2]}, "another page"),
        (
            {
                "products": products(
                    (0, {"id": "demo.data", "original_source": [{"source": "nowhere"}]})
                )
            },
            "not in the registry",
        ),
    ],
)
def test_bad_edits_are_rejected(changes, message):
    """Each rule stops the page that breaks it."""
    with pytest.raises(wc.PageError, match=message):
        check(**changes)


def test_unreadable_page_is_rejected():
    """Text without front matter is an error, not a crash."""
    with pytest.raises(wc.PageError):
        wc.check_page("demo", "just text", make_page(), KNOWN, TODAY)


def test_report_must_be_complete(tmp_path):
    """A missing, broken or unknown report counts as an unfinished run."""
    path = tmp_path / "report.json"
    assert wc.read_report(path) is None
    for text in ("{", "[]", '{"status": "great"}'):
        path.write_text(text)
        assert wc.read_report(path) is None
    path.write_text('{"status": "updated"}')
    assert wc.read_report(path) == {"status": "updated"}


def test_agent_text_is_neutralised():
    """Agent text cannot notify people, link issues or hide in HTML."""
    text = wc.plain("thanks @someone\ncloses #12 <!-- hidden -->")
    assert "@someone" not in text and "#12" not in text and "<" not in text and "\n" not in text


@pytest.fixture
def repo(tmp_path, monkeypatch):
    """Make a small committed registry, with the network and site generator stubbed."""
    for resource_id in ("demo", "other"):
        (tmp_path / "resource" / resource_id).mkdir(parents=True)
    (tmp_path / "resource/demo/demo.md").write_text(make_page())
    (tmp_path / "resource/other/other.md").write_text(make_page(id="other"))
    (tmp_path / "reports").mkdir()
    (tmp_path / wc.PROBLEMS).write_text("resource_id\treason\tdetails\tdate_attempted\n")
    for command in (["init", "-q"], ["add", "."], ["commit", "-qm", "x"]):
        identity = ["-c", "user.name=t", "-c", "user.email=t@example.org"]
        subprocess.run(["git", *identity, *command], cwd=tmp_path, check=True)
    monkeypatch.setattr(wc, "validate_page", lambda _id: 0)
    monkeypatch.setattr(wc, "probe_url", lambda url: {"status": 200})
    monkeypatch.setattr(wc, "generate_product_pages", lambda root, pages: None)
    return tmp_path


def shard(tmp_path, target, report, **pages):
    """Write one agent's output."""
    out = tmp_path / "shards" / f"curation-{target}"
    (out / "pages").mkdir(parents=True)
    if report:
        (out / "report.json").write_text(json.dumps(report))
    for name, text in pages.items():
        (out / "pages" / f"{name}.md").write_text(text)
    return tmp_path / "shards"


def test_assemble_keeps_good_pages_only(repo):
    """The target and a new page get in; an edit to another resource does not."""
    stamp = "2026-12-17T00:00:00Z"
    fresh = [{"id": "fresh.data", "original_source": [{"source": "fresh"}]}]
    shards = shard(
        repo,
        "demo",
        {"status": "updated", "summary": "Better."},
        demo=make_page(name="Better", last_modified_date=stamp),
        other=make_page(id="other", name="Sneaky", last_modified_date=stamp),
        fresh=make_page(id="fresh", creation_date=stamp, last_modified_date=stamp, products=fresh),
    )
    results = wc.assemble(repo, shards, ["demo", "other"], TODAY)
    assert [r["outcome"] for r in results] == ["updated", "failed"]
    assert results[0]["new_pages"] == ["fresh"]
    assert "Better" in (repo / "resource/demo/demo.md").read_text()
    assert "Sneaky" not in (repo / "resource/other/other.md").read_text()
    body = wc.build_body(results, "https://example.org/run")
    assert "`fresh`" in body and "page other was left out" in body


def test_assemble_restores_a_page_that_fails_validation(repo, monkeypatch):
    """A page the validator refuses leaves the committed version in place."""
    monkeypatch.setattr(wc, "validate_page", lambda _id: 1)
    edited = make_page(name="Better", last_modified_date="2026-12-17T00:00:00Z")
    shards = shard(repo, "demo", {"status": "updated"}, demo=edited)
    result = wc.assemble(repo, shards, ["demo"], TODAY)[0]
    assert result["outcome"] == "rejected"
    assert (repo / "resource/demo/demo.md").read_text() == make_page()


def test_one_odd_page_does_not_lose_the_others(repo):
    """Output nobody foresaw costs only its own page."""
    stamp = "2026-12-17T00:00:00Z"
    odd = [{"id": "other.x", "original_source": 5}]
    shards = shard(
        repo,
        "other",
        {"status": "updated"},
        other=make_page(id="other", last_modified_date=stamp, products=odd),
    )
    shard(
        repo,
        "demo",
        {"status": "updated"},
        demo=make_page(name="Better", last_modified_date=stamp),
    )
    (repo / "resource/broken").mkdir()
    (repo / "resource/broken/broken.md").write_text("---\nid: broken\n---\n")
    broken = make_page(id="broken", products=[{"id": "other.graph"}])
    shard(repo, "broken", {"status": "updated"}, broken=broken)
    results = wc.assemble(repo, shards, ["other", "broken", "demo"], TODAY)
    assert [r["outcome"] for r in results] == ["rejected", "rejected", "updated"]
    assert (repo / "resource/other/other.md").read_text() == make_page(id="other")


def test_blocked_page_is_logged(repo):
    """A blocked resource goes into the problems log and is excluded next time."""
    problem = {"reason": "no_homepage", "details": "Gone\tand\nunknown."}
    shards = shard(repo, "demo", {"status": "blocked", "problem": problem})
    assert wc.assemble(repo, shards, ["demo"], TODAY)[0]["outcome"] == "blocked"
    last = (repo / wc.PROBLEMS).read_text().splitlines()[-1]
    assert last == "demo\tno_homepage\tGone and unknown.\t2026-12-17"
    assert wc.blocked_ids(repo) == {"demo"}


def test_collect_takes_resource_pages_only(repo):
    """Product pages and other files stay behind."""
    (repo / "resource/demo/demo.md").write_text(make_page(name="Better"))
    (repo / "resource/demo/demo.data.md").write_text("generated")
    (repo / "resource/fresh").mkdir()
    (repo / "resource/fresh/fresh.md").write_text("new")
    assert sorted(wc.collect(repo, repo / "out")) == ["demo", "fresh"]


def test_workflow_keeps_credentials_apart():
    """The job that runs the model must not see a credential that can write."""
    text = (ROOT / ".github/workflows/weekly-curation.yml").read_text()
    jobs = yaml.safe_load(text)["jobs"]
    assert jobs["curate"]["permissions"] == {"contents": "read"}
    assert "PAT_FOR_PR" not in json.dumps(jobs["curate"])
    assert "ANTHROPIC_API_KEY" not in json.dumps(jobs["publish"])
    for job in jobs.values():
        for step in job["steps"]:
            if "actions/checkout" in step.get("uses", ""):
                assert step["with"]["persist-credentials"] is False
