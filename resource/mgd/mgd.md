---
activity_status: active
category: Aggregator
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: https://www.jax.org/
  - contact_type: email
    value: mgi-help@jax.org
  label: The Jackson Laboratory
- category: Organization
  contact_details:
  - contact_type: url
    value: https://www.informatics.jax.org/
  label: Mouse Genome Informatics
creation_date: '2025-01-10T00:00:00Z'
description: The Mouse Genome Database (MGD) is the international database resource
  for the laboratory mouse serving as the authoritative source of integrated genetic,
  genomic, and biological data to facilitate the study of human health and disease
  through mouse models. Developed and maintained by the Mouse Genome Informatics consortium
  at The Jackson Laboratory, MGD provides comprehensive information on mouse genes,
  genome features, mammalian orthology, phenotypes, allelic variants, disease models,
  and extensive curated experimental data. The database integrates multiple specialized
  resources including the Gene Expression Database documenting spatial and temporal
  patterns of gene expression during mouse development and adulthood, the Mouse Models
  of Human Cancer database cataloging spontaneous and induced tumors, and extensive
  phenotype annotations using the Mammalian Phenotype Ontology. MGD contains curated
  data for all mouse genes with standardized nomenclature, genomic coordinates, functional
  annotations from Gene Ontology, expression patterns, phenotype associations, human
  disease connections, and literature references. The resource supports comparative
  genomics by providing detailed orthology relationships between mouse and human genes
  enabling translation of findings between species for biomedical research. MGD offers
  sophisticated search interfaces for genes, phenotypes, alleles, strains, polymorphisms
  including dramatically expanded SNP data, recombinase activity patterns for cre
  lines, and RNA-seq experiments, along with genome browsers, batch query tools, and
  data downloads in various formats. The database integrates data from high-throughput
  projects including the International Mouse Phenotyping Consortium systematic knockout
  phenotyping and Ensembl regulatory annotations. With over 30 years of continuous
  development since its 1994 web release, MGD collaborates with the Alliance of Genome
  Resources to harmonize model organism data and serves as an essential resource for
  the global mouse research community providing standardized, expert-curated knowledge.
domains:
- genomics
- organisms
- model organisms
homepage_url: https://www.informatics.jax.org/
id: mgd
infores_id: mgi
last_modified_date: '2026-12-03T00:00:00Z'
layout: resource_detail
name: Mouse Genome Database
products:
- category: GraphicalInterface
  description: Primary web interface providing integrated access to mouse genes, phenotypes,
    expression data, disease models, and genome features
  format: http
  id: mgd.portal
  name: MGI Web Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: mgd
  product_url: https://www.informatics.jax.org/
- category: Product
  description: Downloadable data reports including genes, markers, phenotypes, expression
    annotations, and orthology in various formats
  format: txt
  id: mgd.downloads
  name: MGD Data Downloads
  original_source:
  - relation_type: prov:hadPrimarySource
    source: mgd
  product_url: https://www.informatics.jax.org/downloads/reports/index.html
- category: ProgrammingInterface
  description: MouseMine data mining platform providing programmatic access to MGD
    data through InterMine query interface
  format: http
  id: mgd.mousemine
  is_public: true
  name: MouseMine
  original_source:
  - relation_type: prov:hadPrimarySource
    source: mgd
  product_url: https://www.mousemine.org/
- category: GraphicalInterface
  description: Gene Expression Database documenting spatiotemporal gene expression
    patterns during mouse development and adulthood
  format: http
  id: mgd.gxd
  name: Gene Expression Database (GXD)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: mgd
  product_url: https://www.informatics.jax.org/expression.shtml
- category: GraphProduct
  description: DisGeNET data, including gene to disease associations and variant to
    disease associations (requires registration and subscription).
  format: http
  id: disgenet.data
  name: DisGeNET Data
  original_source:
  - relation_type: prov:hadPrimarySource
    source: clingen
  - relation_type: prov:hadPrimarySource
    source: clinvar
  - relation_type: prov:hadPrimarySource
    source: mgd
  - relation_type: prov:hadPrimarySource
    source: rgd
  - relation_type: prov:hadPrimarySource
    source: orphanet
  - relation_type: prov:hadPrimarySource
    source: psygenet
  - relation_type: prov:hadPrimarySource
    source: uniprot
  - relation_type: prov:hadPrimarySource
    source: disgenet
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: gwascatalog
  - relation_type: prov:hadPrimarySource
    source: phewascat
  - relation_type: prov:hadPrimarySource
    source: ukbiobank
  - relation_type: prov:hadPrimarySource
    source: finngen
  - relation_type: prov:hadPrimarySource
    source: clinicaltrialsgov
  product_url: https://www.disgenet.com/
publications:
- authors:
  - Richard M Baldarelli
  - Cynthia L Smith
  - Martin Ringwald
  - Joel E Richardson
  - Carol J Bult
  - Anna Anagnostopoulos
  - Dale A Begley
  - Susan M Bello
  - Karen Christie
  - Jacqueline H Finger
  - Paul Hale
  - Terry F Hayamizu
  - David P Hill
  - Michelle N Knowlton
  - Debra M Krupke
  - Monica McAndrews
  - Meiyee Law
  - Ingeborg J McCright
  - Li Ni
  - Hiroaki Onda
  - Dmitry Sitnikov
  - Constance M Smith
  - Monika Tomczuk
  - Laurens Wilming
  - Jingxia Xu
  - Yunxia Zhu
  - Olin Blodgett
  - Jeffrey W Campbell
  - Lori E Corbani
  - Peter Frost
  - Sharon C Giannatto
  - David B Miers
  - Howie Motenko
  - Steven B Neuhauser
  - David R Shaw
  - Nancy E Butler
  - Janice E Ormsby
  doi: 10.1093/genetics/iyae031
  id: https://doi.org/10.1093/genetics/iyae031
  journal: GENETICS
  title: 'Mouse Genome Informatics: an integrated knowledgebase system for the laboratory
    mouse'
  year: '2024'
- authors:
  - Judith A Blake
  - Richard Baldarelli
  - James A Kadin
  - Joel E Richardson
  - Cynthia L Smith
  - Carol J Bult
  - Anna V Anagnostopoulos
  - Jon S Beal
  - Susan M Bello
  - Olin Blodgett
  - Nancy E Butler
  - Jeffry Campbell
  - Karen R Christie
  - Lori E Corbani
  - Mary E Dolan
  - Harold J Drabkin
  - Maria Flores
  - Susan L Giannatto
  - Angelina Guerra
  - Paul Hale
  - David P Hill
  - Jonathan Judd
  - Meiyee Law
  - Monica McAndrews
  - David Miers
  - Cailey Mitchell
  - Howie Motenko
  - Li Ni
  - Hiroaki Onda
  - Janice Ormsby
  - Michelle Perry
  - Jill M Recla
  - David Shaw
  - Dmitry Sitnikov
  - Monika Tomczuk
  - Lauren Wilming
  - Yunxia ‘Sophia’ Zhu
  doi: 10.1093/nar/gkaa1083
  id: https://doi.org/10.1093/nar/gkaa1083
  journal: Nucleic Acids Research
  title: 'Mouse Genome Database (MGD): Knowledgebase for mouse-human comparative biology'
  year: '2021'
repository: https://github.com/mgijax
semantic_farm_prefixes:
- mgi
synonyms:
- MGD
- Mouse Genome Database
- MGI
- Mouse Genome Informatics
taxon:
- NCBITaxon:9606
- NCBITaxon:40674
- NCBITaxon:10090
---
# Mouse Genome Database

## Overview

The Mouse Genome Database (MGD) is the international database resource for the laboratory mouse, providing integrated genetic, genomic, and biological data to facilitate the study of human health and disease through mouse models. Part of the Mouse Genome Informatics consortium at The Jackson Laboratory.

## Information Resource ID

This resource has the Information Resource identifier: `infores:mgi`