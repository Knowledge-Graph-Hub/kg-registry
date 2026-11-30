---
activity_status: active
category: KnowledgeGraph
collection:
- okn
contacts:
- category: Individual
  label: Mahir Morshed
  contact_details:
  - contact_type: email
    value: morshedm@renci.org
  - contact_type: github
    value: mahir256
description: A subset of Wikidata consisting of mappings between Wikidata entities (mostly
  items) and external identifiers on those entities, represented as RDF IRIs. It is
  produced by taking the external-identifier triples from the Wikidata RDF dump and
  converting Wikidata's custom predicates to standard predicates, mainly skos:exactMatch
  (about 26 million mappings), plus owl:equivalentClass, owl:equivalentProperty, rdfs:subPropertyOf,
  and skos:narrowMatch.
creation_date: '2025-12-08T00:00:00Z'
last_modified_date: '2026-11-30T00:00:00Z'
domains:
- general
homepage_url: https://www.wikidata.org/
id: identifier-mappings
layout: resource_detail
license:
  id: https://creativecommons.org/publicdomain/zero/1.0/
  label: CC0 1.0 Public Domain Dedication
name: ID Mappings
products:
- category: GraphProduct
  description: Mappings between Wikidata entities and external identifiers, extracted
    and represented as RDF using standard RDF predicates. The product URL is the graph's
    page in the Proto-OKN registry; the graph is downloadable from FRINK as an HDT file
    (release v0.0.3, about 398 MB, built 2026-09-05) at https://apps.okn.us/kgf/identifier-mappings/latest/export/data.hdt.
  format: http
  id: identifier-mappings.graph
  name: ID Mappings Graph
  original_source:
  - source: identifier-mappings
    relation_type: prov:hadPrimarySource
  - source: wikidata
    relation_type: prov:wasDerivedFrom
  product_url: https://registry.okn.us/registry/kgs/identifier-mappings/
- category: ProgrammingInterface
  description: SPARQL endpoint for ID Mappings
  format: http
  id: identifier-mappings.sparql
  name: ID Mappings SPARQL
  original_source:
  - source: identifier-mappings
    relation_type: prov:hadPrimarySource
  product_url: https://apps.okn.us/identifier-mappings/sparql
- category: ProgrammingInterface
  description: Triple Pattern Fragments endpoint for ID Mappings
  format: http
  id: identifier-mappings.tpf
  name: ID Mappings TPF
  original_source:
  - source: identifier-mappings
    relation_type: prov:hadPrimarySource
  product_url: https://apps.okn.us/kgf/identifier-mappings/latest/tpf
---
ID Mappings

## Description

ID Mappings is a Proto-OKN graph, served through the FRINK platform, that holds a
subset of Wikidata: the mappings between Wikidata entities (mostly items) and the
external identifiers recorded on them. It is built from triples in the Wikidata
RDF dump, with Wikidata's custom external-identifier predicates converted to
standard predicates such as `skos:exactMatch`.

When last profiled (2026-11-10) the graph held 25,966,897 triples about 14,866,317
subjects: 25,963,995 `skos:exactMatch` statements, plus `owl:equivalentClass`
(1,721), `owl:equivalentProperty` (791), `rdfs:subPropertyOf` (295), and
`skos:narrowMatch` (95). The graph is released under CC0, as declared in the OKN
registry. No public build repository was found.

## Automated Evaluation

- View the automated evaluation: [identifier-mappings automated evaluation](identifier-mappings_eval_automated.html)
