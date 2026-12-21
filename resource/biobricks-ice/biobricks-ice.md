---
activity_status: active
category: KnowledgeGraph
collection:
- okn
- nams
contacts:
- category: Individual
  label: Tom Luechtefeld
  contact_details:
  - contact_type: email
    value: tom@insilica.co
  - contact_type: github
    value: tomlue
- category: Individual
  contact_details:
  - contact_type: email
    value: tom@insilica.co
  label: Tom Luechtefeld
description: BioBricks ICE (Integrated Chemical Environment) is an open knowledge
  graph for cheminformatics and chemical safety data from EPA's CompTox database.
domains:
- chemistry and biochemistry
- toxicology
- cheminformatics
homepage_url: https://github.com/biobricks-ai/biobricks-okg
id: biobricks-ice
layout: resource_detail
license:
  id: https://opensource.org/licenses/MIT
  label: MIT License
name: BioBricks ICE
products:
- category: ProgrammingInterface
  description: SPARQL endpoint for BioBricks ICE
  format: http
  id: biobricks-ice.sparql
  name: BioBricks ICE SPARQL
  original_source:
  - source: biobricks-ice
    relation_type: prov:hadPrimarySource
  product_url: https://apps.okn.us/biobricks-ice/sparql
- id: biobricks-ice.tpf
  name: BioBricks ICE TPF
  description: Triple Pattern Fragments endpoint for BioBricks ICE
  category: ProgrammingInterface
  format: http
  product_url: https://apps.okn.us/kgf/biobricks-ice/latest/tpf
  original_source:
  - source: biobricks-ice
    relation_type: prov:hadPrimarySource
- category: GraphProduct
  id: biobricks-ice.graph
  name: BioBricks ICE Knowledge Graph
  description: RDF knowledge graph repackaging ICE (Integrated Chemical Environment)
    cheminformatics and chemical safety data, built and published from the biobricks-okg
    repository.
  format: ttl
  product_url: https://github.com/biobricks-ai/biobricks-okg
  original_source:
  - source: biobricks-ice
    relation_type: prov:hadPrimarySource
  - source: nice
    relation_type: prov:wasDerivedFrom
repository: https://github.com/biobricks-ai/biobricks-okg
creation_date: '2025-12-08T00:00:00Z'
last_modified_date: '2026-12-21T00:00:00Z'
---
BioBricks ICE

## Automated Evaluation

- View the automated evaluation: [biobricks-ice automated evaluation](biobricks-ice_eval_automated.html)
