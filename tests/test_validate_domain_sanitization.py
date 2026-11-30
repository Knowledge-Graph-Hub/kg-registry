"""Test domain sanitization performed by extract-metadata validation."""

import tempfile
from pathlib import Path
from types import SimpleNamespace

import yaml


def test_invalid_domains_are_removed_and_valid_remain(extract_metadata_module):
    mod = extract_metadata_module
    with tempfile.TemporaryDirectory() as td:
        res_dir = Path(td) / "tmpres"
        res_dir.mkdir(parents=True, exist_ok=True)
        md_path = res_dir / "tmpres.md"

        md = """---
id: tmpresx
layout: resource_detail
name: Temp Resource
domains:
  - biomedical
  - potatosalad
  - genomics
publications:
  - title: Example Pub
    id: https://doi.org/10.1000/xyz123
    year: 1990
products:
  - name: Minimal Product
    versions: [1, 2]
---

Content
"""
        md_path.write_text(md)

        args = SimpleNamespace(files=[str(md_path)])
        mod.validate_markdown(args)

        text = md_path.read_text()
        parts = text.split("---")
        assert len(parts) >= 3
        meta = yaml.safe_load(parts[1])

        # Expect invalid domain removed, valid remain in original order minus invalids
        assert meta.get("domains") == ["biomedical", "genomics"]


# Hand-formatted page: column-0 lists and a description wrapped at a width a
# full re-dump would not choose. Only the bad domain line may change (#874).
HAND_PAGE = """---
id: tmpres
layout: resource_detail
name: Temp Resource
description: A description wrapped by hand
  at a narrow width.
domains:
- biomedical
- potatosalad
- genomics
products:
- category: Product
  id: tmpres.data
  name: Data
---

Content
"""


def _write_page(td, text, resource_id="tmpres"):
    res_dir = Path(td) / resource_id
    res_dir.mkdir(parents=True, exist_ok=True)
    md_path = res_dir / f"{resource_id}.md"
    md_path.write_text(text)
    return md_path


def _args(md_path, **kwargs):
    return SimpleNamespace(
        files=[str(md_path)],
        skip_publication_reference_validation=True,
        no_reference_validation_cache=True,
        reference_validation_cache=None,
        **kwargs,
    )


def _run(mod, args):
    try:
        mod.validate_markdown(args)
    except SystemExit:
        pass


def test_removal_is_warned_and_splices_only_the_bad_line(extract_metadata_module, capsys):
    with tempfile.TemporaryDirectory() as td:
        md_path = _write_page(td, HAND_PAGE)
        _run(extract_metadata_module, _args(md_path))

        assert md_path.read_text() == HAND_PAGE.replace("- potatosalad\n", "")
        err = capsys.readouterr().err
        assert "removed invalid domain 'potatosalad'" in err


def test_all_invalid_domains_is_an_error(extract_metadata_module, capsys):
    with tempfile.TemporaryDirectory() as td:
        page = HAND_PAGE.replace("- biomedical\n", "").replace("- genomics\n", "")
        md_path = _write_page(td, page)
        try:
            extract_metadata_module.validate_markdown(_args(md_path))
        except SystemExit as e:
            assert e.code == 1
        else:
            raise AssertionError("validate should fail when no valid domains remain")
        assert "no valid domains remain" in capsys.readouterr().err


def test_strict_domains_errors_and_leaves_page_alone(extract_metadata_module, capsys):
    with tempfile.TemporaryDirectory() as td:
        md_path = _write_page(td, HAND_PAGE)
        try:
            extract_metadata_module.validate_markdown(_args(md_path, strict_domains=True))
        except SystemExit as e:
            assert e.code == 1
        else:
            raise AssertionError("validate --strict-domains should fail on an invalid domain")

        assert md_path.read_text() == HAND_PAGE
        err = capsys.readouterr().err
        assert "'potatosalad' is not a DomainEnum value" in err
        assert "removed invalid domain" not in err
