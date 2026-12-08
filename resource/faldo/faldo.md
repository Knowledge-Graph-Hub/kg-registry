---
activity_status: active
category: Ontology
contacts:
  - category: Organization
    contact_details:
      - contact_type: url
        value: https://groups.google.com/forum/#!forum/faldo
    label: FALDO Google Group
creation_date: '2025-06-04T00:00:00Z'
description: FALDO (Feature Annotation Location Description Ontology) is an ontology for describing sequence feature locations using RDF/OWL. It provides a standardized way to represent genomic and protein sequence positions, regions, and strands in Semantic Web formats.
domains:
  - genomics
  - information technology
homepage_url: http://biohackathon.org/resource/faldo
id: faldo
last_modified_date: '2026-12-08T00:00:00Z'
layout: resource_detail
license:
  id: http://creativecommons.org/publicdomain/zero/1.0/
  label: CC0 1.0
name: FALDO
products:
  - category: OntologyProduct
    description: FALDO ontology in Turtle/RDF format for describing feature locations on sequences
    format: ttl
    id: faldo.ttl
    name: FALDO Ontology (Turtle)
    original_source:
      - relation_type: prov:hadPrimarySource
        source: faldo
    product_file_size: 13615
    product_url: http://biohackathon.org/resource/faldo.ttl
  - category: OntologyProduct
    description: FALDO ontology in RDF/XML format
    format: rdfxml
    id: faldo.rdf
    name: FALDO Ontology (RDF/XML)
    original_source:
      - relation_type: prov:hadPrimarySource
        source: faldo
    product_file_size: 25812
    product_url: http://biohackathon.org/resource/faldo.rdf
  - category: DocumentationProduct
    description: Interactive ontology browser with class and property descriptions
    format: http
    id: faldo.browser
    name: FALDO Ontology Browser
    original_source:
      - relation_type: prov:hadPrimarySource
        source: faldo
    product_url: http://biohackathon.org/resource/faldo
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
  - category: GraphProduct
    compression: targz
    description: KGX TSV transform of Feature Annotation Location Description Ontology (FALDO), produced by KG-Bioportal from the BioPortal submission. The archive contains FALDO_nodes.tsv and FALDO_edges.tsv.
    edge_count: 46
    format: kgx
    id: faldo.kg-bioportal
    latest_version: Created at the Biohackathon 2012 and 2013
    name: FALDO KGX graph (KG-Bioportal)
    node_count: 40
    original_source:
      - relation_type: prov:hadPrimarySource
        source: faldo
    product_file_size: 1346
    product_url: https://github.com/ncbo/kg-bioportal/releases/download/data-2026.07/FALDO.tar.gz
  - category: Product
    description: Per-dataset Turtle files of the jPOST database RDF on the NBDC LSDB Archive, one directory per JPST dataset.
    format: ttl
    id: jpost.rdf
    name: jPOSTdb RDF Files
    original_source:
      - relation_type: prov:hadPrimarySource
        source: jpost
    product_url: https://dbarchive.biosciencedbc.jp/data/jpostdb/data/rdf/
    secondary_source:
      - relation_type: prov:used
        source: uniprot
      - relation_type: prov:used
        source: ms
      - relation_type: prov:used
        source: faldo
publications:
  - authors:
      - Bolleman JT
      - Mungall CJ
      - Strozzi F
      - Baran J
      - Dumontier M
      - Bonnal RJ
      - Buels R
      - Hoehndorf R
      - Fujisawa T
      - Katayama T
      - Cock PJ
    doi: 10.1186/s13326-016-0067-z
    id: PMID:27296299
    journal: J Biomed Semantics
    preferred: true
    title: 'FALDO: a semantic standard for describing the location of nucleotide and protein feature annotation.'
    year: '2016'
repository: https://github.com/OBF/FALDO
semantic_farm_prefixes:
  - faldo
synonyms:
  - Feature Annotation Location Description Ontology
---

# FALDO

## Overview

FALDO (Feature Annotation Location Description Ontology) is an ontology designed to describe the locations of sequence features in a Species Web-compatible manner using RDF and OWL. Created during the BioHackathon 2012 and 2013 meetings, FALDO provides a standardized vocabulary for representing genomic and protein sequence positions, regions, and their associated properties such as strand orientation.

## Purpose

FALDO addresses the need for a consistent way to represent sequence feature locations across different biological databases and formats. It enables:

- Interoperability between genomic databases using Semantic Web technologies
- Standardized representation of sequence coordinates
- Support for both exact and fuzzy position descriptions
- Strand-aware position annotations
- Integration with existing formats like GFF3, GTF, and INSDC

## Key Concepts

### Position Types

FALDO defines several types of positions:

1. **ExactPosition**: Precisely known positions with specific coordinate values
2. **FuzzyPosition**: Positions without exact data
3. **InBetweenPosition**: Positions between two exact positions (e.g., restriction enzyme cut sites)
4. **InRangePosition**: Positions known to be within a range
5. **OneOfPosition**: Position known to be one of several specified locations

### Strand Information

- **ForwardStrandPosition**: Position on forward/positive (5' to 3') strand ('+' in GFF3)
- **ReverseStrandPosition**: Position on reverse/complement (3' to 5') strand ('-' in GFF3)
- **BothStrandsPosition**: Feature on both strands
- **StrandedPosition**: Parent class when strand is known

### Regions and Collections

- **Region**: Length of sequence with start and end positions representing a feature
- **CollectionOfRegions**: Multiple regions (e.g., join() and order() in INSDC)
- **ListOfRegions**: Ordered list of regions
- **BagOfRegions**: Unordered collection of regions

### Protein-Specific

- **N-TerminalPosition**: Start of protein/polypeptide (free amine group)
- **C-TerminalPosition**: End of protein/polypeptide (free carboxyl group)

## Coordinate System

- **1-based closed coordinates**: First amino acid or nucleotide has position value 1
- **Nucleotide sequences**: Count from 5' end
- **Amino acid sequences**: Count from N-terminus
- **Reference-based**: Position values anchored to a reference sequence (contig, chromosome, etc.)

## Properties

### Core Properties

- **location**: Links a feature to its position or region
- **begin**: Inclusive beginning of a position (start)
- **end**: Inclusive end of a position
- **reference**: Resource that position value is anchored to
- **position**: Offset along reference (integer ≥ 1)
- **before/after**: For InBetweenPosition descriptions

## Use Cases

1. **Genome Annotation**: Describing gene, exon, and other feature locations
2. **Protein Annotation**: Marking active sites, domains, and motifs
3. **Data Integration**: Combining genomic data from multiple sources
4. **Format Conversion**: Translating between GFF3, GTF, and RDF representations
5. **Semantic Queries**: SPARQL queries across genomic databases
6. **Linked Data**: Connecting genomic features across resources

## Format Compatibility

FALDO can represent features from:
- GFF3 (General Feature Format)
- GTF (Gene Transfer Format)
- INSDC feature tables
- UniProt feature annotations

## Serialization Formats

Available in multiple RDF serializations:
- **Turtle (.ttl)**: Human-readable RDF format
- **RDF/XML (.rdf)**: XML-based RDF format

## Example Usage

FALDO allows expressing locations like:
- "Gene X is located on chromosome 1 from position 1000 to 2000 on the forward strand"
- "Cleavage site is between amino acids 42 and 43"
- "Binding site is somewhere between positions 100 and 150"

## Management

**Creation**: BioHackathon 2012 and 2013

**Maintenance**: Community-maintained through GitHub

**Support**: Google Groups forum for discussions

**Repository**: https://github.com/OBF/FALDO

## Funding

FALDO development has been supported by:
- National Bioscience Database Center (NBDC) of Japan Science and Technology Agency (JST)
- Database Center for Life Science (DBCLS)
- Research Organization of Information and Systems (ROIS)
- Swiss Institute of Bioinformatics (SIB)
- Swiss Federal Government (SERI)
- NIH (R24OD011883)
- U.S. Department of Energy (DE-AC02-05CH11231)
- Scottish Government Rural and Environmental Research and Analysis Directorate
- DNA Databank of Japan (DDBJ)

## License

Licensed under Creative Commons Zero (CC0 1.0) - Public Domain Dedication

## Related Standards

- SPIN (SPARQL Inferencing Notation)
- OWL (Web Ontology Language)
- RDF (Resource Description Framework)

## Community

- **Discussion Forum**: https://groups.google.com/forum/#!forum/faldo
- **Documentation**: https://github.com/OBF/FALDO
- **Ontology Browser**: http://biohackathon.org/resource/faldo
