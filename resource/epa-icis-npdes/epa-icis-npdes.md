---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: https://www.epa.gov/enviro/pcs-icis-overview
  label: US Environmental Protection Agency
creation_date: '2026-11-30T00:00:00Z'
description: ICIS-NPDES is the US Environmental Protection Agency's national database for the Clean
  Water Act National Pollutant Discharge Elimination System (NPDES) program. It holds
  permit information, effluent limits, discharge monitoring report (DMR) data,
  inspections, violations, and enforcement actions for facilities that discharge to US
  surface waters. EPA's ECHO refreshes its copy weekly, and it underlies ECHO's Water
  Pollutant Loading Tool.
domains:
- environment
- water resources
- public health
homepage_url: https://www.epa.gov/enviro/pcs-icis-overview
id: epa-icis-npdes
last_modified_date: '2026-11-30T00:00:00Z'
layout: resource_detail
license:
  id: https://www.usa.gov/government-works
  label: U.S. Government Work (public domain)
name: EPA Integrated Compliance Information System for the National Pollutant Discharge Elimination System (ICIS-NPDES)
products:
- category: GraphicalInterface
  description: EPA Envirofacts overview page for PCS and ICIS-NPDES, describing the data and how to
    search it.
  format: http
  id: epa-icis-npdes.landing
  name: EPA ICIS-NPDES overview
  original_source:
  - relation_type: prov:hadPrimarySource
    source: epa-icis-npdes
  product_url: https://www.epa.gov/enviro/pcs-icis-overview
- category: DocumentationProduct
  description: EPA page for the NPDES permit program, whose permits, monitoring, and enforcement
    records ICIS-NPDES holds.
  format: http
  id: epa-icis-npdes.npdes
  name: EPA NPDES program page
  original_source:
  - relation_type: prov:hadPrimarySource
    source: epa-icis-npdes
  product_url: https://www.epa.gov/npdes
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
  description: Clean Water Act NPDES data from ICIS-NPDES, including facilities, permits,
    inspections, violations, and enforcement actions.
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
- category: GraphicalInterface
  description: ECHO tool for calculating and comparing pollutant loadings from facilities
    that discharge to surface waters, based on ICIS-NPDES discharge monitoring report
    data.
  format: http
  id: epa-echo.loading-tool
  name: Water Pollutant Loading Tool
  original_source:
  - relation_type: prov:hadPrimarySource
    source: epa-echo
  - relation_type: prov:hadPrimarySource
    source: epa-icis-npdes
  product_url: https://echo.epa.gov/trends/loading-tool
---
# EPA Integrated Compliance Information System for the National Pollutant Discharge Elimination System (ICIS-NPDES)

ICIS-NPDES replaced the older Permit Compliance System (PCS) as EPA's national
system for Clean Water Act discharge permits. States, tribes, and EPA regions enter
permit limits, discharge monitoring reports, inspections, violations, and
enforcement actions. The national data set is downloadable as zipped CSV files
from EPA ECHO (see `epa-echo.npdes-download`).
