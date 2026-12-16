---
activity_status: active
category: DataSource
collection:
  - omop
contacts:
  - category: Organization
    contact_details:
      - contact_type: url
        value: https://www.who.int/
      - contact_type: email
        value: classifications@who.int
    id: who
    label: World Health Organization
  - category: Organization
    contact_details:
      - contact_type: url
        value: https://www.who.int/standards/classifications
    id: who
    label: WHO Family of International Classifications
creation_date: '2025-11-10T00:00:00Z'
description: The International Classification of Diseases, 10th Revision (ICD-10) is a standardized system for classifying diseases, injuries, and causes of death maintained by the World Health Organization (WHO). Originating in the 19th century with over 150 years of continuous development, ICD-10 came into effect on January 1, 1993, following adoption by the World Health Assembly in May 1990. ICD-10 provides a comprehensive hierarchical classification system with alphanumeric codes that allow systematic recording, analysis, interpretation, and comparison of mortality and morbidity data collected across countries and time periods. The system is used globally for health recording and statistics, including cause of death certification, morbidity coding in primary through tertiary care, resource allocation, reimbursement systems, quality and safety assessment, and epidemiological research. ICD-10 serves as the foundation for diagnostic-related grouping (DRG), cancer registries, and clinical trials that require standardized disease classification. The classification has been translated into dozens of languages and adapted by many countries for national use, with variants like ICD-10-CM (Clinical Modification) used in the United States and ICD-10-CA used in Canada. While ICD-11 officially came into effect in January 2022, ICD-10 remains widely used during the transition period as countries implement the newer revision. ICD-10 continues to be maintained with periodic updates and
  serves as the basis for various mapping projects to other terminology systems including SNOMED CT, MedDRA, and LOINC.
domains:
  - clinical
  - clinical coding
homepage_url: https://icd.who.int/browse10
id: icd10
infores_id: icd10
last_modified_date: '2026-12-08T00:00:00Z'
layout: resource_detail
name: ICD-10
products:
  - category: GraphicalInterface
    description: Web-based browser for exploring the ICD-10 classification hierarchy and codes
    format: http
    id: icd10.browser
    name: ICD-10 Browser
    original_source:
      - relation_type: prov:hadPrimarySource
        source: icd10
    product_url: https://icd.who.int/browse10
  - category: Product
    description: Official ICD-10 classification files and documentation available for download
    format: txt
    id: icd10.downloads
    name: ICD-10 Downloads
    original_source:
      - relation_type: prov:hadPrimarySource
        source: icd10
    product_url: https://www.who.int/standards/classifications/classification-of-diseases
  - category: DocumentationProduct
    description: Training materials and courses for learning ICD-10 coding and classification
    format: http
    id: icd10.training
    name: ICD-10 Training
    original_source:
      - relation_type: prov:hadPrimarySource
        source: icd10
    product_url: https://icd.who.int/training/icd10training/
    warnings:
      - File was not able to be retrieved when checked on 2025-12-07_ Error connecting to URL_ HTTPSConnectionPool(host='icd.who.int', port=443)_ Max retries exceeded with url_ /training/icd10training/ (Caused by SSLError(SSLCertVerificationError(1, '[SSL_ CERTIFICATE_VERIFY_FAILED] certificate verify failed_ unable to get local issuer certificate (_ssl.c_1000)')))
      - File was not able to be retrieved when checked on 2025-12-05_ Error connecting to URL_ HTTPSConnectionPool(host='icd.who.int', port=443)_ Max retries exceeded with url_ /training/icd10training/ (Caused by SSLError(SSLCertVerificationError(1, '[SSL_ CERTIFICATE_VERIFY_FAILED] certificate verify failed_ unable to get local issuer certificate (_ssl.c_1017)')))
  - category: MappingProduct
    compression: zip
    description: The biannual release of the SNOMED CT to ICD-10-CM Map, which maps SNOMED CT concepts to ICD-10-CM codes.
    format: tsv
    id: snomedct.icd10cm.map
    name: SNOMED CT to ICD-10-CM Map
    original_source:
      - relation_type: prov:hadPrimarySource
        source: snomedct
      - relation_type: prov:hadPrimarySource
        source: icd10
    product_url: https://download.nlm.nih.gov/mlb/utsauth/ICD10CM/SNOMED_CT_to_ICD-10-CM_Resources_20250301.zip
  - category: MappingProduct
    description: Concept mappings between different terminology systems
    format: csv
    id: athena.mappings
    name: Athena Concept Mappings
    original_source:
      - relation_type: prov:hadPrimarySource
        source: athena
      - relation_type: prov:hadPrimarySource
        source: cdiscvocab
      - relation_type: prov:hadPrimarySource
        source: ciel
      - relation_type: prov:hadPrimarySource
        source: icd10
      - relation_type: prov:hadPrimarySource
        source: icd10cm
      - relation_type: prov:hadPrimarySource
        source: loinc
      - relation_type: prov:hadPrimarySource
        source: mesh
      - relation_type: prov:hadPrimarySource
        source: snomedct
    product_url: https://athena.ohdsi.org/search-terms/start
    warnings:
      - Athena mapping exports are accessed through the authenticated Athena web application; stable direct public file URLs are not exposed.
  - category: GraphProduct
    description: Turnkey neo4j distributions that deploy fully-indexed, standalone UBKG instances as neo4j graph databases, running in a Docker container. Requires UMLS API key to access.
    dump_format: neo4j
    format: neo4j
    id: ubkg.neo4j
    name: UBKG Neo4j Docker Distribution
    original_source:
      - relation_type: prov:hadPrimarySource
        source: 4dn
      - relation_type: prov:hadPrimarySource
        source: biomarker
      - relation_type: prov:hadPrimarySource
        source: chebi
      - relation_type: prov:hadPrimarySource
        source: cl
      - relation_type: prov:hadPrimarySource
        source: clingen
      - relation_type: prov:hadPrimarySource
        source: clinvar
      - relation_type: prov:hadPrimarySource
        source: cmap
      - relation_type: prov:hadPrimarySource
        source: dct
      - relation_type: prov:hadPrimarySource
        source: disgenet
      - relation_type: prov:hadPrimarySource
        source: doid
      - relation_type: prov:hadPrimarySource
        source: edam
      - relation_type: prov:hadPrimarySource
        source: efo
      - relation_type: prov:hadPrimarySource
        source: erccrbp
      - relation_type: prov:hadPrimarySource
        source: erccreg
      - relation_type: prov:hadPrimarySource
        source: faldo
      - relation_type: prov:hadPrimarySource
        source: gencode
      - relation_type: prov:hadPrimarySource
        source: glycocoo
      - relation_type: prov:hadPrimarySource
        source: glycordf
      - relation_type: prov:hadPrimarySource
        source: gtex
      - relation_type: prov:hadPrimarySource
        source: hgnc
      - relation_type: prov:hadPrimarySource
        source: hp
      - relation_type: prov:hadPrimarySource
        source: hra
      - relation_type: prov:hadPrimarySource
        source: hsapdv
      - relation_type: prov:hadPrimarySource
        source: hubmap
      - relation_type: prov:hadPrimarySource
        source: icd10
      - relation_type: prov:hadPrimarySource
        source: kidsfirst
      - relation_type: prov:hadPrimarySource
        source: lincs
      - relation_type: prov:hadPrimarySource
        source: loinc
      - relation_type: prov:hadPrimarySource
        source: mi
      - relation_type: prov:hadPrimarySource
        source: mondo
      - relation_type: prov:hadPrimarySource
        source: motrpac
      - relation_type: prov:hadPrimarySource
        source: mp
      - relation_type: prov:hadPrimarySource
        source: msigdb
      - relation_type: prov:hadPrimarySource
        source: mw
      - relation_type: prov:hadPrimarySource
        source: npo
      - relation_type: prov:hadPrimarySource
        source: obi
      - relation_type: prov:hadPrimarySource
        source: obib
      - relation_type: prov:hadPrimarySource
        source: opentargets
      - relation_type: prov:hadPrimarySource
        source: ordo
      - relation_type: prov:hadPrimarySource
        source: pato
      - relation_type: prov:hadPrimarySource
        source: pgo
      - relation_type: prov:hadPrimarySource
        source: reactome
      - relation_type: prov:hadPrimarySource
        source: sbo
      - relation_type: prov:hadPrimarySource
        source: sckan
      - relation_type: prov:hadPrimarySource
        source: sennet
      - relation_type: prov:hadPrimarySource
        source: snomedct
      - relation_type: prov:hadPrimarySource
        source: stellar
      - relation_type: prov:hadPrimarySource
        source: string
      - relation_type: prov:hadPrimarySource
        source: uberon
      - relation_type: prov:hadPrimarySource
        source: ubkg
      - relation_type: prov:hadPrimarySource
        source: uniprot
      - relation_type: prov:hadPrimarySource
        source: uo
      - relation_type: prov:hadPrimarySource
        source: wikipathways
    product_url: https://ubkg-downloads.xconsortia.org/
  - category: GraphProduct
    description: Ontology CSV files that can be imported into a neo4j instance to create a UBKG database. Requires UMLS API key to access.
    format: csv
    id: ubkg.csv
    name: UBKG Ontology CSV Files
    original_source:
      - relation_type: prov:hadPrimarySource
        source: 4dn
      - relation_type: prov:hadPrimarySource
        source: biomarker
      - relation_type: prov:hadPrimarySource
        source: chebi
      - relation_type: prov:hadPrimarySource
        source: cl
      - relation_type: prov:hadPrimarySource
        source: clingen
      - relation_type: prov:hadPrimarySource
        source: clinvar
      - relation_type: prov:hadPrimarySource
        source: cmap
      - relation_type: prov:hadPrimarySource
        source: dct
      - relation_type: prov:hadPrimarySource
        source: disgenet
      - relation_type: prov:hadPrimarySource
        source: doid
      - relation_type: prov:hadPrimarySource
        source: edam
      - relation_type: prov:hadPrimarySource
        source: efo
      - relation_type: prov:hadPrimarySource
        source: erccrbp
      - relation_type: prov:hadPrimarySource
        source: erccreg
      - relation_type: prov:hadPrimarySource
        source: faldo
      - relation_type: prov:hadPrimarySource
        source: gencode
      - relation_type: prov:hadPrimarySource
        source: glycocoo
      - relation_type: prov:hadPrimarySource
        source: glycordf
      - relation_type: prov:hadPrimarySource
        source: gtex
      - relation_type: prov:hadPrimarySource
        source: hgnc
      - relation_type: prov:hadPrimarySource
        source: hp
      - relation_type: prov:hadPrimarySource
        source: hra
      - relation_type: prov:hadPrimarySource
        source: hsapdv
      - relation_type: prov:hadPrimarySource
        source: hubmap
      - relation_type: prov:hadPrimarySource
        source: icd10
      - relation_type: prov:hadPrimarySource
        source: kidsfirst
      - relation_type: prov:hadPrimarySource
        source: lincs
      - relation_type: prov:hadPrimarySource
        source: loinc
      - relation_type: prov:hadPrimarySource
        source: mi
      - relation_type: prov:hadPrimarySource
        source: mondo
      - relation_type: prov:hadPrimarySource
        source: motrpac
      - relation_type: prov:hadPrimarySource
        source: mp
      - relation_type: prov:hadPrimarySource
        source: msigdb
      - relation_type: prov:hadPrimarySource
        source: mw
      - relation_type: prov:hadPrimarySource
        source: npo
      - relation_type: prov:hadPrimarySource
        source: obi
      - relation_type: prov:hadPrimarySource
        source: obib
      - relation_type: prov:hadPrimarySource
        source: opentargets
      - relation_type: prov:hadPrimarySource
        source: ordo
      - relation_type: prov:hadPrimarySource
        source: pato
      - relation_type: prov:hadPrimarySource
        source: pgo
      - relation_type: prov:hadPrimarySource
        source: reactome
      - relation_type: prov:hadPrimarySource
        source: sbo
      - relation_type: prov:hadPrimarySource
        source: sckan
      - relation_type: prov:hadPrimarySource
        source: sennet
      - relation_type: prov:hadPrimarySource
        source: snomedct
      - relation_type: prov:hadPrimarySource
        source: stellar
      - relation_type: prov:hadPrimarySource
        source: string
      - relation_type: prov:hadPrimarySource
        source: uberon
      - relation_type: prov:hadPrimarySource
        source: ubkg
      - relation_type: prov:hadPrimarySource
        source: uniprot
      - relation_type: prov:hadPrimarySource
        source: uo
      - relation_type: prov:hadPrimarySource
        source: wikipathways
    product_url: https://ubkg-downloads.xconsortia.org/
  - category: Product
    description: icd10 Nodes TSV
    format: tsv
    id: obo-db-ingest.icd10.tsv
    license:
      id: https://cdn.who.int/media/docs/default-source/publishing-policies/copyright/who-faq-licensing-icd-10.pdf
      label: Custom
    name: icd10 Nodes TSV
    original_source:
      - relation_type: prov:hadPrimarySource
        source: icd10
      - relation_type: prov:hadPrimarySource
        source: obo-db-ingest
    product_file_size: 40794
    product_url: https://w3id.org/biopragmatics/resources/icd10/icd10.tsv
  - category: Product
    description: Downloadable standardized vocabulary bundles for OMOP CDM assembled through the authenticated Athena web application
    format: csv
    id: athena.vocabularies
    name: Athena Vocabulary Downloads
    original_source:
      - relation_type: prov:hadPrimarySource
        source: athena
      - relation_type: prov:hadPrimarySource
        source: cdiscvocab
      - relation_type: prov:hadPrimarySource
        source: ciel
      - relation_type: prov:hadPrimarySource
        source: gemscript
      - relation_type: prov:hadPrimarySource
        source: icd10
      - relation_type: prov:hadPrimarySource
        source: icd10cm
      - relation_type: prov:hadPrimarySource
        source: loinc
      - relation_type: prov:hadPrimarySource
        source: medispan-gpi
      - relation_type: prov:hadPrimarySource
        source: mesh
      - relation_type: prov:hadPrimarySource
        source: ndcd
      - relation_type: prov:hadPrimarySource
        source: rxnorm
      - relation_type: prov:hadPrimarySource
        source: snomedct
    product_url: https://athena.ohdsi.org/vocabulary/list
    warnings:
      - Athena vocabulary downloads are prepared through the logged-in web application; stable direct public file URLs are not exposed.
  - category: GraphicalInterface
    description: Main Raras portal for searching rare diseases, symptoms, genes, and patient communities
    format: http
    id: raras.portal
    name: Raras Portal
    original_source:
      - relation_type: prov:hadPrimarySource
        source: raras
      - relation_type: prov:wasInformedBy
        source: mondo
      - relation_type: prov:wasInformedBy
        source: omim
      - relation_type: prov:wasInformedBy
        source: orphanet
      - relation_type: prov:wasInformedBy
        source: icd10
      - relation_type: prov:wasInformedBy
        source: icd11
      - relation_type: prov:wasInformedBy
        source: wikidata
      - relation_type: prov:wasInformedBy
        source: clinvar
    product_url: https://raras.org/
  - category: GraphicalInterface
    description: Rare disease encyclopedia for browsing disease families, disease records, and related knowledge graph content
    format: http
    id: raras.encyclopedia
    name: Raras Encyclopedia
    original_source:
      - relation_type: prov:hadPrimarySource
        source: raras
      - relation_type: prov:wasInformedBy
        source: mondo
      - relation_type: prov:wasInformedBy
        source: omim
      - relation_type: prov:wasInformedBy
        source: orphanet
      - relation_type: prov:wasInformedBy
        source: icd10
      - relation_type: prov:wasInformedBy
        source: icd11
      - relation_type: prov:wasInformedBy
        source: wikidata
      - relation_type: prov:wasInformedBy
        source: clinvar
    product_url: https://raras.org/explorar
  - category: GraphicalInterface
    description: Web-based interface for searching and browsing comprehensive gene-centric information integrating data from over 200 sources
    format: http
    id: genecards.web.interface
    name: GeneCards Web Interface
    original_source:
      - relation_type: prov:hadPrimarySource
        source: 5srrnadb
      - relation_type: prov:hadPrimarySource
        source: alliance
      - relation_type: prov:hadPrimarySource
        source: alphafold
      - relation_type: prov:hadPrimarySource
        source: aminode
      - relation_type: prov:hadPrimarySource
        source: bgee
      - relation_type: prov:hadPrimarySource
        source: biocyc
      - relation_type: prov:hadPrimarySource
        source: biogps
      - relation_type: prov:hadPrimarySource
        source: biogrid
      - relation_type: prov:hadPrimarySource
        source: bitterdb
      - relation_type: prov:hadPrimarySource
        source: cdd
      - relation_type: prov:hadPrimarySource
        source: chebi
      - relation_type: prov:hadPrimarySource
        source: chembl
      - relation_type: prov:hadPrimarySource
        source: civic
      - relation_type: prov:hadPrimarySource
        source: clinicaltrialsgov
      - relation_type: prov:hadPrimarySource
        source: clinvar
      - relation_type: prov:hadPrimarySource
        source: compartments
      - relation_type: prov:hadPrimarySource
        source: cosmic
      - relation_type: prov:hadPrimarySource
        source: craft
      - relation_type: prov:hadPrimarySource
        source: ctd
      - relation_type: prov:hadPrimarySource
        source: dbsnp
      - relation_type: prov:hadPrimarySource
        source: dbsuper
      - relation_type: prov:hadPrimarySource
        source: dgidb
      - relation_type: prov:hadPrimarySource
        source: dgv
      - relation_type: prov:hadPrimarySource
        source: diseases
      - relation_type: prov:hadPrimarySource
        source: doid
      - relation_type: prov:hadPrimarySource
        source: drugbank
      - relation_type: prov:hadPrimarySource
        source: efo
      - relation_type: prov:hadPrimarySource
        source: ena
      - relation_type: prov:hadPrimarySource
        source: encode
      - relation_type: prov:hadPrimarySource
        source: ensembl
      - relation_type: prov:hadPrimarySource
        source: epd
      - relation_type: prov:hadPrimarySource
        source: fabric
      - relation_type: prov:hadPrimarySource
        source: fantom5
      - relation_type: prov:hadPrimarySource
        source: flybase
      - relation_type: prov:hadPrimarySource
        source: gard
      - relation_type: prov:hadPrimarySource
        source: gencode
      - relation_type: prov:hadPrimarySource
        source: genecards
      - relation_type: prov:hadPrimarySource
        source: geneorganizer
      - relation_type: prov:hadPrimarySource
        source: genomernai
      - relation_type: prov:hadPrimarySource
        source: glyconnect
      - relation_type: prov:hadPrimarySource
        source: glygen
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: gtex
      - relation_type: prov:hadPrimarySource
        source: gtopdb
      - relation_type: prov:hadPrimarySource
        source: gtrnadb
      - relation_type: prov:hadPrimarySource
        source: gwascatalog
      - relation_type: prov:hadPrimarySource
        source: hgnc
      - relation_type: prov:hadPrimarySource
        source: hmdb
      - relation_type: prov:hadPrimarySource
        source: homologene
      - relation_type: prov:hadPrimarySource
        source: hp
      - relation_type: prov:hadPrimarySource
        source: hpa
      - relation_type: prov:hadPrimarySource
        source: hprd
      - relation_type: prov:hadPrimarySource
        source: humancyc
      - relation_type: prov:hadPrimarySource
        source: icd10
      - relation_type: prov:hadPrimarySource
        source: icd11
      - relation_type: prov:hadPrimarySource
        source: iid
      - relation_type: prov:hadPrimarySource
        source: imgt
      - relation_type: prov:hadPrimarySource
        source: innatedb
      - relation_type: prov:hadPrimarySource
        source: intact
      - relation_type: prov:hadPrimarySource
        source: interpro
      - relation_type: prov:hadPrimarySource
        source: kg-monarch
      - relation_type: prov:hadPrimarySource
        source: lncbase
      - relation_type: prov:hadPrimarySource
        source: lncbook
      - relation_type: prov:hadPrimarySource
        source: lncipedia
      - relation_type: prov:hadPrimarySource
        source: lncrnadisease
      - relation_type: prov:hadPrimarySource
        source: malacards
      - relation_type: prov:hadPrimarySource
        source: medgen
      - relation_type: prov:hadPrimarySource
        source: medlineplus
      - relation_type: prov:hadPrimarySource
        source: mesh
      - relation_type: prov:hadPrimarySource
        source: mgi
      - relation_type: prov:hadPrimarySource
        source: mint
      - relation_type: prov:hadPrimarySource
        source: mirbase
      - relation_type: prov:hadPrimarySource
        source: mirgenedb
      - relation_type: prov:hadPrimarySource
        source: mirtarbase
      - relation_type: prov:hadPrimarySource
        source: modomics
      - relation_type: prov:hadPrimarySource
        source: mondo
      - relation_type: prov:hadPrimarySource
        source: ncbigene
      - relation_type: prov:hadPrimarySource
        source: ncit
      - relation_type: prov:hadPrimarySource
        source: nextprot
      - relation_type: prov:hadPrimarySource
        source: noncode
      - relation_type: prov:hadPrimarySource
        source: omim
      - relation_type: prov:hadPrimarySource
        source: opentargets
      - relation_type: prov:hadPrimarySource
        source: orphanet
      - relation_type: prov:hadPrimarySource
        source: panther
      - relation_type: prov:hadPrimarySource
        source: pathwaycommons
      - relation_type: prov:hadPrimarySource
        source: paxdb
      - relation_type: prov:hadPrimarySource
        source: pdb
      - relation_type: prov:hadPrimarySource
        source: pdbe
      - relation_type: prov:hadPrimarySource
        source: pfam
      - relation_type: prov:hadPrimarySource
        source: pharmgkb
      - relation_type: prov:hadPrimarySource
        source: pid
      - relation_type: prov:hadPrimarySource
        source: pirsf
      - relation_type: prov:hadPrimarySource
        source: prosite
      - relation_type: prov:hadPrimarySource
        source: proteomicsdb
      - relation_type: prov:hadPrimarySource
        source: proteopedia
      - relation_type: prov:hadPrimarySource
        source: pubchem
      - relation_type: prov:hadPrimarySource
        source: pubmed
      - relation_type: prov:hadPrimarySource
        source: pubtator
      - relation_type: prov:hadPrimarySource
        source: reactome
      - relation_type: prov:hadPrimarySource
        source: refseq
      - relation_type: prov:hadPrimarySource
        source: rfam
      - relation_type: prov:hadPrimarySource
        source: rgd
      - relation_type: prov:hadPrimarySource
        source: rnacentral
      - relation_type: prov:hadPrimarySource
        source: scop
      - relation_type: prov:hadPrimarySource
        source: sfld
      - relation_type: prov:hadPrimarySource
        source: sgd
      - relation_type: prov:hadPrimarySource
        source: signor
      - relation_type: prov:hadPrimarySource
        source: silva
      - relation_type: prov:hadPrimarySource
        source: simap
      - relation_type: prov:hadPrimarySource
        source: smart
      - relation_type: prov:hadPrimarySource
        source: snodb
      - relation_type: prov:hadPrimarySource
        source: snomedct
      - relation_type: prov:hadPrimarySource
        source: snopy
      - relation_type: prov:hadPrimarySource
        source: srpdb
      - relation_type: prov:hadPrimarySource
        source: string
      - relation_type: prov:hadPrimarySource
        source: tair
      - relation_type: prov:hadPrimarySource
        source: tarbase
      - relation_type: prov:hadPrimarySource
        source: tissues
      - relation_type: prov:hadPrimarySource
        source: treefam
      - relation_type: prov:hadPrimarySource
        source: ttd
      - relation_type: prov:hadPrimarySource
        source: ucnebase
      - relation_type: prov:hadPrimarySource
        source: ucsc
      - relation_type: prov:hadPrimarySource
        source: umls
      - relation_type: prov:hadPrimarySource
        source: uniprot
      - relation_type: prov:hadPrimarySource
        source: vista
      - relation_type: prov:hadPrimarySource
        source: wikipathways
      - relation_type: prov:hadPrimarySource
        source: wikipedia
      - relation_type: prov:hadPrimarySource
        source: wormbase
    product_url: https://www.genecards.org/
  - category: Product
    description: The proprietary clinical knowledge graph content itself, comprising IMO clinical interface terminology concepts, hierarchies, clinical relationships, and cross-maps to standard code systems including ICD-10-CM, ICD-10, SNOMED CT, CPT, LOINC, and RxNorm. Delivered under commercial license through the IMO Health APIs, EHR integrations, or bulk data agreements.
    format: http
    id: imo-knowledge-graph.data
    name: IMO Health Knowledge Graph Content
    original_source:
      - relation_type: prov:hadPrimarySource
        source: imo-knowledge-graph
    product_url: https://www.imohealth.com/knowledge-graph/
    secondary_source:
      - relation_type: prov:wasDerivedFrom
        source: cpt
      - relation_type: prov:wasDerivedFrom
        source: icd10
      - relation_type: prov:wasDerivedFrom
        source: icd10cm
      - relation_type: prov:wasDerivedFrom
        source: loinc
      - relation_type: prov:wasDerivedFrom
        source: rxnorm
      - relation_type: prov:wasDerivedFrom
        source: snomedct
    warnings:
      - The knowledge graph content is proprietary and is not available as a public bulk download. Access requires a commercial agreement with IMO Health.
  - category: Product
    description: icd10 OBO
    format: obo
    id: obo-db-ingest.icd10.obo
    license:
      id: https://cdn.who.int/media/docs/default-source/publishing-policies/copyright/who-faq-licensing-icd-10.pdf
      label: Custom
    name: icd10 OBO
    original_source:
      - relation_type: prov:hadPrimarySource
        source: obo-db-ingest
      - relation_type: prov:hadPrimarySource
        source: icd10
    product_file_size: 51152
    product_url: https://w3id.org/biopragmatics/resources/icd10/icd10.obo
  - category: Product
    description: icd10 OWL
    format: owl
    id: obo-db-ingest.icd10.owl
    license:
      id: https://cdn.who.int/media/docs/default-source/publishing-policies/copyright/who-faq-licensing-icd-10.pdf
      label: Custom
    name: icd10 OWL
    original_source:
      - relation_type: prov:hadPrimarySource
        source: obo-db-ingest
      - relation_type: prov:hadPrimarySource
        source: icd10
    product_file_size: 53028
    product_url: https://w3id.org/biopragmatics/resources/icd10/icd10.owl
  - category: Product
    description: icd10 OBO Graph JSON
    format: json
    id: obo-db-ingest.icd10.json
    license:
      id: https://cdn.who.int/media/docs/default-source/publishing-policies/copyright/who-faq-licensing-icd-10.pdf
      label: Custom
    name: icd10 OBO Graph JSON
    original_source:
      - relation_type: prov:hadPrimarySource
        source: obo-db-ingest
      - relation_type: prov:hadPrimarySource
        source: icd10
    product_file_size: 52408
    product_url: https://w3id.org/biopragmatics/resources/icd10/icd10.json
  - category: Product
    compression: zip
    description: Full export of the Directory's ERIC schema as a ZIP archive of CSV files, one per table (Biobanks, Collections, CollectionFacts, Studies, Networks, Persons and others).
    format: csv
    id: bbmri-eric-directory.csv
    name: BBMRI-ERIC Directory CSV Export
    original_source:
      - relation_type: prov:hadPrimarySource
        source: bbmri-eric-directory
      - relation_type: prov:wasInfluencedBy
        source: icd10
      - relation_type: prov:wasInfluencedBy
        source: orphanet
    product_file_size: 0
    product_url: https://directory.bbmri-eric.eu/ERIC/api/zip
  - category: GraphProduct
    description: RDF export of the Directory's ERIC schema serialized as Turtle, generated by MOLGENIS EMX2 from the Directory tables.
    format: ttl
    id: bbmri-eric-directory.ttl
    name: BBMRI-ERIC Directory RDF Export
    original_source:
      - relation_type: prov:hadPrimarySource
        source: bbmri-eric-directory
      - relation_type: prov:wasInfluencedBy
        source: icd10
      - relation_type: prov:wasInfluencedBy
        source: orphanet
    product_file_size: 0
    product_url: https://directory.bbmri-eric.eu/ERIC/api/ttl
  - category: Product
    description: Manually curated disease-protein associations and annotations for amyloidoses
      and amyloid deposition-related diseases extracted from biomedical literature.
    format: http
    id: amyco.annotations
    latest_version: '1.1'
    name: AmyCo Curated Annotations
    original_source:
    - relation_type: prov:hadPrimarySource
      source: pubmed
    - relation_type: prov:hadPrimarySource
      source: amyco
    product_url: http://bioinformatics.biol.uoa.gr/amyco/
    secondary_source:
    - relation_type: prov:used
      source: icd10
    - relation_type: prov:used
      source: mesh
    - relation_type: prov:used
      source: omim
    - relation_type: prov:used
      source: uniprot
    - relation_type: prov:used
      source: amypro
    warnings:
    - The home page loads, but the search, browse, manual, and download pages returned
      HTTP 404 when checked on 2026-12-16.
publications:
  - authors:
      - James E. Harrison
      - Stefanie Weber
      - Robert Jakob
      - Christopher G. Chute
    doi: 10.1186/s12911-021-01534-6
    id: https://doi.org/10.1186/s12911-021-01534-6
    journal: BMC Medical Informatics and Decision Making
    title: ICD-11 - an international classification of diseases for the twenty-first century
    year: '2021'
semantic_farm_prefixes:
  - icd10
synonyms:
  - ICD-10
  - ICD10
  - International Classification of Diseases 10th Revision
taxon:
  - NCBITaxon:9606
---

# ICD-10

The International Classification of Diseases, 10th Revision (ICD-10), is the WHO's standardized system for disease classification used worldwide for over 30 years.
