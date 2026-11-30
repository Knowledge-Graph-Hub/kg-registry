---
activity_status: active
category: KnowledgeGraph
contacts:
  - category: Organization
    contact_details:
      - contact_type: email
        value: kg@ebrains.eu
      - contact_type: url
        value: https://docs.kg.ebrains.eu/contact.html
    label: EBRAINS team
description: The EBRAINS Knowledge Graph (KG) is the metadata management system of the EBRAINS research infrastructure, originally built in the Human Brain Project. It is a multimodal JSON-LD metadata graph describing neuroscience datasets, models, software, and related contributors, specimens, and brain atlas locations, curated with the openMINDS metadata models and controlled vocabularies. It is publicly searchable through the KG Search (EBRAINS Find data) interface and programmatically accessible through the KG Core (MarmotGraph) API with EBRAINS IAM authentication.
domains:
  - biomedical
  - neuroscience
  - information technology
  - metadata
license:
  id: https://docs.kg.ebrains.eu/search-terms-of-use.html
  label: EBRAINS Knowledge Graph Terms and Conditions (per-dataset licenses apply)
homepage_url: https://docs.kg.ebrains.eu/
id: ebrains
layout: resource_detail
name: EBRAINS Knowledge Graph
products:
  - category: GraphProduct
    description: The EBRAINS Knowledge Graph itself, a metadata graph cataloging neuroscience datasets, models, and software contributed by researchers within the EBRAINS research infrastructure, accessed through the KG Search (EBRAINS Find data) interface.
    format: http
    id: ebrains.graph
    name: EBRAINS Knowledge Graph
    original_source:
      - source: ebrains
        relation_type: prov:hadPrimarySource
    secondary_source:
      - source: openminds
        relation_type: prov:wasInfluencedBy
    product_url: https://search.kg.ebrains.eu/
  - category: GraphicalInterface
    description: A visualization of the contents of the EBRAINS knowledge graph.
    format: http
    id: ebrains.stats
    name: KG Statistics
    original_source:
      - source: ebrains
        relation_type: prov:hadPrimarySource
    product_url: https://stats.kg.ebrains.eu/
  - category: ProgrammingInterface
    description: Interface for accessing the EBRAINS KG (KG Core, also known as the MarmotGraph API). Requests require an EBRAINS IAM access token, and some metadata needs additional access rights. The OpenAPI specification is at https://core.kg.ebrains.eu/v3/api-docs.
    format: http
    id: ebrains.api.core
    name: EBRAINS KG Core API
    original_source:
      - source: ebrains
        relation_type: prov:hadPrimarySource
    product_url: https://core.kg.ebrains.eu/swagger-ui/index.html
  - category: GraphicalInterface
    description: Web tool for building and running queries against the EBRAINS KG. Requires an EBRAINS login.
    format: http
    id: ebrains.querybuilder
    name: EBRAINS KG Query Builder
    original_source:
      - source: ebrains
        relation_type: prov:hadPrimarySource
    product_url: https://query.kg.ebrains.eu/
  - category: GraphicalInterface
    description: Curation tool for creating and editing EBRAINS KG metadata. Requires an EBRAINS login.
    format: http
    id: ebrains.editor
    name: EBRAINS KG Editor
    original_source:
      - source: ebrains
        relation_type: prov:hadPrimarySource
    product_url: https://editor.kg.ebrains.eu/
  - category: ProgrammingInterface
    description: fairgraph, a high-level Python library for working with openMINDS metadata in the EBRAINS KG (Apache-2.0).
    format: python
    id: ebrains.fairgraph
    name: fairgraph
    original_source:
      - source: ebrains
        relation_type: prov:hadPrimarySource
    secondary_source:
      - source: openminds
        relation_type: prov:wasInfluencedBy
    product_url: https://pypi.org/project/fairgraph/
repository: https://github.com/marmotgraph/marmotgraph-core
creation_date: '2025-05-01T00:00:00Z'
last_modified_date: '2026-11-30T00:00:00Z'
rrid: SCR_017612
---

EBRAINS Knowledge Graph

## Description

The EBRAINS Knowledge Graph is the metadata store of EBRAINS, the European
research infrastructure for brain research that grew out of the Human Brain
Project. Researchers and partners contribute datasets, models, and software, and
EBRAINS curators help describe them as linked JSON-LD metadata using the openMINDS
metadata models, ontologies, and controlled vocabularies, so that each resource is
findable and connected to its contributors, specimens, methods, and brain atlas
locations.

The KG is reached through several tools: KG Search (EBRAINS Find data) for public
browsing, the KG Query Builder and KG Editor for authenticated users, KG
Statistics for an overview of its contents, and the KG Core API, with Python
access through fairgraph.

## License

There is no single license for the KG. Under the KG Terms and Conditions, each
dataset carries its own license (commonly CC BY 4.0, CC0, or the EBRAINS Data Use
Agreement), and users must follow it and the citation policy. Metadata are shown
openly even for embargoed datasets. The KG Core software is Apache-2.0.

## Software

The live KG Core API identifies itself as the MarmotGraph API. The original
`HumanBrainProject/kg-core` repository was archived in 2023, and development
continues at https://github.com/marmotgraph/marmotgraph-core; the EBRAINS
documentation still links the archived repository.

## Automated Evaluation

- View the automated evaluation: [ebrains automated evaluation](ebrains_eval_automated.html)
