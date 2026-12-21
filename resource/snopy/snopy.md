---
activity_status: active
category: DataSource
creation_date: '2025-09-09T00:00:00Z'
description: snOPY (snoRNA Orthological Gene Database) provides comprehensive information
  about small nucleolar RNAs (snoRNAs), their gene loci, and target RNAs across multiple
  species. The database focuses on orthologous relationships between snoRNAs using
  target RNA conservation rather than snoRNA sequence similarity.
domains:
- genomics
- non-coding RNA
homepage_url: http://snoopy.med.miyazaki-u.ac.jp/snorna_db.cgi
id: snopy
last_modified_date: '2026-12-16T00:00:00Z'
layout: resource_detail
name: snOPY
products:
- category: GraphicalInterface
  description: Web portal for browsing and searching snoRNA orthological gene information
  format: http
  id: snopy.portal
  name: snOPY Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: snopy
  product_url: http://snoopy.med.miyazaki-u.ac.jp/snorna_db.cgi
- category: GraphicalInterface
  description: Search interface for querying snoRNAs by species, box type, target
    RNA, organization, keywords, and curation status
  format: http
  id: snopy.search
  name: Search Interface
  original_source:
  - relation_type: prov:hadPrimarySource
    source: snopy
  product_url: http://snoopy.med.miyazaki-u.ac.jp/snorna_db.cgi
- category: GraphicalInterface
  description: Ortholog browser for exploring snoRNA orthologous relationships across
    species
  format: http
  id: snopy.orthologs
  name: Ortholog Browser
  original_source:
  - relation_type: prov:hadPrimarySource
    source: snopy
  product_url: http://snoopy.med.miyazaki-u.ac.jp/snorna_db.cgi?mode=ortho_table
- category: GraphicalInterface
  description: Target RNA viewer for exploring modification sites on rRNA and snRNA
    targets
  format: http
  id: snopy.target-rna
  name: Target RNA Viewer
  original_source:
  - relation_type: prov:hadPrimarySource
    source: snopy
  product_url: http://snoopy.med.miyazaki-u.ac.jp/snorna_db.cgi?mode=all_target_view
- category: GraphicalInterface
  description: BLAST interface for sequence similarity searches against snoRNA sequences
  format: http
  id: snopy.blast
  name: BLAST Interface
  original_source:
  - relation_type: prov:hadPrimarySource
    source: snopy
  product_url: http://snoopy.med.miyazaki-u.ac.jp/snorna_db.cgi?mode=blast_form
- category: Product
  description: Curated snoRNA sequences for box C/D class guiding 2'-O-methylation
  format: http
  id: snopy.box-cd-snornas
  name: Box C/D snoRNAs
  original_source:
  - relation_type: prov:hadPrimarySource
    source: snopy
  product_url: http://snoopy.med.miyazaki-u.ac.jp/snorna_db.cgi
- category: Product
  description: Curated snoRNA sequences for box H/ACA class guiding pseudouridylation
  format: http
  id: snopy.box-haca-snornas
  name: Box H/ACA snoRNAs
  original_source:
  - relation_type: prov:hadPrimarySource
    source: snopy
  product_url: http://snoopy.med.miyazaki-u.ac.jp/snorna_db.cgi
- category: Product
  description: Information about intronic snoRNA gene loci within protein-coding host
    genes
  format: http
  id: snopy.intronic-loci
  name: Intronic snoRNA Loci
  original_source:
  - relation_type: prov:hadPrimarySource
    source: snopy
  product_url: http://snoopy.med.miyazaki-u.ac.jp/snorna_db.cgi
- category: Product
  description: Information about polycistronic snoRNA gene clusters with multiple
    genes
  format: http
  id: snopy.polycistronic-loci
  name: Polycistronic snoRNA Loci
  original_source:
  - relation_type: prov:hadPrimarySource
    source: snopy
  product_url: http://snoopy.med.miyazaki-u.ac.jp/snorna_db.cgi
- category: Product
  description: Information about monocistronic snoRNA gene loci with single genes
  format: http
  id: snopy.monocistronic-loci
  name: Monocistronic snoRNA Loci
  original_source:
  - relation_type: prov:hadPrimarySource
    source: snopy
  product_url: http://snoopy.med.miyazaki-u.ac.jp/snorna_db.cgi
- category: Product
  description: Mapped modification sites on rRNA targets
  format: http
  id: snopy.rrna-modifications
  name: rRNA Modification Sites
  original_source:
  - relation_type: prov:hadPrimarySource
    source: snopy
  product_url: http://snoopy.med.miyazaki-u.ac.jp/snorna_db.cgi?mode=all_target_view
  warnings:
  - 'File was not able to be retrieved when checked on 2026-12-17: Timeout connecting
    to URL'
  - 'File was not able to be retrieved when checked on 2026-12-21: Timeout connecting
    to URL'
- category: Product
  description: Mapped modification sites on snRNA targets
  format: http
  id: snopy.snrna-modifications
  name: snRNA Modification Sites
  original_source:
  - relation_type: prov:hadPrimarySource
    source: snopy
  product_url: http://snoopy.med.miyazaki-u.ac.jp/snorna_db.cgi?mode=all_target_view
  warnings:
  - 'File was not able to be retrieved when checked on 2026-12-17: Timeout connecting
    to URL'
  - 'File was not able to be retrieved when checked on 2026-12-21: Timeout connecting
    to URL'
- category: Product
  description: Orthologous snoRNA relationships identified through target RNA conservation
  format: http
  id: snopy.ortholog-data
  name: snoRNA Ortholog Data
  original_source:
  - relation_type: prov:hadPrimarySource
    source: snopy
  product_url: http://snoopy.med.miyazaki-u.ac.jp/snorna_db.cgi?mode=ortho_table
  warnings:
  - 'File was not able to be retrieved when checked on 2026-12-17: Timeout connecting
    to URL'
  - 'File was not able to be retrieved when checked on 2026-12-21: Timeout connecting
    to URL'
- category: DocumentationProduct
  description: About page with database description, methods, and citation information
  format: http
  id: snopy.about
  name: About snOPY
  original_source:
  - relation_type: prov:hadPrimarySource
    source: snopy
  product_url: http://snoopy.med.miyazaki-u.ac.jp/snorna_db.cgi?mode=about
- category: DocumentationProduct
  description: Database statistics showing organism coverage and entry counts
  format: http
  id: snopy.statistics
  name: Statistics
  original_source:
  - relation_type: prov:hadPrimarySource
    source: snopy
  product_url: http://snoopy.med.miyazaki-u.ac.jp/snorna_db.cgi
- category: GraphicalInterface
  description: Web portal for searching and browsing ncRNA sequences, structures,
    and annotations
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
  description: FTP archive with current and archived release files (sequences and
    annotations)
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
publications:
- authors:
  - Maki Yoshihama
  - Akihiro Nakao
  - Naoya Kenmochi
  doi: 10.1186/1756-0500-6-426
  id: doi:10.1186/1756-0500-6-426
  journal: BMC Research Notes
  preferred: true
  title: 'snOPY: a small nucleolar RNA orthological gene database'
  year: '2013'
warnings:
- The snOPY server did not respond when checked on 2026-12-16, so the links here could
  not be tested. An archived copy shows the site working on 2026-06-18.
---
# snOPY

snOPY (snoRNA Orthological Gene Database) is a specialized database dedicated to small nucleolar RNAs (snoRNAs) and their orthologous relationships across multiple species. Developed and maintained by the Kenmochi Laboratory at the University of Miyazaki, Japan, snOPY provides comprehensive information about snoRNA sequences, gene organization, and target modifications.

## Overview

Small nucleolar RNAs (snoRNAs) are a class of small non-coding RNAs that guide chemical modifications of other RNAs, primarily ribosomal RNAs (rRNAs) and small nuclear RNAs (snRNAs). snOPY focuses on cataloging these important regulatory molecules and their evolutionary relationships.

## Database Content

### snoRNA Classes

snOPY contains information about two major classes of snoRNAs:

1. **Box C/D snoRNAs**:
   - Contain conserved sequence motifs: Box C (TGATGA) and Box D (CTGA)
   - Guide 2'-O-methylation of target RNAs
   - Modification occurs 5 nucleotides upstream of box D or D'
   - Complementary region upstream of boxes pairs with target RNA

2. **Box H/ACA snoRNAs**:
   - Contain conserved sequence motifs: Box H (ANANNA) and Box ACA (ACA)
   - Guide pseudouridylation (conversion of uridine to pseudouridine)
   - Modification site located in pseudouridylation pocket
   - Formed by RNA:RNA antisense interaction with target

### snoRNA Gene Organization

snOPY catalogs three types of snoRNA gene loci:

- **Intronic**: snoRNA gene located within intron of protein-coding host gene; transcribed using host gene promoter
- **Polycistronic**: Multiple snoRNA genes organized in cluster; transcribed from single promoter
- **Monocistronic**: Single snoRNA gene expressed using its own promoter

### Target RNAs

The database provides information about:
- **rRNA targets**: Modified nucleotides in ribosomal RNA
- **snRNA targets**: Modified nucleotides in small nuclear RNA
- **Orphan snoRNAs**: snoRNAs whose targets remain to be determined

## Species Coverage

snOPY contains snoRNA data for over 50 organisms across multiple domains of life, including:

### Mammals
- Homo sapiens (760 entries)
- Mus musculus (968 entries)
- Rattus norvegicus (1,065 entries)
- Gorilla gorilla (1,083 entries)
- Macaca mulatta (655 entries)
- And many other mammalian species

### Other Vertebrates
- Gallus gallus (chicken)
- Danio rerio (zebrafish)
- Xenopus tropicalis (frog)

### Invertebrates
- Drosophila melanogaster (248 entries)
- Caenorhabditis elegans (91 entries)
- Ciona intestinalis and C. savignyi (tunicates)

### Fungi
- Saccharomyces cerevisiae (77 entries)
- Schizosaccharomyces pombe (58 entries)

### Plants
- Arabidopsis thaliana (220 entries)
- Oryza sativa (rice, 236 entries)
- Triticum aestivum (wheat, 741 entries)
- Hordeum vulgare (barley, 455 entries)
- Physcomitrium patens (moss, 75 entries)

## Key Features

### Ortholog Identification

snOPY uses a unique approach to identify snoRNA orthologs:
- Traditional sequence similarity methods (e.g., BLAST) often fail due to low sequence conservation between snoRNAs from different species
- Instead, snOPY focuses on conservation of **target RNA sequences** (rRNA, snRNA)
- Target RNAs are aligned across species using ClustalW
- Modification sites are mapped onto alignments
- If modified nucleotides align at the same position, corresponding snoRNAs are considered orthologs

This target-based approach is more reliable than direct snoRNA sequence comparison for identifying evolutionary relationships.

### Data Curation

- snoRNA data collected from public databases
- Manual curation according to sequence annotation
- Curation status tracking for data quality assurance

### Search and Browse Capabilities

Users can search and filter by:
- **Species**: Over 50 organisms
- **Box type**: C/D or H/ACA class
- **Target RNA**: Specific rRNA or snRNA targets
- **Organization**: Intronic, polycistronic, or monocistronic
- **Keywords**: Free-text search
- **Curation status**: Quality filtering

### BLAST Interface

Sequence similarity searches against snOPY snoRNA sequences for:
- Identifying novel snoRNAs in new sequences
- Finding homologous snoRNAs across species
- Characterizing unidentified snoRNA candidates

## Integration with External Resources

snOPY is integrated with RNAcentral, contributing yeast and other organism snoRNA data to this comprehensive non-coding RNA database. Updates are regularly synchronized with RNAcentral releases.

## Sister Database

snOPY is part of a suite of databases from the Kenmochi Laboratory:
- **RPG (Ribosomal Protein Gene Database)**: Complementary resource for ribosomal protein genes

## Citation

If snOPY assists your research, please cite:

Yoshihama M, Nakao A, Kenmochi N (2013). "snOPY: a small nucleolar RNA orthological gene database." BMC Research Notes, 6:426.

## Copyright and Usage

- **Academic users**: May freely use and link to the snOPY website
- **Non-academic users**: May use as end users for academic purposes; other uses require permission

snOPY is an original database product, copyright Kenmochi Laboratories.

## Contact

Contact address available at the snOPY website.

Developed and maintained by:
**Medical Biology, Faculty of Medicine, University of Miyazaki**

**Last Database Updates**:
- 2024-06-01: Triticum dicoccoides data updated
- 2024-03-26: RNAcentral release 24 integration
- 2023-11-30: RNAcentral release 23 integration
- 2023-08-01: Triticum aestivum data updated
- 2022-12-01: Gorilla gorilla data available