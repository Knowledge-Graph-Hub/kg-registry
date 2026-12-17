---
activity_status: active
category: Aggregator
contacts:
- category: Organization
  contact_details:
  - contact_type: email
    value: pubmedinfo@ncbi.nlm.nih.gov
  - contact_type: url
    value: https://support.nlm.nih.gov/
  id: ncbi
  label: NCBI PubMed Help Desk
- category: Organization
  contact_details:
  - contact_type: url
    value: https://www.nlm.nih.gov/
  id: ncbi
  label: National Library of Medicine
creation_date: '2025-10-31T00:00:00Z'
description: PubMed is a free search engine accessing primarily the MEDLINE database
  of references and abstracts on life sciences and biomedical topics, maintained by
  the United States National Library of Medicine (NLM) at the National Institutes
  of Health (NIH). MEDLINE is NLM's premier bibliographic database containing more
  than 31 million references to journal articles indexed with Medical Subject Headings
  (MeSH). PubMed comprises more than 39 million citations for biomedical literature
  from MEDLINE, life science journals, and online books, with citations including
  links to full-text content from PubMed Central and publisher web sites. The database
  is updated daily and covers publications from the 1950s to the present.
domains:
- biomedical
- literature
- clinical
homepage_url: https://pubmed.ncbi.nlm.nih.gov/
id: pubmed
infores_id: pubmed
last_modified_date: '2026-12-03T00:00:00Z'
layout: resource_detail
license:
  id: https://www.ncbi.nlm.nih.gov/home/about/policies/
  label: Public Domain (U.S. Government)
name: PubMed and MEDLINE
products:
- category: GraphicalInterface
  description: Web interface for searching and browsing PubMed's 39+ million biomedical
    literature citations with advanced search, clinical queries, and MeSH database
    integration
  format: http
  id: pubmed.portal
  name: PubMed Web Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://pubmed.ncbi.nlm.nih.gov/
- category: ProgrammingInterface
  description: Entrez Programming Utilities (E-utilities) API providing programmatic
    access to PubMed data with eight server-side programs for querying and retrieving
    citations
  format: http
  id: pubmed.eutils
  name: PubMed E-utilities API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://www.ncbi.nlm.nih.gov/books/NBK25501/
- category: Product
  description: Annual baseline set of PubMed citation records in XML format providing
    complete snapshot of the MEDLINE database
  format: xml
  id: pubmed.baseline
  name: PubMed Annual Baseline Files
  original_source:
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://ftp.ncbi.nlm.nih.gov/pubmed/baseline/
- category: Product
  description: Daily update files containing new, revised, and deleted PubMed citations
    in XML format
  format: xml
  id: pubmed.updates
  name: PubMed Daily Update Files
  original_source:
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://ftp.ncbi.nlm.nih.gov/pubmed/updatefiles/
- category: MappingProduct
  compression: gzip
  description: Gene to PubMed mapping data providing literature references associated
    with genes
  format: tsv
  id: ncbigene.gene2pubmed
  name: Gene to PubMed Mapping
  original_source:
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  product_file_size: 267368408
  product_url: https://ftp.ncbi.nlm.nih.gov/gene/DATA/gene2pubmed.gz
- category: DocumentationProduct
  description: Comprehensive PubMed help documentation including user guides, FAQs,
    tutorials, and search tips
  format: http
  id: pubmed.help
  name: PubMed Help Documentation
  original_source:
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://pubmed.ncbi.nlm.nih.gov/help/
- category: GraphicalInterface
  description: Advanced search builder with field-specific queries, search history,
    and Boolean operators for complex literature searches
  format: http
  id: pubmed.advanced.search
  name: PubMed Advanced Search
  original_source:
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://pubmed.ncbi.nlm.nih.gov/advanced/
- category: GraphicalInterface
  description: Specialized clinical queries interface with pre-defined search filters
    for clinical studies, systematic reviews, and medical genetics
  format: http
  id: pubmed.clinical.queries
  name: PubMed Clinical Queries
  original_source:
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://pubmed.ncbi.nlm.nih.gov/clinical/
- category: DocumentationProduct
  description: PubMed DTD documentation with annotations and examples for all XML
    elements and attributes
  format: http
  id: pubmed.dtd
  name: PubMed DTD Documentation
  original_source:
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://dtd.nlm.nih.gov/ncbi/pubmed/doc/out/250101/index.html
- category: GraphProduct
  description: The SPOKE knowledge graph containing nodes and edges from multiple
    biomedical data sources.
  format: http
  id: spoke.graph
  name: SPOKE Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: atc
  - relation_type: prov:hadPrimarySource
    source: bgee
  - relation_type: prov:hadPrimarySource
    source: bindingdb
  - relation_type: prov:hadPrimarySource
    source: biogrid
  - relation_type: prov:hadPrimarySource
    source: bioplex
  - relation_type: prov:hadPrimarySource
    source: bv-brc
  - relation_type: prov:hadPrimarySource
    source: cdc-places
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: civic
  - relation_type: prov:hadPrimarySource
    source: cl
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: cosmic
  - relation_type: prov:hadPrimarySource
    source: dailymed
  - relation_type: prov:hadPrimarySource
    source: diseases
  - relation_type: prov:hadPrimarySource
    source: doid
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: drugcentral
  - relation_type: prov:hadPrimarySource
    source: ec
  - relation_type: prov:hadPrimarySource
    source: epa-ucmr
  - relation_type: prov:hadPrimarySource
    source: fideo
  - relation_type: prov:hadPrimarySource
    source: foodb
  - relation_type: prov:hadPrimarySource
    source: foodon
  - relation_type: prov:hadPrimarySource
    source: gdsc
  - relation_type: prov:hadPrimarySource
    source: geonames
  - relation_type: prov:hadPrimarySource
    source: ghr
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: gwascatalog
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: hpa
  - relation_type: prov:hadPrimarySource
    source: intact
  - relation_type: prov:hadPrimarySource
    source: interpro
  - relation_type: prov:hadPrimarySource
    source: kegg
  - relation_type: prov:hadPrimarySource
    source: lincs-l1000
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: metacyc
  - relation_type: prov:hadPrimarySource
    source: mirbase
  - relation_type: prov:hadPrimarySource
    source: mirdb
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: opentargets
  - relation_type: prov:hadPrimarySource
    source: pathophenodb
  - relation_type: prov:hadPrimarySource
    source: pathwaycommons
  - relation_type: prov:hadPrimarySource
    source: pfam
  - relation_type: prov:hadPrimarySource
    source: pid
  - relation_type: prov:hadPrimarySource
    source: protcid
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: sider
  - relation_type: prov:hadPrimarySource
    source: spoke
  - relation_type: prov:hadPrimarySource
    source: stitch
  - relation_type: prov:hadPrimarySource
    source: string
  - relation_type: prov:hadPrimarySource
    source: tflink
  - relation_type: prov:hadPrimarySource
    source: uberon
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: who
  - relation_type: prov:hadPrimarySource
    source: wikipathways
  product_url: https://spoke.ucsf.edu/data-tools
- category: ProcessProduct
  description: INDRA CoGEx is a graph database integrating causal relations, ontological
    relations, properties, and data, assembled at scale automatically from the scientific
    literature and structured sources. This is the code to build the graph.
  format: python
  id: indra.cogex.code
  name: INDRA CoGEx Build Code
  original_source:
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: sider
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: wikipathways
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: nihreporter
  - relation_type: prov:hadPrimarySource
    source: disgenet
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: gwascatalog
  - relation_type: prov:hadPrimarySource
    source: cellmarker
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: bgee
  - relation_type: prov:hadPrimarySource
    source: ccle
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: indra
  product_url: https://github.com/gyorilab/indra_cogex
- category: Product
  description: Literature references from PubMed automatically associated with genes
  format: http
  id: genecards.literature
  name: GeneCards Literature References
  original_source:
  - relation_type: prov:hadPrimarySource
    source: genecards
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://www.genecards.org/
  warnings:
  - The site returns HTTP 403 to automated clients (2026-03-30 and 2026-11-24), so
    this URL has not been confirmed by an automated check.
- category: Product
  description: Co-occurrence database generated from public PubMed abstracts with
    entity normalization for Biolink-relevant biomedical concepts
  format: mixed
  id: omnicorp.cooccurrence
  name: OmniCorp Co-occurrence Data
  original_source:
  - relation_type: prov:hadPrimarySource
    source: omnicorp
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://github.com/NCATSTranslator/Translator-All/wiki/OmniCorp
  secondary_source:
  - relation_type: prov:used
    source: biolink
- category: ProgrammingInterface
  description: API behavior documented for adding co-occurrence counts and literature
    co-occurrence edges to TRAPI messages
  format: http
  id: omnicorp.api
  name: OmniCorp API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: omnicorp
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://github.com/NCATSTranslator/Translator-All/wiki/OmniCorp
  secondary_source:
  - relation_type: prov:used
    source: biolink
  warnings:
  - The registry points to the Translator wiki documentation; checked RENCI OmniCorp
    service URLs were unavailable or had certificate issues on 2026-06-02.
- category: GraphProduct
  description: Anti-tumor biomaterial knowledge graph constructed from biomedicine
    literature, containing structured relationships among anti-tumor entities extracted
    through entity recognition, sentence simplification, triple extraction, and predicate
    mapping.
  format: mixed
  id: atom.kg
  name: ATOM Knowledge Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: atom
  - relation_type: prov:wasDerivedFrom
    source: pubmed
  product_url: https://doi.org/10.1109/BIBM47256.2019.8983062
  warnings:
  - File was not able to be retrieved when checked on 2026-03-30_ HTTP 418 error when
    accessing file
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
- category: Product
  compression: gzip
  description: Links between MedGen concepts and PubMed articles with gzip compression
  format: txt
  id: medgen.pubmed-links
  name: MedGen PubMed Links
  original_source:
  - relation_type: prov:hadPrimarySource
    source: medgen
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_file_size: 85609755
  product_url: https://ftp.ncbi.nlm.nih.gov/pub/medgen/medgen_pubmed_lnk.txt.gz
- category: ProcessProduct
  description: Natural language processing pipeline for constructing anti-tumor biomaterial
    knowledge graphs from unstructured biomedicine literature, implementing entity
    recognition, sentence simplification, triple extraction, and predicate mapping
    processes.
  format: mixed
  id: atom.pipeline
  name: ATOM Construction Pipeline
  original_source:
  - relation_type: prov:hadPrimarySource
    source: atom
  - relation_type: prov:wasDerivedFrom
    source: pubmed
  product_url: https://doi.org/10.1109/BIBM47256.2019.8983062
  warnings:
  - File was not able to be retrieved when checked on 2026-03-30_ HTTP 418 error when
    accessing file
- category: GraphicalInterface
  description: FORUM web application interface for semantic metabolomics exploration
  format: http
  id: forum.webapp
  name: FORUM Web Application
  original_source:
  - relation_type: prov:hadPrimarySource
    source: forum
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://forum-webapp.semantic-metabolomics.fr/
- category: ProgrammingInterface
  description: FORUM REST API for programmatic access to chemical-disease associations
  format: http
  id: forum.api
  name: FORUM API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: forum
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://forum-webapp.semantic-metabolomics.fr/#/openapi-documentation
- category: DocumentationProduct
  description: FORUM VoID (Vocabulary of Interlinked Datasets) metadata describing
    the knowledge graph structure
  format: ttl
  id: forum.void
  name: FORUM VoID Metadata
  original_source:
  - relation_type: prov:hadPrimarySource
    source: forum
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_file_size: 96461
  product_url: https://forum.semantic-metabolomics.fr/.well-known/void
- category: GraphProduct
  description: Text-mined biomedical knowledge graph of gene–disease–drug relationships
    (semantic themes)
  format: http
  id: gnbr.graph
  name: GNBR graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: gnbr
  - relation_type: prov:hadPrimarySource
    source: pubtator
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://zenodo.org/records/3459420
- category: Product
  description: Version 6 JSON file containing literature metadata for the HALD corpus.
  format: json
  id: hald.literature-info.json
  latest_version: v6
  name: HALD Literature Info
  original_source:
  - relation_type: prov:hadPrimarySource
    source: hald
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_file_size: 854292307
  product_url: https://ndownloader.figshare.com/files/43612512
- category: Product
  description: Version 6 JSON file containing entity-level metadata extracted for
    HALD.
  format: json
  id: hald.entity-info.json
  latest_version: v6
  name: HALD Entity Info
  original_source:
  - relation_type: prov:hadPrimarySource
    source: hald
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_file_size: 296732271
  product_url: https://ndownloader.figshare.com/files/43612509
- category: GraphProduct
  description: Version 6 JSON file containing relation triples extracted for HALD.
  format: json
  id: hald.relation-info.json
  latest_version: v6
  name: HALD Relation Info
  original_source:
  - relation_type: prov:hadPrimarySource
    source: hald
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_file_size: 98203237
  product_url: https://ndownloader.figshare.com/files/43612506
- category: Product
  description: Version 6 JSON file containing aging biomarker records from HALD.
  format: json
  id: hald.aging-biomarkers.json
  latest_version: v6
  name: HALD Aging Biomarkers
  original_source:
  - relation_type: prov:hadPrimarySource
    source: hald
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_file_size: 1199321
  product_url: https://ndownloader.figshare.com/files/43612503
- category: Product
  description: Version 6 JSON file containing longevity biomarker records from HALD.
  format: json
  id: hald.longevity-biomarkers.json
  latest_version: v6
  name: HALD Longevity Biomarkers
  original_source:
  - relation_type: prov:hadPrimarySource
    source: hald
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_file_size: 339386
  product_url: https://ndownloader.figshare.com/files/43612497
- category: Product
  description: Version 6 CSV file containing entity rows for loading HALD into Neo4j.
  format: csv
  id: hald.entities.csv
  latest_version: v6
  name: HALD Neo4j Entities
  original_source:
  - relation_type: prov:hadPrimarySource
    source: hald
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_file_size: 239792
  product_url: https://ndownloader.figshare.com/files/43612494
- category: Product
  description: Version 6 CSV file containing relationship rows for loading HALD into
    Neo4j.
  format: csv
  id: hald.roles.csv
  latest_version: v6
  name: HALD Neo4j Roles
  original_source:
  - relation_type: prov:hadPrimarySource
    source: hald
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_file_size: 5077672
  product_url: https://ndownloader.figshare.com/files/43612500
- category: GraphicalInterface
  description: Interactive web interface for searching, browsing, and exploring HALD.
  format: http
  id: hald.browser
  name: HALD Web Interface
  original_source:
  - relation_type: prov:hadPrimarySource
    source: hald
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://bis.zju.edu.cn/hald
- category: GraphicalInterface
  description: Biomedical Knowledge Discovery Engine. Interface for iKraph with search,
    visualization, and exploration capabilities.
  format: http
  id: ikraph.site
  name: BioKDE
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ikraph
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://biokde.insilicom.com/
- category: ProcessProduct
  description: Code for named entity recognition, relation extraction, and drug repurposing
    in assembly and analysis of iKraph
  format: mixed
  id: ikraph.code
  license:
    id: https://www.gnu.org/licenses/gpl-3.0.en.html
    label: GPL-3
  name: iKraph Code
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ikraph
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://github.com/myinsilicom/iKraph
  repository: https://github.com/myinsilicom/iKraph
- category: GraphProduct
  compression: targz
  description: Graph metadata for iKraph, including a list of relations, entity type-specific
    metadata, data sources, and drug repurposing predictions.
  format: json
  id: ikraph.graph
  name: iKraph graph metadata
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ikraph
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_file_size: 61183533
  product_url: https://zenodo.org/records/14851275/files/data.tar.gz?download=1
- category: GraphProduct
  compression: targz
  description: Complete graph data for iKraph with all entities and relations extracted
    from PubMed abstracts
  format: mixed
  id: ikraph.graphdata
  name: iKraph graph data
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ikraph
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_file_size: 1440676039
  product_url: https://zenodo.org/records/14851275/files/iKraph_full.tar.gz?download=1
- category: GraphicalInterface
  description: Graphical interface for MedKG
  format: http
  id: medkg.site
  name: MedKG Site
  original_source:
  - relation_type: prov:hadPrimarySource
    source: medkg
  - relation_type: prov:hadPrimarySource
    source: mondo
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: uberon
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: hmdb
  - relation_type: prov:hadPrimarySource
    source: ttd
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: hgnc
  - relation_type: prov:hadPrimarySource
    source: doid
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: gwascatalog
  - relation_type: prov:hadPrimarySource
    source: snomedct
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: http://pitools.niper.ac.in/medkg/
- category: GraphicalInterface
  description: Public web interface for querying and exploring ReproTox-KG relationships.
  format: http
  id: reprotox-kg.portal
  name: ReproTox-KG Explorer
  original_source:
  - relation_type: prov:hadPrimarySource
    source: reprotox-kg
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pubchem
  product_url: https://maayanlab.cloud/reprotox-kg
- category: Product
  description: Downloads page listing the ReproTox-KG graph serializations and supporting
    tables (gene susceptibility scores, predicted placental crossing, birth defect
    frequencies, phenotype lists, and topology measures).
  format: http
  id: reprotox-kg.data
  name: ReproTox-KG Downloads
  original_source:
  - relation_type: prov:hadPrimarySource
    source: reprotox-kg
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pubchem
  product_url: https://maayanlab.cloud/reprotox-kg/downloads
- category: DocumentationProduct
  description: Translator wiki page describing SuppKG scope and example supplement-disease
    relationships.
  format: http
  id: suppkg.docs
  name: SuppKG Documentation
  original_source:
  - relation_type: prov:hadPrimarySource
    source: suppkg
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://github.com/NCATSTranslator/Translator-All/wiki/SuppKG
- category: ProcessProduct
  description: SuppKG directory in the SemRep_DS repository, holding the SuppKG graph
    files and a README describing their node and edge structure.
  format: http
  id: suppkg.source-data
  name: SuppKG Source Data Repository
  original_source:
  - relation_type: prov:hadPrimarySource
    source: suppkg
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: umls
  - relation_type: prov:hadPrimarySource
    source: idisk
  product_url: https://github.com/zhang-informatics/SemRep_DS/tree/main/SuppKG
- category: GraphProduct
  description: Weighted heterogeneous knowledge graph extracted from MEDLINE corpus
    containing 1,179 tumors, 2,550 biomarkers, 1,806 drugs, and 756 ADRs with 139,254
    relationship edges (Tumor-Biomarker, Tumor-Drug, Tumor-ADR, Drug-Biomarker, Drug-ADR,
    Biomarker-ADR). Includes correlation weights calculated using naive Bayesian model.
  format: mixed
  id: tbkg.data
  name: TBKG Knowledge Graph Data
  original_source:
  - relation_type: prov:hadPrimarySource
    source: tbkg
  - relation_type: prov:wasDerivedFrom
    source: pubmed
  product_url: https://www.frontiersin.org/articles/10.3389/fgene.2020.625659/full#supplementary-material
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: umls
- category: Product
  description: Clinical validation dataset with calculated ADRs for osimertinib ranked
    by importance, biomarker pathways explaining drug-ADR relationships, and clinical
    data from 8 lung adenocarcinoma patients. Model achieved Kappa=0.68 concordance
    with official manual and 0.81 three-fold cross-validation accuracy.
  format: mixed
  id: tbkg.osimertinib_case_study
  name: TBKG Osimertinib ADR Case Study Data
  original_source:
  - relation_type: prov:hadPrimarySource
    source: tbkg
  - relation_type: prov:wasDerivedFrom
    source: pubmed
  product_url: https://www.frontiersin.org/articles/10.3389/fgene.2020.625659/full#supplementary-material
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: umls
- category: Product
  description: Raw format target information including all TTD target data
  format: txt
  id: ttd.targets-raw
  name: TTD Targets Information
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ttd
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://idrblab.net/ttd/sites/default/files/ttd_download/P1-01-TTD_target_download.txt
  warnings:
  - File was not able to be retrieved when checked on 2025-10-29_ Error connecting
    to URL_ ('Connection aborted.', ConnectionResetError(104, 'Connection reset by
    peer'))
- category: Product
  description: Drug to disease mapping with ICD identifiers
  format: txt
  id: ttd.drug-disease
  name: Drug-Disease Mapping
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ttd
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://idrblab.net/ttd/sites/default/files/ttd_download/P1-05-Drug_disease.txt
  warnings:
  - File was not able to be retrieved when checked on 2025-10-30_ Error connecting
    to URL_ ('Connection aborted.', ConnectionResetError(104, 'Connection reset by
    peer'))
- category: Product
  description: Target to disease mapping with ICD identifiers
  format: txt
  id: ttd.target-disease
  name: Target-Disease Mapping
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ttd
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://idrblab.net/ttd/sites/default/files/ttd_download/P1-06-Target_disease.txt
  warnings:
  - File was not able to be retrieved when checked on 2025-10-31_ Error connecting
    to URL_ ('Connection aborted.', ConnectionResetError(104, 'Connection reset by
    peer'))
- category: Product
  description: Target to drug mapping with mode of action information
  format: csv
  id: ttd.target-drug
  name: Target-Drug Mapping
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ttd
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://idrblab.net/ttd/sites/default/files/ttd_download/P1-07-Drug-TargetMapping.xlsx
  warnings:
  - File was not able to be retrieved when checked on 2025-10-31_ Error connecting
    to URL_ ('Connection aborted.', ConnectionResetError(104, 'Connection reset by
    peer'))
- category: Product
  description: Biomarker to disease mapping with ICD identifiers
  format: txt
  id: ttd.biomarker-disease
  name: Biomarker-Disease Mapping
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ttd
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://idrblab.net/ttd/sites/default/files/ttd_download/P1-08-Biomarker_disease.txt
  warnings:
  - File was not able to be retrieved when checked on 2025-10-31_ Error connecting
    to URL_ ('Connection aborted.', ConnectionResetError(104, 'Connection reset by
    peer'))
- category: Product
  description: Target to compound mapping with experimental activity data
  format: txt
  id: ttd.target-compound
  name: Target-Compound Activity Data
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ttd
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://idrblab.net/ttd/sites/default/files/ttd_download/P1-09-Target_compound_activity.txt
  warnings:
  - File was not able to be retrieved when checked on 2025-10-31_ Error connecting
    to URL_ ('Connection aborted.', ConnectionResetError(104, 'Connection reset by
    peer'))
- category: GraphicalInterface
  description: Graphical interface for GLKB
  format: http
  id: glkb.site
  name: GLKB Site
  original_source:
  - relation_type: prov:hadPrimarySource
    source: glkb
  product_url: https://glkb.org/
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: pubmed
- category: ProgrammingInterface
  connection_url: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/
  description: Entrez Programming Utilities (E-utilities), a set of server-side programs
    (EInfo, ESearch, ESummary, EFetch, ELink, EPost, EGQuery, ESpell, ECitMatch) with
    a fixed URL syntax for searching, linking and retrieving records from the 38 Entrez
    databases. Results are returned as XML, with JSON available for several utilities.
  format: mixed
  id: entrez.eutils
  name: Entrez E-utilities
  original_source:
  - relation_type: prov:hadPrimarySource
    source: entrez
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pmc
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: refseq
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: clinvar
  - relation_type: prov:hadPrimarySource
    source: dbsnp
  - relation_type: prov:hadPrimarySource
    source: dbvar
  - relation_type: prov:hadPrimarySource
    source: dbgap
  - relation_type: prov:hadPrimarySource
    source: medgen
  - relation_type: prov:hadPrimarySource
    source: gtr
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: gene-expression-omnibus
  - relation_type: prov:hadPrimarySource
    source: sra
  - relation_type: prov:hadPrimarySource
    source: cdd
  - relation_type: prov:hadPrimarySource
    source: genbank
  - relation_type: prov:hadPrimarySource
    source: ncbi-protein
  - relation_type: prov:hadPrimarySource
    source: bioproject
  - relation_type: prov:hadPrimarySource
    source: biosample
  product_url: https://www.ncbi.nlm.nih.gov/books/NBK25501/
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: pubmed
  - relation_type: prov:wasInformedBy
    source: ncbigene
  - relation_type: prov:wasInformedBy
    source: ncbitaxon
- category: Product
  description: Downloadable dataset of dietary restriction-related genes
  format: csv
  id: gendr.data
  latest_version: Build 4
  name: GenDR Data Download
  original_source:
  - relation_type: prov:hadPrimarySource
    source: gendr
  product_file_size: 8209
  product_url: https://hagr.ageing-map.org/diet/dataset.zip
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: pubmed
  - relation_type: prov:wasInformedBy
    source: ncbigene
- category: Product
  description: Excel spreadsheet of dietary-restriction gene expression signatures
    from the HAGR meta-analysis of dietary restriction in mammals
  format: http
  id: gendr.expression-signatures
  name: GenDR Dietary Restriction Expression Signatures
  original_source:
  - relation_type: prov:hadPrimarySource
    source: gendr
  product_file_size: 49152
  product_url: https://hagr.ageing-map.org/diet/TableS2.xls
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: pubmed
- category: GraphicalInterface
  description: Web interface for searching and retrieving variant information from
    35+ million PubMed articles with autocomplete, filtering, and entity highlighting
  format: http
  id: litvar.web_interface
  name: LitVar Web Interface
  original_source:
  - relation_type: prov:hadPrimarySource
    source: litvar
  product_url: https://www.ncbi.nlm.nih.gov/research/litvar2/
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: clingen
  - relation_type: prov:wasInformedBy
    source: clinvar
  - relation_type: prov:wasInformedBy
    source: dbsnp
  - relation_type: prov:wasDerivedFrom
    source: pmc
  - relation_type: prov:wasDerivedFrom
    source: pubmed
  - relation_type: prov:used
    source: pubtator
- category: ProgrammingInterface
  description: RESTful API providing programmatic access to variant summaries, publications,
    search, and gene-level variant queries
  format: http
  id: litvar.api
  name: LitVar API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: litvar
  product_url: https://www.ncbi.nlm.nih.gov/research/litvar2-api/
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: clingen
  - relation_type: prov:wasInformedBy
    source: clinvar
  - relation_type: prov:wasInformedBy
    source: dbsnp
  - relation_type: prov:wasDerivedFrom
    source: pmc
  - relation_type: prov:wasDerivedFrom
    source: pubmed
  - relation_type: prov:used
    source: pubtator
- category: GraphProduct
  description: RDF knowledge graph materialized by the MetaBoKG workflow from public
    metabolomics repository outputs, GNPS molecular-networking jobs, annotation evidence,
    sample metadata, and environmental and taxonomic context. The repository documents
    generated per-job Turtle files under mapping/kg and loading into Virtuoso named
    graphs.
  format: mixed
  id: metabokg.graph
  latest_version: arXiv v1 demonstration
  name: MetaboKG RDF Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: metabokg
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pmc
  - relation_type: prov:hadPrimarySource
    source: gnps
  - relation_type: prov:hadPrimarySource
    source: massive
  - relation_type: prov:hadPrimarySource
    source: redu
  product_url: https://github.com/HolobiomicsLab/MetaBoKG
  secondary_source:
  - relation_type: prov:used
    source: ms
  - relation_type: prov:used
    source: chebi
  - relation_type: prov:used
    source: ncbitaxon
  - relation_type: prov:used
    source: envo
  - relation_type: prov:used
    source: ncit
  - relation_type: prov:used
    source: uberon
  - relation_type: prov:used
    source: chmo
  - relation_type: prov:used
    source: sio
  - relation_type: prov:used
    source: prov-o
  - relation_type: prov:used
    source: dcat
  - relation_type: prov:used
    source: afo
  warnings:
  - No static public graph release or hosted endpoint was available in the GitHub
    repository when curated on 2026-06-02; the repository documents local Turtle materialization
    and Virtuoso loading.
- category: Product
  description: dbPTM downloads for experimental and putative PTM sites, benchmark
    datasets, and cancer proteomics datasets, with PTM records mapped to UniProtKB
    protein entries and linked to literature evidence.
  format: tsv
  id: dbptm.downloads
  name: dbPTM Download Datasets
  original_source:
  - relation_type: prov:hadPrimarySource
    source: dbptm
  product_url: https://biomics.lab.nycu.edu.tw/dbPTM/download.php
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: pubmed
  - relation_type: prov:wasDerivedFrom
    source: uniprot
- category: Product
  description: Tab-delimited dbSNO 3.0 S-nitrosylation dataset containing UniProt
    identifiers, organisms, positions, and sequence context for manually curated and
    experimentally identified S-nitrosylated peptides.
  format: tsv
  id: dbsno.downloads
  name: dbSNO Download Dataset
  original_source:
  - relation_type: prov:hadPrimarySource
    source: dbsno
  product_url: https://biomics.lab.nycu.edu.tw/dbSNO/download.php
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: pubmed
  - relation_type: prov:wasDerivedFrom
    source: uniprot
  warnings:
  - 'File was not able to be retrieved when checked on 2026-12-16: HTTP 500 error
    when accessing file'
  - 'File was not able to be retrieved when checked on 2026-06-27: HTTP 500 error
    when accessing file. The dbSNO 3.0 download page (download.php) renders its page
    shell but the server errors before emitting download links; the rest of the site
    (index.php, statistics.php) is live (200).'
  - 'File was not able to be retrieved when checked on 2026-12-16: Timeout connecting
    to URL'
  - 'File was not able to be retrieved when checked on 2026-12-17: HTTP 500 error
    when accessing file'
- category: Product
  description: Phospho.ELM version 9.0 dataset request page for phosphorylation instances
    with accessions, sequences, residue positions, phosphorylated residues, PubMed
    identifiers, upstream kinases, evidence source class, species, and entry dates.
  format: mixed
  id: phosphoelm.dataset
  license:
    id: http://phospho.elm.eu.org/dumps/Phospho.Elm_AcademicLicense.pdf
    label: Phospho.ELM Academic License
  name: Phospho.ELM Dataset
  original_source:
  - relation_type: prov:hadPrimarySource
    source: phosphoelm
  product_url: http://phospho.elm.eu.org/dataset.html
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: ensembl
  - relation_type: prov:wasDerivedFrom
    source: pubmed
  - relation_type: prov:wasDerivedFrom
    source: uniprot
  warnings: []
- category: GraphicalInterface
  description: RLIMS-P web portal for searching phosphorylation information by keywords,
    organisms, date range, and PubMed identifiers, with extracted kinase, substrate,
    site, evidence text, and downloadable results.
  format: http
  id: rlims-p.portal
  name: RLIMS-P Web Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: rlims-p
  product_url: https://research.bioinformatics.udel.edu/text_mining/rlimsp2/
  secondary_source:
  - relation_type: prov:used
    source: pubmed
- category: ProcessProduct
  description: Rule-based text-mining service for extracting protein phosphorylation
    events, including kinase, substrate, phosphorylation site, and textual evidence,
    from PubMed abstracts and selected literature corpora.
  format: http
  id: rlims-p.text-mining-service
  name: RLIMS-P Text-Mining Service
  original_source:
  - relation_type: prov:hadPrimarySource
    source: rlims-p
  product_url: https://research.bioinformatics.udel.edu/text_mining/rlimsp2/
  secondary_source:
  - relation_type: prov:used
    source: pubmed
- category: GraphProduct
  description: Source CSV tables for AcuKG, including acupoint therapeutic actions,
    indications, anatomy relationships, clinical trial links, and PubMed links.
  edge_count: 11527
  format: csv
  id: acukg.csv
  name: AcuKG CSV tables
  node_count: 1839
  original_source:
  - relation_type: prov:hadPrimarySource
    source: acukg
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: who
  - relation_type: prov:used
    source: mesh
  - relation_type: prov:used
    source: uberon
  - relation_type: prov:used
    source: snomedct
  product_url: https://github.com/yimingli99/AcuKG-Knowledge-graph-for-medical-acupuncture/tree/main/AcuKG
- category: GraphProduct
  description: RDF Turtle representation of AcuKG relationship tables.
  edge_count: 11527
  format: ttl
  id: acukg.rdf
  name: AcuKG RDF Turtle files
  node_count: 1839
  original_source:
  - relation_type: prov:hadPrimarySource
    source: acukg
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: who
  - relation_type: prov:used
    source: mesh
  - relation_type: prov:used
    source: uberon
  - relation_type: prov:used
    source: snomedct
  product_url: https://github.com/yimingli99/AcuKG-Knowledge-graph-for-medical-acupuncture/tree/main/AcuKG_RDF
- category: GraphProduct
  description: JSON representation of AcuKG relationship tables.
  edge_count: 11527
  format: json
  id: acukg.json
  name: AcuKG JSON files
  node_count: 1839
  original_source:
  - relation_type: prov:hadPrimarySource
    source: acukg
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: who
  - relation_type: prov:used
    source: mesh
  - relation_type: prov:used
    source: uberon
  - relation_type: prov:used
    source: snomedct
  product_url: https://github.com/yimingli99/AcuKG-Knowledge-graph-for-medical-acupuncture/tree/main/AcuKG_json
- category: GraphicalInterface
  description: Web interface that allows searching, browsing, and exploring food compounds
    and their properties.
  format: http
  id: foodb.web
  name: FooDB Web Interface
  original_source:
  - relation_type: prov:hadPrimarySource
    source: foodb
  product_url: https://foodb.ca/
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: hmdb
  - relation_type: prov:wasInformedBy
    source: pubchem
  - relation_type: prov:wasInformedBy
    source: chebi
  - relation_type: prov:wasInformedBy
    source: kegg
  - relation_type: prov:wasInformedBy
    source: ncbitaxon
  - relation_type: prov:wasInformedBy
    source: pubmed
  - relation_type: prov:wasInformedBy
    source: itis
  - relation_type: prov:wasInformedBy
    source: wikipedia
  - relation_type: prov:wasInformedBy
    source: wikispecies
- category: Product
  compression: targz
  description: Complete FooDB database in CSV format
  format: csv
  id: foodb.data.csv
  name: FooDB CSV Data
  original_source:
  - relation_type: prov:hadPrimarySource
    source: foodb
  product_file_size: 998314299
  product_url: https://foodb.ca/public/system/downloads/foodb_2020_4_7_csv.tar.gz
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: hmdb
  - relation_type: prov:wasInformedBy
    source: pubchem
  - relation_type: prov:wasInformedBy
    source: chebi
  - relation_type: prov:wasInformedBy
    source: kegg
  - relation_type: prov:wasInformedBy
    source: ncbitaxon
  - relation_type: prov:wasInformedBy
    source: pubmed
  - relation_type: prov:wasInformedBy
    source: itis
  - relation_type: prov:wasInformedBy
    source: wikipedia
  - relation_type: prov:wasInformedBy
    source: wikispecies
- category: Product
  compression: targz
  description: Complete FooDB database in XML format
  format: xml
  id: foodb.data.xml
  name: FooDB XML Data
  original_source:
  - relation_type: prov:hadPrimarySource
    source: foodb
  product_file_size: 6731854848
  product_url: https://foodb.ca/public/system/downloads/foodb_2020_4_7_xml.tar.gz
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: hmdb
  - relation_type: prov:wasInformedBy
    source: pubchem
  - relation_type: prov:wasInformedBy
    source: chebi
  - relation_type: prov:wasInformedBy
    source: kegg
  - relation_type: prov:wasInformedBy
    source: ncbitaxon
  - relation_type: prov:wasInformedBy
    source: pubmed
  - relation_type: prov:wasInformedBy
    source: itis
  - relation_type: prov:wasInformedBy
    source: wikipedia
  - relation_type: prov:wasInformedBy
    source: wikispecies
- category: Product
  compression: zip
  description: Complete FooDB database in JSON format
  format: json
  id: foodb.data.json
  name: FooDB JSON Data
  original_source:
  - relation_type: prov:hadPrimarySource
    source: foodb
  product_file_size: 90852659
  product_url: https://foodb.ca/public/system/downloads/foodb_2020_04_07_json.zip
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: hmdb
  - relation_type: prov:wasInformedBy
    source: pubchem
  - relation_type: prov:wasInformedBy
    source: chebi
  - relation_type: prov:wasInformedBy
    source: kegg
  - relation_type: prov:wasInformedBy
    source: ncbitaxon
  - relation_type: prov:wasInformedBy
    source: pubmed
  - relation_type: prov:wasInformedBy
    source: itis
  - relation_type: prov:wasInformedBy
    source: wikipedia
  - relation_type: prov:wasInformedBy
    source: wikispecies
- category: Product
  compression: targz
  description: Complete FooDB database as MySQL dump
  format: mysql
  id: foodb.data.mysql
  name: FooDB MySQL Dump
  original_source:
  - relation_type: prov:hadPrimarySource
    source: foodb
  product_file_size: 180900659
  product_url: https://foodb.ca/public/system/downloads/foodb_2020_4_7_mysql.tar.gz
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: hmdb
  - relation_type: prov:wasInformedBy
    source: pubchem
  - relation_type: prov:wasInformedBy
    source: chebi
  - relation_type: prov:wasInformedBy
    source: kegg
  - relation_type: prov:wasInformedBy
    source: ncbitaxon
  - relation_type: prov:wasInformedBy
    source: pubmed
  - relation_type: prov:wasInformedBy
    source: itis
  - relation_type: prov:wasInformedBy
    source: wikipedia
  - relation_type: prov:wasInformedBy
    source: wikispecies
- category: GraphProduct
  description: Immune cell type-specific node and relationship CSV files for ICKG,
    including T cell, NK cell, and B cell graph exports.
  format: csv
  id: ickg.graph-data
  name: ICKG graph data
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ickg
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://github.com/KChen-lab/immune-knowledgegraph.github.io/tree/main/data
- category: GraphProduct
  description: Multilayer epilepsy knowledge graph generated by the myAURA data processing
    workflow from biomedical, clinical, literature, and patient-centered data sources.
  format: mixed
  id: myaura.graph
  name: myAURA epilepsy knowledge graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: myaura
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: web-of-science
  product_url: https://github.com/cns-iu/myaura
- category: GraphicalInterface
  description: Web-based interface for searching and browsing comprehensive gene-centric
    information integrating data from over 200 sources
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
- category: GraphProduct
  description: Public SPARQL endpoint (OpenLink Virtuoso) providing query access to
    the complete FORUM knowledge graph. The former credentialed FTP tarball dump (2021)
    is no longer published; the SPARQL endpoint is the current canonical access point
    for the full RDF graph.
  format: http
  id: forum.graph.dump
  name: FORUM Knowledge Graph SPARQL Endpoint
  original_source:
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: cheminf
  - relation_type: prov:hadPrimarySource
    source: chemont
  - relation_type: prov:hadPrimarySource
    source: cito
  - relation_type: prov:hadPrimarySource
    source: dc
  - relation_type: prov:hadPrimarySource
    source: fabio
  - relation_type: prov:hadPrimarySource
    source: forum
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: skos
  product_url: https://forum.semantic-metabolomics.fr/sparql
- category: GraphProduct
  description: Merged KG with ontology-grounded KG and literature-based graph as TSV
    file
  format: tsv
  id: np-kg.graph.tsv
  name: NP-KG TSV
  original_source:
  - relation_type: prov:hadPrimarySource
    source: np-kg
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: cl
  - relation_type: prov:hadPrimarySource
    source: clo
  - relation_type: prov:hadPrimarySource
    source: dideo
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: indra
  - relation_type: prov:hadPrimarySource
    source: mondo
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: oae
  - relation_type: prov:hadPrimarySource
    source: pato
  - relation_type: prov:hadPrimarySource
    source: pheknowlator
  - relation_type: prov:hadPrimarySource
    source: pmc
  - relation_type: prov:hadPrimarySource
    source: pr
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pw
  - relation_type: prov:hadPrimarySource
    source: ro
  - relation_type: prov:hadPrimarySource
    source: semrep
  - relation_type: prov:hadPrimarySource
    source: so
  - relation_type: prov:hadPrimarySource
    source: uberon
  product_file_size: 1074149258
  product_url: https://zenodo.org/records/12536780/files/NP-KG_v3.0.0.tsv?download=1
- category: GraphProduct
  description: Merged KG with ontology-grounded KG and literature-based graph as NetworkX
    multidigraph object
  dump_format: gpickle
  format: mixed
  id: np-kg.graph.networkx
  name: NP-KG gpickle
  original_source:
  - relation_type: prov:hadPrimarySource
    source: np-kg
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: cl
  - relation_type: prov:hadPrimarySource
    source: clo
  - relation_type: prov:hadPrimarySource
    source: dideo
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: indra
  - relation_type: prov:hadPrimarySource
    source: mondo
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: oae
  - relation_type: prov:hadPrimarySource
    source: pato
  - relation_type: prov:hadPrimarySource
    source: pheknowlator
  - relation_type: prov:hadPrimarySource
    source: pmc
  - relation_type: prov:hadPrimarySource
    source: pr
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pw
  - relation_type: prov:hadPrimarySource
    source: ro
  - relation_type: prov:hadPrimarySource
    source: semrep
  - relation_type: prov:hadPrimarySource
    source: so
  - relation_type: prov:hadPrimarySource
    source: uberon
  product_file_size: 936065236
  product_url: https://zenodo.org/records/12536780/files/NP-KG_v3.0.0.gpickle?download=1
- category: GraphProduct
  description: The NLM-CKN knowledge graph of cellular phenotypes. It is built from
    triple assertions (subject-predicate-object) that link single-cell genomics experimental
    data (from the CELLxGENE Census) and computationally derived NS-Forest marker
    genes to the Cell Ontology and other reference ontologies, augmented with literature-derived
    assertions from text mining/NLP. The graph is produced by the NLM-CKN ETL pipeline
    as an ArangoDB archive and served via the web application at https://nlm-ckn.org.
  format: http
  id: nlm-ckn.graph
  name: nlm-ckn-graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: nlm-ckn
  - relation_type: prov:hadPrimarySource
    source: cellxgene
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://nlm-ckn.org
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: cl
  - relation_type: prov:wasInfluencedBy
    source: uberon
  - relation_type: prov:wasInfluencedBy
    source: pato
  - relation_type: prov:wasInfluencedBy
    source: mondo
  - relation_type: prov:wasInfluencedBy
    source: hsapdv
- category: GraphProduct
  description: The SPOKE-OKN knowledge graph, an OKN-hosted RDF publication of the
    SPOKE biomedical and environmental health knowledge graph, served through FRINK
    query services.
  format: ttl
  id: spoke-okn.graph
  name: SPOKE-OKN Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: spoke-okn
  - relation_type: prov:wasDerivedFrom
    source: spoke
  product_url: https://spoke.ucsf.edu
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: bgee
  - relation_type: prov:wasInfluencedBy
    source: bindingdb
  - relation_type: prov:wasInfluencedBy
    source: bv-brc
  - relation_type: prov:wasInfluencedBy
    source: chembl
  - relation_type: prov:wasInfluencedBy
    source: civic
  - relation_type: prov:wasInfluencedBy
    source: cl
  - relation_type: prov:wasInfluencedBy
    source: clinicaltrialsgov
  - relation_type: prov:wasInfluencedBy
    source: diseases
  - relation_type: prov:wasInfluencedBy
    source: doid
  - relation_type: prov:wasInfluencedBy
    source: drugbank
  - relation_type: prov:wasInfluencedBy
    source: drugcentral
  - relation_type: prov:wasInfluencedBy
    source: foodb
  - relation_type: prov:wasInfluencedBy
    source: gdsc
  - relation_type: prov:wasInfluencedBy
    source: go
  - relation_type: prov:wasInfluencedBy
    source: gwascatalog
  - relation_type: prov:wasInfluencedBy
    source: hpa
  - relation_type: prov:wasInfluencedBy
    source: interpro
  - relation_type: prov:wasInfluencedBy
    source: kegg
  - relation_type: prov:wasInfluencedBy
    source: lincs-l1000
  - relation_type: prov:wasInfluencedBy
    source: mesh
  - relation_type: prov:wasInfluencedBy
    source: metacyc
  - relation_type: prov:wasInfluencedBy
    source: ncbigene
  - relation_type: prov:wasInfluencedBy
    source: ncbitaxon
  - relation_type: prov:wasInfluencedBy
    source: omim
  - relation_type: prov:wasInfluencedBy
    source: pathophenodb
  - relation_type: prov:wasInfluencedBy
    source: pfam
  - relation_type: prov:wasInfluencedBy
    source: pid
  - relation_type: prov:wasInfluencedBy
    source: protcid
  - relation_type: prov:wasInfluencedBy
    source: pubmed
  - relation_type: prov:wasInfluencedBy
    source: reactome
  - relation_type: prov:wasInfluencedBy
    source: sider
  - relation_type: prov:wasInfluencedBy
    source: string
  - relation_type: prov:wasInfluencedBy
    source: uberon
  - relation_type: prov:wasInfluencedBy
    source: uniprot
  - relation_type: prov:wasInfluencedBy
    source: wikipathways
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
  description: Project homepage for the PubMed Knowledge Graph, providing dataset
    documentation and download access.
  format: http
  id: pubmed-knowledge-graph.website
  name: PubMed Knowledge Graph Homepage
  original_source:
  - relation_type: prov:hadPrimarySource
    source: pubmed-knowledge-graph
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://pubmedkg.github.io/
- category: ProgrammingInterface
  description: REST API and MCP server over the production MicroMap Neo4j graph, with
    endpoints for taxa, diseases, metabolites, drugs, genes, proteins, pathways, biomarker
    signatures, papers, cross-feeding networks, provenance and graph traversal. Access
    requires a Graphomics API key. The API application code is in the open-source
    repository.
  format: http
  id: micromap.api
  is_neo4j: true
  is_public: false
  name: MicroMap API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: micromap
  - relation_type: prov:wasDerivedFrom
    source: ncbitaxon
  - relation_type: prov:wasDerivedFrom
    source: disbiome
  - relation_type: prov:wasDerivedFrom
    source: hmdb
  - relation_type: prov:wasDerivedFrom
    source: kegg
  - relation_type: prov:wasDerivedFrom
    source: chembl
  - relation_type: prov:wasDerivedFrom
    source: reactome
  - relation_type: prov:wasDerivedFrom
    source: pubchem
  - relation_type: prov:wasDerivedFrom
    source: pubmed
  - relation_type: prov:wasDerivedFrom
    source: semmeddb
  - relation_type: prov:wasDerivedFrom
    source: gutmdisorder
  - relation_type: prov:wasDerivedFrom
    source: bugsigdb
  - relation_type: prov:wasDerivedFrom
    source: gmrepo
  - relation_type: prov:wasDerivedFrom
    source: mbodymap
  product_url: https://www.graphomics.com/docs
- category: GraphicalInterface
  description: Europe PMC website for searching and reading life sciences literature,
    including abstracts, full text, preprints, patents and theses, with SciLite text-mined
    annotations and links to grants, data citations and database records.
  format: http
  id: europepmc.portal
  name: Europe PMC Website
  original_source:
  - relation_type: prov:hadPrimarySource
    source: europepmc
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pmc
  product_url: https://europepmc.org/
- category: ProgrammingInterface
  connection_url: https://www.ebi.ac.uk/europepmc/webservices/rest/search
  description: REST API for searching Europe PMC and retrieving article metadata,
    abstracts, open access full text (XML), references, citations and database cross-references.
  format: http
  id: europepmc.rest-api
  is_public: true
  name: Europe PMC Articles RESTful API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: europepmc
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pmc
  product_url: https://www.ebi.ac.uk/europepmc/webservices/rest/
- category: ProgrammingInterface
  connection_url: http://togows.org/
  description: REST API for retrieving entries, or individual fields of entries, from
    UniProt, ENA, DDBJ, NCBI Nucleotide, NCBI Gene, dbSNP, PubMed, PDB and KEGG (entry
    endpoint), and for searching UniProt, ENA, NCBI Nucleotide, dbSNP, PubMed, OMIM
    and PDB (search endpoint), with JSON, Turtle, XML, GFF or FASTA output.
  format: http
  id: togows.rest-api
  is_public: true
  name: TogoWS REST API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: togows
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: ena
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: dbsnp
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pdb
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: kegg
  - relation_type: prov:hadPrimarySource
    source: ddbj
  product_url: http://togows.org/help/
  warnings:
  - On 2026-10-03 PDB entry retrieval returned empty results, PDB search returned
    HTTP 500 and dbSNP entry retrieval returned HTTP 404; the other databases tested
    (UniProt, ENA, DDBJ, NCBI Nucleotide, NCBI Gene, PubMed, KEGG, OMIM search) responded
    normally.
- category: GraphicalInterface
  description: KLOCD web interface for searching its drug, chemical, gene expression
    dataset, disease, toxicant, literature, patent and organ-on-chip model sub-databases,
    built from PubMed, PubChem, TogoWS, UniChem, DrugBank, ChEMBL, ClinicalTrials.gov,
    AACT, the European Medicines Agency, CTD, NCBI GEO, openFDA and Disease Ontology,
    among other public sources.
  format: http
  id: klocd.portal
  name: KLOCD Web Interface
  original_source:
  - relation_type: prov:hadPrimarySource
    source: klocd
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: togows
  - relation_type: prov:hadPrimarySource
    source: unichem
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: aact
  - relation_type: prov:hadPrimarySource
    source: ema
  - relation_type: prov:hadPrimarySource
    source: ctd
  - relation_type: prov:hadPrimarySource
    source: gene-expression-omnibus
  - relation_type: prov:hadPrimarySource
    source: openfda
  - relation_type: prov:hadPrimarySource
    source: doid
  product_url: http://www.organchip.cn/
- category: Product
  compression: zip
  description: Database of publications linked to NIH-funded research projects
  format: csv
  id: nihreporter.publications
  name: NIH-Funded Publications Database
  original_source:
  - relation_type: prov:hadPrimarySource
    source: nihreporter
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pmc
  - relation_type: prov:wasDerivedFrom
    source: nih-era
  product_url: https://reporter.nih.gov/exporter/publications
- category: Product
  description: Database of publication link tables for NIH-funded research projects
  format: csv
  id: nihreporter.linktables
  name: NIH-Funded Publications Link Tables
  original_source:
  - relation_type: prov:hadPrimarySource
    source: nihreporter
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pmc
  - relation_type: prov:wasDerivedFrom
    source: nih-era
  product_url: https://reporter.nih.gov/exporter/linktables
- category: Product
  description: Web interface for searching and visualizing chemical-protein interactions
    across organisms
  format: http
  id: stitch.portal
  is_public: true
  name: STITCH Web Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: stitch
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: pdsp
  - relation_type: prov:hadPrimarySource
    source: pdb
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: matador
  - relation_type: prov:hadPrimarySource
    source: ttd
  - relation_type: prov:hadPrimarySource
    source: ctd
  - relation_type: prov:hadPrimarySource
    source: kegg
  - relation_type: prov:hadPrimarySource
    source: pid
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: biocyc
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pmc
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: nihreporter
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: string
  - relation_type: prov:hadPrimarySource
    source: glida
  product_url: http://stitch-db.org/
- category: Product
  description: Downloadable data files containing chemical-protein interaction networks
  format: tsv
  id: stitch.downloads
  is_public: true
  name: STITCH Data Downloads
  original_source:
  - relation_type: prov:hadPrimarySource
    source: stitch
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: pdsp
  - relation_type: prov:hadPrimarySource
    source: pdb
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: matador
  - relation_type: prov:hadPrimarySource
    source: ttd
  - relation_type: prov:hadPrimarySource
    source: ctd
  - relation_type: prov:hadPrimarySource
    source: kegg
  - relation_type: prov:hadPrimarySource
    source: pid
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: biocyc
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pmc
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: nihreporter
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: string
  - relation_type: prov:hadPrimarySource
    source: glida
  product_url: http://stitch-db.org/cgi/download.pl
- category: ProgrammingInterface
  description: API for programmatic access to STITCH chemical-protein interaction
    data
  format: http
  id: stitch.api
  is_public: true
  name: STITCH API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: stitch
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: pdsp
  - relation_type: prov:hadPrimarySource
    source: pdb
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: matador
  - relation_type: prov:hadPrimarySource
    source: ttd
  - relation_type: prov:hadPrimarySource
    source: ctd
  - relation_type: prov:hadPrimarySource
    source: kegg
  - relation_type: prov:hadPrimarySource
    source: pid
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: biocyc
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pmc
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: nihreporter
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: string
  - relation_type: prov:hadPrimarySource
    source: glida
  product_url: http://stitch-db.org/cgi/access.pl?footer_active_subpage=apis
- category: GraphicalInterface
  description: CACAO annotation competition platform (relaunched 2024), where students
    create and review GO annotations.
  format: http
  id: cacao.portal
  name: CACAO Platform
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cacao
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: eco
  product_url: https://cacao.wiki/
- category: Product
  description: GO annotations contributed by CACAO curators and distributed through
    the Gene Ontology and GOA (assigned_by CACAO); browsable in QuickGO.
  format: http
  id: cacao.go-annotations
  name: CACAO GO Annotations
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cacao
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: eco
  product_url: https://www.ebi.ac.uk/QuickGO/annotations?assignedBy=CACAO
- category: GraphicalInterface
  description: Archived GONUTS wiki category for the original CACAO competitions (2010-2020).
  format: http
  id: cacao.gowiki
  name: CACAO GO Wiki Page
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cacao
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: eco
  product_url: https://gowiki.tamu.edu/wiki/index.php/Category:CACAO
- category: ProgrammingInterface
  connection_url: https://gowiki.tamu.edu/wiki/api.php
  description: MediaWiki API endpoint for accessing CACAO and related GO Wiki content
    programmatically.
  format: http
  id: cacao.api
  is_public: true
  name: GONUTS MediaWiki API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cacao
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: eco
  product_url: https://gowiki.tamu.edu/wiki/api.php
- category: Product
  description: CSV format data files directory with additional data exports
  format: csv
  id: medgen.csv
  name: CSV Data Files
  original_source:
  - relation_type: prov:hadPrimarySource
    source: medgen
  - relation_type: prov:hadPrimarySource
    source: clinpgx
  - relation_type: prov:hadPrimarySource
    source: gard
  - relation_type: prov:hadPrimarySource
    source: ghr
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: medlineplus
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: mondo
  - relation_type: prov:hadPrimarySource
    source: ncit
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: ordo
  - relation_type: prov:hadPrimarySource
    source: orphanet
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: snomedct
  - relation_type: prov:hadPrimarySource
    source: sty
  - relation_type: prov:hadPrimarySource
    source: umls
  product_url: https://ftp.ncbi.nlm.nih.gov/pub/medgen/csv/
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
  description: Tab-delimited list of GeneReviews chapters with short name, chapter
    title, NCBI Bookshelf (NBK) id and PubMed id, updated weekly.
  format: tsv
  id: genereviews.titles
  name: GeneReviews Titles
  original_source:
  - relation_type: prov:hadPrimarySource
    source: genereviews
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_file_size: 21527
  product_url: https://ftp.ncbi.nlm.nih.gov/pub/GeneReviews/GRtitle_shortname_NBKid.txt
- category: GraphicalInterface
  description: Web portal for searching clinical studies and their data objects by
    keyword, registry identifier, PubMed ID or country, with CSV and JSON export of
    results.
  format: http
  id: ecrin-mdr.portal
  name: ECRIN MDR Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ecrin-mdr
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: who-ictrp
  - relation_type: prov:hadPrimarySource
    source: isrctn
  - relation_type: prov:hadPrimarySource
    source: eu-ctr
  - relation_type: prov:hadPrimarySource
    source: biolincc
  - relation_type: prov:hadPrimarySource
    source: yoda
  product_url: https://newmdr.ecrin.org/
- category: ProgrammingInterface
  description: REST API behind the MDR portal (MDR_FuiPortal.Server), with endpoints
    for study search, lookup by registry ID or PubMed ID, full study and object details,
    summary statistics and an OmicsDI export feed. Documented with Swagger/OpenAPI.
  format: http
  id: ecrin-mdr.api
  name: ECRIN MDR API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ecrin-mdr
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: who-ictrp
  - relation_type: prov:hadPrimarySource
    source: isrctn
  - relation_type: prov:hadPrimarySource
    source: eu-ctr
  - relation_type: prov:hadPrimarySource
    source: biolincc
  - relation_type: prov:hadPrimarySource
    source: yoda
  product_url: https://newmdr.ecrin.org/swagger/index.html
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
- category: ProgrammingInterface
  description: SPARQL endpoint for NCBI- and NLM-derived RDF datasets, including ClinVar,
    MedGen, MeSH, NCBI Gene, NLM Catalog, PubMed and PubTator Central.
  format: http
  id: rdf-portal.sparql.ncbi
  name: RDF Portal NCBI SPARQL Endpoint
  original_source:
  - relation_type: prov:hadPrimarySource
    source: rdf-portal
  - relation_type: prov:wasDerivedFrom
    source: clinvar
  - relation_type: prov:wasDerivedFrom
    source: medgen
  - relation_type: prov:wasDerivedFrom
    source: mesh
  - relation_type: prov:wasDerivedFrom
    source: ncbigene
  - relation_type: prov:wasDerivedFrom
    source: pubmed
  - relation_type: prov:wasDerivedFrom
    source: pubtator
  product_url: https://rdfportal.org/ncbi/sparql
- category: GraphProduct
  description: Core ReproTox-KG graph linking birth defects, drugs, and genes from
    DrugShot, DrugEnrichr, and GeneShot literature co-mention evidence (1,433 nodes,
    2,252 edges).
  format: json
  id: reprotox-kg.graph.core
  name: ReproTox-KG Core Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: reprotox-kg
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: geneshot
  - relation_type: prov:hadPrimarySource
    source: drugshot
  - relation_type: prov:hadPrimarySource
    source: drugenrichr
  product_file_size: 1649245
  product_url: https://s3.amazonaws.com/maayan-kg/reprotox/reprotox_serialization.valid.json
- category: GraphProduct
  description: Birth defect phenotype to drug associations from DrugShot literature
    co-mentions (2,802 nodes, 12,502 edges).
  format: json
  id: reprotox-kg.graph.drugshot-hpo
  name: ReproTox-KG DrugShot HPO-Drug Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: reprotox-kg
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: drugshot
  product_file_size: 8941255
  product_url: https://s3.amazonaws.com/maayan-kg/reprotox/Drugshot_HPO_to_Drug.valid.json
- category: GraphProduct
  description: Birth defect phenotype to gene associations from GeneShot literature
    co-mentions (6,064 nodes, 13,487 edges).
  format: json
  id: reprotox-kg.graph.geneshot-hpo
  name: ReproTox-KG GeneShot HPO-Gene Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: reprotox-kg
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: geneshot
  product_file_size: 7214043
  product_url: https://s3.amazonaws.com/maayan-kg/reprotox/Geneshot_HPO_to_Gene.valid.json
- category: Product
  compression: gzip
  description: About 2 million drug to PubMed article associations, built by querying
    PubMed with the InChIKeys of Drugmonizome and SEP-L1000 compounds via PubChem.
  format: tsv
  id: drugshot.drugrif
  name: DrugRIF Drug-Publication Associations
  original_source:
  - relation_type: prov:hadPrimarySource
    source: drugshot
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pubchem
  product_file_size: 9016822
  product_url: https://appyters.maayanlab.cloud/storage/DrugShot/DrugRIF.tsv.gz
- category: Product
  compression: gzip
  description: About 8 million drug to PubMed article associations, built by querying
    PubMed with drug names matched to MeSH.
  format: tsv
  id: drugshot.autorif
  name: AutoRIF Drug-Publication Associations
  original_source:
  - relation_type: prov:hadPrimarySource
    source: drugshot
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: mesh
  product_file_size: 33310010
  product_url: https://appyters.maayanlab.cloud/storage/DrugShot/AutoRIF.tsv.gz
- category: Product
  description: Drug-drug co-mention matrix computed from AutoRIF literature associations.
  format: hdf5
  id: drugshot.autorif-cooccurrence
  name: AutoRIF Drug Co-mention Matrix
  original_source:
  - relation_type: prov:hadPrimarySource
    source: drugshot
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_file_size: 162117904
  product_url: https://appyters.maayanlab.cloud/storage/DrugShot/autorif_cooccur.h5
- category: Product
  description: Drug-drug co-mention matrix computed from DrugRIF literature associations.
  format: hdf5
  id: drugshot.drugrif-cooccurrence
  name: DrugRIF Drug Co-mention Matrix
  original_source:
  - relation_type: prov:hadPrimarySource
    source: drugshot
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_file_size: 153696656
  product_url: https://appyters.maayanlab.cloud/storage/DrugShot/drugrif_cooccur.h5
- category: Product
  description: Human gene to PubMed article associations from NCBI GeneRIF, with dates
    replaced by publication dates.
  format: tsv
  id: geneshot.generif
  name: GeneRIF Gene-Publication Associations
  original_source:
  - relation_type: prov:hadPrimarySource
    source: geneshot
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_file_size: 14546796
  product_url: https://s3.amazonaws.com/mssm-data/generif.tsv
- category: Product
  description: Automatically generated human gene to PubMed article associations,
    built by querying PubMed with all human gene symbols.
  format: tsv
  id: geneshot.autorif
  name: AutoRIF Gene-Publication Associations
  original_source:
  - relation_type: prov:hadPrimarySource
    source: geneshot
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_file_size: 626888558
  product_url: https://s3.amazonaws.com/mssm-data/autorif.tsv
- category: Product
  description: HTRIdb download page offering all transcription factor-target gene
    interactions (optionally with associated protein-protein interactions), with experimental
    techniques and PubMed IDs, as tab-delimited or spreadsheet files. Interactions
    were manually curated from the literature (found through PubMed searches) and
    from ChIP-chip and ChIP-seq studies selected via the hmChIP database. The site
    did not respond when checked on 2026-10-19.
  format: http
  id: htridb.downloads
  name: HTRIdb Downloads
  original_source:
  - relation_type: prov:hadPrimarySource
    source: htridb
  - relation_type: prov:wasDerivedFrom
    source: pubmed
  - relation_type: prov:wasDerivedFrom
    source: hmchip
  product_url: http://www.lbbc.ibb.unesp.br/htri/pagdown.jsp
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: ncbigene
  warnings:
  - Site did not respond (connection timed out) when checked on 2026-10-19; the last
    Internet Archive snapshot is from 2022-08-17.
  - 'File was not able to be retrieved when checked on 2026-12-16: Timeout connecting
    to URL'
  - 'File was not able to be retrieved when checked on 2026-12-17: Timeout connecting
    to URL'
- category: GraphicalInterface
  description: REDfly search interface for querying CRMs, CRM segments, predicted
    CRMs, and TFBSs by gene, PubMed ID, location, or expression pattern, with selected
    records downloadable in several formats including GFF. Records are curated from
    the published literature.
  format: http
  id: redfly.search
  name: REDfly Search
  original_source:
  - relation_type: prov:hadPrimarySource
    source: redfly
  - relation_type: prov:wasDerivedFrom
    source: pubmed
  product_url: https://redfly.ccr.buffalo.edu/search/options?sequence=1&assayed=1&cellCulture=1&range=10000
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: flybase
  - relation_type: prov:wasInformedBy
    source: fbbt
- category: GraphicalInterface
  description: Yeastract web interface for Saccharomyces cerevisiae, with searches
    for TFs, target genes, and regulatory associations, DNA motif searches, promoter
    analysis, regulation matrix generation, and ranking of genes by TF or GO term.
    Associations are manually curated from the literature; gene and GO annotations
    come from SGD.
  format: http
  id: yeastract.scerevisiae
  name: Yeastract (S. cerevisiae)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: yeastract
  - relation_type: prov:wasDerivedFrom
    source: pubmed
  product_url: https://yeastract-plus.org/yeastract/scerevisiae/
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: sgd
  - relation_type: prov:wasInformedBy
    source: go
- category: GraphicalInterface
  description: PathoYeastract web interface with curated TF-target gene regulatory
    associations for pathogenic yeasts (Candida glabrata, C. albicans, C. tropicalis,
    C. parapsilosis, C. auris, and Cryptococcus neoformans). Associations are manually
    curated from the literature; GO annotations for Candida genes come from the Candida
    Genome Database.
  format: http
  id: yeastract.pathoyeastract
  name: PathoYeastract
  original_source:
  - relation_type: prov:hadPrimarySource
    source: yeastract
  - relation_type: prov:wasDerivedFrom
    source: pubmed
  product_url: https://yeastract-plus.org/pathoyeastract/
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: candida-genome-database
  - relation_type: prov:wasInformedBy
    source: go
- category: GraphicalInterface
  description: N.C.Yeastract web interface with curated TF-target gene regulatory
    associations for non-conventional yeasts (Zygosaccharomyces bailii, Kluyveromyces
    lactis, K. marxianus, Yarrowia lipolytica, Komagataella phaffii, and Rhodotorula
    toruloides), curated from the literature.
  format: http
  id: yeastract.ncyeastract
  name: N.C.Yeastract
  original_source:
  - relation_type: prov:hadPrimarySource
    source: yeastract
  - relation_type: prov:wasDerivedFrom
    source: pubmed
  product_url: https://yeastract-plus.org/ncyeastract/
- category: GraphicalInterface
  description: Interactive web interface for exploring the neighborhood of related
    publications around a PubMed citation as a graph or a timeline, with shared conditions
    (MedGen), genes (NCBI Gene), and chemicals (PubChem), NIH funding, citation links,
    retractions, and reviews.
  format: http
  id: linked-discoveries.site
  is_public: true
  name: Linked Discoveries Web Interface
  original_source:
  - relation_type: prov:hadPrimarySource
    source: linked-discoveries
  product_url: https://linkeddiscoveries.ncbi.nlm.nih.gov/
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: pubmed
  - relation_type: prov:wasDerivedFrom
    source: ncbigene
  - relation_type: prov:wasDerivedFrom
    source: medgen
  - relation_type: prov:wasDerivedFrom
    source: pubchem
- category: GraphicalInterface
  description: Web interface for exploring biological relationships in EmBiology
  format: http
  id: embiology.web
  name: EmBiology Web Interface
  original_source:
  - relation_type: prov:hadPrimarySource
    source: embiology
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  product_url: https://www.embiology.com/
- category: GraphicalInterface
  description: NCBI global cross-database search page, which runs a single query against
    all Entrez databases and reports hit counts per database.
  format: http
  id: entrez.web
  name: Entrez Web Interface
  original_source:
  - relation_type: prov:hadPrimarySource
    source: entrez
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pmc
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: refseq
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: clinvar
  - relation_type: prov:hadPrimarySource
    source: dbsnp
  - relation_type: prov:hadPrimarySource
    source: dbvar
  - relation_type: prov:hadPrimarySource
    source: dbgap
  - relation_type: prov:hadPrimarySource
    source: medgen
  - relation_type: prov:hadPrimarySource
    source: gtr
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: gene-expression-omnibus
  - relation_type: prov:hadPrimarySource
    source: sra
  - relation_type: prov:hadPrimarySource
    source: cdd
  - relation_type: prov:hadPrimarySource
    source: genbank
  - relation_type: prov:hadPrimarySource
    source: ncbi-protein
  - relation_type: prov:hadPrimarySource
    source: bioproject
  - relation_type: prov:hadPrimarySource
    source: biosample
  product_url: https://www.ncbi.nlm.nih.gov/search/
- category: ProgrammingInterface
  description: Entrez Direct (EDirect) command-line tools for Unix systems that wrap
    the E-utilities (esearch, efetch, elink, efilter, xtract and others) for pipeline
    access to Entrez databases.
  format: mixed
  id: entrez.edirect
  name: Entrez Direct (EDirect)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: entrez
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pmc
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: refseq
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: clinvar
  - relation_type: prov:hadPrimarySource
    source: dbsnp
  - relation_type: prov:hadPrimarySource
    source: dbvar
  - relation_type: prov:hadPrimarySource
    source: dbgap
  - relation_type: prov:hadPrimarySource
    source: medgen
  - relation_type: prov:hadPrimarySource
    source: gtr
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: gene-expression-omnibus
  - relation_type: prov:hadPrimarySource
    source: sra
  - relation_type: prov:hadPrimarySource
    source: cdd
  - relation_type: prov:hadPrimarySource
    source: genbank
  - relation_type: prov:hadPrimarySource
    source: ncbi-protein
  - relation_type: prov:hadPrimarySource
    source: bioproject
  - relation_type: prov:hadPrimarySource
    source: biosample
  product_url: https://www.ncbi.nlm.nih.gov/books/NBK179288/
  repository: https://github.com/ncbi/entrez-direct
- category: GraphicalInterface
  description: Web interface for searching, browsing, and analyzing protein target
    information with advanced filtering, visualizations, and data export capabilities
    across the druggable genome
  format: http
  id: pharos.portal
  name: Pharos Web Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: pharos
  - relation_type: prov:hadPrimarySource
    source: tcrd
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: hgnc
  - relation_type: prov:hadPrimarySource
    source: ensembl
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: drugcentral
  - relation_type: prov:hadPrimarySource
    source: gtopdb
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: disgenet
  - relation_type: prov:hadPrimarySource
    source: diseases
  - relation_type: prov:hadPrimarySource
    source: compartments
  - relation_type: prov:hadPrimarySource
    source: tissues
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: clinvar
  - relation_type: prov:hadPrimarySource
    source: ctd
  - relation_type: prov:hadPrimarySource
    source: doid
  - relation_type: prov:hadPrimarySource
    source: eram
  - relation_type: prov:hadPrimarySource
    source: monarchinitiative
  - relation_type: prov:hadPrimarySource
    source: gwascatalog
  - relation_type: prov:hadPrimarySource
    source: tiga
  - relation_type: prov:hadPrimarySource
    source: gtex
  - relation_type: prov:hadPrimarySource
    source: hpa
  - relation_type: prov:hadPrimarySource
    source: human-proteome-map
  - relation_type: prov:hadPrimarySource
    source: expressionatlas
  - relation_type: prov:hadPrimarySource
    source: archs4
  - relation_type: prov:hadPrimarySource
    source: ccle
  - relation_type: prov:hadPrimarySource
    source: cspa
  - relation_type: prov:hadPrimarySource
    source: harmonizome
  - relation_type: prov:hadPrimarySource
    source: lincs-l1000
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: kegg
  - relation_type: prov:hadPrimarySource
    source: wikipathways
  - relation_type: prov:hadPrimarySource
    source: pathwaycommons
  - relation_type: prov:hadPrimarySource
    source: panther
  - relation_type: prov:hadPrimarySource
    source: string
  - relation_type: prov:hadPrimarySource
    source: bioplex
  - relation_type: prov:hadPrimarySource
    source: impc
  - relation_type: prov:hadPrimarySource
    source: mgi
  - relation_type: prov:hadPrimarySource
    source: rgd
  - relation_type: prov:hadPrimarySource
    source: homologene
  - relation_type: prov:hadPrimarySource
    source: hcop
  - relation_type: prov:hadPrimarySource
    source: pdb
  - relation_type: prov:hadPrimarySource
    source: glygen
  - relation_type: prov:hadPrimarySource
    source: darkkinasekb
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pubtator
  product_url: https://pharos.nih.gov/
- category: Product
  description: Target Central Resource Database (TCRD) downloadable database files
    containing comprehensive protein target information including druggability classifications,
    expression data, disease associations, and chemical probe information
  format: http
  id: pharos.tcrd.download
  name: TCRD Database Downloads
  original_source:
  - relation_type: prov:hadPrimarySource
    source: pharos
  - relation_type: prov:hadPrimarySource
    source: tcrd
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: hgnc
  - relation_type: prov:hadPrimarySource
    source: ensembl
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: drugcentral
  - relation_type: prov:hadPrimarySource
    source: gtopdb
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: disgenet
  - relation_type: prov:hadPrimarySource
    source: diseases
  - relation_type: prov:hadPrimarySource
    source: compartments
  - relation_type: prov:hadPrimarySource
    source: tissues
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: clinvar
  - relation_type: prov:hadPrimarySource
    source: ctd
  - relation_type: prov:hadPrimarySource
    source: doid
  - relation_type: prov:hadPrimarySource
    source: eram
  - relation_type: prov:hadPrimarySource
    source: monarchinitiative
  - relation_type: prov:hadPrimarySource
    source: gwascatalog
  - relation_type: prov:hadPrimarySource
    source: tiga
  - relation_type: prov:hadPrimarySource
    source: gtex
  - relation_type: prov:hadPrimarySource
    source: hpa
  - relation_type: prov:hadPrimarySource
    source: human-proteome-map
  - relation_type: prov:hadPrimarySource
    source: expressionatlas
  - relation_type: prov:hadPrimarySource
    source: archs4
  - relation_type: prov:hadPrimarySource
    source: ccle
  - relation_type: prov:hadPrimarySource
    source: cspa
  - relation_type: prov:hadPrimarySource
    source: harmonizome
  - relation_type: prov:hadPrimarySource
    source: lincs-l1000
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: kegg
  - relation_type: prov:hadPrimarySource
    source: wikipathways
  - relation_type: prov:hadPrimarySource
    source: pathwaycommons
  - relation_type: prov:hadPrimarySource
    source: panther
  - relation_type: prov:hadPrimarySource
    source: string
  - relation_type: prov:hadPrimarySource
    source: bioplex
  - relation_type: prov:hadPrimarySource
    source: impc
  - relation_type: prov:hadPrimarySource
    source: mgi
  - relation_type: prov:hadPrimarySource
    source: rgd
  - relation_type: prov:hadPrimarySource
    source: homologene
  - relation_type: prov:hadPrimarySource
    source: hcop
  - relation_type: prov:hadPrimarySource
    source: pdb
  - relation_type: prov:hadPrimarySource
    source: glygen
  - relation_type: prov:hadPrimarySource
    source: darkkinasekb
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pubtator
  product_url: https://opendata.ncats.nih.gov/public/pharos/
  warnings:
  - The Pharos footer still links the historical Juniper TCRD download host, but the
    about page points Pharos data downloads to NCATS OpenData; the registry uses the
    NCATS OpenData URL.
- category: ProgrammingInterface
  connection_url: https://pharos-api.ncats.io/graphql
  description: GraphQL API for programmatic access to Pharos and TCRD data enabling
    custom queries and integrations. The pharos.nih.gov/graphql page is the in-browser
    explorer; queries are served by the pharos-api.ncats.io/graphql endpoint used
    by the Pharos frontend.
  format: graphql
  id: pharos.api
  name: Pharos GraphQL API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: pharos
  - relation_type: prov:hadPrimarySource
    source: tcrd
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: hgnc
  - relation_type: prov:hadPrimarySource
    source: ensembl
  - relation_type: prov:hadPrimarySource
    source: chembl
  - relation_type: prov:hadPrimarySource
    source: drugcentral
  - relation_type: prov:hadPrimarySource
    source: gtopdb
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: disgenet
  - relation_type: prov:hadPrimarySource
    source: diseases
  - relation_type: prov:hadPrimarySource
    source: compartments
  - relation_type: prov:hadPrimarySource
    source: tissues
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: clinvar
  - relation_type: prov:hadPrimarySource
    source: ctd
  - relation_type: prov:hadPrimarySource
    source: doid
  - relation_type: prov:hadPrimarySource
    source: eram
  - relation_type: prov:hadPrimarySource
    source: monarchinitiative
  - relation_type: prov:hadPrimarySource
    source: gwascatalog
  - relation_type: prov:hadPrimarySource
    source: tiga
  - relation_type: prov:hadPrimarySource
    source: gtex
  - relation_type: prov:hadPrimarySource
    source: hpa
  - relation_type: prov:hadPrimarySource
    source: human-proteome-map
  - relation_type: prov:hadPrimarySource
    source: expressionatlas
  - relation_type: prov:hadPrimarySource
    source: archs4
  - relation_type: prov:hadPrimarySource
    source: ccle
  - relation_type: prov:hadPrimarySource
    source: cspa
  - relation_type: prov:hadPrimarySource
    source: harmonizome
  - relation_type: prov:hadPrimarySource
    source: lincs-l1000
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: kegg
  - relation_type: prov:hadPrimarySource
    source: wikipathways
  - relation_type: prov:hadPrimarySource
    source: pathwaycommons
  - relation_type: prov:hadPrimarySource
    source: panther
  - relation_type: prov:hadPrimarySource
    source: string
  - relation_type: prov:hadPrimarySource
    source: bioplex
  - relation_type: prov:hadPrimarySource
    source: impc
  - relation_type: prov:hadPrimarySource
    source: mgi
  - relation_type: prov:hadPrimarySource
    source: rgd
  - relation_type: prov:hadPrimarySource
    source: homologene
  - relation_type: prov:hadPrimarySource
    source: hcop
  - relation_type: prov:hadPrimarySource
    source: pdb
  - relation_type: prov:hadPrimarySource
    source: glygen
  - relation_type: prov:hadPrimarySource
    source: darkkinasekb
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pubtator
  product_url: https://pharos.nih.gov/graphql
- category: GraphicalInterface
  description: CAMERA Explore NAMs interface for searching and filtering validated
    and qualified New Approach Methods by alternative method type, defined approach,
    test method endpoint, chemical, and regulatory guidance, with links to validation
    study reports, data, protocols/SOPs, and the associated adverse outcome pathway
    key events. Chemical identity and data are drawn from the EPA CompTox Chemicals
    Dashboard.
  format: http
  id: camera.explore
  name: Explore NAMs
  original_source:
  - relation_type: prov:hadPrimarySource
    source: camera
  - relation_type: prov:hadPrimarySource
    source: aop-wiki
  - relation_type: prov:hadPrimarySource
    source: comptox-dashboard
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://camera.od.nih.gov/explore
- category: MappingProduct
  compression: gzip
  description: Mapping of GENCODE human transcripts to HGNC approved gene symbols,
    from the Ensembl xref pipeline. Companion metadata files in the same release map
    transcripts to NCBI Gene (Entrez) IDs, RefSeq, UniProtKB/Swiss-Prot and TrEMBL,
    PDB, and PubMed IDs.
  format: tsv
  id: gencode.human.metadata.hgnc
  latest_version: '50'
  name: GENCODE Human HGNC Metadata
  original_source:
  - relation_type: prov:hadPrimarySource
    source: gencode
  - relation_type: prov:wasInformedBy
    source: hgnc
  - relation_type: prov:wasInformedBy
    source: ncbigene
  - relation_type: prov:wasInformedBy
    source: refseq
  - relation_type: prov:wasInformedBy
    source: uniprot
  - relation_type: prov:wasInformedBy
    source: pdb
  - relation_type: prov:wasInformedBy
    source: pubmed
  product_file_size: 2698457
  product_url: https://ftp.ebi.ac.uk/pub/databases/gencode/Gencode_human/release_50/gencode.v50.metadata.HGNC.gz
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: ensembl
- category: Product
  description: NCBI FTP site providing bulk downloads for NCBI databases, including
    GenBank and RefSeq sequence releases, genome assemblies, the NCBI Taxonomy dump,
    gene data files, and the PubMed baseline and update files.
  format: mixed
  id: ncbi.ftp
  name: NCBI FTP Site
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ncbi
  - relation_type: prov:wasDerivedFrom
    source: genbank
  - relation_type: prov:wasDerivedFrom
    source: refseq
  - relation_type: prov:wasDerivedFrom
    source: ncbitaxon
  - relation_type: prov:wasDerivedFrom
    source: ncbigene
  - relation_type: prov:wasDerivedFrom
    source: pubmed
  product_url: https://ftp.ncbi.nlm.nih.gov/
- category: DocumentationProduct
  description: NLM Data Distribution program page, the preferred access point for
    bulk downloads of MEDLINE/PubMed baseline and daily update citation files (XML),
    MeSH data, and NLM catalog record data, with the associated terms and conditions.
  format: http
  id: nlm.data-distribution
  name: NLM Data Distribution
  original_source:
  - relation_type: prov:hadPrimarySource
    source: nlm
  - relation_type: prov:wasDerivedFrom
    source: pubmed
  - relation_type: prov:wasDerivedFrom
    source: mesh
  product_url: https://www.nlm.nih.gov/databases/download/data_distrib_main.html
- category: Product
  description: Tab-delimited table of all HMDD v4.0 miRNA-disease association entries,
    with evidence code, PubMed ID, miRNA name, disease name, and a description of
    the supporting evidence. MiRNA names follow miRBase nomenclature and disease names
    follow MeSH.
  format: tsv
  id: hmdd.alldata
  is_public: true
  latest_version: v4.0
  name: HMDD v4.0 All Association Data (text)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: hmdd
  - relation_type: prov:hadPrimarySource
    source: mirbase
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_file_size: 12849414
  product_url: http://www.cuilab.cn/static/hmdd3/data/alldata_v4.txt
- category: Product
  description: Excel version of the full HMDD v4.0 miRNA-disease association table.
  format: xlsx
  id: hmdd.alldata-xlsx
  is_public: true
  latest_version: v4.0
  name: HMDD v4.0 All Association Data (Excel)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: hmdd
  - relation_type: prov:hadPrimarySource
    source: mirbase
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_file_size: 5674249
  product_url: http://www.cuilab.cn/static/hmdd3/data/alldata_v4.xlsx
- category: Product
  description: Tab-delimited table of experimentally supported ncRNAs associated with
    drug resistance or drug response, manually curated from the literature, with ncRNA
    and drug identifiers, effect, target genes, pathways, detection method and condition.
  format: tsv
  id: ncrnadrug.drug-resistance-curated
  name: ncRNADrug Curated Drug Resistance Associations
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ncrnadrug
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: mirbase
  - relation_type: prov:hadPrimarySource
    source: circbase
  product_file_size: 15627539
  product_url: http://www.jianglab.cn/ncRNADrug/data_download/DR_Curated.txt
- category: Product
  description: Tab-delimited table of experimentally supported ncRNAs targeted by
    drugs (drugs that regulate ncRNA expression), manually curated from the literature,
    with ncRNA and drug identifiers, regulation direction, detection method and condition.
  format: tsv
  id: ncrnadrug.drug-target-curated
  name: ncRNADrug Curated Drug Target Associations
  original_source:
  - relation_type: prov:hadPrimarySource
    source: ncrnadrug
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: mirbase
  - relation_type: prov:hadPrimarySource
    source: circbase
  product_file_size: 16640321
  product_url: http://www.jianglab.cn/ncRNADrug/data_download/DT_Curated.txt
- category: GraphProduct
  compression: gzip
  description: All NPInter v5.0 ncRNA interactions (literature-curated, high-throughput
    and computational) as a gzipped tab-delimited table of ncRNA, partner, interaction
    class, level, experiment, data source, organism, tissue or cell, and PubMed IDs.
  format: tsv
  id: npinter.interactions
  latest_version: '5.0'
  name: NPInter v5.0 All Interactions
  original_source:
  - relation_type: prov:hadPrimarySource
    source: npinter
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: gene-expression-omnibus
  - relation_type: prov:hadPrimarySource
    source: noncode
  - relation_type: prov:hadPrimarySource
    source: mirbase
  - relation_type: prov:hadPrimarySource
    source: circbase
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: ensembl
  product_file_size: 43319525
  product_url: http://bigdata.ibp.ac.cn/npinter5/download/file/interaction_NPInterv5.txt.gz
- category: GraphProduct
  compression: gzip
  description: Experimentally validated NPInter v5.0 ncRNA interactions as a gzipped
    tab-delimited table.
  format: tsv
  id: npinter.interactions-experimental
  latest_version: '5.0'
  name: NPInter v5.0 Experimentally Validated Interactions
  original_source:
  - relation_type: prov:hadPrimarySource
    source: npinter
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: gene-expression-omnibus
  product_file_size: 704301
  product_url: http://bigdata.ibp.ac.cn/npinter5/download/file/interaction_NPInterv5.expr.txt.gz
- category: Product
  compression: zip
  description: DCDB 2.0 data as tab-delimited plain text files (drug combinations,
    components, targets and their interactions), formerly offered on the DCDB download
    page alongside an Oracle 11.2 dump.
  format: tsv
  id: dcdb.plain_text_dump
  name: DCDB 2.0 Plain Text Dump
  original_source:
  - relation_type: prov:hadPrimarySource
    source: dcdb
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  - relation_type: prov:hadPrimarySource
    source: fda-orange-book
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: kegg
  - relation_type: prov:hadPrimarySource
    source: pubchem
  - relation_type: prov:hadPrimarySource
    source: ttd
  - relation_type: prov:hadPrimarySource
    source: uniprot
  product_url: http://www.cls.zju.edu.cn/dcdb/downloadfile/DCDB2_plaintxt.zip
  warnings:
  - File was not able to be retrieved when checked on 2026-11-12 (HTTP 404); no archived
    copy was found in the Internet Archive.
- category: Product
  description: Gene-disease associations for psychiatric disorders as a gzipped tar
    archive of a tab-delimited file (psygenet_v02.txt) with gene, UMLS disease concept,
    psychiatric disorder class, supporting abstract counts, source and score; the
    PsyGeNET 2.0 homepage reports 3,771 associations between 1,549 genes and 117 psychiatric
    disease concepts.
  format: tsv
  id: psygenet.genedisease
  name: PsyGeNET Gene-Disease Associations
  original_source:
  - relation_type: prov:hadPrimarySource
    source: psygenet
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://web.archive.org/web/20230105023523/http://www.psygenet.org/ds/PsyGeNET/results/all_GeneDiseaseAssociations.tar.gz
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: ctd
  - relation_type: prov:wasDerivedFrom
    source: disgenet
  warnings:
  - The original download link on psygenet.org returned HTTP 404 on 2026-11-12; the
    product URL points to an Internet Archive copy of the file captured in January
    2023.
- category: Product
  description: PsyGeNET corpus of expert-annotated sentences from MEDLINE abstracts
    describing gene-psychiatric disorder associations, with gene, UMLS disease concept,
    PubMed ID and association type, distributed as a tar archive with a readme.
  format: mixed
  id: psygenet.corpus
  name: PsyGeNET Corpus
  original_source:
  - relation_type: prov:hadPrimarySource
    source: psygenet
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://web.archive.org/web/20220128194746/http://www.psygenet.org/ds/PsyGeNET/results/psygenetCorpus.tar
  warnings:
  - The original download link on psygenet.org returned HTTP 404 on 2026-11-12; the
    product URL points to an Internet Archive copy of the file captured in January
    2022.
- category: GraphProduct
  compression: other
  description: Original (2021) SuppKG as a bzip2-compressed NetworkX gpickle (NetworkX
    2.5, Python 3.8, pickle protocol 5) with 56,635 UMLS concept nodes and 595,222
    directed edges over 31 predicates; each edge carries the source sentences, PubMed
    IDs and PubMedBERT confidence scores.
  dump_format: gpickle
  format: mixed
  id: suppkg.graph.gpickle
  name: SuppKG NetworkX gpickle
  original_source:
  - relation_type: prov:hadPrimarySource
    source: suppkg
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: umls
  - relation_type: prov:hadPrimarySource
    source: idisk
  product_file_size: 71635045
  product_url: https://raw.githubusercontent.com/zhang-informatics/SemRep_DS/main/SuppKG/supp_kg.gpickle.bz2
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: semrep
- category: GraphProduct
  compression: other
  description: Original (2021) SuppKG as NetworkX node-link JSON in a bzip2-compressed
    tar archive, loadable with networkx.readwrite.json_graph.node_link_graph(); same
    content as the gpickle release.
  format: json
  id: suppkg.graph.json
  name: SuppKG Node-Link JSON
  original_source:
  - relation_type: prov:hadPrimarySource
    source: suppkg
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: umls
  - relation_type: prov:hadPrimarySource
    source: idisk
  product_file_size: 68821417
  product_url: https://raw.githubusercontent.com/zhang-informatics/SemRep_DS/main/SuppKG/supp_kg.json.tar.bz2
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: semrep
- category: GraphProduct
  compression: other
  description: SuppKG v2, rebuilt from additional PubMed abstracts published after
    the 2021 pull, as a NetworkX edge list in a bzip2-compressed tar archive (nx.read_edgelist
    gives a MultiDiGraph with 57,944 nodes and 1,321,374 edges). PubMed IDs, sentences
    and confidence scores are omitted in v2.
  format: txt
  id: suppkg.v2.edgelist
  name: SuppKG v2 Edge List
  original_source:
  - relation_type: prov:hadPrimarySource
    source: suppkg
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: umls
  - relation_type: prov:hadPrimarySource
    source: idisk
  product_file_size: 57233095
  product_url: https://raw.githubusercontent.com/zhang-informatics/SemRep_DS/main/SuppKG/suppkg_v2.edgelist.tar.bz2
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: semrep
- category: GraphicalInterface
  description: Web interface for querying and downloading microRNA relations mined
    from Medline abstracts.
  format: http
  id: mirtex.portal
  name: miRTex Web Interface
  original_source:
  - relation_type: prov:hadPrimarySource
    source: mirtex
  - relation_type: prov:hadPrimarySource
    source: pubmed
  product_url: https://proteininformationresource.org/mirtex/
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: pir
  warnings:
  - The site returned HTTP 503 when checked on 2026-11-24.
- category: GraphProduct
  compression: targz
  description: Zenodo archive with the PrimeKG-Plus graph (primekg_plus.csv; 129,317
    nodes and 7,683,206 directed edges), the literature-augmented PrimeKG-Plus-RD
    graph (primekg_plus_rd.csv; 129,353 nodes and 7,683,756 directed edges), a copy
    of the original PrimeKG, supplementary tables, curation inputs, and rebuild scripts.
    Counts on this product are for primekg_plus.csv.
  edge_count: 7683206
  format: mixed
  id: primekg-plus.bundle
  latest_version: '1.0'
  name: PrimeKG-Plus Release Bundle
  node_count: 129317
  original_source:
  - relation_type: prov:hadPrimarySource
    source: primekg-plus
  - relation_type: prov:hadPrimarySource
    source: primekg
  - relation_type: prov:hadPrimarySource
    source: bgee
  - relation_type: prov:hadPrimarySource
    source: ctd
  - relation_type: prov:hadPrimarySource
    source: disgenet
  - relation_type: prov:hadPrimarySource
    source: drugbank
  - relation_type: prov:hadPrimarySource
    source: drugcentral
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: mondo
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: nsides
  - relation_type: prov:hadPrimarySource
    source: opentargets
  - relation_type: prov:hadPrimarySource
    source: reactome
  - relation_type: prov:hadPrimarySource
    source: repurposedrugs
  - relation_type: prov:hadPrimarySource
    source: sider
  - relation_type: prov:hadPrimarySource
    source: string
  - relation_type: prov:hadPrimarySource
    source: uberon
  - relation_type: prov:hadPrimarySource
    source: umls
  product_file_size: 596295144
  product_url: https://zenodo.org/records/20796545/files/zenodo_bundle.tar.gz
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: pubmed
  - relation_type: prov:wasDerivedFrom
    source: pmc
- category: MappingProduct
  compression: gzip
  description: Tab-delimited table mapping UniProtKB accessions to identifiers in
    other databases, including Entrez Gene, RefSeq, PDB, Pfam, GO, PIRSF, UniRef,
    UniParc, NCBI Taxonomy, OMIM, Ensembl, PubMed, and EMBL/GenBank/DDBJ. The file
    is dated 2024-05-29.
  format: tsv
  id: pir.idmapping
  name: PIR ID Mapping Table
  original_source:
  - relation_type: prov:hadPrimarySource
    source: pir
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  - relation_type: prov:hadPrimarySource
    source: refseq
  - relation_type: prov:hadPrimarySource
    source: pdb
  - relation_type: prov:hadPrimarySource
    source: pfam
  - relation_type: prov:hadPrimarySource
    source: go
  - relation_type: prov:hadPrimarySource
    source: pirsf
  - relation_type: prov:hadPrimarySource
    source: uniref
  - relation_type: prov:hadPrimarySource
    source: ncbitaxon
  - relation_type: prov:hadPrimarySource
    source: omim
  - relation_type: prov:hadPrimarySource
    source: ensembl
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: ena
  product_file_size: 12465900679
  product_url: ftp://ftp.proteininformationresource.org/databases/idmapping/idmapping.tb.gz
- category: Product
  description: Manually curated table of 275 putative and established venom therapies,
    each supported by a MEDLINE article indexed with the MeSH term 'Venoms/therapeutic
    use'. Frozen copy of the VenomKB v1.0 data on FigShare.
  format: csv
  id: venomkb.manual_venoms
  license:
    id: https://creativecommons.org/licenses/by/4.0/
    label: CC BY 4.0
  name: VenomKB Manually Curated Venoms
  original_source:
  - relation_type: prov:hadPrimarySource
    source: venomkb
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: mesh
  product_file_size: 27546
  product_url: https://ndownloader.figshare.com/files/1863771
- category: Product
  description: Venom compounds and their physiological effects extracted automatically
    by the VExtractor algorithm, which annotates the titles and abstracts of MEDLINE
    articles tagged with the MeSH term 'Venoms/therapeutic use' using the NCBO BioPortal
    Annotator. Frozen copy of the VenomKB v1.0 data on FigShare.
  format: csv
  id: venomkb.vextractor
  license:
    id: https://creativecommons.org/licenses/by/4.0/
    label: CC BY 4.0
  name: VenomKB VExtractor Records
  original_source:
  - relation_type: prov:hadPrimarySource
    source: venomkb
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: mesh
  - relation_type: prov:hadPrimarySource
    source: bioportal
  product_file_size: 3363917
  product_url: https://ndownloader.figshare.com/files/2398996
- category: ProgrammingInterface
  connection_url: https://annotator.transltr.io
  description: Public, unauthenticated HTTP REST API for CURIE-based annotation of
    biomedical entities (GET /curie/{curie}, batch POST /curie), annotation of all
    nodes in a TRAPI message (POST /trapi), and PubMed publication metadata (/publications),
    returning JSON. The product URL is the OpenAPI specification.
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
- category: Product
  description: Tab-separated export of curated synthetic lethal interaction assertions,
    perturbations, assay context, and source PMIDs generated by the SLDB pipeline.
  format: tsv
  id: sldb.data
  name: SLDB Interaction Table
  original_source:
  - relation_type: prov:hadPrimarySource
    source: sldb
  product_file_size: 399458
  product_url: https://raw.githubusercontent.com/monarch-initiative/SLDBGen/master/SL_data.tsv
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: hgnc
  - relation_type: prov:wasInfluencedBy
    source: ncbigene
  - relation_type: prov:wasInfluencedBy
    source: ensembl
  - relation_type: prov:wasInfluencedBy
    source: cellosaurus
  - relation_type: prov:wasInfluencedBy
    source: pubmed
- category: Product
  compression: zip
  description: CellMarker 3.0 markers for human tissues, as a tab-delimited text file.
    Markers are cross-referenced to Uberon, Cell Ontology, NCBI Gene, UniProt, PubMed,
    and GEO.
  format: tsv
  id: cellmarker.human
  latest_version: '3.0'
  name: Human Cell Markers
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cellmarker
  product_file_size: 48740702
  product_url: https://bio-bigdata.hrbmu.edu.cn/CellMarker/file/human_cell_marker.zip
  secondary_source:
  - relation_type: prov:used
    source: uberon
  - relation_type: prov:used
    source: cl
  - relation_type: prov:used
    source: ncbigene
  - relation_type: prov:used
    source: uniprot
  - relation_type: prov:wasDerivedFrom
    source: pubmed
  - relation_type: prov:wasDerivedFrom
    source: gene-expression-omnibus
- category: Product
  compression: zip
  description: CellMarker 3.0 markers for mouse tissues, as a tab-delimited text file.
    Markers are cross-referenced to Uberon, Cell Ontology, NCBI Gene, UniProt, PubMed,
    and GEO.
  format: tsv
  id: cellmarker.mouse
  latest_version: '3.0'
  name: Mouse Cell Markers
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cellmarker
  product_file_size: 23071482
  product_url: https://bio-bigdata.hrbmu.edu.cn/CellMarker/file/mouse_cell_marker.zip
  secondary_source:
  - relation_type: prov:used
    source: uberon
  - relation_type: prov:used
    source: cl
  - relation_type: prov:used
    source: ncbigene
  - relation_type: prov:used
    source: uniprot
  - relation_type: prov:wasDerivedFrom
    source: pubmed
  - relation_type: prov:wasDerivedFrom
    source: gene-expression-omnibus
- category: Product
  compression: zip
  description: CellMarker 3.0 markers derived from single-cell sequencing studies
    in human and mouse, as a tab-delimited text file. Markers are cross-referenced
    to Uberon, Cell Ontology, NCBI Gene, UniProt, PubMed, and GEO.
  format: tsv
  id: cellmarker.singlecell
  latest_version: '3.0'
  name: Single Cell Markers
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cellmarker
  product_file_size: 12101501
  product_url: https://bio-bigdata.hrbmu.edu.cn/CellMarker/file/single_cell_marker.zip
  secondary_source:
  - relation_type: prov:used
    source: uberon
  - relation_type: prov:used
    source: cl
  - relation_type: prov:used
    source: ncbigene
  - relation_type: prov:used
    source: uniprot
  - relation_type: prov:wasDerivedFrom
    source: pubmed
  - relation_type: prov:wasDerivedFrom
    source: gene-expression-omnibus
- category: Product
  compression: zip
  description: Combined CellMarker 3.0 markers for human and mouse, as a tab-delimited
    text file. Markers are cross-referenced to Uberon, Cell Ontology, NCBI Gene, UniProt,
    PubMed, and GEO.
  format: tsv
  id: cellmarker.all
  latest_version: '3.0'
  name: All Cell Markers
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cellmarker
  product_file_size: 71844168
  product_url: https://bio-bigdata.hrbmu.edu.cn/CellMarker/file/all_cell_marker.zip
  secondary_source:
  - relation_type: prov:used
    source: uberon
  - relation_type: prov:used
    source: cl
  - relation_type: prov:used
    source: ncbigene
  - relation_type: prov:used
    source: uniprot
  - relation_type: prov:wasDerivedFrom
    source: pubmed
  - relation_type: prov:wasDerivedFrom
    source: gene-expression-omnibus
- category: Product
  description: All AmyPro entries as a tab-delimited text file, with protein, species,
    UniProt and PDB identifiers, PubMed references, category, prion status, mutations,
    amyloidogenic regions, and sequence.
  format: tsv
  id: amypro.txt
  name: AmyPro Data (TXT)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: amypro
  product_file_size: 52402
  product_url: https://amypro.net/data/amypro.txt
  secondary_source:
  - relation_type: prov:used
    source: uniprot
  - relation_type: prov:used
    source: pdb
  - relation_type: prov:wasDerivedFrom
    source: pubmed
- category: Product
  description: All AmyPro entries in JSON format.
  format: json
  id: amypro.json
  name: AmyPro Data (JSON)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: amypro
  product_file_size: 115711
  product_url: https://amypro.net/data/amypro.json
  secondary_source:
  - relation_type: prov:used
    source: uniprot
  - relation_type: prov:used
    source: pdb
  - relation_type: prov:wasDerivedFrom
    source: pubmed
publications:
- authors:
  - Eric W Sayers
  - Jeff Beck
  - Evan E Bolton
  - J Rodney Brister
  - Jessica Chan
  - Donald C Comeau
  - Kim D Pruitt
  - Stephen T Sherry
  doi: 10.1093/nar/gkad1044
  id: doi:10.1093/nar/gkad1044
  journal: Nucleic Acids Research
  title: Database resources of the National Center for Biotechnology Information
  year: '2024'
- authors:
  - Nicolas Fiorini
  - Kathi Canese
  - Grisha Starchenko
  - Evgeny Kireev
  - Won Kim
  - Vadim Miller
  - Maxim Osipov
  - Michael Kholodov
  - Rafis Ismagilov
  - Sunil Mohan
  - James Ostell
  - Zhiyong Lu
  doi: 10.1371/journal.pbio.2005343
  id: doi:10.1371/journal.pbio.2005343
  journal: PLOS Biology
  title: 'Best Match: New relevance search for PubMed'
  year: '2018'
repository: https://www.ncbi.nlm.nih.gov/
rrid: SCR_004846
semantic_farm_prefixes:
- pubmed
synonyms:
- PubMed
- MEDLINE
- MEDLINE via PubMed
- MEDLARS
taxon:
- NCBITaxon:9606
---
