---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: https://github.com/WCRP-CMIP
  label: World Climate Research Programme (WCRP) CMIP Panel
creation_date: '2026-07-03T00:00:00Z'
description: The Coupled Model Intercomparison Project (CMIP) is a coordinated climate
  modeling framework organized under the World Climate Research Programme (WCRP).
  Its CMIP6 Controlled Vocabularies (CMIP6CV) define the standardized identifiers
  used across CMIP, including source_id (models), experiment_id (experiments), activity_id
  (MIP activities), and institution_id, published as machine-readable files.
domains:
- environment
- information technology
- climate
homepage_url: https://github.com/WCRP-CMIP/CMIP6_CVs
id: cmip
last_modified_date: '2026-12-21T00:00:00Z'
layout: resource_detail
name: Coupled Model Intercomparison Project (CMIP)
products:
- category: Product
  description: The CMIP6 Controlled Vocabularies (CMIP6CV) are machine-readable JSON
    files defining standardized CMIP identifiers such as source_id, experiment_id,
    activity_id, and institution_id.
  format: json
  id: cmip.cmip6cvs
  name: CMIP6 Controlled Vocabularies
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cmip
  product_url: https://github.com/WCRP-CMIP/CMIP6_CVs
- category: GraphProduct
  description: RDF knowledge graph integrating climate model and dataset metadata
    (from ESGF, CMIP controlled vocabularies, and the NASA GCMD keyword taxonomy)
    with entities and relationships extracted from climate-science publications. Also
    served through the FRINK SPARQL and TPF endpoints. Distributed by the Proto-OKN
    FRINK platform as an HDT file; the product URL always resolves to the latest release.
  format: hdt
  id: climatemodelskg.graph
  name: Climate Models KG Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: climatemodelskg
  - relation_type: prov:hadPrimarySource
    source: esgf
  - relation_type: prov:hadPrimarySource
    source: cmip
  - relation_type: prov:hadPrimarySource
    source: gcmd
  product_file_size: 77018329
  product_url: https://apps.okn.us/kgf/climatemodelskg/latest/export/data.hdt
---
## Description

The Coupled Model Intercomparison Project (CMIP) is a coordinated climate model
intercomparison framework organized under the World Climate Research Programme
(WCRP). CMIP defines standardized controlled vocabularies that name and describe
the models, experiments, activities, institutions, and variables used across the
project. The CMIP6 Controlled Vocabularies (CMIP6CV) are published as
machine-readable JSON and underpin the metadata used by the ESGF archives.

## Products

### CMIP6 Controlled Vocabularies

Machine-readable JSON definitions of CMIP6 identifiers (source_id, experiment_id,
activity_id, institution_id, and more).

**URL**: [https://github.com/WCRP-CMIP/CMIP6_CVs](https://github.com/WCRP-CMIP/CMIP6_CVs)

**Format**: json
</content>
</invoke>