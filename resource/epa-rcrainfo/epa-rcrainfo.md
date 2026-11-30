---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: https://www.epa.gov/enviro/rcrainfo-overview
  label: US Environmental Protection Agency
creation_date: '2026-11-30T00:00:00Z'
description: RCRAInfo is the US Environmental Protection Agency's national system for hazardous waste
  handlers regulated under the Resource Conservation and Recovery Act (RCRA), including
  generators, transporters, and treatment, storage, and disposal facilities. It covers
  their permits, compliance evaluations, violations, enforcement, and corrective action,
  and also hosts RCRA e-Manifest data.
domains:
- environment
- public health
- toxicology
homepage_url: https://www.epa.gov/enviro/rcrainfo-overview
id: epa-rcrainfo
last_modified_date: '2026-11-30T00:00:00Z'
layout: resource_detail
license:
  id: https://www.usa.gov/government-works
  label: U.S. Government Work (public domain)
name: EPA Resource Conservation and Recovery Act Information System (RCRAInfo)
products:
- category: GraphicalInterface
  description: EPA Envirofacts overview page for RCRAInfo, describing its contents and data access.
  format: http
  id: epa-rcrainfo.landing
  name: EPA RCRAInfo overview
  original_source:
  - relation_type: prov:hadPrimarySource
    source: epa-rcrainfo
  product_url: https://www.epa.gov/enviro/rcrainfo-overview
- category: GraphicalInterface
  description: Public web interface for searching and reporting on RCRAInfo hazardous waste handler
    data.
  format: http
  id: epa-rcrainfo.hwip
  name: RCRAInfo Hazardous Waste Information Platform
  original_source:
  - relation_type: prov:hadPrimarySource
    source: epa-rcrainfo
  product_url: https://rcrapublic.epa.gov/rcra-hwip/
- category: Product
  compression: zip
  description: RCRA hazardous waste handler data from RCRAInfo, including facilities,
    evaluations, violations, and enforcement actions.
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
---
# EPA Resource Conservation and Recovery Act Information System (RCRAInfo)

RCRAInfo tracks entities that generate, transport, treat, store, or dispose of
hazardous waste, along with their permits, inspections, violations, enforcement
actions, and corrective action. Public data are available through the RCRAInfo
Hazardous Waste Information Platform, and the national data set is distributed as
zipped CSV files through EPA ECHO (see `epa-echo.rcra-download`). The
rcrainfo.epa.gov site itself is a secured login for reporting.
