---
activity_status: active
category: Aggregator
collection:
- translator
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: https://renci.org/
  - contact_type: github
    value: NCATSTranslator
  label: RENCI / Translator Standards and Reference Implementation (SRI) team
- category: Individual
  contact_details:
  - contact_type: email
    value: bizon@renci.org
  - contact_type: github
    value: cbizon
  label: Chris Bizon
creation_date: '2026-10-04T00:00:00Z'
description: The SRI Node Normalizer (NodeNorm) is an NCATS Biomedical Data Translator
  utility service from the Standards and Reference Implementation (SRI) team, built
  and hosted by RENCI. Given one or more CURIEs, it returns the preferred CURIE for
  each entity, all known equivalent identifiers, a preferred label and the entity's
  Biolink Model semantic types. Its data are the cliques of equivalent identifiers
  built by Babel from many biomedical vocabularies and databases. Translator knowledge
  providers use it to normalize node identifiers in their graphs, and Translator KGX
  releases record the Node Normalizer version used to build them.
domains:
- biomedical
- information technology
homepage_url: https://nodenormalization-sri.renci.org/docs
id: node-normalizer
infores_id: sri-node-normalizer
last_modified_date: '2026-10-05T00:00:00Z'
layout: resource_detail
license:
  id: https://opensource.org/licenses/MIT
  label: MIT
name: SRI Node Normalizer
products:
- category: ProgrammingInterface
  compatibility:
  - standard: biolink
  description: Node Normalization REST API hosted by RENCI (OpenAPI version 2.5.1,
    TRAPI 1.5 annotate_nodes operation). Endpoints include /get_normalized_nodes,
    /get_semantic_types, /get_curie_prefixes, /get_allowed_conflations, /get_setid
    and TRAPI /query and /asyncquery. The OpenAPI servers block labels this deployment
    development maturity.
  format: http
  id: node-normalizer.api
  is_public: true
  name: Node Normalization API (RENCI)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: node-normalizer
  - relation_type: prov:wasDerivedFrom
    source: babel
  product_url: https://nodenormalization-sri.renci.org/docs
- category: ProgrammingInterface
  compatibility:
  - standard: biolink
  description: Node Normalization REST API deployed on NCATS Translator infrastructure.
  format: http
  id: node-normalizer.api.translator
  is_public: true
  name: Node Normalization API (Translator)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: node-normalizer
  - relation_type: prov:wasDerivedFrom
    source: babel
  product_url: https://nodenorm.transltr.io/docs
- category: ProcessProduct
  description: Source code for the Node Normalization service, which loads Babel compendia
    into Redis and serves them through a FastAPI application.
  format: python
  id: node-normalizer.code
  license:
    id: https://opensource.org/licenses/MIT
    label: MIT
  name: NodeNormalization Source Repository
  original_source:
  - relation_type: prov:hadPrimarySource
    source: node-normalizer
  product_url: https://github.com/NCATSTranslator/NodeNormalization
- category: DocumentationProduct
  description: API documentation for Node Normalization, describing each endpoint,
    conflation options and response structure.
  format: http
  id: node-normalizer.docs
  name: Node Normalization API Documentation
  original_source:
  - relation_type: prov:hadPrimarySource
    source: node-normalizer
  product_file_size: 4515
  product_url: https://github.com/NCATSTranslator/NodeNormalization/blob/master/documentation/API.md
- category: GraphProduct
  description: KGX nodes file for JensenLab DISEASES KG
  format: kgx-jsonl
  id: kg-jensenlab-diseases.nodes.kgx
  name: DISEASES KGX nodes
  original_source:
  - relation_type: prov:hadPrimarySource
    source: kg-jensenlab-diseases
  - relation_type: prov:hadPrimarySource
    source: diseases
  - relation_type: prov:hadPrimarySource
    source: doid
  - relation_type: prov:hadPrimarySource
    source: string
  - relation_type: prov:hadPrimarySource
    source: ensembl
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: cosmic
  - relation_type: prov:hadPrimarySource
    source: medlineplus
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_file_size: 130
  product_url: https://github.com/biothings/pending.api/blob/translator-output/plugins/DISEASES/DISEASES_kgx_nodes.jsonl
- category: GraphProduct
  description: KGX edges file for JensenLab DISEASES KG
  format: kgx-jsonl
  id: kg-jensenlab-diseases.edges.kgx
  name: DISEASES KGX edges
  original_source:
  - relation_type: prov:hadPrimarySource
    source: kg-jensenlab-diseases
  - relation_type: prov:hadPrimarySource
    source: diseases
  - relation_type: prov:hadPrimarySource
    source: doid
  - relation_type: prov:hadPrimarySource
    source: string
  - relation_type: prov:hadPrimarySource
    source: ensembl
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: cosmic
  - relation_type: prov:hadPrimarySource
    source: medlineplus
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_file_size: 132
  product_url: https://github.com/biothings/pending.api/blob/translator-output/plugins/DISEASES/DISEASES_kgx_edges.jsonl
- category: GraphProduct
  description: TRAPI edges file for JensenLab DISEASES KG
  format: trapi-jsonl
  id: kg-jensenlab-diseases.edges.trapi
  name: DISEASES TRAPI edges
  original_source:
  - relation_type: prov:hadPrimarySource
    source: kg-jensenlab-diseases
  - relation_type: prov:hadPrimarySource
    source: diseases
  - relation_type: prov:hadPrimarySource
    source: doid
  - relation_type: prov:hadPrimarySource
    source: string
  - relation_type: prov:hadPrimarySource
    source: ensembl
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: cosmic
  - relation_type: prov:hadPrimarySource
    source: medlineplus
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_file_size: 132
  product_url: https://github.com/biothings/pending.api/blob/translator-output/plugins/DISEASES/DISEASES_trapi_edges.jsonl
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for Alliance of Genome Resources distributed
    via the NCATS Translator release site (release 1.0.2; source version 9.1.0; Biolink
    4.4.4; Node Normalizer data 2025sep1).
  edge_count: 131175
  format: kgx-jsonl
  id: translator.alliance.graph
  latest_version: 1.0.2
  license:
    id: https://creativecommons.org/publicdomain/zero/1.0/
    label: CC0 1.0
  name: Translator Alliance KGX Graph
  node_count: 16224
  original_source:
  - relation_type: prov:hadPrimarySource
    source: alliance
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/alliance/latest/
  versions:
  - 1.0.2
  - alliance_9.1.0_78d4b40c_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for Bgee - Gene Expression Database distributed
    via the NCATS Translator release site (release 1.0.2; source version 15.2; Biolink
    4.4.4; Node Normalizer data 2025sep1).
  edge_count: 4654943
  format: kgx-jsonl
  id: translator.bgee.graph
  latest_version: 1.0.2
  license:
    id: https://creativecommons.org/publicdomain/zero/1.0/
    label: CC0 1.0
  name: Translator Bgee KGX Graph
  node_count: 74689
  original_source:
  - relation_type: prov:hadPrimarySource
    source: bgee
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/bgee/latest/
  versions:
  - 1.0.2
  - bgee_15.2_1909de18_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for BindingDB distributed via the NCATS Translator
    release site (release 1.0.2; source version 202610; Biolink 4.4.4; Node Normalizer
    data 2025sep1).
  edge_count: 1202697
  format: kgx-jsonl
  id: translator.bindingdb.graph
  latest_version: 1.0.2
  name: Translator BindingDB KGX Graph
  node_count: 850969
  original_source:
  - relation_type: prov:hadPrimarySource
    source: bindingdb
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/bindingdb/latest/
  versions:
  - 1.0.2
  - bindingdb_202610_f9e04bc2_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for ChEMBL distributed via the NCATS Translator
    release site (release 1.0.2; source version 36; Biolink 4.4.4; Node Normalizer data
    2025sep1).
  edge_count: 267873
  format: kgx-jsonl
  id: translator.chembl.graph
  latest_version: 1.0.2
  license:
    id: https://creativecommons.org/licenses/by-sa/3.0/
    label: CC BY-SA 3.0
  name: Translator ChEMBL KGX Graph
  node_count: 153369
  original_source:
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/chembl/latest/
  versions:
  - 1.0.2
  - chembl_36_10be5afc_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for Columbia Open Health Data (COHD) distributed
    via the NCATS Translator release site (release 1.0.2; source version 2024-11-25;
    Biolink 4.4.4; Node Normalizer data 2025sep1).
  edge_count: 84
  format: kgx-jsonl
  id: translator.cohd.graph
  latest_version: 1.0.2
  name: Translator COHD KGX Graph
  node_count: 86
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cohd
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/cohd/latest/
  versions:
  - 1.0.2
  - cohd_2024-11-25_18c67695_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for CTD distributed via the NCATS Translator
    release site (release 1.0.2; source version September_2026; Biolink 4.4.4; Node
    Normalizer data 2025sep1).
  edge_count: 4273880
  format: kgx-jsonl
  id: translator.ctd.graph
  latest_version: 1.0.2
  name: Translator CTD KGX Graph
  node_count: 86866
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ctd
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/ctd/latest/
  versions:
  - 1.0.2
  - ctd_September_2026_2070f993_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for CTKP distributed via the NCATS Translator
    release site (release 1.0.4; source version 4.2.2; Biolink 4.4.4; Node Normalizer
    data 2025sep1).
  edge_count: 803662
  format: kgx-jsonl
  id: translator.ctkp.graph
  latest_version: 1.0.4
  name: Translator CTKP KGX Graph
  node_count: 51479
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ctkp
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/ctkp/latest/
  versions:
  - 1.0.4
  - ctkp_4.2.2_9fe6e8f2_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for Drug Approvals KP distributed via the NCATS
    Translator release site (release 1.0.3; source version 0.5.7; Biolink 4.4.4; Node
    Normalizer data 2025sep1).
  edge_count: 74254
  format: kgx-jsonl
  id: translator.dakp.graph
  latest_version: 1.0.3
  license:
    id: https://creativecommons.org/licenses/by/4.0/
    label: CC BY 4.0
  name: Translator DAKP KGX Graph
  node_count: 3837
  original_source:
  - relation_type: prov:hadPrimarySource
    source: drug-approvals-kp
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/dakp/latest/
  versions:
  - 1.0.3
  - dakp_0.5.7_50378088_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for DGIdb distributed via the NCATS Translator
    release site (release 1.0.3; source version 2026-10; Biolink 4.4.4; Node Normalizer
    data 2025sep1).
  edge_count: 63297
  format: kgx-jsonl
  id: translator.dgidb.graph
  latest_version: 1.0.3
  name: Translator DGIdb KGX Graph
  node_count: 14826
  original_source:
  - relation_type: prov:hadPrimarySource
    source: dgidb
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/dgidb/latest/
  versions:
  - 1.0.3
  - dgidb_2026-10_356e7c26_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for DISEASES distributed via the NCATS Translator
    release site (release 1.0.5; source version 2026_10_16; Biolink 4.4.4; Node Normalizer
    data 2025sep1).
  edge_count: 3912
  format: kgx-jsonl
  id: translator.diseases.graph
  latest_version: 1.0.5
  license:
    id: https://creativecommons.org/licenses/by/4.0/
    label: CC BY 4.0
  name: Translator DISEASES KGX Graph
  node_count: 3577
  original_source:
  - relation_type: prov:hadPrimarySource
    source: diseases
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/diseases/latest/
  versions:
  - 1.0.5
  - diseases_2026_10_16_ff4356ff_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for Drug Repurposing Hub distributed via the
    NCATS Translator release site (release 1.0.2; source version 2025-08-19; Biolink
    4.4.4; Node Normalizer data 2025sep1).
  edge_count: 19389
  format: kgx-jsonl
  id: translator.drug_rep_hub.graph
  latest_version: 1.0.2
  license:
    id: https://creativecommons.org/licenses/by/4.0/
    label: CC BY 4.0
  name: Translator Drug Repurposing Hub KGX Graph
  node_count: 8842
  original_source:
  - relation_type: prov:hadPrimarySource
    source: repohub
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/drug_rep_hub/latest/
  versions:
  - 1.0.2
  - drug_rep_hub_2025-08-19_0897977c_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for DrugCentral distributed via the NCATS Translator
    release site (release 1.0.2; source version 2023_11_01; Biolink 4.4.4; Node Normalizer
    data 2025sep1).
  edge_count: 33006
  format: kgx-jsonl
  id: translator.drugcentral.graph
  latest_version: 1.0.2
  license:
    id: https://creativecommons.org/licenses/by-sa/4.0/
    label: CC BY-SA 4.0
  name: Translator DrugCentral KGX Graph
  node_count: 5343
  original_source:
  - relation_type: prov:hadPrimarySource
    source: drugcentral
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/drugcentral/latest/
  versions:
  - 1.0.2
  - drugcentral_2023_11_01_2af89755_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for Gene2Phenotype distributed via the NCATS
    Translator release site (release 1.0.6; source version 2026_10_18; Biolink 4.4.4;
    Node Normalizer data 2025sep1).
  edge_count: 3093
  format: kgx-jsonl
  id: translator.gene2phenotype.graph
  latest_version: 1.0.6
  name: Translator Gene2Phenotype KGX Graph
  node_count: 5551
  original_source:
  - relation_type: prov:hadPrimarySource
    source: gene2phenotype
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/gene2phenotype/latest/
  versions:
  - 1.0.6
  - gene2phenotype_2026_10_18_59a29e90_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for Genetics KP distributed via the NCATS Translator
    release site (release 1.0.6; source version 2026-10-18; Biolink 4.4.4; Node Normalizer
    data 2025sep1).
  edge_count: 703816
  format: kgx-jsonl
  id: translator.geneticskp.graph
  latest_version: 1.0.6
  name: Translator Genetics KP KGX Graph
  node_count: 27899
  original_source:
  - relation_type: prov:hadPrimarySource
    source: genetics-kp
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/geneticskp/latest/
  versions:
  - 1.0.6
  - geneticskp_2026-10-18_0232a516_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for GO-CAM distributed via the NCATS Translator
    release site (release 1.0.2; source version 2026-08-05; Biolink 4.4.4; Node Normalizer
    data 2025sep1).
  edge_count: 5278
  format: kgx-jsonl
  id: translator.go_cam.graph
  latest_version: 1.0.2
  name: Translator GO-CAM KGX Graph
  node_count: 3158
  original_source:
  - relation_type: prov:hadPrimarySource
    source: go-cam
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/go_cam/latest/
  versions:
  - 1.0.2
  - go_cam_2026-08-05_0820be48_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for GOA distributed via the NCATS Translator
    release site (release 1.0.2; source version 2026-08-05; Biolink 4.4.4; Node Normalizer
    data 2025sep1).
  edge_count: 1043681
  format: kgx-jsonl
  id: translator.goa.graph
  latest_version: 1.0.2
  license:
    id: https://creativecommons.org/licenses/by/4.0/
    label: CC BY 4.0
  name: Translator GOA KGX Graph
  node_count: 90954
  original_source:
  - relation_type: prov:hadPrimarySource
    source: goa
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/goa/latest/
  versions:
  - 1.0.2
  - goa_2026-08-05_fc988d22_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for GToPdb distributed via the NCATS Translator
    release site (release 1.0.4; source version 2026.3.1; Biolink 4.4.4; Node Normalizer
    data 2025sep1).
  edge_count: 35540
  format: kgx-jsonl
  id: translator.gtopdb.graph
  latest_version: 1.0.4
  license:
    id: https://creativecommons.org/licenses/by/4.0/
    label: CC BY 4.0
  name: Translator GToPdb KGX Graph
  node_count: 10870
  original_source:
  - relation_type: prov:hadPrimarySource
    source: gtopdb
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/gtopdb/latest/
  versions:
  - 1.0.4
  - gtopdb_2026.3.1_66675cbd_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for HPOA distributed via the NCATS Translator
    release site (release 1.0.2; source version 2026-09-01; Biolink 4.4.4; Node Normalizer
    data 2025sep1).
  edge_count: 596159
  format: kgx-jsonl
  id: translator.hpoa.graph
  latest_version: 1.0.2
  name: Translator HPOA KGX Graph
  node_count: 27130
  original_source:
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/hpoa/latest/
  versions:
  - 1.0.2
  - hpoa_2026-09-01_08ab6c0c_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for ICEES distributed via the NCATS Translator
    release site (release 1.0.2; source version 2024-08-20; Biolink 4.4.4; Node Normalizer
    data 2025sep1).
  edge_count: 13972
  format: kgx-jsonl
  id: translator.icees.graph
  latest_version: 1.0.2
  name: Translator ICEES KGX Graph
  node_count: 224
  original_source:
  - relation_type: prov:hadPrimarySource
    source: icees-kg
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/icees/latest/
  versions:
  - 1.0.2
  - icees_2024-08-20_8cf7649a_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for IntAct distributed via the NCATS Translator
    release site (release 1.0.2; source version 2026_01_14; Biolink 4.4.4; Node Normalizer
    data 2025sep1).
  edge_count: 622361
  format: kgx-jsonl
  id: translator.intact.graph
  latest_version: 1.0.2
  name: Translator IntAct KGX Graph
  node_count: 27681
  original_source:
  - relation_type: prov:hadPrimarySource
    source: intact
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/intact/latest/
  versions:
  - 1.0.2
  - intact_2026_01_14_b10af8dc_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for PANTHER distributed via the NCATS Translator
    release site (release 1.0.2; source version 19.0; Biolink 4.4.4; Node Normalizer
    data 2025sep1).
  edge_count: 135318
  format: kgx-jsonl
  id: translator.panther.graph
  latest_version: 1.0.2
  name: Translator PANTHER KGX Graph
  node_count: 66728
  original_source:
  - relation_type: prov:hadPrimarySource
    source: panther
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/panther/latest/
  versions:
  - 1.0.2
  - panther_19.0_779a4211_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for PathBank distributed via the NCATS Translator
    release site (release 1.0.2; source version 2019-09-13; Biolink 4.4.4; Node Normalizer
    data 2025sep1).
  edge_count: 1465291
  format: kgx-jsonl
  id: translator.pathbank.graph
  latest_version: 1.0.2
  license:
    id: https://opendatacommons.org/licenses/odbl/
    label: Open Database License (ODbL)
  name: Translator PathBank KGX Graph
  node_count: 33443
  original_source:
  - relation_type: prov:hadPrimarySource
    source: pathbank
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/pathbank/latest/
  versions:
  - 1.0.2
  - pathbank_2019-09-13_61b2b8bc_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for SemMedDB distributed via the NCATS Translator
    release site (release 1.0.3; source version semmeddb-2023-kg2.10.3; Biolink 4.4.4;
    Node Normalizer data 2025sep1).
  edge_count: 1308300
  format: kgx-jsonl
  id: translator.semmeddb.graph
  latest_version: 1.0.3
  name: Translator SemMedDB KGX Graph
  node_count: 61654
  original_source:
  - relation_type: prov:hadPrimarySource
    source: semmeddb
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/semmeddb/latest/
  versions:
  - 1.0.3
  - semmeddb_semmeddb-2023-kg2.10.3_1c2b77b2_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for SIDER distributed via the NCATS Translator
    release site (release 1.0.2; source version 4.1; Biolink 4.4.4; Node Normalizer
    data 2025sep1).
  edge_count: 139874
  format: kgx-jsonl
  id: translator.sider.graph
  latest_version: 1.0.2
  license:
    id: https://creativecommons.org/licenses/by-nc-sa/4.0/
    label: CC BY-NC-SA 4.0
  name: Translator SIDER KGX Graph
  node_count: 5533
  original_source:
  - relation_type: prov:hadPrimarySource
    source: sider
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/sider/latest/
  versions:
  - 1.0.2
  - sider_4.1_b510edc4_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for SIGNOR distributed via the NCATS Translator
    release site (release 1.0.2; source version 2026_July; Biolink 4.4.4; Node Normalizer
    data 2025sep1).
  edge_count: 42174
  format: kgx-jsonl
  id: translator.signor.graph
  latest_version: 1.0.2
  license:
    id: https://creativecommons.org/licenses/by/4.0/
    label: CC BY 4.0
  name: Translator SIGNOR KGX Graph
  node_count: 7507
  original_source:
  - relation_type: prov:hadPrimarySource
    source: signor
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/signor/latest/
  versions:
  - 1.0.2
  - signor_2026_July_329c942b_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for TMKP distributed via the NCATS Translator
    release site (release 1.0.2; source version tmkp-2024-09-07; Biolink 4.4.4; Node
    Normalizer data 2025sep1).
  edge_count: 1380821
  format: kgx-jsonl
  id: translator.tmkp.graph
  latest_version: 1.0.2
  name: Translator TMKP KGX Graph
  node_count: 31884
  original_source:
  - relation_type: prov:hadPrimarySource
    source: text-mining-kp
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/tmkp/latest/
  versions:
  - 1.0.2
  - tmkp_tmkp-2024-09-07_debfa247_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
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
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for TTD distributed via the NCATS Translator
    release site (release 1.0.2; source version 2024_03_30; Biolink 4.4.4; Node Normalizer
    data 2025sep1).
  edge_count: 69317
  format: kgx-jsonl
  id: translator.ttd.graph
  latest_version: 1.0.2
  name: Translator TTD KGX Graph
  node_count: 25564
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ttd
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/ttd/latest/
  versions:
  - 1.0.2
  - ttd_2024_03_30_abf5c36b_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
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
- category: ProgrammingInterface
  description: Production (NCATS ITRB) deployment of the ARAGORN TRAPI endpoint, with
    Swagger documentation. Like the RENCI deployment it queries knowledge providers
    through Strider, looks up the ROBOKOP KG via Automat, normalizes identifiers with
    the SRI Node Normalizer and scores answers with OmniCorp literature co-occurrence.
  format: http
  id: aragorn.api.itrb
  is_public: true
  name: ARAGORN Production API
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
    source: genetics-kp
  - relation_type: prov:hadPrimarySource
    source: molepro
  - relation_type: prov:hadPrimarySource
    source: cohd
  - relation_type: prov:hadPrimarySource
    source: connections-hypothesis-kp
  - relation_type: prov:hadPrimarySource
    source: ctkp
  - relation_type: prov:hadPrimarySource
    source: multiomics-kp
  - relation_type: prov:hadPrimarySource
    source: drug-approvals-kp
  - relation_type: prov:hadPrimarySource
    source: microbiomekg
  - relation_type: prov:hadPrimarySource
    source: service-kp
  - relation_type: prov:hadPrimarySource
    source: strider
  product_url: https://aragorn.transltr.io/aragorn/docs
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.4.4
  description: KGX JSONL graph package for NCBI Gene distributed via the NCATS Translator
    release site (release 1.0.5; source version 2026_10_17; Biolink 4.4.4; Node Normalizer
    data 2025sep1).
  format: kgx-jsonl
  id: translator.ncbi_gene.graph
  latest_version: 1.0.5
  license:
    id: https://www.ncbi.nlm.nih.gov/home/about/policies/
    label: NCBI Public Domain
  name: Translator NCBI Gene KGX Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
  product_url: https://kgx-storage.ci.transltr.io/releases/ncbi_gene/latest/
  versions:
  - 1.0.5
  - ncbi_gene_2026_10_17_fae0720e_2025sep1_elasticsearch-1.0.0_1.4.0_conflated_strict_2.0.0_4.4.4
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
- category: GraphProduct
  description: Node table of the Every Cure Knowledge Graph, with names, categories,
    descriptions, equivalent identifiers, and the upstream graph each node came from.
  format: parquet
  id: everycure-kg.nodes
  latest_version: v0.15.0 + ARPA 5.5 proteomics edges
  license:
    id: https://huggingface.co/datasets/everycure/kg-nodes/blob/main/LICENSE.md
    label: CC BY 4.0 for the integration (upstream source licenses still apply)
  name: Every Cure KG Nodes
  node_count: 9229096
  original_source:
  - relation_type: prov:hadPrimarySource
    source: everycure-kg
  product_file_size: 806578009
  product_url: https://huggingface.co/datasets/everycure/kg-nodes
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: robokop
  - relation_type: prov:wasDerivedFrom
    source: rtx-kg2
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
- category: GraphProduct
  description: Edge table of the Every Cure Knowledge Graph, to be used with the matching
    node table.
  edge_count: 77170363
  format: parquet
  id: everycure-kg.edges
  latest_version: v0.15.0 + ARPA 5.5 proteomics edges
  license:
    id: https://huggingface.co/datasets/everycure/kg-nodes/blob/main/LICENSE.md
    label: CC BY 4.0 for the integration (upstream source licenses still apply)
  name: Every Cure KG Edges
  original_source:
  - relation_type: prov:hadPrimarySource
    source: everycure-kg
  product_file_size: 2001244680
  product_url: https://huggingface.co/datasets/everycure/kg-edges
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: robokop
  - relation_type: prov:wasDerivedFrom
    source: rtx-kg2
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
publications:
- authors:
  - Evan Morris
  - Gaurav Vaidya
  - Phil Owen
  - Jason Reilly
  - Karamarie Fecho
  - Patrick Wang
  - Yaphet Kebede
  - E. Kathleen Carter
  - Chris Bizon
  category: Publication
  doi: 10.48550/arXiv.2601.10008
  id: https://doi.org/10.48550/arXiv.2601.10008
  journal: arXiv
  preferred: true
  title: 'The "I" in FAIR: Translating from Interoperability in Principle to Interoperation
    in Practice'
  year: '2026'
repository: https://github.com/NCATSTranslator/NodeNormalization
synonyms:
- NodeNorm
- Node Normalization
- Node Normalizer
---
# SRI Node Normalizer

The SRI Node Normalizer (NodeNorm) is a utility service of the NCATS Biomedical Data Translator. It was built by RENCI for the Standards and Reference Implementation (SRI) team. Its Translator information resource id is `infores:sri-node-normalizer`.

## What it does

Given a CURIE, Node Normalization returns:

- the preferred CURIE for the entity (the clique leader),
- all other known equivalent identifiers,
- a preferred label,
- the entity's semantic types from the [Biolink Model](https://biolink.github.io/biolink-model/).

Optional conflations merge cliques that are often treated as one, such as genes with their protein products or drugs with their active chemicals.

## Data

The identifier cliques come from [Babel](https://github.com/NCATSTranslator/Babel), which combines cross-references and mappings from many biomedical vocabularies and databases and ensures CURIE prefixes are Biolink Model compliant. The companion Name Resolver service serves the same cliques for free-text lookup.

## Deployments

- RENCI: https://nodenormalization-sri.renci.org/docs
- Translator: https://nodenorm.transltr.io/docs

The Translator test and CI hostnames (`nodenorm.test.transltr.io`, `nodenorm.ci.transltr.io`) returned HTTP 404 when checked on 2026-10-04.