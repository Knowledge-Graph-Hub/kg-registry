---
activity_status: active
category: Ontology
contacts:
  - category: Organization
    contact_details:
      - contact_type: email
        value: contact@dublincore.net
      - contact_type: github
        value: dcmi
      - contact_type: url
        value: https://www.dublincore.org/
    label: Dublin Core Metadata Initiative (DCMI)
creation_date: '2025-06-04T00:00:00Z'
description: Dublin Core Metadata Terms (DCT) is a vocabulary of standardized metadata elements for describing resources, providing interoperable metadata standards for resource discovery across digital libraries and information systems.
domains:
  - information technology
  - literature
  - metadata
homepage_url: https://www.dublincore.org/specifications/dublin-core/dcmi-terms/
id: dct
last_modified_date: '2026-12-08T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/licenses/by/4.0/
  label: CC BY 4.0
name: Dublin Core Terms
products:
  - category: DocumentationProduct
    description: Authoritative DCMI specification for Dublin Core metadata terms in the /terms/ namespace, including properties, classes, encoding schemes, and usage notes.
    format: http
    id: dct.spec
    name: Dublin Core Terms Specification
    original_source:
      - relation_type: prov:hadPrimarySource
        source: dct
    product_url: https://www.dublincore.org/specifications/dublin-core/dcmi-terms/
  - category: DataModelProduct
    description: RDF vocabulary endpoint for Dublin Core terms in the /terms/ namespace.
    format: rdfxml
    id: dct.rdf
    name: Dublin Core Terms RDF Vocabulary
    original_source:
      - relation_type: prov:hadPrimarySource
        source: dct
    product_url: http://purl.org/dc/terms/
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
    description: KGX TSV transform of DC Terms (DCT), produced by KG-Bioportal from the BioPortal submission. The archive contains DCT_nodes.tsv and DCT_edges.tsv.
    edge_count: 360
    format: kgx
    id: dct.kg-bioportal
    name: DCT KGX graph (KG-Bioportal)
    node_count: 240
    original_source:
      - relation_type: prov:hadPrimarySource
        source: dct
    product_file_size: 6920
    product_url: https://github.com/ncbo/kg-bioportal/releases/download/data-2026.07/DCT.tar.gz
semantic_farm_prefixes:
  - dcterms
synonyms:
  - DCT
  - DCMI Terms
  - Dublin Core
  - Dublin Core Metadata Initiative
---

# Dublin Core Terms

Dublin Core Terms is the authoritative DCMI vocabulary for describing resources
in interoperable metadata systems. The specification covers the fifteen original
Dublin Core elements as well as the extended `/terms/` namespace of properties,
classes, vocabulary encoding schemes, and syntax encoding schemes used across RDF
and linked-data applications.

This page focuses on the DCT vocabulary itself rather than the broader DCMI
organization. The owned products above point to the canonical human-readable
specification and the machine-resolvable RDF vocabulary, while the foreign
propagated UBKG products are preserved because they cite DCT as an upstream
source.
