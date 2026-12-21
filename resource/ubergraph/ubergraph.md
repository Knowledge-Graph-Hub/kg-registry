---
activity_status: active
category: KnowledgeGraph
collection:
- okn
contacts:
- category: Individual
  label: Jim Balhoff
  contact_details:
  - contact_type: email
    value: balhoff@renci.org
  - contact_type: github
    value: balhoff
- category: Individual
  contact_details:
  - contact_type: email
    value: balhoff@renci.org
  - contact_type: github
    value: balhoff
  label: James P. Balhoff
  orcid: 0000-0002-8688-6599
creation_date: '2025-03-09T00:00:00Z'
description: Integrated suite of OBO ontologies with precomputed inferred relationships
domains:
- biological systems
homepage_url: https://github.com/INCATools/ubergraph/
id: ubergraph
infores_id: ubergraph
last_modified_date: '2026-12-21T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/licenses/by/4.0/
  label: CC BY 4.0
name: Ubergraph
products:
- category: Product
  description: RDF of Ubergraph
  format: http
  id: ubergraph.rdf
  name: Ubergraph RDF
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ubergraph
  product_file_size: 6866918
  product_url: https://ubergraph.apps.renci.org/sparql
- category: Product
  description: Blazegraph journal of Ubergraph
  id: ubergraph.blazegraph.jnl
  name: Ubergraph blazegraph journal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ubergraph
  product_file_size: 9157530809
  product_url: https://ubergraph.apps.renci.org/downloads/current/ubergraph.jnl.gz
- category: Product
  description: Ubergraph n-quads
  format: nquads
  id: ubergraph.nquads
  name: Ubergraph n-quads
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ubergraph
  product_file_size: 3718641146
  product_url: https://ubergraph.apps.renci.org/downloads/current/ubergraph.nq.gz
- category: GraphProduct
  description: UberGraph Automat
  format: kgx-jsonl
  id: automat.ubergraph
  name: ubergraph_automat
  original_source:
  - relation_type: prov:hadPrimarySource
    source: automat
  - relation_type: prov:hadPrimarySource
    source: ubergraph
  product_url: https://stars.renci.org/var/plater/bl-4.2.1/UbergraphRedundant_Automat/e6b3204fd3a04413/
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for Ubergraph distributed via the NCATS Translator
    release site (release 1.0.4; source version 2026-10-02; Biolink 4.4.4; Node Normalizer
    data 2025sep1).
  edge_count: 9841954
  format: kgx-jsonl
  id: translator.ubergraph.graph
  latest_version: 1.0.4
  license:
    id: https://raw.githubusercontent.com/INCATools/ubergraph/master/LICENSE.txt
    label: CC0 1.0 Universal (CC0 1.0) Public Domain Dedication
  name: Translator Ubergraph KGX Graph
  node_count: 575977
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ubergraph
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/ubergraph/latest/
  versions:
  - 1.0.4
  - ubergraph_2026-10-02_019a1575_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
- category: ProgrammingInterface
  description: SPARQL endpoint for Ubergraph
  format: http
  id: ubergraph.sparql
  name: Ubergraph SPARQL
  original_source:
  - source: ubergraph
    relation_type: prov:hadPrimarySource
  product_url: https://apps.okn.us/ubergraph/sparql
- category: ProgrammingInterface
  description: Triple Pattern Fragments endpoint for Ubergraph
  format: http
  id: ubergraph.tpf
  name: Ubergraph TPF
  original_source:
  - source: ubergraph
    relation_type: prov:hadPrimarySource
  product_url: https://apps.okn.us/kgf/ubergraph/latest/tpf
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: Aggregated KGX JSONL graph package combining 29 Translator release sources
    (release 1.0.4; Biolink 4.4.4; Node Normalizer data 2025sep1).
  edge_count: 28935121
  format: kgx-jsonl
  id: translator.translator_kg.graph
  latest_version: 1.0.4
  name: Translator Aggregate KGX Graph
  node_count: 1791278
  original_source:
  - relation_type: prov:hadPrimarySource
    source: alliance
  - relation_type: prov:hadPrimarySource
    source: bgee
  - relation_type: prov:hadPrimarySource
    source: bindingdb
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: cohd
  - relation_type: prov:hadPrimarySource
    source: ctd
  - relation_type: prov:hadPrimarySource
    source: ctkp
  - relation_type: prov:hadPrimarySource
    source: drug-approvals-kp
  - relation_type: prov:hadPrimarySource
    source: dgidb
  - relation_type: prov:hadPrimarySource
    source: diseases
  - relation_type: prov:hadPrimarySource
    source: repohub
  - relation_type: prov:hadPrimarySource
    source: drugcentral
  - relation_type: prov:hadPrimarySource
    source: gene2phenotype
  - relation_type: prov:hadPrimarySource
    source: genetics-kp
  - relation_type: prov:hadPrimarySource
    source: go-cam
  - relation_type: prov:hadPrimarySource
    source: goa
  - relation_type: prov:hadPrimarySource
    source: gtopdb
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: icees-kg
  - relation_type: prov:hadPrimarySource
    source: intact
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: panther
  - relation_type: prov:hadPrimarySource
    source: pathbank
  - relation_type: prov:hadPrimarySource
    source: semmeddb
  - relation_type: prov:hadPrimarySource
    source: sider
  - relation_type: prov:hadPrimarySource
    source: signor
  - relation_type: prov:hadPrimarySource
    source: text-mining-kp
  - relation_type: prov:hadPrimarySource
    source: ttd
  - relation_type: prov:hadPrimarySource
    source: ubergraph
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/translator_kg/latest/
  versions:
  - 1.0.4
  - 1bc59421ea9c
- category: GraphProduct
  description: Ontology KP graph served over Ubergraph, a precomputed OWL-reasoned
    RDF merge of OBO ontologies queried via SPARQL for ontology-based Translator services.
  format: ttl
  id: ontology-kp.graph
  name: Ontology KP Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ontology-kp
  - relation_type: prov:wasDerivedFrom
    source: ubergraph
  product_file_size: 6906154
  product_url: https://ubergraph.apps.renci.org/sparql
- category: GraphProduct
  description: Robokop KG (Automat)
  format: kgx-jsonl
  id: automat.robokopkg
  name: robokopkg
  original_source:
  - relation_type: prov:hadPrimarySource
    source: automat
  - relation_type: prov:hadPrimarySource
    source: robokop
  - relation_type: prov:hadPrimarySource
    source: bindingdb
  - relation_type: prov:hadPrimarySource
    source: ctd
  - relation_type: prov:hadPrimarySource
    source: drugcentral
  - relation_type: prov:hadPrimarySource
    source: drugmechdb
  - relation_type: prov:hadPrimarySource
    source: gtopdb
  - relation_type: prov:hadPrimarySource
    source: hetionet
  - relation_type: prov:hadPrimarySource
    source: hgnc
  - relation_type: prov:hadPrimarySource
    source: hmdb
  - relation_type: prov:hadPrimarySource
    source: goa
  - relation_type: prov:hadPrimarySource
    source: intact
  - relation_type: prov:hadPrimarySource
    source: monarchinitiative
  - relation_type: prov:hadPrimarySource
    source: mondo
  - relation_type: prov:hadPrimarySource
    source: panther
  - relation_type: prov:hadPrimarySource
    source: pharos
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: text-mining-kp
  - relation_type: prov:hadPrimarySource
    source: string
  - relation_type: prov:hadPrimarySource
    source: ubergraph
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: gwascatalog
  - relation_type: prov:hadPrimarySource
    source: gtex
  product_url: https://stars.renci.org/var/plater/bl-4.2.1/RobokopKG/4901b2bc764444ea/
- category: GraphProduct
  description: 'BindingDB Automat: per-source KGX knowledge graph download (Biolink
    4.2.1).'
  format: kgx-jsonl
  id: automat.binding
  name: BINDING_Automat
  original_source:
  - relation_type: prov:hadPrimarySource
    source: automat
  - relation_type: prov:hadPrimarySource
    source: bindingdb
  - relation_type: prov:wasInformedBy
    source: ubergraph
  product_url: https://stars.renci.org/var/plater/bl-4.2.1/BINDING_Automat/
- category: GraphProduct
  description: 'CAM-KP Automat: per-source KGX knowledge graph download (Biolink 4.2.1).'
  format: kgx-jsonl
  id: automat.camkp
  name: CAMKP_Automat
  original_source:
  - relation_type: prov:hadPrimarySource
    source: automat
  - relation_type: prov:hadPrimarySource
    source: cam-kp
  - relation_type: prov:wasInformedBy
    source: ubergraph
  product_url: https://stars.renci.org/var/plater/bl-4.2.1/CAMKP_Automat/
- category: GraphProduct
  description: 'COHD Automat: per-source KGX knowledge graph download (Biolink 4.2.1).'
  format: kgx-jsonl
  id: automat.cohd
  name: COHD_Automat
  original_source:
  - relation_type: prov:hadPrimarySource
    source: automat
  - relation_type: prov:hadPrimarySource
    source: cohd
  - relation_type: prov:wasInformedBy
    source: ubergraph
  product_url: https://stars.renci.org/var/plater/bl-4.2.1/COHD_Automat/
- category: GraphProduct
  description: 'Clinical Trials KP Automat: per-source KGX knowledge graph download
    (Biolink 4.2.1).'
  format: kgx-jsonl
  id: automat.ctkp
  name: CTKP_Automat
  original_source:
  - relation_type: prov:hadPrimarySource
    source: automat
  - relation_type: prov:hadPrimarySource
    source: ctkp
  - relation_type: prov:wasInformedBy
    source: ubergraph
  product_url: https://stars.renci.org/var/plater/bl-4.2.1/CTKP_Automat/
- category: GraphProduct
  description: 'EHR Clinical Connections Automat: per-source KGX knowledge graph download
    (Biolink 4.2.1).'
  format: kgx-jsonl
  id: automat.ehr-clinical-connections
  name: EHR_Clinical_Connections_Automat
  original_source:
  - relation_type: prov:hadPrimarySource
    source: automat
  - relation_type: prov:hadPrimarySource
    source: multiomics-kp
  - relation_type: prov:wasInformedBy
    source: ubergraph
  product_url: https://stars.renci.org/var/plater/bl-4.2.1/EHR_Clinical_Connections_Automat/
- category: GraphProduct
  description: 'EHR May Treat KP Automat: per-source KGX knowledge graph download
    (Biolink 4.2.1).'
  format: kgx-jsonl
  id: automat.maytreatkp
  name: MayTreatKP_Automat
  original_source:
  - relation_type: prov:hadPrimarySource
    source: automat
  - relation_type: prov:hadPrimarySource
    source: multiomics-kp
  - relation_type: prov:wasInformedBy
    source: ubergraph
  product_url: https://stars.renci.org/var/plater/bl-4.2.1/MayTreatKP_Automat/
- category: GraphProduct
  description: 'Alliance of Genome Resources Orthologs Automat: per-source KGX knowledge
    graph download (Biolink 4.2.1).'
  format: kgx-jsonl
  id: automat.alliance-orthologs
  name: GenomeAllianceOrthologs_Automat
  original_source:
  - relation_type: prov:hadPrimarySource
    source: automat
  - relation_type: prov:hadPrimarySource
    source: alliance
  - relation_type: prov:wasInformedBy
    source: ubergraph
  product_url: https://stars.renci.org/var/plater/bl-4.2.1/GenomeAllianceOrthologs_Automat/
- category: GraphProduct
  description: 'MolePro Automat: per-source KGX knowledge graph download (Biolink
    4.2.1).'
  format: kgx-jsonl
  id: automat.molepro
  name: MolePro_Automat
  original_source:
  - relation_type: prov:hadPrimarySource
    source: automat
  - relation_type: prov:hadPrimarySource
    source: molepro
  - relation_type: prov:wasInformedBy
    source: ubergraph
  product_url: https://stars.renci.org/var/plater/bl-4.2.1/MolePro_Automat/
- category: GraphProduct
  description: 'Reactome Automat: per-source KGX knowledge graph download (Biolink
    4.2.1).'
  format: kgx-jsonl
  id: automat.reactome
  name: Reactome_Automat
  original_source:
  - relation_type: prov:hadPrimarySource
    source: automat
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:wasInformedBy
    source: ubergraph
  product_url: https://stars.renci.org/var/plater/bl-4.2.1/Reactome_Automat/
- category: GraphProduct
  description: 'Text Mining KP Automat: per-source KGX knowledge graph download (Biolink
    4.2.1).'
  format: kgx-jsonl
  id: automat.tmkp
  name: TMKP_Automat
  original_source:
  - relation_type: prov:hadPrimarySource
    source: automat
  - relation_type: prov:hadPrimarySource
    source: text-mining-kp
  - relation_type: prov:wasInformedBy
    source: ubergraph
  product_url: https://stars.renci.org/var/plater/bl-4.2.1/TMKP_Automat/
- category: GraphProduct
  description: 'Viral Proteome Automat: per-source KGX knowledge graph download (Biolink
    4.2.1).'
  format: kgx-jsonl
  id: automat.viralproteome
  name: ViralProteome_Automat
  original_source:
  - relation_type: prov:hadPrimarySource
    source: automat
  - relation_type: prov:hadPrimarySource
    source: goa
  - relation_type: prov:wasInformedBy
    source: ubergraph
  product_url: https://stars.renci.org/var/plater/bl-4.2.1/ViralProteome_Automat/
- category: GraphProduct
  description: 'CEBS Automat: per-source KGX knowledge graph download (Biolink 4.2.6).'
  format: kgx-jsonl
  id: automat.cebs
  name: CEBS_Automat
  original_source:
  - relation_type: prov:hadPrimarySource
    source: automat
  - relation_type: prov:hadPrimarySource
    source: cebs
  - relation_type: prov:wasInformedBy
    source: ubergraph
  product_url: https://stars.renci.org/var/plater/bl-4.2.6/CEBS_Automat/
- category: ProgrammingInterface
  description: RENCI-hosted TRAPI endpoint (/query, /asyncquery) for the ARAGORN ARA,
    with Swagger documentation. Queries are answered by Strider over the knowledge
    providers it has registered (here including the Automat ROBOKOP KG, CAM-KP, ICEES,
    Ubergraph, GeLiNEA, Genetics KP, MolePro, OpenPredict and Text Mining KP co-occurrence),
    plus direct ROBOKOP KG lookups for inferred queries, SRI Node Normalizer identifier
    normalization and OmniCorp literature co-occurrence overlays for scoring.
  format: http
  id: aragorn.api
  name: ARAGORN API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: aragorn
  - relation_type: prov:hadPrimarySource
    source: robokop
  - relation_type: prov:hadPrimarySource
    source: automat
  - relation_type: prov:hadPrimarySource
    source: omnicorp
  - relation_type: prov:hadPrimarySource
    source: node-normalizer
  - relation_type: prov:hadPrimarySource
    source: cam-kp
  - relation_type: prov:hadPrimarySource
    source: icees-kg
  - relation_type: prov:hadPrimarySource
    source: ubergraph
  - relation_type: prov:hadPrimarySource
    source: gelinea
  - relation_type: prov:hadPrimarySource
    source: genetics-kp
  - relation_type: prov:hadPrimarySource
    source: molepro
  - relation_type: prov:hadPrimarySource
    source: openpredict
  - relation_type: prov:hadPrimarySource
    source: text-mining-kp
  - relation_type: prov:hadPrimarySource
    source: strider
  product_url: https://aragorn.renci.org/docs
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: Aggregated KGX JSONL graph package combining 22 Translator release sources,
    leaving out sources with restrictive licenses (release 1.0.4; Biolink 4.4.4; Node
    Normalizer data 2025sep1).
  edge_count: 19778056
  format: kgx-jsonl
  id: translator.translator_kg_open.graph
  latest_version: 1.0.4
  name: Translator Open Aggregate KGX Graph
  node_count: 1694033
  original_source:
  - relation_type: prov:hadPrimarySource
    source: alliance
  - relation_type: prov:hadPrimarySource
    source: bgee
  - relation_type: prov:hadPrimarySource
    source: bindingdb
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: cohd
  - relation_type: prov:hadPrimarySource
    source: ctkp
  - relation_type: prov:hadPrimarySource
    source: drug-approvals-kp
  - relation_type: prov:hadPrimarySource
    source: diseases
  - relation_type: prov:hadPrimarySource
    source: repohub
  - relation_type: prov:hadPrimarySource
    source: drugcentral
  - relation_type: prov:hadPrimarySource
    source: gene2phenotype
  - relation_type: prov:hadPrimarySource
    source: genetics-kp
  - relation_type: prov:hadPrimarySource
    source: go-cam
  - relation_type: prov:hadPrimarySource
    source: goa
  - relation_type: prov:hadPrimarySource
    source: gtopdb
  - relation_type: prov:hadPrimarySource
    source: icees-kg
  - relation_type: prov:hadPrimarySource
    source: intact
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: panther
  - relation_type: prov:hadPrimarySource
    source: sider
  - relation_type: prov:hadPrimarySource
    source: signor
  - relation_type: prov:hadPrimarySource
    source: ubergraph
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/translator_kg_open/latest/
  versions:
  - 1.0.4
  - 102050731dd0
repository: https://github.com/INCATools/ubergraph
---
### Ubergraph: A Unified Semantic Knowledge Graph for OBO Ontologies

Ubergraph is an RDF triplestore and public SPARQL query endpoint that integrates a suite of **39 OBO ontologies**, precomputing OWL inferences into a traversable **knowledge graph**. This enables efficient semantic reasoning over multiple ontologies, without requiring extensive local computation.

## Automated Evaluation

- View the automated evaluation: [ubergraph automated evaluation](ubergraph_eval_automated.html)