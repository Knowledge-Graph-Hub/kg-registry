---
activity_status: active
category: Ontology
collection:
- obo-foundry
contacts:
- category: Individual
  contact_details:
  - contact_type: email
    value: batchelorc@rsc.org
  - contact_type: github
    value: batchelorc
  label: Colin Batchelor
  orcid: 0000-0001-5985-7429
creation_date: '2025-09-29T00:00:00Z'
description: The Chemical Methods Ontology (CHMO) describes methods used to collect
  data in chemical experiments, such as mass spectrometry and electron microscopy;
  to prepare and separate material for further analysis, such as sample ionisation,
  chromatography, and electrophoresis; and to synthesise materials, such as epitaxy
  and continuous vapour deposition. It also describes the instruments used in these
  experiments, such as mass spectrometers and chromatography columns. It is intended
  to be complementary to the Ontology for Biomedical Investigations (OBI).
domains:
- chemistry and biochemistry
- biomedical
homepage_url: https://github.com/rsc-ontology/rsc-cmo
id: chmo
last_modified_date: '2026-12-16T00:00:00Z'
layout: resource_detail
license:
  id: http://creativecommons.org/licenses/by/4.0/
  label: CC BY 4.0
  logo: http://mirrors.creativecommons.org/presskit/buttons/80x15/png/by.png
name: Chemical Methods Ontology
products:
- category: OntologyProduct
  description: Chemical Methods Ontology in OWL format, with imported terms merged
    in.
  format: owl
  id: chmo.owl
  latest_version: '2026-10-26'
  name: CHMO OWL
  original_source:
  - relation_type: prov:hadPrimarySource
    source: chmo
  product_file_size: 5630993
  product_url: http://purl.obolibrary.org/obo/chmo.owl
- category: GraphProduct
  description: RDF knowledge graph materialized by the MetaBoKG workflow from public
    metabolomics repository outputs, GNPS molecular-networking jobs, annotation evidence,
    sample metadata, and environmental and taxonomic context. The repository documents
    generated per-job Turtle files under mapping/kg and loading into Virtuoso named
    graphs.
  format: mixed
  id: metabokg.graph
  latest_version: arXiv v1 demonstration
  name: MetaboKG RDF Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: metabokg
  - relation_type: prov:hadPrimarySource
    source: pubmed
  - relation_type: prov:hadPrimarySource
    source: pmc
  - relation_type: prov:hadPrimarySource
    source: gnps
  - relation_type: prov:hadPrimarySource
    source: massive
  - relation_type: prov:hadPrimarySource
    source: redu
  product_url: https://github.com/HolobiomicsLab/MetaBoKG
  secondary_source:
  - relation_type: prov:used
    source: ms
  - relation_type: prov:used
    source: chebi
  - relation_type: prov:used
    source: ncbitaxon
  - relation_type: prov:used
    source: envo
  - relation_type: prov:used
    source: ncit
  - relation_type: prov:used
    source: uberon
  - relation_type: prov:used
    source: chmo
  - relation_type: prov:used
    source: sio
  - relation_type: prov:used
    source: prov-o
  - relation_type: prov:used
    source: dcat
  - relation_type: prov:used
    source: afo
  warnings:
  - No static public graph release or hosted endpoint was available in the GitHub
    repository when curated on 2026-06-02; the repository documents local Turtle materialization
    and Virtuoso loading.
- category: DataModelProduct
  description: Turtle schema files defining MetaBoKG classes, properties, and ReDU
    class hierarchies used by the generated knowledge graph.
  format: ttl
  id: metabokg.schema
  license:
    id: https://www.apache.org/licenses/LICENSE-2.0
    label: Apache License 2.0
  name: MetaBoKG RDF Schema
  original_source:
  - relation_type: prov:hadPrimarySource
    source: metabokg
  product_url: https://github.com/HolobiomicsLab/MetaBoKG/tree/main/Schema
  secondary_source:
  - relation_type: prov:wasInformedBy
    source: ms
  - relation_type: prov:wasInformedBy
    source: chebi
  - relation_type: prov:wasInformedBy
    source: ncbitaxon
  - relation_type: prov:wasInformedBy
    source: envo
  - relation_type: prov:wasInformedBy
    source: ncit
  - relation_type: prov:wasInformedBy
    source: uberon
  - relation_type: prov:wasInformedBy
    source: chmo
  - relation_type: prov:wasInformedBy
    source: sio
  - relation_type: prov:wasInformedBy
    source: prov-o
  - relation_type: prov:wasInformedBy
    source: dcat
  - relation_type: prov:wasInformedBy
    source: afo
- category: GraphProduct
  compression: targz
  description: KGX TSV transform of Chemical Methods Ontology (CHMO), produced by
    KG-Bioportal from the BioPortal submission. The archive contains CHMO_nodes.tsv
    and CHMO_edges.tsv.
  edge_count: 4437
  format: kgx
  id: chmo.kg-bioportal
  latest_version: '2026-05-28'
  name: CHMO KGX graph (KG-Bioportal)
  node_count: 3656
  original_source:
  - relation_type: prov:hadPrimarySource
    source: chmo
  product_file_size: 219287
  product_url: https://github.com/ncbo/kg-bioportal/releases/download/data-2026.07/CHMO.tar.gz
- category: OntologyProduct
  description: Chemical Methods Ontology in OBO format, with imported terms merged
    in.
  format: obo
  id: chmo.obo
  latest_version: '2026-10-26'
  name: CHMO OBO
  original_source:
  - relation_type: prov:hadPrimarySource
    source: chmo
  product_file_size: 2003537
  product_url: http://purl.obolibrary.org/obo/chmo.obo
- category: OntologyProduct
  description: Chemical Methods Ontology in OBO Graphs JSON format, with imported
    terms merged in.
  format: json
  id: chmo.json
  latest_version: '2026-10-26'
  name: CHMO JSON
  original_source:
  - relation_type: prov:hadPrimarySource
    source: chmo
  product_file_size: 4314752
  product_url: http://purl.obolibrary.org/obo/chmo.json
- category: OntologyProduct
  description: Base release of the Chemical Methods Ontology in OWL format, holding
    only the axioms that belong to CHMO.
  format: owl
  id: chmo.base.owl
  latest_version: '2026-10-26'
  name: CHMO base OWL
  original_source:
  - relation_type: prov:hadPrimarySource
    source: chmo
  product_file_size: 4961835
  product_url: http://purl.obolibrary.org/obo/chmo/chmo-base.owl
- category: OntologyProduct
  description: PRIDE Controlled Vocabulary in OBO format (about 980 PRIDE terms),
    the source file that is edited directly in the repository.
  format: obo
  id: pride-cv.obo
  latest_version: releases/2026-09-22
  name: pride_cv.obo
  original_source:
  - relation_type: prov:hadPrimarySource
    source: pride-cv
  product_file_size: 224700
  product_url: https://raw.githubusercontent.com/PRIDE-Utilities/pride-ontology/master/pride_cv.obo
  secondary_source:
  - relation_type: prov:used
    source: chmo
  - relation_type: prov:used
    source: efo
- category: OntologyProduct
  description: PRIDE Controlled Vocabulary in OWL format, generated from the OBO file
    with ROBOT; this is the file loaded by the Ontology Lookup Service.
  format: owl
  id: pride-cv.owl
  name: pride_cv.owl
  original_source:
  - relation_type: prov:hadPrimarySource
    source: pride-cv
  product_file_size: 1077959
  product_url: https://raw.githubusercontent.com/PRIDE-Utilities/pride-ontology/master/pride_cv.owl
  secondary_source:
  - relation_type: prov:used
    source: chmo
  - relation_type: prov:used
    source: efo
- category: OntologyProduct
  description: Radiation Biology Ontology in OWL format
  format: owl
  id: rbo.owl
  name: rbo.owl
  original_source:
  - relation_type: prov:hadPrimarySource
    source: rbo
  - relation_type: prov:hadPrimarySource
    source: bfo
  - relation_type: prov:hadPrimarySource
    source: chmo
  - relation_type: prov:hadPrimarySource
    source: envo
  - relation_type: prov:hadPrimarySource
    source: obi
  - relation_type: prov:hadPrimarySource
    source: pato
  - relation_type: prov:hadPrimarySource
    source: ro
  - relation_type: prov:hadPrimarySource
    source: uo
  product_file_size: 1902434
  product_url: http://purl.obolibrary.org/obo/rbo.owl
- category: OntologyProduct
  description: Radiation Biology Ontology in OBO format
  format: obo
  id: rbo.obo
  name: rbo.obo
  original_source:
  - relation_type: prov:hadPrimarySource
    source: rbo
  - relation_type: prov:hadPrimarySource
    source: bfo
  - relation_type: prov:hadPrimarySource
    source: chmo
  - relation_type: prov:hadPrimarySource
    source: envo
  - relation_type: prov:hadPrimarySource
    source: obi
  - relation_type: prov:hadPrimarySource
    source: pato
  - relation_type: prov:hadPrimarySource
    source: ro
  - relation_type: prov:hadPrimarySource
    source: uo
  product_file_size: 486142
  product_url: http://purl.obolibrary.org/obo/rbo.obo
- category: OntologyProduct
  description: Sickle Cell Disease Ontology in OWL format
  format: owl
  id: scdo.owl
  name: scdo.owl
  original_source:
  - relation_type: prov:hadPrimarySource
    source: scdo
  - relation_type: prov:hadPrimarySource
    source: apollo_sv
  - relation_type: prov:hadPrimarySource
    source: aro
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: chmo
  - relation_type: prov:hadPrimarySource
    source: cmo
  - relation_type: prov:hadPrimarySource
    source: doid
  - relation_type: prov:hadPrimarySource
    source: dron
  - relation_type: prov:hadPrimarySource
    source: duo
  - relation_type: prov:hadPrimarySource
    source: envo
  - relation_type: prov:hadPrimarySource
    source: eupath
  - relation_type: prov:hadPrimarySource
    source: exo
  - relation_type: prov:hadPrimarySource
    source: gaz
  - relation_type: prov:hadPrimarySource
    source: gsso
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: hsapdv
  - relation_type: prov:hadPrimarySource
    source: ico
  - relation_type: prov:hadPrimarySource
    source: ido
  - relation_type: prov:hadPrimarySource
    source: idomal
  - relation_type: prov:hadPrimarySource
    source: mp
  - relation_type: prov:hadPrimarySource
    source: nbo
  - relation_type: prov:hadPrimarySource
    source: ncit
  - relation_type: prov:hadPrimarySource
    source: obi
  - relation_type: prov:hadPrimarySource
    source: ogms
  - relation_type: prov:hadPrimarySource
    source: opmi
  - relation_type: prov:hadPrimarySource
    source: pr
  - relation_type: prov:hadPrimarySource
    source: sbo
  - relation_type: prov:hadPrimarySource
    source: stato
  - relation_type: prov:hadPrimarySource
    source: symp
  - relation_type: prov:hadPrimarySource
    source: uo
  - relation_type: prov:hadPrimarySource
    source: vo
  - relation_type: prov:hadPrimarySource
    source: vt
  product_file_size: 367519
  product_url: http://purl.obolibrary.org/obo/scdo.owl
- category: OntologyProduct
  description: Sickle Cell Disease Ontology in OBO format
  format: obo
  id: scdo.obo
  name: scdo.obo
  original_source:
  - relation_type: prov:hadPrimarySource
    source: scdo
  - relation_type: prov:hadPrimarySource
    source: apollo_sv
  - relation_type: prov:hadPrimarySource
    source: aro
  - relation_type: prov:hadPrimarySource
    source: chebi
  - relation_type: prov:hadPrimarySource
    source: chmo
  - relation_type: prov:hadPrimarySource
    source: cmo
  - relation_type: prov:hadPrimarySource
    source: doid
  - relation_type: prov:hadPrimarySource
    source: dron
  - relation_type: prov:hadPrimarySource
    source: duo
  - relation_type: prov:hadPrimarySource
    source: envo
  - relation_type: prov:hadPrimarySource
    source: eupath
  - relation_type: prov:hadPrimarySource
    source: exo
  - relation_type: prov:hadPrimarySource
    source: gaz
  - relation_type: prov:hadPrimarySource
    source: gsso
  - relation_type: prov:hadPrimarySource
    source: hp
  - relation_type: prov:hadPrimarySource
    source: hsapdv
  - relation_type: prov:hadPrimarySource
    source: ico
  - relation_type: prov:hadPrimarySource
    source: ido
  - relation_type: prov:hadPrimarySource
    source: idomal
  - relation_type: prov:hadPrimarySource
    source: mp
  - relation_type: prov:hadPrimarySource
    source: nbo
  - relation_type: prov:hadPrimarySource
    source: ncit
  - relation_type: prov:hadPrimarySource
    source: obi
  - relation_type: prov:hadPrimarySource
    source: ogms
  - relation_type: prov:hadPrimarySource
    source: opmi
  - relation_type: prov:hadPrimarySource
    source: pr
  - relation_type: prov:hadPrimarySource
    source: sbo
  - relation_type: prov:hadPrimarySource
    source: stato
  - relation_type: prov:hadPrimarySource
    source: symp
  - relation_type: prov:hadPrimarySource
    source: uo
  - relation_type: prov:hadPrimarySource
    source: vo
  - relation_type: prov:hadPrimarySource
    source: vt
  product_file_size: 324416
  product_url: http://purl.obolibrary.org/obo/scdo.obo
publications: []
repository: https://github.com/rsc-ontology/rsc-cmo
rrid: SCR_003286
semantic_farm_prefixes:
- chmo
synonyms:
- CHMO
---

# Chemical Methods Ontology

The Chemical Methods Ontology (CHMO) describes methods used to collect data in chemical experiments, such as mass spectrometry and electron microscopy; to prepare and separate material for further analysis, such as sample ionisation, chromatography, and electrophoresis; and to synthesise materials, such as epitaxy and continuous vapour deposition. It also describes the instruments used in these experiments, such as mass spectrometers and chromatography columns. It is intended to be complementary to the Ontology for Biomedical Investigations (OBI).

The 2026-10-26 release defines 2,932 CHMO terms, 8 of them obsolete. Releases are published on
[GitHub](https://github.com/rsc-ontology/rsc-cmo/releases) by the Royal Society of Chemistry (RSC) ontologies project, in OWL, OBO and JSON,
each as a main, base and full file.
