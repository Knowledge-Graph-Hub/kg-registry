---
activity_status: active
category: DataSource
contacts:
  - category: Organization
    contact_details:
      - contact_type: email
        value: dictybase@northwestern.edu
      - contact_type: github
        value: dictybase
      - contact_type: url
        value: https://dictybase.dev/
    label: dictyBase Team, Northwestern University
creation_date: '2025-08-13T00:00:00Z'
description: dictyBase is a comprehensive genomic database for the social amoeba Dictyostelium discoideum and related species. It provides genomic, phenotypic, and molecular data including gene annotations, protein sequences, expression data, phenotypes, literature, and community annotations. The database serves as the central resource for Dictyostelium researchers worldwide.
domains:
  - genomics
  - organisms
  - model organisms
homepage_url: https://dictybase.dev/
id: dictybase
infores_id: dictybase
last_modified_date: '2026-12-08T00:00:00Z'
layout: resource_detail
name: dictyBase
products:
  - category: Product
    description: Genome assembly and annotations in GFF format
    format: gff
    id: dictybase.annotations.gff
    name: dictyBase Genome Annotations
    original_source:
      - relation_type: prov:hadPrimarySource
        source: dictybase
    product_url: https://dictybase.dev/downloads
  - category: Product
    description: Genome sequence data in FASTA format
    format: fasta
    id: dictybase.genome.fasta
    name: dictyBase Genome Sequences
    original_source:
      - relation_type: prov:hadPrimarySource
        source: dictybase
    product_url: https://dictybase.dev/downloads
  - category: Product
    description: Protein sequence data in FASTA format
    format: fasta
    id: dictybase.proteins.fasta
    name: dictyBase Protein Sequences
    original_source:
      - relation_type: prov:hadPrimarySource
        source: dictybase
    product_url: https://dictybase.dev/downloads
  - category: ProgrammingInterface
    description: GraphQL API for programmatic access to dictyBase data
    format: graphql
    id: dictybase.graphql.api
    name: dictyBase GraphQL API
    original_source:
      - relation_type: prov:hadPrimarySource
        source: dictybase
    product_url: https://dictybase.dev/graphql
  - category: GraphicalInterface
    description: Web-based browser for exploring Dictyostelium genomes and annotations
    format: http
    id: dictybase.genome.browser
    name: dictyBase Genome Browser
    original_source:
      - relation_type: prov:hadPrimarySource
        source: dictybase
    product_url: https://dictybase.dev/
  - category: GraphicalInterface
    description: Web portal for searching and browsing ncRNA sequences, structures, and annotations
    format: http
    id: rnacentral.portal
    name: RNAcentral Portal
    original_source:
      - relation_type: prov:hadPrimarySource
        source: 5srrnadb
      - relation_type: prov:hadPrimarySource
        source: crd
      - relation_type: prov:hadPrimarySource
        source: dictybase
      - relation_type: prov:hadPrimarySource
        source: ena
      - relation_type: prov:hadPrimarySource
        source: ensembl
      - relation_type: prov:hadPrimarySource
        source: evlncrnas
      - relation_type: prov:hadPrimarySource
        source: expressionatlas
      - relation_type: prov:hadPrimarySource
        source: flybase
      - relation_type: prov:hadPrimarySource
        source: genecards
      - relation_type: prov:hadPrimarySource
        source: greengenes
      - relation_type: prov:hadPrimarySource
        source: gtrnadb
      - relation_type: prov:hadPrimarySource
        source: hgnc
      - relation_type: prov:hadPrimarySource
        source: intact
      - relation_type: prov:hadPrimarySource
        source: lncbase
      - relation_type: prov:hadPrimarySource
        source: lncbook
      - relation_type: prov:hadPrimarySource
        source: lncipedia
      - relation_type: prov:hadPrimarySource
        source: lncrnadb
      - relation_type: prov:hadPrimarySource
        source: malacards
      - relation_type: prov:hadPrimarySource
        source: mgnify
      - relation_type: prov:hadPrimarySource
        source: mirbase
      - relation_type: prov:hadPrimarySource
        source: mirgenedb
      - relation_type: prov:hadPrimarySource
        source: modomics
      - relation_type: prov:hadPrimarySource
        source: noncode
      - relation_type: prov:hadPrimarySource
        source: pdbe
      - relation_type: prov:hadPrimarySource
        source: pirbase
      - relation_type: prov:hadPrimarySource
        source: plncdb
      - relation_type: prov:hadPrimarySource
        source: pombase
      - relation_type: prov:hadPrimarySource
        source: rdp
      - relation_type: prov:hadPrimarySource
        source: rediportal
      - relation_type: prov:hadPrimarySource
        source: rfam
      - relation_type: prov:hadPrimarySource
        source: rgd
      - relation_type: prov:hadPrimarySource
        source: ribocentre
      - relation_type: prov:hadPrimarySource
        source: ribovision
      - relation_type: prov:hadPrimarySource
        source: sgd
      - relation_type: prov:hadPrimarySource
        source: silva
      - relation_type: prov:hadPrimarySource
        source: snodb
      - relation_type: prov:hadPrimarySource
        source: snopy
      - relation_type: prov:hadPrimarySource
        source: snornadatabase
      - relation_type: prov:hadPrimarySource
        source: srpdb
      - relation_type: prov:hadPrimarySource
        source: tair
      - relation_type: prov:hadPrimarySource
        source: tarbase
      - relation_type: prov:hadPrimarySource
        source: tmrnawebsite
      - relation_type: prov:hadPrimarySource
        source: zfin
      - relation_type: prov:hadPrimarySource
        source: zwd
      - relation_type: prov:hadPrimarySource
        source: rnacentral
    product_url: https://rnacentral.org/
  - category: ProgrammingInterface
    description: REST API for programmatic access to RNAcentral data
    format: http
    id: rnacentral.api
    name: RNAcentral REST API
    original_source:
      - relation_type: prov:hadPrimarySource
        source: 5srrnadb
      - relation_type: prov:hadPrimarySource
        source: crd
      - relation_type: prov:hadPrimarySource
        source: dictybase
      - relation_type: prov:hadPrimarySource
        source: ena
      - relation_type: prov:hadPrimarySource
        source: ensembl
      - relation_type: prov:hadPrimarySource
        source: evlncrnas
      - relation_type: prov:hadPrimarySource
        source: expressionatlas
      - relation_type: prov:hadPrimarySource
        source: flybase
      - relation_type: prov:hadPrimarySource
        source: genecards
      - relation_type: prov:hadPrimarySource
        source: greengenes
      - relation_type: prov:hadPrimarySource
        source: gtrnadb
      - relation_type: prov:hadPrimarySource
        source: hgnc
      - relation_type: prov:hadPrimarySource
        source: intact
      - relation_type: prov:hadPrimarySource
        source: lncbase
      - relation_type: prov:hadPrimarySource
        source: lncbook
      - relation_type: prov:hadPrimarySource
        source: lncipedia
      - relation_type: prov:hadPrimarySource
        source: lncrnadb
      - relation_type: prov:hadPrimarySource
        source: malacards
      - relation_type: prov:hadPrimarySource
        source: mgnify
      - relation_type: prov:hadPrimarySource
        source: mirbase
      - relation_type: prov:hadPrimarySource
        source: mirgenedb
      - relation_type: prov:hadPrimarySource
        source: modomics
      - relation_type: prov:hadPrimarySource
        source: noncode
      - relation_type: prov:hadPrimarySource
        source: pdbe
      - relation_type: prov:hadPrimarySource
        source: pirbase
      - relation_type: prov:hadPrimarySource
        source: plncdb
      - relation_type: prov:hadPrimarySource
        source: pombase
      - relation_type: prov:hadPrimarySource
        source: rdp
      - relation_type: prov:hadPrimarySource
        source: rediportal
      - relation_type: prov:hadPrimarySource
        source: rfam
      - relation_type: prov:hadPrimarySource
        source: rgd
      - relation_type: prov:hadPrimarySource
        source: ribocentre
      - relation_type: prov:hadPrimarySource
        source: ribovision
      - relation_type: prov:hadPrimarySource
        source: sgd
      - relation_type: prov:hadPrimarySource
        source: silva
      - relation_type: prov:hadPrimarySource
        source: snodb
      - relation_type: prov:hadPrimarySource
        source: snopy
      - relation_type: prov:hadPrimarySource
        source: snornadatabase
      - relation_type: prov:hadPrimarySource
        source: srpdb
      - relation_type: prov:hadPrimarySource
        source: tair
      - relation_type: prov:hadPrimarySource
        source: tarbase
      - relation_type: prov:hadPrimarySource
        source: tmrnawebsite
      - relation_type: prov:hadPrimarySource
        source: zfin
      - relation_type: prov:hadPrimarySource
        source: zwd
      - relation_type: prov:hadPrimarySource
        source: rnacentral
    product_url: https://rnacentral.org/api
  - category: Product
    description: FTP archive with current and archived release files (sequences and annotations)
    format: http
    id: rnacentral.ftp
    name: RNAcentral FTP Archive
    original_source:
      - relation_type: prov:hadPrimarySource
        source: 5srrnadb
      - relation_type: prov:hadPrimarySource
        source: crd
      - relation_type: prov:hadPrimarySource
        source: dictybase
      - relation_type: prov:hadPrimarySource
        source: ena
      - relation_type: prov:hadPrimarySource
        source: ensembl
      - relation_type: prov:hadPrimarySource
        source: evlncrnas
      - relation_type: prov:hadPrimarySource
        source: expressionatlas
      - relation_type: prov:hadPrimarySource
        source: flybase
      - relation_type: prov:hadPrimarySource
        source: genecards
      - relation_type: prov:hadPrimarySource
        source: greengenes
      - relation_type: prov:hadPrimarySource
        source: gtrnadb
      - relation_type: prov:hadPrimarySource
        source: hgnc
      - relation_type: prov:hadPrimarySource
        source: intact
      - relation_type: prov:hadPrimarySource
        source: lncbase
      - relation_type: prov:hadPrimarySource
        source: lncbook
      - relation_type: prov:hadPrimarySource
        source: lncipedia
      - relation_type: prov:hadPrimarySource
        source: lncrnadb
      - relation_type: prov:hadPrimarySource
        source: malacards
      - relation_type: prov:hadPrimarySource
        source: mgnify
      - relation_type: prov:hadPrimarySource
        source: mirbase
      - relation_type: prov:hadPrimarySource
        source: mirgenedb
      - relation_type: prov:hadPrimarySource
        source: modomics
      - relation_type: prov:hadPrimarySource
        source: noncode
      - relation_type: prov:hadPrimarySource
        source: pdbe
      - relation_type: prov:hadPrimarySource
        source: pirbase
      - relation_type: prov:hadPrimarySource
        source: plncdb
      - relation_type: prov:hadPrimarySource
        source: pombase
      - relation_type: prov:hadPrimarySource
        source: rdp
      - relation_type: prov:hadPrimarySource
        source: rediportal
      - relation_type: prov:hadPrimarySource
        source: rfam
      - relation_type: prov:hadPrimarySource
        source: rgd
      - relation_type: prov:hadPrimarySource
        source: ribocentre
      - relation_type: prov:hadPrimarySource
        source: ribovision
      - relation_type: prov:hadPrimarySource
        source: sgd
      - relation_type: prov:hadPrimarySource
        source: silva
      - relation_type: prov:hadPrimarySource
        source: snodb
      - relation_type: prov:hadPrimarySource
        source: snopy
      - relation_type: prov:hadPrimarySource
        source: snornadatabase
      - relation_type: prov:hadPrimarySource
        source: srpdb
      - relation_type: prov:hadPrimarySource
        source: tair
      - relation_type: prov:hadPrimarySource
        source: tarbase
      - relation_type: prov:hadPrimarySource
        source: tmrnawebsite
      - relation_type: prov:hadPrimarySource
        source: zfin
      - relation_type: prov:hadPrimarySource
        source: zwd
      - relation_type: prov:hadPrimarySource
        source: rnacentral
    product_url: https://ftp.ebi.ac.uk/pub/databases/RNAcentral
  - category: DataModelProduct
    description: Public PostgreSQL database for direct SQL access to RNAcentral data
    format: postgres
    id: rnacentral.public-db
    name: RNAcentral Public Postgres Database
    original_source:
      - relation_type: prov:hadPrimarySource
        source: 5srrnadb
      - relation_type: prov:hadPrimarySource
        source: crd
      - relation_type: prov:hadPrimarySource
        source: dictybase
      - relation_type: prov:hadPrimarySource
        source: ena
      - relation_type: prov:hadPrimarySource
        source: ensembl
      - relation_type: prov:hadPrimarySource
        source: evlncrnas
      - relation_type: prov:hadPrimarySource
        source: expressionatlas
      - relation_type: prov:hadPrimarySource
        source: flybase
      - relation_type: prov:hadPrimarySource
        source: genecards
      - relation_type: prov:hadPrimarySource
        source: greengenes
      - relation_type: prov:hadPrimarySource
        source: gtrnadb
      - relation_type: prov:hadPrimarySource
        source: hgnc
      - relation_type: prov:hadPrimarySource
        source: intact
      - relation_type: prov:hadPrimarySource
        source: lncbase
      - relation_type: prov:hadPrimarySource
        source: lncbook
      - relation_type: prov:hadPrimarySource
        source: lncipedia
      - relation_type: prov:hadPrimarySource
        source: lncrnadb
      - relation_type: prov:hadPrimarySource
        source: malacards
      - relation_type: prov:hadPrimarySource
        source: mgnify
      - relation_type: prov:hadPrimarySource
        source: mirbase
      - relation_type: prov:hadPrimarySource
        source: mirgenedb
      - relation_type: prov:hadPrimarySource
        source: modomics
      - relation_type: prov:hadPrimarySource
        source: noncode
      - relation_type: prov:hadPrimarySource
        source: pdbe
      - relation_type: prov:hadPrimarySource
        source: pirbase
      - relation_type: prov:hadPrimarySource
        source: plncdb
      - relation_type: prov:hadPrimarySource
        source: pombase
      - relation_type: prov:hadPrimarySource
        source: rdp
      - relation_type: prov:hadPrimarySource
        source: rediportal
      - relation_type: prov:hadPrimarySource
        source: rfam
      - relation_type: prov:hadPrimarySource
        source: rgd
      - relation_type: prov:hadPrimarySource
        source: ribocentre
      - relation_type: prov:hadPrimarySource
        source: ribovision
      - relation_type: prov:hadPrimarySource
        source: sgd
      - relation_type: prov:hadPrimarySource
        source: silva
      - relation_type: prov:hadPrimarySource
        source: snodb
      - relation_type: prov:hadPrimarySource
        source: snopy
      - relation_type: prov:hadPrimarySource
        source: snornadatabase
      - relation_type: prov:hadPrimarySource
        source: srpdb
      - relation_type: prov:hadPrimarySource
        source: tair
      - relation_type: prov:hadPrimarySource
        source: tarbase
      - relation_type: prov:hadPrimarySource
        source: tmrnawebsite
      - relation_type: prov:hadPrimarySource
        source: zfin
      - relation_type: prov:hadPrimarySource
        source: zwd
      - relation_type: prov:hadPrimarySource
        source: rnacentral
    product_url: https://rnacentral.org/help/public-database
  - category: GraphProduct
    description: KGX Distribution of KG-Monarch
    edge_count: 16958940
    format: kgx
    id: kg-monarch.graph
    name: KGX Distribution of KG-Monarch
    node_categories:
      - biolink:AnatomicalEntity
      - biolink:BiologicalProcess
      - biolink:Case
      - biolink:Cell
      - biolink:CellularComponent
      - biolink:ChemicalEntity
      - biolink:ClinicalMeasurement
      - biolink:Disease
      - biolink:Drug
      - biolink:Gene
      - biolink:Genotype
      - biolink:LifeStage
      - biolink:MolecularActivity
      - biolink:MolecularEntity
      - biolink:NamedThing
      - biolink:OrganismTaxon
      - biolink:Pathway
      - biolink:PhenotypicFeature
      - biolink:Protein
      - biolink:SequenceVariant
    node_count: 2006605
    original_source:
      - relation_type: prov:hadPrimarySource
        source: alliance
      - relation_type: prov:hadPrimarySource
        source: bgee
      - relation_type: prov:hadPrimarySource
        source: biogrid
      - relation_type: prov:hadPrimarySource
        source: clingen
      - relation_type: prov:hadPrimarySource
        source: clinvar
      - relation_type: prov:hadPrimarySource
        source: ctd
      - relation_type: prov:hadPrimarySource
        source: dictybase
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: hp
      - relation_type: prov:hadPrimarySource
        source: kg-monarch
      - relation_type: prov:hadPrimarySource
        source: maxo
      - relation_type: prov:hadPrimarySource
        source: panther
      - relation_type: prov:hadPrimarySource
        source: phenio
      - relation_type: prov:hadPrimarySource
        source: pombase
      - relation_type: prov:hadPrimarySource
        source: reactome
      - relation_type: prov:hadPrimarySource
        source: string
      - relation_type: prov:hadPrimarySource
        source: xenbase
      - relation_type: prov:hadPrimarySource
        source: zfin
    predicates:
      - biolink:active_in
      - biolink:actively_involved_in
      - biolink:acts_upstream_of
      - biolink:acts_upstream_of_negative_effect
      - biolink:acts_upstream_of_or_within
      - biolink:acts_upstream_of_or_within_negative_effect
      - biolink:acts_upstream_of_or_within_positive_effect
      - biolink:acts_upstream_of_positive_effect
      - biolink:affects
      - biolink:applied_to_treat
      - biolink:associated_with_increased_likelihood_of
      - biolink:capable_of
      - biolink:caused_by
      - biolink:causes
      - biolink:coexists_with
      - biolink:colocalizes_with
      - biolink:contraindicated_in
      - biolink:contributes_to
      - biolink:correlated_with
      - biolink:derives_from
      - biolink:develops_from
      - biolink:diagnoses
      - biolink:directly_physically_interacts_with
      - biolink:disease_has_location
      - biolink:disrupts
      - biolink:enables
      - biolink:expressed_in
      - biolink:expresses
      - biolink:gene_associated_with_condition
      - biolink:genetically_associated_with
      - biolink:has_adverse_event
      - biolink:has_disease
      - biolink:has_gene
      - biolink:has_input
      - biolink:has_mode_of_inheritance
      - biolink:has_output
      - biolink:has_part
      - biolink:has_participant
      - biolink:has_phenotype
      - biolink:has_sequence_variant
      - biolink:homologous_to
      - biolink:in_taxon
      - biolink:interacts_with
      - biolink:is_input_of
      - biolink:is_output_of
      - biolink:is_sequence_variant_of
      - biolink:located_in
      - biolink:location_of
      - biolink:model_of
      - biolink:negatively_correlated_with
      - biolink:occurs_in
      - biolink:orthologous_to
      - biolink:overlaps
      - biolink:part_of
      - biolink:participates_in
      - biolink:positively_correlated_with
      - biolink:preceded_by
      - biolink:precedes
      - biolink:preventative_for_condition
      - biolink:produced_by
      - biolink:produces
      - biolink:regulates
      - biolink:related_to
      - biolink:same_as
      - biolink:subclass_of
      - biolink:temporally_related_to
      - biolink:treats
    product_file_size: 230877741
    product_url: http://data.monarchinitiative.org/monarch-kg/latest/monarch-kg.tar.gz
  - category: GraphProduct
    description: KGX JSON-Lines Distribution of KG-Monarch
    edge_count: 16958940
    format: kgx-jsonl
    id: kg-monarch.graph.jsonl
    name: KGX JSON-L Distribution of KG-Monarch
    node_categories:
      - biolink:AnatomicalEntity
      - biolink:BiologicalProcess
      - biolink:Case
      - biolink:Cell
      - biolink:CellularComponent
      - biolink:ChemicalEntity
      - biolink:ClinicalMeasurement
      - biolink:Disease
      - biolink:Drug
      - biolink:Gene
      - biolink:Genotype
      - biolink:LifeStage
      - biolink:MolecularActivity
      - biolink:MolecularEntity
      - biolink:NamedThing
      - biolink:OrganismTaxon
      - biolink:Pathway
      - biolink:PhenotypicFeature
      - biolink:Protein
      - biolink:SequenceVariant
    node_count: 2006605
    original_source:
      - relation_type: prov:hadPrimarySource
        source: alliance
      - relation_type: prov:hadPrimarySource
        source: bgee
      - relation_type: prov:hadPrimarySource
        source: biogrid
      - relation_type: prov:hadPrimarySource
        source: clingen
      - relation_type: prov:hadPrimarySource
        source: clinvar
      - relation_type: prov:hadPrimarySource
        source: ctd
      - relation_type: prov:hadPrimarySource
        source: dictybase
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: hp
      - relation_type: prov:hadPrimarySource
        source: kg-monarch
      - relation_type: prov:hadPrimarySource
        source: maxo
      - relation_type: prov:hadPrimarySource
        source: panther
      - relation_type: prov:hadPrimarySource
        source: phenio
      - relation_type: prov:hadPrimarySource
        source: pombase
      - relation_type: prov:hadPrimarySource
        source: reactome
      - relation_type: prov:hadPrimarySource
        source: string
      - relation_type: prov:hadPrimarySource
        source: xenbase
      - relation_type: prov:hadPrimarySource
        source: zfin
    predicates:
      - biolink:active_in
      - biolink:actively_involved_in
      - biolink:acts_upstream_of
      - biolink:acts_upstream_of_negative_effect
      - biolink:acts_upstream_of_or_within
      - biolink:acts_upstream_of_or_within_negative_effect
      - biolink:acts_upstream_of_or_within_positive_effect
      - biolink:acts_upstream_of_positive_effect
      - biolink:affects
      - biolink:applied_to_treat
      - biolink:associated_with_increased_likelihood_of
      - biolink:capable_of
      - biolink:caused_by
      - biolink:causes
      - biolink:coexists_with
      - biolink:colocalizes_with
      - biolink:contraindicated_in
      - biolink:contributes_to
      - biolink:correlated_with
      - biolink:derives_from
      - biolink:develops_from
      - biolink:diagnoses
      - biolink:directly_physically_interacts_with
      - biolink:disease_has_location
      - biolink:disrupts
      - biolink:enables
      - biolink:expressed_in
      - biolink:expresses
      - biolink:gene_associated_with_condition
      - biolink:genetically_associated_with
      - biolink:has_adverse_event
      - biolink:has_disease
      - biolink:has_gene
      - biolink:has_input
      - biolink:has_mode_of_inheritance
      - biolink:has_output
      - biolink:has_part
      - biolink:has_participant
      - biolink:has_phenotype
      - biolink:has_sequence_variant
      - biolink:homologous_to
      - biolink:in_taxon
      - biolink:interacts_with
      - biolink:is_input_of
      - biolink:is_output_of
      - biolink:is_sequence_variant_of
      - biolink:located_in
      - biolink:location_of
      - biolink:model_of
      - biolink:negatively_correlated_with
      - biolink:occurs_in
      - biolink:orthologous_to
      - biolink:overlaps
      - biolink:part_of
      - biolink:participates_in
      - biolink:positively_correlated_with
      - biolink:preceded_by
      - biolink:precedes
      - biolink:preventative_for_condition
      - biolink:produced_by
      - biolink:produces
      - biolink:regulates
      - biolink:related_to
      - biolink:same_as
      - biolink:subclass_of
      - biolink:temporally_related_to
      - biolink:treats
    product_file_size: 315667976
    product_url: https://data.monarchinitiative.org/monarch-kg/latest/monarch-kg.jsonl.tar.gz
  - category: GraphProduct
    description: RDF Distribution of KG-Monarch
    edge_count: 16958940
    format: rdfxml
    id: kg-monarch.graph.rdf
    name: RDF Distribution of KG-Monarch
    node_categories:
      - biolink:AnatomicalEntity
      - biolink:BiologicalProcess
      - biolink:Case
      - biolink:Cell
      - biolink:CellularComponent
      - biolink:ChemicalEntity
      - biolink:ClinicalMeasurement
      - biolink:Disease
      - biolink:Drug
      - biolink:Gene
      - biolink:Genotype
      - biolink:LifeStage
      - biolink:MolecularActivity
      - biolink:MolecularEntity
      - biolink:NamedThing
      - biolink:OrganismTaxon
      - biolink:Pathway
      - biolink:PhenotypicFeature
      - biolink:Protein
      - biolink:SequenceVariant
    node_count: 2006605
    original_source:
      - relation_type: prov:hadPrimarySource
        source: alliance
      - relation_type: prov:hadPrimarySource
        source: bgee
      - relation_type: prov:hadPrimarySource
        source: biogrid
      - relation_type: prov:hadPrimarySource
        source: clingen
      - relation_type: prov:hadPrimarySource
        source: clinvar
      - relation_type: prov:hadPrimarySource
        source: ctd
      - relation_type: prov:hadPrimarySource
        source: dictybase
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: hp
      - relation_type: prov:hadPrimarySource
        source: kg-monarch
      - relation_type: prov:hadPrimarySource
        source: maxo
      - relation_type: prov:hadPrimarySource
        source: panther
      - relation_type: prov:hadPrimarySource
        source: phenio
      - relation_type: prov:hadPrimarySource
        source: pombase
      - relation_type: prov:hadPrimarySource
        source: reactome
      - relation_type: prov:hadPrimarySource
        source: string
      - relation_type: prov:hadPrimarySource
        source: xenbase
      - relation_type: prov:hadPrimarySource
        source: zfin
    predicates:
      - biolink:active_in
      - biolink:actively_involved_in
      - biolink:acts_upstream_of
      - biolink:acts_upstream_of_negative_effect
      - biolink:acts_upstream_of_or_within
      - biolink:acts_upstream_of_or_within_negative_effect
      - biolink:acts_upstream_of_or_within_positive_effect
      - biolink:acts_upstream_of_positive_effect
      - biolink:affects
      - biolink:applied_to_treat
      - biolink:associated_with_increased_likelihood_of
      - biolink:capable_of
      - biolink:caused_by
      - biolink:causes
      - biolink:coexists_with
      - biolink:colocalizes_with
      - biolink:contraindicated_in
      - biolink:contributes_to
      - biolink:correlated_with
      - biolink:derives_from
      - biolink:develops_from
      - biolink:diagnoses
      - biolink:directly_physically_interacts_with
      - biolink:disease_has_location
      - biolink:disrupts
      - biolink:enables
      - biolink:expressed_in
      - biolink:expresses
      - biolink:gene_associated_with_condition
      - biolink:genetically_associated_with
      - biolink:has_adverse_event
      - biolink:has_disease
      - biolink:has_gene
      - biolink:has_input
      - biolink:has_mode_of_inheritance
      - biolink:has_output
      - biolink:has_part
      - biolink:has_participant
      - biolink:has_phenotype
      - biolink:has_sequence_variant
      - biolink:homologous_to
      - biolink:in_taxon
      - biolink:interacts_with
      - biolink:is_input_of
      - biolink:is_output_of
      - biolink:is_sequence_variant_of
      - biolink:located_in
      - biolink:location_of
      - biolink:model_of
      - biolink:negatively_correlated_with
      - biolink:occurs_in
      - biolink:orthologous_to
      - biolink:overlaps
      - biolink:part_of
      - biolink:participates_in
      - biolink:positively_correlated_with
      - biolink:preceded_by
      - biolink:precedes
      - biolink:preventative_for_condition
      - biolink:produced_by
      - biolink:produces
      - biolink:regulates
      - biolink:related_to
      - biolink:same_as
      - biolink:subclass_of
      - biolink:temporally_related_to
      - biolink:treats
    product_file_size: 879238775
    product_url: https://data.monarchinitiative.org/monarch-kg/latest/monarch-kg.nt.gz
  - category: GraphProduct
    description: Neo4j Dump of KG-Monarch
    dump_format: neo4j
    edge_count: 16958940
    format: neo4j
    id: kg-monarch.graph.neo4j
    name: Neo4j Dump of KG-Monarch
    node_categories:
      - biolink:AnatomicalEntity
      - biolink:BiologicalProcess
      - biolink:Case
      - biolink:Cell
      - biolink:CellularComponent
      - biolink:ChemicalEntity
      - biolink:ClinicalMeasurement
      - biolink:Disease
      - biolink:Drug
      - biolink:Gene
      - biolink:Genotype
      - biolink:LifeStage
      - biolink:MolecularActivity
      - biolink:MolecularEntity
      - biolink:NamedThing
      - biolink:OrganismTaxon
      - biolink:Pathway
      - biolink:PhenotypicFeature
      - biolink:Protein
      - biolink:SequenceVariant
    node_count: 2006605
    original_source:
      - relation_type: prov:hadPrimarySource
        source: alliance
      - relation_type: prov:hadPrimarySource
        source: bgee
      - relation_type: prov:hadPrimarySource
        source: biogrid
      - relation_type: prov:hadPrimarySource
        source: clingen
      - relation_type: prov:hadPrimarySource
        source: clinvar
      - relation_type: prov:hadPrimarySource
        source: ctd
      - relation_type: prov:hadPrimarySource
        source: dictybase
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: hp
      - relation_type: prov:hadPrimarySource
        source: kg-monarch
      - relation_type: prov:hadPrimarySource
        source: maxo
      - relation_type: prov:hadPrimarySource
        source: panther
      - relation_type: prov:hadPrimarySource
        source: phenio
      - relation_type: prov:hadPrimarySource
        source: pombase
      - relation_type: prov:hadPrimarySource
        source: reactome
      - relation_type: prov:hadPrimarySource
        source: string
      - relation_type: prov:hadPrimarySource
        source: xenbase
      - relation_type: prov:hadPrimarySource
        source: zfin
    predicates:
      - biolink:active_in
      - biolink:actively_involved_in
      - biolink:acts_upstream_of
      - biolink:acts_upstream_of_negative_effect
      - biolink:acts_upstream_of_or_within
      - biolink:acts_upstream_of_or_within_negative_effect
      - biolink:acts_upstream_of_or_within_positive_effect
      - biolink:acts_upstream_of_positive_effect
      - biolink:affects
      - biolink:applied_to_treat
      - biolink:associated_with_increased_likelihood_of
      - biolink:capable_of
      - biolink:caused_by
      - biolink:causes
      - biolink:coexists_with
      - biolink:colocalizes_with
      - biolink:contraindicated_in
      - biolink:contributes_to
      - biolink:correlated_with
      - biolink:derives_from
      - biolink:develops_from
      - biolink:diagnoses
      - biolink:directly_physically_interacts_with
      - biolink:disease_has_location
      - biolink:disrupts
      - biolink:enables
      - biolink:expressed_in
      - biolink:expresses
      - biolink:gene_associated_with_condition
      - biolink:genetically_associated_with
      - biolink:has_adverse_event
      - biolink:has_disease
      - biolink:has_gene
      - biolink:has_input
      - biolink:has_mode_of_inheritance
      - biolink:has_output
      - biolink:has_part
      - biolink:has_participant
      - biolink:has_phenotype
      - biolink:has_sequence_variant
      - biolink:homologous_to
      - biolink:in_taxon
      - biolink:interacts_with
      - biolink:is_input_of
      - biolink:is_output_of
      - biolink:is_sequence_variant_of
      - biolink:located_in
      - biolink:location_of
      - biolink:model_of
      - biolink:negatively_correlated_with
      - biolink:occurs_in
      - biolink:orthologous_to
      - biolink:overlaps
      - biolink:part_of
      - biolink:participates_in
      - biolink:positively_correlated_with
      - biolink:preceded_by
      - biolink:precedes
      - biolink:preventative_for_condition
      - biolink:produced_by
      - biolink:produces
      - biolink:regulates
      - biolink:related_to
      - biolink:same_as
      - biolink:subclass_of
      - biolink:temporally_related_to
      - biolink:treats
    product_file_size: 1438250397
    product_url: https://data.monarchinitiative.org/monarch-kg/latest/monarch-kg.neo4j.dump
    warnings: []
  - category: GraphProduct
    description: DuckDB database of KG-Monarch
    edge_count: 16958940
    format: mixed
    id: kg-monarch.graph.duckdb
    name: DuckDB database of KG-Monarch
    node_categories:
      - biolink:AnatomicalEntity
      - biolink:BiologicalProcess
      - biolink:Case
      - biolink:Cell
      - biolink:CellularComponent
      - biolink:ChemicalEntity
      - biolink:ClinicalMeasurement
      - biolink:Disease
      - biolink:Drug
      - biolink:Gene
      - biolink:Genotype
      - biolink:LifeStage
      - biolink:MolecularActivity
      - biolink:MolecularEntity
      - biolink:NamedThing
      - biolink:OrganismTaxon
      - biolink:Pathway
      - biolink:PhenotypicFeature
      - biolink:Protein
      - biolink:SequenceVariant
    node_count: 2006605
    original_source:
      - relation_type: prov:hadPrimarySource
        source: alliance
      - relation_type: prov:hadPrimarySource
        source: bgee
      - relation_type: prov:hadPrimarySource
        source: biogrid
      - relation_type: prov:hadPrimarySource
        source: clingen
      - relation_type: prov:hadPrimarySource
        source: clinvar
      - relation_type: prov:hadPrimarySource
        source: ctd
      - relation_type: prov:hadPrimarySource
        source: dictybase
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: hp
      - relation_type: prov:hadPrimarySource
        source: kg-monarch
      - relation_type: prov:hadPrimarySource
        source: maxo
      - relation_type: prov:hadPrimarySource
        source: panther
      - relation_type: prov:hadPrimarySource
        source: phenio
      - relation_type: prov:hadPrimarySource
        source: pombase
      - relation_type: prov:hadPrimarySource
        source: reactome
      - relation_type: prov:hadPrimarySource
        source: string
      - relation_type: prov:hadPrimarySource
        source: xenbase
      - relation_type: prov:hadPrimarySource
        source: zfin
    predicates:
      - biolink:active_in
      - biolink:actively_involved_in
      - biolink:acts_upstream_of
      - biolink:acts_upstream_of_negative_effect
      - biolink:acts_upstream_of_or_within
      - biolink:acts_upstream_of_or_within_negative_effect
      - biolink:acts_upstream_of_or_within_positive_effect
      - biolink:acts_upstream_of_positive_effect
      - biolink:affects
      - biolink:applied_to_treat
      - biolink:associated_with_increased_likelihood_of
      - biolink:capable_of
      - biolink:caused_by
      - biolink:causes
      - biolink:coexists_with
      - biolink:colocalizes_with
      - biolink:contraindicated_in
      - biolink:contributes_to
      - biolink:correlated_with
      - biolink:derives_from
      - biolink:develops_from
      - biolink:diagnoses
      - biolink:directly_physically_interacts_with
      - biolink:disease_has_location
      - biolink:disrupts
      - biolink:enables
      - biolink:expressed_in
      - biolink:expresses
      - biolink:gene_associated_with_condition
      - biolink:genetically_associated_with
      - biolink:has_adverse_event
      - biolink:has_disease
      - biolink:has_gene
      - biolink:has_input
      - biolink:has_mode_of_inheritance
      - biolink:has_output
      - biolink:has_part
      - biolink:has_participant
      - biolink:has_phenotype
      - biolink:has_sequence_variant
      - biolink:homologous_to
      - biolink:in_taxon
      - biolink:interacts_with
      - biolink:is_input_of
      - biolink:is_output_of
      - biolink:is_sequence_variant_of
      - biolink:located_in
      - biolink:location_of
      - biolink:model_of
      - biolink:negatively_correlated_with
      - biolink:occurs_in
      - biolink:orthologous_to
      - biolink:overlaps
      - biolink:part_of
      - biolink:participates_in
      - biolink:positively_correlated_with
      - biolink:preceded_by
      - biolink:precedes
      - biolink:preventative_for_condition
      - biolink:produced_by
      - biolink:produces
      - biolink:regulates
      - biolink:related_to
      - biolink:same_as
      - biolink:subclass_of
      - biolink:temporally_related_to
      - biolink:treats
    product_file_size: 6827814912
    product_url: https://data.monarchinitiative.org/monarch-kg/latest/monarch-kg.duckdb
  - category: GraphProduct
    compression: targz
    description: KGX JSON-Lines Distribution of KG-Monarch (Edges)
    edge_count: 16958940
    format: kgx-jsonl
    id: kg-monarch.graph.jsonl.edges
    name: KGX JSON-L Distribution of KG-Monarch Edges
    node_categories:
      - biolink:AnatomicalEntity
      - biolink:BiologicalProcess
      - biolink:Case
      - biolink:Cell
      - biolink:CellularComponent
      - biolink:ChemicalEntity
      - biolink:ClinicalMeasurement
      - biolink:Disease
      - biolink:Drug
      - biolink:Gene
      - biolink:Genotype
      - biolink:LifeStage
      - biolink:MolecularActivity
      - biolink:MolecularEntity
      - biolink:NamedThing
      - biolink:OrganismTaxon
      - biolink:Pathway
      - biolink:PhenotypicFeature
      - biolink:Protein
      - biolink:SequenceVariant
    node_count: 2006605
    original_source:
      - relation_type: prov:hadPrimarySource
        source: alliance
      - relation_type: prov:hadPrimarySource
        source: bgee
      - relation_type: prov:hadPrimarySource
        source: biogrid
      - relation_type: prov:hadPrimarySource
        source: clingen
      - relation_type: prov:hadPrimarySource
        source: clinvar
      - relation_type: prov:hadPrimarySource
        source: ctd
      - relation_type: prov:hadPrimarySource
        source: dictybase
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: hp
      - relation_type: prov:hadPrimarySource
        source: kg-monarch
      - relation_type: prov:hadPrimarySource
        source: maxo
      - relation_type: prov:hadPrimarySource
        source: panther
      - relation_type: prov:hadPrimarySource
        source: phenio
      - relation_type: prov:hadPrimarySource
        source: pombase
      - relation_type: prov:hadPrimarySource
        source: reactome
      - relation_type: prov:hadPrimarySource
        source: string
      - relation_type: prov:hadPrimarySource
        source: xenbase
      - relation_type: prov:hadPrimarySource
        source: zfin
    predicates:
      - biolink:active_in
      - biolink:actively_involved_in
      - biolink:acts_upstream_of
      - biolink:acts_upstream_of_negative_effect
      - biolink:acts_upstream_of_or_within
      - biolink:acts_upstream_of_or_within_negative_effect
      - biolink:acts_upstream_of_or_within_positive_effect
      - biolink:acts_upstream_of_positive_effect
      - biolink:affects
      - biolink:applied_to_treat
      - biolink:associated_with_increased_likelihood_of
      - biolink:capable_of
      - biolink:caused_by
      - biolink:causes
      - biolink:coexists_with
      - biolink:colocalizes_with
      - biolink:contraindicated_in
      - biolink:contributes_to
      - biolink:correlated_with
      - biolink:derives_from
      - biolink:develops_from
      - biolink:diagnoses
      - biolink:directly_physically_interacts_with
      - biolink:disease_has_location
      - biolink:disrupts
      - biolink:enables
      - biolink:expressed_in
      - biolink:expresses
      - biolink:gene_associated_with_condition
      - biolink:genetically_associated_with
      - biolink:has_adverse_event
      - biolink:has_disease
      - biolink:has_gene
      - biolink:has_input
      - biolink:has_mode_of_inheritance
      - biolink:has_output
      - biolink:has_part
      - biolink:has_participant
      - biolink:has_phenotype
      - biolink:has_sequence_variant
      - biolink:homologous_to
      - biolink:in_taxon
      - biolink:interacts_with
      - biolink:is_input_of
      - biolink:is_output_of
      - biolink:is_sequence_variant_of
      - biolink:located_in
      - biolink:location_of
      - biolink:model_of
      - biolink:negatively_correlated_with
      - biolink:occurs_in
      - biolink:orthologous_to
      - biolink:overlaps
      - biolink:part_of
      - biolink:participates_in
      - biolink:positively_correlated_with
      - biolink:preceded_by
      - biolink:precedes
      - biolink:preventative_for_condition
      - biolink:produced_by
      - biolink:produces
      - biolink:regulates
      - biolink:related_to
      - biolink:same_as
      - biolink:subclass_of
      - biolink:temporally_related_to
      - biolink:treats
    product_file_size: 487854288
    product_url: https://data.monarchinitiative.org/monarch-kg/latest/monarch-kg.jsonl.tar.gz
  - category: GraphProduct
    compression: targz
    description: KGX JSON-Lines Distribution of KG-Monarch (Nodes)
    edge_count: 16958940
    format: kgx-jsonl
    id: kg-monarch.graph.jsonl.nodes
    name: KGX JSON-L Distribution of KG-Monarch Nodes
    node_categories:
      - biolink:AnatomicalEntity
      - biolink:BiologicalProcess
      - biolink:Case
      - biolink:Cell
      - biolink:CellularComponent
      - biolink:ChemicalEntity
      - biolink:ClinicalMeasurement
      - biolink:Disease
      - biolink:Drug
      - biolink:Gene
      - biolink:Genotype
      - biolink:LifeStage
      - biolink:MolecularActivity
      - biolink:MolecularEntity
      - biolink:NamedThing
      - biolink:OrganismTaxon
      - biolink:Pathway
      - biolink:PhenotypicFeature
      - biolink:Protein
      - biolink:SequenceVariant
    node_count: 2006605
    original_source:
      - relation_type: prov:hadPrimarySource
        source: alliance
      - relation_type: prov:hadPrimarySource
        source: bgee
      - relation_type: prov:hadPrimarySource
        source: biogrid
      - relation_type: prov:hadPrimarySource
        source: clingen
      - relation_type: prov:hadPrimarySource
        source: clinvar
      - relation_type: prov:hadPrimarySource
        source: ctd
      - relation_type: prov:hadPrimarySource
        source: dictybase
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: hp
      - relation_type: prov:hadPrimarySource
        source: kg-monarch
      - relation_type: prov:hadPrimarySource
        source: maxo
      - relation_type: prov:hadPrimarySource
        source: panther
      - relation_type: prov:hadPrimarySource
        source: phenio
      - relation_type: prov:hadPrimarySource
        source: pombase
      - relation_type: prov:hadPrimarySource
        source: reactome
      - relation_type: prov:hadPrimarySource
        source: string
      - relation_type: prov:hadPrimarySource
        source: xenbase
      - relation_type: prov:hadPrimarySource
        source: zfin
    predicates:
      - biolink:active_in
      - biolink:actively_involved_in
      - biolink:acts_upstream_of
      - biolink:acts_upstream_of_negative_effect
      - biolink:acts_upstream_of_or_within
      - biolink:acts_upstream_of_or_within_negative_effect
      - biolink:acts_upstream_of_or_within_positive_effect
      - biolink:acts_upstream_of_positive_effect
      - biolink:affects
      - biolink:applied_to_treat
      - biolink:associated_with_increased_likelihood_of
      - biolink:capable_of
      - biolink:caused_by
      - biolink:causes
      - biolink:coexists_with
      - biolink:colocalizes_with
      - biolink:contraindicated_in
      - biolink:contributes_to
      - biolink:correlated_with
      - biolink:derives_from
      - biolink:develops_from
      - biolink:diagnoses
      - biolink:directly_physically_interacts_with
      - biolink:disease_has_location
      - biolink:disrupts
      - biolink:enables
      - biolink:expressed_in
      - biolink:expresses
      - biolink:gene_associated_with_condition
      - biolink:genetically_associated_with
      - biolink:has_adverse_event
      - biolink:has_disease
      - biolink:has_gene
      - biolink:has_input
      - biolink:has_mode_of_inheritance
      - biolink:has_output
      - biolink:has_part
      - biolink:has_participant
      - biolink:has_phenotype
      - biolink:has_sequence_variant
      - biolink:homologous_to
      - biolink:in_taxon
      - biolink:interacts_with
      - biolink:is_input_of
      - biolink:is_output_of
      - biolink:is_sequence_variant_of
      - biolink:located_in
      - biolink:location_of
      - biolink:model_of
      - biolink:negatively_correlated_with
      - biolink:occurs_in
      - biolink:orthologous_to
      - biolink:overlaps
      - biolink:part_of
      - biolink:participates_in
      - biolink:positively_correlated_with
      - biolink:preceded_by
      - biolink:precedes
      - biolink:preventative_for_condition
      - biolink:produced_by
      - biolink:produces
      - biolink:regulates
      - biolink:related_to
      - biolink:same_as
      - biolink:subclass_of
      - biolink:temporally_related_to
      - biolink:treats
    product_file_size: 487854288
    product_url: https://data.monarchinitiative.org/monarch-kg/latest/monarch-kg.jsonl.tar.gz
  - category: GraphProduct
    description: Neo4j Dump of KG-Monarch Edges
    edge_count: 16958940
    format: neo4j
    id: kg-monarch.graph.neo4j.edges
    name: Neo4j Dump of KG-Monarch Edges
    node_categories:
      - biolink:AnatomicalEntity
      - biolink:BiologicalProcess
      - biolink:Case
      - biolink:Cell
      - biolink:CellularComponent
      - biolink:ChemicalEntity
      - biolink:ClinicalMeasurement
      - biolink:Disease
      - biolink:Drug
      - biolink:Gene
      - biolink:Genotype
      - biolink:LifeStage
      - biolink:MolecularActivity
      - biolink:MolecularEntity
      - biolink:NamedThing
      - biolink:OrganismTaxon
      - biolink:Pathway
      - biolink:PhenotypicFeature
      - biolink:Protein
      - biolink:SequenceVariant
    node_count: 2006605
    original_source:
      - relation_type: prov:hadPrimarySource
        source: alliance
      - relation_type: prov:hadPrimarySource
        source: bgee
      - relation_type: prov:hadPrimarySource
        source: biogrid
      - relation_type: prov:hadPrimarySource
        source: clingen
      - relation_type: prov:hadPrimarySource
        source: clinvar
      - relation_type: prov:hadPrimarySource
        source: ctd
      - relation_type: prov:hadPrimarySource
        source: dictybase
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: hp
      - relation_type: prov:hadPrimarySource
        source: kg-monarch
      - relation_type: prov:hadPrimarySource
        source: maxo
      - relation_type: prov:hadPrimarySource
        source: panther
      - relation_type: prov:hadPrimarySource
        source: phenio
      - relation_type: prov:hadPrimarySource
        source: pombase
      - relation_type: prov:hadPrimarySource
        source: reactome
      - relation_type: prov:hadPrimarySource
        source: string
      - relation_type: prov:hadPrimarySource
        source: xenbase
      - relation_type: prov:hadPrimarySource
        source: zfin
    predicates:
      - biolink:active_in
      - biolink:actively_involved_in
      - biolink:acts_upstream_of
      - biolink:acts_upstream_of_negative_effect
      - biolink:acts_upstream_of_or_within
      - biolink:acts_upstream_of_or_within_negative_effect
      - biolink:acts_upstream_of_or_within_positive_effect
      - biolink:acts_upstream_of_positive_effect
      - biolink:affects
      - biolink:applied_to_treat
      - biolink:associated_with_increased_likelihood_of
      - biolink:capable_of
      - biolink:caused_by
      - biolink:causes
      - biolink:coexists_with
      - biolink:colocalizes_with
      - biolink:contraindicated_in
      - biolink:contributes_to
      - biolink:correlated_with
      - biolink:derives_from
      - biolink:develops_from
      - biolink:diagnoses
      - biolink:directly_physically_interacts_with
      - biolink:disease_has_location
      - biolink:disrupts
      - biolink:enables
      - biolink:expressed_in
      - biolink:expresses
      - biolink:gene_associated_with_condition
      - biolink:genetically_associated_with
      - biolink:has_adverse_event
      - biolink:has_disease
      - biolink:has_gene
      - biolink:has_input
      - biolink:has_mode_of_inheritance
      - biolink:has_output
      - biolink:has_part
      - biolink:has_participant
      - biolink:has_phenotype
      - biolink:has_sequence_variant
      - biolink:homologous_to
      - biolink:in_taxon
      - biolink:interacts_with
      - biolink:is_input_of
      - biolink:is_output_of
      - biolink:is_sequence_variant_of
      - biolink:located_in
      - biolink:location_of
      - biolink:model_of
      - biolink:negatively_correlated_with
      - biolink:occurs_in
      - biolink:orthologous_to
      - biolink:overlaps
      - biolink:part_of
      - biolink:participates_in
      - biolink:positively_correlated_with
      - biolink:preceded_by
      - biolink:precedes
      - biolink:preventative_for_condition
      - biolink:produced_by
      - biolink:produces
      - biolink:regulates
      - biolink:related_to
      - biolink:same_as
      - biolink:subclass_of
      - biolink:temporally_related_to
      - biolink:treats
    product_file_size: 4386388748
    product_url: https://data.monarchinitiative.org/monarch-kg/latest/monarch-kg_edges.neo4j.csv
  - category: GraphProduct
    description: Neo4j Dump of KG-Monarch Nodes
    edge_count: 16958940
    format: neo4j
    id: kg-monarch.graph.neo4j.nodes
    name: Neo4j Dump of KG-Monarch Nodes
    node_categories:
      - biolink:AnatomicalEntity
      - biolink:BiologicalProcess
      - biolink:Case
      - biolink:Cell
      - biolink:CellularComponent
      - biolink:ChemicalEntity
      - biolink:ClinicalMeasurement
      - biolink:Disease
      - biolink:Drug
      - biolink:Gene
      - biolink:Genotype
      - biolink:LifeStage
      - biolink:MolecularActivity
      - biolink:MolecularEntity
      - biolink:NamedThing
      - biolink:OrganismTaxon
      - biolink:Pathway
      - biolink:PhenotypicFeature
      - biolink:Protein
      - biolink:SequenceVariant
    node_count: 2006605
    original_source:
      - relation_type: prov:hadPrimarySource
        source: alliance
      - relation_type: prov:hadPrimarySource
        source: bgee
      - relation_type: prov:hadPrimarySource
        source: biogrid
      - relation_type: prov:hadPrimarySource
        source: clingen
      - relation_type: prov:hadPrimarySource
        source: clinvar
      - relation_type: prov:hadPrimarySource
        source: ctd
      - relation_type: prov:hadPrimarySource
        source: dictybase
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: hp
      - relation_type: prov:hadPrimarySource
        source: kg-monarch
      - relation_type: prov:hadPrimarySource
        source: maxo
      - relation_type: prov:hadPrimarySource
        source: panther
      - relation_type: prov:hadPrimarySource
        source: phenio
      - relation_type: prov:hadPrimarySource
        source: pombase
      - relation_type: prov:hadPrimarySource
        source: reactome
      - relation_type: prov:hadPrimarySource
        source: string
      - relation_type: prov:hadPrimarySource
        source: xenbase
      - relation_type: prov:hadPrimarySource
        source: zfin
    predicates:
      - biolink:active_in
      - biolink:actively_involved_in
      - biolink:acts_upstream_of
      - biolink:acts_upstream_of_negative_effect
      - biolink:acts_upstream_of_or_within
      - biolink:acts_upstream_of_or_within_negative_effect
      - biolink:acts_upstream_of_or_within_positive_effect
      - biolink:acts_upstream_of_positive_effect
      - biolink:affects
      - biolink:applied_to_treat
      - biolink:associated_with_increased_likelihood_of
      - biolink:capable_of
      - biolink:caused_by
      - biolink:causes
      - biolink:coexists_with
      - biolink:colocalizes_with
      - biolink:contraindicated_in
      - biolink:contributes_to
      - biolink:correlated_with
      - biolink:derives_from
      - biolink:develops_from
      - biolink:diagnoses
      - biolink:directly_physically_interacts_with
      - biolink:disease_has_location
      - biolink:disrupts
      - biolink:enables
      - biolink:expressed_in
      - biolink:expresses
      - biolink:gene_associated_with_condition
      - biolink:genetically_associated_with
      - biolink:has_adverse_event
      - biolink:has_disease
      - biolink:has_gene
      - biolink:has_input
      - biolink:has_mode_of_inheritance
      - biolink:has_output
      - biolink:has_part
      - biolink:has_participant
      - biolink:has_phenotype
      - biolink:has_sequence_variant
      - biolink:homologous_to
      - biolink:in_taxon
      - biolink:interacts_with
      - biolink:is_input_of
      - biolink:is_output_of
      - biolink:is_sequence_variant_of
      - biolink:located_in
      - biolink:location_of
      - biolink:model_of
      - biolink:negatively_correlated_with
      - biolink:occurs_in
      - biolink:orthologous_to
      - biolink:overlaps
      - biolink:part_of
      - biolink:participates_in
      - biolink:positively_correlated_with
      - biolink:preceded_by
      - biolink:precedes
      - biolink:preventative_for_condition
      - biolink:produced_by
      - biolink:produces
      - biolink:regulates
      - biolink:related_to
      - biolink:same_as
      - biolink:subclass_of
      - biolink:temporally_related_to
      - biolink:treats
    product_file_size: 349573789
    product_url: https://data.monarchinitiative.org/monarch-kg/latest/monarch-kg_nodes.neo4j.csv
  - category: Product
    description: dictybase.gene Nodes TSV
    format: tsv
    id: obo-db-ingest.dictybase.gene.tsv
    license:
      id: https://creativecommons.org/licenses/by-sa/4.0/
      label: CC-BY-SA-4.0
    name: dictybase.gene Nodes TSV
    original_source:
      - relation_type: prov:hadPrimarySource
        source: dictybase
      - relation_type: prov:hadPrimarySource
        source: obo-db-ingest
    product_file_size: 197677
    product_url: https://w3id.org/biopragmatics/resources/dictybase.gene/dictybase.gene.tsv
  - category: GraphProduct
    compression: targz
    description: KGX Distribution of KG-Alzheimers
    format: kgx
    id: kg-alzheimers.graph
    name: KGX Distribution of KG-Alzheimers
    original_source:
      - relation_type: prov:hadPrimarySource
        source: kg-alzheimers
      - relation_type: prov:hadPrimarySource
        source: monarchinitiative
      - relation_type: prov:hadPrimarySource
        source: phenio
      - relation_type: prov:hadPrimarySource
        source: mondo
      - relation_type: prov:hadPrimarySource
        source: hp
      - relation_type: prov:hadPrimarySource
        source: alliance
      - relation_type: prov:hadPrimarySource
        source: bgee
      - relation_type: prov:hadPrimarySource
        source: biogrid
      - relation_type: prov:hadPrimarySource
        source: ctd
      - relation_type: prov:hadPrimarySource
        source: dictybase
      - relation_type: prov:hadPrimarySource
        source: flybase
      - relation_type: prov:hadPrimarySource
        source: hgnc
      - relation_type: prov:hadPrimarySource
        source: mgi
      - relation_type: prov:hadPrimarySource
        source: ncbigene
      - relation_type: prov:hadPrimarySource
        source: panther
      - relation_type: prov:hadPrimarySource
        source: pombase
      - relation_type: prov:hadPrimarySource
        source: reactome
      - relation_type: prov:hadPrimarySource
        source: rgd
      - relation_type: prov:hadPrimarySource
        source: sgd
      - relation_type: prov:hadPrimarySource
        source: string
      - relation_type: prov:hadPrimarySource
        source: xenbase
      - relation_type: prov:hadPrimarySource
        source: zfin
      - relation_type: prov:hadPrimarySource
        source: chebi
      - relation_type: prov:hadPrimarySource
        source: mesh
    product_file_size: 210868256
    product_url: https://kg-hub.berkeleybop.io/kg-alzheimers/current/kg-alzheimers.tar.gz
    warnings:
      - File was not able to be retrieved when checked on 2026-07-01; no live download location was found (GitHub releases, kghub.io/current, and Zenodo all return 404 or have no published artifact).
  - category: GraphProduct
    description: KGX distribution of the SRI-Reference KG
    format: kgx
    id: sri-reference-kg.graph
    name: SRI-Reference KG (KGX distribution)
    original_source:
      - relation_type: prov:hadPrimarySource
        source: sri-reference-kg
      - relation_type: prov:hadPrimarySource
        source: alliance
      - relation_type: prov:hadPrimarySource
        source: bgee
      - relation_type: prov:hadPrimarySource
        source: biogrid
      - relation_type: prov:hadPrimarySource
        source: clingen
      - relation_type: prov:hadPrimarySource
        source: clinvar
      - relation_type: prov:hadPrimarySource
        source: ctd
      - relation_type: prov:hadPrimarySource
        source: dictybase
      - relation_type: prov:hadPrimarySource
        source: flybase
      - relation_type: prov:hadPrimarySource
        source: goa
      - relation_type: prov:hadPrimarySource
        source: hgnc
      - relation_type: prov:hadPrimarySource
        source: mgi
      - relation_type: prov:hadPrimarySource
        source: ncbigene
      - relation_type: prov:hadPrimarySource
        source: omim
      - relation_type: prov:hadPrimarySource
        source: orphanet
      - relation_type: prov:hadPrimarySource
        source: panther
      - relation_type: prov:hadPrimarySource
        source: pombase
      - relation_type: prov:hadPrimarySource
        source: reactome
      - relation_type: prov:hadPrimarySource
        source: rgd
      - relation_type: prov:hadPrimarySource
        source: sgd
      - relation_type: prov:hadPrimarySource
        source: string
      - relation_type: prov:hadPrimarySource
        source: wormbase
      - relation_type: prov:hadPrimarySource
        source: xenbase
      - relation_type: prov:hadPrimarySource
        source: zfin
      - relation_type: prov:hadPrimarySource
        source: phenio
      - relation_type: prov:hadPrimarySource
        source: bfo
      - relation_type: prov:hadPrimarySource
        source: bspo
      - relation_type: prov:hadPrimarySource
        source: chebi
      - relation_type: prov:hadPrimarySource
        source: cl
      - relation_type: prov:hadPrimarySource
        source: ddanat
      - relation_type: prov:hadPrimarySource
        source: ddpheno
      - relation_type: prov:hadPrimarySource
        source: doid
      - relation_type: prov:hadPrimarySource
        source: dpo
      - relation_type: prov:hadPrimarySource
        source: eco
      - relation_type: prov:hadPrimarySource
        source: emapa
      - relation_type: prov:hadPrimarySource
        source: fbbt
      - relation_type: prov:hadPrimarySource
        source: fbdv
      - relation_type: prov:hadPrimarySource
        source: foodon
      - relation_type: prov:hadPrimarySource
        source: fypo
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: hp
      - relation_type: prov:hadPrimarySource
        source: hsapdv
      - relation_type: prov:hadPrimarySource
        source: maxo
      - relation_type: prov:hadPrimarySource
        source: mondo
      - relation_type: prov:hadPrimarySource
        source: mp
      - relation_type: prov:hadPrimarySource
        source: mpath
      - relation_type: prov:hadPrimarySource
        source: nbo
      - relation_type: prov:hadPrimarySource
        source: ncbitaxon
      - relation_type: prov:hadPrimarySource
        source: ncit
      - relation_type: prov:hadPrimarySource
        source: oba
      - relation_type: prov:hadPrimarySource
        source: ordo
      - relation_type: prov:hadPrimarySource
        source: pato
      - relation_type: prov:hadPrimarySource
        source: pr
      - relation_type: prov:hadPrimarySource
        source: ro
      - relation_type: prov:hadPrimarySource
        source: so
      - relation_type: prov:hadPrimarySource
        source: uberon
      - relation_type: prov:hadPrimarySource
        source: upheno
      - relation_type: prov:hadPrimarySource
        source: wbbt
      - relation_type: prov:hadPrimarySource
        source: wbls
      - relation_type: prov:hadPrimarySource
        source: wbphenotype
      - relation_type: prov:hadPrimarySource
        source: xao
      - relation_type: prov:hadPrimarySource
        source: xpo
      - relation_type: prov:hadPrimarySource
        source: zfa
      - relation_type: prov:hadPrimarySource
        source: zfs
      - relation_type: prov:hadPrimarySource
        source: zp
      - relation_type: prov:hadPrimarySource
        source: icd10cm
      - relation_type: prov:hadPrimarySource
        source: icd11
      - relation_type: prov:hadPrimarySource
        source: decipher
      - relation_type: prov:hadPrimarySource
        source: mmrrc
      - relation_type: prov:hadPrimarySource
        source: cureid
      - relation_type: prov:hadPrimarySource
        source: phenopacket-store
    product_file_size: 230046094
    product_url: https://data.monarchinitiative.org/monarch-kg-dev/latest/monarch-kg.tar.gz
  - category: OntologyProduct
    description: OWL release of neo
    format: owl
    id: neo.model
    name: neo OWL release
    original_source:
      - relation_type: prov:hadPrimarySource
        source: neo
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: goa
      - relation_type: prov:hadPrimarySource
        source: uniprot
      - relation_type: prov:hadPrimarySource
        source: sgd
      - relation_type: prov:hadPrimarySource
        source: pombase
      - relation_type: prov:hadPrimarySource
        source: mgi
      - relation_type: prov:hadPrimarySource
        source: zfin
      - relation_type: prov:hadPrimarySource
        source: rgd
      - relation_type: prov:hadPrimarySource
        source: dictybase
      - relation_type: prov:hadPrimarySource
        source: flybase
      - relation_type: prov:hadPrimarySource
        source: tair
      - relation_type: prov:hadPrimarySource
        source: wormbase
      - relation_type: prov:hadPrimarySource
        source: xenbase
      - relation_type: prov:hadPrimarySource
        source: ecocyc
      - relation_type: prov:hadPrimarySource
        source: kg-covid-19
      - relation_type: prov:hadPrimarySource
        source: pr
      - relation_type: prov:hadPrimarySource
        source: rnacentral
    product_file_size: 2142188184
    product_url: http://purl.obolibrary.org/obo/go/noctua/neo.owl
  - category: OntologyProduct
    description: OBO format release of NEO, built from the same weekly GPI-based build as neo.owl.
    format: obo
    id: neo.obo
    name: NEO (OBO format)
    original_source:
      - relation_type: prov:hadPrimarySource
        source: neo
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: goa
      - relation_type: prov:hadPrimarySource
        source: uniprot
      - relation_type: prov:hadPrimarySource
        source: sgd
      - relation_type: prov:hadPrimarySource
        source: pombase
      - relation_type: prov:hadPrimarySource
        source: mgi
      - relation_type: prov:hadPrimarySource
        source: zfin
      - relation_type: prov:hadPrimarySource
        source: rgd
      - relation_type: prov:hadPrimarySource
        source: dictybase
      - relation_type: prov:hadPrimarySource
        source: flybase
      - relation_type: prov:hadPrimarySource
        source: tair
      - relation_type: prov:hadPrimarySource
        source: wormbase
      - relation_type: prov:hadPrimarySource
        source: xenbase
      - relation_type: prov:hadPrimarySource
        source: ecocyc
      - relation_type: prov:hadPrimarySource
        source: kg-covid-19
      - relation_type: prov:hadPrimarySource
        source: pr
      - relation_type: prov:hadPrimarySource
        source: rnacentral
    product_file_size: 681668343
    product_url: http://purl.obolibrary.org/obo/go/noctua/neo.obo
  - category: Product
    description: dictybase.gene OBO
    format: obo
    id: obo-db-ingest.dictybase.gene.obo
    license:
      id: https://creativecommons.org/licenses/by-sa/4.0/
      label: CC-BY-SA-4.0
    name: dictybase.gene OBO
    original_source:
      - relation_type: prov:hadPrimarySource
        source: obo-db-ingest
      - relation_type: prov:hadPrimarySource
        source: dictybase
    product_file_size: 235530
    product_url: https://w3id.org/biopragmatics/resources/dictybase.gene/dictybase.gene.obo
  - category: Product
    description: dictybase.gene OWL
    format: owl
    id: obo-db-ingest.dictybase.gene.owl
    license:
      id: https://creativecommons.org/licenses/by-sa/4.0/
      label: CC-BY-SA-4.0
    name: dictybase.gene OWL
    original_source:
      - relation_type: prov:hadPrimarySource
        source: obo-db-ingest
      - relation_type: prov:hadPrimarySource
        source: dictybase
    product_file_size: 366700
    product_url: https://w3id.org/biopragmatics/resources/dictybase.gene/dictybase.gene.owl
  - category: Product
    description: dictybase.gene OBO Graph JSON
    format: json
    id: obo-db-ingest.dictybase.gene.json
    license:
      id: https://creativecommons.org/licenses/by-sa/4.0/
      label: CC-BY-SA-4.0
    name: dictybase.gene OBO Graph JSON
    original_source:
      - relation_type: prov:hadPrimarySource
        source: obo-db-ingest
      - relation_type: prov:hadPrimarySource
        source: dictybase
    product_file_size: 306419
    product_url: https://w3id.org/biopragmatics/resources/dictybase.gene/dictybase.gene.json
  - category: Product
    description: Babel compendia, one file per Biolink type (for example Gene, Protein, Disease, ChemicalEntity, SmallMolecule, AnatomicalEntity). Each line is a JSON object for one clique, listing its identifiers with labels, descriptions and taxa, plus the preferred name and information content. Files carry a .txt extension; the Gene and Protein files (about 17.8 GB and 46.7 GB) are also split into parts.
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
      - Basu S
      - Fey P
      - Pandit Y
      - Dodson R
      - Kibbe WA
      - Chisholm RL
    doi: 10.1093/nar/gks1064
    id: https://www.ncbi.nlm.nih.gov/pubmed/23172289
    journal: Nucleic Acids Res
    preferred: true
    title: 'dictyBase 2013: integrating multiple Dictyostelid species'
    year: '2013'
repository: https://github.com/dictybase
semantic_farm_prefixes:
  - dictybase
taxon:
  - NCBITaxon:44689
---

# dictyBase

## Overview

dictyBase is the central online resource for the Dictyostelium research community. It provides comprehensive genomic and biological information about *Dictyostelium discoideum*, a social amoeba that serves as an important model organism for studying cell differentiation, signal transduction, cell motility, and social evolution.

## Key Features

- **Genome Data**: Complete genome assemblies and annotations for multiple Dictyostelium species
- **Gene Information**: Detailed gene pages with sequences, structures, and functional annotations
- **Phenotype Data**: Curated phenotype information from genetic studies
- **Expression Data**: Gene expression data from various developmental stages and conditions
- **Literature**: Integrated literature references and community annotations
- **Tools**: Genome browser, BLAST search, and other analysis tools

## Data Resources

dictyBase provides various downloadable datasets including:

- Genome assemblies (FASTA format)
- Gene annotations (GFF format)
- Protein sequences (FASTA format)
- RNA sequences
- Functional annotations

## Access

dictyBase data is freely accessible through:
- Web interface at https://dictybase.dev/
- GraphQL API for programmatic access
- Downloadable data files
