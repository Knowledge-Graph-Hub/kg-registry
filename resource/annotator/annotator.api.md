---
category: ProgrammingInterface
connection_url: https://annotator.transltr.io
description: Public, unauthenticated HTTP REST API for CURIE-based annotation of biomedical
  entities (GET /curie/{curie}, batch POST /curie), annotation of all nodes in a TRAPI
  message (POST /trapi), and PubMed publication metadata (/publications), returning
  JSON. The product URL is the OpenAPI specification.
format: http
id: annotator.api
is_public: true
name: Translator Annotator API
original_source:
- relation_type: prov:hadPrimarySource
  source: annotator
- relation_type: prov:wasDerivedFrom
  source: mygene
- relation_type: prov:wasDerivedFrom
  source: mychem
- relation_type: prov:wasDerivedFrom
  source: mydisease
- relation_type: prov:wasDerivedFrom
  source: hp
- relation_type: prov:wasDerivedFrom
  source: ncit
- relation_type: prov:wasDerivedFrom
  source: pubmed
- relation_type: prov:wasDerivedFrom
  source: atc
- relation_type: prov:wasDerivedFrom
  source: multiomics-kp
product_url: https://annotator.transltr.io/webapp/openapi.json
secondary_source:
- relation_type: prov:wasInfluencedBy
  source: biothings
layout: product_detail
---
