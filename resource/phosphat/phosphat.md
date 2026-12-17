---
activity_status: active
category: DataSource
collection:
- ber
contacts:
- category: Organization
  contact_details:
  - contact_type: email
    value: zhaoxia_zhang@uni-hohenheim.de
  - contact_type: url
    value: https://phosphat.uni-hohenheim.de/
  label: PhosPhAt
creation_date: '2026-06-02T00:00:00Z'
description: PhosPhAt is the Arabidopsis Protein Phosphorylation Site Database, collecting
  experimentally identified Arabidopsis phosphorylation sites, peptide annotations,
  kinase-target relationships, and plant-specific phosphorylation-site prediction
  tools.
domains:
- agriculture
- proteomics
- post-translational modification
- organisms
- plants
homepage_url: https://phosphat.uni-hohenheim.de/
id: phosphat
last_modified_date: '2026-12-16T00:00:00Z'
layout: resource_detail
name: PhosPhAt
products:
- category: GraphicalInterface
  description: PhosPhAt 4.0 web portal for searching Arabidopsis phosphorylation sites,
    kinase-target relationships, phosphopeptide records, mass spectra, and plant-specific
    phosphorylation-site predictions. It includes some phosphorylation sites imported
    from UniProt.
  format: http
  id: phosphat.portal
  name: PhosPhAt Web Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: phosphat
  product_url: https://phosphat.uni-hohenheim.de/
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: uniprot
- category: Product
  description: Bulk CSV dataset of experimentally identified Arabidopsis phosphorylation
    sites from PhosPhAt 4.0.
  format: csv
  id: phosphat.experimental-sites
  latest_version: '2022-10-17'
  name: PhosPhAt Experimental Sites CSV
  original_source:
  - relation_type: prov:hadPrimarySource
    source: phosphat
  product_file_size: 311100115
  product_url: https://phosphat.uni-hohenheim.de/Phosphat_20221017.csv
- category: Product
  description: PhosPhAt protein-with-motif CSV dataset for Arabidopsis phosphoproteins
    and motif annotations.
  format: csv
  id: phosphat.protein-motif
  latest_version: '2024'
  name: PhosPhAt Protein with Motif CSV
  original_source:
  - relation_type: prov:hadPrimarySource
    source: phosphat
  product_file_size: 52867920
  product_url: https://phosphat.uni-hohenheim.de/pepprotein_motif_2024.csv
- category: ProcessProduct
  description: PhosPhAt plant-specific phosphorylation-site predictor trained on the
    experimental Arabidopsis serine, threonine, and tyrosine phosphorylation dataset.
  format: http
  id: phosphat.predictor
  name: PhosPhAt Phosphorylation Site Predictor
  original_source:
  - relation_type: prov:hadPrimarySource
    source: phosphat
  product_url: https://phosphat.uni-hohenheim.de/phosphat.html
- category: Product
  description: Download page for phosphorylation hotspots in the Arabidopsis proteome,
    with experimentally determined hotspots, training and test sets, and predicted
    hotspots.
  format: http
  id: phosphat.hotspots
  name: PhosPhAt Phosphorylation Hotspots
  original_source:
  - relation_type: prov:hadPrimarySource
    source: phosphat
  product_url: https://phosphat.uni-hohenheim.de/hotspots.html
- category: Product
  description: Tab-delimited hotspot prediction scores for all 12,866,960 sequence
    windows in the Arabidopsis proteome, dated 2012-07-04.
  format: tsv
  id: phosphat.hotspot-scores
  name: PhosPhAt Hotspot Prediction Scores
  original_source:
  - relation_type: prov:hadPrimarySource
    source: phosphat
  product_file_size: 577862867
  product_url: https://phosphat.uni-hohenheim.de/hotspots/2012-07-04-precision-proteom-predicted-on-007.tab
- category: GraphProduct
  description: Current iPTMnet PTM record table with PTM type, source, UniProt protein,
    organism, site, enzyme, relation identifiers, and publication evidence.
  format: tsv
  id: iptmnet.ptm
  license:
    id: https://creativecommons.org/licenses/by-nc-sa/4.0/
    label: CC BY-NC-SA 4.0
  name: iPTMnet PTM Table
  original_source:
  - relation_type: prov:hadPrimarySource
    source: iptmnet
  product_file_size: 44116546
  product_url: https://research.bioinformatics.udel.edu/iptmnet_data/files/current/ptm.txt
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: dbptm
  - relation_type: prov:wasDerivedFrom
    source: dbsno
  - relation_type: prov:wasDerivedFrom
    source: efip
  - relation_type: prov:wasDerivedFrom
    source: hprd
  - relation_type: prov:wasDerivedFrom
    source: nextprot
  - relation_type: prov:wasDerivedFrom
    source: p3db
  - relation_type: prov:wasDerivedFrom
    source: phosphoelm
  - relation_type: prov:wasDerivedFrom
    source: phosphogrid
  - relation_type: prov:wasDerivedFrom
    source: phosphositeplus
  - relation_type: prov:wasDerivedFrom
    source: phosphat
  - relation_type: prov:wasDerivedFrom
    source: pombase
  - relation_type: prov:wasDerivedFrom
    source: pubtator
  - relation_type: prov:wasDerivedFrom
    source: rlims-p
  - relation_type: prov:wasDerivedFrom
    source: signor
  - relation_type: prov:wasDerivedFrom
    source: uniprot
- category: Product
  description: Download page with CSV files of all PTM data, as 8 files by species
    and 33 files by PTM type. The resources page names PhosPhAt and UniProtKB as sources
    of PTM sites and protein annotation.
  format: http
  id: plant-ptm-viewer.downloads
  name: Plant PTM Viewer Downloads
  original_source:
  - relation_type: prov:hadPrimarySource
    source: plant-ptm-viewer
  - relation_type: prov:hadPrimarySource
    source: phosphat
  - relation_type: prov:hadPrimarySource
    source: uniprot
  product_url: https://www.psb.ugent.be/webtools/ptm-viewer/download.php
publications:
- authors:
  - Matthias Zulawski
  - Roman Braginets
  - Waltraud X Schulze
  doi: 10.1093/nar/gks1081
  id: doi:10.1093/nar/gks1081
  journal: Nucleic Acids Research
  preferred: true
  title: PhosPhAt goes kinases - searchable protein kinase target information in the
    plant phosphorylation site database PhosPhAt
  year: '2012'
- authors:
  - Lin Xi
  - Zhaoxia Zhang
  - Waltraud X Schulze
  doi: 10.1007/978-1-0716-1625-3_14
  id: doi:10.1007/978-1-0716-1625-3_14
  journal: Methods in Molecular Biology
  title: 'PhosPhAt 4.0: An Updated Arabidopsis Database for Searching Phosphorylation
    Sites and Kinase-Target Interactions'
  year: '2021'
- authors:
  - Petra Durek
  - Rebecca Schmidt
  - Joshua L Heazlewood
  - Alexandra Jones
  - Denise MacLean
  - Alexander Nagel
  - Bettina Kersten
  - Waltraud X Schulze
  doi: 10.1093/nar/gkp810
  id: doi:10.1093/nar/gkp810
  journal: Nucleic Acids Research
  title: 'PhosPhAt: the Arabidopsis thaliana phosphorylation site database. An update'
  year: '2010'
- authors:
  - Joshua L Heazlewood
  - Petra Durek
  - Joachim Hummel
  - Joachim Selbig
  - Wolfram Weckwerth
  - Dirk Walther
  - Waltraud X Schulze
  doi: 10.1093/nar/gkm812
  id: doi:10.1093/nar/gkm812
  journal: Nucleic Acids Research
  title: PhosPhAt, a database of phosphorylation sites in Arabidopsis thaliana and
    a plant-specific phosphorylation site predictor
  year: '2007'
rrid: SCR_003332
synonyms:
- Arabidopsis Protein Phosphorylation Site Database
taxon:
- NCBITaxon:3702
---

# PhosPhAt

PhosPhAt is an Arabidopsis phosphorylation-site resource with searchable
experimental phosphosite data, kinase-target information, bulk CSV downloads,
a plant-specific phosphorylation-site predictor, and predicted phosphorylation hotspots.

The PhosPhAt statistics page lists 37,422 serine, 7,697 threonine and 1,317 tyrosine phosphosites, and 4,092
kinase-target pairs (read 2026-12-16). The site does not state a license; it asks users to cite
its publications.
