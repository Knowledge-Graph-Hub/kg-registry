---
activity_status: active
category: DataSource
contacts:
- category: Organization
  contact_details:
  - contact_type: url
    value: https://nij.ojp.gov/
  label: National Institute of Justice
creation_date: '2026-07-03T00:00:00Z'
description: The National Institute of Justice (NIJ) is the research, development,
  and evaluation agency of the U.S. Department of Justice, Office of Justice Programs.
  NIJ produces and disseminates data, research findings, and publications on crime,
  victimization, firearms violence, forensic science, and community safety. As a partner
  in the NSF Proto-OKN program, NIJ contributed the "Data on Nonfatal Firearms Injuries"
  use case motivating the integration of criminal victimization and neighborhood-level
  data.
domains:
- public health
- criminal justice
homepage_url: https://nij.ojp.gov/
id: nij
last_modified_date: '2026-12-21T00:00:00Z'
layout: resource_detail
license:
  id: ''
  label: U.S. Government Work (public domain)
name: National Institute of Justice
products:
- category: Product
  description: NIJ publications and data resources, including research reports and
    datasets on firearms violence, victimization, and community safety.
  format: http
  id: nij.publications
  is_public: true
  name: NIJ Publications and Data
  original_source:
  - relation_type: prov:hadPrimarySource
    source: nij
  product_url: https://nij.ojp.gov/library/publications/list
- category: GraphProduct
  description: The Neighborhood Information KG (NIKG) RDF graph, a knowledge graph
    warehouse integrating neighborhood-level information such as demographics, land
    use, local incidents and injuries, and proximity to trauma centers. Built from
    census data and other neighborhood-level records, the graph is served through
    the NIKG SPARQL and Triple Pattern Fragments endpoints hosted on the FRINK / Proto-OKN
    infrastructure. Distributed by the Proto-OKN FRINK platform as an HDT file; the
    product URL always resolves to the latest release.
  format: hdt
  id: nikg.graph
  is_public: true
  name: Neighborhood Information KG RDF Graph
  original_source:
  - relation_type: prov:hadPrimarySource
    source: nikg
  - relation_type: prov:hadPrimarySource
    source: us-census
  product_file_size: 5958541
  product_url: https://apps.okn.us/kgf/nikg/latest/export/data.hdt
  secondary_source:
  - relation_type: prov:wasInfluencedBy
    source: nij
---
# National Institute of Justice

## Overview

The National Institute of Justice (NIJ) is the research, development, and evaluation
agency of the U.S. Department of Justice within the Office of Justice Programs. NIJ
sponsors and disseminates research on crime, justice, victimization, firearms violence,
forensic science, and public safety.

## Role in the Open Knowledge Network

NIJ is a partner agency in the NSF Prototype Open Knowledge Network (Proto-OKN)
program. It contributed the "Data on Nonfatal Firearms Injuries" use case that
motivated the Neighborhood Information KG (NIKG), which integrates criminal
victimization data with neighborhood-level demographic and environmental context.

## License

As a work of the U.S. federal government, NIJ data and publications are generally in
the public domain (U.S. Government Work).