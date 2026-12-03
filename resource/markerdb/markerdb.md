---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: https://markerdb.ca/contact
  label: Wishart Lab, University of Alberta
creation_date: '2026-05-29T00:00:00Z'
description: MarkerDB 2.0 is a freely available molecular biomarker database from the
  Wishart Lab (University of Alberta) that consolidates known clinical and selected
  pre-clinical biomarkers. It covers five biomarker types (condition-specific, protein,
  chemical, karyotype, and genetic) and six categories (diagnostic, risk, prognostic,
  safety, monitoring, and response). Records include associated conditions, reference
  concentrations, sensitivity, specificity, and ROC data, sequences, structures, and
  literature references.
domains:
- biomedical
- clinical
homepage_url: https://markerdb.ca/
id: markerdb
last_modified_date: '2026-12-03T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/licenses/by-nc/4.0/
  label: CC-BY-NC-4.0
name: MarkerDB
products:
- category: Product
  description: MarkerDB website for searching and browsing biomarker records.
  format: http
  id: markerdb.web
  name: MarkerDB Web Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: markerdb
  product_url: https://markerdb.ca/
- category: ProgrammingInterface
  description: MarkerDB API documentation and endpoint examples for condition, chemical,
    genetic, protein, and karyotype biomarker records. Requests require an API key,
    which is issued on request.
  format: http
  id: markerdb.api
  name: MarkerDB API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: markerdb
  product_url: https://markerdb.ca/markerdb_api
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: dbsnp
  - relation_type: prov:wasInformedBy
    source: gwascatalog
  - relation_type: prov:wasInformedBy
    source: hmdb
  - relation_type: prov:wasInformedBy
    source: omim
  - relation_type: prov:wasInformedBy
    source: pubchem
  - relation_type: prov:wasInformedBy
    source: uniprot
- category: DocumentationProduct
  description: MarkerDB downloads page listing public TSV and XML exports for biomarker
    classes and categories.
  format: http
  id: markerdb.downloads
  name: MarkerDB Downloads Page
  original_source:
  - relation_type: prov:hadPrimarySource
    source: markerdb
  product_url: https://markerdb.ca/downloads
- category: Product
  description: TSV export of MarkerDB protein biomarkers with associated conditions
    and concentration data.
  format: tsv
  id: markerdb.proteins.tsv
  name: MarkerDB Protein Biomarkers TSV
  original_source:
  - relation_type: prov:hadPrimarySource
    source: markerdb
  product_file_size: 446849
  product_url: https://markerdb.ca/pages/download_all_proteins?format=tsv
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: uniprot
  warnings: []
- category: Product
  description: TSV export of MarkerDB chemical biomarkers with associated conditions
    and concentration data.
  format: tsv
  id: markerdb.chemicals.tsv
  name: MarkerDB Chemical Biomarkers TSV
  original_source:
  - relation_type: prov:hadPrimarySource
    source: markerdb
  product_file_size: 1880423
  product_url: https://markerdb.ca/pages/download_all_chemicals?format=tsv
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: hmdb
  - relation_type: prov:wasInformedBy
    source: pubchem
  warnings: []
- category: Product
  description: TSV export of MarkerDB genetic biomarkers with associated conditions.
  format: tsv
  id: markerdb.sequence_variants.tsv
  name: MarkerDB Genetic Biomarkers TSV
  original_source:
  - relation_type: prov:hadPrimarySource
    source: markerdb
  product_file_size: 5293627
  product_url: https://markerdb.ca/pages/download_all_sequence_variants?format=tsv
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: dbsnp
  - relation_type: prov:wasInformedBy
    source: gwascatalog
  - relation_type: prov:wasInformedBy
    source: omim
  - relation_type: prov:wasInformedBy
    source: ncbigene
  - relation_type: prov:wasInformedBy
    source: gwas-rocs
  warnings: []
- category: Product
  description: TSV export of MarkerDB karyotype biomarkers with associated conditions.
  format: tsv
  id: markerdb.karyotypes.tsv
  name: MarkerDB Karyotype Biomarkers TSV
  original_source:
  - relation_type: prov:hadPrimarySource
    source: markerdb
  product_file_size: 26033
  product_url: https://markerdb.ca/pages/download_all_karyotypes?format=tsv
  warnings: []
- category: Product
  description: XML export of MarkerDB protein biomarkers with associated conditions and concentration data.
  format: xml
  id: markerdb.proteins.xml
  name: MarkerDB Protein Biomarkers XML
  original_source:
  - relation_type: prov:hadPrimarySource
    source: markerdb
  product_file_size: 363107
  product_url: https://markerdb.ca/pages/download_all_proteins?format=xml
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: uniprot
- category: Product
  description: XML export of MarkerDB chemical biomarkers with associated conditions and concentration data.
  format: xml
  id: markerdb.chemicals.xml
  name: MarkerDB Chemical Biomarkers XML
  original_source:
  - relation_type: prov:hadPrimarySource
    source: markerdb
  product_file_size: 2073332
  product_url: https://markerdb.ca/pages/download_all_chemicals?format=xml
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: hmdb
  - relation_type: prov:wasInformedBy
    source: pubchem
- category: Product
  description: XML export of MarkerDB genetic biomarkers with associated conditions.
  format: xml
  id: markerdb.sequence_variants.xml
  name: MarkerDB Genetic Biomarkers XML
  original_source:
  - relation_type: prov:hadPrimarySource
    source: markerdb
  product_file_size: 14065846
  product_url: https://markerdb.ca/pages/download_all_sequence_variants?format=xml
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: dbsnp
  - relation_type: prov:wasInformedBy
    source: gwascatalog
  - relation_type: prov:wasInformedBy
    source: omim
  - relation_type: prov:wasInformedBy
    source: ncbigene
  - relation_type: prov:wasInformedBy
    source: gwas-rocs
- category: Product
  description: XML export of MarkerDB karyotype biomarkers with associated conditions.
  format: xml
  id: markerdb.karyotypes.xml
  name: MarkerDB Karyotype Biomarkers XML
  original_source:
  - relation_type: prov:hadPrimarySource
    source: markerdb
  product_file_size: 94836
  product_url: https://markerdb.ca/pages/download_all_karyotypes?format=xml
- category: Product
  description: TSV export of MarkerDB chemical biomarkers in the diagnostic category. An XML version is available with format=xml.
  format: tsv
  id: markerdb.diagnostic_chemicals.tsv
  name: MarkerDB Diagnostic Chemical Biomarkers TSV
  original_source:
  - relation_type: prov:hadPrimarySource
    source: markerdb
  product_file_size: 1720947
  product_url: https://markerdb.ca/pages/download_all_diagnostic_chemicals?format=tsv
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: hmdb
  - relation_type: prov:wasInformedBy
    source: pubchem
- category: Product
  description: TSV export of MarkerDB protein biomarkers in the diagnostic category. An XML version is available with format=xml.
  format: tsv
  id: markerdb.diagnostic_proteins.tsv
  name: MarkerDB Diagnostic Protein Biomarkers TSV
  original_source:
  - relation_type: prov:hadPrimarySource
    source: markerdb
  product_file_size: 452526
  product_url: https://markerdb.ca/pages/download_all_diagnostic_proteins?format=tsv
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: uniprot
- category: Product
  description: TSV export of MarkerDB karyotype biomarkers in the diagnostic category. An XML version is available with format=xml.
  format: tsv
  id: markerdb.diagnostic_karyotypes.tsv
  name: MarkerDB Diagnostic Karyotype Biomarkers TSV
  original_source:
  - relation_type: prov:hadPrimarySource
    source: markerdb
  product_file_size: 28678
  product_url: https://markerdb.ca/pages/download_all_diagnostic_karyotypes?format=tsv
- category: Product
  description: TSV export of MarkerDB genetic biomarkers in the risk category. An XML version is available with format=xml.
  format: tsv
  id: markerdb.risk_genetics.tsv
  name: MarkerDB Risk Genetic Biomarkers TSV
  original_source:
  - relation_type: prov:hadPrimarySource
    source: markerdb
  product_file_size: 1114132
  product_url: https://markerdb.ca/pages/download_all_risk_genetics?format=tsv
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: dbsnp
  - relation_type: prov:wasInformedBy
    source: gwascatalog
  - relation_type: prov:wasInformedBy
    source: gwas-rocs
- category: Product
  description: TSV export of MarkerDB chemical biomarkers of exposure. An XML version is available with format=xml.
  format: tsv
  id: markerdb.exposure_chemicals.tsv
  name: MarkerDB Exposure Chemical Biomarkers TSV
  original_source:
  - relation_type: prov:hadPrimarySource
    source: markerdb
  product_file_size: 89172
  product_url: https://markerdb.ca/pages/download_all_exposure_chemicals?format=tsv
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: hmdb
  - relation_type: prov:wasInformedBy
    source: pubchem
- category: GraphProduct
  compression: zip
  description: PharMeBINet V3 JSON release (Zenodo version published July 9, 2026;
    files dated 2026-07-06).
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
  description: PharMeBINet V3 TSV release (Zenodo version published July 9, 2026;
    files dated 2026-07-06).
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
  description: PharMeBINet V3 GraphML release (Zenodo version published July 9, 2026;
    files dated 2026-07-06).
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
  description: PharMeBINet V3 Neo4j database release (Zenodo version published July
    9, 2026; files dated 2026-07-06).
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
  description: PharMeBINet V3 Neo4j dump release (Zenodo version published July 9,
    2026; files dated 2026-07-06).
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
publications:
- authors:
  - Hayley Jackson
  - Eponine Oler
  - Claudia Torres-Calzada
  - Ray Kruger
  - Amandeep Singh Hira
  - Yamilé López-Hernández
  - Devanshi Pandit
  - Jiaxuan Wang
  - Kellie Yang
  - Omolola Fatokun
  - Mark Berjanskii
  - Scott MacKay
  - Tanvir Sajed
  - Scott Han
  - Robyn Woudstra
  - Gina Sykes
  - Jenna Poelzer
  - Aadhavya Sivakumaran
  - Vasuk Gautam
  - Gane Wong
  - David S. Wishart
  doi: 10.1093/nar/gkae1056
  id: doi:10.1093/nar/gkae1056
  journal: Nucleic Acids Research
  preferred: true
  title: 'MarkerDB 2.0: a comprehensive molecular biomarker database for 2025'
  year: '2025'
- authors:
  - David S. Wishart
  - Brendan Bartok
  - Eponine Oler
  - Kevin Y. H. Liang
  - Zachary Budinski
  - Mark Berjanskii
  - AnChi Guo
  - Xuan Cao
  - Michael Wilson
  doi: 10.1093/nar/gkaa1067
  id: doi:10.1093/nar/gkaa1067
  journal: Nucleic Acids Research
  title: 'MarkerDB: an online database of molecular biomarkers'
  year: '2021'
rrid: SCR_026817
semantic_farm_prefixes:
- markerdb
---
# MarkerDB

MarkerDB is a freely available database of molecular biomarkers from the Wishart Lab
at the University of Alberta. Version 2.0 (2025) consolidates clinical and selected
pre-clinical biomarkers of five types (condition-specific, protein, chemical,
karyotype, and genetic) across diagnostic, risk, prognostic, safety, monitoring, and
response categories. Records are curated mainly from peer-reviewed literature and
test-provider websites, and link out to UniProt, HMDB, PubChem, dbSNP, NCBI Gene,
OMIM, the GWAS Catalog, and GWAS-ROCS.

## Downloads

Full exports for each biomarker type, and exports for the diagnostic, risk, and
exposure categories, are available as TSV and XML from the downloads page. All
datasets were listed as released on 2024-09-12 when checked on 2026-11-30. The
downloads page lists file sizes in KB, but the files are roughly 1000 times larger
than shown.

Data are licensed under CC BY-NC 4.0.