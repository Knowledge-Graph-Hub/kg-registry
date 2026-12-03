---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: https://www.epa.gov/toxics-release-inventory-tri-program
  label: US Environmental Protection Agency
creation_date: '2026-11-30T00:00:00Z'
description: The Toxics Release Inventory (TRI) is a US Environmental Protection Agency
  program, established under section 313 of the Emergency Planning and Community Right-to-Know
  Act (EPCRA) and the Pollution Prevention Act, that tracks how covered US industrial
  and federal facilities release and manage listed toxic chemicals each year, including
  releases to air, water, and land, and recycling, energy recovery, and treatment.
  Annual data are available from 1987 to the present.
domains:
- environment
- environmental exposure
- toxicology
- chemistry and biochemistry
- public health
homepage_url: https://www.epa.gov/toxics-release-inventory-tri-program
id: epa-tri
last_modified_date: '2026-11-30T00:00:00Z'
layout: resource_detail
license:
  id: https://www.usa.gov/government-works
  label: U.S. Government Work (public domain)
name: EPA Toxics Release Inventory (TRI)
products:
- category: GraphicalInterface
  description: EPA page offering TRI Basic Data Files for calendar years 1987 to the
    present, by year and by state.
  format: http
  id: epa-tri.basic-data-files
  name: TRI Basic Data Files
  original_source:
  - relation_type: prov:hadPrimarySource
    source: epa-tri
  product_url: https://www.epa.gov/toxics-release-inventory-tri-program/tri-basic-data-files-calendar-years-1987-present
- category: Product
  description: CSV file of TRI Basic Data for reporting year 2024 for the whole US,
    with one row per facility and chemical, including facility location, FRS identifier,
    and quantities released and managed.
  format: csv
  id: epa-tri.basic-data-2024
  name: TRI Basic Data File, 2024, US
  original_source:
  - relation_type: prov:hadPrimarySource
    source: epa-tri
  product_url: https://data.epa.gov/efservice/downloads/tri/mv_tri_basic_download/2024_US/csv
  warnings:
  - 'File was not able to be retrieved when checked on 2026-11-30: HTTP 500 error
    when accessing file'
  - 'File was not able to be retrieved when checked on 2026-12-03: HTTP 500 error
    when accessing file'
- category: GraphicalInterface
  description: Envirofacts web tool for generating TRI release reports by chemical,
    facility, geography, and industry.
  format: http
  id: epa-tri.explorer
  name: TRI Explorer
  original_source:
  - relation_type: prov:hadPrimarySource
    source: epa-tri
  product_url: https://enviro.epa.gov/envirofacts/tri/explorer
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
- category: Product
  compression: zip
  description: Combined facility air emissions reported to the National Emissions
    Inventory, the Greenhouse Gas Reporting Program, the Toxics Release Inventory,
    and the Clean Air Markets Program.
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
---
# EPA Toxics Release Inventory (TRI)

Facilities in covered industries that manufacture, process, or otherwise use
listed toxic chemicals above threshold amounts report to TRI every year. The data
are released as Basic Data Files by year and state, and through the TRI Explorer
and other Envirofacts tools. EPA ECHO uses TRI data for facility context and
combined air emissions, and its PFAS Analytic Tools draw on TRI PFAS reporting.

SciCrunch has a "Toxics Release Inventory" record (SCR_008245), but it points to
the retired NLM TOXNET copy of TRI, so it is not recorded here as this resource's
RRID.