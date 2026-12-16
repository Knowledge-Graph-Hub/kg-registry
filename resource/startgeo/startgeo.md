---
activity_status: inactive
category: DataSource
contacts:
- category: Individual
  contact_details:
  - contact_type: url
    value: https://hadleylab.org/
  label: Dexter Hadley
creation_date: '2025-10-30T00:00:00Z'
description: STARGEO (Search Tag Analyze Resource for the Gene Expression Omnibus) was
  a web platform for annotating samples in NCBI GEO and running meta-analyses on them.
  Its users tagged samples with disease and phenotype labels, and the tagged samples could
  then be compared across studies. The site is no longer reachable.
domains:
- genomics
- biomedical
- gene expression profiling
homepage_url: https://stargeo.org/
id: startgeo
infores_id: startgeo
last_modified_date: '2026-12-16T00:00:00Z'
layout: resource_detail
license:
  id: https://creativecommons.org/licenses/by/4.0/
  label: CC BY 4.0
name: STAR GEO Search Application
products:
- category: GraphicalInterface
  description: Former STARGEO web application for tagging GEO samples, browsing sample
    annotations, and running meta-analyses of tagged samples.
  format: http
  id: startgeo.portal
  name: STARGEO Web Application
  original_source:
  - relation_type: prov:hadPrimarySource
    source: startgeo
  - relation_type: prov:hadPrimarySource
    source: gene-expression-omnibus
  product_url: https://stargeo.org/
  warnings:
  - The site returned HTTP 522 when checked on 2026-12-16, which means its server did
    not respond.
- category: ProcessProduct
  description: Code and notebooks showing access to the STARGEO API. The API itself is
    no longer reachable.
  format: python
  id: startgeo.api-code
  name: STARGEO API Examples
  original_source:
  - relation_type: prov:hadPrimarySource
    source: startgeo
  product_url: https://github.com/iDrDex/star_api
publications:
- authors:
  - Dexter Hadley
  - James Pan
  - Osama El-Sayed
  - Jihad Aljabban
  - Imad Aljabban
  - Tej D. Azad
  - Mohamad O. Hadied
  - Shuaib Raza
  - Benjamin Abhishek Rayikanti
  - Bin Chen
  - Hyojung Paik
  - Dvir Aran
  - Jordan Spatz
  - Daniel Himmelstein
  - Maryam Panahiazar
  - Sanchita Bhattacharya
  - Marina Sirota
  - Mark A. Musen
  - Atul J. Butte
  doi: 10.1038/sdata.2017.125
  id: https://doi.org/10.1038/sdata.2017.125
  journal: Scientific Data
  preferred: true
  title: Precision annotation of digital samples in NCBI's gene expression omnibus
  year: '2017'
synonyms:
- STARGEO
- Search Tag Analyze Resource for GEO
warnings:
- The STARGEO site was unreachable when checked on 2026-07-01 and again on 2026-12-16,
  returning HTTP 522 (server not responding) both times. The resource is marked inactive.
---
# STAR GEO Search Application

## Overview

STARGEO (Search Tag Analyze Resource for the Gene Expression Omnibus) was a web platform for making use of the public gene expression samples in NCBI's Gene Expression Omnibus (GEO). It was created by Dexter Hadley and colleagues.

GEO samples are described in free text, which makes it hard to collect comparable samples across studies. STARGEO addressed this in three steps:

1. **Search** GEO for studies on a topic.
2. **Tag** the samples with labels such as disease or control status.
3. **Analyze** the tagged samples together in a meta-analysis, to find genes that are consistently up- or down-regulated.

The registry id is spelled `startgeo` to match the Translator identifier `infores:startgeo`. The project's own name is STARGEO.

## Content

The last archived copy of the site, from August 2025, listed:

- 1,650,605 samples from 46,951 experiments on 3,349 platforms
- 1,084 tags
- 3,040,407 sample annotations
- 763 meta-analyses

## Status

The site is not reachable. It returned HTTP 522 when checked on 2026-07-01 and 2026-12-16. Copies of the home page are available in the [Internet Archive](https://web.archive.org/web/2025/https://stargeo.org/).

## Related Code

- [iDrDex/star_api](https://github.com/iDrDex/star_api): access to the STARGEO API
- [iDrDex/stargeo](https://github.com/iDrDex/stargeo): STARGEO code
- [dhimmel/stargeo](https://github.com/dhimmel/stargeo): disease expression signatures generated with STARGEO

## License

The site stated that its content was available under CC BY 4.0.
