---
activity_status: active
category: DataSource
contacts:
  - category: Individual
    contact_details:
      - contact_type: email
        value: oriental-cds@163.com
    label: Dongsheng Cao
  - category: Organization
    contact_details:
      - contact_type: url
        value: https://ddinter.scbdd.com/
    label: CBDD Group, Xiangya School of Pharmaceutical Sciences, Central South University
creation_date: '2025-10-30T00:00:00Z'
description: DDInter is an open-access database specific to drug-drug interactions (DDIs) with comprehensive annotations including mechanism descriptions, risk levels, management strategies, and alternative medications to improve clinical decision-making and patient safety.
domains:
  - pharmacology
  - clinical
  - drug discovery
  - biomedical
  - drug interactions
homepage_url: https://github.com/NCATSTranslator/Translator-All/wiki/ddinter
id: ddinter
infores_id: ddinter
last_modified_date: '2026-12-08T00:00:00Z'
layout: resource_detail
name: DDinter
products:
  - category: Product
    description: Comprehensive drug-drug interaction annotations with mechanism descriptions, risk levels, management strategies, and alternative medication recommendations for clinical decision support.
    format: csv
    id: ddinter.ddi_annotations
    name: DDInter Drug-Drug Interaction Annotations
    original_source:
      - relation_type: prov:hadPrimarySource
        source: ddinter
    product_url: https://ddinter.scbdd.com/download/
  - category: GraphProduct
    compression: zip
    description: PharMeBINet V3 JSON release (Zenodo version published July 9, 2026; files dated 2026-07-06).
    format: json
    id: pharmebinet.json
    latest_version: v3
    name: PharMeBINet JSON Release
    original_source:
      - relation_type: prov:hadPrimarySource
        source: pharmebinet
    product_file_size: 3666110270
    product_url: https://zenodo.org/api/records/21276722/files/PharMeBINet_json_26_07_06.zip/content
    secondary_source:
      - relation_type: prov:wasDerivedFrom
        source: adrecs
      - relation_type: prov:wasDerivedFrom
        source: aelous
      - relation_type: prov:wasDerivedFrom
        source: atc
      - relation_type: prov:wasDerivedFrom
        source: bindingdb
      - relation_type: prov:wasDerivedFrom
        source: biogrid
      - relation_type: prov:wasDerivedFrom
        source: cl
      - relation_type: prov:wasDerivedFrom
        source: chebi
      - relation_type: prov:wasDerivedFrom
        source: clinvar
      - relation_type: prov:wasDerivedFrom
        source: ctd
      - relation_type: prov:wasDerivedFrom
        source: dbsnp
      - relation_type: prov:wasDerivedFrom
        source: ddinter
      - relation_type: prov:wasDerivedFrom
        source: doid
      - relation_type: prov:wasDerivedFrom
        source: diseases
      - relation_type: prov:wasDerivedFrom
        source: disgenet
      - relation_type: prov:wasDerivedFrom
        source: drugbank
      - relation_type: prov:wasDerivedFrom
        source: drugcentral
      - relation_type: prov:wasDerivedFrom
        source: efo
      - relation_type: prov:wasDerivedFrom
        source: fideo
      - relation_type: prov:wasDerivedFrom
        source: foodon
      - relation_type: prov:wasDerivedFrom
        source: gencc
      - relation_type: prov:wasDerivedFrom
        source: go
      - relation_type: prov:wasDerivedFrom
        source: gwascatalog
      - relation_type: prov:wasDerivedFrom
        source: hetionet
      - relation_type: prov:wasDerivedFrom
        source: hgnc
      - relation_type: prov:wasDerivedFrom
        source: hippie
      - relation_type: prov:wasDerivedFrom
        source: hmdb
      - relation_type: prov:wasDerivedFrom
        source: hp
      - relation_type: prov:wasDerivedFrom
        source: iid
      - relation_type: prov:wasDerivedFrom
        source: iptmnet
      - relation_type: prov:wasDerivedFrom
        source: markerdb
      - relation_type: prov:wasDerivedFrom
        source: med-rt
      - relation_type: prov:wasDerivedFrom
        source: mirbase
      - relation_type: prov:wasDerivedFrom
        source: mondo
      - relation_type: prov:wasDerivedFrom
        source: ncbigene
      - relation_type: prov:wasDerivedFrom
        source: ndfrt
      - relation_type: prov:wasDerivedFrom
        source: omim
      - relation_type: prov:wasDerivedFrom
        source: pathwaycommons
      - relation_type: prov:wasDerivedFrom
        source: pharmgkb
      - relation_type: prov:wasDerivedFrom
        source: ptmd
      - relation_type: prov:wasDerivedFrom
        source: pubchem
      - relation_type: prov:wasDerivedFrom
        source: qptm
      - relation_type: prov:wasDerivedFrom
        source: reactome
      - relation_type: prov:wasDerivedFrom
        source: refseq
      - relation_type: prov:wasDerivedFrom
        source: rnadisease
      - relation_type: prov:wasDerivedFrom
        source: rnainter
      - relation_type: prov:wasDerivedFrom
        source: sider
      - relation_type: prov:wasDerivedFrom
        source: smpdb
      - relation_type: prov:wasDerivedFrom
        source: ttd
      - relation_type: prov:wasDerivedFrom
        source: uberon
      - relation_type: prov:wasDerivedFrom
        source: uniprot
      - relation_type: prov:wasDerivedFrom
        source: wikipathways
  - category: GraphProduct
    compression: zip
    description: PharMeBINet V3 TSV release (Zenodo version published July 9, 2026; files dated 2026-07-06).
    format: tsv
    id: pharmebinet.tsv
    latest_version: v3
    name: PharMeBINet TSV Release
    original_source:
      - relation_type: prov:hadPrimarySource
        source: pharmebinet
    product_file_size: 3772040437
    product_url: https://zenodo.org/api/records/21276722/files/PharMeBINet_tsv_26_07_06.zip/content
    secondary_source:
      - relation_type: prov:wasDerivedFrom
        source: adrecs
      - relation_type: prov:wasDerivedFrom
        source: aelous
      - relation_type: prov:wasDerivedFrom
        source: atc
      - relation_type: prov:wasDerivedFrom
        source: bindingdb
      - relation_type: prov:wasDerivedFrom
        source: biogrid
      - relation_type: prov:wasDerivedFrom
        source: cl
      - relation_type: prov:wasDerivedFrom
        source: chebi
      - relation_type: prov:wasDerivedFrom
        source: clinvar
      - relation_type: prov:wasDerivedFrom
        source: ctd
      - relation_type: prov:wasDerivedFrom
        source: dbsnp
      - relation_type: prov:wasDerivedFrom
        source: ddinter
      - relation_type: prov:wasDerivedFrom
        source: doid
      - relation_type: prov:wasDerivedFrom
        source: diseases
      - relation_type: prov:wasDerivedFrom
        source: disgenet
      - relation_type: prov:wasDerivedFrom
        source: drugbank
      - relation_type: prov:wasDerivedFrom
        source: drugcentral
      - relation_type: prov:wasDerivedFrom
        source: efo
      - relation_type: prov:wasDerivedFrom
        source: fideo
      - relation_type: prov:wasDerivedFrom
        source: foodon
      - relation_type: prov:wasDerivedFrom
        source: gencc
      - relation_type: prov:wasDerivedFrom
        source: go
      - relation_type: prov:wasDerivedFrom
        source: gwascatalog
      - relation_type: prov:wasDerivedFrom
        source: hetionet
      - relation_type: prov:wasDerivedFrom
        source: hgnc
      - relation_type: prov:wasDerivedFrom
        source: hippie
      - relation_type: prov:wasDerivedFrom
        source: hmdb
      - relation_type: prov:wasDerivedFrom
        source: hp
      - relation_type: prov:wasDerivedFrom
        source: iid
      - relation_type: prov:wasDerivedFrom
        source: iptmnet
      - relation_type: prov:wasDerivedFrom
        source: markerdb
      - relation_type: prov:wasDerivedFrom
        source: med-rt
      - relation_type: prov:wasDerivedFrom
        source: mirbase
      - relation_type: prov:wasDerivedFrom
        source: mondo
      - relation_type: prov:wasDerivedFrom
        source: ncbigene
      - relation_type: prov:wasDerivedFrom
        source: ndfrt
      - relation_type: prov:wasDerivedFrom
        source: omim
      - relation_type: prov:wasDerivedFrom
        source: pathwaycommons
      - relation_type: prov:wasDerivedFrom
        source: pharmgkb
      - relation_type: prov:wasDerivedFrom
        source: ptmd
      - relation_type: prov:wasDerivedFrom
        source: pubchem
      - relation_type: prov:wasDerivedFrom
        source: qptm
      - relation_type: prov:wasDerivedFrom
        source: reactome
      - relation_type: prov:wasDerivedFrom
        source: refseq
      - relation_type: prov:wasDerivedFrom
        source: rnadisease
      - relation_type: prov:wasDerivedFrom
        source: rnainter
      - relation_type: prov:wasDerivedFrom
        source: sider
      - relation_type: prov:wasDerivedFrom
        source: smpdb
      - relation_type: prov:wasDerivedFrom
        source: ttd
      - relation_type: prov:wasDerivedFrom
        source: uberon
      - relation_type: prov:wasDerivedFrom
        source: uniprot
      - relation_type: prov:wasDerivedFrom
        source: wikipathways
  - category: GraphProduct
    compression: zip
    description: PharMeBINet V3 GraphML release (Zenodo version published July 9, 2026; files dated 2026-07-06).
    format: mixed
    id: pharmebinet.graphml
    latest_version: v3
    name: PharMeBINet GraphML Release
    original_source:
      - relation_type: prov:hadPrimarySource
        source: pharmebinet
    product_file_size: 4084011877
    product_url: https://zenodo.org/api/records/21276722/files/PharMeBiNet_graphml_26_07_06.zip/content
    secondary_source:
      - relation_type: prov:wasDerivedFrom
        source: adrecs
      - relation_type: prov:wasDerivedFrom
        source: aelous
      - relation_type: prov:wasDerivedFrom
        source: atc
      - relation_type: prov:wasDerivedFrom
        source: bindingdb
      - relation_type: prov:wasDerivedFrom
        source: biogrid
      - relation_type: prov:wasDerivedFrom
        source: cl
      - relation_type: prov:wasDerivedFrom
        source: chebi
      - relation_type: prov:wasDerivedFrom
        source: clinvar
      - relation_type: prov:wasDerivedFrom
        source: ctd
      - relation_type: prov:wasDerivedFrom
        source: dbsnp
      - relation_type: prov:wasDerivedFrom
        source: ddinter
      - relation_type: prov:wasDerivedFrom
        source: doid
      - relation_type: prov:wasDerivedFrom
        source: diseases
      - relation_type: prov:wasDerivedFrom
        source: disgenet
      - relation_type: prov:wasDerivedFrom
        source: drugbank
      - relation_type: prov:wasDerivedFrom
        source: drugcentral
      - relation_type: prov:wasDerivedFrom
        source: efo
      - relation_type: prov:wasDerivedFrom
        source: fideo
      - relation_type: prov:wasDerivedFrom
        source: foodon
      - relation_type: prov:wasDerivedFrom
        source: gencc
      - relation_type: prov:wasDerivedFrom
        source: go
      - relation_type: prov:wasDerivedFrom
        source: gwascatalog
      - relation_type: prov:wasDerivedFrom
        source: hetionet
      - relation_type: prov:wasDerivedFrom
        source: hgnc
      - relation_type: prov:wasDerivedFrom
        source: hippie
      - relation_type: prov:wasDerivedFrom
        source: hmdb
      - relation_type: prov:wasDerivedFrom
        source: hp
      - relation_type: prov:wasDerivedFrom
        source: iid
      - relation_type: prov:wasDerivedFrom
        source: iptmnet
      - relation_type: prov:wasDerivedFrom
        source: markerdb
      - relation_type: prov:wasDerivedFrom
        source: med-rt
      - relation_type: prov:wasDerivedFrom
        source: mirbase
      - relation_type: prov:wasDerivedFrom
        source: mondo
      - relation_type: prov:wasDerivedFrom
        source: ncbigene
      - relation_type: prov:wasDerivedFrom
        source: ndfrt
      - relation_type: prov:wasDerivedFrom
        source: omim
      - relation_type: prov:wasDerivedFrom
        source: pathwaycommons
      - relation_type: prov:wasDerivedFrom
        source: pharmgkb
      - relation_type: prov:wasDerivedFrom
        source: ptmd
      - relation_type: prov:wasDerivedFrom
        source: pubchem
      - relation_type: prov:wasDerivedFrom
        source: qptm
      - relation_type: prov:wasDerivedFrom
        source: reactome
      - relation_type: prov:wasDerivedFrom
        source: refseq
      - relation_type: prov:wasDerivedFrom
        source: rnadisease
      - relation_type: prov:wasDerivedFrom
        source: rnainter
      - relation_type: prov:wasDerivedFrom
        source: sider
      - relation_type: prov:wasDerivedFrom
        source: smpdb
      - relation_type: prov:wasDerivedFrom
        source: ttd
      - relation_type: prov:wasDerivedFrom
        source: uberon
      - relation_type: prov:wasDerivedFrom
        source: uniprot
      - relation_type: prov:wasDerivedFrom
        source: wikipathways
  - category: GraphProduct
    compression: zip
    description: PharMeBINet V3 Neo4j database release (Zenodo version published July 9, 2026; files dated 2026-07-06).
    format: neo4j
    id: pharmebinet.neo4j
    latest_version: v3
    name: PharMeBINet Neo4j Database
    original_source:
      - relation_type: prov:hadPrimarySource
        source: pharmebinet
    product_file_size: 8316655668
    product_url: https://zenodo.org/api/records/21276722/files/PharMeBINet_26_07_06.zip/content
    secondary_source:
      - relation_type: prov:wasDerivedFrom
        source: adrecs
      - relation_type: prov:wasDerivedFrom
        source: aelous
      - relation_type: prov:wasDerivedFrom
        source: atc
      - relation_type: prov:wasDerivedFrom
        source: bindingdb
      - relation_type: prov:wasDerivedFrom
        source: biogrid
      - relation_type: prov:wasDerivedFrom
        source: cl
      - relation_type: prov:wasDerivedFrom
        source: chebi
      - relation_type: prov:wasDerivedFrom
        source: clinvar
      - relation_type: prov:wasDerivedFrom
        source: ctd
      - relation_type: prov:wasDerivedFrom
        source: dbsnp
      - relation_type: prov:wasDerivedFrom
        source: ddinter
      - relation_type: prov:wasDerivedFrom
        source: doid
      - relation_type: prov:wasDerivedFrom
        source: diseases
      - relation_type: prov:wasDerivedFrom
        source: disgenet
      - relation_type: prov:wasDerivedFrom
        source: drugbank
      - relation_type: prov:wasDerivedFrom
        source: drugcentral
      - relation_type: prov:wasDerivedFrom
        source: efo
      - relation_type: prov:wasDerivedFrom
        source: fideo
      - relation_type: prov:wasDerivedFrom
        source: foodon
      - relation_type: prov:wasDerivedFrom
        source: gencc
      - relation_type: prov:wasDerivedFrom
        source: go
      - relation_type: prov:wasDerivedFrom
        source: gwascatalog
      - relation_type: prov:wasDerivedFrom
        source: hetionet
      - relation_type: prov:wasDerivedFrom
        source: hgnc
      - relation_type: prov:wasDerivedFrom
        source: hippie
      - relation_type: prov:wasDerivedFrom
        source: hmdb
      - relation_type: prov:wasDerivedFrom
        source: hp
      - relation_type: prov:wasDerivedFrom
        source: iid
      - relation_type: prov:wasDerivedFrom
        source: iptmnet
      - relation_type: prov:wasDerivedFrom
        source: markerdb
      - relation_type: prov:wasDerivedFrom
        source: med-rt
      - relation_type: prov:wasDerivedFrom
        source: mirbase
      - relation_type: prov:wasDerivedFrom
        source: mondo
      - relation_type: prov:wasDerivedFrom
        source: ncbigene
      - relation_type: prov:wasDerivedFrom
        source: ndfrt
      - relation_type: prov:wasDerivedFrom
        source: omim
      - relation_type: prov:wasDerivedFrom
        source: pathwaycommons
      - relation_type: prov:wasDerivedFrom
        source: pharmgkb
      - relation_type: prov:wasDerivedFrom
        source: ptmd
      - relation_type: prov:wasDerivedFrom
        source: pubchem
      - relation_type: prov:wasDerivedFrom
        source: qptm
      - relation_type: prov:wasDerivedFrom
        source: reactome
      - relation_type: prov:wasDerivedFrom
        source: refseq
      - relation_type: prov:wasDerivedFrom
        source: rnadisease
      - relation_type: prov:wasDerivedFrom
        source: rnainter
      - relation_type: prov:wasDerivedFrom
        source: sider
      - relation_type: prov:wasDerivedFrom
        source: smpdb
      - relation_type: prov:wasDerivedFrom
        source: ttd
      - relation_type: prov:wasDerivedFrom
        source: uberon
      - relation_type: prov:wasDerivedFrom
        source: uniprot
      - relation_type: prov:wasDerivedFrom
        source: wikipathways
  - category: GraphProduct
    compression: zip
    description: PharMeBINet V3 Neo4j dump release (Zenodo version published July 9, 2026; files dated 2026-07-06).
    dump_format: neo4j
    format: neo4j
    id: pharmebinet.neo4j.dump
    latest_version: v3
    name: PharMeBINet Neo4j Dump
    original_source:
      - relation_type: prov:hadPrimarySource
        source: pharmebinet
    product_file_size: 8039662464
    product_url: https://zenodo.org/api/records/21276722/files/PharMeBINet_dump_26_07_06.zip/content
    secondary_source:
      - relation_type: prov:wasDerivedFrom
        source: adrecs
      - relation_type: prov:wasDerivedFrom
        source: aelous
      - relation_type: prov:wasDerivedFrom
        source: atc
      - relation_type: prov:wasDerivedFrom
        source: bindingdb
      - relation_type: prov:wasDerivedFrom
        source: biogrid
      - relation_type: prov:wasDerivedFrom
        source: cl
      - relation_type: prov:wasDerivedFrom
        source: chebi
      - relation_type: prov:wasDerivedFrom
        source: clinvar
      - relation_type: prov:wasDerivedFrom
        source: ctd
      - relation_type: prov:wasDerivedFrom
        source: dbsnp
      - relation_type: prov:wasDerivedFrom
        source: ddinter
      - relation_type: prov:wasDerivedFrom
        source: doid
      - relation_type: prov:wasDerivedFrom
        source: diseases
      - relation_type: prov:wasDerivedFrom
        source: disgenet
      - relation_type: prov:wasDerivedFrom
        source: drugbank
      - relation_type: prov:wasDerivedFrom
        source: drugcentral
      - relation_type: prov:wasDerivedFrom
        source: efo
      - relation_type: prov:wasDerivedFrom
        source: fideo
      - relation_type: prov:wasDerivedFrom
        source: foodon
      - relation_type: prov:wasDerivedFrom
        source: gencc
      - relation_type: prov:wasDerivedFrom
        source: go
      - relation_type: prov:wasDerivedFrom
        source: gwascatalog
      - relation_type: prov:wasDerivedFrom
        source: hetionet
      - relation_type: prov:wasDerivedFrom
        source: hgnc
      - relation_type: prov:wasDerivedFrom
        source: hippie
      - relation_type: prov:wasDerivedFrom
        source: hmdb
      - relation_type: prov:wasDerivedFrom
        source: hp
      - relation_type: prov:wasDerivedFrom
        source: iid
      - relation_type: prov:wasDerivedFrom
        source: iptmnet
      - relation_type: prov:wasDerivedFrom
        source: markerdb
      - relation_type: prov:wasDerivedFrom
        source: med-rt
      - relation_type: prov:wasDerivedFrom
        source: mirbase
      - relation_type: prov:wasDerivedFrom
        source: mondo
      - relation_type: prov:wasDerivedFrom
        source: ncbigene
      - relation_type: prov:wasDerivedFrom
        source: ndfrt
      - relation_type: prov:wasDerivedFrom
        source: omim
      - relation_type: prov:wasDerivedFrom
        source: pathwaycommons
      - relation_type: prov:wasDerivedFrom
        source: pharmgkb
      - relation_type: prov:wasDerivedFrom
        source: ptmd
      - relation_type: prov:wasDerivedFrom
        source: pubchem
      - relation_type: prov:wasDerivedFrom
        source: qptm
      - relation_type: prov:wasDerivedFrom
        source: reactome
      - relation_type: prov:wasDerivedFrom
        source: refseq
      - relation_type: prov:wasDerivedFrom
        source: rnadisease
      - relation_type: prov:wasDerivedFrom
        source: rnainter
      - relation_type: prov:wasDerivedFrom
        source: sider
      - relation_type: prov:wasDerivedFrom
        source: smpdb
      - relation_type: prov:wasDerivedFrom
        source: ttd
      - relation_type: prov:wasDerivedFrom
        source: uberon
      - relation_type: prov:wasDerivedFrom
        source: uniprot
      - relation_type: prov:wasDerivedFrom
        source: wikipathways
  - category: ProgrammingInterface
    description: TRAPI endpoint for the Service Provider team, served by BioThings Explorer, querying the BioThings and other APIs registered to the team in SmartAPI.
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
publications:
  - authors:
      - Xiong G
      - Yang Z
      - Yi J
      - Wang N
      - Wang L
      - Zhu H
      - Wu C
      - Lu A
      - Chen X
      - Liu S
      - Hou T
      - Cao D
    doi: 10.1093/nar/gkab880
    id: https://www.ncbi.nlm.nih.gov/pubmed/34634800
    journal: Nucleic Acids Res
    preferred: true
    title: 'DDInter: an online drug-drug interaction database towards improving clinical decision-making and patient safety'
    year: '2022'
synonyms:
  - DDInter
taxon:
  - NCBITaxon:9606
---

# DDInter

## Overview

DDInter is an open-access database dedicated to drug-drug interactions (DDIs), providing comprehensive annotations and clinical guidance for managing potential adverse interactions between medications. Drug-drug interactions represent a significant patient safety concern, particularly in polypharmacy scenarios common in elderly patients and those with multiple comorbidities.
