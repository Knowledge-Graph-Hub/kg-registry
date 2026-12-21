---
activity_status: active
category: KnowledgeGraph
collection:
- okn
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
description: BioBricks PubChem Annotations is an open knowledge graph of chemical
  annotations from PubChem.
domains:
- chemistry and biochemistry
homepage_url: https://github.com/biobricks-ai/pubchem-annotations-kg
id: biobricks-pubchem-annotations
layout: resource_detail
license:
  display_note: 'No license is declared for this resource. This is the most restrictive
    license (public domain) among its sources: pubchem.'
  id: https://www.ncbi.nlm.nih.gov/home/about/policies/
  inferred_from:
  - pubchem
  label: Public Domain
  restrictiveness: public domain
  status: inferred
  unresolved_sources: []
name: BioBricks PubChem Annotations
products:
- category: ProgrammingInterface
  description: SPARQL endpoint for BioBricks PubChem Annotations
  format: http
  id: biobricks-pubchem-annotations.sparql
  name: BioBricks PubChem Annotations SPARQL
  original_source:
  - source: biobricks-pubchem-annotations
    relation_type: prov:hadPrimarySource
  product_url: https://apps.okn.us/biobricks-pubchem-annotations/sparql
- id: biobricks-pubchem-annotations.tpf
  name: BioBricks PubChem Annotations TPF
  description: Triple Pattern Fragments endpoint for BioBricks PubChem Annotations
  category: ProgrammingInterface
  format: http
  product_url: https://apps.okn.us/kgf/biobricks-pubchem-annotations/latest/tpf
  original_source:
  - source: biobricks-pubchem-annotations
    relation_type: prov:hadPrimarySource
- category: GraphProduct
  id: biobricks-pubchem-annotations.graph
  name: BioBricks PubChem Annotations Graph
  description: RDF knowledge graph (Turtle) repackaging PubChem chemical annotations
    as an open knowledge graph
  format: ttl
  product_url: https://github.com/biobricks-ai/pubchem-annotations-kg
  original_source:
  - source: biobricks-pubchem-annotations
    relation_type: prov:hadPrimarySource
  - source: pubchem
    relation_type: prov:wasDerivedFrom
repository: https://github.com/biobricks-ai/pubchem-annotations-kg
creation_date: '2025-12-08T00:00:00Z'
last_modified_date: '2026-12-21T00:00:00Z'
---
BioBricks PubChem Annotations

## Automated Evaluation

- View the automated evaluation: [biobricks-pubchem-annotations automated evaluation](biobricks-pubchem-annotations_eval_automated.html)
