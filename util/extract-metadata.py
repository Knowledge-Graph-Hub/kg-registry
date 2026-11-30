#!/usr/bin/env python3

import argparse
import csv
from html import parser
import sys
import pathlib
import datetime
import json
import os

import frontmatter
import yaml

from copy import deepcopy
from frontmatter.util import u
from functools import lru_cache
from linkml.validator import Validator
from linkml.validator.plugins import JsonschemaValidationPlugin
from linkml_runtime.linkml_model.meta import SchemaDefinition
from linkml_runtime.loaders import yaml_loader
from linkml_runtime.utils.schemaview import SchemaView
from yaml.parser import ParserError
from ruamel.yaml import YAML
from ruamel.yaml.compat import StringIO
from ruamel.yaml.scalarstring import DoubleQuotedScalarString as DQ
from ruamel.yaml.scanner import ScannerError
from yamllint import config, linter

try:
    from util.common import dump_frontmatter_text
    from util.frontmatter_patch import write_frontmatter_minimal
    from util.source_associations import (
        ensure_direct_product_primary_source,
        iter_source_ids,
        resource_owns_product,
        source_resource_id,
    )
    from util.license_inference import apply_inferred_licenses
    from util.reference_validation import (
        DEFAULT_VALIDATION_CACHE_PATH,
        env_flag,
        load_validation_cache,
        save_validation_cache,
        validate_publication_references,
    )
except ModuleNotFoundError:
    from common import dump_frontmatter_text
    from frontmatter_patch import write_frontmatter_minimal
    from source_associations import (
        ensure_direct_product_primary_source,
        iter_source_ids,
        resource_owns_product,
        source_resource_id,
    )
    from license_inference import apply_inferred_licenses
    from reference_validation import (
        DEFAULT_VALIDATION_CACHE_PATH,
        env_flag,
        load_validation_cache,
        save_validation_cache,
        validate_publication_references,
    )

__author__ = "cjm"
HERE = pathlib.Path(__file__).parent.resolve()
ROOT = HERE.parent.resolve()
SOURCE_SCHEMA_PATH = ROOT.joinpath(
    "src", "kg_registry", "kg_registry_schema", "schema", "kg_registry_schema_all.yaml")
SCHEMA_PATH = ROOT.joinpath("src", "kg_registry", "kg_registry_schema", "kg_registry_schema.json")

# Ensure local src is importable for generated datamodel imports
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

# Check if parallel loading is enabled (default: no).
# Threaded frontmatter parsing is often slower than sequential loading on local
# and CI builds, so keep it opt-in.
PARALLEL_LOADING = os.environ.get("PARALLEL_LOADING", "no").lower() in ("yes", "true", "1")
PARALLEL_WORKERS = int(os.environ.get("PARALLEL_WORKERS", "10"))


@lru_cache(maxsize=1)
def get_schema_validator():
    """
    Build the LinkML validator for the combined schema, once per process.

    This mirrors what `linkml.validator.validate()` does internally, but that
    helper reloads the schema and re-materializes the JSON Schema on every call.
    Validating ~1000 resources that way costs ~0.8s each; reusing one validator
    brings it down to ~0.03s each.
    """
    schema = yaml_loader.load(str(SOURCE_SCHEMA_PATH), target_class=SchemaDefinition)
    return Validator(schema, validation_plugins=[JsonschemaValidationPlugin(closed=True)])


@lru_cache(maxsize=1)
def get_schema_view():
    """Load a SchemaView over the combined schema, once per process."""
    return SchemaView(str(SOURCE_SCHEMA_PATH))


def check_category_classes(obj, target_class, path=""):
    """
    Check that every `category` value names a class the schema allows there.

    The schema says `category` "should be identical to its class name", but the
    slot is a plain string and `designates_type` is off, so the JSON Schema
    validation accepts any text. This walks the object alongside the schema:
    the root must be `target_class` or one of its descendants, and each nested
    object under a slot with a class range must be that range or one of its
    descendants. Returns a list of error strings.
    """
    sv = get_schema_view()
    errors = []
    if not isinstance(obj, dict):
        return errors

    allowed = sv.class_descendants(target_class)
    category = obj.get("category")
    effective_class = target_class
    if category is not None and "category" in sv.class_slots(target_class):
        if category in allowed:
            effective_class = category
        else:
            where = f"{path}.category" if path else "category"
            errors.append(
                f"{where}: '{category}' is not a {target_class} class "
                f"(expected one of: {', '.join(sorted(allowed))})"
            )

    for slot_name in sv.class_slots(effective_class):
        slot = sv.induced_slot(slot_name, effective_class)
        if slot.range not in sv.all_classes():
            continue
        value = obj.get(slot_name)
        if value is None:
            continue
        child_path = f"{path}.{slot_name}" if path else slot_name
        if isinstance(value, list):
            for index, item in enumerate(value):
                errors.extend(check_category_classes(item, slot.range, f"{child_path}[{index}]"))
        else:
            errors.extend(check_category_classes(value, slot.range, child_path))
    return errors


def check_domain_parents(obj):
    """
    Check that every specific domain is accompanied by its broader domain.

    DomainEnum is a two-level hierarchy: a specific value (e.g.
    "neurodegenerative disease") names its broader value ("neuroscience") with
    `is_a`. Pages list both, so filters and comparisons on the broad domain
    still find the resource. Returns a list of error strings.
    """
    if not isinstance(obj, dict) or not isinstance(obj.get("domains"), list):
        return []
    permissible = get_schema_view().get_enum("DomainEnum").permissible_values
    listed = set(obj["domains"])
    errors = []
    for domain in obj["domains"]:
        pv = permissible.get(domain)
        parent = pv.is_a if pv is not None else None
        if parent and parent not in listed:
            errors.append(f"domains: '{domain}' is a '{parent}' domain, so '{parent}' must also be listed")
    return errors


def main():
    parser = argparse.ArgumentParser(
        description="Helper utils for KG-Registry",
        formatter_class=argparse.RawTextHelpFormatter,
        fromfile_prefix_chars="@",
    )

    subparsers = parser.add_subparsers(dest="subcommand", help="sub-command help")

    # SUBCOMMAND
    parser_n = subparsers.add_parser("validate", help="validate yaml inside md")
    parser_n.set_defaults(function=validate_markdown)
    parser_n.add_argument("files", nargs="*")
    parser_n.add_argument(
        "--reference-cache-dir",
        help="Directory containing linkml-reference-validator cache files.",
    )
    parser_n.add_argument(
        "--reference-validator-config",
        help="Path to a linkml-reference-validator config file.",
    )
    parser_n.add_argument(
        "--fetch-publication-references",
        action="store_true",
        help="Fetch missing publication references into the cache before comparison.",
    )
    parser_n.add_argument(
        "--require-publication-reference-cache",
        action="store_true",
        help="Fail validation when a publication reference has no cache file.",
    )
    parser_n.add_argument(
        "--skip-publication-reference-validation",
        action="store_true",
        help="Skip cache-backed publication metadata validation.",
    )
    parser_n.add_argument(
        "--reference-validation-cache",
        default=str(ROOT / DEFAULT_VALIDATION_CACHE_PATH),
        help="Path to the publication validation status cache.",
    )
    parser_n.add_argument(
        "--no-reference-validation-cache",
        action="store_true",
        help="Do not reuse cached publication validation results.",
    )
    parser_n.add_argument(
        "--remove-invalid-publications",
        action="store_true",
        help="Remove publication entries with hard metadata mismatches from Resource pages.",
    )
    parser_n.add_argument(
        "--warn-publication-reference-validation",
        action="store_true",
        help="Report publication reference validation errors as warnings instead of failing.",
    )
    parser_n.add_argument(
        "--strict-domains",
        action="store_true",
        help="Fail on domains that are not DomainEnum values instead of removing them.",
    )
    parser_n = subparsers.add_parser(
        "prettify", help="prettify YAML block in registry Markdown files"
    )
    parser_n.set_defaults(function=prettify)
    parser_n.add_argument("files", nargs="*")
    # SUBCOMMAND
    parser_n = subparsers.add_parser("concat", help="concat resource yamls")
    parser_n.add_argument("-i", "--include", help="yaml file to include for header")
    parser_n.add_argument("-o", "--output", help="output yaml file")
    parser_n.set_defaults(function=concat_resource_yaml)
    parser_n.add_argument("files", nargs="*")

    args = parser.parse_args()

    func = args.function
    func(args)


class CustomRuamelYAMLHandler(frontmatter.YAMLHandler):
    def __init__(self):
        self.myyaml = YAML()
        self.myyaml.default_flow_style = False
        self.myyaml.allow_duplicate_keys = True
        self.myyaml.indent(mapping=2, sequence=4, offset=2)
        self.myyaml.preserve_quotes = True
        self.myyaml.width = 1500
        # self.myyaml.explicit_start = True
        super().__init__()

    def load(self, fm, **kwargs):
        return self.myyaml.load(fm, **kwargs)

    def export(self, metadata, **kwargs):
        stream = StringIO()
        self.myyaml.dump(data=metadata, stream=stream)
        metadata = stream.getvalue()
        metadata = metadata[:-1]
        return u(metadata)


def prettify(args):
    for file in args.files:
        # Same snapshot hazard as validate_markdown: the list can name a page the
        # concat reaped earlier in this build.
        if not os.path.exists(file):
            print(f"Skipping {file}: no longer present, removed earlier in this build")
            continue

        handler = CustomRuamelYAMLHandler()
        text = frontmatter.load(file, handler=handler)
        file_obj = open(file, "w", encoding="utf-8")
        file_obj.write(dump_frontmatter_text(text, handler))
        file_obj.close()
        file_obj = open(file, "a", encoding="utf-8")
        file_obj.write("\n")
        file_obj.close()


def validate_markdown(args):
    """
    Ensure the yaml encoded inside a YAML file is syntactically valid.

    First attempt to strip the yaml from the .md file, second use the standard python yaml parser
    to parse the embedded yaml. If it can't be passed then an error will be thrown and a stack
    trace shown.

    This also uses the LinkML schema to validate the yaml.
    """

    errs = []
    warn = []
    validation_cache_path = getattr(args, "reference_validation_cache", None)
    use_reference_validation_cache = not getattr(args, "no_reference_validation_cache", False)
    validation_cache_data = (
        load_validation_cache(validation_cache_path)
        if use_reference_validation_cache and validation_cache_path
        else None
    )
    for fn in args.files:
        # The file list is a snapshot taken before the build ran, so it can name
        # a page the concat has since reaped (remove_stale_product_pages deletes
        # the page for a product its resource no longer lists). Validating a path
        # that is gone on purpose is not a failure, so skip it.
        if not os.path.exists(fn):
            print(f"Skipping {fn}: no longer present, removed earlier in this build")
            continue

        # Check to see if we can parse the yaml frontmatter first
        if not frontmatter.check(fn):
            errs.append("%s does not contain frontmatter" % (fn))

        # Load with ruamel handler so we can preserve/emit quotes
        handler = CustomRuamelYAMLHandler()
        try:
            post = frontmatter.load(fn, handler=handler)
        except (ScannerError, ParserError) as e:
            print(f"ERROR: Failed to parse YAML in {fn}: {e}")
            continue
        obj = deepcopy(post.metadata)
        md_content = post.content
        strict_domains = getattr(args, "strict_domains", False)

        # Invalid domains are dropped so one bad value can't break the build
        # (#349), but never silently (#874). With --strict-domains they are
        # errors instead and stay on the page for the curator to fix.
        for domain in find_invalid_domains(obj):
            if strict_domains:
                errs.append(f"{fn}: domains: {domain!r} is not a DomainEnum value")
            else:
                warn.append(f"{fn}: removed invalid domain {domain!r} (not a DomainEnum value)")

        # Coerce certain scalar fields to quoted strings, normalize dates, and sanitize domains.
        # Validation below always sees the sanitized object.
        original_obj = deepcopy(obj)
        obj = coerce_string_like_fields(obj)
        obj = normalize_date_fields(obj)
        obj = sanitize_domains(obj)

        # If modified, splice only the changed keys back into the page (#874).
        # A full re-dump reflows every list and description on the page.
        if obj != original_obj:
            write_normalized_page(fn, md_content, sanitize=not strict_domains)

        # If this is the root of the resource, validate against the Resource class
        # These pages will already contain child classes, so other
        # pages don't need their own validation (it would be redundant)
        if obj.get("id") == pathlib.Path(fn).parent.name:
            target_class = "Resource"
        else:
            continue

        if isinstance(obj.get("domains"), list) and not obj["domains"]:
            errs.append(
                f"{fn}: domains: no valid domains remain; at least one DomainEnum value is required"
            )

        report = get_schema_validator().validate(obj, target_class)
        if report.results:
            for result in report.results:
                if result.severity == "ERROR":
                    errs.append(f"{fn}: {result.message}")

        for message in check_category_classes(obj, target_class):
            errs.append(f"{fn}: {message}")

        for message in check_domain_parents(obj):
            errs.append(f"{fn}: {message}")

        if not getattr(args, "skip_publication_reference_validation", False):
            publication_report = validate_publication_references(
                obj,
                fn,
                cache_dir=getattr(args, "reference_cache_dir", None),
                config_path=getattr(args, "reference_validator_config", None),
                fetch_missing=getattr(args, "fetch_publication_references", False)
                or env_flag("KG_REGISTRY_FETCH_PUBLICATION_REFERENCES"),
                require_cache=getattr(args, "require_publication_reference_cache", False)
                or env_flag("KG_REGISTRY_REQUIRE_PUBLICATION_REFERENCE_CACHE"),
                validation_cache_path=validation_cache_path,
                use_validation_cache=use_reference_validation_cache,
                validation_cache_data=validation_cache_data,
            )
            warn_publication_reference_validation = getattr(
                args, "warn_publication_reference_validation", False
            )
            if (
                getattr(args, "remove_invalid_publications", False)
                and getattr(publication_report, "invalid_publication_indexes", [])
            ):
                removed_indexes = set(publication_report.invalid_publication_indexes)
                publications = obj.get("publications") if isinstance(obj.get("publications"), list) else []
                removed_ids = [
                    str(publications[index].get("id") or publications[index].get("doi") or index)
                    for index in sorted(removed_indexes)
                    if index < len(publications) and isinstance(publications[index], dict)
                ]
                obj["publications"] = [
                    publication
                    for index, publication in enumerate(publications)
                    if index not in removed_indexes
                ]
                post.metadata = obj
                with open(fn, "w", encoding="utf-8") as fw:
                    fw.write(dump_frontmatter_text(post, handler))
                with open(fn, "a", encoding="utf-8") as fa:
                    fa.write("\n")
                warn.append(
                    f"{fn}: removed {len(removed_indexes)} invalid publication reference(s): "
                    + ", ".join(removed_ids)
                )
                warn.extend(
                    warning
                    for warning in publication_report.warnings
                    if not any(f"publication[{index}]" in warning for index in removed_indexes)
                )
                remaining_errors = [
                    error
                    for error in publication_report.errors
                    if not any(f"publication[{index}]" in error for index in removed_indexes)
                ]
                if warn_publication_reference_validation:
                    warn.extend(
                        f"publication reference validation error: {error}"
                        for error in remaining_errors
                    )
                else:
                    errs.extend(remaining_errors)
            else:
                if warn_publication_reference_validation:
                    warn.extend(
                        f"publication reference validation error: {error}"
                        for error in publication_report.errors
                    )
                else:
                    errs.extend(publication_report.errors)
                warn.extend(publication_report.warnings)

        # Now run yaml linter to check for basic syntax errors and formatting
        yamltext = get_YAML_text(fn)
        yaml_config = config.YamlLintConfig(file="util/config.yamllint")
        for p in linter.run("---\n" + yamltext, yaml_config):
            if p.level == "error":
                errs.append(f"%s: {p}" % (fn))
            elif p.level == "warning":
                warn.append(f"%s: {p}" % (fn))

    if validation_cache_data is not None and validation_cache_path:
        save_validation_cache(validation_cache_data, validation_cache_path)
    if len(warn) > 0:
        print("WARNINGS:", file=sys.stderr)
        for w in warn:
            print("WARN: " + w, file=sys.stderr)
    if len(errs) > 0:
        print("FAILURES:", file=sys.stderr)
        for e in errs:
            print("ERROR:" + e, file=sys.stderr)
        sys.exit(1)


def concat_resource_yaml(args):
    """
    Given arguments with files and ouput,
    read YAML files into an array and write an output YAML file.
    Output will be concatenated list of all resource metadata.
    Assumes that args.files is already sorted alphabetically.

    This function also:
    * Creates sub-pages for products as needed
    * Propagates derived products to the source Resource pages
    * Infers a license for KnowledgeGraph and Aggregator resources that declare none,
      from the most restrictive license among their upstream sources
    * Adds a logo to the license metadata if it exists
    * Creates stub Resource pages for sources mentioned in products but don't have a page yet
    """

    def decorate_metadata(objs):
        """
        Add the logo corresponding to the given object's license (if it has one).
        An inferred license gets its logo the same way.
        """

        def _logo_for(lurl):
            # https://creativecommons.org/about/downloads
            if lurl.find("creativecommons.org/licenses/by-sa") > 0:
                return "https://mirrors.creativecommons.org/presskit/buttons/80x15/png/by-sa.png"
            if lurl.find("creativecommons.org/licenses/by/") > 0:
                return "http://mirrors.creativecommons.org/presskit/buttons/80x15/png/by.png"
            if lurl.find("creativecommons.org/publicdomain/zero/") > 0:
                return "http://mirrors.creativecommons.org/presskit/buttons/80x15/png/cc-zero.png"
            return ""

        for obj in objs:
            if "license" in obj:
                license = obj["license"]
                try:
                    lurl = license["id"]  # This should be a URL
                except (KeyError, TypeError):
                    print(f"ERROR: Could not find id for license in {obj['id']}")
                    sys.exit(1)
                logo = _logo_for(lurl or "")
                if logo:
                    license["logo"] = logo

    def generate_product_pages(objs):
        layout_string = "layout: product_detail"
        for obj in objs:
            if "products" in obj:
                for product in obj["products"]:
                    # Only create pages for products this resource owns. Products
                    # propagated here because the resource is one of their sources
                    # get their page under their owner.
                    if "id" in product and resource_owns_product(obj["id"], product["id"]):
                        fn = f"resource/{obj['id']}/{product['id']}.md"
                        file_path = pathlib.Path(fn)
                        product_for_page = sanitize_product_for_page(product)

                        # Check if file exists
                        if file_path.exists():
                            try:
                                # Load existing product data
                                existing_product = frontmatter.load(fn).metadata

                                # Remove layout from comparison if it exists
                                existing_product_copy = deepcopy(existing_product)
                                if "layout" in existing_product_copy:
                                    del existing_product_copy["layout"]

                                if product_for_page == existing_product_copy:
                                    continue
                                else:
                                    print(
                                        f"Updating page for product {product['id']} - content changed")
                                    # Show what's different
                                    product_keys = set(product_for_page.keys())
                                    existing_keys = set(existing_product_copy.keys())

                                    # Show added or removed keys
                                    added_keys = product_keys - existing_keys
                                    removed_keys = existing_keys - product_keys
                                    if added_keys:
                                        print(f"  Added fields: {', '.join(added_keys)}")
                                    if removed_keys:
                                        print(f"  Removed fields: {', '.join(removed_keys)}")

                                    # Show changed values for common keys
                                    common_keys = product_keys.intersection(existing_keys)
                                    for key in common_keys:
                                        if product_for_page[key] != existing_product_copy.get(key):
                                            print(f"  Changed '{key}'")
                            except Exception as e:
                                print(
                                    f"Error reading existing product file {fn}, will recreate: {str(e)}")
                        else:
                            print(f"Creating new page for product {product['id']}")

                        # Ensure directory exists before writing file
                        file_path.parent.mkdir(parents=True, exist_ok=True)

                        with open(fn, "w", encoding="utf-8") as f:
                            f.write("---\n" + yaml.dump(product_for_page, allow_unicode=True) + layout_string + "\n---\n")

    def remove_stale_product_pages(objs):
        """Delete product pages whose product is no longer listed by its resource.

        generate_product_pages creates and updates pages but has no way to notice
        a product that was renamed or dropped, so its page lingers and publishes a
        URL for something the registry no longer describes.

        Only resources present in `objs` are swept, so running the concat over a
        subset of files cannot reap pages for resources it did not look at. Pages
        it generates carry frontmatter and nothing else; anything with a body was
        written by hand, so report it and leave it alone.
        """
        removed = 0
        for obj in objs:
            resource_id = obj.get("id")
            if not isinstance(resource_id, str):
                continue
            resource_dir = pathlib.Path("resource") / resource_id
            if not resource_dir.is_dir():
                continue

            owned_ids = {
                product["id"]
                for product in (obj.get("products") or [])
                if isinstance(product, dict)
                and isinstance(product.get("id"), str)
                and resource_owns_product(resource_id, product["id"])
            }

            for page_path in sorted(resource_dir.glob("*.md")):
                if page_path.stem == resource_id:
                    continue
                try:
                    page = frontmatter.load(page_path)
                except Exception as e:
                    print(f"Error reading {page_path}, leaving in place: {e}")
                    continue
                if str(page.metadata.get("layout", "")).strip() != "product_detail":
                    continue

                page_id = page.metadata.get("id")
                if not isinstance(page_id, str) or not page_id.strip():
                    page_id = page_path.stem
                if page_id in owned_ids:
                    continue

                if page.content.strip():
                    print(
                        f"WARNING: {page_path} describes {page_id}, which {resource_id} no "
                        "longer lists, but has hand-written content - leaving in place"
                    )
                    continue

                print(f"Removing page for product {page_id} - no longer listed by {resource_id}")
                page_path.unlink()
                removed += 1

        if removed:
            print(f"Removed {removed} stale product page(s)")

    def normalize_direct_product_sources(objs):
        """Ensure resource-owned products use a primary-source provenance relation."""
        updated_count = 0
        for obj in objs:
            resource_id = obj.get("id")
            products = obj.get("products") if isinstance(obj.get("products"), list) else []
            if not isinstance(resource_id, str) or not products:
                continue

            changed = False
            for product in products:
                if isinstance(product, dict) and ensure_direct_product_primary_source(resource_id, product):
                    updated_count += 1
                    changed = True

            if changed:
                fn = f"resource/{resource_id}/{resource_id}.md"
                try:
                    metadata, md = load_md(fn)
                    metadata_products = (
                        metadata.get("products")
                        if isinstance(metadata.get("products"), list)
                        else []
                    )
                    metadata_changed = False
                    for product in metadata_products:
                        if isinstance(product, dict) and ensure_direct_product_primary_source(resource_id, product):
                            metadata_changed = True
                    if metadata_changed:
                        write_frontmatter_minimal(fn, metadata, md)
                except Exception as e:
                    print(f"Error normalizing direct product sources for {resource_id}: {str(e)}")

        if updated_count:
            print(f"Normalized primary source relations for {updated_count} direct products")

    def _normalize_warning_msg(msg: str) -> str:
        """Return a normalized warning string with dates and extra whitespace removed for similarity grouping."""
        import re
        if not isinstance(msg, str):
            return ''
        s = msg
        # Remove ISO and YYYY-MM-DD date patterns and nearby prepositions
        s = re.sub(
            r"\b(on|as of|checked on|at)\s+\d{4}-\d{2}-\d{2}(?:T\d{2}:\d{2}:\d{2}Z)?", "", s, flags=re.IGNORECASE)
        s = re.sub(r"\d{4}-\d{2}-\d{2}(?:T\d{2}:\d{2}:\d{2}Z)?", "", s)
        # Collapse whitespace and punctuation spaces
        s = re.sub(r"\s+", " ", s).strip().lower()
        return s

    def _date_from_warning(msg: str):
        """Extract a date object from a warning message if present (YYYY-MM-DD or ISO with Z)."""
        import re
        import datetime as _dt
        if not isinstance(msg, str):
            return None
        m = re.search(r"(\d{4}-\d{2}-\d{2})(?:T\d{2}:\d{2}:\d{2}Z)?", msg)
        if not m:
            return None
        try:
            return _dt.datetime.strptime(m.group(1), "%Y-%m-%d").date()
        except Exception:
            return None

    def dedupe_product_warnings(objs):
        """Deduplicate very similar warnings per product, keeping the most recent dated entry.
        Updates both in-memory objects and resource markdown files when changes occur."""
        updated_resources = 0
        for obj in objs:
            if "id" not in obj:
                continue
            changed = False
            if "products" in obj and isinstance(obj["products"], list):
                for p in obj["products"]:
                    warns = p.get("warnings")
                    if not warns or not isinstance(warns, list):
                        continue
                    groups = {}
                    for w in warns:
                        key = _normalize_warning_msg(w)
                        d = _date_from_warning(w)
                        if key not in groups:
                            groups[key] = (w, d)
                        else:
                            # Keep the one with the latest date (or keep existing if no date comparison possible)
                            _, existing_date = groups[key]
                            if d and ((existing_date is None) or (d > existing_date)):
                                groups[key] = (w, d)
                    # Keep each group's chosen warning where the group first appeared, so
                    # dropping a duplicate never reorders the remaining warnings (#934).
                    new_warns = [groups[key][0] for key in dict.fromkeys(
                        _normalize_warning_msg(w) for w in warns)]
                    if new_warns != warns:
                        p["warnings"] = new_warns
                        changed = True
            if changed:
                # Persist back to the resource markdown file
                fn = f"resource/{obj['id']}/{obj['id']}.md"
                try:
                    (metadata, md) = load_md(fn)
                    if "products" in metadata and isinstance(metadata["products"], list):
                        # Align warnings from in-memory obj to file metadata
                        # Build a map from product id to warnings
                        id_to_warns = {}
                        for p in obj["products"]:
                            if isinstance(p, dict) and "id" in p and "warnings" in p:
                                id_to_warns[p["id"]] = p["warnings"]
                        for idx, prod in enumerate(metadata["products"]):
                            if isinstance(prod, dict) and "id" in prod and prod["id"] in id_to_warns:
                                if id_to_warns[prod["id"]] != prod.get("warnings"):
                                    metadata["products"][idx]["warnings"] = id_to_warns[prod["id"]]
                                    updated_resources += 1
                    write_frontmatter_minimal(fn, metadata, md)
                except Exception as e:
                    print(f"Error updating warnings for resource {obj['id']}: {str(e)}")
        if updated_resources:
            print(f"Deduplicated warnings for {updated_resources} product entries across resources")

    def create_stub_resource_pages(objs):
        """
        Create stub Resource pages for sources mentioned in products but don't have a page yet.
        For example, if a product references 'disgenet' as an original_source but there's no
        resource/disgenet/disgenet.md file, create one with minimal information.

        A product could also reference another product, in which case we also create a stub page
        for that product if it doesn't exist. References can be in the format:
        - 'resource_id' for a simple resource reference
        - 'resource_id.product_id' for a specific product reference
        """
        # First collect all resource IDs mentioned in products and their related product IDs
        referenced_resources = set()
        resource_product_map = {}  # Maps resource_id to set of product_ids that should be added

        for obj in objs:
            if "products" in obj:
                for product in obj["products"]:
                    # Check original_source and secondary_source fields
                    for field_name in ["original_source", "secondary_source"]:
                        if field_name in product:
                            for resource_ref in iter_source_ids(product[field_name]):

                                # Handle resource.product format
                                if '.' in resource_ref:
                                    parts = resource_ref.split('.', 1)
                                    resource_id = parts[0]
                                    product_id = resource_ref

                                    # Add resource to referenced_resources
                                    referenced_resources.add(resource_id)

                                    # Add product to resource_product_map
                                    if resource_id not in resource_product_map:
                                        resource_product_map[resource_id] = set()
                                    resource_product_map[resource_id].add(product_id)
                                else:
                                    # Simple resource reference
                                    referenced_resources.add(resource_ref)

        # Get the list of existing resource directories. Resolve relative to the
        # working directory, as every other step in this concat does -- in a real
        # run that is the repository root, and it keeps a concat run against a
        # different tree from writing stubs back into the repository.
        existing_resources = set()
        resource_dir = pathlib.Path("resource")
        if resource_dir.exists() and resource_dir.is_dir():
            for path in resource_dir.iterdir():
                if path.is_dir():
                    existing_resources.add(path.name)

        # Find resources mentioned but don't have a directory
        missing_resources = referenced_resources - existing_resources
        if missing_resources:
            print(
                f"Found {len(missing_resources)} resources mentioned but missing pages: {', '.join(missing_resources)}")
        else:
            print("No missing resource pages detected.")
            return

        # Create stub pages for missing resources
        stubs_created = 0
        for resource_id in missing_resources:
            # Skip resources with invalid characters (only allow alphanumeric, hyphen, and underscore)
            # Note: We now handle dots separately to support resource.product format
            if not all(c.isalnum() or c in '-_' for c in resource_id):
                print(
                    f"Skipping creation of stub for resource '{resource_id}' due to invalid characters")
                continue

            # Create the directory if it doesn't exist
            resource_dir = pathlib.Path("resource") / resource_id
            resource_dir.mkdir(parents=True, exist_ok=True)

            # Check if the main resource file already exists
            resource_file = resource_dir / f"{resource_id}.md"
            if resource_file.exists():
                print(
                    f"Resource file {resource_file} already exists, checking for missing products")

                # If this resource has associated products, make sure they exist
                if resource_id in resource_product_map:
                    try:
                        # Load existing resource metadata
                        (metadata, md) = load_md(resource_file)
                        if "products" not in metadata:
                            metadata["products"] = []
                        elif not isinstance(metadata["products"], list):
                            # Convert to list if it's not already
                            metadata["products"] = [metadata["products"]
                                                    ] if metadata["products"] else []

                        # Make sure dates are in the correct format
                        if "creation_date" not in metadata:
                            metadata["creation_date"] = datetime.datetime.now().strftime(
                                "%Y-%m-%dT00:00:00Z")
                        if "last_modified_date" not in metadata:
                            metadata["last_modified_date"] = datetime.datetime.now().strftime(
                                "%Y-%m-%dT00:00:00Z")

                        # Normalize dates
                        metadata = normalize_date_fields(metadata)

                        # Get existing product IDs
                        existing_product_ids = set()
                        for prod in metadata["products"]:
                            if isinstance(prod, dict) and "id" in prod:
                                existing_product_ids.add(prod["id"])

                        # Add missing stub products
                        added_products = 0
                        for product_id in resource_product_map[resource_id]:
                            if product_id not in existing_product_ids:
                                # Create a stub product
                                stub_product = {
                                    "id": product_id,
                                    "name": f"{product_id.capitalize()} (Stub)",
                                    "description": f"Automatically generated stub product. Please update with accurate information.",
                                    "category": "DataModelProduct"  # Default category, can be updated later
                                }
                                metadata["products"].append(stub_product)
                                added_products += 1

                        if added_products > 0:
                            print(f"Added {added_products} stub products to {resource_id}")
                            # Write updated metadata back to file
                            write_frontmatter_minimal(resource_file, metadata, md)
                    except Exception as e:
                        print(f"Error updating products for {resource_id}: {str(e)}")

                continue

            print(f"Creating stub Resource page for {resource_id}")

            # Create a minimal resource stub
            stub_content = {
                "layout": "resource_detail",
                "activity_status": "active",
                "id": resource_id,
                "name": resource_id.capitalize(),
                "description": f"Stub Resource page for {resource_id}. This page was automatically generated because it was referenced by other resources.",
                "domains": ["stub"],  # Use 'stub' domain to identify auto-generated pages
                "category": "DataSource",  # Default category
                "warnings": [
                    "This is an automatically generated stub page. Please replace with accurate information about this resource."
                ],
                "creation_date": datetime.datetime.now().strftime("%Y-%m-%dT00:00:00Z"),
                "last_modified_date": datetime.datetime.now().strftime("%Y-%m-%dT00:00:00Z")
            }

            # Add any referenced products as stubs
            if resource_id in resource_product_map:
                stub_content["products"] = []
                for product_id in resource_product_map[resource_id]:
                    stub_product = {
                        "id": product_id,
                        "name": f"{product_id.capitalize()} (Stub)",
                        "description": f"Automatically generated stub product. Please update with accurate information.",
                        "category": "DataModelProduct"  # Default category, can be updated later
                    }
                    stub_content["products"].append(stub_product)
                print(
                    f"Added {len(resource_product_map[resource_id])} stub products to new resource {resource_id}")

            # Write the stub page using the same YAML handler for consistency
            try:
                with open(resource_file, "w", encoding="utf-8") as f:
                    f.write("---\n")
                    yaml.dump(stub_content, f, allow_unicode=True)
                    f.write("---\n")
                    f.write(
                        f"\n# {resource_id.capitalize()}\n\nThis is an automatically generated stub page for {resource_id}. Please update with proper information.\n")
                stubs_created += 1
            except Exception as e:
                print(f"Error creating stub page for {resource_id}: {str(e)}")

        print(f"Created {stubs_created} stub resource pages")

    def update_stub_domains(objs):
        """
        Update the domains of existing stub resource pages from 'other' to 'stub'.
        This helps identify automatically generated pages vs. manually created ones.
        """
        updated_count = 0
        for obj in objs:
            # Check if this is likely a stub page
            if "domains" in obj and "warnings" in obj:
                is_stub = False
                # Check if warnings contains the stub warning message
                for warning in obj["warnings"]:
                    if "automatically generated stub page" in warning:
                        is_stub = True
                        break

                # If it's a stub and using 'other' domain, update it to 'stub'
                if is_stub and "domains" in obj and obj["domains"] == ["other"]:
                    # Update the domain in the in-memory object
                    obj["domains"] = ["stub"]

                    # Update the resource page file
                    fn = f"resource/{obj['id']}/{obj['id']}.md"
                    try:
                        (metadata, md) = load_md(fn)
                        if "domains" in metadata and metadata["domains"] == ["other"]:
                            metadata["domains"] = ["stub"]
                            write_frontmatter_minimal(fn, metadata, md)
                            updated_count += 1
                            print(
                                f"Updated domain for stub resource {obj['id']} from 'other' to 'stub'")
                    except Exception as e:
                        print(f"Error updating domain for resource {obj['id']}: {str(e)}")

        if updated_count > 0:
            print(f"Updated domains for {updated_count} stub resources from 'other' to 'stub'")
        else:
            print("No stub resources needed domain updates")

    def propagate_products(objs):
        """
        Propagates derived products to their source Resource pages.
        For example, if the page for Aggregator A lists a product from Source S,
        then the page for Source S should list Aggregator A's version of it as a derived product.
        Also removes duplicate products (with the same ID) from Resource pages.
        """

        to_be_propagated = {}

        # Search for applicable derived products first
        for obj in objs:
            if "products" in obj:
                for product in obj["products"]:
                    for field_name in ["original_source", "secondary_source"]:
                        if field_name in product:
                            for source_id in iter_source_ids(product[field_name]):
                                resource_id = source_resource_id(source_id)
                                if resource_id and resource_id != obj["id"]:
                                    if resource_id not in to_be_propagated:
                                        to_be_propagated[resource_id] = []
                                    to_be_propagated[resource_id].append(deepcopy(product))
        if len(to_be_propagated) > 20:
            print(f"Found {len(to_be_propagated)} resources with products to propagate")
        else:
            print(
                f"Found {len(to_be_propagated)} resources with products to propagate: {', '.join(to_be_propagated.keys())}"
            )

        # Remove duplicate products from all resources first
        for obj in objs:
            if "products" in obj and len(obj["products"]) > 0:
                # Deduplicate products based on ID
                unique_products = []
                product_ids = set()

                for product in obj["products"]:
                    if "id" in product:
                        product_id = product["id"]
                        if product_id not in product_ids:
                            product_ids.add(product_id)
                            unique_products.append(product)
                    else:
                        # For products without ID, keep them all
                        unique_products.append(product)

                # If we removed any duplicates, update the products list
                if len(unique_products) < len(obj["products"]):
                    print(
                        f"Removed {len(obj['products']) - len(unique_products)} duplicate products from {obj['id']}")
                    obj["products"] = unique_products

                    # Update the resource page file
                    fn = f"resource/{obj['id']}/{obj['id']}.md"
                    try:
                        (metadata, md) = load_md(fn)
                        if "products" in metadata:
                            # Ensure products is a list
                            if not isinstance(metadata["products"], list):
                                metadata["products"] = [metadata["products"]
                                                        ] if metadata["products"] else []

                            # Deduplicate the products in the metadata
                            unique_metadata_products = []
                            metadata_product_ids = set()

                            for product in metadata["products"]:
                                if isinstance(product, dict) and "id" in product:
                                    product_id = product["id"]
                                    if product_id not in metadata_product_ids:
                                        metadata_product_ids.add(product_id)
                                        unique_metadata_products.append(product)
                                else:
                                    # For products without ID, keep them all
                                    unique_metadata_products.append(product)

                            if len(unique_metadata_products) < len(metadata["products"]):
                                metadata["products"] = unique_metadata_products
                                write_frontmatter_minimal(fn, metadata, md)
                    except Exception as e:
                        print(f"Error updating resource file {fn}: {str(e)}")

        # Now update the concatenated list of resources
        # And write newly added products to their respective Resource pages
        if len(to_be_propagated) <= 25:
            print("Cross-resource references:")
            print("Resource Name\tCount of products referencing")
            for obj in objs:
                if obj["id"] in to_be_propagated:
                    print(f"{obj['id']}\t{len(to_be_propagated[obj['id']])}")

        for obj in objs:
            if obj["id"] not in to_be_propagated:
                continue
            total_written = 0

            if "products" not in obj:
                obj["products"] = []
            fn = f"resource/{obj['id']}/{obj['id']}.md"
            (metadata, md) = load_md(fn)
            if "products" not in metadata:
                metadata["products"] = []
            elif not isinstance(metadata["products"], list):
                metadata["products"] = [metadata["products"]] if metadata["products"] else []

            obj_product_ids = {
                existing_product["id"]
                for existing_product in obj["products"]
                if isinstance(existing_product, dict) and "id" in existing_product
            }
            metadata_product_ids = {
                existing_product["id"]
                for existing_product in metadata["products"]
                if isinstance(existing_product, dict) and "id" in existing_product
            }
            metadata_changed = False

            # Do the writing here
            for product in to_be_propagated[obj["id"]]:
                if "id" in product:
                    product_id = product["id"]
                    if product_id not in obj_product_ids:
                        obj["products"].append(product)
                        obj_product_ids.add(product_id)
                        total_written += 1
                    if product_id not in metadata_product_ids:
                        metadata["products"].append(product)
                        metadata_product_ids.add(product_id)
                        metadata_changed = True
                else:
                    # Fall back to full object comparison if no ID exists
                    if product not in obj["products"]:
                        obj["products"].append(product)
                        total_written += 1
                    if product not in metadata["products"]:
                        metadata["products"].append(product)
                        metadata_changed = True

            if metadata_changed:
                write_frontmatter_minimal(fn, metadata, md)

            if total_written > 0:
                print(f" Wrote {str(total_written)} product(s) to {obj['id']} entry")

    def sync_product_references(objs):
        """Ensure that any product referenced on non-owning resource pages is kept byte-for-byte
        identical to the canonical definition on its owning resource page.

        Ownership rule: a product whose ID begins with '<resource_id>.' is owned by resource_id.
        Steps:
          1. Build a canonical map product_id -> product_dict (first from owning resource).
          2. For every other resource that lists the product, replace its dict if different.
          3. Persist changes back to resource markdown files.
        """
        canonical: dict[str, dict] = {}
        # 1. Collect canonical definitions
        for res in objs:
            rid = res.get('id')
            prods = res.get('products') if isinstance(res.get('products'), list) else []
            for p in prods:
                if not isinstance(p, dict):
                    continue
                pid = p.get('id')
                if not pid or '.' not in pid:
                    continue  # skip non-namespaced products
                owner = pid.split('.', 1)[0]
                if owner == rid:
                    # First seen owner definition wins; later ones can override if different? we keep first.
                    if pid not in canonical:
                        canonical[pid] = deepcopy(p)
                    else:
                        # Optionally, if later differs, we could log
                        if canonical[pid] != p:
                            print(
                                f"NOTE: Multiple owner definitions found for {pid}; keeping first from {owner}")
        if not canonical:
            print("No canonical products discovered for synchronization")
            return
        print(f"Synchronizing {len(canonical)} canonical product definitions across resources")

        # 2. Apply to referencing resources
        updated_files = 0
        for res in objs:
            rid = res.get('id')
            changed = False
            prods = res.get('products') if isinstance(res.get('products'), list) else []
            for idx, p in enumerate(prods):
                if not isinstance(p, dict) or 'id' not in p:
                    continue
                pid = p['id']
                if pid in canonical:
                    owner = pid.split('.', 1)[0]
                    if owner != rid:
                        # Compare ignoring order: YAML dump simple method
                        if canonical[pid] != p:
                            prods[idx] = deepcopy(canonical[pid])
                            changed = True
            if changed:
                # Persist resource file
                fn = f"resource/{rid}/{rid}.md"
                try:
                    (metadata, md) = load_md(fn)
                    if 'products' in metadata and isinstance(metadata['products'], list):
                        # Rebuild with synchronized versions
                        new_products = []
                        for p in metadata['products']:
                            if isinstance(p, dict):
                                pid_val = p.get('id')
                                if isinstance(pid_val, str) and pid_val in canonical and pid_val.split('.', 1)[0] != rid:
                                    new_products.append(deepcopy(canonical[pid_val]))
                                    continue
                            new_products.append(p)
                        metadata['products'] = new_products
                        write_frontmatter_minimal(fn, metadata, md)
                        updated_files += 1
                except Exception as e:
                    print(f"WARN: could not synchronize products for {rid}: {e}")
        if updated_files:
            print(f"Synchronized product references in {updated_files} resource file(s)")
        else:
            print("No resource files needed product reference synchronization")

    def cleanup_resource_level_retrieval_warnings(objs):
        """Remove stale retrieval warnings from resource-level 'warnings' lists when all product-level
        retrieval warnings have been cleared. A retrieval warning matches the pattern
        'File was not able to be retrieved when checked on YYYY-MM-DD:'.
        We keep any other warning types untouched.
        """
        import re
        pattern = re.compile(
            r'^File was not able to be retrieved when checked on \d{4}-\d{2}-\d{2}:')
        updated = 0
        for res in objs:
            rid = res.get('id')
            if not rid:
                continue
            res_warnings = res.get('warnings') if isinstance(res.get('warnings'), list) else []
            if not res_warnings:
                continue
            # Determine if any product still has retrieval warnings
            products = res.get('products') if isinstance(res.get('products'), list) else []
            product_has_retrieval = False
            for p in products:
                if not isinstance(p, dict):
                    continue
                pw = p.get('warnings')
                pwarns = pw if isinstance(pw, list) else []
                if pwarns and any(pattern.match(str(w)) for w in pwarns):
                    product_has_retrieval = True
                    break
            if product_has_retrieval:
                continue  # keep resource-level warnings until products are clean
            # Filter out retrieval warnings at resource level
            new_res_warnings = [w for w in res_warnings if not pattern.match(str(w))]
            if new_res_warnings != res_warnings:
                res['warnings'] = new_res_warnings
                # Persist change to file
                fn = f"resource/{rid}/{rid}.md"
                try:
                    (metadata, md) = load_md(fn)
                    if isinstance(metadata.get('warnings'), list):
                        mw = [w for w in metadata['warnings'] if not pattern.match(str(w))]
                        if mw != metadata['warnings']:
                            metadata['warnings'] = mw
                            write_frontmatter_minimal(fn, metadata, md)
                            updated += 1
                except Exception as e:
                    print(f"WARN: could not clean resource-level warnings for {rid}: {e}")
        if updated:
            print(f"Cleaned stale resource-level retrieval warnings in {updated} resource file(s)")
        else:
            print("No resource-level retrieval warnings needed cleanup")

    def create_evaluation_pages(objs):
        """
        Read evals/evals.tsv and, for each resource ID in the first column, create an
                evaluation markdown page at resource/<id>/<id>_eval.md with layout eval_detail.
                Expected format:
                    - Row 1: grouping categories for questions (columns 2..N)
                    - Row 2: individual question headers (columns 2..N)
                    - Rows 3..: data rows where column 1 is the resource ID and columns 2..N are answers

                Behavior:
                    - Group questions by their category and render a separate table per category
                    - Color cells with answers that begin with 'Y'/'Yes' green and 'N'/'No' red
                    - Annotate the in-memory resource object with an 'evaluation_page' field
                    - Insert a small markdown link to the evaluation page into the resource markdown if missing
        """
        evals_path = ROOT / 'evals' / 'evals.tsv'
        if not evals_path.exists():
            print("No evals/evals.tsv found; skipping evaluation page generation")
            return

        # Build a quick index of resources by id
        resources_by_id = {obj.get('id'): obj for obj in objs if obj.get('id')}

        created = 0
        updated_links = 0
        with open(evals_path, 'r', newline='', encoding='utf-8') as f:
            reader = csv.reader(f, delimiter='\t')
            rows = list(reader)
            if not rows:
                print("evals.tsv is empty; nothing to do")
                return
            if len(rows) == 1:
                print("evals.tsv has only one row; need at least two header rows and one data row")
                return

            group_headers = rows[0]
            question_headers = rows[1]

            # Load human-readable question titles mapping from eval_descriptions.tsv (if present)
            descriptions = {}
            desc_path = ROOT / 'evals' / 'eval_descriptions.tsv'
            if desc_path.exists():
                try:
                    with open(desc_path, 'r', newline='', encoding='utf-8') as df:
                        d_reader = csv.reader(df, delimiter='\t')
                        for d_row in d_reader:
                            if not d_row or len(d_row) < 2:
                                continue
                            k = (d_row[0] or '').strip()
                            v = (d_row[1] or '').strip()
                            if not k or not v:
                                continue
                            # Skip header-like rows
                            kl = k.lower()
                            vl = v.lower()
                            if kl in ('id', 'key', 'question', 'field') and vl in ('description', 'label', 'title'):
                                continue
                            descriptions[k] = v
                except Exception as e:
                    print(f"WARN: could not read eval_descriptions.tsv: {e}")

            def humanize_identifier(s: str) -> str:
                t = (s or '').strip()
                if not t:
                    return ''
                t = t.replace('_', ' ')
                t = t.title()
                # Fix common acronyms
                t = t.replace('Kg', 'KG').replace('Api', 'API').replace(
                    'Id', 'ID').replace('Ids', 'IDs')
                return t

            def display_title(key: str) -> str:
                return descriptions.get(key, humanize_identifier(key))

            # Forward-fill empty group headers so blanks inherit the previous non-empty category
            filled_group_headers = list(group_headers)
            last = ''
            for i in range(len(filled_group_headers)):
                current = (filled_group_headers[i] or '').strip()
                if current:
                    last = current
                else:
                    filled_group_headers[i] = last

            # Helper to compute style for a given answer value
            def style_for_value(val: str) -> str:
                v = (val or '').strip().lower()
                if v.startswith('y') or v.startswith('yes'):
                    return 'background-color:#d4edda;'
                if v.startswith('n') or v.startswith('no'):
                    return 'background-color:#f8d7da;'
                return ''

            # Helper to escape HTML and linkify URLs
            def linkify_and_escape(s: str) -> str:
                import re
                import html
                if not s:
                    return ''
                pattern = re.compile(r'(https?://[^\s<>\"]+)')
                parts = []
                last = 0
                for m in pattern.finditer(s):
                    parts.append(html.escape(s[last:m.start()]))
                    url = m.group(1)
                    url_esc = html.escape(url)
                    parts.append(f'<a href="{url_esc}">{url_esc}</a>')
                    last = m.end()
                parts.append(html.escape(s[last:]))
                return ''.join(parts)

            # Clean comment: drop leading boolean marker and surrounding parentheses
            def clean_comment(c: str) -> str:
                import re
                if not c:
                    return ''
                txt = c.strip()
                # Remove leading boolean answer tokens (Y/N/Yes/No) with optional punctuation and spaces
                txt = re.sub(r'^\s*(yes|y|no|n)\b[\s:;\-–—]*', '', txt, flags=re.IGNORECASE)
                # Remove leading single letter (Y/N), comma, and space (e.g., "Y, foo")
                txt = re.sub(r'^[YyNn],\s+', '', txt)
                # Remove any leading commas and spaces (e.g., ", foo" or ",,  foo")
                txt = re.sub(r'^[,\s]+', '', txt)
                txt = txt.strip()
                # If wrapped in a single pair of parentheses, remove them
                if len(txt) >= 2 and txt[0] == '(' and txt[-1] == ')':
                    txt = txt[1:-1].strip()
                # Capitalize first letter if not empty
                if txt:
                    txt = txt[0].upper() + txt[1:]
                return txt

            # Ensure first column is ID; iterate over data rows
            for row in rows[2:]:
                if not row or len(row) == 0:
                    continue
                rid = (row[0] or '').strip()
                if not rid:
                    continue
                # Only proceed if this resource exists
                res_dir = ROOT / 'resource' / rid
                res_file = res_dir / f"{rid}.md"
                if not res_file.exists():
                    print(
                        f"WARN: evaluation provided for '{rid}' but no resource page found; skipping")
                    continue

                # Group questions by category, collapsing paired *_text comment columns with their boolean
                from collections import OrderedDict
                # cat -> OrderedDict[base_question] -> {question, answer, comment}
                grouped = OrderedDict()
                col_limit = min(len(filled_group_headers), len(question_headers), len(row))
                # Optional per-row metadata
                evaluator_val = ''
                evaluation_date_val = ''
                for i in range(1, col_limit):  # skip ID column
                    cat = (filled_group_headers[i] or '').strip()
                    q = (question_headers[i] or '').strip()
                    v = (row[i] or '').strip()
                    if not q and not v:
                        continue
                    # Special-case metadata fields that should not appear in grouped tables
                    q_norm = (q or '').strip().lower()
                    if q_norm == 'evaluator':
                        evaluator_val = v
                        continue
                    if q_norm in ('evaluation_date', 'evaluation date', 'date'):
                        evaluation_date_val = v
                        continue
                    # Determine base question id and if this is a comment column
                    is_comment = False
                    base_q = q
                    if q.endswith('_text'):
                        is_comment = True
                        base_q = q[:-5]

                    if cat not in grouped:
                        grouped[cat] = OrderedDict()
                    if base_q not in grouped[cat]:
                        grouped[cat][base_q] = {
                            'question': base_q,
                            'answer': '',
                            'comment': ''
                        }
                    if is_comment:
                        grouped[cat][base_q]['comment'] = v
                    else:
                        grouped[cat][base_q]['answer'] = v

                # Default evaluation date to today if not supplied
                if not evaluation_date_val:
                    evaluation_date_val = datetime.date.today().isoformat()
                if not evaluator_val:
                    evaluator_val = 'Not specified'

                # Build HTML content (layout will render title and metadata)
                html_lines = []
                for cat, qmap in grouped.items():
                    if cat:
                        html_lines.append(f"## {cat}")
                    html_lines.append("<div class=\"table-responsive\">")
                    html_lines.append("<table class=\"table table-striped\">")
                    html_lines.append(
                        "<thead><tr><th>Question</th><th>Answer</th><th>Comment</th></tr></thead><tbody>")
                    yes_count = 0
                    answered_count = 0
                    for base_q, entry in qmap.items():
                        q_val = display_title(entry.get('question', ''))
                        a_val = entry.get('answer', '')
                        c_val = clean_comment(entry.get('comment', ''))
                        # Escape and linkify
                        q_esc = linkify_and_escape(q_val or '')
                        a_esc = linkify_and_escape(a_val or '')
                        c_esc = linkify_and_escape(c_val or '')
                        style = style_for_value(a_val)
                        style_attr = f" style=\"{style}\"" if style else ""
                        v_norm = (a_val or '').strip().lower()
                        if v_norm:
                            answered_count += 1
                            if v_norm.startswith('y') or v_norm.startswith('yes'):
                                yes_count += 1
                        html_lines.append(
                            f"<tr><td>{q_esc}</td><td{style_attr}>{a_esc}</td><td>{c_esc}</td></tr>")
                    html_lines.append("</tbody></table></div>")
                    # Section score (skip for License Information)
                    if (cat or '').strip().lower() != 'license information':
                        html_lines.append(
                            f"<p><strong>Section Score:</strong> {yes_count}/{answered_count}</p>")
                    html_lines.append("")
                content = "\n".join(html_lines) + "\n"

                # Write the evaluation page (only if it does not already exist)
                eval_md_path = res_dir / f"{rid}_eval.md"
                if eval_md_path.exists():
                    # Preserve any existing manual metadata / edits
                    print(f"Existing evaluation page for {rid}; skipping regeneration")
                else:
                    with open(eval_md_path, 'w', encoding='utf-8') as ef:
                        # Include evaluator and evaluation_date in front matter for downstream use
                        fm = {
                            'layout': 'eval_detail',
                            'evaluator': evaluator_val or None,
                            'evaluation_date': evaluation_date_val,
                        }
                        # Remove None fields to keep front matter clean
                        fm = {k: v for k, v in fm.items() if v is not None}
                        ef.write("---\n")
                        yaml.dump(fm, ef, allow_unicode=True)
                        ef.write("---\n\n")
                        ef.write(content)
                    created += 1

                # Annotate the in-memory object so the table can render an icon/link
                if rid in resources_by_id:
                    resources_by_id[rid]['evaluation_page'] = f"resource/{rid}/{rid}_eval.html"

                # Insert a link into the resource markdown content if missing
                try:
                    (metadata, md) = load_md(res_file)
                    link_snippet = f"[{rid} evaluation]({rid}_eval.html)"
                    if link_snippet not in md:
                        md_update = md.rstrip() + "\n\n## Evaluation\n\n- View the evaluation: " + link_snippet + "\n"
                        write_frontmatter_minimal(res_file, metadata, md_update)
                        updated_links += 1
                except Exception as e:
                    print(
                        f"WARN: could not update resource page for {rid} with evaluation link: {e}")

        print(f"Created {created} evaluation page(s); updated {updated_links} resource page link(s)")

    objs = []
    foundry = []
    library = []
    obsolete = []
    cfg = {}
    if args.include:
        with open(args.include, "r") as f:
            cfg = yaml.load(f.read(), Loader=yaml.SafeLoader)

    # Load files in parallel if enabled
    use_parallel = PARALLEL_LOADING and len(args.files) > 50
    if use_parallel:
        print(f"🚀 Loading {len(args.files)} files in parallel with {PARALLEL_WORKERS} workers...")
        try:
            from util.parallel_loader import load_md_parallel

            results = load_md_parallel(args.files, max_workers=PARALLEL_WORKERS)
            print(f"✅ Loaded {len(results)} files successfully")

            for fn, obj, md in results:
                # Normalize date fields to ISO 8601 format
                obj = normalize_date_fields(obj)
                # Check if the object is actually a product
                if obj.get("id") == pathlib.Path(fn).parent.name:
                    library.append(obj)
        except ImportError:
            print("⚠️  Parallel loader not available, falling back to sequential loading")
            use_parallel = False

    # Fall back to sequential loading if parallel is disabled or failed
    if not use_parallel:
        if len(args.files) > 50:
            print(f"📚 Loading {len(args.files)} files sequentially...")
        for fn in args.files:
            try:
                (obj, md) = load_md(fn)
            except (ScannerError, ParserError) as e:
                print(f"ERROR: Failed to parse YAML in {fn}: {e}")
                continue
            # Normalize date fields to ISO 8601 format
            obj = normalize_date_fields(obj)
            # Check if the object is actually a product
            if obj.get("id") == pathlib.Path(fn).parent.name:
                library.append(obj)

    objs = foundry + library + obsolete
    cfg["resources"] = objs

    # Deduplicate similar product warnings (keep most recent)
    dedupe_product_warnings(objs)

    # Normalize direct resource-product provenance before writing generated pages.
    normalize_direct_product_sources(objs)

    # Generate product pages
    generate_product_pages(objs)

    # Create stub pages for resources mentioned in products but don't have a page yet
    create_stub_resource_pages(objs)

    # Propagate derived products to the source Resource pages
    propagate_products(objs)

    # Synchronize cross-resource product references so they match their canonical definitions
    sync_product_references(objs)

    # Reap pages for products no longer listed, once every product list is final
    remove_stale_product_pages(objs)

    # Clean up resource-level stale retrieval warnings once products are synchronized
    cleanup_resource_level_retrieval_warnings(objs)

    # Infer licenses for aggregate resources that declare none
    # Paths are relative to the working directory, as for every other write-back in this step.
    license_summary = apply_inferred_licenses(objs, write=True, resource_dir=pathlib.Path("resource"))
    print(
        f"Inferred licenses for {len(license_summary['inferred'])} resource(s) from their sources; "
        f"{len(license_summary['unresolved'])} inheriting resource(s) have no license anywhere upstream; "
        f"{len(license_summary['written'])} page(s) updated; "
        f"{len(license_summary['refused'])} page(s) refused (see warnings above)"
    )

    # Add logos to licenses
    decorate_metadata(objs)

    # Update domains of existing stub resources
    update_stub_domains(objs)

    # Generate evaluation pages from evals/evals.tsv and annotate resources
    create_evaluation_pages(objs)

    # Annotate resources with automated evaluation pages if they exist
    def annotate_automated_evaluations(objs):
        """Check for automated evaluation pages and annotate resources"""
        resources_by_id = {obj.get('id'): obj for obj in objs if obj.get('id')}
        count = 0
        for rid, obj in resources_by_id.items():
            # Check for automated evaluation markdown file (will be compiled to HTML by Jekyll)
            eval_auto_md_path = ROOT / 'resource' / rid / f'{rid}_eval_automated.md'
            if eval_auto_md_path.exists():
                obj['evaluation_page'] = f"resource/{rid}/{rid}_eval_automated.html"
                count += 1
        if count > 0:
            print(f"✅ Annotated {count} resource(s) with automated evaluation page(s)")

    annotate_automated_evaluations(objs)

    with open(args.output, "w", encoding="utf-8") as f:
        f.write(yaml.dump(cfg, allow_unicode=True))
    return cfg


def load_md(fn):
    """
    Load a yaml text blob from a markdown file and parse the blob.

    Returns a tuple (yaml_obj, markdown_text)
    """
    onto_stuff = frontmatter.load(fn)

    return (onto_stuff.metadata, onto_stuff.content)


def sanitize_product_for_page(product):
    """Return a copy of a product normalized for standalone product-page storage."""
    product_for_page = deepcopy(product)
    warnings = product_for_page.get("warnings")
    if isinstance(warnings, list):
        product_for_page["warnings"] = [
            warning.replace(":", "_") if isinstance(warning, str) else warning
            for warning in warnings
        ]
    return product_for_page


def get_YAML_text(fn):
    with open(fn, "r") as f:
        text = f.read()
        chunks = text.split("---")
        yamltext = chunks[1].strip()
        return yamltext


def normalize_date_fields(obj):
    """
    Normalize date fields to ISO 8601 format with time and timezone.

    This function ensures that date fields like creation_date and last_modified_date
    are in the format expected by the schema (e.g., '2024-02-12T00:00:00Z').
    If a date is just a date string (e.g., '2024-02-12'), it adds time and timezone.
    """
    date_fields = ['creation_date', 'last_modified_date']

    for field in date_fields:
        if field in obj and obj[field]:
            date_value = obj[field]
            # If it's already in the correct format (contains T and Z), leave it as is
            if isinstance(date_value, str) and 'T' in date_value and date_value.endswith('Z'):
                continue

            # If it's a date string without time, add time and timezone
            if isinstance(date_value, str) and len(date_value) >= 10:
                # Extract just the date part in case there are quotes or other characters
                date_part = date_value.strip('"\'')
                if len(date_part) >= 10:  # At least YYYY-MM-DD
                    date_part = date_part[:10]  # Just take YYYY-MM-DD part
                    obj[field] = f"{date_part}T00:00:00Z"

    # Recursively process nested objects
    for key, value in obj.items():
        if isinstance(value, dict):
            normalize_date_fields(value)
        elif isinstance(value, list):
            for item in value:
                if isinstance(item, dict):
                    normalize_date_fields(item)

    return obj


def _load_allowed_domains_from_schema() -> set[str]:
    """Load DomainEnum permissible values from the generated JSON schema.

    Falls back to empty set if the schema file is missing or malformed.
    """
    try:
        with open(SCHEMA_PATH, "r") as f:
            schema = json.load(f)
        defs = schema.get("$defs") or schema.get("definitions") or {}
        domain_def = defs.get("DomainEnum", {})
        # LinkML JSON Schema encodes enums as oneOf with const per value
        allowed = set()
        if "enum" in domain_def:
            allowed = set(domain_def["enum"])  # rare, but support if present
        else:
            for item in domain_def.get("oneOf", []):
                const = item.get("const")
                if isinstance(const, str):
                    allowed.add(const)
        return allowed
    except Exception:
        return set()


def find_invalid_domains(obj):
    """Return the top-level ``domains`` entries that are not DomainEnum values.

    Returns an empty list when the schema can't be read, matching
    ``sanitize_domains``, which then filters nothing.
    """
    allowed = _load_allowed_domains_from_schema()
    if not allowed or not isinstance(obj, dict) or not isinstance(obj.get("domains"), list):
        return []
    return [x for x in obj["domains"] if not (isinstance(x, str) and x in allowed)]


def _to_plain(value):
    """Convert str/dict/list subclasses (ruamel scalar strings, maps) to plain types."""
    if isinstance(value, dict):
        return {_to_plain(k): _to_plain(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_to_plain(v) for v in value]
    if isinstance(value, str):
        return str(value)
    return value


def write_normalized_page(fn, md_content, sanitize=True):
    """Write the validate normalizations back to ``fn``, touching only what changed.

    The normalizations are applied to a plain PyYAML parse of the page, the
    same parse ``write_frontmatter_minimal`` diffs against, so keys the
    normalizations didn't change can't look changed to the writer. With
    ``sanitize=False`` invalid domains are kept on the page.
    """
    metadata = frontmatter.load(fn).metadata
    metadata = coerce_string_like_fields(metadata)
    metadata = normalize_date_fields(metadata)
    if sanitize:
        metadata = sanitize_domains(metadata)
    return write_frontmatter_minimal(fn, _to_plain(metadata), md_content)


def sanitize_domains(obj):
    """Remove any domain entries not present in DomainEnum.

    - Expects obj to be a dict with optional 'domains': list[str]
    - Returns the same dict instance after in-place filtering.
    """
    allowed = _load_allowed_domains_from_schema()
    if not allowed:
        return obj

    def _filter_in_place(d):
        if isinstance(d, dict):
            # Only filter top-level 'domains' on Resource objects; avoid altering nested keys with same name
            if d is obj and isinstance(d.get("domains"), list):
                d["domains"] = [x for x in d["domains"] if isinstance(x, str) and x in allowed]
            # Recurse to children but do not filter nested 'domains' occurrences to keep scope tight
            for v in d.values():
                if isinstance(v, dict):
                    _filter_in_place(v)
                elif isinstance(v, list):
                    for it in v:
                        if isinstance(it, dict):
                            _filter_in_place(it)

    _filter_in_place(obj)
    return obj


def coerce_string_like_fields(obj):
    """
    Coerce certain scalar fields to be serialized as double-quoted strings.

    This is primarily to ensure YAML numeric-looking values (e.g., 1990) intended
    to be strings are quoted (e.g., "1990") so they validate correctly and remain
    strings on subsequent parses.

    Fields coerced (by key name, anywhere in the object):
      - year
      - version
      - latest_version
      - versions (list: each item coerced)
    """
    # Keys that should always be treated as strings (force quoted)
    scalar_keys_force_quote = {
        "year",
        "version",
        "latest_version",
        "id",
        "fairsharing_id",
        "infores_id",
        "doi",
        "value",
    }
    list_keys_force_quote = {"versions"}

    def _coerce_in_place(d):
        if isinstance(d, dict):
            for k, v in list(d.items()):
                # Recurse first into nested structures
                if isinstance(v, dict):
                    _coerce_in_place(v)
                elif isinstance(v, list):
                    if k in list_keys_force_quote:
                        new_list = []
                        for item in v:
                            if isinstance(item, (int, float)):
                                new_list.append(DQ(str(item)))
                            elif isinstance(item, str):
                                # Force quotes even if already string
                                new_list.append(DQ(item))
                            else:
                                new_list.append(item)
                        d[k] = new_list
                    else:
                        for item in v:
                            _coerce_in_place(item)
                else:
                    if k in scalar_keys_force_quote and v is not None:
                        if isinstance(v, (int, float)):
                            d[k] = DQ(str(v))
                        elif isinstance(v, str):
                            # Force quotes even if already string
                            d[k] = DQ(v)
        elif isinstance(d, list):
            for item in d:
                _coerce_in_place(item)

    _coerce_in_place(obj)
    return obj


if __name__ == "__main__":
    main()
