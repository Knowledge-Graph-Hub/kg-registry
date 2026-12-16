---
activity_status: active
category: KnowledgeGraph
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: https://github.com/everycure-org/matrix/issues
  label: Every Cure
creation_date: '2026-12-16T00:00:00Z'
description: The Every Cure Knowledge Graph is a biomedical knowledge graph for drug repurposing.
  It merges, simplifies, and filters the ROBOKOP and RTX-KG2 graphs, and is the input
  to the MATRIX pipeline, which scores how likely each drug is to treat each disease.
  Every Cure publishes the graph together with curated drug, disease, and indication
  lists and the resulting scores.
domains:
- biomedical
- drug discovery
- drug repositioning
- pharmacology
homepage_url: https://docs.dev.everycure.org/releases/public_data_releases/
id: everycure-kg
last_modified_date: '2026-12-16T00:00:00Z'
layout: resource_detail
license:
  id: https://huggingface.co/datasets/everycure/kg-nodes/blob/main/LICENSE.md
  label: CC BY 4.0 for the integration (upstream source licenses still apply)
name: Every Cure Knowledge Graph
products:
- category: GraphProduct
  description: Node table of the Every Cure Knowledge Graph, with names, categories,
    descriptions, equivalent identifiers, and the upstream graph each node came from.
  format: parquet
  id: everycure-kg.nodes
  latest_version: v0.15.0 + ARPA 5.5 proteomics edges
  license:
    id: https://huggingface.co/datasets/everycure/kg-nodes/blob/main/LICENSE.md
    label: CC BY 4.0 for the integration (upstream source licenses still apply)
  name: Every Cure KG Nodes
  node_count: 9229096
  original_source:
  - relation_type: prov:hadPrimarySource
    source: everycure-kg
  product_file_size: 806578009
  product_url: https://huggingface.co/datasets/everycure/kg-nodes
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: robokop
  - relation_type: prov:wasDerivedFrom
    source: rtx-kg2
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
- category: GraphProduct
  description: Edge table of the Every Cure Knowledge Graph, to be used with the
    matching node table.
  edge_count: 77170363
  format: parquet
  id: everycure-kg.edges
  latest_version: v0.15.0 + ARPA 5.5 proteomics edges
  license:
    id: https://huggingface.co/datasets/everycure/kg-nodes/blob/main/LICENSE.md
    label: CC BY 4.0 for the integration (upstream source licenses still apply)
  name: Every Cure KG Edges
  original_source:
  - relation_type: prov:hadPrimarySource
    source: everycure-kg
  product_file_size: 2001244680
  product_url: https://huggingface.co/datasets/everycure/kg-edges
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: robokop
  - relation_type: prov:wasDerivedFrom
    source: rtx-kg2
  - relation_type: prov:wasInfluencedBy
    source: node-normalizer
- category: Product
  description: Manually curated list of 1,935 drugs used for repurposing predictions,
    with approval status, drug class flags, therapeutic area, ATC classification, and
    DrugBank identifiers.
  format: parquet
  id: everycure-kg.drug-list
  license:
    id: https://creativecommons.org/licenses/by/4.0/
    label: CC BY 4.0
  name: Every Cure Drug List
  original_source:
  - relation_type: prov:hadPrimarySource
    source: everycure-kg
  product_file_size: 245953
  product_url: https://huggingface.co/datasets/everycure/drug-list
  secondary_source:
  - relation_type: prov:used
    source: drugbank
  - relation_type: prov:used
    source: atc
- category: Product
  description: List of 23,224 diseases used for repurposing predictions, built from the
    Mondo Disease Ontology and annotated with disease groupings and medical specialties.
  format: parquet
  id: everycure-kg.disease-list
  license:
    id: https://creativecommons.org/licenses/by/4.0/
    label: CC BY 4.0
  name: Every Cure Disease List
  original_source:
  - relation_type: prov:hadPrimarySource
    source: everycure-kg
  product_file_size: 6201198
  product_url: https://huggingface.co/datasets/everycure/disease-list
  secondary_source:
  - relation_type: prov:wasDerivedFrom
    source: mondo
- category: Product
  description: Manually curated list of 2,780 on-label and off-label drug-disease
    indications. It covers interventional treatments and leaves out preventative use and
    symptomatic relief.
  format: parquet
  id: everycure-kg.indications-list
  license:
    id: https://creativecommons.org/licenses/by/4.0/
    label: CC BY 4.0
  name: Every Cure Indications List
  original_source:
  - relation_type: prov:hadPrimarySource
    source: everycure-kg
  product_file_size: 105673
  product_url: https://huggingface.co/datasets/everycure/indications-list
  secondary_source:
  - relation_type: prov:used
    source: mondo
  - relation_type: prov:used
    source: drugbank
- category: Product
  description: Predicted treatment scores for 39,508,102 drug-disease pairs, produced by
    the MATRIX pipeline trained on the Every Cure Knowledge Graph.
  format: parquet
  id: everycure-kg.matrix-scores
  latest_version: v0.15.0 + ARPA 5.5 proteomics edges
  name: MATRIX Drug Repurposing Scores
  original_source:
  - relation_type: prov:hadPrimarySource
    source: everycure-kg
  product_file_size: 3654456039
  product_url: https://huggingface.co/datasets/everycure/matrix-scores
  secondary_source:
  - relation_type: prov:used
    source: mondo
  warnings:
  - Every Cure marks these scores as research use only and not medical advice. The
    dataset card does not state a license.
- category: ProcessProduct
  description: Source code of the MATRIX pipeline, which integrates the knowledge graph
    and trains the drug repurposing models.
  format: python
  id: everycure-kg.code
  license:
    id: https://www.apache.org/licenses/LICENSE-2.0
    label: Apache 2.0
  name: MATRIX Pipeline Code
  original_source:
  - relation_type: prov:hadPrimarySource
    source: everycure-kg
  product_url: https://github.com/everycure-org/matrix
- category: DocumentationProduct
  description: Documentation of the public data releases, including source attribution
    and the licenses of the knowledge sources.
  format: http
  id: everycure-kg.docs
  name: MATRIX Public Data Release Documentation
  original_source:
  - relation_type: prov:hadPrimarySource
    source: everycure-kg
  product_url: https://docs.dev.everycure.org/releases/public_data_releases/
repository: https://github.com/everycure-org/matrix
synonyms:
- EC KG
- Every Cure Integrated Knowledge Graph
- MATRIX knowledge graph
version: v0.15.0 + ARPA 5.5 proteomics edges
---
# Every Cure Knowledge Graph

## Overview

Every Cure is a nonprofit organization that looks for new uses for existing drugs. Its MATRIX project scores every drug against every disease, and the Every Cure Knowledge Graph (EC KG) is the graph those scores are trained on.

The graph is an integrated, simplified, and filtered merge of two others:

- [ROBOKOP](../robokop/robokop.html)
- [RTX-KG2](../rtx-kg2/rtx-kg2.html)

The current public version is v0.15.0 with an added set of 151 gene-disease edges that were extracted from proteomics literature. It has 9,229,096 nodes and 77,170,363 edges.

## Related Datasets

Every Cure publishes these alongside the graph:

- **Drug list:** 1,935 manually curated drugs
- **Disease list:** 23,224 diseases from the Mondo Disease Ontology
- **Indications list:** 2,780 manually curated on-label and off-label indications
- **MATRIX scores:** predicted treatment scores for about 39.5 million drug-disease pairs

The indications list is separate from [MeDI](../medi/medi.html), an earlier Every Cure list that was extracted from drug labels with large language models.

## Access

All of the datasets are Parquet files on [Hugging Face](https://huggingface.co/everycure). Earlier versions are available there as tags.

## Terms of Use

CC BY 4.0 covers the integration, curation, and added metadata. It does not replace the licenses of the sources, some of which have non-commercial, share-alike, or no-derivatives terms. Every Cure lists the licenses of the [first-level](https://docs.dev.everycure.org/releases/knowledge_sources/) and [primary](https://docs.dev.everycure.org/releases/primary_knowledge_sources/) knowledge sources.

The MATRIX scores are for research use only and are not medical advice.
