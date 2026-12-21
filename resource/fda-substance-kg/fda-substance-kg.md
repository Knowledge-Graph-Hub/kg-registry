---
activity_status: active
category: KnowledgeGraph
collection:
- okn
contacts:
- category: Individual
  contact_details:
  - contact_type: email
    value: roche0619@outlook.com
  - contact_type: github
    value: Roche619
  label: Roche de Guzman
creation_date: '2026-12-21T00:00:00Z'
description: FDA's Global Substance Registration System (GSRS) and UNII substance
  identifiers as RDF, with CAS, PubChem, DSSTox, RxCUI and other cross-references
  for linking drugs, foods, cosmetics, devices and chemical-safety graphs.
domains:
- chemistry and biochemistry
- cheminformatics
- pharmacology
funding:
- National Science Foundation (NSF) (2535091)
homepage_url: https://github.com/medical-device-design/FDA-kg
id: fda-substance-kg
last_modified_date: '2026-12-21T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/publicdomain/zero/1.0/
  label: CC0 1.0
name: FDA Substance Knowledge Graph
products:
- category: ProgrammingInterface
  description: Triple Pattern Fragments endpoint for FDA Substance Knowledge Graph
  format: http
  id: fda-substance-kg.tpf
  name: FDA Substance Knowledge Graph TPF
  original_source:
  - relation_type: prov:hadPrimarySource
    source: fda-substance-kg
  product_url: https://apps.okn.us/kgf/fda-substance-kg/latest/tpf
- category: GraphProduct
  description: FDA Substance Knowledge Graph, as an HDT file from the Proto-OKN FRINK
    platform. The product URL always resolves to the latest release.
  format: hdt
  id: fda-substance-kg.graph
  latest_version: v0.0.1
  name: FDA Substance Knowledge Graph (HDT)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: fda-substance-kg
  - relation_type: prov:hadPrimarySource
    source: unii
  - relation_type: prov:hadPrimarySource
    source: openfda
  - relation_type: prov:wasInfluencedBy
    source: pubchem
  - relation_type: prov:wasInfluencedBy
    source: dsstoxdb
  - relation_type: prov:wasInfluencedBy
    source: rxnorm
  product_file_size: 1243450291
  product_url: https://apps.okn.us/kgf/fda-substance-kg/latest/export/data.hdt
repository: https://github.com/medical-device-design/FDA-kg
---
FDA Substance Knowledge Graph

## Description

FDA's Global Substance Registration System (GSRS) and UNII substance identifiers as RDF, with CAS, PubChem, DSSTox, RxCUI and other cross-references for linking drugs, foods, cosmetics, devices and chemical-safety graphs.

The graph is built from two openFDA datasets: GSRS (167,385 substance records) and the UNII list (176,619 identifiers). Release v0.0.1, published on FRINK in November 2026, holds 53,082,763 triples. Each substance is one node, identified by its UNII or, if it has none, by its GSRS UUID. Names, codes, structures and relationships to other substances are attached as child nodes.

*This resource was automatically synchronized from the FRINK OKN registry.*