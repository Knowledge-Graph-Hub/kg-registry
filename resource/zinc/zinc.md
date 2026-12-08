---
activity_status: active
category: DataSource
contacts:
  - category: Organization
    contact_details:
      - contact_type: url
        value: https://zinc.docking.org/
    label: Irwin and Shoichet Laboratories, University of California, San Francisco
creation_date: '2026-11-22T00:00:00Z'
description: ZINC (ZINC Is Not Commercial) is a free database of commercially available chemical compounds prepared for virtual screening, molecular docking, and ligand discovery, developed by the Irwin and Shoichet Laboratories at the University of California, San Francisco (UCSF). Across releases such as ZINC15, ZINC20, and ZINC-22, it provides 3D-ready molecule tranches, SMILES, and vendor catalog annotations for billions of purchasable small molecules.
domains:
  - chemistry and biochemistry
  - drug discovery
homepage_url: https://zinc.docking.org/
id: zinc
last_modified_date: '2026-12-08T00:00:00Z'
layout: resource_detail
name: ZINC
products:
  - category: GraphicalInterface
    description: Primary ZINC web portal for searching and browsing purchasable compounds, tranches, and catalog subsets.
    format: http
    id: zinc.portal
    name: ZINC Web Portal
    original_source:
      - relation_type: prov:hadPrimarySource
        source: zinc
    product_url: https://zinc.docking.org/
  - category: GraphicalInterface
    description: ZINC15 web interface for searching and downloading 3D-ready purchasable compounds and catalogs.
    format: http
    id: zinc.zinc15
    name: ZINC15 Portal
    original_source:
      - relation_type: prov:hadPrimarySource
        source: zinc
    product_url: https://zinc15.docking.org/
  - category: GraphicalInterface
    description: CartBlanche22 web interface for searching the multi-billion-molecule ZINC-22 chemical space by SMILES, ZINC ID, and similarity.
    format: http
    id: zinc.cartblanche22
    name: CartBlanche22 (ZINC-22 Search)
    original_source:
      - relation_type: prov:hadPrimarySource
        source: zinc
    product_url: https://cartblanche22.docking.org/
  - category: Product
    description: Bulk download file server hosting ZINC compound tranches, 3D structures, and database subsets for virtual screening.
    format: mixed
    id: zinc.files
    name: ZINC Bulk File Downloads
    original_source:
      - relation_type: prov:hadPrimarySource
        source: zinc
    product_url: https://files.docking.org/
  - category: MappingProduct
    description: BitterDB 2024 mapping of BitterDB compound IDs to ZINC database identifiers.
    format: csv
    id: bitterdb.downloads.zinc_mapping
    name: BitterDB 2024 Compound to ZINC Mapping
    original_source:
      - relation_type: prov:hadPrimarySource
        source: bitterdb
      - relation_type: prov:hadPrimarySource
        source: zinc
    product_url: https://bitterdb.agri.huji.ac.il/downloads/2024/?file=compzinclinksA_2024.csv
publications:
  - authors:
      - Irwin JJ
      - Tang KG
      - Young J
      - Dandarchuluun C
      - Wong BR
      - Khurelbaatar M
      - Moroz YS
      - Mayfield J
      - Sayle RA
    doi: 10.1021/acs.jcim.0c00675
    id: PMID:33118813
    journal: J Chem Inf Model
    preferred: true
    title: ZINC20-A Free Ultralarge-Scale Chemical Database for Ligand Discovery.
    year: '2020'
semantic_farm_prefixes:
  - zinc
synonyms:
  - ZINC Database
  - ZINC15
  - ZINC20
  - ZINC-22
---

# ZINC

## Overview

ZINC (ZINC Is Not Commercial) is a free public database of commercially available chemical compounds prepared for molecular docking and virtual screening, maintained by the Irwin and Shoichet Laboratories in the Department of Pharmaceutical Chemistry at UCSF.

## Access

- **Web Portals**: Browse and search compounds via [ZINC](https://zinc.docking.org/), [ZINC15](https://zinc15.docking.org/), and [CartBlanche22](https://cartblanche22.docking.org/).
- **Bulk Downloads**: 3D-ready tranches and compound subsets are distributed via [files.docking.org](https://files.docking.org/).

## Citation

Irwin JJ, Tang KG, Young J, et al. ZINC20—A Free Ultralarge-Scale Chemical Database for Ligand Discovery. *J Chem Inf Model*. 2020;60(12):6065–6073. doi:10.1021/acs.jcim.0c00675
