---
activity_status: active
category: KnowledgeGraph
contacts:
- category: Individual
  contact_details:
  - contact_type: email
    value: jano@geog.ucsb.edu
  label: Krzysztof Janowicz
  orcid: 0000-0003-4727-3564
- category: Organization
  contact_details:
  - contact_type: url
    value: https://knowwheregraph.org/
  id: ucsb-geography
  label: University of California, Santa Barbara - Department of Geography
creation_date: '2025-12-17T00:00:00Z'
description: KnowWhereGraph is a large-scale geospatial and environmental knowledge
  graph containing over 29 billion RDF triples. It fuses knowledge graph technology
  with geo-enrichment capabilities to provide location-centric answers about environmental
  and human systems globally. The graph integrates 30+ data layers spanning natural
  hazards, climate, soil properties, demographics, health, agriculture, and more.
domains:
- environment
- public health
- geographic information systems
funding:
- National Science Foundation (NSF) - Convergence Accelerated Program (OIA-2033521)
homepage_url: https://knowwheregraph.org/
id: knowwheregraph
infores_id: knowwheregraph
last_modified_date: '2026-12-21T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/licenses/by/4.0/
  label: CC BY 4.0
name: KnowWhereGraph
products:
- category: GraphProduct
  description: KnowWhereGraph knowledge graph with 29+ billion RDF triples integrating
    30+ environmental and geospatial data layers accessible through SPARQL endpoint
  edge_count: 29000000000
  format: rdfxml
  id: knowwheregraph.graph
  name: KnowWhereGraph RDF Knowledge Graph
  node_count: 5000000000
  original_source:
  - relation_type: prov:hadPrimarySource
    source: knowwheregraph
  - relation_type: prov:wasDerivedFrom
    source: wikidata
  - relation_type: prov:hadPrimarySource
    source: bluesky
  - relation_type: prov:hadPrimarySource
    source: cdc-places
  - relation_type: prov:hadPrimarySource
    source: cdc-svi
  - relation_type: prov:hadPrimarySource
    source: cropland-data-layer
  - relation_type: prov:hadPrimarySource
    source: epa-aqs
  - relation_type: prov:hadPrimarySource
    source: gadm
  - relation_type: prov:hadPrimarySource
    source: gnis
  - relation_type: prov:hadPrimarySource
    source: hifld
  - relation_type: prov:hadPrimarySource
    source: mtbs
  - relation_type: prov:hadPrimarySource
    source: nhpn
  - relation_type: prov:hadPrimarySource
    source: nifc
  - relation_type: prov:hadPrimarySource
    source: noaa-hms
  - relation_type: prov:hadPrimarySource
    source: noaa-ncei
  - relation_type: prov:hadPrimarySource
    source: openfema
  - relation_type: prov:hadPrimarySource
    source: reliefweb
  - relation_type: prov:hadPrimarySource
    source: ssurgo
  - relation_type: prov:hadPrimarySource
    source: us-census
  - relation_type: prov:hadPrimarySource
    source: usdm
  - relation_type: prov:hadPrimarySource
    source: usgs-comcat
  product_url: https://knowwheregraph.org/
- category: ProgrammingInterface
  description: SPARQL endpoint with GeoSPARQL support for querying KnowWhereGraph
    data and performing geospatial queries, served via the FRINK (Proto-OKN) platform
  format: http
  id: knowwheregraph.sparql
  is_public: true
  name: KnowWhereGraph SPARQL Endpoint
  original_source:
  - relation_type: prov:hadPrimarySource
    source: knowwheregraph
  product_url: https://apps.okn.us/spatialkg/sparql
- category: GraphicalInterface
  description: Faceted search interface providing table and map-based views for browsing
    and discovering KnowWhereGraph data with automatic SPARQL query generation
  format: http
  id: knowwheregraph.explorer
  is_public: true
  name: KnowWhereGraph Knowledge Explorer
  original_source:
  - relation_type: prov:hadPrimarySource
    source: knowwheregraph
  product_url: https://stko-kwg.geog.ucsb.edu/#/
- category: DocumentationProduct
  description: Comprehensive ontology documentation and reference for the KnowWhereGraph
    ontology with 150 classes, 70 object properties, and 75 data properties
  format: http
  id: knowwheregraph.ontology
  is_public: true
  name: KnowWhereGraph Ontology Documentation
  original_source:
  - relation_type: prov:hadPrimarySource
    source: knowwheregraph
  product_url: https://stko-kwg.geog.ucsb.edu/lod/ontology
- category: GraphProduct
  description: The SAWGraph PFAS knowledge graph, integrating PFAS observations and
    releases with the samples, geospatial features, environmental media, and chemical
    substances they describe. The RDF (Turtle) graph is constructed from federal and
    state PFAS datasets and geospatial reference data, and is served through the SAWGraph
    SPARQL and Triple Pattern Fragments endpoints.
  format: ttl
  id: sawgraph.graph
  name: SAWGraph PFAS Knowledge Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: sawgraph
  - relation_type: prov:hadPrimarySource
    source: epa-sdwis
  - relation_type: prov:hadPrimarySource
    source: epa-ucmr
  - relation_type: prov:hadPrimarySource
    source: water-quality-portal
  - relation_type: prov:hadPrimarySource
    source: epa-ghg
  - relation_type: prov:hadPrimarySource
    source: epa-frs
  - relation_type: prov:hadPrimarySource
    source: maine-egad
  product_url: https://github.com/SAWGraph/pfas-kg
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: epa-echo
  - relation_type: prov:wasInfluencedBy
    source: usgs-nhd
  - relation_type: prov:wasInfluencedBy
    source: us-census
  - relation_type: prov:wasInfluencedBy
    source: knowwheregraph
  - relation_type: prov:wasInfluencedBy
    source: ssurgo
  - relation_type: prov:wasInfluencedBy
    source: cropland-data-layer
- category: GraphProduct
  description: The SAWGraph Spatial KG as an RDF (Turtle) graph. It contains all Level
    13 grid cells from the S2 grid together with administrative regions of levels
    1 to 3 (states, counties, and county subdivisions) and the spatial relationships
    between them for the 48 contiguous U.S. states. S2 grid cells and state/county
    geometries are taken from KnowWhereGraph, and county subdivisions are sourced
    from the US Census Bureau. The graph is served through the SAWGraph Spatial KG
    SPARQL and Triple Pattern Fragments endpoints.
  format: ttl
  id: spatialkg.graph
  name: SAWGraph Spatial KG Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: spatialkg
  - relation_type: prov:wasDerivedFrom
    source: sawgraph
  product_url: https://github.com/SAWGraph/geospatial-kg
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: knowwheregraph
  - relation_type: prov:wasInfluencedBy
    source: us-census
- category: GraphProduct
  description: KnowWhereGraph Environment, as an HDT file from the Proto-OKN FRINK
    platform. The product URL always resolves to the latest release.
  format: hdt
  id: kwg-environment.graph
  name: KnowWhereGraph Environment (HDT)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: kwg-environment
  - relation_type: prov:wasDerivedFrom
    source: knowwheregraph
  - relation_type: prov:hadPrimarySource
    source: ssurgo
  - relation_type: prov:hadPrimarySource
    source: cropland-data-layer
  - relation_type: prov:hadPrimarySource
    source: epa-aqs
  - relation_type: prov:hadPrimarySource
    source: noaa-ncei
  product_file_size: 219849505490
  product_url: https://apps.okn.us/kgf/kwg-environment/latest/export/data.hdt
- category: GraphProduct
  description: KnowWhereGraph Hazards, as an HDT file from the Proto-OKN FRINK platform.
    The product URL always resolves to the latest release.
  format: hdt
  id: kwg-hazards.graph
  name: KnowWhereGraph Hazards (HDT)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: kwg-hazards
  - relation_type: prov:wasDerivedFrom
    source: knowwheregraph
  - relation_type: prov:hadPrimarySource
    source: openfema
  - relation_type: prov:hadPrimarySource
    source: reliefweb
  product_file_size: 12091085892
  product_url: https://apps.okn.us/kgf/kwg-hazards/latest/export/data.hdt
- category: GraphProduct
  description: KnowWhereGraph Places, as an HDT file from the Proto-OKN FRINK platform.
    The product URL always resolves to the latest release.
  format: hdt
  id: kwg-places.graph
  name: KnowWhereGraph Places (HDT)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: kwg-places
  - relation_type: prov:wasDerivedFrom
    source: knowwheregraph
  - relation_type: prov:hadPrimarySource
    source: gadm
  - relation_type: prov:hadPrimarySource
    source: us-census
  - relation_type: prov:hadPrimarySource
    source: gnis
  - relation_type: prov:hadPrimarySource
    source: nhpn
  product_file_size: 14090410461
  product_url: https://apps.okn.us/kgf/kwg-places/latest/export/data.hdt
- category: GraphProduct
  description: KnowWhereGraph Society, as an HDT file from the Proto-OKN FRINK platform.
    The product URL always resolves to the latest release.
  format: hdt
  id: kwg-society.graph
  name: KnowWhereGraph Society (HDT)
  original_source:
  - relation_type: prov:hadPrimarySource
    source: kwg-society
  - relation_type: prov:wasDerivedFrom
    source: knowwheregraph
  - relation_type: prov:hadPrimarySource
    source: us-census
  - relation_type: prov:hadPrimarySource
    source: cdc-places
  - relation_type: prov:hadPrimarySource
    source: hifld
  product_file_size: 228897419
  product_url: https://apps.okn.us/kgf/kwg-society/latest/export/data.hdt
publications:
- authors:
  - Zhu R
  - Shimizu C
  - Janowicz K
  - Hitzler P
  doi: 10.48550/arXiv.2502.13874
  id: doi:10.48550/arXiv.2502.13874
  journal: arXiv
  preferred: true
  title: 'The KnowWhereGraph: A Large-Scale Geo-Knowledge Graph for Interdisciplinary
    Knowledge Discovery and Geo-Enrichment'
  year: '2025'
- authors:
  - Cogan Shimizu
  - Shirly Stephen
  - Adrita Barua
  - Ling Cai
  - Antrea Christou
  - Kitty Currier
  - Abhilekha Dalal
  - Colby K. Fisher
  - Pascal Hitzler
  - Krzysztof Janowicz
  - Wenwen Li
  - Zilong Liu
  - Mohammad Saeid Mahdavinejad
  - Gengchen Mai
  - Dean Rehberger
  - Mark Schildhauer
  - Meilin Shi
  - Sanaz Saki Norouzi
  - Yuanyuan Tian
  - Sizhe Wang
  - Zhangyu Wang
  - Joseph Zalewski
  - Lu Zhou
  - Rui Zhu
  doi: 10.1016/j.websem.2024.100842
  id: doi:10.1016/j.websem.2024.100842
  journal: Journal of Web Semantics
  title: The KnowWhereGraph ontology
  year: '2025'
- authors:
  - Janowicz K
  - Hitzler P
  - Li W
  - Rehberger D
  - Schildhauer M
  doi: 10.1002/aaai.12043
  id: doi:10.1002/aaai.12043
  journal: AI Magazine
  title: 'Know, Know Where, KnowWhereGraph: A Densely Connected, Cross-Domain Knowledge
    Graph and Geo-Enrichment Service Stack for Applications in Environmental Intelligence'
  year: '2022'
repository: https://github.com/KnowWhereGraph
usages:
- description: Humanitarian aid coordination and supply chain management during crises
  id: knowwheregraph.use.humanitarian
  label: Humanitarian Response
- description: Food supply chain sustainability, agriculture sustainability assessment
  id: knowwheregraph.use.supply_chain
  label: Supply Chain Management
- description: Disaster response, emergency management, natural hazard assessment
  id: knowwheregraph.use.emergency
  label: Emergency Management
- description: Farm credit assessment, land valuation, agricultural potential evaluation
  id: knowwheregraph.use.agriculture
  label: Agricultural Finance
---
# KnowWhereGraph

## Overview

KnowWhereGraph is the first large-scale geospatial and environmental knowledge graph, combining knowledge graph technology with geo-enrichment capabilities to answer fundamental geographic questions: "What is here?", "What happened here before?", and "How does this region compare to...?" for any location on Earth within seconds.

The graph contains over 29 billion RDF triples representing densely-integrated statements across diverse environmental and human systems domains. It integrates 30+ data layers spanning natural hazards, climate variables, soil properties, demographics, health indicators, agriculture, and more, creating a comprehensive framework for environmental intelligence and geospatial knowledge discovery.

## Data Content and Scale

### Graph Statistics

- **Total Triples**: 29+ billion RDF statements
- **Node Count**: Estimated 5+ billion entities
- **Data Layers Integrated**: 30+ diverse datasets
- **Spatial Coverage**: Global - designed for any location on Earth

### Domains and Topics

KnowWhereGraph covers a comprehensive range of environmental and human systems:

**Environmental and Climate:**
- Natural hazards: hurricanes, wildfires, earthquakes, debris flows, severe weather
- Climate variables: air temperature, precipitation, climate divisions, seasonal patterns
- Soil properties: soil types, soil characteristics, pedogenic processes
- Land cover: crop types, land use classifications
- Water systems: hydrological features, water availability

**Human and Social Systems:**
- Demographics: population statistics, population density, population change
- Human health: health indicators, disease data, health outcomes
- Transportation: transportation networks, infrastructure data
- Food systems: agricultural production, food security, food supply chains
- Expert networks: domain expertise, research networks

**Geographic and Spatial:**
- Place and region identifiers: gazetteers, boundaries
- Hierarchical spatial representations: S2 Discrete Global Grid cells
- Multiple geographic conceptualizations: ZIP codes, climate divisions, administrative boundaries
- Geopolitical boundaries: administrative regions, political entities

## Data Access and Formats

### Query Interfaces

**SPARQL Endpoint**
- Direct SPARQL and GeoSPARQL query support
- Location: https://apps.okn.us/spatialkg/sparql (served via the FRINK / Proto-OKN platform)
- Enables complex geospatial queries across all data layers
- Supports spatial reasoning and analysis

**Knowledge Explorer**
- Web-based faceted search interface
- Features:
  - Faceted filtering by multiple data characteristics
  - Table view and map view panels for results
  - Automatic SPARQL query generation from user input
  - Hyperlinked result navigation for graph dereferencing
- Location: https://www.knowwheregraph.org/tools/knowledge-explorer/

### GIS Integration

**ArcGIS Integration**
- Native ArcGIS Pro plugin for graph queries
- Automatic geodatabase creation from query results
- Seamless integration with GIS workflows

**QGIS Integration**
- Open-source GIS plugin for graph querying
- Geo-enrichment capabilities within QGIS
- Support for adding multidisciplinary geospatial data

### Data Format

- **Primary Format**: RDF (Resource Description Framework)
- **Standards**: OWL (Web Ontology Language), GeoSPARQL, SHACL
- **Ontologies**: Custom KnowWhereGraph Ontology, SOSA, OWL-Time, GeoSPARQL
- **Spatial Representation**: S2 Hierarchical Discrete Global Grid (DGG)
- **Backend**: GraphDB semantic repository

## Technical Architecture

### Ontology

The KnowWhereGraph Ontology (KWGO) provides the semantic foundation:
- **150 entity classes** for representing concepts
- **70 object properties** for relationships
- **75 data properties** for attributes
- Modular design for extensibility
- Alignment with standard semantic web vocabularies

### Design Principles

- **Geo-enrichment**: Specialized capabilities for linking disparate geospatial datasets
- **Cross-domain integration**: Semantic linking across diverse data silos
- **Densely connected**: Highly interconnected through inferred relationships
- **Spatially explicit**: All data elements have spatial grounding
- **Semantically lifted**: Includes novel strategies for lifting imagery data into semantic form

## Key Features

### Geo-Enrichment Pioneer

KnowWhereGraph is pioneering geo-enrichment capabilities directly integrated into knowledge graphs and GIS environments, enabling:
- Automatic data enrichment based on spatial relationships
- Cross-domain insights for any geographic location
- Multidisciplinary data synthesis at scale

### Multi-Interface Access

Multiple complementary interfaces for different use cases:
- Programmatic access for developers (SPARQL, GeoSPARQL)
- GIS-native tools for domain specialists (ArcGIS, QGIS)
- Faceted search for knowledge discovery (Knowledge Explorer)
- API-based access for application integration

### Densely Connected Graph

Highly interconnected relationships enable:
- Complex multi-hop queries across domains
- Inference of new knowledge through semantic relationships
- Comparative analysis across regions and time periods

### Semantically Lifted Imagery

Novel approaches to include:
- Remotely sensed imagery integrated as knowledge graph entities
- Drone imagery semantically linked to ground-truth data
- AI-based methods for automated imagery analysis and integration

## Use Cases and Applications

### Supply Chain Management

- Food supply chain sustainability and traceability
- Wildfires impact assessment on agricultural production
- Commodity market and supply chain analysis
- Food security assessment and forecasting

### Humanitarian Response

- Emergency response coordination and resource allocation
- Expert-need matching during crises
- Humanitarian aid supply chain management
- Crisis situation awareness and rapid assessment

### Disaster Management

- Natural hazard monitoring and forecasting
- Emergency management planning and response
- Risk assessment for communities and critical infrastructure
- Multi-hazard analysis and planning

### Agricultural Applications

- Crop planning and optimization
- Soil analysis and land suitability assessment
- Farm credit assessment and land valuation
- Agricultural sustainability evaluation
- Food system resilience analysis

### Environmental Policy

- Agricultural sustainability metrics and assessment
- Soil conservation practice evaluation
- Farm labor impact assessment
- Environmental regulation development and enforcement
- Climate adaptation planning

## Organizational Structure

### Lead Organization
- **University of California, Santa Barbara** - Center for Spatial Studies, Department of Geography

### Partner Institutions
- Kansas State University (agricultural data expertise)
- Michigan State University (soil and agricultural systems)
- Arizona State University (supply chain and optimization)
- University of Southern California (environmental systems)
- University of Bristol (knowledge graph and semantic web)

### Industry and Government Partners
- **Esri** - Geographic Information Systems technology
- **Oliver Wyman** - Commodity markets and supply chain expertise
- **Hydronos Labs** - Weather, climate, and agriculture information
- **U.S. Geological Survey (USGS)** - Geospatial data expertise
- **Natural Resources Conservation Service (NRCS)** - Agricultural and environmental data
- **Direct Relief** - Humanitarian aid operational experience

## Funding and Support

- **Funder**: National Science Foundation (NSF)
- **Program**: Convergence Accelerated Program
- **Grant**: OIA-2033521
- **Duration**: Multi-year support for infrastructure and research

## Citation and Usage

KnowWhereGraph data and services are freely available under the Creative Commons Attribution 4.0 (CC BY 4.0) license. Users are encouraged to cite appropriate KnowWhereGraph publications when using data or services in research and applications.

The knowledge graph is maintained and operated by the Center for Spatial Studies at University of California, Santa Barbara in collaboration with partner institutions and supported by the National Science Foundation.

## Automated Evaluation

- View the automated evaluation: [knowwheregraph automated evaluation](knowwheregraph_eval_automated.html)