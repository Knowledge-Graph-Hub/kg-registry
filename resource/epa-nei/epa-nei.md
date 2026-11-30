---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: https://www.epa.gov/air-emissions-inventories/national-emissions-inventory-nei
  label: US Environmental Protection Agency
creation_date: '2026-11-30T00:00:00Z'
description: The National Emissions Inventory (NEI) is the US Environmental Protection Agency's
  comprehensive estimate of air emissions of criteria pollutants, criteria precursors,
  and hazardous air pollutants from point, nonpoint, onroad, nonroad, and event sources.
  It is released every three years and is built in EPA's Emissions Inventory System
  (EIS) from state, local, and tribal submissions supplemented by EPA data.
domains:
- environment
- air pollution
homepage_url: https://www.epa.gov/air-emissions-inventories/national-emissions-inventory-nei
id: epa-nei
last_modified_date: '2026-11-30T00:00:00Z'
layout: resource_detail
license:
  id: https://www.usa.gov/government-works
  label: U.S. Government Work (public domain)
name: EPA National Emissions Inventory (NEI)
products:
- category: GraphicalInterface
  description: EPA page describing the National Emissions Inventory and linking to each release.
  format: http
  id: epa-nei.landing
  name: EPA NEI landing page
  original_source:
  - relation_type: prov:hadPrimarySource
    source: epa-nei
  product_url: https://www.epa.gov/air-emissions-inventories/national-emissions-inventory-nei
- category: GraphicalInterface
  description: EPA page for the 2023 National Emissions Inventory release, with documentation and data
    downloads.
  format: http
  id: epa-nei.2023-data
  name: 2023 NEI data
  original_source:
  - relation_type: prov:hadPrimarySource
    source: epa-nei
  product_url: https://www.epa.gov/air-emissions-inventories/2023-national-emissions-inventory-nei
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
# EPA National Emissions Inventory (NEI)

The NEI is compiled every three years from emissions estimates submitted by
state, local, and tribal air agencies, supplemented by EPA estimates. The most
recent release, checked on 2026-11-30, is the 2023 NEI. EPA ECHO includes NEI
point-source emissions in its combined air emissions data set (see
`epa-echo.air-emissions-download`).
