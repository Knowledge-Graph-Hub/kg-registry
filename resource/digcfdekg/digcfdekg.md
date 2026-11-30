---
id: digcfdekg
license:
  id: https://creativecommons.org/licenses/by/4.0/
  label: CC BY 4.0
name: CFDE REVEAL Knowledge Graph
description: The CFDE REVEAL Knowledge Graph links genes, gene sets, latent disease-mechanism
  factors, and human traits using data from NIH Common Fund Data Ecosystem (CFDE) programs.
  CFDE datasets are represented as gene sets and linked to human traits with two Bayesian
  methods, PIGEAN (Priors Inferred from GEne ANnotations), which jointly infers trait-relevant
  genes and predictive gene sets, and EAGGL (Enrichment Analysis, Gene Grouping, and
  LLMs), which learns latent factors that model disease mechanisms. Every edge carries
  a probability of association.
activity_status: active
homepage_url: https://cfdeknowledge.org/
collection:
- okn
domains:
- biomedical
- genomics
- systems biology
layout: resource_detail
category: KnowledgeGraph
creation_date: '2026-05-09T00:00:00Z'
last_modified_date: '2026-11-30T00:00:00Z'
contacts:
- category: Individual
  label: Jason Flannick
  contact_details:
  - contact_type: email
    value: flannick@broadinstitute.org
  - contact_type: github
    value: flannick
- category: Individual
  label: Noël Burtt
  contact_details:
  - contact_type: email
    value: burtt@broadinstitute.org
products:
- id: digcfdekg.portal
  name: CFDE REVEAL Portal
  description: CFDE Knowledge Center web application for natural-language exploration
    of mechanistic leads, evidence, and hypothesis-generation workflows backed by
    the CFDE REVEAL graph.
  category: GraphicalInterface
  format: http
  product_url: https://cfdeknowledge.org/r/cfde_reveal
  original_source:
  - source: digcfdekg
    relation_type: prov:hadPrimarySource
- id: digcfdekg.graph
  name: CFDE REVEAL Knowledge Graph
  description: Statistically inferred genomic evidence graph connecting genes, gene
    sets, inferred disease mechanisms, and human phenotypes. Gene sets are derived
    from eleven NIH Common Fund programs (GlyGen, GTEx, IDG, IMPC/KOMP2, LINCS, MoTrPAC,
    Bridge2AI, HuBMAP, Metabolomics Workbench, SenNet, and SPARC) and phenotype-gene
    set relationships are computed with PIGEAN (Priors Inferred from GEne ANnotations).
  category: GraphProduct
  format: http
  product_url: https://cfdeknowledge.org/r/cfde_reveal
  original_source:
  - source: digcfdekg
    relation_type: prov:hadPrimarySource
  - source: glygen
    relation_type: prov:hadPrimarySource
  - source: gtex
    relation_type: prov:hadPrimarySource
  - source: tcrd
    relation_type: prov:hadPrimarySource
  - source: impc
    relation_type: prov:hadPrimarySource
  - source: lincs
    relation_type: prov:hadPrimarySource
  - source: motrpac
    relation_type: prov:hadPrimarySource
  - source: bridge2ai
    relation_type: prov:hadPrimarySource
  - source: mw
    relation_type: prov:hadPrimarySource
  - source: sennet
    relation_type: prov:hadPrimarySource
  - source: sparc
    relation_type: prov:hadPrimarySource
  secondary_source:
  - source: hubmap
    relation_type: prov:wasInfluencedBy
  - source: archs4
    relation_type: prov:wasInfluencedBy
  - source: msigdb
    relation_type: prov:wasInfluencedBy
- id: digcfdekg.sparql
  name: CFDE REVEAL Knowledge Graph SPARQL Endpoint
  description: SPARQL endpoint for the CFDE REVEAL Knowledge Graph, served by the Proto-OKN
    FRINK platform. The endpoint answers requests that carry a query parameter.
  category: ProgrammingInterface
  format: http
  product_url: https://apps.okn.us/digcfdekg/sparql
  original_source:
  - source: digcfdekg
    relation_type: prov:hadPrimarySource
- id: digcfdekg.hdt
  name: CFDE REVEAL Knowledge Graph HDT
  description: The CFDE REVEAL Knowledge Graph as an RDF HDT file, distributed by the
    Proto-OKN FRINK platform (release v0.0.1). The product URL always resolves to the
    latest release.
  category: GraphProduct
  format: hdt
  latest_version: v0.0.1
  product_file_size: 1944941828
  product_url: https://apps.okn.us/kgf/digcfdekg/latest/export/data.hdt
  original_source:
  - source: digcfdekg
    relation_type: prov:hadPrimarySource
- id: digcfdekg.tpf
  name: CFDE REVEAL Knowledge Graph TPF
  description: Triple Pattern Fragments endpoint for the CFDE REVEAL Knowledge Graph.
  category: ProgrammingInterface
  format: http
  product_url: https://apps.okn.us/kgf/digcfdekg/latest/tpf
  original_source:
  - source: digcfdekg
    relation_type: prov:hadPrimarySource
---
CFDE REVEAL Knowledge Graph

## Description

CFDE REVEAL is a Common Fund Data Ecosystem knowledge graph that connects genes,
gene sets, inferred disease mechanisms, and human phenotypes to support
mechanistic interpretation of cross-program biomedical evidence. The graph uses
Bayesian inference workflows described on the OKN registry page, including
PIGEAN for gene-trait evidence and latent-factor modeling of disease
mechanisms, to turn integrated CFDE evidence into queryable associations.

The CFDE Knowledge Center presents REVEAL as a hypothesis-generation workflow
that combines semantic search, statistical genetics, and LLM-assisted reasoning
to connect Common Fund resources with plausible mechanistic leads.

When queried on 2026-11-30, the SPARQL endpoint held about 330.5 million triples,
with roughly 5,900 trait, 54,800 gene, 224,600 gene set, and 44,700 factor nodes.
Trait nodes use ChEBI, MONDO, and Orphanet identifiers. Gene set labels indicate
that, besides the Common Fund programs, the graph includes ARCHS4 co-expression
gene sets and MSigDB collections; these are listed as secondary sources because the
graph's own provenance names only PIGEAN, EAGGL, and source gene-set membership.

The graph data are released under CC BY 4.0, as declared in the FRINK OKN registry.
FRINK also distributes the whole graph as a 1.9 GB HDT file (release v0.0.1).

*This resource was automatically synchronized from the FRINK OKN registry.*
