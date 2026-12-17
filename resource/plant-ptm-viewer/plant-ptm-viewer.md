---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: https://www.psb.ugent.be/webtools/ptm-viewer/contact.php
  label: VIB-UGent Center for Plant Systems Biology
creation_date: '2026-12-16T00:00:00Z'
description: Plant PTM Viewer is a database of plant protein post-translational modifications
  (PTMs) collected from published studies. It covers eight plant and algal species
  and more than 30 modification types, with tools to search proteins and sequence
  motifs, compare modified sites across species, and analyze protein lists.
domains:
- agriculture
- organisms
- plants
- post-translational modification
- proteomics
homepage_url: https://www.psb.ugent.be/webtools/ptm-viewer/
id: plant-ptm-viewer
last_modified_date: '2026-12-16T00:00:00Z'
layout: resource_detail
name: Plant PTM Viewer
products:
- category: GraphicalInterface
  description: Web interface for searching proteins, PTM types, and sequence motifs,
    comparing PTM sites across species with PTM BLAST, and testing protein lists for
    PTM enrichment.
  format: http
  id: plant-ptm-viewer.portal
  name: Plant PTM Viewer Web Portal
  original_source:
  - relation_type: prov:hadPrimarySource
    source: plant-ptm-viewer
  product_url: https://www.psb.ugent.be/webtools/ptm-viewer/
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
- category: Product
  description: Phosphorylation sites for all species, with protein, position, modified
    residue, source experiment, and peptide sequence. File dated 2023-07-17.
  format: csv
  id: plant-ptm-viewer.phosphorylation
  name: Plant PTM Viewer Phosphorylation Sites
  original_source:
  - relation_type: prov:hadPrimarySource
    source: plant-ptm-viewer
  product_file_size: 40295201
  product_url: https://www.psb.ugent.be/webtools/ptm-viewer/downloads/type/ph_allSPECIES.csv
- category: Product
  description: Arabidopsis thaliana proteins, each with the number and types of PTMs
    recorded. File dated 2023-07-17.
  format: csv
  id: plant-ptm-viewer.arabidopsis
  name: Plant PTM Viewer Arabidopsis Proteins
  original_source:
  - relation_type: prov:hadPrimarySource
    source: plant-ptm-viewer
  product_file_size: 4730822
  product_url: https://www.psb.ugent.be/webtools/ptm-viewer/downloads/species/ath_allPTM.csv
publications:
- authors:
  - Patrick Willems
  - Lieven Sterck
  - Avilien Dard
  - Jingjing Huang
  - Ive De Smet
  - Kris Gevaert
  - Frank Van Breusegem
  doi: 10.1093/jxb/erae270
  id: doi:10.1093/jxb/erae270
  journal: Journal of Experimental Botany
  preferred: true
  title: 'The Plant PTM Viewer 2.0: in-depth exploration of plant protein modification
    landscapes'
  year: '2024'
- authors:
  - Patrick Willems
  - Alison Horne
  - Thomas Van Parys
  - Sofie Goormachtig
  - Ive De Smet
  - Alexander Botzki
  - Frank Van Breusegem
  - Kris Gevaert
  doi: 10.1111/tpj.14345
  id: doi:10.1111/tpj.14345
  journal: The Plant Journal
  title: The Plant PTM Viewer, a central resource for exploring plant protein modifications
  year: '2019'
synonyms:
- PTM Viewer
taxon:
- NCBITaxon:3702
- NCBITaxon:3055
- NCBITaxon:3847
- NCBITaxon:4530
- NCBITaxon:3218
- NCBITaxon:4081
- NCBITaxon:4565
- NCBITaxon:4577
---

# Plant PTM Viewer

Plant PTM Viewer collects plant post-translational modification sites from published studies, from single-protein work
to large proteomics experiments. It is hosted by the VIB-UGent Center for Plant Systems Biology.

Downloads cover *Arabidopsis thaliana*, *Chlamydomonas reinhardtii*, soybean, rice, *Physcomitrium patens*, tomato, wheat and maize.
The download files are dated 2023-07-17, before the 2.0 publication (2024), so the website may hold newer data.

The site does not state a license. It asks users to cite the original study for each site as well as Plant PTM Viewer.
