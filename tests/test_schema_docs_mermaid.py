import re
from pathlib import Path


def test_scripts_include_loads_and_renders_mermaid_before_prism():
    scripts = Path("_includes/scripts.html").read_text(encoding="utf-8")

    mermaid_pos = scripts.find("mermaid.min.js")
    prism_pos = scripts.find("prism.min.js")

    assert "{% if page.mermaid %}" in scripts
    assert mermaid_pos != -1
    assert prism_pos != -1
    assert mermaid_pos < prism_pos
    assert "code.language-mermaid" in scripts
    assert "mermaid.initialize" in scripts
    assert "mermaid.run" in scripts


def test_head_include_styles_mermaid_containers():
    head = Path("_includes/head.html").read_text(encoding="utf-8")

    assert "{% if page.mermaid %}" in head
    assert ".mermaid svg" in head
    assert "overflow-wrap: normal;" in head


def test_makefile_schema_docs_strips_trailing_slash_in_href():
    makefile = Path("Makefile").read_text(encoding="utf-8")

    assert r'href "\1.html"' in makefile
    assert r's/href "..\/\([^"\/]*\)\/\?"/href "\1.html"/g' in makefile


def test_schema_docs_mermaid_blocks_have_frontmatter_and_valid_click_hrefs():
    schema_dir = Path("docs/schema")
    md_files = sorted(schema_dir.glob("*.md"))
    assert md_files

    for md_path in md_files:
        text = md_path.read_text(encoding="utf-8")
        if "```mermaid" in text:
            assert "mermaid: true" in text, f"{md_path} missing mermaid: true"
        broken_hrefs = re.findall(r'click\s+\S+\s+href\s+"[^"]*/\.html"', text)
        assert not broken_hrefs, f"{md_path} has broken hrefs: {broken_hrefs}"
