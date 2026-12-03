---
activity_status: active
category: DataSource
collection:
- ber
contacts:
- category: Organization
  contact_details:
  - contact_type: email
    value: contact@omabrowser.org
  - contact_type: url
    value: https://omabrowser.org/contact/
  id: sib
  label: OMA Team - SIB Swiss Institute of Bioinformatics
- category: Individual
  contact_details:
  - contact_type: email
    value: adrian.altenhoff@inf.ethz.ch
  - contact_type: url
    value: https://omabrowser.org/oma/team/
  label: Adrian Altenhoff
creation_date: '2025-05-07T00:00:00Z'
description: OMA (Orthologous MAtrix) is a database of orthologous genes among multiple
  species, providing a systematic classification of orthologs across complete genomes.
domains:
- organisms
- genomics
- molecular evolution
homepage_url: https://omabrowser.org/
id: oma
last_modified_date: '2026-12-03T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/licenses/by/4.0/
  label: CC-BY-4.0
name: OMA
products:
- category: GraphicalInterface
  description: Web interface for exploring OMA data
  format: http
  id: oma.site
  is_public: true
  name: OMA Browser
  original_source:
  - relation_type: prov:hadPrimarySource
    source: oma
  product_url: https://omabrowser.org/oma/home/
- category: ProgrammingInterface
  description: RESTful API for accessing OMA data
  format: http
  id: oma.api.rest
  is_public: true
  name: OMA REST API
  original_source:
  - relation_type: prov:hadPrimarySource
    source: oma
  product_url: https://omabrowser.org/api/
- category: ProgrammingInterface
  description: SPARQL endpoint for accessing OMA data
  format: http
  id: oma.api.sparql
  is_public: true
  name: OMA SPARQL
  original_source:
  - relation_type: prov:hadPrimarySource
    source: oma
  product_url: https://sparql.omabrowser.org/lode/sparql
- category: Product
  compression: gzip
  description: OMA orthology groups in plain text format
  format: txt
  id: oma.groups.txt
  name: OMA Groups (Text)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: oma
  product_url: https://omabrowser.org/All/oma-groups.txt.gz
  warnings: []
- category: Product
  compression: gzip
  description: Hierarchical Orthologous Groups (HOGs) in OrthoXML format
  format: xml
  id: oma.hogs.orthoxml
  name: OMA HOGs (OrthoXML)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: oma
  product_url: https://omabrowser.org/All/oma-hogs.orthoXML.gz
  warnings: []
- category: Product
  compression: gzip
  description: Protein sequences from all genomes in FASTA format
  format: fasta
  id: oma.proteins.fasta
  name: OMA Protein Sequences
  original_source:
  - relation_type: prov:hadPrimarySource
    source: oma
  product_file_size: 5638490037
  product_url: https://omabrowser.org/All/oma-seqs.fa.gz
  warnings: []
- category: Product
  compression: gzip
  description: Protein annotations in text format
  format: txt
  id: oma.protein-annotations.txt
  name: OMA Protein Annotations
  original_source:
  - relation_type: prov:hadPrimarySource
    source: oma
  product_url: https://omabrowser.org/All/oma-protein-annotations.txt.gz
  warnings: []
- category: Product
  description: OMA Browser database in HDF5 format. The single monolithic OmaServer.h5
    has been replaced by taxonomic-range HDF5 files (e.g. Primates.h5, Metazoa.h5,
    Viridiplantae.h5); see the current download page.
  format: hdf5
  id: oma.hdf5
  name: OMA Browser Database (HDF5)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: oma
  product_url: https://omabrowser.org/oma/current/
  warnings: []
- category: Product
  compression: targz
  description: OMA data in RDF format (Turtle syntax)
  format: ttl
  id: oma.rdf
  name: OMA RDF Data
  original_source:
  - relation_type: prov:hadPrimarySource
    source: oma
  product_url: https://omabrowser.org/All/oma-rdf-turtle.tgz
  warnings: []
- category: MappingProduct
  compression: gzip
  description: Mapping of OMA identifiers to UniProt accession numbers
  format: tsv
  id: oma.mapping.uniprot
  name: OMA to UniProt Mapping
  original_source:
  - relation_type: prov:hadPrimarySource
    source: oma
  - relation_type: prov:hadPrimarySource
    source: uniprot
  product_url: https://omabrowser.org/All/oma-uniprot.txt.gz
  warnings: []
- category: MappingProduct
  compression: gzip
  description: Mapping of OMA identifiers to Ensembl identifiers
  format: tsv
  id: oma.mapping.ensembl
  name: OMA to Ensembl Mapping
  original_source:
  - relation_type: prov:hadPrimarySource
    source: oma
  - relation_type: prov:hadPrimarySource
    source: ensembl
  product_url: https://omabrowser.org/All/oma-ensembl.txt.gz
  warnings: []
- category: MappingProduct
  compression: gzip
  description: Mapping of OMA identifiers to RefSeq accessions
  format: tsv
  id: oma.mapping.refseq
  name: OMA to RefSeq Mapping
  original_source:
  - relation_type: prov:hadPrimarySource
    source: oma
  - relation_type: prov:hadPrimarySource
    source: refseq
  product_url: https://omabrowser.org/All/oma-refseq.txt.gz
  warnings: []
- category: MappingProduct
  compression: gzip
  description: Mapping of OMA identifiers to Entrez Gene identifiers
  format: tsv
  id: oma.mapping.entrez
  name: OMA to Entrez Gene Mapping
  original_source:
  - relation_type: prov:hadPrimarySource
    source: oma
  - relation_type: prov:hadPrimarySource
    source: ncbigene
  product_url: https://omabrowser.org/All/oma-entrez.txt.gz
  warnings: []
- category: MappingProduct
  compression: gzip
  description: Mapping of OMA identifiers to Gene Ontology terms
  format: tsv
  id: oma.mapping.go
  name: OMA to GO Mapping
  original_source:
  - relation_type: prov:hadPrimarySource
    source: oma
  - relation_type: prov:hadPrimarySource
    source: go
  product_url: https://omabrowser.org/All/oma-go.txt.gz
  warnings: []
- category: Product
  description: Species metadata including taxonomy identifiers and genome source information
  format: txt
  id: oma.species.txt
  name: OMA Species Metadata
  original_source:
  - relation_type: prov:hadPrimarySource
    source: oma
  product_url: https://omabrowser.org/All/oma-species.txt
  warnings: []
- category: Product
  compression: gzip
  description: Text descriptions for OMA groups
  format: txt
  id: oma.group-descriptions.txt
  name: OMA Group Descriptions
  original_source:
  - relation_type: prov:hadPrimarySource
    source: oma
  product_url: https://omabrowser.org/All/group-descriptions.txt.gz
  warnings: []
- category: ProgrammingInterface
  description: SPARQL endpoint for SIB-derived RDF datasets, including Bgee, Cellosaurus,
    OMA, Rhea and UniProt.
  format: http
  id: rdf-portal.sparql.sib
  name: RDF Portal SIB SPARQL Endpoint
  original_source:
  - relation_type: prov:hadPrimarySource
    source: rdf-portal
  - relation_type: prov:wasDerivedFrom
    source: bgee
  - relation_type: prov:wasDerivedFrom
    source: cellosaurus
  - relation_type: prov:wasDerivedFrom
    source: oma
  - relation_type: prov:wasDerivedFrom
    source: rhea
  - relation_type: prov:wasDerivedFrom
    source: uniprot
  product_url: https://rdfportal.org/sib/sparql
- category: GraphicalInterface
  description: HCOP web search for orthologs of one or more genes (by symbol, name,
    Ensembl, NCBI Gene, or species database ID, with wildcards) between human and
    selected species, filterable by orthology source; supports direct-link URLs and
    tab-delimited export of results.
  format: http
  id: hcop.web
  name: HCOP Search
  original_source:
  - relation_type: prov:hadPrimarySource
    source: hcop
  product_url: https://www.genenames.org/tools/hcop/
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: eggnog
  - relation_type: prov:wasDerivedFrom
    source: ensembl
  - relation_type: prov:wasDerivedFrom
    source: hgnc
  - relation_type: prov:wasDerivedFrom
    source: homologene
  - relation_type: prov:wasDerivedFrom
    source: inparanoid
  - relation_type: prov:wasDerivedFrom
    source: ncbigene
  - relation_type: prov:wasDerivedFrom
    source: ncbigene.gene_orthologs
  - relation_type: prov:wasDerivedFrom
    source: oma
  - relation_type: prov:wasDerivedFrom
    source: orthodb
  - relation_type: prov:wasDerivedFrom
    source: orthomcl
  - relation_type: prov:wasDerivedFrom
    source: panther
  - relation_type: prov:wasDerivedFrom
    source: phylomedb
  - relation_type: prov:wasDerivedFrom
    source: pombase
  - relation_type: prov:wasDerivedFrom
    source: treefam
  - relation_type: prov:wasDerivedFrom
    source: zfin
  - relation_type: prov:wasDerivedFrom
    source: mgi
  - relation_type: prov:wasDerivedFrom
    source: rgd
  - relation_type: prov:wasDerivedFrom
    source: sgd
  - relation_type: prov:wasDerivedFrom
    source: vgnc
  - relation_type: prov:wasDerivedFrom
    source: wormbase
  - relation_type: prov:wasDerivedFrom
    source: xenbase
- category: MappingProduct
  compression: gzip
  description: All human ortholog assertions from HCOP for every ortholog species
    in one tab-delimited file (7 columns) with the ortholog species taxon ID, human
    and ortholog NCBI Gene and Ensembl gene IDs, and the assertion IDs.
  format: tsv
  id: hcop.all-seven-column
  name: HCOP All Species Orthologs (7 column)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: hcop
  product_file_size: 26393603
  product_url: https://storage.googleapis.com/public-download-files/hcop/human_all_hcop_seven_column.txt.gz
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: eggnog
  - relation_type: prov:wasDerivedFrom
    source: ensembl
  - relation_type: prov:wasDerivedFrom
    source: hgnc
  - relation_type: prov:wasDerivedFrom
    source: homologene
  - relation_type: prov:wasDerivedFrom
    source: inparanoid
  - relation_type: prov:wasDerivedFrom
    source: ncbigene
  - relation_type: prov:wasDerivedFrom
    source: ncbigene.gene_orthologs
  - relation_type: prov:wasDerivedFrom
    source: oma
  - relation_type: prov:wasDerivedFrom
    source: orthodb
  - relation_type: prov:wasDerivedFrom
    source: orthomcl
  - relation_type: prov:wasDerivedFrom
    source: panther
  - relation_type: prov:wasDerivedFrom
    source: phylomedb
  - relation_type: prov:wasDerivedFrom
    source: pombase
  - relation_type: prov:wasDerivedFrom
    source: treefam
  - relation_type: prov:wasDerivedFrom
    source: zfin
  - relation_type: prov:wasDerivedFrom
    source: mgi
  - relation_type: prov:wasDerivedFrom
    source: rgd
  - relation_type: prov:wasDerivedFrom
    source: sgd
  - relation_type: prov:wasDerivedFrom
    source: vgnc
  - relation_type: prov:wasDerivedFrom
    source: wormbase
  - relation_type: prov:wasDerivedFrom
    source: xenbase
- category: MappingProduct
  compression: gzip
  description: All human ortholog assertions from HCOP for every ortholog species
    in one tab-delimited file (16 columns), adding HGNC and species database IDs,
    approved symbols and names, chromosomal locations, and the list of supporting
    orthology sources to the 7-column file.
  format: tsv
  id: hcop.all-sixteen-column
  name: HCOP All Species Orthologs (16 column)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: hcop
  product_file_size: 41825073
  product_url: https://storage.googleapis.com/public-download-files/hcop/human_all_hcop_sixteen_column.txt.gz
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: eggnog
  - relation_type: prov:wasDerivedFrom
    source: ensembl
  - relation_type: prov:wasDerivedFrom
    source: hgnc
  - relation_type: prov:wasDerivedFrom
    source: homologene
  - relation_type: prov:wasDerivedFrom
    source: inparanoid
  - relation_type: prov:wasDerivedFrom
    source: ncbigene
  - relation_type: prov:wasDerivedFrom
    source: ncbigene.gene_orthologs
  - relation_type: prov:wasDerivedFrom
    source: oma
  - relation_type: prov:wasDerivedFrom
    source: orthodb
  - relation_type: prov:wasDerivedFrom
    source: orthomcl
  - relation_type: prov:wasDerivedFrom
    source: panther
  - relation_type: prov:wasDerivedFrom
    source: phylomedb
  - relation_type: prov:wasDerivedFrom
    source: pombase
  - relation_type: prov:wasDerivedFrom
    source: treefam
  - relation_type: prov:wasDerivedFrom
    source: zfin
  - relation_type: prov:wasDerivedFrom
    source: mgi
  - relation_type: prov:wasDerivedFrom
    source: rgd
  - relation_type: prov:wasDerivedFrom
    source: sgd
  - relation_type: prov:wasDerivedFrom
    source: vgnc
  - relation_type: prov:wasDerivedFrom
    source: wormbase
  - relation_type: prov:wasDerivedFrom
    source: xenbase
- category: Product
  description: HCOP bulk downloads page with pre-computed per-species files of human
    orthologs for each of the 19 ortholog species, as gzipped tab-delimited files
    in 6-column (raw assertions with Ensembl and NCBI Gene IDs) and 15-column (adding
    nomenclature, locations, and supporting sources) layouts, e.g. human_mouse_hcop_fifteen_column.txt.gz.
  format: http
  id: hcop.species-downloads
  name: HCOP Per-species Bulk Downloads
  original_source:
  - relation_type: prov:hadPrimarySource
    source: hcop
  product_url: https://www.genenames.org/download/hcop/tsv/
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: eggnog
  - relation_type: prov:wasDerivedFrom
    source: ensembl
  - relation_type: prov:wasDerivedFrom
    source: hgnc
  - relation_type: prov:wasDerivedFrom
    source: homologene
  - relation_type: prov:wasDerivedFrom
    source: inparanoid
  - relation_type: prov:wasDerivedFrom
    source: ncbigene
  - relation_type: prov:wasDerivedFrom
    source: ncbigene.gene_orthologs
  - relation_type: prov:wasDerivedFrom
    source: oma
  - relation_type: prov:wasDerivedFrom
    source: orthodb
  - relation_type: prov:wasDerivedFrom
    source: orthomcl
  - relation_type: prov:wasDerivedFrom
    source: panther
  - relation_type: prov:wasDerivedFrom
    source: phylomedb
  - relation_type: prov:wasDerivedFrom
    source: pombase
  - relation_type: prov:wasDerivedFrom
    source: treefam
  - relation_type: prov:wasDerivedFrom
    source: zfin
  - relation_type: prov:wasDerivedFrom
    source: mgi
  - relation_type: prov:wasDerivedFrom
    source: rgd
  - relation_type: prov:wasDerivedFrom
    source: sgd
  - relation_type: prov:wasDerivedFrom
    source: vgnc
  - relation_type: prov:wasDerivedFrom
    source: wormbase
  - relation_type: prov:wasDerivedFrom
    source: xenbase
publications:
- authors:
  - Adrian M Altenhoff
  - Alex Warwick Vesztrocy
  - Charles Bernard
  - Clement-Marie Train
  - Alina Nicheperovich
  - Silvia Prieto Baños
  - Irene Julca
  - David Moi
  - Yannis Nevers
  - Sina Majidian
  - Christophe Dessimoz
  - Natasha M Glover
  doi: 10.1093/nar/gkad1020
  id: https://doi.org/10.1093/nar/gkad1020
  journal: Nucleic Acids Research
  title: 'OMA orthology in 2024: improved prokaryote coverage, ancestral and extant
    GO enrichment, a revamped synteny viewer and more in the OMA Ecosystem'
  year: '2024'
- authors:
  - Adrian M Altenhoff
  - Clément-Marie Train
  - Kimberly J Gilbert
  - Ishita Mediratta
  - Tarcisio Mendes de Farias
  - David Moi
  - Yannis Nevers
  - Hale-Seda Radoykova
  - Victor Rossier
  - Alex Warwick Vesztrocy
  - Natasha M Glover
  - Christophe Dessimoz
  doi: 10.1093/nar/gkaa1007
  id: https://doi.org/10.1093/nar/gkaa1007
  journal: Nucleic Acids Research
  title: 'OMA orthology in 2021: website overhaul, conserved isoforms, ancestral gene
    order and more'
  year: '2021'
repository: https://github.com/DessimozLab/pyomabrowser
rrid: SCR_011978
semantic_farm_prefixes:
- oma.grp
- oma.hog
- oma.protein
---
OMA (Orthologous MAtrix) is a comprehensive database of orthologous gene relationships across multiple species. It provides a systematic and efficient approach to identifying orthologs among complete genomes, which are genes in different species that evolved from a common ancestor through speciation.

The OMA methodology employs an algorithm that starts with an all-against-all sequence alignment, followed by the identification of orthologous pairs and the construction of orthologous groups. The database includes:

- Regular orthology inference across thousands of genomes
- Hierarchical Orthologous Groups (HOGs) to capture evolutionary relationships at different taxonomic levels
- Pairwise orthologous relationships between genes
- Protein and DNA sequence data
- Cross-references to major biological databases (UniProt, Ensembl, RefSeq, etc.)
- Functional annotations and GO term mappings

OMA is maintained by the Dessimoz Lab at the University of Lausanne and the Swiss Institute of Bioinformatics (SIB), with biannual releases adding new genomes and improving data quality. The database is widely used for comparative genomics, phylogenetics, functional annotation transfer, and evolutionary studies.

Access to OMA data is provided through a user-friendly web interface, a REST API for programmatic access, and bulk downloads in various formats including text files, OrthoXML, FASTA, and RDF.