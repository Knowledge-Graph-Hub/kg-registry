---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: email
    value: intact-help@ebi.ac.uk
  - contact_type: url
    value: https://www.ebi.ac.uk/about/contact/support/complexportal
  id: ebi
  label: EMBL-EBI
creation_date: '2025-07-17T00:00:00Z'
description: The Complex Portal is an encyclopaedic resource of macromolecular complexes
  from model organisms, providing manually curated and high-confidence machine-learning
  predicted protein complexes with comprehensive structural and functional annotation.
domains:
- proteomics
- systems biology
- protein interactions
funding:
- EMBL-EBI
homepage_url: https://www.ebi.ac.uk/complexportal/
id: complexportal
infores_id: complex-portal
last_modified_date: '2026-12-03T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/licenses/by/4.0/
  label: CC BY 4.0
name: Complex Portal
products:
- category: GraphicalInterface
  description: Web portal for searching, browsing, and visualizing macromolecular
    complexes with detailed annotations and structural information
  format: http
  id: complexportal.portal
  name: Complex Portal Web Interface
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_url: https://www.ebi.ac.uk/complexportal/
- category: Product
  description: Complete Complex Portal dataset in PSI-MI XML 2.5 format, organized
    by species
  format: psi_mi_xml
  id: complexportal.psi25
  name: Complex Portal PSI-MI XML 2.5
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/psi25/
- category: Product
  description: Complete Complex Portal dataset in PSI-MI XML 3.0 format, organized
    by species
  format: psi_mi_xml
  id: complexportal.psi30
  name: Complex Portal PSI-MI XML 3.0
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/psi30/
- category: Product
  description: Complex Portal data in ComplexTAB flat-file format for easy parsing
    and Excel compatibility, organized by species
  format: tsv
  id: complexportal.complextab
  name: Complex Portal ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/
- category: Product
  compression: zip
  description: Human complexes dataset from Complex Portal in PSI-MI XML 2.5 format
  format: psi_mi_xml
  id: complexportal.human.psi25
  name: Complex Portal Human PSI-MI XML 2.5
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 27080450
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/psi25/Homo_sapiens.zip
- category: Product
  compression: zip
  description: Human complexes dataset from Complex Portal in PSI-MI XML 3.0 format
  format: psi_mi_xml
  id: complexportal.human.psi30
  name: Complex Portal Human PSI-MI XML 3.0
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 23735308
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/psi30/human.zip
- category: Product
  compression: zip
  description: Human predicted complexes dataset from Complex Portal in PSI-MI XML
    2.5 format
  format: psi_mi_xml
  id: complexportal.human.predicted.psi25
  name: Complex Portal Human Predicted PSI-MI XML 2.5
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 152994603
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/psi25/Homo_sapiens_predicted.zip
- category: Product
  compression: zip
  description: Human predicted complexes dataset from Complex Portal in PSI-MI XML
    3.0 format
  format: psi_mi_xml
  id: complexportal.human.predicted.psi30
  name: Complex Portal Human Predicted PSI-MI XML 3.0
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 120346920
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/psi30/human_predicted.zip
- category: Product
  description: Human complexes dataset from Complex Portal in ComplexTAB format
  format: tsv
  id: complexportal.human.complextab
  name: Complex Portal Human ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 5056483
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/9606.tsv
- category: Product
  description: Human predicted complexes dataset from Complex Portal in ComplexTAB
    format
  format: tsv
  id: complexportal.human.predicted.complextab
  name: Complex Portal Human Predicted ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 5194064
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/9606_predicted.tsv
- category: Product
  compression: zip
  description: Mouse complexes dataset from Complex Portal in PSI-MI XML 2.5 format
  format: psi_mi_xml
  id: complexportal.mouse.psi25
  name: Complex Portal Mouse PSI-MI XML 2.5
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 6265397
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/psi25/Mus_musculus.zip
- category: Product
  compression: zip
  description: Mouse complexes dataset from Complex Portal in PSI-MI XML 3.0 format
  format: psi_mi_xml
  id: complexportal.mouse.psi30
  name: Complex Portal Mouse PSI-MI XML 3.0
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 5335441
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/psi30/mouse.zip
- category: Product
  description: Mouse complexes dataset from Complex Portal in ComplexTAB format
  format: tsv
  id: complexportal.mouse.complextab
  name: Complex Portal Mouse ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 1451848
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/10090.tsv
- category: Product
  compression: zip
  description: Yeast complexes dataset from Complex Portal in PSI-MI XML 2.5 format
  format: psi_mi_xml
  id: complexportal.yeast.psi25
  name: Complex Portal Yeast PSI-MI XML 2.5
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 4635082
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/psi25/Saccharomyces_cerevisiae.zip
- category: Product
  compression: zip
  description: Yeast complexes dataset from Complex Portal in PSI-MI XML 3.0 format
  format: psi_mi_xml
  id: complexportal.yeast.psi30
  name: Complex Portal Yeast PSI-MI XML 3.0
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 4038669
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/psi30/yeast.zip
- category: Product
  description: Budding yeast (S288c) complexes dataset from Complex Portal in ComplexTAB
    format
  format: tsv
  id: complexportal.yeast.s288c.complextab
  name: Complex Portal Yeast S288c ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 892741
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/559292.tsv
- category: Product
  description: Fruit fly complexes dataset from Complex Portal in ComplexTAB format
  format: tsv
  id: complexportal.fruitfly.complextab
  name: Complex Portal Fruit Fly ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 331098
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/7227.tsv
- category: Product
  description: Worm complexes dataset from Complex Portal in ComplexTAB format
  format: tsv
  id: complexportal.worm.complextab
  name: Complex Portal Worm ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 179822
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/6239.tsv
- category: Product
  description: E. coli complexes dataset from Complex Portal in ComplexTAB format
  format: tsv
  id: complexportal.ecoli.complextab
  name: Complex Portal E. coli ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 545353
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/83333.tsv
- category: Product
  description: Bacillus subtilis complexes dataset from Complex Portal in ComplexTAB
    format
  format: tsv
  id: complexportal.bsubtilis.complextab
  name: Complex Portal Bacillus subtilis ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 4539
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/562.tsv
- category: Product
  description: Arabidopsis thaliana complexes dataset from Complex Portal in ComplexTAB
    format
  format: tsv
  id: complexportal.arabidopsis.complextab
  name: Complex Portal Arabidopsis thaliana ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 426981
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/3702.tsv
- category: Product
  description: Lamprey complexes dataset from Complex Portal in ComplexTAB format
  format: tsv
  id: complexportal.lamprey.complextab
  name: Complex Portal Lamprey ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 2639
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/6523.tsv
- category: Product
  description: Pufferfish (Tetraodon nigroviridis) complexes dataset from Complex
    Portal in ComplexTAB format
  format: tsv
  id: complexportal.pufferfish.tetraodon.complextab
  name: Complex Portal Pufferfish (Tetraodon) ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 2753
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/7787.tsv
- category: Product
  description: Pufferfish (Takifugu rubripes) complexes dataset from Complex Portal
    in ComplexTAB format
  format: tsv
  id: complexportal.pufferfish.takifugu.complextab
  name: Complex Portal Pufferfish (Takifugu) ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 2900
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/7788.tsv
- category: Product
  description: Zebrafish complexes dataset from Complex Portal in ComplexTAB format
  format: tsv
  id: complexportal.zebrafish.complextab
  name: Complex Portal Zebrafish ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 10758
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/7955.tsv
- category: Product
  description: African clawed frog complexes dataset from Complex Portal in ComplexTAB
    format
  format: tsv
  id: complexportal.xenopus.complextab
  name: Complex Portal African Clawed Frog ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 9146
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/8355.tsv
- category: Product
  description: Sea urchin complexes dataset from Complex Portal in ComplexTAB format
  format: tsv
  id: complexportal.seaurchin.complextab
  name: Complex Portal Sea Urchin ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 25445
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/8732.tsv
- category: Product
  description: Chicken complexes dataset from Complex Portal in ComplexTAB format
  format: tsv
  id: complexportal.chicken.complextab
  name: Complex Portal Chicken ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 59744
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/9031.tsv
- category: Product
  description: Dog complexes dataset from Complex Portal in ComplexTAB format
  format: tsv
  id: complexportal.dog.complextab
  name: Complex Portal Dog ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 5945
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/9615.tsv
- category: Product
  description: Pig complexes dataset from Complex Portal in ComplexTAB format
  format: tsv
  id: complexportal.pig.complextab
  name: Complex Portal Pig ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 11171
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/9823.tsv
- category: Product
  description: Cattle complexes dataset from Complex Portal in ComplexTAB format
  format: tsv
  id: complexportal.cattle.complextab
  name: Complex Portal Cattle ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 32682
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/9913.tsv
- category: Product
  description: Sheep complexes dataset from Complex Portal in ComplexTAB format
  format: tsv
  id: complexportal.sheep.complextab
  name: Complex Portal Sheep ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 1339
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/9940.tsv
- category: Product
  description: Rabbit complexes dataset from Complex Portal in ComplexTAB format
  format: tsv
  id: complexportal.rabbit.complextab
  name: Complex Portal Rabbit ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 13180
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/9986.tsv
- category: Product
  description: Rat complexes dataset from Complex Portal in ComplexTAB format
  format: tsv
  id: complexportal.rat.complextab
  name: Complex Portal Rat ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 267755
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/10116.tsv
- category: Product
  description: Helicobacter pylori complexes dataset from Complex Portal in ComplexTAB
    format
  format: tsv
  id: complexportal.hpylori.complextab
  name: Complex Portal Helicobacter pylori ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 2243
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/208964.tsv
- category: Product
  description: Pseudomonas aeruginosa complexes dataset from Complex Portal in ComplexTAB
    format
  format: tsv
  id: complexportal.paeru.complextab
  name: Complex Portal Pseudomonas aeruginosa ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 2105
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/243277.tsv
- category: Product
  description: Fission yeast complexes dataset from Complex Portal in ComplexTAB format
  format: tsv
  id: complexportal.fissionyeast.complextab
  name: Complex Portal Fission Yeast ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 172403
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/284812.tsv
- category: Product
  description: Dictyostelium discoideum complexes dataset from Complex Portal in ComplexTAB
    format
  format: tsv
  id: complexportal.dictyostelium.complextab
  name: Complex Portal Dictyostelium discoideum ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 33082
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/694009.tsv
- category: Product
  description: Leishmania major complexes dataset from Complex Portal in ComplexTAB
    format
  format: tsv
  id: complexportal.leishmania.complextab
  name: Complex Portal Leishmania major ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 9412
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/1235996.tsv
- category: Product
  description: Toxoplasma gondii complexes dataset from Complex Portal in ComplexTAB
    format
  format: tsv
  id: complexportal.toxoplasma.complextab
  name: Complex Portal Toxoplasma gondii ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 24961
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/1263720.tsv
- category: Product
  description: SARS-CoV-2 complexes dataset from Complex Portal in ComplexTAB format
  format: tsv
  id: complexportal.sarscov2.complextab
  name: Complex Portal SARS-CoV-2 ComplexTAB
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 73071
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/complextab/2697049.tsv
- category: Product
  description: Tab-delimited list of complexes released in the current Complex Portal
    FTP release
  format: txt
  id: complexportal.released-complexes
  name: Complex Portal Released Complexes
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 265768
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/released_complexes.txt
- category: MappingProduct
  description: Cross-references exported from Complex Portal to external databases
  format: tsv
  id: complexportal.db-crossrefs
  name: Complex Portal Database Cross-References
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 1258425
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/various/complex_portal_dr_export.tsv
- category: MappingProduct
  description: Translation table between stable Complex Portal IDs and IntAct accession
    identifiers
  format: txt
  id: complexportal.id-translation
  name: Complex Portal ID Translation Table
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 69895
  product_url: https://ftp.ebi.ac.uk/pub/databases/intact/complex/current/various/cpx_ebi_ac_translation.txt
- category: ProgrammingInterface
  description: RESTful web service API for programmatic access to Complex Portal data
  format: http
  id: complexportal.webservice
  name: Complex Portal Web Service
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_url: https://www.ebi.ac.uk/complexportal/webservice
- category: DocumentationProduct
  description: Comprehensive documentation covering data formats, API usage, and complex
    annotation guidelines
  format: http
  id: complexportal.documentation
  name: Complex Portal Documentation
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_url: https://www.ebi.ac.uk/complexportal/documentation
- description: The MechRepoNet knowledge graph in its original format
  format: mixed
  id: mechreponet.kg
  name: MechRepoNet Knowledge Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: biolink
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: cl
  - relation_type: prov:hadPrimarySource
    source: complexportal
  - relation_type: prov:hadPrimarySource
    source: ctd
  - relation_type: prov:hadPrimarySource
    source: doid
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: hetionet
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: interpro
  - relation_type: prov:hadPrimarySource
    source: mechreponet
  - relation_type: prov:hadPrimarySource
    source: mirtarbase
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: pr
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: rnacentral
  - relation_type: prov:hadPrimarySource
    source: uberon
  - relation_type: prov:hadPrimarySource
    source: unii
  product_url: https://github.com/SuLab/MechRepoNet/releases/tag/publication
- category: Product
  description: complexportal Nodes TSV
  format: tsv
  id: obo-db-ingest.complexportal.tsv
  license:
    id: https://creativecommons.org/publicdomain/zero/1.0/
    label: CC0-1.0
  name: complexportal Nodes TSV
  original_source:
  - relation_type: prov:hadPrimarySource
    source: complexportal
  - relation_type: prov:hadPrimarySource
    source: obo-db-ingest
  product_file_size: 654220
  product_url: https://w3id.org/biopragmatics/resources/complexportal/complexportal.tsv
- category: Product
  description: FTP site containing current and archived GOA annotation files for all
    species
  format: http
  id: goa.ftp
  name: GOA FTP Site
  original_source:
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: goa
  product_url: https://ftp.ebi.ac.uk/pub/databases/GO/goa/
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: uniprot
  - relation_type: prov:wasInformedBy
    source: rnacentral
  - relation_type: prov:wasInformedBy
    source: complexportal
- category: Product
  description: complexportal OBO
  format: obo
  id: obo-db-ingest.complexportal.obo
  license:
    id: https://creativecommons.org/publicdomain/zero/1.0/
    label: CC0-1.0
  name: complexportal OBO
  original_source:
  - relation_type: prov:hadPrimarySource
    source: obo-db-ingest
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 921494
  product_url: https://w3id.org/biopragmatics/resources/complexportal/complexportal.obo
- category: Product
  description: complexportal OWL
  format: owl
  id: obo-db-ingest.complexportal.owl
  license:
    id: https://creativecommons.org/publicdomain/zero/1.0/
    label: CC0-1.0
  name: complexportal OWL
  original_source:
  - relation_type: prov:hadPrimarySource
    source: obo-db-ingest
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 1099541
  product_url: https://w3id.org/biopragmatics/resources/complexportal/complexportal.owl
- category: Product
  description: complexportal OBO Graph JSON
  format: json
  id: obo-db-ingest.complexportal.json
  license:
    id: https://creativecommons.org/publicdomain/zero/1.0/
    label: CC0-1.0
  name: complexportal OBO Graph JSON
  original_source:
  - relation_type: prov:hadPrimarySource
    source: obo-db-ingest
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 1096476
  product_url: https://w3id.org/biopragmatics/resources/complexportal/complexportal.json
- category: MappingProduct
  description: complexportal SSSOM
  format: sssom
  id: obo-db-ingest.complexportal.sssom.tsv
  license:
    id: https://creativecommons.org/publicdomain/zero/1.0/
    label: CC0-1.0
  name: complexportal SSSOM
  original_source:
  - relation_type: prov:hadPrimarySource
    source: obo-db-ingest
  - relation_type: prov:hadPrimarySource
    source: complexportal
  product_file_size: 58537
  product_url: https://w3id.org/biopragmatics/resources/complexportal/complexportal.sssom.tsv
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
- category: Product
  description: Babel compendia, one file per Biolink type (for example Gene, Protein,
    Disease, ChemicalEntity, SmallMolecule, AnatomicalEntity). Each line is a JSON
    object for one clique, listing its identifiers with labels, descriptions and taxa,
    plus the preferred name and information content. Files carry a .txt extension;
    the Gene and Protein files (about 17.8 GB and 46.7 GB) are also split into parts.
  format: json
  id: babel.compendia
  latest_version: 2026jul22
  name: Babel Compendia
  original_source:
  - relation_type: prov:hadPrimarySource
    source: babel
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: ensembl
  - relation_type: prov:hadPrimarySource
    source: pmc
  - relation_type: prov:hadPrimarySource
    source: umls
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: mgi
  - relation_type: prov:hadPrimarySource
    source: rgd
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: pr
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: hmdb
  - relation_type: prov:hadPrimarySource
    source: unii
  - relation_type: prov:hadPrimarySource
    source: rxnorm
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: snomedct
  - relation_type: prov:hadPrimarySource
    source: fma
  - relation_type: prov:hadPrimarySource
    source: rhea
  - relation_type: prov:hadPrimarySource
    source: ncit
  - relation_type: prov:hadPrimarySource
    source: meddra
  - relation_type: prov:hadPrimarySource
    source: wormbase
  - relation_type: prov:hadPrimarySource
    source: hgnc
  - relation_type: prov:hadPrimarySource
    source: clo
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: zfin
  - relation_type: prov:hadPrimarySource
    source: flybase
  - relation_type: prov:hadPrimarySource
    source: smpdb
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: mondo
  - relation_type: prov:hadPrimarySource
    source: panther
  - relation_type: prov:hadPrimarySource
    source: medgen
  - relation_type: prov:hadPrimarySource
    source: complexportal
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: kegg
  - relation_type: prov:hadPrimarySource
    source: uberon
  - relation_type: prov:hadPrimarySource
    source: mp
  - relation_type: prov:hadPrimarySource
    source: dictybase
  - relation_type: prov:hadPrimarySource
    source: gtopdb
  - relation_type: prov:hadPrimarySource
    source: doid
  - relation_type: prov:hadPrimarySource
    source: orphanet
  - relation_type: prov:hadPrimarySource
    source: efo
  - relation_type: prov:hadPrimarySource
    source: emapa
  - relation_type: prov:hadPrimarySource
    source: sgd
  - relation_type: prov:hadPrimarySource
    source: drugcentral
  - relation_type: prov:hadPrimarySource
    source: cl
  product_url: https://stars.renci.org/var/babel_outputs/latest/compendia/
publications:
- authors:
  - Birgit H M Meldal
  - Hema Bye-A-Jee
  - Lukáš Gajdoš
  - Zuzana Hammerová
  - Aneta Horáčková
  - Filip Melicher
  - Livia Perfetto
  - Daniel Pokorný
  - Milagros Rodriguez Lopez
  - Alžběta Türková
  - Edith D Wong
  - Zengyan Xie
  - Elisabeth Barrera Casanova
  - Noemi del-Toro
  - Maximilian Koch
  - Pablo Porras
  - Henning Hermjakob
  - Sandra Orchard
  doi: 10.1093/nar/gky1001
  id: doi:10.1093/nar/gky1001
  journal: Nucleic Acids Research
  preferred: true
  title: 'Complex Portal 2018: extended content and enhanced visualization tools for
    macromolecular complexes'
  year: '2019'
- authors:
  - Birgit H M Meldal
  - Sandra Orchard
  doi: 10.1093/nar/gku975
  id: doi:10.1093/nar/gku975
  journal: Nucleic Acids Research
  title: The complex portal–an encyclopaedia of macromolecular complexes
  year: '2015'
semantic_farm_prefixes:
- complexportal
taxon:
- NCBITaxon:562
- NCBITaxon:3702
- NCBITaxon:6239
- NCBITaxon:6523
- NCBITaxon:7227
- NCBITaxon:7787
- NCBITaxon:7788
- NCBITaxon:7955
- NCBITaxon:8355
- NCBITaxon:8732
- NCBITaxon:9031
- NCBITaxon:9606
- NCBITaxon:9615
- NCBITaxon:9823
- NCBITaxon:9913
- NCBITaxon:9940
- NCBITaxon:9986
- NCBITaxon:10090
- NCBITaxon:10116
- NCBITaxon:83333
- NCBITaxon:208964
- NCBITaxon:243277
- NCBITaxon:284812
- NCBITaxon:559292
- NCBITaxon:694009
- NCBITaxon:1235996
- NCBITaxon:1263720
- NCBITaxon:2697049
---
# Complex Portal

## Overview

The Complex Portal is a comprehensive, manually curated resource of macromolecular complexes from key model organisms. It serves as an authoritative aggregator that combines expert manual curation with high-confidence machine-learning predictions to provide detailed annotations for protein complexes that have been experimentally characterized.

## Data Content

The Complex Portal defines complexes as assemblies of two or more proteins and/or nucleic acids that are stable enough to be reconstituted in vitro and have demonstrated specific molecular functions. The resource covers multiple organisms:

- **Human** (*Homo sapiens*) - Most comprehensive coverage
- **Mouse** (*Mus musculus*) - Key model organism
- **Yeast** (*Saccharomyces cerevisiae*) - Well-studied unicellular model
- **Fruit fly** (*Drosophila melanogaster*) - Developmental biology model
- **Worm** (*Caenorhabditis elegans*) - Simple multicellular model
- **E. coli** (*Escherichia coli*) - Bacterial model

### Complex Annotation Features

Each complex entry provides:

- **Protein composition** with UniProt identifiers and stoichiometry
- **Functional annotation** using Gene Ontology terms
- **Cellular localization** and tissue distribution
- **Structural information** and cross-references to PDB
- **Disease associations** and clinical relevance
- **Experimental evidence** with literature references
- **Complex assembly pathways** and regulatory mechanisms

### High-Confidence Predictions

In addition to manually curated complexes, the portal includes:

- **hu.MAP 3.0 predictions** - Machine learning-derived human protein complexes
- **MuSIC predictions** - Multi-species interaction complexes
- Quality scores and confidence metrics for computational predictions

## Data Formats and Access

### File Formats

1. **PSI-MI XML 2.5/3.0** - Proteomics Standards Initiative format with comprehensive metadata
2. **ComplexTAB** - Flat-file format designed for easy parsing and Excel compatibility
3. **Web Service API** - RESTful interface for programmatic access

### Data Organization

Data is systematically organized by:
- **Species-specific files** for targeted organism studies
- **Complete datasets** for comprehensive analyses
- **Monthly releases** with version control and change logs
- **FTP access** for bulk downloads and automated processing

## Applications

### Research Applications

- **Systems biology** modeling of cellular networks
- **Drug discovery** targeting specific protein complexes
- **Structural biology** studies of macromolecular assemblies
- **Proteomics** analysis of complex compositions
- **Disease research** investigating complex dysfunction

### Integration Partners

The Complex Portal integrates with and contributes to:

- **IntAct** molecular interaction database
- **UniProt** protein sequence and annotation
- **PDBe** structural biology database
- **Gene Ontology** functional annotation
- **Reactome** pathway database

## Quality Assurance

### Curation Standards

- Manual curation from peer-reviewed literature
- Expert biocurator review and validation
- Cross-referencing with multiple evidence sources
- Regular updates incorporating new experimental data
- Community feedback and correction mechanisms

### Data Reliability

- Experimental evidence requirements for all entries
- Confidence scoring for computational predictions
- Version tracking and change documentation
- Quality metrics and validation procedures

## Citations and Usage

The Complex Portal is freely available under CC BY 4.0 license. Users should cite both the database and specific datasets used. The resource serves as a Global Core Biodata Resource and is part of the ELIXIR infrastructure for biological data management.