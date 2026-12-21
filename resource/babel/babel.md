---
activity_status: active
category: Aggregator
collection:
  - translator
  - okn
contacts:
  - category: Organization
    contact_details:
      - contact_type: url
        value: https://github.com/NCATSTranslator/Babel/issues
      - contact_type: github
        value: NCATSTranslator
    label: RENCI / NCATS Biomedical Data Translator SRI team
  - category: Individual
    contact_details:
      - contact_type: email
        value: balhoff@renci.org
      - contact_type: github
        value: balhoff
    label: Jim Balhoff
creation_date: '2026-10-04T00:00:00Z'
description: Babel is the NCATS Biomedical Data Translator pipeline, built at RENCI, that groups equivalent identifiers from many biomedical vocabularies into cliques and assigns each clique a preferred identifier, label and Biolink type. Release 2026jul22 holds about 605.9 million CURIEs in 388.5 million cliques, built against Biolink Model 4.4.3. Its compendia, synonym and conflation files back the Translator Node Normalizer and Name Resolver services.
domains:
  - biomedical
  - information technology
  - metadata
homepage_url: https://github.com/NCATSTranslator/Babel
id: babel
last_modified_date: '2026-12-21T00:00:00Z'
layout: resource_detail
license:
  id: https://opensource.org/licenses/MIT
  label: MIT (code)
name: Babel
products:
  - category: Product
    description: Babel compendia, one file per Biolink type (for example Gene, Protein, Disease, ChemicalEntity, SmallMolecule, AnatomicalEntity). Each line is a JSON object for one clique, listing its identifiers with labels, descriptions and taxa, plus the preferred name and information content. Files carry a .txt extension; the Gene and Protein files (about 17.8 GB and 46.7 GB) are also split into parts.
    format: json
    id: babel.compendia
    latest_version: 2026jul22
    name: Babel Compendia
    original_source:
      - relation_type: prov:hadPrimarySource
        source: babel
      - relation_type: prov:hadPrimarySource
        source: uniprot
      - relation_type: prov:hadPrimarySource
        source: pubchem
      - relation_type: prov:hadPrimarySource
        source: ncbigene
      - relation_type: prov:hadPrimarySource
        source: pubmed
      - relation_type: prov:hadPrimarySource
        source: ensembl
      - relation_type: prov:hadPrimarySource
        source: pmc
      - relation_type: prov:hadPrimarySource
        source: umls
      - relation_type: prov:hadPrimarySource
        source: chembl
      - relation_type: prov:hadPrimarySource
        source: ncbitaxon
      - relation_type: prov:hadPrimarySource
        source: mgi
      - relation_type: prov:hadPrimarySource
        source: rgd
      - relation_type: prov:hadPrimarySource
        source: mesh
      - relation_type: prov:hadPrimarySource
        source: pr
      - relation_type: prov:hadPrimarySource
        source: chebi
      - relation_type: prov:hadPrimarySource
        source: hmdb
      - relation_type: prov:hadPrimarySource
        source: unii
      - relation_type: prov:hadPrimarySource
        source: rxnorm
      - relation_type: prov:hadPrimarySource
        source: reactome
      - relation_type: prov:hadPrimarySource
        source: snomedct
      - relation_type: prov:hadPrimarySource
        source: fma
      - relation_type: prov:hadPrimarySource
        source: rhea
      - relation_type: prov:hadPrimarySource
        source: ncit
      - relation_type: prov:hadPrimarySource
        source: meddra
      - relation_type: prov:hadPrimarySource
        source: wormbase
      - relation_type: prov:hadPrimarySource
        source: hgnc
      - relation_type: prov:hadPrimarySource
        source: clo
      - relation_type: prov:hadPrimarySource
        source: go
      - relation_type: prov:hadPrimarySource
        source: zfin
      - relation_type: prov:hadPrimarySource
        source: flybase
      - relation_type: prov:hadPrimarySource
        source: smpdb
      - relation_type: prov:hadPrimarySource
        source: omim
      - relation_type: prov:hadPrimarySource
        source: mondo
      - relation_type: prov:hadPrimarySource
        source: panther
      - relation_type: prov:hadPrimarySource
        source: medgen
      - relation_type: prov:hadPrimarySource
        source: complexportal
      - relation_type: prov:hadPrimarySource
        source: drugbank
      - relation_type: prov:hadPrimarySource
        source: hp
      - relation_type: prov:hadPrimarySource
        source: kegg
      - relation_type: prov:hadPrimarySource
        source: uberon
      - relation_type: prov:hadPrimarySource
        source: mp
      - relation_type: prov:hadPrimarySource
        source: dictybase
      - relation_type: prov:hadPrimarySource
        source: gtopdb
      - relation_type: prov:hadPrimarySource
        source: doid
      - relation_type: prov:hadPrimarySource
        source: orphanet
      - relation_type: prov:hadPrimarySource
        source: efo
      - relation_type: prov:hadPrimarySource
        source: emapa
      - relation_type: prov:hadPrimarySource
        source: sgd
      - relation_type: prov:hadPrimarySource
        source: drugcentral
      - relation_type: prov:hadPrimarySource
        source: cl
    product_url: https://stars.renci.org/var/babel_outputs/latest/compendia/
  - category: Product
    compression: gzip
    description: Synonym files for each Babel type, one JSON object per CURIE with its names, Biolink types, preferred name and clique size, as loaded into the Name Resolver. Includes DrugChemical and GeneProtein conflated versions.
    format: json
    id: babel.synonyms
    latest_version: 2026jul22
    name: Babel Synonyms
    original_source:
      - relation_type: prov:hadPrimarySource
        source: babel
    product_url: https://stars.renci.org/var/babel_outputs/latest/synonyms/
  - category: MappingProduct
    description: Conflation files that merge cliques across types, DrugChemical.txt and GeneProtein.txt, each line a JSON array of the clique identifiers to treat as one concept.
    format: json
    id: babel.conflation
    latest_version: 2026jul22
    name: Babel Conflation Files
    original_source:
      - relation_type: prov:hadPrimarySource
        source: babel
    product_url: https://stars.renci.org/var/babel_outputs/latest/conflation/
  - category: GraphProduct
    compression: gzip
    description: Babel compendia in KGX JSON Lines format, with node and edge files for each Biolink type.
    format: kgx-jsonl
    id: babel.kgx
    latest_version: 2026jul22
    name: Babel KGX Files
    original_source:
      - relation_type: prov:hadPrimarySource
        source: babel
    product_url: https://stars.renci.org/var/babel_outputs/latest/kgx/
  - category: Product
    description: DuckDB databases and Apache Parquet exports of the Babel outputs (Concord, Identifier and Metadata tables) for faster querying than the JSON files.
    format: parquet
    id: babel.duckdb
    latest_version: 2026jul22
    name: Babel DuckDB and Parquet Exports
    original_source:
      - relation_type: prov:hadPrimarySource
        source: babel
    product_url: https://stars.renci.org/var/babel_outputs/latest/duckdb/
  - category: ProcessProduct
    description: Source code for the Babel pipeline (Snakemake and Python), with per-release notes in the releases directory.
    format: python
    id: babel.code
    license:
      id: https://opensource.org/licenses/MIT
      label: MIT
    name: Babel Source Code
    original_source:
      - relation_type: prov:hadPrimarySource
        source: babel
    product_url: https://github.com/NCATSTranslator/Babel
  - category: DocumentationProduct
    description: Babel documentation on the download layout and the custom JSON data formats of the compendia, synonym and conflation files.
    format: http
    id: babel.docs
    name: Babel Data Formats Documentation
    original_source:
      - relation_type: prov:hadPrimarySource
        source: babel
    product_file_size: 5926
    product_url: https://github.com/NCATSTranslator/Babel/blob/main/docs/DataFormats.md
  - category: ProgrammingInterface
    connection_url: https://name-resolution-sri.renci.org/
    description: RENCI-hosted Name Resolver REST API (version 1.7.0 when checked) with lookup, autocomplete, bulk-lookup, synonyms and reverse_lookup endpoints for mapping biomedical concept names to normalized CURIEs, documented with an OpenAPI/Swagger page.
    format: http
    id: name-resolver.api
    is_public: true
    name: Name Resolver API (RENCI)
    original_source:
      - relation_type: prov:hadPrimarySource
        source: name-resolver
      - relation_type: prov:wasDerivedFrom
        source: babel
    product_url: https://name-resolution-sri.renci.org/docs
  - category: ProgrammingInterface
    connection_url: https://name-lookup.transltr.io/
    description: NCATS Translator production deployment of the Name Resolver REST API (version 1.4.5 when checked), offering the same lookup, synonyms and reverse lookup endpoints for Translator tools and user interfaces.
    format: http
    id: name-resolver.translator-api
    is_public: true
    name: Name Resolver API (Translator production)
    original_source:
      - relation_type: prov:hadPrimarySource
        source: name-resolver
      - relation_type: prov:wasDerivedFrom
        source: babel
    product_url: https://name-lookup.transltr.io/docs
  - category: ProgrammingInterface
    compatibility:
      - standard: biolink
    description: Node Normalization REST API hosted by RENCI (OpenAPI version 2.5.1, TRAPI 1.5 annotate_nodes operation). Endpoints include /get_normalized_nodes, /get_semantic_types, /get_curie_prefixes, /get_allowed_conflations, /get_setid and TRAPI /query and /asyncquery. The OpenAPI servers block labels this deployment development maturity.
    format: http
    id: node-normalizer.api
    is_public: true
    name: Node Normalization API (RENCI)
    original_source:
      - relation_type: prov:hadPrimarySource
        source: node-normalizer
      - relation_type: prov:wasDerivedFrom
        source: babel
    product_url: https://nodenormalization-sri.renci.org/docs
  - category: ProgrammingInterface
    compatibility:
      - standard: biolink
    description: Node Normalization REST API deployed on NCATS Translator infrastructure.
    format: http
    id: node-normalizer.api.translator
    is_public: true
    name: Node Normalization API (Translator)
    original_source:
      - relation_type: prov:hadPrimarySource
        source: node-normalizer
      - relation_type: prov:wasDerivedFrom
        source: babel
    product_url: https://nodenorm.transltr.io/docs
  - category: ProgrammingInterface
    description: SPARQL endpoint for Babel KG, the RDF form of the Babel cliques served by the Proto-OKN FRINK platform.
    format: http
    id: babel.sparql
    name: Babel KG SPARQL
    original_source:
      - relation_type: prov:hadPrimarySource
        source: babel
    product_url: https://apps.okn.us/babel/sparql
  - category: ProgrammingInterface
    description: Triple Pattern Fragments endpoint for Babel KG, the RDF form of the Babel cliques served by the Proto-OKN FRINK platform.
    format: http
    id: babel.tpf
    name: Babel KG TPF
    original_source:
      - relation_type: prov:hadPrimarySource
        source: babel
    product_url: https://apps.okn.us/kgf/babel/latest/tpf
  - category: GraphProduct
    description: Babel KG, the RDF form of the Babel cliques, as an HDT file from the Proto-OKN FRINK platform (CC BY 4.0). The product URL always resolves to the latest release.
    format: hdt
    id: babel.okn.graph
    license:
      id: https://creativecommons.org/licenses/by/4.0/
      label: CC-BY-4.0
    name: Babel KG (HDT)
    original_source:
      - relation_type: prov:hadPrimarySource
        source: babel
    product_url: https://apps.okn.us/kgf/babel/latest/export/data.hdt
publications:
  - authors:
      - Evan Morris
      - Gaurav Vaidya
      - Phil Owen
      - Jason Reilly
      - Karamarie Fecho
      - Patrick Wang
      - Yaphet Kebede
      - E. Kathleen Carter
      - Chris Bizon
    doi: 10.48550/arXiv.2601.10008
    id: doi:10.48550/arXiv.2601.10008
    journal: arXiv
    preferred: true
    title: 'The "I" in FAIR: Translating from Interoperability in Principle to Interoperation in Practice'
    year: '2026'
repository: https://github.com/NCATSTranslator/Babel
rrid: SCR_028595
synonyms:
  - NCATS Babel
  - Translator Babel
version: 2026jul22
---

# Babel

Babel builds cliques of equivalent identifiers across biomedical vocabularies for the NCATS Biomedical Data Translator. It reads identifiers and cross-references from sources such as UniProtKB, PubChem, NCBI Gene, Ensembl, UMLS, ChEMBL, MeSH, ChEBI, the OBO ontologies and DrugBank, merges them into cliques by Biolink type, and picks a preferred identifier and label for each clique.

## Releases

Downloads live at <https://stars.renci.org/var/babel_outputs/>, with one directory per release. The `latest/` directory pointed to release 2026jul22 when checked on 2026-10-04 (its `VERSION.txt` says so). That release was built with Babel about v1.18.1 against Biolink Model 4.4.3 and holds 605,864,191 CURIEs in 388,490,111 cliques. The release notes are in the repository under `releases/2026jul22/`. UniProtKB, PubChem compounds, InChIKeys and NCBI Gene make up most identifiers.

Each release contains `compendia/`, `synonyms/`, `conflation/`, `kgx/` and `duckdb/` directories, plus reports, benchmarks and logs. The compendia and conflation files use a custom JSON Lines format described in `docs/DataFormats.md`, even though they carry a `.txt` extension.

## Use

Babel outputs are loaded into the Translator [Node Normalizer](https://nodenormalization-sri.renci.org/docs) (NodeNorm), which maps identifiers to preferred CURIEs, and the [Name Resolver](https://name-resolution-sri.renci.org/docs) (NameRes), which looks up concepts by name.

The code is under the MIT license. The release outputs carry no separate data license, and individual sources keep their own terms.
