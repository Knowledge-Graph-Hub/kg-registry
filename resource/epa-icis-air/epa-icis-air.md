---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: https://www.epa.gov/enviro/icis-air-overview
  label: US Environmental Protection Agency
creation_date: '2026-11-30T00:00:00Z'
description: ICIS-Air is the US Environmental Protection Agency's national system for Clean Air Act
  stationary sources, such as Title V major sources, synthetic minor sources, and NESHAP
  Part 61 sources. It records their compliance monitoring, stack tests, Title V
  certifications, violations, and formal and informal enforcement actions. It replaced
  the Air Facility System (AFS) in October 2014.
domains:
- environment
- air pollution
- public health
homepage_url: https://www.epa.gov/enviro/icis-air-overview
id: epa-icis-air
last_modified_date: '2026-11-30T00:00:00Z'
layout: resource_detail
license:
  id: https://www.usa.gov/government-works
  label: U.S. Government Work (public domain)
name: EPA Integrated Compliance Information System for Air (ICIS-Air)
products:
- category: GraphicalInterface
  description: EPA Envirofacts overview page for ICIS-Air, describing its contents and data access.
  format: http
  id: epa-icis-air.landing
  name: EPA ICIS-Air overview
  original_source:
  - relation_type: prov:hadPrimarySource
    source: epa-icis-air
  product_url: https://www.epa.gov/enviro/icis-air-overview
- category: Product
  compression: zip
  description: Clean Air Act stationary source data from ICIS-Air, including facilities,
    compliance monitoring, stack tests, violations, and enforcement actions.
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
---
# EPA Integrated Compliance Information System for Air (ICIS-Air)

ICIS-Air holds compliance and enforcement data for stationary sources of air
pollution regulated under the Clean Air Act. No standalone search or download of
ICIS-Air was found; its national data set is distributed as zipped CSV files
through EPA ECHO (see `epa-echo.icis-air-download`).
