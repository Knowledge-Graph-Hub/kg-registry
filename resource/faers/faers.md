---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: email
    value: FDA-SRS@fda.hhs.gov
  id: fda
  label: FDA Center for Drug Evaluation and Research
creation_date: '2025-11-04T00:00:00Z'
description: The FDA Adverse Event Monitoring System (AEMS), formerly the FDA Adverse
  Event Reporting System (FAERS), is a database that contains adverse event reports,
  medication error reports, and product quality complaints resulting in adverse events
  submitted to the FDA. AEMS/FAERS supports the FDA's post-marketing safety surveillance
  program for drug and therapeutic biologic products. The database adheres to ICH
  E2B international safety reporting guidance, and adverse events are coded using
  MedDRA (Medical Dictionary for Regulatory Activities) terminology. FAERS provides
  quarterly data files in ASCII and XML formats dating back to 2012, with archives
  available for earlier data.
domains:
- pharmacology
- drug discovery
- clinical
- public health
- pharmacovigilance
homepage_url: https://www.fda.gov/drugs/surveillance-post-drug-approval-activities/fda-adverse-event-monitoring-system-aems
id: faers
infores_id: faers
last_modified_date: '2026-12-21T00:00:00Z'
layout: resource_detail
name: FDA Adverse Event Reporting System
products:
- category: GraphicalInterface
  description: Interactive dashboard for exploring FAERS data with visualizations
    and search capabilities
  format: http
  id: faers.public_dashboard
  name: FAERS Public Dashboard
  original_source:
  - relation_type: prov:hadPrimarySource
    source: faers
  product_url: https://fis.fda.gov/sense/app/95239e26-e0be-42d9-a960-9a5f7f1c25ee/sheet/7a47a261-d58b-4203-a8aa-6d3021737452/state/analysis
- category: Product
  description: Quarterly data extracts in ASCII format containing demographic, drug,
    reaction, outcome, and source information for reported adverse events
  format: txt
  id: faers.quarterly_data_ascii
  latest_version: 2026Q1
  name: FAERS Quarterly Data Files (ASCII)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: faers
  product_url: https://fis.fda.gov/extensions/FPD-QDE-FAERS/FPD-QDE-FAERS.html
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: meddra
- category: Product
  description: Quarterly data extracts in XML format adhering to ICH E2B standards
    for international safety reporting
  format: xml
  id: faers.quarterly_data_xml
  latest_version: 2026Q1
  name: FAERS Quarterly Data Files (XML)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: faers
  product_url: https://fis.fda.gov/extensions/FPD-QDE-FAERS/FPD-QDE-FAERS.html
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: meddra
- category: DocumentationProduct
  description: Frequently asked questions about FAERS data structure, reporting requirements,
    and data usage
  format: http
  id: faers.faq
  name: FAERS FAQ
  original_source:
  - relation_type: prov:hadPrimarySource
    source: faers
  product_url: https://fis.fda.gov/extensions/FPD-FAQ/FPD-FAQ.html
- category: GraphicalInterface
  description: Portal for submitting adverse event reports electronically to the FDA
  format: http
  id: faers.electronic_submissions
  name: FAERS Electronic Submissions Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: faers
  product_url: https://www.fda.gov/drugs/fda-adverse-event-monitoring-system-aems/fda-adverse-event-monitoring-system-aems-electronic-submissions
- category: Product
  compression: zip
  description: Standardized and deduplicated version of FDA FAERS data with drug names
    mapped to RxNorm and adverse event outcomes mapped to SNOMED-CT, including pre-computed
    summary statistics for drug-outcome relationships.
  format: csv
  id: aeolus.standardized_data
  license:
    id: https://creativecommons.org/publicdomain/zero/1.0/
    label: CC0 1.0
  name: AEOLUS Standardized FAERS Data
  original_source:
  - relation_type: prov:hadPrimarySource
    source: faers
  - relation_type: prov:hadPrimarySource
    source: aeolus
  product_url: https://datadryad.org/dataset/doi:10.5061/dryad.8q0s4
- category: GraphProduct
  description: GP-KG tab-delimited knowledge graph containing 1,246,726 associations
    between 61,146 entities from multiple genotypic and phenotypic databases
  format: tsv
  id: kg-predict.gpkg
  name: GP-KG Knowledge Graph Data
  original_source:
  - relation_type: prov:hadPrimarySource
    source: kg-predict
  product_file_size: 48397035
  product_url: http://nlp.case.edu/public/data/GPKG-Predict/data/GP_KG.txt
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: drugbank
  - relation_type: prov:wasDerivedFrom
    source: faers
  - relation_type: prov:wasDerivedFrom
    source: go
  - relation_type: prov:wasDerivedFrom
    source: gtex
  - relation_type: prov:wasDerivedFrom
    source: hp
  - relation_type: prov:wasDerivedFrom
    source: mgi
  - relation_type: prov:wasDerivedFrom
    source: mp
  - relation_type: prov:wasDerivedFrom
    source: omim
  - relation_type: prov:wasDerivedFrom
    source: string
  - relation_type: prov:wasDerivedFrom
    source: umls
- category: GraphProduct
  description: GP_KG.txt
  edge_count: 1246726
  format: txt
  id: gp-kg.graph
  name: GP-KG
  node_count: 61146
  original_source:
  - relation_type: prov:hadPrimarySource
    source: gp-kg
  - relation_type: prov:wasDerivedFrom
    source: drugbank
  - relation_type: prov:wasDerivedFrom
    source: mgi
  - relation_type: prov:wasDerivedFrom
    source: go
  - relation_type: prov:wasDerivedFrom
    source: goa
  - relation_type: prov:wasDerivedFrom
    source: gtex
  - relation_type: prov:wasDerivedFrom
    source: hp
  - relation_type: prov:wasDerivedFrom
    source: mp
  - relation_type: prov:wasDerivedFrom
    source: omim
  - relation_type: prov:wasDerivedFrom
    source: umls
  - relation_type: prov:wasDerivedFrom
    source: uberon
  - relation_type: prov:wasDerivedFrom
    source: pubchem
  - relation_type: prov:wasDerivedFrom
    source: uniprot
  - relation_type: prov:wasDerivedFrom
    source: faers
  - relation_type: prov:wasDerivedFrom
    source: phenomebrowser
  - relation_type: prov:wasDerivedFrom
    source: treatkb
  product_file_size: 48397035
  product_url: http://nlp.case.edu/public/data/GPKG-Predict/data/GP_KG.txt
- category: GraphProduct
  description: Live TRAPI/BioThings metadata endpoint for the Multiomics BigGIM-DrugResponse
    KP, exposing the multiomics knowledge graph served by the Multiomics Provider
    (built from GTEx, TCGA, and drug-response data, with additional clinical-trials,
    drug-approval and knowledge-resource inputs).
  format: json
  id: multiomics-kp.graph
  name: Multiomics KP Knowledge Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: multiomics-kp
  - relation_type: prov:hadPrimarySource
    source: gtex
  - relation_type: prov:hadPrimarySource
    source: tcga
  - relation_type: prov:hadPrimarySource
    source: gdsc
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: dailymed
  - relation_type: prov:hadPrimarySource
    source: faers
  product_url: https://biothings.transltr.io/biggim_drugresponse_kp/metadata
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: aact
  - relation_type: prov:wasInfluencedBy
    source: biogrid
  - relation_type: prov:wasInfluencedBy
    source: huri
  - relation_type: prov:wasInfluencedBy
    source: cellmarker
  - relation_type: prov:wasInfluencedBy
    source: drugcentral
  - relation_type: prov:wasInfluencedBy
    source: ttd
  - relation_type: prov:wasInfluencedBy
    source: pubmed
- category: GraphicalInterface
  description: MPS-Db web portal for browsing, analyzing and sharing microphysiology
    system study data alongside reference compound, bioactivity, preclinical and clinical
    data drawn from ChEMBL, PubChem, DrugBank, UniChem and FAERS (via OpenFDA).
  format: http
  id: mps-db.portal
  name: MPS-Db Web Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: mps-db
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: unichem
  - relation_type: prov:hadPrimarySource
    source: faers
  - relation_type: prov:hadPrimarySource
    source: openfda
  product_url: https://mps.csb.pitt.edu/
  warnings:
  - As of 2026-10-03 this URL redirects (HTTP 302) to EveAnalytics (eveanalytics.com),
    the commercial successor platform; the Pitt-hosted portal is no longer available.
- category: ProgrammingInterface
  connection_url: https://api.fda.gov/
  description: JSON REST APIs (Elasticsearch query syntax) for FDA drug, device, food,
    animal and veterinary, cosmetic, tobacco and other datasets, including drug adverse
    events (FAERS), device adverse events (MAUDE), the National Drug Code directory,
    the Orange Book, UNII substance data, labeling, recalls and enforcement reports.
  format: http
  id: openfda.apis
  is_public: true
  name: openFDA APIs
  original_source:
  - relation_type: prov:hadPrimarySource
    source: openfda
  - relation_type: prov:hadPrimarySource
    source: faers
  - relation_type: prov:hadPrimarySource
    source: maude
  - relation_type: prov:hadPrimarySource
    source: ndcd
  - relation_type: prov:hadPrimarySource
    source: fda-orange-book
  - relation_type: prov:hadPrimarySource
    source: unii
  product_url: https://open.fda.gov/apis/
- category: Product
  compression: zip
  description: Bulk downloads of every openFDA endpoint as zipped JSON files, split
    into partitions for large datasets such as drug adverse events (FAERS) and device
    adverse events (MAUDE), with a machine-readable manifest at https://api.fda.gov/download.json
    listing each endpoint's export date and file partitions.
  format: json
  id: openfda.downloads
  name: openFDA Bulk Downloads
  original_source:
  - relation_type: prov:hadPrimarySource
    source: openfda
  - relation_type: prov:hadPrimarySource
    source: faers
  - relation_type: prov:hadPrimarySource
    source: maude
  - relation_type: prov:hadPrimarySource
    source: ndcd
  - relation_type: prov:hadPrimarySource
    source: fda-orange-book
  - relation_type: prov:hadPrimarySource
    source: unii
  product_url: https://open.fda.gov/data/downloads/
- category: GraphProduct
  description: Drug to birth defect associations from FAERS reports with male exposure
    (117 nodes, 179 edges).
  format: json
  id: reprotox-kg.graph.faers-male
  name: ReproTox-KG FAERS Male Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: reprotox-kg
  - relation_type: prov:hadPrimarySource
    source: faers
  product_file_size: 204731
  product_url: https://s3.amazonaws.com/maayan-kg/reprotox/drugsto_faers_male.valid.json
- category: GraphProduct
  description: Drug to birth defect associations from FAERS reports with female exposure
    (126 nodes, 193 edges).
  format: json
  id: reprotox-kg.graph.faers-female
  name: ReproTox-KG FAERS Female Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: reprotox-kg
  - relation_type: prov:hadPrimarySource
    source: faers
  product_file_size: 211020
  product_url: https://s3.amazonaws.com/maayan-kg/reprotox/drugsto_faers_female.valid.json
- category: Product
  compression: gzip
  description: Off-label drug-ADR matrix (684 drugs by 9,404 MedDRA preferred terms)
    from OFFSIDES, which processed FDA Adverse Event Reporting System (FAERS) reports
    with propensity score matching.
  format: csv
  id: sep-l1000.faers-offsides
  name: SEP-L1000 FAERS OFFSIDES Side Effect Matrix
  original_source:
  - relation_type: prov:hadPrimarySource
    source: sep-l1000
  - relation_type: prov:wasDerivedFrom
    source: offsides
  - relation_type: prov:wasDerivedFrom
    source: faers
  product_file_size: 463065
  product_url: http://maayanlab.net/SEP-L1000/downloads/FAERS_offsides_PTs.csv.gz
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: meddra
- category: GraphProduct
  compatibility:
  - standard: biolink
    version: 4.2.1
  compression: gzip
  description: Human-scoped, Neo4j-ready subgraph of the BioBTree knowledge graph,
    exported as a biolink-typed KGX graph (~47M nodes / ~151M edges, ~9.6 GB compressed
    across node and edge files in both TSV and JSON Lines, plus a manifest). A practical
    projection of the full graph for human-centric biomedical use. Sources without
    compatible redistribution terms are excluded (full OMIM data, CTD, PanelApp, miRDB,
    and the SpliceAI and AlphaMissense variant-prediction layers). Published on Zenodo.
  edge_count: 150949120
  format: kgx
  id: biobtree.graph.human-subgraph
  latest_version: v2-2026-11
  license:
    id: https://creativecommons.org/licenses/by-nc-sa/4.0/
    label: CC-BY-NC-SA-4.0
  name: BioBTree Knowledge Graph - Human Subgraph (KGX)
  node_categories:
  - biolink:BiologicalProcess
  - biolink:Cell
  - biolink:CellLine
  - biolink:CellularComponent
  - biolink:CodingSequence
  - biolink:Disease
  - biolink:DiseaseOrPhenotypicFeature
  - biolink:Drug
  - biolink:Exon
  - biolink:Gene
  - biolink:GrossAnatomicalStructure
  - biolink:MacromolecularComplex
  - biolink:MolecularActivity
  - biolink:NoncodingRNAProduct
  - biolink:NucleicAcidSequenceMotif
  - biolink:OrganismTaxon
  - biolink:Pathway
  - biolink:PhenotypicFeature
  - biolink:Protein
  - biolink:ProteinDomain
  - biolink:ProteinFamily
  - biolink:Publication
  - biolink:RegulatoryRegion
  - biolink:SequenceVariant
  - biolink:SmallMolecule
  - biolink:Transcript
  node_count: 47361928
  original_source:
  - relation_type: prov:hadPrimarySource
    source: biobtree
  - relation_type: prov:hadPrimarySource
    source: alliance
  - relation_type: prov:hadPrimarySource
    source: alphafold
  - relation_type: prov:hadPrimarySource
    source: bao
  - relation_type: prov:hadPrimarySource
    source: bgee
  - relation_type: prov:hadPrimarySource
    source: bindingdb
  - relation_type: prov:hadPrimarySource
    source: biogrid
  - relation_type: prov:hadPrimarySource
    source: brenda
  - relation_type: prov:hadPrimarySource
    source: cellosaurus
  - relation_type: prov:hadPrimarySource
    source: cellphonedb
  - relation_type: prov:hadPrimarySource
    source: cellxgene
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: chip-atlas
  - relation_type: prov:hadPrimarySource
    source: civic
  - relation_type: prov:hadPrimarySource
    source: cl
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: clinvar
  - relation_type: prov:hadPrimarySource
    source: collectri
  - relation_type: prov:hadPrimarySource
    source: corum
  - relation_type: prov:hadPrimarySource
    source: dbsnp
  - relation_type: prov:hadPrimarySource
    source: dbvar
  - relation_type: prov:hadPrimarySource
    source: depmap
  - relation_type: prov:hadPrimarySource
    source: drugcentral
  - relation_type: prov:hadPrimarySource
    source: eco
  - relation_type: prov:hadPrimarySource
    source: efo
  - relation_type: prov:hadPrimarySource
    source: encode
  - relation_type: prov:hadPrimarySource
    source: ensembl
  - relation_type: prov:hadPrimarySource
    source: expressionatlas
  - relation_type: prov:hadPrimarySource
    source: faers
  - relation_type: prov:hadPrimarySource
    source: fantom5
  - relation_type: prov:hadPrimarySource
    source: gencc
  - relation_type: prov:hadPrimarySource
    source: gnomad
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: goa
  - relation_type: prov:hadPrimarySource
    source: gwascatalog
  - relation_type: prov:hadPrimarySource
    source: hgnc
  - relation_type: prov:hadPrimarySource
    source: hmdb
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: intact
  - relation_type: prov:hadPrimarySource
    source: interpro
  - relation_type: prov:hadPrimarySource
    source: jaspar
  - relation_type: prov:hadPrimarySource
    source: lipidmaps
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: mondo
  - relation_type: prov:hadPrimarySource
    source: msigdb
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: orphanet
  - relation_type: prov:hadPrimarySource
    source: pdb
  - relation_type: prov:hadPrimarySource
    source: pharmgkb
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: refseq
  - relation_type: prov:hadPrimarySource
    source: rhea
  - relation_type: prov:hadPrimarySource
    source: rnacentral
  - relation_type: prov:hadPrimarySource
    source: signor
  - relation_type: prov:hadPrimarySource
    source: string
  - relation_type: prov:hadPrimarySource
    source: surechembl
  - relation_type: prov:hadPrimarySource
    source: swisslipid
  - relation_type: prov:hadPrimarySource
    source: uberon
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: wikipathways
  predicates:
  - biolink:actively_involved_in
  - biolink:affects
  - biolink:associated_with
  - biolink:close_match
  - biolink:derives_from
  - biolink:directly_physically_interacts_with
  - biolink:enables
  - biolink:expressed_in
  - biolink:gene_associated_with_condition
  - biolink:gene_product_of
  - biolink:has_adverse_event
  - biolink:has_gene_product
  - biolink:has_part
  - biolink:has_participant
  - biolink:has_phenotype
  - biolink:in_clinical_trials_for
  - biolink:in_taxon
  - biolink:interacts_with
  - biolink:is_sequence_variant_of
  - biolink:located_in
  - biolink:member_of
  - biolink:mentions
  - biolink:orthologous_to
  - biolink:paralogous_to
  - biolink:participates_in
  - biolink:physically_interacts_with
  - biolink:regulates
  - biolink:related_to
  - biolink:same_as
  - biolink:subclass_of
  - biolink:transcribed_from
  - biolink:translates_to
  - biolink:treats_or_applied_or_studied_to_treat
  product_url: https://doi.org/10.5281/zenodo.20816741
- category: ProgrammingInterface
  description: REST API for searching identifiers and special keywords, mapping between
    data sources with a chain-query syntax, and retrieving entries across the integrated
    BioBTree databases.
  format: http
  id: biobtree.api
  is_public: true
  name: BioBTree REST API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: biobtree
  - relation_type: prov:hadPrimarySource
    source: alliance
  - relation_type: prov:hadPrimarySource
    source: alphafold
  - relation_type: prov:hadPrimarySource
    source: alphamissense
  - relation_type: prov:hadPrimarySource
    source: bao
  - relation_type: prov:hadPrimarySource
    source: bgee
  - relation_type: prov:hadPrimarySource
    source: bindingdb
  - relation_type: prov:hadPrimarySource
    source: biogrid
  - relation_type: prov:hadPrimarySource
    source: brenda
  - relation_type: prov:hadPrimarySource
    source: cellosaurus
  - relation_type: prov:hadPrimarySource
    source: cellphonedb
  - relation_type: prov:hadPrimarySource
    source: cellxgene
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: chip-atlas
  - relation_type: prov:hadPrimarySource
    source: civic
  - relation_type: prov:hadPrimarySource
    source: cl
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: clinvar
  - relation_type: prov:hadPrimarySource
    source: collectri
  - relation_type: prov:hadPrimarySource
    source: corum
  - relation_type: prov:hadPrimarySource
    source: ctd
  - relation_type: prov:hadPrimarySource
    source: dbsnp
  - relation_type: prov:hadPrimarySource
    source: dbvar
  - relation_type: prov:hadPrimarySource
    source: depmap
  - relation_type: prov:hadPrimarySource
    source: drugcentral
  - relation_type: prov:hadPrimarySource
    source: eco
  - relation_type: prov:hadPrimarySource
    source: efo
  - relation_type: prov:hadPrimarySource
    source: encode
  - relation_type: prov:hadPrimarySource
    source: ensembl
  - relation_type: prov:hadPrimarySource
    source: expressionatlas
  - relation_type: prov:hadPrimarySource
    source: faers
  - relation_type: prov:hadPrimarySource
    source: fantom5
  - relation_type: prov:hadPrimarySource
    source: gencc
  - relation_type: prov:hadPrimarySource
    source: gnomad
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: goa
  - relation_type: prov:hadPrimarySource
    source: gpn-star
  - relation_type: prov:hadPrimarySource
    source: gwascatalog
  - relation_type: prov:hadPrimarySource
    source: hgnc
  - relation_type: prov:hadPrimarySource
    source: hmdb
  - relation_type: prov:hadPrimarySource
    source: hmdd
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: intact
  - relation_type: prov:hadPrimarySource
    source: interpro
  - relation_type: prov:hadPrimarySource
    source: intogen
  - relation_type: prov:hadPrimarySource
    source: jaspar
  - relation_type: prov:hadPrimarySource
    source: lipidmaps
  - relation_type: prov:hadPrimarySource
    source: mavedb
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: mirdb
  - relation_type: prov:hadPrimarySource
    source: mondo
  - relation_type: prov:hadPrimarySource
    source: msigdb
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: ncrnadrug
  - relation_type: prov:hadPrimarySource
    source: npinter
  - relation_type: prov:hadPrimarySource
    source: orphanet
  - relation_type: prov:hadPrimarySource
    source: panelapp
  - relation_type: prov:hadPrimarySource
    source: pangolin
  - relation_type: prov:hadPrimarySource
    source: pdb
  - relation_type: prov:hadPrimarySource
    source: pharmgkb
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: refseq
  - relation_type: prov:hadPrimarySource
    source: revel
  - relation_type: prov:hadPrimarySource
    source: rhea
  - relation_type: prov:hadPrimarySource
    source: rnacentral
  - relation_type: prov:hadPrimarySource
    source: sabdab
  - relation_type: prov:hadPrimarySource
    source: saprot
  - relation_type: prov:hadPrimarySource
    source: signor
  - relation_type: prov:hadPrimarySource
    source: spliceai
  - relation_type: prov:hadPrimarySource
    source: string
  - relation_type: prov:hadPrimarySource
    source: surechembl
  - relation_type: prov:hadPrimarySource
    source: swisslipid
  - relation_type: prov:hadPrimarySource
    source: therasabdab
  - relation_type: prov:hadPrimarySource
    source: uberon
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: wikipathways
  product_url: https://sugi.bio/biobtree/api/
- category: ProcessProduct
  description: Source code, ontology and registry entries for the FDA regulated-products
    knowledge graphs, including the pipeline that builds this graph from FAERS and
    VAERS reports.
  format: mixed
  id: fda-drug-event-kg.code
  name: FDA-kg pipeline
  original_source:
  - relation_type: prov:hadPrimarySource
    source: fda-drug-event-kg
  - relation_type: prov:hadPrimarySource
    source: faers
  product_url: https://github.com/medical-device-design/FDA-kg
rrid: SCR_013718
synonyms:
- AEMS
- FDA Adverse Event Monitoring System
- FAERS
- FDA Adverse Event Reporting System
taxon:
- NCBITaxon:9606
---
# FDA Adverse Event Reporting System

## Overview

The FDA Adverse Event Reporting System (FAERS) is a comprehensive database maintained by the FDA Center for Drug Evaluation and Research (CDER) that collects and analyzes adverse event reports, medication error reports, and product quality complaints for drug and therapeutic biologic products. The system is a critical component of the FDA's post-marketing safety surveillance program, enabling ongoing monitoring of drug safety after products reach the market.

## Data Content

FAERS contains reports from multiple sources:
- Healthcare professionals (physicians, pharmacists, nurses)
- Consumers
- Pharmaceutical manufacturers (mandatory reporting)
- Legal representatives

### Data Structure

The FAERS database follows the ICH E2B international safety reporting standard and includes:
- **Demographic and administrative information**: Patient age, sex, weight, report dates
- **Drug information**: Name, dose, route, indication, therapy dates
- **Adverse event information**: MedDRA-coded reactions, outcomes, seriousness
- **Reporter information**: Source type, qualifications
- **Narrative descriptions**: Event details and outcomes

All adverse events are coded using MedDRA (Medical Dictionary for Regulatory Activities) terminology, enabling standardized analysis and international data exchange.

## Data Products

### Quarterly Data Files
FAERS provides complete data extracts on a quarterly basis:
- **Available from**: 2012-present (with archives for earlier data)
- **Formats**: ASCII and XML (SGML for older files)
- **Update frequency**: Quarterly (posted ~30-60 days after quarter end)
- **Most recent**: Q1 2026 (January-March 2026, posted April 28, 2026)

### Public Dashboard
Interactive web-based dashboard providing:
- Searchable database of adverse event reports
- Visualization tools for trend analysis
- Summary statistics and aggregated data views
- Export capabilities for further analysis

## Use Cases

1. **Pharmacovigilance**: Post-marketing surveillance and signal detection
2. **Drug Safety Research**: Studying patterns of adverse events
3. **Regulatory Science**: Supporting FDA safety assessments and label updates
4. **Comparative Effectiveness Research**: Analyzing real-world drug outcomes
5. **Clinical Decision Support**: Informing prescribing decisions
6. **Public Health Monitoring**: Tracking medication error trends

## Related Resources

- **AEOLUS**: A cleaned and standardized version of FAERS with duplicate removal, RxNorm drug mapping, and SNOMED-CT outcome mapping
- **nSIDES**: Machine learning-based adverse drug event databases including OnSIDES, OffSIDES, and TwoSIDES
- **AERO**: Adverse Event Reporting Ontology for standardizing adverse event data entry

## Information Resource ID

This resource has the Information Resource identifier: `infores:faers`

## Important Notes

- FAERS data cannot prove that a drug caused an adverse event; reports reflect suspicions of healthcare providers and consumers
- Reporting biases exist: serious events, new drugs, and heavily marketed drugs may be over-represented
- Duplicate reports may exist despite FDA efforts to remove them
- Individual case reports are available through FOIA requests
- The database does not include denominators (total number of people taking drugs), limiting causal inference