---
activity_status: inactive
category: DataSource
contacts:
  - category: Individual
    contact_details:
      - contact_type: url
        value: https://baderlab.org/
    label: Gary D. Bader
creation_date: '2025-10-30T00:00:00Z'
description: The Biomolecular Interaction Network Database (BIND) was a database designed to store full descriptions of interactions, molecular complexes, and pathways. It is no longer active as a standalone resource. Its last data release, from 2005, was translated to PSI-MI 2.5 formats by the Bader Lab and can still be downloaded, and the data has been incorporated into other databases like BOND and iRefIndex.
domains:
  - pathways
  - proteomics
  - protein interactions
homepage_url: https://download.baderlab.org/BINDTranslation/
id: bind
last_modified_date: '2026-12-16T00:00:00Z'
layout: resource_detail
license:
  id: https://download.baderlab.org/BINDTranslation/
  label: public domain
name: Biomolecular Interaction Network Database (BIND)
products:
  - category: Product
    compression: targz
    description: BIND interactions for all species translated to PSI-MITAB 2.5, as a tar
      archive with one tab-delimited file per species. Translated by the Bader Lab from
      the last BIND release of 2005.
    format: psi_mi_mitab
    id: bind.data
    latest_version: '1.0'
    name: BIND Data (PSI-MITAB)
    original_source:
    - relation_type: prov:hadPrimarySource
      source: bind
    product_file_size: 3704673
    product_url: https://download.baderlab.org/BINDTranslation/release1_0/BINDTranslation_v1_mitab_AllSpecies.tar.gz
  - category: Product
    compression: targz
    description: BIND interactions and complexes for all species translated to PSI-MI XML
      2.5. Translated by the Bader Lab from the last BIND release of 2005.
    format: psi_mi_xml
    id: bind.psimi-xml
    latest_version: '1.0'
    name: BIND Data (PSI-MI XML)
    original_source:
    - relation_type: prov:hadPrimarySource
      source: bind
    product_file_size: 62614608
    product_url: https://download.baderlab.org/BINDTranslation/release1_0/BINDTranslation_v1_xml_AllSpecies.tar.gz
  - category: ProcessProduct
    compression: targz
    description: Source code used to translate BIND data to PSI-MI 2.5 formats.
    format: mixed
    id: bind.translation-code
    name: BIND Translation Source Code
    original_source:
    - relation_type: prov:hadPrimarySource
      source: bind
    product_file_size: 96251181
    product_url: https://download.baderlab.org/BINDTranslation/release1_0/BindTranslation_src.tar.gz
  - category: Product
    description: Historical consolidated protein interaction index in PSI-MITAB 2.5 format aggregating data from BIND, BioGrid, DIP, HPRD, IntAct, MINT, MPact, MPPI and OPHID
    format: psi_mi_mitab
    id: irefindex.database
    name: iRefIndex Database
    original_source:
      - relation_type: prov:hadPrimarySource
        source: bind
      - relation_type: prov:hadPrimarySource
        source: biogrid
      - relation_type: prov:hadPrimarySource
        source: dip
      - relation_type: prov:hadPrimarySource
        source: hprd
      - relation_type: prov:hadPrimarySource
        source: intact
      - relation_type: prov:hadPrimarySource
        source: irefindex
      - relation_type: prov:hadPrimarySource
        source: mint
  - category: Product
    description: Current HIPPIE v2.4 interaction dataset in the native HIPPIE tab-delimited format, last updated April 9, 2026
    format: tsv
    id: hippie.current.tab
    latest_version: v2.4
    name: HIPPIE Current TAB Dataset
    original_source:
      - relation_type: prov:hadPrimarySource
        source: hippie
    product_file_size: 138719165
    product_url: https://cbdm-01.zdv.uni-mainz.de/~mschaefer/hippie/hippie_current.txt
    secondary_source:
      - relation_type: prov:wasDerivedFrom
        source: biogrid
      - relation_type: prov:wasDerivedFrom
        source: intact
      - relation_type: prov:wasDerivedFrom
        source: mint
      - relation_type: prov:wasDerivedFrom
        source: dip
      - relation_type: prov:wasDerivedFrom
        source: bind
      - relation_type: prov:wasDerivedFrom
        source: hprd
  - category: Product
    description: Current HIPPIE v2.4 interaction dataset in PSI-MI TAB 2.5 format, last updated April 9, 2026
    format: psi_mi_mitab
    id: hippie.current.mitab
    latest_version: v2.4
    name: HIPPIE Current PSI-MI TAB Dataset
    original_source:
      - relation_type: prov:hadPrimarySource
        source: hippie
    product_file_size: 257038149
    product_url: https://cbdm-01.zdv.uni-mainz.de/~mschaefer/hippie/HIPPIE-current.mitab.txt
    secondary_source:
      - relation_type: prov:wasDerivedFrom
        source: biogrid
      - relation_type: prov:wasDerivedFrom
        source: intact
      - relation_type: prov:wasDerivedFrom
        source: mint
      - relation_type: prov:wasDerivedFrom
        source: dip
      - relation_type: prov:wasDerivedFrom
        source: bind
      - relation_type: prov:wasDerivedFrom
        source: hprd
  - category: Product
    compression: gzip
    description: PC v14 integrated BioPAX Level 3 unified model containing normalized pathway data, molecular interactions, cross-database entity mappings, and metadata-derived content from 26 datasource rows.
    format: biopax
    id: pathwaycommons.biopax
    name: Integrated BioPAX Model
    original_source:
      - relation_type: prov:hadPrimarySource
        source: pathwaycommons
    product_file_size: 1700903742
    product_url: https://download.baderlab.org/PathwayCommons/PC2/v14/pc-biopax.owl.gz
    secondary_source:
      - relation_type: prov:wasDerivedFrom
        source: chebi
      - relation_type: prov:wasDerivedFrom
        source: uniprot
      - relation_type: prov:wasDerivedFrom
        source: unichem
      - relation_type: prov:wasDerivedFrom
        source: reactome
      - relation_type: prov:wasDerivedFrom
        source: pid
      - relation_type: prov:wasDerivedFrom
        source: phosphositeplus
      - relation_type: prov:wasDerivedFrom
        source: humancyc
      - relation_type: prov:wasDerivedFrom
        source: hprd
      - relation_type: prov:wasDerivedFrom
        source: panther
      - relation_type: prov:wasDerivedFrom
        source: dip
      - relation_type: prov:wasDerivedFrom
        source: biogrid
      - relation_type: prov:wasDerivedFrom
        source: intact
      - relation_type: prov:wasDerivedFrom
        source: bind
      - relation_type: prov:wasDerivedFrom
        source: corum
      - relation_type: prov:wasDerivedFrom
        source: msigdb
      - relation_type: prov:wasDerivedFrom
        source: mirtarbase
      - relation_type: prov:wasDerivedFrom
        source: drugbank
      - relation_type: prov:wasDerivedFrom
        source: reconx
      - relation_type: prov:wasDerivedFrom
        source: ctd
      - relation_type: prov:wasDerivedFrom
        source: kegg
      - relation_type: prov:wasDerivedFrom
        source: inoh
      - relation_type: prov:wasDerivedFrom
        source: netpath
      - relation_type: prov:wasDerivedFrom
        source: pathbank
      - relation_type: prov:wasDerivedFrom
        source: innatedb
      - relation_type: prov:wasDerivedFrom
        source: biofactoid
  - category: Product
    description: Download directory for Pathway Commons PC v14 integrated pathway and molecular interaction datasets, including BioPAX, SIF, GMT, TXT, and JSON-LD products.
    format: mixed
    id: pathwaycommons.downloads
    name: Pathway Commons Data Downloads
    original_source:
      - relation_type: prov:hadPrimarySource
        source: pathwaycommons
    product_url: https://download.baderlab.org/PathwayCommons/PC2/v14/
    secondary_source:
      - relation_type: prov:wasDerivedFrom
        source: chebi
      - relation_type: prov:wasDerivedFrom
        source: uniprot
      - relation_type: prov:wasDerivedFrom
        source: unichem
      - relation_type: prov:wasDerivedFrom
        source: reactome
      - relation_type: prov:wasDerivedFrom
        source: pid
      - relation_type: prov:wasDerivedFrom
        source: phosphositeplus
      - relation_type: prov:wasDerivedFrom
        source: humancyc
      - relation_type: prov:wasDerivedFrom
        source: hprd
      - relation_type: prov:wasDerivedFrom
        source: panther
      - relation_type: prov:wasDerivedFrom
        source: dip
      - relation_type: prov:wasDerivedFrom
        source: biogrid
      - relation_type: prov:wasDerivedFrom
        source: intact
      - relation_type: prov:wasDerivedFrom
        source: bind
      - relation_type: prov:wasDerivedFrom
        source: corum
      - relation_type: prov:wasDerivedFrom
        source: msigdb
      - relation_type: prov:wasDerivedFrom
        source: mirtarbase
      - relation_type: prov:wasDerivedFrom
        source: drugbank
      - relation_type: prov:wasDerivedFrom
        source: reconx
      - relation_type: prov:wasDerivedFrom
        source: ctd
      - relation_type: prov:wasDerivedFrom
        source: kegg
      - relation_type: prov:wasDerivedFrom
        source: inoh
      - relation_type: prov:wasDerivedFrom
        source: netpath
      - relation_type: prov:wasDerivedFrom
        source: pathbank
      - relation_type: prov:wasDerivedFrom
        source: innatedb
      - relation_type: prov:wasDerivedFrom
        source: biofactoid
  - category: Product
    compression: gzip
    description: PC v14 Simple Interaction Format network file representing binary pairwise molecular relationships integrated from Pathway Commons upstream datasource rows.
    format: sif
    id: pathwaycommons.sif
    name: SIF Network Format
    original_source:
      - relation_type: prov:hadPrimarySource
        source: pathwaycommons
    product_file_size: 9810179
    product_url: https://download.baderlab.org/PathwayCommons/PC2/v14/pc-hgnc.sif.gz
    secondary_source:
      - relation_type: prov:wasDerivedFrom
        source: chebi
      - relation_type: prov:wasDerivedFrom
        source: uniprot
      - relation_type: prov:wasDerivedFrom
        source: unichem
      - relation_type: prov:wasDerivedFrom
        source: reactome
      - relation_type: prov:wasDerivedFrom
        source: pid
      - relation_type: prov:wasDerivedFrom
        source: phosphositeplus
      - relation_type: prov:wasDerivedFrom
        source: humancyc
      - relation_type: prov:wasDerivedFrom
        source: hprd
      - relation_type: prov:wasDerivedFrom
        source: panther
      - relation_type: prov:wasDerivedFrom
        source: dip
      - relation_type: prov:wasDerivedFrom
        source: biogrid
      - relation_type: prov:wasDerivedFrom
        source: intact
      - relation_type: prov:wasDerivedFrom
        source: bind
      - relation_type: prov:wasDerivedFrom
        source: corum
      - relation_type: prov:wasDerivedFrom
        source: msigdb
      - relation_type: prov:wasDerivedFrom
        source: mirtarbase
      - relation_type: prov:wasDerivedFrom
        source: drugbank
      - relation_type: prov:wasDerivedFrom
        source: reconx
      - relation_type: prov:wasDerivedFrom
        source: ctd
      - relation_type: prov:wasDerivedFrom
        source: kegg
      - relation_type: prov:wasDerivedFrom
        source: inoh
      - relation_type: prov:wasDerivedFrom
        source: netpath
      - relation_type: prov:wasDerivedFrom
        source: pathbank
      - relation_type: prov:wasDerivedFrom
        source: innatedb
      - relation_type: prov:wasDerivedFrom
        source: biofactoid
  - category: Product
    compression: gzip
    description: PC v14 Gene Matrix Transposed gene sets for pathway enrichment analysis, derived from the integrated Pathway Commons pathway archive.
    format: tsv
    id: pathwaycommons.gmt
    name: GMT Gene Set Format
    original_source:
      - relation_type: prov:hadPrimarySource
        source: pathwaycommons
    product_file_size: 262513
    product_url: https://download.baderlab.org/PathwayCommons/PC2/v14/pc-hgnc.gmt.gz
    secondary_source:
      - relation_type: prov:wasDerivedFrom
        source: chebi
      - relation_type: prov:wasDerivedFrom
        source: uniprot
      - relation_type: prov:wasDerivedFrom
        source: unichem
      - relation_type: prov:wasDerivedFrom
        source: reactome
      - relation_type: prov:wasDerivedFrom
        source: pid
      - relation_type: prov:wasDerivedFrom
        source: phosphositeplus
      - relation_type: prov:wasDerivedFrom
        source: humancyc
      - relation_type: prov:wasDerivedFrom
        source: hprd
      - relation_type: prov:wasDerivedFrom
        source: panther
      - relation_type: prov:wasDerivedFrom
        source: dip
      - relation_type: prov:wasDerivedFrom
        source: biogrid
      - relation_type: prov:wasDerivedFrom
        source: intact
      - relation_type: prov:wasDerivedFrom
        source: bind
      - relation_type: prov:wasDerivedFrom
        source: corum
      - relation_type: prov:wasDerivedFrom
        source: msigdb
      - relation_type: prov:wasDerivedFrom
        source: mirtarbase
      - relation_type: prov:wasDerivedFrom
        source: drugbank
      - relation_type: prov:wasDerivedFrom
        source: reconx
      - relation_type: prov:wasDerivedFrom
        source: ctd
      - relation_type: prov:wasDerivedFrom
        source: kegg
      - relation_type: prov:wasDerivedFrom
        source: inoh
      - relation_type: prov:wasDerivedFrom
        source: netpath
      - relation_type: prov:wasDerivedFrom
        source: pathbank
      - relation_type: prov:wasDerivedFrom
        source: innatedb
      - relation_type: prov:wasDerivedFrom
        source: biofactoid
  - category: Product
    compression: gzip
    description: PC v14 tab-delimited extended SIF node and edge file using HGNC-oriented identifiers for integrated Pathway Commons interactions.
    format: txt
    id: pathwaycommons.txt
    name: Extended SIF TXT Format
    original_source:
      - relation_type: prov:hadPrimarySource
        source: pathwaycommons
    product_file_size: 115608500
    product_url: https://download.baderlab.org/PathwayCommons/PC2/v14/pc-hgnc.txt.gz
    secondary_source:
      - relation_type: prov:wasDerivedFrom
        source: chebi
      - relation_type: prov:wasDerivedFrom
        source: uniprot
      - relation_type: prov:wasDerivedFrom
        source: unichem
      - relation_type: prov:wasDerivedFrom
        source: reactome
      - relation_type: prov:wasDerivedFrom
        source: pid
      - relation_type: prov:wasDerivedFrom
        source: phosphositeplus
      - relation_type: prov:wasDerivedFrom
        source: humancyc
      - relation_type: prov:wasDerivedFrom
        source: hprd
      - relation_type: prov:wasDerivedFrom
        source: panther
      - relation_type: prov:wasDerivedFrom
        source: dip
      - relation_type: prov:wasDerivedFrom
        source: biogrid
      - relation_type: prov:wasDerivedFrom
        source: intact
      - relation_type: prov:wasDerivedFrom
        source: bind
      - relation_type: prov:wasDerivedFrom
        source: corum
      - relation_type: prov:wasDerivedFrom
        source: msigdb
      - relation_type: prov:wasDerivedFrom
        source: mirtarbase
      - relation_type: prov:wasDerivedFrom
        source: drugbank
      - relation_type: prov:wasDerivedFrom
        source: reconx
      - relation_type: prov:wasDerivedFrom
        source: ctd
      - relation_type: prov:wasDerivedFrom
        source: kegg
      - relation_type: prov:wasDerivedFrom
        source: inoh
      - relation_type: prov:wasDerivedFrom
        source: netpath
      - relation_type: prov:wasDerivedFrom
        source: pathbank
      - relation_type: prov:wasDerivedFrom
        source: innatedb
      - relation_type: prov:wasDerivedFrom
        source: biofactoid
publications:
  - authors:
      - Bader GD
      - Betel D
      - Hogue CW
    doi: 10.1093/nar/gkg056
    id: doi:10.1093/nar/gkg056
    journal: Nucleic Acids Research
    title: 'BIND: the Biomolecular Interaction Network Database'
    year: '2003'
  - authors:
      - Alfarano C
      - Andrade CE
      - Anthony K
    doi: 10.1093/nar/gki051
    id: doi:10.1093/nar/gki051
    journal: Nucleic Acids Research
    title: The Biomolecular Interaction Network Database and related tools 2005 update
    year: '2005'
  - authors:
      - Ruth Isserlin
      - Rashad A. El-Badrawi
      - Gary D. Bader
    doi: 10.1093/database/baq037
    id: https://doi.org/10.1093/database/baq037
    journal: Database
    title: The Biomolecular Interaction Network Database in PSI-MI 2.5
    year: '2011'
rrid: SCR_003576
synonyms:
  - BIND
---

# Biomolecular Interaction Network Database (BIND)

## Overview

The Biomolecular Interaction Network Database (BIND) was a pioneering database designed to store full descriptions of interactions, molecular complexes, and pathways. It captured detailed information about experimental conditions, chemical dynamics, and cellular localization of interactions.

## Status

BIND is no longer active as a standalone public resource. In 2006, it was acquired by Unleashed Informatics and incorporated into the Biomolecular Object Network Databank (BOND). The original website, `bind.ca`, no longer resolves, and the BOND address now redirects to a company home page.

## Data Access

The Bader Lab translated the last BIND release, from 2005, to PSI-MI XML 2.5 and PSI-MITAB 2.5. The files are on the [Bader Lab download site](https://download.baderlab.org/BINDTranslation/), which states that the translated data is in the public domain and can be used and redistributed without restriction. Smaller archives with only the top species are in the same folder.

BIND data is also available through aggregator databases such as iRefIndex.

## Key Features

- **Interaction Data**: Detailed descriptions of molecular interactions.
- **Complexes and Pathways**: Storage of supramolecular complexes and pathway information.
- **Standardization**: One of the early adopters of standard formats for interaction data.

## References

- Bader GD, Betel D, Hogue CW. BIND: the Biomolecular Interaction Network Database. Nucleic Acids Res. 2003 Jan 1;31(1):248-50. doi: 10.1093/nar/gkg056. PMID: 12519993.
- Isserlin R, El-Badrawi RA, Bader GD. The Biomolecular Interaction Network Database in PSI-MI 2.5. Database. 2011;2011:baq037. doi: 10.1093/database/baq037.
