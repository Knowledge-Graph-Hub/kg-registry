---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: email
    value: svi_coordinator@cdc.gov
  - contact_type: url
    value: https://www.atsdr.cdc.gov/place-health/php/svi/
  label: CDC/ATSDR Geospatial Research, Analysis, and Services Program (GRASP)
creation_date: '2026-06-18T00:00:00Z'
description: The CDC/ATSDR Social Vulnerability Index (SVI) measures the relative
  social vulnerability of U.S. communities to disasters and public-health emergencies
  at the census-tract, county, and (from 2022) ZIP Code Tabulation Area level. It
  combines 16 U.S. Census variables, grouped into four themes (socioeconomic status,
  household characteristics, racial and ethnic minority status, and housing type and
  transportation), into ranked vulnerability scores. Maintained by the CDC and the
  Agency for Toxic Substances and Disease Registry (ATSDR) through their Geospatial
  Research, Analysis, and Services Program (GRASP), the SVI helps public-health officials
  and emergency planners prepare for and respond to hazardous events. It serves as
  an upstream source for the KnowWhereGraph.
domains:
- public health
- environment
- social determinants of health
- disasters
homepage_url: https://www.atsdr.cdc.gov/place-health/php/svi/
id: cdc-svi
last_modified_date: '2026-12-16T00:00:00Z'
layout: resource_detail
license:
  id: https://www.usa.gov/government-works
  label: U.S. Government Work (public domain)
name: CDC/ATSDR Social Vulnerability Index
products:
- category: Product
  description: Download page for SVI datasets and documentation, providing census-tract
    and county social vulnerability data as CSV and geodatabase files for 2000, 2010,
    2014, 2016, 2018, 2020, and 2022. The 2022 release also covers ZIP Code Tabulation
    Areas.
  format: http
  id: cdc-svi.data
  latest_version: '2022'
  name: SVI Data and Documentation Download
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cdc-svi
  - relation_type: prov:hadPrimarySource
    source: us-census
  product_url: https://www.atsdr.cdc.gov/place-health/php/svi/svi-data-documentation-download.html
- category: GraphicalInterface
  description: Web-based interactive map for exploring SVI scores and underlying census
    variables by census tract and county.
  format: http
  id: cdc-svi.map
  name: SVI Interactive Map
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cdc-svi
  product_url: https://www.atsdr.cdc.gov/place-health/php/svi/svi-interactive-map.html
- category: ProgrammingInterface
  description: ArcGIS REST map and feature services for querying SVI layers, including
    the 2022 layers for U.S. counties and tracts and for Puerto Rico.
  format: http
  id: cdc-svi.arcgis
  is_public: true
  name: SVI ArcGIS REST Services
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cdc-svi
  product_url: https://onemap.cdc.gov/onemapservices/rest/services/SVI
- category: DocumentationProduct
  description: Methods and data dictionary for the 2022 SVI, which uses 2018-2022
    five-year American Community Survey data.
  format: pdf
  id: cdc-svi.documentation
  name: SVI 2022 Documentation
  original_source:
  - relation_type: prov:hadPrimarySource
    source: cdc-svi
  product_file_size: 542662
  product_url: https://www.atsdr.cdc.gov/place-health/media/pdfs/2024/10/SVI2022Documentation.pdf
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
publications:
- authors:
  - Barry E. Flanagan
  - Edward W. Gregory
  - Elaine J Hallisey
  - Janet L. Heitgerd
  - Brian Lewis
  doi: 10.2202/1547-7355.1792
  id: doi:10.2202/1547-7355.1792
  journal: Journal of Homeland Security and Emergency Management
  preferred: true
  title: A Social Vulnerability Index for Disaster Management
  year: '2011'
synonyms:
- SVI
- CDC SVI
- CDC/ATSDR SVI
---
# CDC/ATSDR Social Vulnerability Index

## Overview

The CDC/ATSDR Social Vulnerability Index (SVI) ranks the relative social
vulnerability of U.S. communities to external stresses on human health, such as
natural disasters and disease outbreaks. It draws on 16 U.S. Census variables
organized into four themes — socioeconomic status, household characteristics,
racial and ethnic minority status, and housing type and transportation — and
summarizes them into vulnerability scores at the census-tract and county level.
The 2022 release adds ZIP Code Tabulation Areas.

The index is maintained by the CDC and the Agency for Toxic Substances and
Disease Registry (ATSDR) through their Geospatial Research, Analysis, and
Services Program (GRASP).

## Access

- Data and documentation: download SVI datasets (CSV and geodatabase formats)
  and accompanying documentation for multiple years from 2000 through 2022.
- Interactive map: explore SVI scores and underlying census variables by census
  tract and county through a web-based map.
- ArcGIS REST services: query SVI map and feature layers directly.

## Versions and corrections

2022 is the newest release listed on the download page (checked 2026-12-16). CDC/ATSDR cautions against comparing
SVI versions, because scores are ranked within each year and census tracts, source
data and variables change between releases. The download page lists these corrections:

- 2022 data: crowding percentages (`MP_CROWD`) corrected on 2024-12-11.
- 2020 data: housing burden and overall SVI corrected on 2022-12-22.
- 2000 data: income and overall SVI corrected on 2026-01-15.

Files downloaded before those dates carry the old values.

## Related resources

The SVI serves as an upstream source for the KnowWhereGraph.

## Terms and citation

The SVI is produced by CDC/ATSDR, U.S. federal agencies; its data are generally
in the U.S. public domain. Please attribute the CDC/ATSDR Geospatial Research,
Analysis, and Services Program (GRASP) when using the index.