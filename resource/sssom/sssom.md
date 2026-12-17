---
activity_status: active
category: DataModel
contacts:
- category: Individual
  contact_details:
  - contact_type: github
    value: matentzn
  label: Nicolas Matentzoglu
  orcid: 0000-0002-7356-1779
creation_date: '2026-12-16T00:00:00Z'
description: The Simple Standard for Sharing Ontological Mappings (SSSOM) is a data
  model and exchange format for mappings between entities in ontologies, terminologies,
  and databases. It defines a tab-separated format, a set of metadata elements for
  the provenance and justification of each mapping, and a standard translation to
  OWL.
domains:
- general
- information technology
- metadata
homepage_url: https://mapping-commons.github.io/sssom/
id: sssom
last_modified_date: '2026-12-16T00:00:00Z'
layout: resource_detail
license:
  id: https://opensource.org/licenses/BSD-3-Clause
  label: BSD 3-Clause
name: Simple Standard for Sharing Ontological Mappings
products:
- category: DataModelProduct
  description: SSSOM data model as a LinkML schema, release 1.0.0. Mapping justifications
    use terms from the Semantic Mapping Vocabulary (SEMAPV).
  format: yaml
  id: sssom.schema
  latest_version: 1.0.0
  name: SSSOM LinkML Schema
  original_source:
  - relation_type: prov:hadPrimarySource
    source: sssom
  product_file_size: 32836
  product_url: https://raw.githubusercontent.com/mapping-commons/sssom/v1.0.0/src/sssom_schema/schema/sssom_schema.yaml
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: semapv
- category: DataModelProduct
  description: SSSOM data model as a JSON Schema, release 1.0.0.
  format: json
  id: sssom.jsonschema
  latest_version: 1.0.0
  name: SSSOM JSON Schema
  original_source:
  - relation_type: prov:hadPrimarySource
    source: sssom
  product_file_size: 36543
  product_url: https://raw.githubusercontent.com/mapping-commons/sssom/v1.0.0/project/jsonschema/sssom_schema.schema.json
- category: DataModelProduct
  description: SSSOM data model in OWL (Turtle), release 1.0.0.
  format: ttl
  id: sssom.owl
  latest_version: 1.0.0
  name: SSSOM OWL Schema
  original_source:
  - relation_type: prov:hadPrimarySource
    source: sssom
  product_file_size: 47898
  product_url: https://raw.githubusercontent.com/mapping-commons/sssom/v1.0.0/project/owl/sssom_schema.owl.ttl
- category: DataModelProduct
  description: SHACL shapes for validating SSSOM data, release 1.0.0.
  format: shacl
  id: sssom.shacl
  latest_version: 1.0.0
  name: SSSOM SHACL Shapes
  original_source:
  - relation_type: prov:hadPrimarySource
    source: sssom
  product_file_size: 33026
  product_url: https://raw.githubusercontent.com/mapping-commons/sssom/v1.0.0/project/shacl/sssom_schema.shacl.ttl
- category: DataModelProduct
  description: JSON-LD context for SSSOM, release 1.0.0.
  format: jsonld
  id: sssom.context
  latest_version: 1.0.0
  name: SSSOM JSON-LD Context
  original_source:
  - relation_type: prov:hadPrimarySource
    source: sssom
  product_file_size: 8435
  product_url: https://raw.githubusercontent.com/mapping-commons/sssom/v1.0.0/project/jsonld/sssom_schema.context.jsonld
- category: DocumentationProduct
  description: SSSOM specification and user documentation, with a 1.0 version and
    a development version.
  format: http
  id: sssom.docs
  name: SSSOM Documentation
  original_source:
  - relation_type: prov:hadPrimarySource
    source: sssom
  product_url: https://mapping-commons.github.io/sssom/
- category: ProcessProduct
  description: Python library and command-line toolkit for reading, validating, converting,
    and merging SSSOM mapping files.
  format: python
  id: sssom.sssom-py
  latest_version: 0.4.23
  license:
    id: https://opensource.org/licenses/MIT
    label: MIT
  name: sssom-py
  original_source:
  - relation_type: prov:hadPrimarySource
    source: sssom
  product_url: https://pypi.org/project/sssom/
  repository: https://github.com/mapping-commons/sssom-py
publications:
- authors:
  - Nicolas Matentzoglu
  - James P Balhoff
  - Susan M Bello
  - Chris Bizon
  - Matthew Brush
  - Tiffany J Callahan
  - Christopher G Chute
  - William D Duncan
  - Chris T Evelo
  - Davera Gabriel
  - John Graybeal
  - Alasdair Gray
  - Benjamin M Gyori
  - Melissa Haendel
  - Henriette Harmse
  - Nomi L Harris
  - Ian Harrow
  - Harshad B Hegde
  - Amelia L Hoyt
  - Charles T Hoyt
  - Dazhi Jiao
  - Ernesto Jiménez-Ruiz
  - Simon Jupp
  - Hyeongsik Kim
  - Sebastian Koehler
  - Thomas Liener
  - Qinqin Long
  - James Malone
  - James A McLaughlin
  - Julie A McMurry
  - Sierra Moxon
  - Monica C Munoz-Torres
  - David Osumi-Sutherland
  - James A Overton
  - Bjoern Peters
  - Tim Putman
  - Núria Queralt-Rosinach
  - Kent Shefchek
  - Harold Solbrig
  - Anne Thessen
  - Tania Tudorache
  - Nicole Vasilevsky
  - Alex H Wagner
  - Christopher J Mungall
  doi: 10.1093/database/baac035
  id: doi:10.1093/database/baac035
  journal: Database
  preferred: true
  title: A Simple Standard for Sharing Ontological Mappings (SSSOM)
  year: '2022'
repository: https://github.com/mapping-commons/sssom
semantic_farm_prefixes:
- sssom
synonyms:
- SSSOM
version: 1.0.0
---

# Simple Standard for Sharing Ontological Mappings

SSSOM is a community standard for sharing mappings between ontology terms and other entities. Each mapping is a
row with a subject, a predicate, an object and a justification, along with optional metadata on who or
what made the mapping and how confident it is. Justifications use terms from the Semantic Mapping Vocabulary (SEMAPV).

The current stable release is 1.0.0. Version 1.1.0 is in pre-release (1.1.0a6, 2026-11-22).
