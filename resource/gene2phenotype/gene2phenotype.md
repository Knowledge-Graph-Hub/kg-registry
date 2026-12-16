---
activity_status: active
category: DataSource
contacts:
- category: Individual
  contact_details:
  - contact_type: email
    value: hvf21@cam.ac.uk
  label: Helen V. Firth
- category: Individual
  contact_details:
  - contact_type: email
    value: seh@ebi.ac.uk
  label: Sarah E. Hunt
creation_date: '2026-01-23T00:00:00Z'
description: A curated gene-disease evidence resource linking genes, variant mechanisms,
  and clinical phenotypes to support rare disease interpretation.
domains:
- genomics
- phenotype
- biomedical
- rare disease
homepage_url: https://www.ebi.ac.uk/gene2phenotype/
id: gene2phenotype
infores_id: gene2phenotype
last_modified_date: '2026-09-23T00:00:00Z'
layout: resource_detail
license:
  id: https://www.ebi.ac.uk/about/terms-of-use/
  label: EMBL-EBI Terms of Use
name: Gene2Phenotype
products:
- category: GraphicalInterface
  description: Main interface for searching curated gene-disease evidence and panels.
  format: http
  id: gene2phenotype.portal
  name: Gene2Phenotype Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: gene2phenotype
  product_url: https://www.ebi.ac.uk/gene2phenotype/
- category: ProgrammingInterface
  description: API documentation interface for programmatic access to G2P records.
  format: http
  id: gene2phenotype.api
  name: Gene2Phenotype API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: gene2phenotype
  product_url: https://www.ebi.ac.uk/gene2phenotype/api/
- category: ProgrammingInterface
  description: OpenAPI schema endpoint for the Gene2Phenotype API.
  format: http
  id: gene2phenotype.api.schema
  name: Gene2Phenotype API Schema
  original_source:
  - relation_type: prov:hadPrimarySource
    source: gene2phenotype
  product_url: https://www.ebi.ac.uk/gene2phenotype/api/schema/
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
  description: KGX nodes file for EBI Gene2Phenotype KG
  format: kgx-jsonl
  id: kg-ebi-gene2pheno.nodes.kgx
  name: EBI gene2pheno KGX nodes
  original_source:
  - relation_type: prov:hadPrimarySource
    source: kg-ebi-gene2pheno
  - relation_type: prov:hadPrimarySource
    source: gene2phenotype
  - relation_type: prov:wasDerivedFrom
    source: hgnc
  - relation_type: prov:wasDerivedFrom
    source: omim
  - relation_type: prov:wasDerivedFrom
    source: orphanet
  product_file_size: 62139
  product_url: https://github.com/biothings/pending.api/blob/translator-output/plugins/ebi_gene2phenotype/EBIgene2pheno_kgx_nodes.jsonl
- category: GraphProduct
  description: KGX edges file for EBI Gene2Phenotype KG
  format: kgx-jsonl
  id: kg-ebi-gene2pheno.edges.kgx
  name: EBI gene2pheno KGX edges
  original_source:
  - relation_type: prov:hadPrimarySource
    source: kg-ebi-gene2pheno
  - relation_type: prov:hadPrimarySource
    source: gene2phenotype
  - relation_type: prov:wasDerivedFrom
    source: hgnc
  - relation_type: prov:wasDerivedFrom
    source: omim
  - relation_type: prov:wasDerivedFrom
    source: orphanet
  product_file_size: 133106
  product_url: https://github.com/biothings/pending.api/blob/translator-output/plugins/ebi_gene2phenotype/EBIgene2pheno_kgx_edges.jsonl
- category: GraphProduct
  description: TRAPI edges file for EBI Gene2Phenotype KG
  format: trapi-jsonl
  id: kg-ebi-gene2pheno.edges.trapi
  name: EBI gene2pheno TRAPI edges
  original_source:
  - relation_type: prov:hadPrimarySource
    source: kg-ebi-gene2pheno
  - relation_type: prov:hadPrimarySource
    source: gene2phenotype
  - relation_type: prov:wasDerivedFrom
    source: hgnc
  - relation_type: prov:wasDerivedFrom
    source: omim
  - relation_type: prov:wasDerivedFrom
    source: orphanet
  product_file_size: 142045
  product_url: https://github.com/biothings/pending.api/blob/translator-output/plugins/ebi_gene2phenotype/EBIgene2pheno_trapi_edges.jsonl
- category: ProgrammingInterface
  description: TRAPI endpoint for the Service Provider team, served by BioThings Explorer,
    querying the BioThings and other APIs registered to the team in SmartAPI.
  format: http
  id: service-kp.trapi
  is_public: true
  name: Service Provider TRAPI
  original_source:
  - relation_type: prov:hadPrimarySource
    source: service-kp
  - relation_type: prov:hadPrimarySource
    source: biothings
  - relation_type: prov:hadPrimarySource
    source: monarchinitiative
  - relation_type: prov:hadPrimarySource
    source: ctd
  - relation_type: prov:hadPrimarySource
    source: complexportal
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: litvar
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: ols
  - relation_type: prov:hadPrimarySource
    source: alliance
  - relation_type: prov:hadPrimarySource
    source: bindingdb
  - relation_type: prov:hadPrimarySource
    source: bioplanet
  - relation_type: prov:hadPrimarySource
    source: ddinter
  - relation_type: prov:hadPrimarySource
    source: dgidb
  - relation_type: prov:hadPrimarySource
    source: diseases
  - relation_type: prov:hadPrimarySource
    source: gene2phenotype
  - relation_type: prov:hadPrimarySource
    source: foodb
  - relation_type: prov:hadPrimarySource
    source: gtrx
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: idisk
  - relation_type: prov:hadPrimarySource
    source: innatedb
  - relation_type: prov:hadPrimarySource
    source: mgi
  - relation_type: prov:hadPrimarySource
    source: pfocr
  - relation_type: prov:hadPrimarySource
    source: repodb
  - relation_type: prov:hadPrimarySource
    source: rhea
  - relation_type: prov:hadPrimarySource
    source: semmeddb
  - relation_type: prov:hadPrimarySource
    source: suppkg
  - relation_type: prov:hadPrimarySource
    source: ttd
  - relation_type: prov:hadPrimarySource
    source: uberon
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: clingen
  - relation_type: prov:hadPrimarySource
    source: cpdb
  - relation_type: prov:hadPrimarySource
    source: panther
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: aeolus
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: drugcentral
  - relation_type: prov:hadPrimarySource
    source: disgenet
  - relation_type: prov:hadPrimarySource
    source: mondo
  - relation_type: prov:hadPrimarySource
    source: civic
  - relation_type: prov:hadPrimarySource
    source: clinvar
  - relation_type: prov:hadPrimarySource
    source: dbsnp
  - relation_type: prov:hadPrimarySource
    source: doid
  - relation_type: prov:hadPrimarySource
    source: multiomics-kp
  - relation_type: prov:hadPrimarySource
    source: text-mining-kp
  - relation_type: prov:hadPrimarySource
    source: gdsc
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:wasInformedBy
    source: biothings-explorer
  - relation_type: prov:hadPrimarySource
    source: mygene
  - relation_type: prov:hadPrimarySource
    source: mychem
  - relation_type: prov:hadPrimarySource
    source: mydisease
  - relation_type: prov:hadPrimarySource
    source: fooddata-central
  - relation_type: prov:hadPrimarySource
    source: myvariant
  product_url: https://bte.transltr.io/v1/team/Service%20Provider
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
publications:
- id: https://www.ncbi.nlm.nih.gov/pubmed/39506859
  authors:
  - T. Michael Yates
  - Morad Ansari
  - Louise Thompson
  - Sarah E. Hunt
  - Elena Cibrian Uhalte
  - Rachel J. Hobson
  - Joseph A. Marsh
  - Caroline F. Wright
  - Helen V. Firth
  doi: 10.1186/s13073-024-01398-1
  journal: Genome Medicine
  preferred: true
  title: Curating genomic disease-gene relationships with Gene2Phenotype (G2P)
  year: '2024'
- id: https://www.ncbi.nlm.nih.gov/pubmed/31147538
  authors:
  - Anja Thormann
  - Mihail Halachev
  - William McLaren
  - David J. Moore
  - Victoria Svinti
  - Archie Campbell
  - Shona M. Kerr
  - Marc Tischkowitz
  - Sarah E. Hunt
  - Malcolm G. Dunlop
  - Matthew E. Hurles
  - Caroline F. Wright
  - Helen V. Firth
  - Fiona Cunningham
  - David R. FitzPatrick
  doi: 10.1038/s41467-019-10016-3
  journal: Nature Communications
  title: Flexible and scalable diagnostic filtering of genomic variants using G2P with
    Ensembl VEP
  year: '2019'
repository: https://github.com/EBI-G2P/gene2phenotype_api
synonyms:
- G2P
- Gene2Phenotype
---
# Gene2Phenotype

Gene2Phenotype is a curated resource linking genes, variant consequences, molecular
mechanisms, and diseases to support rare disease interpretation.