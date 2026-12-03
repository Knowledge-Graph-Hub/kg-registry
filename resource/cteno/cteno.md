---
activity_status: active
category: Ontology
collection:
- obo-foundry
contacts:
- category: Individual
  label: Chris Mungall
  orcid: 0000-0002-6601-2165
  contact_details:
  - contact_type: email
    value: cjmungall@lbl.gov
  - contact_type: github
    value: cmungall
creation_date: '2025-09-29T00:00:00Z'
description: An anatomical and developmental ontology for ctenophores (Comb Jellies)
domains:
- anatomy and development
homepage_url: https://github.com/obophenotype/ctenophore-ontology
id: cteno
last_modified_date: '2026-12-03T00:00:00Z'
layout: resource_detail
license:
  id: http://creativecommons.org/licenses/by/3.0/
  label: CC BY 3.0
  logo: http://mirrors.creativecommons.org/presskit/buttons/80x15/png/by.png
name: Ctenophore Ontology
products:
- category: OntologyProduct
  description: Ctenophore Ontology in OWL format
  format: owl
  id: cteno.owl
  name: cteno.owl
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cteno
  - relation_type: prov:hadPrimarySource
    source: ro
  - relation_type: prov:hadPrimarySource
    source: uberon
  product_file_size: 15458
  product_url: http://purl.obolibrary.org/obo/cteno.owl
- category: GraphProduct
  compression: targz
  description: KGX TSV transform of Ctenophore Ontology (CTENO), produced by KG-Bioportal
    from the BioPortal submission. The archive contains CTENO_nodes.tsv and CTENO_edges.tsv.
  edge_count: 950
  format: kgx
  id: cteno.kg-bioportal
  name: CTENO KGX graph (KG-Bioportal)
  node_count: 680
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cteno
  product_file_size: 14433
  product_url: https://github.com/ncbo/kg-bioportal/releases/download/data-2026.07/CTENO.tar.gz
publications: []
repository: https://github.com/obophenotype/ctenophore-ontology
semantic_farm_prefixes:
- cteno
taxon:
- NCBITaxon:10197
---
## Description

An anatomical and developmental ontology for ctenophores (Comb Jellies)

## Contacts

- Chris Mungall (cjmungall@lbl.gov) [ORCID: 0000-0002-6601-2165](https://orcid.org/0000-0002-6601-2165)

## Products

### cteno.owl

Ctenophore Ontology in OWL format

**URL**: [http://purl.obolibrary.org/obo/cteno.owl](http://purl.obolibrary.org/obo/cteno.owl)

**Format**: owl

**Domains**: anatomy and development

**Taxon**: NCBITaxon:10197

---

*This resource was automatically synchronized from the OBO Foundry registry.*
