---
id: gene-expression-atlas-okn
license:
  display_note: 'No license is declared for this resource. This is the most restrictive
    license (permissive) among its sources: expressionatlas.'
  id: https://creativecommons.org/licenses/by/4.0/
  inferred_from:
  - expressionatlas
  label: CC-BY-4.0
  restrictiveness: permissive
  status: inferred
  unresolved_sources: []
name: Gene Expression Atlas
description: Selected studies from the Gene Expression Atlas (https://www.ebi.ac.uk/gxa/home).
activity_status: active
homepage_url: https://www.ebi.ac.uk/gxa/home
contacts:
- category: Individual
  label: Andrew Su
  contact_details:
  - contact_type: email
    value: asu@scripps.edu
  - contact_type: github
    value: andrewsu
- category: Individual
  label: Trish Whetzel
  contact_details:
  - contact_type: email
    value: plwhetzel@gmail.com
  - contact_type: github
    value: twhetzel
products:
- id: gene-expression-atlas-okn.graph
  name: Gene Expression Atlas OKN Graph
  description: RDF graph of the Gene Expression Atlas OKN knowledge graph, served
    via the FRINK federated knowledge network. Distributed by the Proto-OKN FRINK
    platform as an HDT file; the product URL always resolves to the latest release.
  category: GraphProduct
  format: hdt
  product_url: https://apps.okn.us/kgf/gene-expression-atlas-okn/latest/export/data.hdt
  original_source:
  - source: gene-expression-atlas-okn
    relation_type: prov:hadPrimarySource
  - source: expressionatlas
    relation_type: prov:wasDerivedFrom
- id: gene-expression-atlas-okn.sparql
  name: Gene Expression Atlas SPARQL
  description: SPARQL endpoint for Gene Expression Atlas
  category: ProgrammingInterface
  format: http
  product_url: https://apps.okn.us/gene-expression-atlas-okn/sparql
  original_source:
  - source: gene-expression-atlas-okn
    relation_type: prov:hadPrimarySource
- id: gene-expression-atlas-okn.tpf
  name: Gene Expression Atlas TPF
  description: Triple Pattern Fragments endpoint for Gene Expression Atlas
  category: ProgrammingInterface
  format: http
  product_url: https://apps.okn.us/kgf/gene-expression-atlas-okn/latest/tpf
  original_source:
  - source: gene-expression-atlas-okn
    relation_type: prov:hadPrimarySource
collection:
- okn
layout: resource_detail
category: KnowledgeGraph
creation_date: '2026-03-30T00:00:00Z'
last_modified_date: '2026-12-21T00:00:00Z'
domains:
- biomedical
- genomics
- gene expression profiling
rrid: SCR_007989
---
Gene Expression Atlas

## Description

Gene Expression Atlas OKN is a semantic knowledge graph derived from selected
EMBL-EBI Gene Expression Atlas studies. According to the OKN registry, it
captures 243 studies and 797 assays spanning differential expression
measurements across genes, anatomical entities, cell types, diseases,
developmental stages, and biological sex categories.

The graph is described as using Biolink-model-based structure to connect study
metadata, assays, and expression associations in a form suitable for systematic
cross-study exploration and integrative genomics analysis.

*This resource was automatically synchronized from the FRINK OKN registry.*
