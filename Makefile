# Makefile for KG-Registry site
#
# This file contains commands for validating and generating
# configuration files for the KG-Registry website.
# The `util/` directory contains additional scripts
# called from this Makefile.
# It is intended to be run on a Unix system (Linux, Mac OS X)
# **before** the site is built using
# [Jekyll](http://jekyllrb.com).
#
# Software requirements:
#
# - [GNU Make](http://www.gnu.org/software/make/)
# - [Python 3](https://www.python.org/downloads/)
# - [PyYAML](http://pyyaml.org/wiki/PyYAML)
# - [SPARQLWrapper](https://pypi.python.org/pypi/SPARQLWrapper)
#
# Run `make` in this directory to update all generated files
# (i.e. the default `all` task).
# Make does its best to detect changes and run only the required tasks,
# but sometimes it helps to delete the target files first by running `make clean`
#
# WARNING: Makefiles contain significant tab characters!
# Before editing this file, ensure that your editor is not set up to convert tabs
# to spaces, and then use tabs to indent recipe lines.


### Configuration

RUN = uv run
QUALITY_DASHBOARD_CHECK_LINKS ?= yes
QUALITY_DASHBOARD_LINK_FLAGS = $(if $(filter yes YES true TRUE 1,$(QUALITY_DASHBOARD_CHECK_LINKS)),--check-links,--no-check-links)
QUALITY_DASHBOARD_JSON = reports/quality-dashboard.json
TAXON_MAPPING_USE_OAKLIB ?= no
TAXON_MAPPING_OAK_FLAG = $(if $(filter yes YES true TRUE 1,$(TAXON_MAPPING_USE_OAKLIB)),--use-oaklib,--no-use-oaklib)
DUCKDB_WASM_FILES = assets/js/duckdb/duckdb-mvp.wasm assets/js/duckdb/duckdb-browser-mvp.worker.js

# All resource .md files
# Note this includes pages for individual products, too
# Those are used to build their own pages but are not included in
# the main registry table
RESOURCES := $(shell find resource -type f -name '*.md')

# All organization .md files
ORGANIZATIONS := $(shell find org -type f -name '*.md')

# Path to the source KG-Registry schema
SOURCE_SCHEMA = src/kg_registry/kg_registry_schema/schema/kg_registry_schema.yaml

# Path to the combined KG-Registry schema, with all modules
# This needs to be built before doing metadata extraction
SOURCE_SCHEMA_ALL = src/kg_registry/kg_registry_schema/schema/kg_registry_schema_all.yaml

# Path to the generated KG-Registry schema docs
SCHEMA_DOC_DIR = docs/schema

# Path to the generated KG-Registry schema directory
SCHEMA_DIR = src/kg_registry/kg_registry_schema

### Main Tasks
.PHONY: all pull_and_build test pull clean sync-obo-foundry sync-frink sync-kg-bioportal quality-dashboard check-artifacts

all: \
	ingest-kg-monarch \
	sync-frink \
	sync-obo-foundry \
	sync-kg-bioportal \
	_config.yml \
	registry/kgs.jsonld \
	registry/kgs-summary.json \
	registry/kgs.ttl \
	registry/parquet \
	registry/taxon_mapping.yaml \
	registry/parquet-downloads.html \
	registry/organizations.yml \
	$(DUCKDB_WASM_FILES) \
	$(SOURCE_SCHEMA_ALL) \
	refresh-schema \
	quality-dashboard \
	reports/license-inference.tsv

# This is minimal for now, but
# will be expanded to include other docs
# requiring dynamic updates
docs: schema-docs

pull:
	git pull

pull_and_build: pull all

test: reports/metadata-grid.html _config.yml tox

### Source-specific ingests

# Pull KG-Monarch QC counts and update resource metadata
.PHONY: ingest-kg-monarch
ingest-kg-monarch:
	$(RUN) python src/kg_registry/ingests/kg-monarch/kg-monarch.py

# Sync FRINK OKN registry graphs to KG-Registry
.PHONY: sync-frink sync-frink-dry-run sync-frink-test sync-frink-seed-state

sync-frink-dry-run:
	$(RUN) python util/sync_frink.py --dry-run --verbose --conflicts-report reports/frink_sync_conflicts.tsv

sync-frink-test:
	$(RUN) python util/sync_frink.py --limit 5 --verbose

# Full sync of FRINK graphs. A synced field changes only when FRINK changed it
# since the last sync (cache/frink_sync_state.yml); fields that differ locally
# and upstream keep the local value and are listed in
# reports/frink_sync_conflicts.tsv.
sync-frink:
	$(RUN) python util/sync_frink.py --verbose --conflicts-report reports/frink_sync_conflicts.tsv

# Record current FRINK values as the sync baseline without changing any page.
# Only safe when the pages match FRINK (or differ only by local corrections).
sync-frink-seed-state:
	$(RUN) python util/sync_frink.py --seed-state

# Sync OBO Foundry ontologies to KG-Registry
.PHONY: sync-obo-foundry sync-obo-foundry-dry-run sync-obo-foundry-test sync-obo-foundry-seed-state

# Dry run to see what would be synced
sync-obo-foundry-dry-run:
	$(RUN) python util/sync_obo_foundry.py --dry-run --verbose --conflicts-report reports/obo_sync_conflicts.tsv

# Test sync with limited number of ontologies
sync-obo-foundry-test:
	$(RUN) python util/sync_obo_foundry.py --limit 5 --verbose

# Full sync of OBO Foundry ontologies. A synced field changes only when OBO
# Foundry changed it since the last sync (cache/obo_sync_state.yml); fields
# edited both locally and upstream keep the local value and are listed in
# reports/obo_sync_conflicts.tsv.
sync-obo-foundry:
	$(RUN) python util/sync_obo_foundry.py --verbose --conflicts-report reports/obo_sync_conflicts.tsv

# Record current OBO Foundry values as the sync baseline without changing pages.
sync-obo-foundry-seed-state:
	$(RUN) python util/sync_obo_foundry.py --seed-state

# Add KG-Bioportal KGX transform products to matching KG-Registry resources.
# This does not create resources -- see docs/kg-bioportal-sync.md.
.PHONY: sync-kg-bioportal sync-kg-bioportal-dry-run sync-kg-bioportal-test

# Dry run to see what would be synced
sync-kg-bioportal-dry-run:
	$(RUN) python util/sync_kg_bioportal.py --dry-run --verbose

# Test sync with a limited number of manifest entries
sync-kg-bioportal-test:
	$(RUN) python util/sync_kg_bioportal.py --limit 50 --verbose

# Full sync of KG-Bioportal transforms
sync-kg-bioportal:
	$(RUN) python util/sync_kg_bioportal.py --verbose

# Sync Translator release metadata to KG-Registry
.PHONY: sync-translator sync-translator-dry-run

sync-translator-dry-run:
	$(RUN) python util/sync_translator.py --dry-run --verbose

sync-translator:
	$(RUN) python util/sync_translator.py --verbose

# Build the combined schema
# Also write proper yaml header to it
$(SOURCE_SCHEMA_ALL):
	$(RUN) gen-linkml -o $@ -f 'yaml' $(SOURCE_SCHEMA)
	@echo '---' | cat - $@ > $@.tmp && mv $@.tmp $@

# Remove and/or revert all targets to their repository versions
clean:
	rm -Rf registry/kgs.nt registry/kgs.ttl registry/kgs.yml registry/organizations.yml registry/parquet registry/taxon_mapping.yaml jenkins-output.txt _site/ tmp/ reports/
	git checkout _config.yml registry/kgs.jsonld registry/kgs-summary.json registry/kgs.yml

clean-schema:
	rm -Rf src/kg_registry/kg_registry_schema/datamodel/*.py src/kg_registry/kg_registry_schema/*.json src/kg_registry/kg_registry_schema/schema/kg_registry_schema_all.yaml

clean-cache:
	rm -f cache/obo_foundry_cache.yml cache/frink_registry_cache.yaml cache/kg_bioportal_cache.yaml cache/url_status_cache.yml cache/quality_url_status_cache.yml cache/publication_reference_validation.yml cache/kgregistry-infores.sssom.tsv cache/infores_catalog.yaml
	rm -Rf cache/scicrunch_resolver
	rm -f cache/semantic_farm_registry.json
	@echo "✅ Cleared cache files"

### Directories:

cache:
	mkdir -p $@

tmp:
	mkdir -p $@

reports:
	mkdir -p $@

### Build Configuration Files

# Create the site-wide config file by combining all metadata on resources
#  and combining with site-wide metadata.
#
# Note that anything in _config.yml is accessible to any liquid template via the
# `sites` object - think of it like the global database
#
# (this is somewhat hacky, but concatenating these yamls is safe)
_config.yml: _config_header.yml registry/kgs.yml
	cat $^ > $@.tmp && mv $@.tmp $@

# Sort resources based on the validation (metadata-grid)
registry/kgs.yml: reports/metadata-grid.csv
	./util/sort-resources.py tmp/unsorted-resources-with-sizes.yml $< $@ && rm -rf tmp

# Generate Parquet files
registry/parquet: registry/kgs.yml
	mkdir -p registry/parquet
	$(RUN) python -m kg_registry.cli parquet sync
	@echo "✅ Parquet files generated in registry/parquet/"

# Generate taxon hierarchy mapping for hierarchical filtering on main page
registry/taxon_mapping.yaml: registry/parquet
	$(RUN) python util/generate_taxon_mapping.py \
		--parquet-dir registry/parquet \
		--output registry/taxon_mapping.yaml \
		--include-all-taxa \
		$(TAXON_MAPPING_OAK_FLAG)
	@echo "✅ Taxon mapping generated in registry/taxon_mapping.yaml"

registry/parquet-downloads.html: registry/parquet
	@echo "✅ Parquet downloads page is ready"

# Download DuckDB WASM files for browser
$(DUCKDB_WASM_FILES):
	@echo "Downloading DuckDB WASM files..."
	mkdir -p assets/js/duckdb
	curl -s -L -o assets/js/duckdb/duckdb-browser.mjs https://cdn.jsdelivr.net/npm/@duckdb/duckdb-wasm@1.29.0/dist/duckdb-browser.mjs
	curl -s -L -o assets/js/duckdb/duckdb-browser-mvp.worker.js https://cdn.jsdelivr.net/npm/@duckdb/duckdb-wasm@1.29.0/dist/duckdb-browser-mvp.worker.js
	curl -s -L -o assets/js/duckdb/duckdb-mvp.wasm https://cdn.jsdelivr.net/npm/@duckdb/duckdb-wasm@1.29.0/dist/duckdb-mvp.wasm
	@echo "✅ DuckDB WASM files downloaded"

# Use a generic yaml->json conversion, but adding a @content
registry/kgs.jsonld: registry/kgs.yml
	./util/yaml2json.py $< > $@.tmp && mv $@.tmp $@

# Slim summary JSON with only the fields the home page table needs.
# The full kgs.jsonld is ~30 MB; this is a fraction of that size so the
# main page loads quickly. See util/make_summary_json.py.
registry/kgs-summary.json: registry/kgs.yml
	./util/make_summary_json.py $< > $@.tmp && mv $@.tmp $@

# Generate Turtle RDF serialization from YAML
registry/kgs.ttl: registry/kgs.yml
	$(RUN) python ./util/yaml2ttl.py $< $@.tmp && mv $@.tmp $@

# Verify the derived artifacts agree with registry/kgs.yml. Run after `make all`
# so a file that failed to regenerate -- or regenerated but never got committed --
# fails loudly instead of quietly serving stale data to the site.
check-artifacts:
	$(RUN) python ./util/check_generated_artifacts.py

### Validate Configuration Files

# Generate both a report of the violations and a grid of all results
# The grid is later used to sort the resources on the home page
# Validation uses parallel execution by default (5-10x faster)
# Set PARALLEL_VALIDATION=no to use sequential validation
RESULTS = reports/metadata-violations.tsv reports/metadata-grid.csv
reports/metadata-grid.csv: tmp/unsorted-resources-with-sizes.yml sync-frink sync-obo-foundry sync-kg-bioportal | extract-metadata reports
	./util/validate-metadata.py $< $(RESULTS)

# generate an HTML output of the metadata grid
# TODO: determine where this output belongs
reports/metadata-grid.html: reports/metadata-grid.csv
	./util/create-html-grid.py $< $@

# Extract metadata from each resource .md file and combine into single yaml
# Also create product pages where needed
# and propagate product entries to related resources
# But don't show the whole command because it is very long
tmp/resource-files.txt: $(RESOURCES) | tmp
	@find resource -type f -name '*.md' | LC_ALL=C sort > $@.tmp && mv $@.tmp $@

tmp/unsorted-resources.yml: tmp/resource-files.txt | tmp
	@$(RUN) python ./util/extract-metadata.py concat -o $@.tmp @$< && mv $@.tmp $@

# Populate infores identifiers for resources and products
# This step updates the resource markdown files with infores_id fields
# and adds original_source entries based on provenance relationships
.PHONY: populate-infores-ids
populate-infores-ids: tmp/unsorted-resources.yml
	$(RUN) python util/populate_infores_ids.py

# Populate SciCrunch RRIDs for resources (backfill; not part of the build pipeline).
# Seeds known RRIDs and confirms candidates via the open resolver. Set
# SCICRUNCH_API_KEY to enable search-based discovery; without it, unconfirmed
# resources are listed in reports/rrid_candidates.tsv.
.PHONY: populate-rrids populate-rrids-dry-run populate-rrids-seed
populate-rrids:
	$(RUN) python util/populate_rrids.py

# Preview what RRIDs would be populated (dry run)
populate-rrids-dry-run:
	$(RUN) python util/populate_rrids.py --dry-run --verbose

# Write only the known seed RRIDs (no SciCrunch search)
populate-rrids-seed:
	$(RUN) python util/populate_rrids.py --seed-only

# Populate Semantic Farm (https://semantic.farm) prefixes for resources
# (sync step; not part of the build pipeline). Downloads the registry into
# cache/semantic_farm_registry.json, writes semantic_farm_prefixes for gated
# matches, and lists the rest in reports/semantic_farm_candidates.tsv.
# Curated include/exclude pairs live in util/semantic_farm_overrides.yaml.
.PHONY: populate-semantic-farm populate-semantic-farm-dry-run
populate-semantic-farm:
	$(RUN) python util/populate_semantic_farm_prefixes.py --force-download

# Preview what Semantic Farm prefixes would be populated (dry run)
populate-semantic-farm-dry-run:
	$(RUN) python util/populate_semantic_farm_prefixes.py --dry-run

# Retrieve file sizes for products with URLs and update product_file_size field
# Use parallel version by default for speed (10x faster)
# Set PARALLEL=no to use the original sequential version
# Set MAX_WORKERS=N to control parallelism (default: 10)
PARALLEL ?= yes
MAX_WORKERS ?= 10

# Parallel validation settings (5-10x faster for validation)
# Set PARALLEL_VALIDATION=no to use sequential validation
# Set PARALLEL_WORKERS=N to control validation parallelism (default: 10)
export PARALLEL_VALIDATION ?= yes
export PARALLEL_WORKERS ?= 10

ifeq ($(PARALLEL),yes)
tmp/unsorted-resources-with-sizes.yml: tmp/unsorted-resources.yml populate-infores-ids
	$(RUN) python util/retrieve-file-sizes-parallel.py --max-workers $(MAX_WORKERS) $< $@.tmp && mv $@.tmp $@
else
tmp/unsorted-resources-with-sizes.yml: tmp/unsorted-resources.yml populate-infores-ids
	$(RUN) python util/retrieve-file-sizes.py $< $@.tmp && mv $@.tmp $@
endif

# Run validation, including with LinkML validator
# But don't show the whole command because it is very long
# These commands need the combined schema to be built first
extract-metadata: tmp/resource-files.txt $(SOURCE_SCHEMA_ALL)
	@$(RUN) ./util/extract-metadata.py validate --warn-publication-reference-validation @$<

prettify: tmp/resource-files.txt $(SOURCE_SCHEMA_ALL)
	@$(RUN) ./util/extract-metadata.py prettify @$<

# Run tox tests (requires `pip install tox`)
tox:
	tox -e py

#############################
## Single-file Convenience ##
#############################

.PHONY: validate-file prettify-file cache-publication-references validate-publication-reference-cache populate-infores-dry-run populate-infores-force

# Validate a single resource markdown file
# Usage: make validate-file FILE=resource/<path>/<name>.md
validate-file:
	@if [ -z "$(FILE)" ]; then \
	  echo "Usage: make validate-file FILE=resource/<path>/<name>.md"; \
	  exit 1; \
	fi
	@if [ ! -f "$(FILE)" ]; then \
	  echo "File not found: $(FILE)"; \
	  exit 1; \
	fi
	@./util/extract-metadata.py validate --strict-domains "$(FILE)"

# Fetch missing publication references into the linkml-reference-validator cache.
cache-publication-references: tmp/resource-files.txt
	@$(RUN) ./util/extract-metadata.py validate --fetch-publication-references @$<

# Require every publication reference to have cached metadata.
validate-publication-reference-cache: tmp/resource-files.txt
	@$(RUN) ./util/extract-metadata.py validate --require-publication-reference-cache @$<

# Prettify a single resource markdown file
# Usage: make prettify-file FILE=resource/<path>/<name>.md
prettify-file:
	@if [ -z "$(FILE)" ]; then \
	  echo "Usage: make prettify-file FILE=resource/<path>/<name>.md"; \
	  exit 1; \
	fi
	@if [ ! -f "$(FILE)" ]; then \
	  echo "File not found: $(FILE)"; \
	  exit 1; \
	fi
	@./util/extract-metadata.py prettify "$(FILE)"

# Preview what infores IDs would be populated (dry run)
populate-infores-dry-run:
	$(RUN) python util/populate_infores_ids.py --dry-run --verbose

# Force re-download of infores mapping files and populate
populate-infores-force:
	$(RUN) python util/populate_infores_ids.py --force-download

##############################
## Organization Validation  ##
##############################

.PHONY: validate-orgs validate-org-file

# Validate all organization markdown files
validate-orgs: $(SOURCE_SCHEMA_ALL)
	@$(RUN) python util/validate-organizations.py $(ORGANIZATIONS)

# Validate a single organization markdown file
# Usage: make validate-org-file FILE=org/<name>/<name>.md
validate-org-file:
	@if [ -z "$(FILE)" ]; then \
	  echo "Usage: make validate-org-file FILE=org/<name>/<name>.md"; \
	  exit 1; \
	fi
	@if [ ! -f "$(FILE)" ]; then \
	  echo "File not found: $(FILE)"; \
	  exit 1; \
	fi
	@$(RUN) python util/validate-organizations.py "$(FILE)"

##############################
## Organization Registry    ##
##############################

# Combine all organization files into a single YAML for download
registry/organizations.yml: $(ORGANIZATIONS)
	@$(RUN) python util/combine-organizations.py -o $@

# Create stub Resource pages for infores entries not in KG-Registry
# Usage: make create-infores-stubs [ARGS="--only-simple --limit 10"]
.PHONY: create-infores-stubs create-infores-stubs-dry-run create-infores-stubs-simple
create-infores-stubs:
	$(RUN) python util/create_infores_stubs.py $(ARGS)

# Preview stub creation without actually creating files
create-infores-stubs-dry-run:
	$(RUN) python util/create_infores_stubs.py --dry-run

# Create stubs only for simple infores IDs (no hyphens)
create-infores-stubs-simple:
	$(RUN) python util/create_infores_stubs.py --only-simple

##########################
## Metadata Maintenance ##
##########################

quality-dashboard: $(RESOURCES) util/generate-quality-dashboard.py util/reference_validation.py | reports
	$(RUN) python util/generate-quality-dashboard.py --output $(QUALITY_DASHBOARD_JSON) $(QUALITY_DASHBOARD_LINK_FLAGS)

# Backward-compatible file target alias.
$(QUALITY_DASHBOARD_JSON): quality-dashboard
	@:

#########################
## License Inheritance ##
#########################

# Infer licenses for KnowledgeGraph and Aggregator resources that declare none,
# from the most restrictive license among their upstream sources.
# This also runs as part of the concat step, so `make` keeps it current.
.PHONY: infer-licenses infer-licenses-dry-run license-report

infer-licenses:
	$(RUN) python util/infer_licenses.py

infer-licenses-dry-run:
	$(RUN) python util/infer_licenses.py --dry-run

license-report: reports/license-inference.tsv

# The report is regenerated by `make all` so its conflict rows track the pages.
reports/license-inference.tsv: $(RESOURCES) util/license_inference.py util/infer_licenses.py | reports
	$(RUN) python util/infer_licenses.py --dry-run --report $@

# Generate schema documentation
# and add the frontmatter to each page
schema-docs:
	$(RUN) gen-doc -d $(SCHEMA_DOC_DIR) $(SOURCE_SCHEMA)
	for file in $(SCHEMA_DOC_DIR)/*; do \
		sed -i 's/\.md)/\.html)/g' $$file; \
		sed -i 's/href "..\/\([^"\/]*\)\/\?"/href "\1.html"/g' $$file; \
		echo "---\nlayout: schema_doc\nmermaid: true\n---\n\n$$(cat $$file)" > $$file; \
	done
	# Work around LinkML generating License.md and license.md, which collide
	# on case-insensitive filesystems. Keep the class page unchanged and move
	# the lower-case slot page to a distinct generated filename.
	if [ -f $(SCHEMA_DOC_DIR)/license.md ]; then \
		mv $(SCHEMA_DOC_DIR)/license.md $(SCHEMA_DOC_DIR)/license_slot.md; \
	fi
	find $(SCHEMA_DOC_DIR) -type f -name '*.md' -exec sed -i \
		-e 's/(license\.html)/(license_slot.html)/g' \
		-e 's/href "license\.html"/href "license_slot.html"/g' {} +

# Generate the schema files
# This needs the PHONY here to ensure that the full schema gets rebuilt
.PHONY: refresh-schema $(SOURCE_SCHEMA_ALL)

refresh-schema: clean-schema $(SCHEMA_DIR)/datamodel/kg_registry_schema.py $(SOURCE_SCHEMA_ALL) $(SCHEMA_DIR)/kg_registry_schema.json
	$(RUN) gen-linkml -o $(SOURCE_SCHEMA_ALL) -f 'yaml' $(SOURCE_SCHEMA)
	@echo '---' | cat - $(SOURCE_SCHEMA_ALL) > $(SOURCE_SCHEMA_ALL).tmp && mv $(SOURCE_SCHEMA_ALL).tmp $(SOURCE_SCHEMA_ALL)
	mkdir -p _data
	cp $(SOURCE_SCHEMA_ALL) _data/schema.yaml

$(SCHEMA_DIR)/datamodel/%.py: $(SCHEMA_DIR)/schema/%.yaml
	$(RUN) gen-pydantic $< > $@

$(SCHEMA_DIR)/%.json: $(SCHEMA_DIR)/schema/%.yaml
	$(RUN) gen-json-schema $< > $@

include kg.Makefile
