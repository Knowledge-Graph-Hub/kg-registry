---
reference_id: DOI:10.1093/database/baag075
title: "RDKG: an ontology-based rare disease knowledge graph for federated querying and AI-assisted discovery"
authors:
- Jinlian Wang
- Xin Li
- Liwei Wang
- Hui Li
- Hongfang Liu
journal: Database
year: '2026'
doi: 10.1093/database/baag075
content_type: abstract_only
---

# RDKG: an ontology-based rare disease knowledge graph for federated querying and AI-assisted discovery
**Authors:** Jinlian Wang, Xin Li, Liwei Wang, Hui Li, Hongfang Liu
**Journal:** Database (2026)
**DOI:** [10.1093/database/baag075](https://doi.org/10.1093/database/baag075)

## Content

Abstract
Rare disease knowledge is dispersed across heterogeneous biomedical resources, limiting integrated analysis and cross-resource knowledge discovery. We present RDKG (Rare Disease Knowledge Graph), an ontology-based, Biolink Model-compliant knowledge graph that integrates six authoritative biomedical resources into a unified, interoperable framework supporting semantic integration, federated querying, and AI-assisted knowledge discovery. RDKG comprises 72 368 entities representing diseases, phenotypes, genes, variants, and drugs connected by 834 260 semantically typed relationships spanning 15 Biolink predicate categories. An automated integration pipeline performs identifier normalization, ontology alignment, structural integration, and quality control to generate a consistent graph representation from heterogeneous data sources. The resulting knowledge graph is deployed in Neo4j and is accessible through a RESTful API, a Model Context Protocol (MCP) server that enables graph-grounded natural language querying by large language model (LLM) agents, and RDF/HDT exports registered with the NSF Prototype Open Knowledge Network (Proto-OKN) FRINK platform for federated SPARQL access. We demonstrate the utility of RDKG through three representative applications. These applications demonstrate phenotype-based disease prioritization evaluated on simulated patients, recovery of clinically established therapies through phenotypic similarity, and graph-grounded exploration by LLM agents using the MCP interface. RDKG provides an interoperable platform for integrating rare disease knowledge across heterogeneous biomedical resources while supporting semantic querying, federated knowledge access, and AI-assisted exploration. By combining ontology-guided data integration with standards-based interoperability and LLM-ready interfaces, RDKG facilitates rare disease research, translational discovery, and the development of next-generation biomedical AI applications. The complete resource, including data, source code, Docker deployment, and documentation, is freely available at https://github.com/OHNLP/RDKG