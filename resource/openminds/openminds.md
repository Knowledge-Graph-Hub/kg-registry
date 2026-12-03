---
activity_status: active
category: DataModel
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: https://github.com/openMetadataInitiative
  - contact_type: email
    value: support@openmetadatainitiative.org
  label: open Metadata Initiative (OMI)
creation_date: '2026-11-30T00:00:00Z'
description: openMINDS (open Metadata Initiative for Neuroscience Data Structures)
  is an open-source metadata framework for describing research products as linked
  data, originally developed for neuroscience within the Human Brain Project and EBRAINS
  and now maintained by the open Metadata Initiative. It comprises interlocked, modular
  schema specifications (core, controlledTerms, SANDS, ephys, chemicals, computation,
  publications, neuroimaging, and more), instance libraries of well-defined terms
  such as licenses, content types, and brain atlases, and supporting tools for Python
  and MATLAB. It is the metadata model of the EBRAINS Knowledge Graph.
domains:
- information technology
- metadata
- neuroscience
homepage_url: https://openminds.docs.om-i.org/en/latest/
id: openminds
last_modified_date: '2026-11-30T00:00:00Z'
layout: resource_detail
license:
  id: https://opensource.org/licenses/MIT
  label: MIT
name: openMINDS metadata framework
products:
- category: DataModelProduct
  description: Complete, versioned collection (v1.0 to v5.0 and latest) of openMINDS
    schemas in openMINDS syntax (*.schema.omi.json).
  format: json
  id: openminds.schemas
  name: openMINDS Schemas
  original_source:
  - relation_type: prov:hadPrimarySource
    source: openminds
  product_url: https://github.com/openMetadataInitiative/openMINDS/tree/main/schemas
- category: DataModelProduct
  description: JSON listing of all openMINDS types with their definitions.
  format: json
  id: openminds.vocab
  name: openMINDS Vocabulary (Types)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: openminds
  product_file_size: 12942
  product_url: https://raw.githubusercontent.com/openMetadataInitiative/openMINDS/main/vocab/types.json
- category: Product
  description: openMINDS instance libraries of controlled terms, licenses, content
    types, brain atlases, and similar reference metadata, as JSON-LD.
  format: jsonld
  id: openminds.instances
  name: openMINDS Instance Libraries
  original_source:
  - relation_type: prov:hadPrimarySource
    source: openminds
  product_url: https://github.com/openMetadataInitiative/openMINDS_instances
- category: ProgrammingInterface
  description: Python package for creating and validating openMINDS metadata.
  format: python
  id: openminds.python
  name: openMINDS Python Package
  original_source:
  - relation_type: prov:hadPrimarySource
    source: openminds
  product_url: https://pypi.org/project/openminds/
- category: DocumentationProduct
  description: Documentation of the openMINDS schema specifications.
  format: http
  id: openminds.docs
  name: openMINDS Documentation
  original_source:
  - relation_type: prov:hadPrimarySource
    source: openminds
  product_url: https://openminds.docs.om-i.org/en/latest/schema_specifications.html
- category: GraphProduct
  description: The EBRAINS Knowledge Graph itself, a metadata graph cataloging neuroscience
    datasets, models, and software contributed by researchers within the EBRAINS research
    infrastructure, accessed through the KG Search (EBRAINS Find data) interface.
  format: http
  id: ebrains.graph
  name: EBRAINS Knowledge Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ebrains
  product_url: https://search.kg.ebrains.eu/
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: openminds
- category: ProgrammingInterface
  description: fairgraph, a high-level Python library for working with openMINDS metadata
    in the EBRAINS KG (Apache-2.0).
  format: python
  id: ebrains.fairgraph
  name: fairgraph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ebrains
  product_url: https://pypi.org/project/fairgraph/
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: openminds
repository: https://github.com/openMetadataInitiative/openMINDS
rrid: SCR_023173
synonyms:
- openMINDS
---
# openMINDS metadata framework

openMINDS is a set of metadata models for describing research products, such as
datasets, models, software, and the people, specimens, and methods behind them,
as linked data. It began in the Human Brain Project as the metadata model for the
EBRAINS Knowledge Graph and is now maintained by the open Metadata Initiative.
The framework is modular: separate schema sets cover core research products,
controlled terms, anatomical locations (SANDS), electrophysiology, chemicals,
computation, publications, and neuroimaging. Instance libraries provide shared
terms such as licenses, content types, and brain atlas versions.

All metadata models are released under the MIT license. openMINDS also has a
FAIRsharing record (DOI 10.25504/FAIRsharing.6ac6aa). The original
`HumanBrainProject/openMINDS` repository is archived; development continues under
the open Metadata Initiative. The old openminds.ebrains.eu site has an invalid TLS
certificate and redirects to older documentation.