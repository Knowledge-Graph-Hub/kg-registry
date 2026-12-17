#!/usr/bin/env python3
"""The only commands the weekly curation agent may run.

The agent reads web pages nobody here controls, so it gets no general shell,
no ``curl`` and no ``uv run``. It gets this script, which can do two things:

    check-url URL [--text N]   report what a URL returns, optionally with its
                               first N characters of text
    validate ID                cache publication references for a resource
                               page and validate it

See docs/automated-curation.md.
"""

import argparse
import re
import subprocess  # noqa: S404
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Dict
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
ID_PATTERN = re.compile(r"[a-z0-9][a-z0-9_-]*")
USER_AGENT = "Mozilla/5.0 (compatible; kg-registry-link-check)"
MAX_TEXT = 20000


def probe_url(url: str, text: int = 0, timeout: int = 30) -> Dict[str, Any]:
    """Return what a URL answers, reading at most ``text`` characters of it.

    ``status`` is an HTTP code, 200 for an FTP file that opens, or None when
    nothing answered (``error`` then says why).
    """
    result: Dict[str, Any] = {"url": url, "status": None}
    if urlsplit(url).scheme not in {"http", "https", "ftp"}:
        result["error"] = "only http, https and ftp URLs are supported"
        return result
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        # A GET whose body is not read: many data hosts answer HEAD wrongly.
        with urllib.request.urlopen(request, timeout=timeout) as response:  # noqa: S310
            result["status"] = getattr(response, "status", None) or 200
            result["final_url"] = response.geturl()
            for header in ("Content-Type", "Content-Length", "Last-Modified"):
                if response.headers.get(header):
                    result[header.lower()] = response.headers[header]
            if text:
                body = response.read(min(text, MAX_TEXT) * 4)
                result["text"] = body.decode("utf-8", "replace")[: min(text, MAX_TEXT)]
    except urllib.error.HTTPError as error:
        result["status"] = error.code
        result["error"] = str(error.reason)
    except Exception as error:  # a dead host can fail in many ways
        result["error"] = f"{type(error).__name__}: {error}"
    return result


def validate_page(resource_id: str) -> int:
    """Validate one resource page, fetching any publication reference not yet cached."""
    page = Path("resource") / resource_id / f"{resource_id}.md"
    if not ID_PATTERN.fullmatch(resource_id) or not (ROOT / page).is_file():
        print(f"No resource page for {resource_id!r}")
        return 2
    command = [
        sys.executable,
        "util/extract-metadata.py",
        "validate",
        "--strict-domains",
        "--fetch-publication-references",
        str(page),
    ]
    code = subprocess.run(command, cwd=ROOT).returncode  # noqa: S603
    print(f"{page}: {'valid' if code == 0 else 'NOT valid'}", flush=True)
    return code


def main() -> int:
    """Run the command line."""
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    check = commands.add_parser("check-url")
    check.add_argument("url")
    check.add_argument("--text", type=int, default=0)
    commands.add_parser("validate").add_argument("resource_id")
    args = parser.parse_args()
    if args.command == "validate":
        return validate_page(args.resource_id)
    result = probe_url(args.url, args.text)
    for key, value in result.items():
        print(f"{key}: {value}")
    return 0 if result["status"] and result["status"] < 400 else 1


if __name__ == "__main__":
    sys.exit(main())
