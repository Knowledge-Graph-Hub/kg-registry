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
description: BioBricks ToxCast is an open knowledge graph for EPA ToxCast high-throughput
  screening data.
domains:
- toxicology
- drug discovery
- high-throughput screening
homepage_url: https://github.com/biobricks-ai/biobricks-okg
id: biobricks-toxcast
layout: resource_detail
license:
  display_note: 'No license is declared for this resource. This is the most restrictive
    license (public domain) among its sources: toxcast.'
  id: https://www.epa.gov/privacy/privacy-and-security-notice
  inferred_from:
  - toxcast
  label: EPA Data Usage & Privacy Notice (public domain / open government data)
  restrictiveness: public domain
  status: inferred
  unresolved_sources: []
name: BioBricks ToxCast
products:
- category: ProgrammingInterface
  description: SPARQL endpoint for BioBricks ToxCast
  format: http
  id: biobricks-toxcast.sparql
  name: BioBricks ToxCast SPARQL
  original_source:
  - source: biobricks-toxcast
    relation_type: prov:hadPrimarySource
  product_url: https://apps.okn.us/biobricks-toxcast/sparql
- id: biobricks-toxcast.tpf
  name: BioBricks ToxCast TPF
  description: Triple Pattern Fragments endpoint for BioBricks ToxCast
  category: ProgrammingInterface
  format: http
  product_url: https://apps.okn.us/kgf/biobricks-toxcast/latest/tpf
  original_source:
  - source: biobricks-toxcast
    relation_type: prov:hadPrimarySource
- category: GraphProduct
  id: biobricks-toxcast.graph
  name: BioBricks ToxCast Graph
  description: RDF knowledge graph (Turtle) repackaging EPA ToxCast high-throughput
    screening data as an open knowledge graph
  format: ttl
  product_url: https://github.com/biobricks-ai/biobricks-okg
  original_source:
  - source: biobricks-toxcast
    relation_type: prov:hadPrimarySource
  - source: toxcast
    relation_type: prov:wasDerivedFrom
repository: https://github.com/biobricks-ai/biobricks-okg
creation_date: '2025-12-08T00:00:00Z'
last_modified_date: '2026-12-21T00:00:00Z'
---
BioBricks ToxCast

## Automated Evaluation

- View the automated evaluation: [biobricks-toxcast automated evaluation](biobricks-toxcast_eval_automated.html)
