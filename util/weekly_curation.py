#!/usr/bin/env python3
"""Choose pages for the weekly curation run, then check and assemble the results.

No model runs here. The agent's output reaches this script as files, and is
treated as data: pages that break a rule are left out and named in the pull
request instead of being committed.

    select     choose resource IDs at random
    collect    copy one agent's changed pages and report out of its checkout
    assemble   check every agent's pages, put the good ones in the working
               tree, generate their product pages, and write the PR text

See docs/automated-curation.md.
"""

import argparse
import csv
import json
import random
import re
import shutil
import subprocess  # noqa: S404
import sys
from datetime import date, timedelta
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Set, Tuple

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from util.curation_agent_tools import ID_PATTERN, probe_url, validate_page  # noqa: E402

BRANCH_PREFIX = "automated-curation/"
REPORT = Path(".curation/report.json")
PROBLEMS = Path("reports/curation_problems.tsv")
MAX_PAGES = 20
MAX_NEW_PAGES = 2
STATUSES = {"updated", "no_change", "blocked"}
# Nothing a resource page needs; all of it would run on the published site.
ACTIVE_CONTENT = re.compile(
    r"<\s*(?:script|iframe|object|embed)\b|\son\w+\s*=|javascript:|\{\{|\{%", re.I
)
FROZEN_KEYS = ("id", "category", "creation_date", "curators", "layout")


class PageError(ValueError):
    """A page breaks a rule and must not be committed."""


def resource_ids(root: Path) -> Set[str]:
    """Return the ID of every resource page."""
    return {p.parent.name for p in (root / "resource").glob("*/*.md") if p.stem == p.parent.name}


def split_page(text: str) -> Tuple[Dict[str, Any], str]:
    """Split a page into its metadata and Markdown body."""
    match = re.match(r"\A---\n(.*?\n)---[ \t]*(?:\n|\Z)(.*)\Z", text, re.S)
    if not match:
        raise PageError("the page has no YAML front matter")
    try:
        metadata = yaml.safe_load(match.group(1))
    except yaml.YAMLError as error:
        raise PageError(f"the front matter is not valid YAML: {error}") from error
    if not isinstance(metadata, dict):
        raise PageError("the front matter is not a mapping")
    return metadata, match.group(2)


# ---------------------------------------------------------------- select


def blocked_ids(root: Path) -> Set[str]:
    """Return the resources already logged as impossible to curate."""
    with open(root / PROBLEMS, encoding="utf-8", newline="") as handle:
        return {row["resource_id"] for row in csv.DictReader(handle, delimiter="\t")}


def ids_in_pull_requests(pulls: Iterable[Dict[str, Any]]) -> Set[str]:
    """Return pages being edited now, or already visited by an earlier weekly run."""
    found = set()
    for pull in pulls:
        if pull["state"] != "OPEN" and not pull["headRefName"].startswith(BRANCH_PREFIX):
            continue
        for changed in pull.get("files") or []:
            parts = Path(changed["path"]).parts
            if len(parts) == 3 and parts[0] == "resource" and parts[2] == f"{parts[1]}.md":
                found.add(parts[1])
    return found


def select_targets(
    known: Set[str], excluded: Set[str], count: int, seed: str, wanted: Optional[List[str]] = None
) -> List[str]:
    """Choose pages: the named ones if there are any, otherwise ``count`` at random."""
    if wanted:
        chosen = list(dict.fromkeys(wanted))
        unknown = [i for i in chosen if i not in known]
        if unknown:
            raise SystemExit(f"No resource page for: {', '.join(unknown)}")
    else:
        pool = sorted(known - excluded)
        chosen = random.Random(seed).sample(pool, min(max(count, 0), len(pool)))  # noqa: S311
    if not 1 <= len(chosen) <= MAX_PAGES:
        raise SystemExit(f"Choose between 1 and {MAX_PAGES} pages, not {len(chosen)}")
    return chosen


# --------------------------------------------------------------- collect


def collect(root: Path, out: Path) -> List[str]:
    """Copy changed or new resource pages, and the agent's report, into ``out``."""
    (out / "pages").mkdir(parents=True, exist_ok=True)
    status = _git(root, "status", "--porcelain", "-z", "--no-renames", "-uall", "--", "resource")
    copied = []
    for entry in filter(None, status.split("\0")):
        path = root / entry[3:]
        if (
            path.is_file()
            and not path.is_symlink()
            and path.stem == path.parent.name
            and path.suffix == ".md"
        ):
            shutil.copyfile(path, out / "pages" / path.name)
            copied.append(path.stem)
    if (root / REPORT).is_file():
        shutil.copyfile(root / REPORT, out / "report.json")
    return copied


# -------------------------------------------------------------- assemble


def _owned(product: Dict[str, Any], resource_id: str) -> bool:
    return str(product.get("id", "")).startswith(f"{resource_id}.")


def _managed_elsewhere(product: Dict[str, Any], resource_id: str) -> bool:
    """Say whether another page or a sync owns this product."""
    return not _owned(product, resource_id) or str(product.get("id")).endswith(".kg-bioportal")


def _sources(metadata: Dict[str, Any]) -> Set[str]:
    return {
        str(source.get("source") if isinstance(source, dict) else source)
        for product in metadata.get("products") or []
        for key in ("original_source", "secondary_source")
        for source in product.get(key) or []
    }


def check_page(
    resource_id: str, new: str, old: Optional[str], known: Set[str], today: date
) -> bool:
    """Check one page against its committed version (None if the page is new).

    Returns False when nothing but the date changed. Raises PageError when the
    page breaks a rule.
    """
    metadata, body = split_page(new)
    before, old_body = split_page(old) if old is not None else ({}, "")

    if metadata.get("id") != resource_id:
        raise PageError(f"its id is {metadata.get('id')!r}")
    products = metadata.get("products")
    if not isinstance(products, list) or not all(
        isinstance(p, dict) and p.get("id") for p in products
    ):
        raise PageError("its products are not a list of entries with IDs")
    if not any(_owned(p, resource_id) for p in products) and (
        old is None or any(_owned(p, resource_id) for p in before.get("products") or [])
    ):
        raise PageError("it has no product of its own")

    if old is not None:
        for key in FROZEN_KEYS:
            if metadata.get(key) != before.get(key):
                raise PageError(f"it changes `{key}`")
    elif metadata.get("curators") or "stub" in (metadata.get("domains") or []):
        raise PageError("a new page may not set `curators` or be a stub")

    foreign = [p for p in products if _managed_elsewhere(p, resource_id)]
    foreign_before = [p for p in before.get("products") or [] if _managed_elsewhere(p, resource_id)]
    if foreign != foreign_before:
        raise PageError("it changes products that another page or a sync maintains")

    unknown = sorted(
        s for s in _sources(metadata) - _sources(before) if s.split(".")[0] not in known
    )
    if unknown:
        raise PageError(f"it names sources that are not in the registry: {', '.join(unknown)}")

    if set(ACTIVE_CONTENT.findall(new)) - set(ACTIVE_CONTENT.findall(old or "")):
        raise PageError("it adds script or template code")

    def rest(meta: Dict[str, Any]) -> Dict[str, Any]:
        return {k: v for k, v in meta.items() if k != "last_modified_date"}

    if old is not None and rest(metadata) == rest(before) and body.strip() == old_body.strip():
        return False
    # A run can pass midnight, so yesterday is fine too.
    dates = {(today - timedelta(days=d)).isoformat() for d in (0, 1)}
    for key in (
        ("last_modified_date",) if old is not None else ("last_modified_date", "creation_date")
    ):
        if str(metadata.get(key))[:10] not in dates:
            raise PageError(f"its `{key}` is {metadata.get(key)!r}, not the date of this run")
    return True


def changed_urls(new: str, old: Optional[str]) -> List[str]:
    """Return the links a page adds, from the fields that hold links."""

    def links(text: Optional[str]) -> Set[str]:
        if text is None:
            return set()
        metadata = split_page(text)[0]
        entries = [metadata] + list(metadata.get("products") or [])
        keys = ("homepage_url", "repository", "product_url")
        return {str(e[k]) for e in entries for k in keys if e.get(k)}

    return sorted(links(new) - links(old))


def read_report(path: Path) -> Optional[Dict[str, Any]]:
    """Read an agent's report, or return None when it did not finish one."""
    try:
        report = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if not isinstance(report, dict) or report.get("status") not in STATUSES:
        return None
    return report


def plain(value: Any, limit: int = 600) -> str:
    """Make agent text safe for one line of a pull request.

    It cannot notify anyone, link or close an issue, or hide text in HTML.
    """
    text = " ".join(str(value).split())[:limit]
    text = text.replace("<", "&lt;").replace("|", "\\|")
    return re.sub(r"([@#])(?=\w)", "\\1\u200b", text)


def _bullets(values: Any) -> List[str]:
    return [f"- {plain(v)}" for v in values if v] if isinstance(values, list) else []


def build_body(results: List[Dict[str, Any]], run_url: str) -> str:
    """Write the pull request text from the per-resource results."""
    done = [r for r in results if r["outcome"] == "updated"]
    lines = ["Weekly automated curation. A person should review this before it is merged.", ""]
    lines += ["| Resource | Outcome |", "| --- | --- |"]
    lines += [f"| `{r['id']}` | {plain(r['detail'] or r['outcome'])} |" for r in results]
    for result in done:
        report = result["report"]
        lines += ["", f"### `{result['id']}`", "", plain(report.get("summary", ""), 1200), ""]
        lines += _bullets(report.get("changes"))
        if result["new_pages"]:
            lines += ["", "New pages: " + ", ".join(f"`{i}`" for i in result["new_pages"])]
        if _bullets(report.get("sources")):
            lines += ["", "Checked against:", ""] + _bullets(report.get("sources"))
    asks = []
    for result in results:
        report = result["report"] or {}
        asks += [f"- `{result['id']}`: {item[2:]}" for item in _bullets(report.get("please_check"))]
        asks += [f"- `{result['id']}`: {plain(item)}" for item in result["warnings"]]
    if asks:
        lines += ["", "### Please check", ""] + asks
    candidates = [c for r in results for c in _bullets((r["report"] or {}).get("candidates"))]
    if candidates:
        lines += ["", "### Possible new resources, not added", ""] + candidates
    lines += [
        "",
        "Product pages for the resources above are generated. Copies of their products on "
        "other pages are refreshed by the registry build after merging.",
        "",
        f"[Workflow run]({run_url})",
        "",
        "🤖 Generated with [Claude Code](https://claude.com/claude-code)",
    ]
    return "\n".join(lines) + "\n"


def _git(root: Path, *args: str) -> str:
    return subprocess.run(  # noqa: S603
        ["git", *args], cwd=root, check=True, capture_output=True, text=True  # noqa: S607
    ).stdout


def _page(root: Path, resource_id: str) -> Path:
    return root / "resource" / resource_id / f"{resource_id}.md"


def _failed(target: str, detail: str) -> Dict[str, Any]:
    """Return the result for a page that produced nothing usable."""
    return {
        "id": target,
        "report": None,
        "outcome": "failed",
        "detail": detail,
        "warnings": [],
        "new_pages": [],
        "pages": [],
    }


def _take_pages(
    root: Path, shard: Path, target: str, known: Set[str], today: date
) -> Dict[str, Any]:
    """Check one agent's pages and write the good ones into the working tree."""
    report = read_report(shard / "report.json")
    result = _failed(target, "the curation run did not finish; nothing was changed")
    result["report"] = report
    if report is None:
        return result
    found = {p.stem: p.read_text(encoding="utf-8") for p in sorted(shard.glob("pages/*.md"))}
    fresh = [i for i in found if i != target and i not in known and ID_PATTERN.fullmatch(i)]
    for other in sorted(set(found) - {target} - set(fresh)):
        result["warnings"].append(
            f"an edit to the page {other} was left out; this run covers {target} only"
        )
    for other in fresh[MAX_NEW_PAGES:]:
        result["warnings"].append(f"new page {other} was left out; the limit is {MAX_NEW_PAGES}")
    fresh = fresh[:MAX_NEW_PAGES]

    # New pages first, so the target can name them as sources.
    accepted: List[str] = []
    for resource_id in [*fresh, target]:
        if resource_id not in found:
            continue
        path = _page(root, resource_id)
        old = path.read_text(encoding="utf-8") if path.exists() else None
        try:
            if not check_page(
                resource_id, found[resource_id], old, known | set(accepted) | {resource_id}, today
            ):
                continue
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(found[resource_id], encoding="utf-8")
            if validate_page(resource_id) != 0:
                raise PageError("it does not pass validation")
        except Exception as error:  # put the page back whatever went wrong
            if old is not None:
                path.write_text(old, encoding="utf-8")
            elif path.exists():
                path.unlink()
                path.parent.rmdir()
            reason = (
                error if isinstance(error, PageError) else f"unreadable ({type(error).__name__})"
            )
            result["warnings"].append(f"changes to the page {resource_id} were left out: {reason}")
            continue
        accepted.append(resource_id)
        for url in changed_urls(found[resource_id], old):
            answer = probe_url(url)
            if answer["status"] != 200:
                result["warnings"].append(
                    f"{url} did not answer normally from GitHub ({answer['status'] or answer.get('error')})"
                )
    known.update(accepted)
    result["pages"] = accepted
    result["new_pages"] = [i for i in accepted if i != target]
    if accepted:
        result.update(outcome="updated", detail="updated")
    elif report["status"] == "blocked":
        problem = report.get("problem") if isinstance(report.get("problem"), dict) else {}
        result.update(
            outcome="blocked", detail=f"blocked: {problem.get('details', 'no reason given')}"
        )
    elif any("left out" in w for w in result["warnings"]):
        result.update(outcome="rejected", detail="changes were left out; see Please check")
    else:
        result.update(outcome="no_change", detail="checked; nothing needed changing")
    return result


def log_problem(root: Path, result: Dict[str, Any], today: date) -> None:
    """Add a blocked resource to the curation problems log."""
    problem = result["report"].get("problem")
    problem = problem if isinstance(problem, dict) else {}
    reason = re.sub(r"[^a-z_]", "", str(problem.get("reason", ""))) or "insufficient_info"
    details = plain(problem.get("details", "Automated curation could not complete this page."))
    path = root / PROBLEMS
    text = path.read_text(encoding="utf-8")
    row = "\t".join([result["id"], reason, details, today.isoformat()])
    path.write_text(text + ("" if text.endswith("\n") else "\n") + row + "\n", encoding="utf-8")


def generate_product_pages(root: Path, pages: Set[str]) -> None:
    """Run the registry's page generator and keep only these resources' product pages.

    The generator also refreshes copies and derived fields across the whole
    registry. That belongs to the build on main, so everything else is put back.
    """
    texts = {i: _page(root, i).read_text(encoding="utf-8") for i in pages}
    subprocess.run(  # noqa: S603
        ["make", "tmp/unsorted-resources.yml"], cwd=root, check=True  # noqa: S607
    )
    shutil.rmtree(root / "tmp", ignore_errors=True)
    status = _git(root, "status", "--porcelain", "-z", "--no-renames", "-uall", "--", "resource")
    for entry in filter(None, status.split("\0")):
        code, name = entry[:2], entry[3:]
        if Path(name).parts[1] in pages:
            continue
        if code == "??":
            (root / name).unlink()
        else:
            _git(root, "checkout", "HEAD", "--", name)
    for resource_id, text in texts.items():
        _page(root, resource_id).write_text(text, encoding="utf-8")


def assemble(root: Path, shards: Path, targets: List[str], today: date) -> List[Dict[str, Any]]:
    """Check every agent's work and leave the good part in the working tree."""
    known = resource_ids(root)
    results = []
    for target in targets:
        try:
            results.append(_take_pages(root, shards / f"curation-{target}", target, known, today))
        except Exception as error:  # one odd page must not lose the others
            results.append(
                _failed(
                    target, f"left out; its output could not be checked ({type(error).__name__})"
                )
            )
    pages = {i for r in results for i in r["pages"]}
    if pages:
        generate_product_pages(root, pages)
    for result in results:
        if result["outcome"] == "blocked":
            log_problem(root, result, today)
    return results


def main() -> int:
    """Run the command line."""
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    pick = commands.add_parser("select")
    pick.add_argument("--count", type=int, default=10)
    pick.add_argument("--seed", default=date.today().isoformat())
    pick.add_argument(
        "--ids", default="", help="curate these instead, separated by spaces or commas"
    )
    pick.add_argument(
        "--pulls", type=Path, help="`gh pr list --json state,headRefName,files` output"
    )
    gather = commands.add_parser("collect")
    gather.add_argument("--out", type=Path, required=True)
    build = commands.add_parser("assemble")
    build.add_argument("--shards", type=Path, required=True)
    build.add_argument("--targets", required=True, help="JSON list of the chosen IDs")
    build.add_argument("--run-url", default="")
    build.add_argument("--body", type=Path, required=True)
    args = parser.parse_args()

    if args.command == "select":
        pulls = json.loads(args.pulls.read_text(encoding="utf-8")) if args.pulls else []
        excluded = blocked_ids(ROOT) | ids_in_pull_requests(pulls)
        wanted = re.split(r"[\s,]+", args.ids.strip()) if args.ids.strip() else None
        print(
            json.dumps(select_targets(resource_ids(ROOT), excluded, args.count, args.seed, wanted))
        )
    elif args.command == "collect":
        print("collected:", ", ".join(collect(ROOT, args.out)) or "no pages")
    else:
        results = assemble(ROOT, args.shards, json.loads(args.targets), date.today())
        args.body.write_text(build_body(results, args.run_url), encoding="utf-8")
        for result in results:
            print(f"{result['id']}: {result['detail']}")
        if all(r["outcome"] == "failed" for r in results):
            print("::error::No curation run finished. See the curate jobs.")
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
