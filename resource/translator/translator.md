---
activity_status: active
category: Aggregator
collection:
- translator
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: https://ncats.nih.gov/research/research-activities/translator
  id: translator-program
  label: NCATS Biomedical Translator Program
creation_date: '2026-01-22T00:00:00Z'
description: Aggregated, transformed graph datasets distributed by the NCATS Translator
  program via the Translator KGX release site. Each package provides a KGX graph built
  from an upstream source and normalized with Translator pipelines.
domains:
- biomedical
- clinical
- drug discovery
homepage_url: https://kgx-storage.ci.transltr.io/releases/
id: translator
last_modified_date: '2026-12-16T00:00:00Z'
layout: resource_detail
license:
  id: https://opensource.org/license/mit/
  label: MIT
name: NCATS Translator Graph Releases
products:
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
    release site (release 1.0.2; source version 36; Biolink 4.4.4; Node Normalizer
    data 2025sep1).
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
  description: Aggregated KGX JSONL graph package combining 29 Translator release
    sources (release 1.0.4; Biolink 4.4.4; Node Normalizer data 2025sep1).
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
  description: Aggregated KGX JSONL graph package combining 22 Translator release
    sources, leaving out sources with restrictive licenses (release 1.0.4; Biolink
    4.4.4; Node Normalizer data 2025sep1).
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
- category: DocumentationProduct
  description: Translator wiki documentation for Clinical Trials KP, including source
    and access details.
  format: http
  id: ctkp.docs
  name: Clinical Trials KP Documentation
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ctkp
  - relation_type: prov:hadPrimarySource
    source: translator
  product_url: https://github.com/NCATSTranslator/Translator-All/wiki/Clinical-Trials-KP
- category: ProcessProduct
  description: Code for the Drug Approvals KP
  format: python
  id: drug-approvals-kp.code
  name: Drug Approvals KP code
  original_source:
  - relation_type: prov:hadPrimarySource
    source: drug-approvals-kp
  - relation_type: prov:hadPrimarySource
    source: translator
  product_url: https://github.com/multiomicsKP/drug_approvals_kp
- category: ProgrammingInterface
  description: Translator Reasoner API endpoint for Genetics KP.
  format: http
  id: genetics-kp.trapi
  name: Genetics KP TRAPI Endpoint
  original_source:
  - relation_type: prov:hadPrimarySource
    source: genetics-kp
  - relation_type: prov:hadPrimarySource
    source: translator
  product_url: https://genetics-kp.transltr.io/genetics_provider/trapi/v1.5/
- category: ProgrammingInterface
  description: Translator Reasoner API (TRAPI) endpoint for querying ICEES KG using
    standardized Translator protocols
  format: http
  id: icees-kg.trapi
  name: ICEES KG TRAPI API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: mondo
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: umls
  - relation_type: prov:hadPrimarySource
    source: hmdb
  - relation_type: prov:hadPrimarySource
    source: icees-kg
  - relation_type: prov:hadPrimarySource
    source: translator
  product_url: https://robokop.renci.org/api-docs/docs/automat/icees-kg-trapi
- category: Product
  description: Meta knowledge graph and metadata describing the data sources, node
    types, edge types, and predicates available in ICEES KG
  format: json
  id: icees-kg.metadata
  name: ICEES KG Metadata
  original_source:
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: mondo
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: umls
  - relation_type: prov:hadPrimarySource
    source: hmdb
  - relation_type: prov:hadPrimarySource
    source: icees-kg
  - relation_type: prov:hadPrimarySource
    source: translator
  product_url: https://robokop.renci.org/api-docs/docs/automat/metadata-metadata-get-icees-kg
- category: GraphProduct
  description: Release files for the Text Mining KP
  format: kgx
  id: text-mining-kp.graph
  name: Text Mining KP Release Files
  original_source:
  - relation_type: prov:hadPrimarySource
    source: text-mining-kp
  - relation_type: prov:hadPrimarySource
    source: translator
  product_url: https://storage.googleapis.com/translator-text-workflow-dev-public/
  warnings:
  - File was not able to be retrieved when checked on 2026-03-30_ No Content-Length
    header found
- category: DocumentationProduct
  description: SmartAPI registry entry for the Multiomics Clinical Trials KP TRAPI
    1.5 endpoint.
  format: http
  id: ctkp.smartapi
  name: Clinical Trials KP SmartAPI Registration
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ctkp
  - relation_type: prov:hadPrimarySource
    source: translator
  - relation_type: prov:wasInfluencedBy
    source: smartapi
  product_url: https://smart-api.info/registry?q=e51073371d7049b9643e1edbdd61bcbd
- category: ProgrammingInterface
  description: Production TRAPI 1.6 Knowledge Provider endpoint (/query, /asyncquery,
    /meta_knowledge_graph).
  format: http
  id: retriever.api
  is_public: true
  name: Retriever TRAPI API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: retriever
  - relation_type: prov:hadPrimarySource
    source: translator
  product_url: https://retriever.transltr.io/
- category: ProgrammingInterface
  description: Automat TRAPI endpoint for OHD@Carolina, with query, meta knowledge
    graph, Cypher and node lookup operations (Biolink 4.2.1).
  format: http
  id: ohd-carolina.trapi
  infores_id: automat-openhealthdata-carolina
  name: OHD@Carolina Automat TRAPI API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ohd-carolina
  - relation_type: prov:hadPrimarySource
    source: automat
  - relation_type: prov:hadPrimarySource
    source: translator
  product_url: https://automat.renci.org/ohd/docs
publications:
- authors:
  - Karamarie Fecho
  - Biomedical Data Translator Consortium
  doi: 10.1111/cts.70284
  id: https://doi.org/10.1111/cts.70284
  journal: Clinical and Translational Science
  title: 'Announcing the Biomedical Data Translator: Initial Public Release'
  year: '2025'
- authors:
  - The Biomedical Data Translator Consortium
  doi: 10.1111/cts.12591
  id: https://www.ncbi.nlm.nih.gov/pubmed/30412337
  journal: Clinical and Translational Science
  preferred: true
  title: Toward A Universal Biomedical Data Translator
  year: '2019'
- authors:
  - The Biomedical Data Translator Consortium
  doi: 10.1111/cts.12592
  id: https://www.ncbi.nlm.nih.gov/pubmed/30412340
  journal: Clinical and Translational Science
  title: 'The Biomedical Data Translator Program: Conception, Culture, and Community'
  year: '2019'
repository: https://github.com/NCATSTranslator/translator-ingests
tags:
- translator
---
## NCATS Translator Graph Releases

The NCATS Biomedical Data Translator program turns biomedical data sources into knowledge graphs that share one data model and one set of identifiers. This page tracks the graph packages that come out of that work.

Each package is a KGX graph in JSONL format. The [translator-ingests](https://github.com/NCATSTranslator/translator-ingests) pipeline builds one graph per source, maps its content to the Biolink Model, and normalizes its identifiers with the Node Normalizer. Two further packages combine many sources:

- **`translator_kg`** merges all of the sources in the release.
- **`translator_kg_open`** is the same graph without the sources that have restrictive licenses.

Every package has a `latest` folder with the graph and a `graph-metadata.json` file. That file gives the source version, the node and edge counts, and the terms of use of each source.

### Terms of Use

The ingest code is available under the MIT license. The release metadata does not give a license for the graphs themselves. It describes the terms of each source instead, so check the source before reusing its graph. Where a source states a named license, it is recorded on the product above.
