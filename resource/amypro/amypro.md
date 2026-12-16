---
activity_status: active
category: DataSource
contacts:
- category: Individual
  contact_details:
  - contact_type: email
    value: mvaradi@ebi.ac.uk
  label: Mihaly Varadi
- category: Individual
  contact_details:
  - contact_type: email
    value: wim.vranken@vub.be
  label: Wim Vranken
creation_date: '2026-12-16T00:00:00Z'
description: AmyPro is a manually curated database of amyloid precursor proteins and
  their experimentally validated amyloidogenic sequence regions. Each entry gives the
  protein, its species, the amyloidogenic regions, known mutations, prion status, and
  supporting literature, with links to UniProt and PDB.
domains:
- biomedical
- proteomics
- protein domains
- protein structure
homepage_url: https://amypro.net/
id: amypro
last_modified_date: '2026-12-16T00:00:00Z'
layout: resource_detail
name: AmyPro
products:
- category: GraphicalInterface
  description: Web interface for browsing and searching AmyPro entries and viewing
    amyloidogenic regions on protein sequences and structures.
  format: http
  id: amypro.portal
  name: AmyPro Web Interface
  original_source:
  - relation_type: prov:hadPrimarySource
    source: amypro
  product_url: https://amypro.net/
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
- category: Product
  description: Sequences of the AmyPro proteins in FASTA format.
  format: fasta
  id: amypro.fasta
  name: AmyPro Sequences (FASTA)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: amypro
  product_file_size: 60959
  product_url: https://amypro.net/data/amypro.fasta
  secondary_source:
  - relation_type: prov:used
    source: uniprot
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
  - Mihaly Varadi
  - Greet De Baets
  - Wim F Vranken
  - Peter Tompa
  - Rita Pancsa
  doi: 10.1093/nar/gkx950
  id: https://doi.org/10.1093/nar/gkx950
  journal: Nucleic Acids Research
  preferred: true
  title: 'AmyPro: a database of proteins with validated amyloidogenic regions'
  year: '2018'
---
# AmyPro

## Overview

Amyloids are ordered protein aggregates. Some are linked to disease, while others have a normal biological role. AmyPro collects proteins that form amyloids, along with the parts of their sequences that have been shown by experiment to be amyloidogenic.

The database currently has 125 entries. Human proteins are the largest group, with 60 entries, followed by *Saccharomyces cerevisiae* with 13.

## Content

Each entry includes:

- Protein name, species, and UniProt accession
- PDB structures, where available
- Amyloidogenic regions and the full sequence
- Category, prion status, and known mutations
- PubMed references

## Access

The full dataset can be downloaded as tab-delimited text, JSON, or FASTA. The site reports its last update as 25 August 2023, and the download files are dated 21 January 2025. The site does not state a license.

AmyPro is hosted by the Bio2Byte group at the Vrije Universiteit Brussel, Belgium.

## Related Resources

- [AmyCo](../amyco/amyco.html): diseases related to amyloid deposition. Its entries link to AmyPro.
