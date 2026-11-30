"""Test string coercion performed by extract-metadata validation."""

import tempfile
from pathlib import Path
from types import SimpleNamespace

import yaml


def test_validate_coerces_numeric_strings_and_writes_back(extract_metadata_module):
    mod = extract_metadata_module
    with tempfile.TemporaryDirectory() as td:
        # Create a resource-like directory and markdown file
        res_dir = Path(td) / "tmpres"
        res_dir.mkdir(parents=True, exist_ok=True)
        md_path = res_dir / "tmpres.md"

        md = """---
id: tmpresx
layout: resource_detail
name: Temp Resource
domains:
  - biomedical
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

        # Run validator (which should coerce and write back in-place)
        args = SimpleNamespace(files=[str(md_path)])
        mod.validate_markdown(args)

        # Read frontmatter back and assert types are strings
        text = md_path.read_text()
        parts = text.split("---")
        assert len(parts) >= 3, "Frontmatter missing"
        meta = yaml.safe_load(parts[1])

        # Publication year should be a string
        pubs = meta.get("publications", [])
        assert isinstance(pubs, list) and pubs, "Missing publications"
        assert isinstance(pubs[0]["year"], str)
        assert pubs[0]["year"] == "1990"

        # Product versions should be a list of strings
        prods = meta.get("products", [])
        assert isinstance(prods, list) and prods, "Missing products"
        versions = prods[0].get("versions")
        assert isinstance(versions, list)
        assert all(isinstance(v, str) for v in versions)
        assert versions == ["1", "2"]


def test_coercion_write_back_changes_only_the_coerced_line(extract_metadata_module):
    """A coerced value is spliced in; the rest of a hand-formatted page is untouched (#874)."""
    page = """---
id: tmpres
name: Temp Resource
description: A description wrapped by hand
  at a narrow width.
domains:
- biomedical
publications:
- id: https://doi.org/10.1000/xyz123
  title: Example Pub
  year: 1990
---

Content
"""
    with tempfile.TemporaryDirectory() as td:
        res_dir = Path(td) / "tmpres"
        res_dir.mkdir()
        md_path = res_dir / "tmpres.md"
        md_path.write_text(page)
        args = SimpleNamespace(
            files=[str(md_path)],
            skip_publication_reference_validation=True,
            no_reference_validation_cache=True,
            reference_validation_cache=None,
        )
        try:
            extract_metadata_module.validate_markdown(args)
        except SystemExit:
            pass
        assert md_path.read_text() == page.replace("year: 1990", "year: '1990'")
