---
activity_status: active
category: Ontology
contacts:
  - category: Individual
    contact_details:
      - contact_type: email
        value: sschurer@med.miami.edu
    label: Stephan C. Schürer
  - category: Organization
    contact_details:
      - contact_type: github
        value: BioAssayOntology
      - contact_type: url
        value: http://bioassayontology.org/
    label: BioAssay Ontology Team
creation_date: '2026-06-15T00:00:00Z'
description: The BioAssay Ontology (BAO) is a formal OWL-DL ontology that establishes common reference metadata terms and definitions for describing low- and high-throughput drug and probe screening assays and their results. It captures assay design, screening formats, detection technologies, perturbagens, biological targets, endpoints, and measured results, enabling integration, aggregation, retrieval, and analysis of bioassay data across resources such as PubChem and ChEMBL. BAO is modularized into reusable components covering biology, properties, and controlled vocabularies.
domains:
  - drug discovery
  - pharmacology
  - biomedical
  - high-throughput screening
homepage_url: http://bioassayontology.org/
id: bao
last_modified_date: '2026-12-08T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/licenses/by/4.0/
  label: CC BY 4.0
name: BioAssay Ontology
products:
  - category: OntologyProduct
    description: The complete BioAssay Ontology in OWL format, integrating the core ontology with its biology, properties, and vocabulary modules.
    format: owl
    id: bao.complete-owl
    name: BAO complete OWL
    original_source:
      - relation_type: prov:hadPrimarySource
        source: bao
    product_file_size: 39132
    product_url: https://raw.githubusercontent.com/BioAssayOntology/BAO/master/bao_complete.owl
  - category: OntologyProduct
    description: The core BioAssay Ontology module in OWL format, containing the foundational BAO classes and relations.
    format: owl
    id: bao.core-owl
    name: BAO core OWL
    original_source:
      - relation_type: prov:hadPrimarySource
        source: bao
    product_file_size: 9191
    product_url: https://raw.githubusercontent.com/BioAssayOntology/BAO/master/bao_core.owl
  - category: GraphicalInterface
    description: The BioAssay Ontology project website, providing documentation, background, and access to BAO releases and tools.
    format: http
    id: bao.website
    name: BioAssay Ontology website
    original_source:
      - relation_type: prov:hadPrimarySource
        source: bao
    product_url: http://bioassayontology.org/
  - category: ProgrammingInterface
    description: REST API for searching identifiers and special keywords, mapping between data sources with a chain-query syntax, and retrieving entries across the integrated BioBTree databases.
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
  - category: GraphProduct
    compatibility:
      - standard: biolink
        version: 4.2.1
    compression: gzip
    description: Human-scoped, Neo4j-ready subgraph of the BioBTree knowledge graph, exported as a biolink-typed KGX graph (~47M nodes / ~151M edges, ~9.6 GB compressed across node and edge files in both TSV and JSON Lines, plus a manifest). A practical projection of the full graph for human-centric biomedical use. Sources without compatible redistribution terms are excluded (full OMIM data, CTD, PanelApp, miRDB, and the SpliceAI and AlphaMissense variant-prediction layers). Published on Zenodo.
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
  - category: GraphProduct
    compression: targz
    description: KGX TSV transform of BioAssay Ontology (BAO), produced by KG-Bioportal from the BioPortal submission. The archive contains BAO_nodes.tsv and BAO_edges.tsv.
    edge_count: 7517
    format: kgx
    id: bao.kg-bioportal
    latest_version: 2.8.19
    name: BAO KGX graph (KG-Bioportal)
    node_count: 6088
    original_source:
      - relation_type: prov:hadPrimarySource
        source: bao
    product_file_size: 106171
    product_url: https://github.com/ncbo/kg-bioportal/releases/download/data-2026.07/BAO.tar.gz
  - category: GraphProduct
    description: KGX edge file for the SLDB graph, with one biolink:genetically_interacts_with edge per gene pair and assay (BAO) and cell line (Cellosaurus) qualifiers.
    format: kgx
    id: sldb.kgx.edges
    name: SLDB KGX Edges
    original_source:
      - relation_type: prov:hadPrimarySource
        source: sldb
    product_file_size: 548415
    product_url: https://raw.githubusercontent.com/monarch-initiative/SLDBGen/master/transform/sl_data_config_edges.tsv
    secondary_source:
      - relation_type: prov:wasInfluencedBy
        source: ensembl
      - relation_type: prov:wasInfluencedBy
        source: bao
      - relation_type: prov:wasInfluencedBy
        source: cellosaurus
publications:
  - authors:
      - Ubbo Visser
      - Saminda Abeyruwan
      - Uma Vempati
      - Robin P Smith
      - Vance Lemmon
      - Stephan C Schürer
    doi: doi:10.1186/1471-2105-12-257
    id: doi:10.1186/1471-2105-12-257
    journal: BMC Bioinformatics
    preferred: true
    title: 'BioAssay Ontology (BAO): a semantic description of bioassays and high-throughput screening results'
    year: '2011'
  - authors:
      - Saminda Abeyruwan
      - Uma D Vempati
      - Hande Küçük-McGinty
      - Ubbo Visser
      - Amar Koleti
      - Ahsan Mir
      - Kunie Sakurai
      - Caty Chung
      - Joshua A Bittker
      - Paul A Clemons
      - Steve Brudz
      - Anosha Siripala
      - Arturo J Morales
      - Martin Romacker
      - David Twomey
      - Svetlana Bureeva
      - Vance Lemmon
      - Stephan C Schürer
    doi: doi:10.1186/2041-1480-5-S1-S5
    id: doi:10.1186/2041-1480-5-S1-S5
    journal: Journal of Biomedical Semantics
    title: 'Evolving BioAssay Ontology (BAO): modularization, integration and applications'
    year: '2014'
repository: https://github.com/BioAssayOntology/BAO
rrid: SCR_002638
semantic_farm_prefixes:
  - bao
---

# BioAssay Ontology

The BioAssay Ontology (BAO) is a formal OWL-DL ontology that establishes common
reference metadata terms and definitions for describing low- and high-throughput
drug and probe screening assays and their results. It captures assay design,
screening formats, detection technologies, perturbagens, biological targets,
endpoints, and measured results.

BAO enables effective integration, aggregation, retrieval, and analysis of
bioassay data across resources such as PubChem and ChEMBL. The ontology is
modularized into reusable components covering biology, properties, and
controlled vocabularies, and is distributed as a complete OWL file alongside its
individual modules.
