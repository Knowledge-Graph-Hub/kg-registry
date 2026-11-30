---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: https://echo.epa.gov/
  label: US Environmental Protection Agency
creation_date: '2026-07-01T00:00:00Z'
description: EPA Enforcement and Compliance History Online (ECHO) is a US Environmental
  Protection Agency website that integrates compliance and enforcement records for
  EPA-regulated facilities, including permits, inspections, violations, enforcement
  actions, and penalties under the Clean Air Act, Clean Water Act, Resource Conservation
  and Recovery Act (RCRA), and Safe Drinking Water Act. It combines records from EPA
  national systems (ICIS-NPDES, ICIS-Air, ICIS FE&C, RCRAInfo, SDWIS) with contextual
  data from FRS, TRI, NEI, GHGRP, and others, refreshed weekly, and offers facility
  and case searches, dashboards, bulk data downloads, and REST web services.
  ECHO hosts the PFAS Analytic Tools, which aggregate per- and polyfluoroalkyl substance
  (PFAS) information from multiple EPA programs, including drinking water sampling,
  clean water discharge monitoring, facility registry records, and greenhouse gas
  reporting, into downloadable, filterable datasets. SAWGraph obtains several of its
  federal PFAS datasets through the ECHO PFAS Analytic Tools download interface.
domains:
- environment
- air pollution
- water resources
- public health
- chemistry and biochemistry
homepage_url: https://echo.epa.gov/
id: epa-echo
last_modified_date: '2026-11-30T00:00:00Z'
layout: resource_detail
license:
  id: https://www.usa.gov/government-works
  label: U.S. Government Work (public domain)
name: EPA Enforcement and Compliance History Online (ECHO)
products:
- category: GraphicalInterface
  description: The ECHO landing page providing access to facility compliance and enforcement
    information, data downloads, and analytic tools.
  format: http
  id: epa-echo.landing
  name: EPA ECHO landing page
  original_source:
  - relation_type: prov:hadPrimarySource
    source: epa-echo
  product_url: https://echo.epa.gov/
- category: GraphicalInterface
  description: The ECHO PFAS Analytic Tools, which aggregate PFAS data from multiple
    EPA programs into downloadable, filterable datasets by state and program.
  format: http
  id: epa-echo.pfas-tools
  name: EPA PFAS Analytic Tools
  original_source:
  - relation_type: prov:hadPrimarySource
    source: epa-echo
  - relation_type: prov:hadPrimarySource
    source: epa-ucmr
  - relation_type: prov:hadPrimarySource
    source: epa-sdwis
  - relation_type: prov:hadPrimarySource
    source: water-quality-portal
  - relation_type: prov:hadPrimarySource
    source: epa-tri
  - relation_type: prov:hadPrimarySource
    source: epa-ghg
  - relation_type: prov:hadPrimarySource
    source: epa-icis-npdes
  product_url: https://echo.epa.gov/trends/pfas-tools
- category: ProgrammingInterface
  description: Public GET-only REST services (XML, JSON, JSONP) behind the ECHO facility searches (all media, air, water, hazardous waste, drinking water), the Detailed Facility Report, effluent charts, enforcement case search, and the Water Pollutant Loading Tool.
  format: http
  id: epa-echo.web-services
  is_public: true
  name: ECHO Web Services
  original_source:
  - relation_type: prov:hadPrimarySource
    source: epa-echo
  product_url: https://echo.epa.gov/tools/web-services
- category: GraphicalInterface
  description: ECHO page listing national data set downloads, provided as zipped CSV files refreshed weekly.
  format: http
  id: epa-echo.data-downloads
  name: ECHO Data Downloads
  original_source:
  - relation_type: prov:hadPrimarySource
    source: epa-echo
  product_url: https://echo.epa.gov/tools/data-downloads
- category: Product
  compression: zip
  description: One-row-per-facility summary of compliance, enforcement, and environmental data across EPA programs (ECHO_EXPORTER.csv).
  format: csv
  id: epa-echo.exporter
  name: ECHO Exporter
  original_source:
  - relation_type: prov:hadPrimarySource
    source: epa-echo
  - relation_type: prov:hadPrimarySource
    source: epa-frs
  product_file_size: 448423429
  product_url: https://echo.epa.gov/files/echodownloads/echo_exporter.zip
- category: Product
  compression: zip
  description: Clean Water Act NPDES data from ICIS-NPDES, including facilities, permits, inspections, violations, and enforcement actions.
  format: csv
  id: epa-echo.npdes-download
  name: ICIS-NPDES National Data Set
  original_source:
  - relation_type: prov:hadPrimarySource
    source: epa-echo
  - relation_type: prov:hadPrimarySource
    source: epa-icis-npdes
  product_file_size: 360517695
  product_url: https://echo.epa.gov/files/echodownloads/npdes_downloads.zip
- category: Product
  compression: zip
  description: Clean Air Act stationary source data from ICIS-Air, including facilities, compliance monitoring, stack tests, violations, and enforcement actions.
  format: csv
  id: epa-echo.icis-air-download
  name: ICIS-Air National Data Set
  original_source:
  - relation_type: prov:hadPrimarySource
    source: epa-echo
  - relation_type: prov:hadPrimarySource
    source: epa-icis-air
  product_file_size: 70079145
  product_url: https://echo.epa.gov/files/echodownloads/ICIS-AIR_downloads.zip
- category: Product
  compression: zip
  description: RCRA hazardous waste handler data from RCRAInfo, including facilities, evaluations, violations, and enforcement actions.
  format: csv
  id: epa-echo.rcra-download
  name: RCRAInfo National Data Set
  original_source:
  - relation_type: prov:hadPrimarySource
    source: epa-echo
  - relation_type: prov:hadPrimarySource
    source: epa-rcrainfo
  product_file_size: 118914107
  product_url: https://echo.epa.gov/files/echodownloads/rcra_downloads.zip
- category: Product
  compression: zip
  description: Federal enforcement and compliance (FE&C) civil and criminal case data from ICIS, including case milestones, penalties, and settlements.
  format: csv
  id: epa-echo.case-download
  name: ICIS FE&C Enforcement Case Data Set
  original_source:
  - relation_type: prov:hadPrimarySource
    source: epa-echo
  product_file_size: 81325112
  product_url: https://echo.epa.gov/files/echodownloads/case_downloads.zip
- category: Product
  compression: zip
  description: Safe Drinking Water Act data from SDWIS, including public water systems, violations, enforcement actions, and sampling.
  format: csv
  id: epa-echo.sdwa-download
  name: SDWA National Data Set
  original_source:
  - relation_type: prov:hadPrimarySource
    source: epa-echo
  - relation_type: prov:hadPrimarySource
    source: epa-sdwis
  product_file_size: 558010511
  product_url: https://echo.epa.gov/files/echodownloads/SDWA_latest_downloads.zip
- category: Product
  compression: zip
  description: Facility Registry Service records and program links used by ECHO to tie facilities across EPA systems.
  format: csv
  id: epa-echo.frs-download
  name: FRS National Data Set
  original_source:
  - relation_type: prov:hadPrimarySource
    source: epa-echo
  - relation_type: prov:hadPrimarySource
    source: epa-frs
  product_file_size: 375711220
  product_url: https://echo.epa.gov/files/echodownloads/frs_downloads.zip
- category: Product
  compression: zip
  description: Combined facility air emissions reported to the National Emissions Inventory, the Greenhouse Gas Reporting Program, the Toxics Release Inventory, and the Clean Air Markets Program.
  format: csv
  id: epa-echo.air-emissions-download
  name: Combined Air Emissions Data Set
  original_source:
  - relation_type: prov:hadPrimarySource
    source: epa-echo
  - relation_type: prov:hadPrimarySource
    source: epa-nei
  - relation_type: prov:hadPrimarySource
    source: epa-ghg
  - relation_type: prov:hadPrimarySource
    source: epa-tri
  product_file_size: 196937624
  product_url: https://echo.epa.gov/files/echodownloads/POLL_RPT_COMBINED_EMISSIONS.zip
- category: GraphicalInterface
  description: ECHO tool for calculating and comparing pollutant loadings from facilities that discharge to surface waters, based on ICIS-NPDES discharge monitoring report data.
  format: http
  id: epa-echo.loading-tool
  name: Water Pollutant Loading Tool
  original_source:
  - relation_type: prov:hadPrimarySource
    source: epa-echo
  - relation_type: prov:hadPrimarySource
    source: epa-icis-npdes
  product_url: https://echo.epa.gov/trends/loading-tool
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
---
## Description

EPA Enforcement and Compliance History Online (ECHO) is a US Environmental
Protection Agency web resource for facility compliance and enforcement
information and integrated environmental data downloads. Its PFAS Analytic
Tools consolidate per- and polyfluoroalkyl substance data drawn from several
EPA programs into downloadable, filterable datasets.

ECHO draws on EPA national program systems, chiefly ICIS-NPDES (Clean Water Act
permits and discharge monitoring), ICIS-Air (Clean Air Act stationary sources),
ICIS FE&C (federal enforcement cases), RCRAInfo (hazardous waste), and SDWIS
(drinking water), and links them through the Facility Registry Service (FRS). It
adds context from the Toxics Release Inventory, the National Emissions Inventory,
the Greenhouse Gas Reporting Program, and other sources. National data sets are
offered as weekly-refreshed zipped CSV downloads, and the same data sit behind
ECHO's public REST web services.

The PFAS Analytic Tools draw on UCMR drinking water sampling, the Water Quality
Portal, TRI, GHGRP, Clean Water Act discharge monitoring, RCRA e-Manifest,
Superfund, TSCA Chemical Data Reporting, and National Response Center spill
reports.

SAWGraph obtains several of its federal PFAS occurrence and release datasets
(such as drinking water sampling and greenhouse gas reporting) through the ECHO
PFAS Analytic Tools download interface.