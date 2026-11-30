---
activity_status: inactive
category: DataSource
contacts:
- category: Individual
  contact_details:
  - contact_type: github
    value: JDRomano2
  label: Joseph D. Romano
  orcid: 0000-0002-7999-4399
- category: Individual
  label: Nicholas P. Tatonetti
creation_date: '2026-11-30T00:00:00Z'
description: VenomKB is a knowledge base of therapeutic uses of animal venoms and
  venom compounds, built from manually curated literature records and from MEDLINE
  and Semantic MEDLINE text mining. Version 2.0 covers venom bioactivities, sequences,
  structures, and classifications, and is accompanied by the Venom Ontology.
domains:
- pharmacology
- toxicology
- drug discovery
- natural products
- chemistry and biochemistry
homepage_url: http://venomkb.org
id: venomkb
last_modified_date: '2026-11-30T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/licenses/by/4.0/
  label: CC BY 4.0 (FigShare data records); GPL-3.0 (code)
name: VenomKB
products:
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
- category: Product
  description: Effects of venom compounds on mammalian anatomy retrieved from Semantic
    MEDLINE (SemMedDB) predications by the SemanticVExtractor algorithm. Frozen copy
    of the VenomKB v1.0 data on FigShare.
  format: csv
  id: venomkb.semantic_vextractor
  license:
    id: https://creativecommons.org/licenses/by/4.0/
    label: CC BY 4.0
  name: VenomKB SemanticVExtractor Records
  original_source:
  - relation_type: prov:hadPrimarySource
    source: venomkb
  - relation_type: prov:hadPrimarySource
    source: semmeddb
  product_file_size: 573792
  product_url: https://ndownloader.figshare.com/files/2398999
- category: Product
  description: Precision and recall of the VExtractor and SemanticVExtractor algorithms
    measured against the manually curated gold standard. FigShare data record for
    the VenomKB v1.0 paper.
  format: xlsx
  id: venomkb.prec_and_recall
  license:
    id: https://creativecommons.org/licenses/by/4.0/
    label: CC BY 4.0
  name: VenomKB Extraction Recall Test
  original_source:
  - relation_type: prov:hadPrimarySource
    source: venomkb
  product_file_size: 43538
  product_url: https://ndownloader.figshare.com/files/1866816
- category: OntologyProduct
  description: The Venom Ontology (version 2.1.0-alpha), an OWL ontology for representing
    animal venoms and venom components, distributed in the VenomKB v2.0 repository.
  format: owl
  id: venomkb.venom_ontology
  latest_version: 2.1.0-alpha
  license:
    id: https://www.gnu.org/licenses/gpl-3.0.html
    label: GPL-3.0
  name: Venom Ontology
  original_source:
  - relation_type: prov:hadPrimarySource
    source: venomkb
  product_file_size: 9544135
  product_url: https://raw.githubusercontent.com/JDRomano2/venomkb/master/ontology/venom_ontology_2.1.0-alpha.owl
- category: Product
  description: MongoDB dump (BSON) of the VenomKB v2.0 database, with collections for
    venom proteins, species, genomes, venoms, systemic effects, and the database index.
  dump_format: other
  format: mixed
  id: venomkb.mongodb_dump
  license:
    id: https://www.gnu.org/licenses/gpl-3.0.html
    label: GPL-3.0
  name: VenomKB v2.0 MongoDB Dump
  original_source:
  - relation_type: prov:hadPrimarySource
    source: venomkb
  product_url: https://github.com/JDRomano2/venomkb/tree/master/dump/venomkb-staging
- category: ProcessProduct
  description: Source code for the VenomKB v2.0 web application, API, and the Python
    package used to build and populate the database.
  format: javascript
  id: venomkb.code
  latest_version: 2.0.1-alpha
  license:
    id: https://www.gnu.org/licenses/gpl-3.0.html
    label: GPL-3.0
  name: VenomKB Code
  original_source:
  - relation_type: prov:hadPrimarySource
    source: venomkb
  product_url: https://github.com/JDRomano2/venomkb
publications:
- authors:
  - Joseph D. Romano
  - Nicholas P. Tatonetti
  doi: 10.1038/sdata.2015.65
  id: doi:10.1038/sdata.2015.65
  journal: Scientific Data
  preferred: true
  title: VenomKB, a new knowledge base for facilitating the validation of putative
    venom therapies
  year: '2015'
- authors:
  - Joseph D. Romano
  - Victor Nwankwo
  - Nicholas P. Tatonetti
  doi: 10.1101/295204
  id: doi:10.1101/295204
  journal: bioRxiv
  title: 'VenomKB v2.0: A knowledge repository for computational toxinology'
  year: '2018'
repository: https://github.com/JDRomano2/venomkb
warnings:
- The VenomKB website (venomkb.org, formerly venomkb.tatonettilab.org) no longer resolves
  when checked on 2026-11-30; the most recent Internet Archive capture found is from
  2023-09-27.
  The v1.0 data remain on FigShare and the v2.0 code, ontology, and database dump remain
  on GitHub.
---
## Description

VenomKB is a knowledge base for discovering and validating therapeutic uses of animal venoms and venom-derived compounds, developed in the Tatonetti Lab at Columbia University.

Version 1.0 (Romano and Tatonetti, 2015) held 42,723 records in three tables, all drawn from 5,117 MEDLINE articles indexed with the MeSH heading 'Venoms/therapeutic use':

1. Manually curated putative and established venom therapies.
2. Records extracted automatically by the VExtractor algorithm, which annotates article titles and abstracts with the NCBO BioPortal Annotator.
3. Records retrieved from Semantic MEDLINE (SemMedDB) by the SemanticVExtractor algorithm, describing effects of venom compounds on mammalian anatomy.

A frozen copy of these tables is on FigShare under CC BY 4.0.

Version 2.0 (2018 preprint) covers venom bioactivities, sequences, structures, and classifications, with tools for programmatic access. Its GitHub repository holds the code, a MongoDB database dump (collections for venom proteins, species, genomes, venoms, and systemic effects), and the Venom Ontology, an OWL ontology for representing animal venoms and venom components.

The website is no longer online.
