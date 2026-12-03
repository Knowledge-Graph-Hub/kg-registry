from __future__ import annotations

import re
import sys
from datetime import (
    date,
    datetime,
    time
)
from decimal import Decimal
from enum import Enum
from typing import (
    Any,
    ClassVar,
    Literal,
    Optional,
    Union
)

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    RootModel,
    SerializationInfo,
    SerializerFunctionWrapHandler,
    field_validator,
    model_serializer
)


metamodel_version = "1.11.0"
version = "0.0.4"


class ConfiguredBaseModel(BaseModel):
    model_config = ConfigDict(
        serialize_by_alias = True,
        validate_by_name = True,
        validate_assignment = True,
        validate_default = True,
        extra = "forbid",
        arbitrary_types_allowed = True,
        use_enum_values = True,
        strict = False,
    )





class LinkMLMeta(RootModel):
    root: dict[str, Any] = {}
    model_config = ConfigDict(frozen=True)

    def __getattr__(self, key:str):
        return getattr(self.root, key)

    def __getitem__(self, key:str):
        return self.root[key]

    def __setitem__(self, key:str, value):
        self.root[key] = value

    def __contains__(self, key:str) -> bool:
        return key in self.root


linkml_meta = LinkMLMeta({'default_prefix': 'kgr',
     'default_range': 'string',
     'description': 'A schema for representing metadata about\n'
                    'knowledge graphs, their sources, and their contents.',
     'id': 'https://w3id.org/knowledge-graph-hub/kg_registry_schema',
     'imports': ['linkml:types', 'kg_registry_schema_formats'],
     'license': 'GPL-3.0',
     'name': 'kg_registry_schema',
     'prefixes': {'MESH': {'prefix_prefix': 'MESH',
                           'prefix_reference': 'http://id.nlm.nih.gov/mesh/'},
                  'NCIT': {'prefix_prefix': 'NCIT',
                           'prefix_reference': 'http://purl.obolibrary.org/obo/NCIT_'},
                  'dcterms': {'prefix_prefix': 'dcterms',
                              'prefix_reference': 'http://purl.org/dc/terms/'},
                  'kgr': {'prefix_prefix': 'kgr',
                          'prefix_reference': 'https://w3id.org/bridge2ai/data-sheets-schema/'},
                  'linkml': {'prefix_prefix': 'linkml',
                             'prefix_reference': 'https://w3id.org/linkml/'},
                  'prov': {'prefix_prefix': 'prov',
                           'prefix_reference': 'http://www.w3.org/ns/prov#'},
                  'skos': {'prefix_prefix': 'skos',
                           'prefix_reference': 'http://www.w3.org/2004/02/skos/core#'}},
     'see_also': ['https://kghub.org/kg-registry/'],
     'source_file': 'src/kg_registry/kg_registry_schema/schema/kg_registry_schema.yaml',
     'title': 'kg_registry_schema',
     'types': {'category_type': {'description': 'A primitive type in which the '
                                                'value denotes a class within the '
                                                'model.',
                                 'from_schema': 'https://w3id.org/knowledge-graph-hub/kg_registry_schema',
                                 'name': 'category_type',
                                 'typeof': 'string'}}} )

class DumpFormatEnum(str, Enum):
    """
    The format of a dump of a product, generally a graph, as a file. Note the product may also be compressed.
    """
    gpickle = "gpickle"
    """
    The gpickle format, or the output of pickling a NetworkX graph object. This file ends in .gpickle.
    """
    pickle = "pickle"
    """
    The pickle format, or the output of pickling a Python object. This file ends in .pkl or .pickle.
    """
    neo4j = "neo4j"
    """
    The Neo4j dump format, or the output of a Neo4j database dump. The file usually ends in .db, .dump, or .db.dump.
    """
    other = "other"
    """
    Another format not defined here.
    """


class FormatEnum(str, Enum):
    """
    The serialization/format of a product.
    """
    biopax = "biopax"
    """
    The BioPAX format, an RDF/OWL-based standard language for representing biological pathways at the molecular and cellular level.
    """
    boolnet = "boolnet"
    """
    The Boolean Network (BoolNet) format, which is a format for representing Boolean networks. Used with the BoolNet package in R for modeling and analyzing biological networks.
    """
    chebi_sdf = "chebi_sdf"
    """
    A ChEBI-specific SDF format. Unlike the general SDF format, Each data item may be longer than 80 characters and has no maximum limit. Each line after the Data Header is a separate data item. For example, each new line in the synonyms is a separate synonym.
    """
    csv = "csv"
    """
    The Comma-Separated Values (CSV) format. It has rows of data separated by newlines, and columns separated by commas.
    """
    doc = "doc"
    """
    The Microsoft Word Document (DOC) format, a binary file format used by Microsoft Word. It is commonly used for word processing documents.
    """
    docx = "docx"
    """
    The Microsoft Word Open XML Document (DOCX) format, a modern file format for Microsoft Word documents. It is a zipped, XML-based file format that allows for more efficient storage and better compatibility with other software, as compared to the older DOC format.
    """
    dot = "dot"
    """
    The DOT format, a plain text graph description language used to define the structure of graphs. It is often used with Graphviz to visualize graphs.
    """
    dwca = "dwca"
    """
    The Darwin Core Archive (DwC-A) format, a zipped package of one or more text tables (usually CSV or TSV) following the Darwin Core standard, together with a meta.xml descriptor and an EML metadata file. It is the standard exchange format for biodiversity occurrence and checklist data.
    """
    fasta = "fasta"
    """
    The FASTA format, a text-based format for representing nucleotide or peptide sequences. It consists of a single header line followed by one or more lines of sequence data.
    """
    gff = "gff"
    """
    The General Feature Format (GFF), a standard file format for describing genes and other features of DNA, RNA, and protein sequences. It is commonly used in bioinformatics for storing and sharing genomic annotations.
    """
    graphql = "graphql"
    """
    The GraphQL format, a query language for APIs and a runtime for executing those queries against your data. It allows clients to request exactly what they need and makes it easier to evolve APIs over time.
    """
    hdf5 = "hdf5"
    """
    The Hierarchical Data Format version 5 (HDF5) format, a file format and set of tools for managing complex data. It is designed to store and organize large amounts of data in a hierarchical structure, allowing for efficient access and manipulation.
    """
    hdt = "hdt"
    """
    The HDT (Header, Dictionary, Triples) format, a compact binary serialization for RDF graphs that keeps the data compressed while supporting fast lookup and querying. It is used for large RDF dumps, such as those served by Linked Data Fragments servers.
    """
    hmmer = "hmmer"
    """
    The HMMER profile hidden Markov model format, a text format for profile HMMs built and searched with the HMMER package. It is used for profile libraries such as Pfam-A.hmm and usually ends in .hmm.
    """
    http = "http"
    """
    The Hypertext Transfer Protocol (HTTP) format. This is a protocol for transferring data over the web. If a product is in this format, it is likely an web site or API.
    """
    java = "java"
    """
    The Java source code format, which is a text file containing Java code. It is used for writing scripts and programs in the Java language.
    """
    javascript = "javascript"
    """
    The JavaScript file format, which is a text file containing JavaScript code. It is used for writing scripts and programs in the JavaScript language.
    """
    json = "json"
    """
    The JavaScript Object Notation (JSON) format, a lightweight data-interchange format that's easy for humans to read and write and easy for machines to parse and generate.
    """
    jsonld = "jsonld"
    """
    The JSON for Linked Data (JSON-LD) format, which extends JSON with semantics for linked data by providing a method of encoding linked data using JSON. It enables data in JSON to be interpreted as RDF and allows JSON data to be interoperable at Web-scale.
    """
    kgx = "kgx"
    """
    The KGX standard, which is a graph exchange format for knowledge graphs. By default, this assumes KGX as TSV with separate node and edge files, usually named nodes.tsv and edges.tsv.
    """
    kgx_json = "kgx-json"
    """
    The KGX standard, which is a graph exchange format for knowledge graphs. This is the JSON format, with nodes and edges in a single file.
    """
    kgx_jsonl = "kgx-jsonl"
    """
    The KGX standard, which is a graph exchange format for knowledge graphs. This is the JSON Lines format, with separate node and edge files, usually named nodes.jsonl and edges.jsonl.
    """
    kgx_rdf = "kgx-rdf"
    """
    The KGX standard, which is a graph exchange format for knowledge graphs. This is the RDF Turtle (TTL) format, with nodes and edges in a single file.
    """
    markdown = "markdown"
    """
    The Markdown format, a lightweight plain-text markup language commonly used for documentation such as README files and wiki pages. Files usually end in .md.
    """
    mixed = "mixed"
    """
    A product that contains multiple formats or serializations. This is used when a product is not easily categorized into a single format, such as a codebase that includes multiple file types (e.g., Python scripts, JSON files, etc.).
    """
    mol2 = "mol2"
    """
    The Tripos Mol2 format, a text format for describing molecular structures including atoms, bonds, substructures, and partial charges. Files end in .mol2.
    """
    mysql = "mysql"
    """
    The MySQL relational database management system. If a product is in this format, it is likely a MySQL database dump.
    """
    n3 = "n3"
    """
    The Notation3 (N3) format, a compact text serialization of RDF that extends Turtle with support for rules and formulae. Files usually end in .n3.
    """
    neo4j = "neo4j"
    """
    The Neo4j graph database management system. If a product is in this format, it is likely a Neo4j database dump. The file usually ends in .db, .dump, or .db.dump.
    """
    nquads = "nquads"
    """
    The N-Quads format, an extension of the N-Triples format that adds an optional fourth element to represent the graph name or context. This allows for representing multiple RDF graphs in a single document while maintaining their separation.
    """
    ntriples = "ntriples"
    """
    The N-Triples format, a line-based, plain text serialization format for RDF graphs. Each line contains a single RDF triple consisting of subject, predicate, and object, separated by whitespace and terminated by a period.
    """
    obo = "obo"
    """
    The Open Biomedical Ontologies (OBO) format, a file format for representing ontologies in the biomedical domain. It's designed to be simple and human-readable while supporting the necessary expressivity for representing biological concepts.
    """
    owl = "owl"
    """
    The Web Ontology Language (OWL) format, a semantic web language designed to represent rich and complex knowledge about things and their relationships. OWL builds on RDF and adds more vocabulary for describing properties and classes.
    """
    parquet = "parquet"
    """
    The Apache Parquet format, a columnar binary storage format for tabular data designed for efficient compression and querying of large datasets. It is common in cloud-native data lakes. GeoParquet is Parquet with geospatial columns.
    """
    pdf = "pdf"
    """
    The Portable Document Format (PDF), a file format developed by Adobe for presenting documents in a manner independent of application software, hardware, and operating systems. PDF files can contain text, images, and vector graphics.
    """
    png = "png"
    """
    The Portable Network Graphics (PNG) format, a raster graphics file format that supports lossless data compression. It is commonly used for web images and supports transparency.
    """
    postgres = "postgres"
    """
    The PostgreSQL relational database management system. If a product is in this format, it is likely a PostgreSQL database dump.
    """
    protobuf = "protobuf"
    """
    The Protocol Buffers (Protobuf) format, a language-neutral, platform-neutral, extensible mechanism for serializing structured data. It's smaller, faster, and simpler than XML, designed for high-performance data interchange.
    """
    psi_mi_mitab = "psi_mi_mitab"
    """
    The PSI-MI MITAB format, which is a tab-delimited format for representing molecular interaction data. It is used to exchange information about molecular interactions between different databases.
    """
    psi_mi_xml = "psi_mi_xml"
    """
    The PSI-MI XML format, which is a standard for representing molecular interaction data in XML. It is used to exchange information about molecular interactions between different databases.
    """
    python = "python"
    """
    The Python script format, which is a text file containing Python code. It is used for writing scripts and programs in the Python language.
    """
    r = "r"
    """
    The R script or package format, which is a text file or package containing R code. It is used for writing scripts and programs in the R language, including data packages that distribute datasets as R objects.
    """
    rdfxml = "rdfxml"
    """
    The RDF/XML format, an XML syntax for expressing RDF graphs as an XML document. It was the first standardized syntax for RDF and is widely used for interchange and archiving.
    """
    sbgnml = "sbgnml"
    """
    The Systems Biology Graphical Notation (SBGN) XML format, which is a standard for representing biological pathways and processes in a graphical form.
    """
    sbml = "sbml"
    """
    The Systems Biology Markup Language (SBML) XML format, which is a computer-readable format for representing models of biological processes.
    """
    sdf = "sdf"
    """
    The Structure Data File (SDF) format.
    """
    shacl = "shacl"
    """
    The Shapes Constraint Language (SHACL) format, a language for validating RDF graphs against a set of conditions. SHACL allows for defining constraints on RDF graphs, including the structure, values, and other features of data.
    """
    shex = "shex"
    """
    The Shape Expressions (ShEx) format, a language for validating and describing RDF data. ShEx provides a concise, human-readable syntax for expressing constraints on RDF graphs, including cardinality constraints and datatype restrictions.
    """
    sif = "sif"
    """
    The Simple Interaction Format (SIF), a simple text format for representing interactions between biological entities. It is often used to represent networks of interactions.
    """
    sqlite = "sqlite"
    """
    The SQLite relational database management system. If a product is in this format, it is likely a SQLite database dump.
    """
    sssom = "sssom"
    """
    The Simple Standard for Sharing Ontological Mappings (SSSOM) format, which a format for mapping between different ontologies and other identifier systems.
    """
    stockholm = "stockholm"
    """
    The Stockholm format, a multiple sequence alignment format used in bioinformatics. It is commonly used for representing alignments of protein or nucleotide sequences.
    """
    svg = "svg"
    """
    The Scalable Vector Graphics (SVG) format, an XML-based format for describing two-dimensional vector graphics.
    """
    trapi_jsonl = "trapi-jsonl"
    """
    The Translator Reasoner API (TRAPI) format, which is a JSON Lines format for TRAPI responses.
    """
    trig = "trig"
    """
    The TriG format, a textual syntax for RDF datasets. It extends Turtle with the ability to write multiple named graphs in a single document, standing to Turtle as N-Quads stands to N-Triples.
    """
    tsv = "tsv"
    """
    The Tab-Separated Values (TSV) format. It has rows of data separated by newlines, and columns separated by tabs.
    """
    ttl = "ttl"
    """
    The Turtle (TTL) format, a textual syntax for RDF that allows RDF graphs to be written in a compact and natural text form. Turtle provides prefixes and keywords that make RDF data more readable compared to XML or N-Triples formats.
    """
    txt = "txt"
    """
    The Plain Text (TXT) format, a simple text format for representing unformatted text data.
    """
    vcf = "vcf"
    """
    The Variant Call Format (VCF), a text file format for storing gene sequence variations. It is commonly used in bioinformatics to store gene sequence variations, such as single nucleotide polymorphisms (SNPs).
    """
    xgmml = "xgmml"
    """
    The eXtensible Graph Markup Language (XGMML) format, an XML-based format for representing graphs and networks.
    """
    xlsx = "xlsx"
    """
    The Microsoft Excel Open XML Spreadsheet (XLSX) format, a zipped, XML-based file format for spreadsheets. Also used for the legacy binary Excel (.xls) workbook format.
    """
    xml = "xml"
    """
    The Extensible Markup Language (XML) format. It is a markup language that defines a set of rules for encoding documents in a format that is both human-readable and machine-readable.
    """
    yaml = "yaml"
    """
    The YAML Ain't Markup Language (YAML) format, a human-readable data serialization format. It is often used for configuration files and data exchange between languages with different data structures.
    """


class ActivityStatusEnum(str, Enum):
    """
    The status of a resource. Corresponds to those used by OBO Foundry.
    """
    active = "active"
    """
    The resource is active and available.
    """
    inactive = "inactive"
    """
    The resource is inactive. Its availability may vary.
    """
    orphaned = "orphaned"
    """
    The resource is not actively maintained. Its availability may vary.
    """
    unresponsive = "unresponsive"
    """
    The resource is no longer accessible. Only its metadata is available.
    """
    unknown = "unknown"
    """
    The status of the resource is unknown.
    """


class ProvenanceRelationEnum(str, Enum):
    """
    PROV-O relation types used to describe how a product is related to a resource or product source.
    """
    provCOLONhadPrimarySource = "prov:hadPrimarySource"
    """
    The source is a primary source for this product. This is the default relation type for original_source associations.
    """
    provCOLONwasDerivedFrom = "prov:wasDerivedFrom"
    """
    The product was derived from, transformed from, updated from, or constructed based on the source.
    """
    provCOLONwasInfluencedBy = "prov:wasInfluencedBy"
    """
    The product was influenced by the source in a broad provenance sense. This is the default relation type for secondary_source associations when a more specific PROV-O relation is not known.
    """
    provCOLONwasInformedBy = "prov:wasInformedBy"
    """
    The product was informed by the source, for cases where information from the source affected the product without implying direct derivation.
    """
    provCOLONused = "prov:used"
    """
    The product was produced by an activity that used the source as an input, reference, ontology, vocabulary, or other entity.
    """


class LicenseStatusEnum(str, Enum):
    """
    How a license came to be recorded on a resource.
    """
    provided = "provided"
    """
    Declared by the resource's curators or maintainers. This is the default when no status is recorded.
    """
    inferred = "inferred"
    """
    Filled in by the build process as the most restrictive license among the resource's upstream sources, because the resource declares no license of its own.
    """


class LicenseRestrictivenessEnum(str, Enum):
    """
    A coarse ordering of licenses from least to most restrictive. It is used to choose which source license an aggregate resource inherits when it declares none of its own. Values are listed here from least to most restrictive.
    """
    public_domain = "public domain"
    """
    No rights reserved. CC0, the Public Domain Mark, and works of the U.S. federal government.
    """
    permissive = "permissive"
    """
    Reuse with attribution and no further conditions. CC BY, MIT, BSD, Apache, ODC-By.
    """
    copyleft = "copyleft"
    """
    Reuse under the same or a compatible license. CC BY-SA, ODbL, and the GPL family.
    """
    non_commercial = "non-commercial"
    """
    Reuse for non-commercial or academic purposes only. CC BY-NC, CC BY-NC-SA, and academic-use licenses.
    """
    no_derivatives = "no derivatives"
    """
    Redistribution without modification only. CC BY-ND and CC BY-NC-ND.
    """
    custom = "custom"
    """
    Bespoke terms that could not be placed on the ladder: terms of use, subscriptions, controlled access, and mixed or varying licenses. Ranked most restrictive because the terms must be read before any reuse.
    """


class CompressionEnum(str, Enum):
    """
    The type of compression used with a product.
    """
    gpickle = "gpickle"
    """
    The gpickle format, or the output of pickling a NetworkX graph object. This file ends in .gpickle.
    """
    gzip = "gzip"
    """
    The gzip compression algorithm. This file ends in .gz.
    """
    pickle = "pickle"
    """
    The pickle format, or the output of pickling a Python object. This file ends in .pkl or .pickle.
    """
    tar = "tar"
    """
    The tar archive format. This file ends in .tar.
    """
    targz = "targz"
    """
    A tar archive that is also gzip compressed. This file ends in .tar.gz.
    """
    rar = "rar"
    """
    The rar archive format. This file ends in .rar.
    """
    zip = "zip"
    """
    The zip archive format. This file ends in .zip.
    """
    number_7z = "7z"
    """
    The 7z archive format. This file ends in .7z.
    """
    other = "other"
    """
    Another compression format not defined here.
    """


class ContactTypeEnum(str, Enum):
    """
    The type of contact detail.
    """
    email = "email"
    """
    An email address for the contact.
    """
    github = "github"
    """
    A GitHub username for the contact.
    """
    url = "url"
    """
    A URL for the contact. For an individual, this may be a profile on an official website. For an organization, this may be a link to the organization's site or a documentation landing page.
    """
    other = "other"
    """
    Another type of contact detail not defined here.
    """


class DomainEnum(str, Enum):
    """
    A domain that a resource is relevant to. Each domain maps, where possible, to a concept in an external controlled vocabulary (Medical Subject Headings, MeSH; the NCI Thesaurus, NCIT; or EDAM) via the permissible value's `meaning`. Domains form a two-level hierarchy. A specific domain names its broader domain with `is_a`, and a resource that lists a specific domain also lists the broader one.
    """
    adverse_outcome_pathways = "adverse outcome pathways"
    """
    Adverse outcome pathways linking molecular initiating events to adverse outcomes.
    """
    aging = "aging"
    """
    Aging and longevity, including cellular senescence.
    """
    agriculture = "agriculture"
    """
    The agricultural and food sciences, including crop and animal production, plant science, and food production, processing, and preservation.
    """
    air_pollution = "air pollution"
    """
    Air quality and emissions to air.
    """
    anatomy_and_development = "anatomy and development"
    """
    The anatomy and development of organisms, including their structure, morphology, and developmental biology.
    """
    biodiversity = "biodiversity"
    """
    The variety of life, including species occurrence, conservation status, and invasive species.
    """
    biological_systems = "biological systems"
    """
    The biological sciences broadly, including cellular and molecular biology and other biological disciplines not better described by a more specific domain.
    """
    biomedical = "biomedical"
    """
    The biomedical sciences broadly, spanning the study of biological systems in the context of health and disease. Use a more specific domain (e.g., clinical) where one applies.
    """
    cancer = "cancer"
    """
    Cancer and other neoplasms, including tumor genomics, cancer cell lines, oncology treatment, and cancer registries.
    """
    cardiovascular_disease = "cardiovascular disease"
    """
    Diseases of the heart and blood vessels, including hypertension.
    """
    cell_biology = "cell biology"
    """
    Cells and cell types, including cell lines, cell markers, and subcellular structures.
    """
    cheminformatics = "cheminformatics"
    """
    Computational representation, identification, and classification of chemical structures.
    """
    chemistry_and_biochemistry = "chemistry and biochemistry"
    """
    The chemical and biochemical sciences, including the structure, properties, and reactions of chemical compounds.
    """
    climate = "climate"
    """
    Climate and climate change, including climate models and drought.
    """
    clinical = "clinical"
    """
    The clinical sciences concerned with the care of patients, including clinical trials, patient data, and diagnosis and treatment of disease.
    """
    clinical_coding = "clinical coding"
    """
    Clinical terminologies and code sets for diagnoses, procedures, observations, and medications.
    """
    clinical_trials = "clinical trials"
    """
    Clinical trials, including trial registries and the data standards used to report them.
    """
    criminal_justice = "criminal justice"
    """
    Crime, courts, and the justice system, including crime reporting and court records.
    """
    diabetes_mellitus = "diabetes mellitus"
    """
    Diabetes mellitus, including type 1 and type 2 diabetes and the pancreatic islet biology that underlies them.
    """
    disasters = "disasters"
    """
    Disasters and emergencies, including disaster declarations, humanitarian response, and critical infrastructure.
    """
    disease_registries = "disease registries"
    """
    Population-based registries of disease cases, such as cancer registries.
    """
    domestic_animals = "domestic animals"
    """
    Domestic animals, including companion animals and livestock breeds.
    """
    drug_discovery = "drug discovery"
    """
    The process of identifying and developing new candidate medications, including target identification, validation, and compound screening.
    """
    drug_interactions = "drug interactions"
    """
    Interactions between drugs and between drugs and foods or natural products.
    """
    drug_repositioning = "drug repositioning"
    """
    The discovery of new indications for existing drugs, including computational repurposing methods and their benchmarks.
    """
    ecology = "ecology"
    """
    The interactions of organisms with each other and their environment, including ecological networks.
    """
    electronic_health_records = "electronic health records"
    """
    Electronic health records and observational health data derived from them.
    """
    environment = "environment"
    """
    The environment and ecosystems, including ecology and environmental health.
    """
    environmental_exposure = "environmental exposure"
    """
    Exposure of people and organisms to environmental agents and the health effects of those exposures.
    """
    enzymes = "enzymes"
    """
    Enzymes, including their classification, reactions, and catalytic mechanisms.
    """
    epidemiology = "epidemiology"
    """
    The distribution and determinants of disease in populations, including disease surveillance and outbreaks.
    """
    epigenomics = "epigenomics"
    """
    Genome-wide chromatin state and organization, including chromatin conformation and regulatory element annotation.
    """
    food = "food"
    """
    Foods, their composition, and their relationship to diet and health.
    """
    gene_expression_profiling = "gene expression profiling"
    """
    Measurement of gene expression across tissues, cells, and conditions, including transcriptomic signatures.
    """
    gene_regulation = "gene regulation"
    """
    The regulation of gene expression, including transcription factors, their binding sites, promoters, and enhancers.
    """
    general = "general"
    """
    A general domain, not specific to any other category. It concerns resources that are broadly applicable across multiple domains, including upper-level and cross-domain resources.
    """
    genetic_variation = "genetic variation"
    """
    Germline and somatic genetic variants, including their frequencies, effects, and clinical interpretation.
    """
    genome_wide_association_studies = "genome-wide association studies"
    """
    Genome-wide association studies and related statistical genetics, including QTL and Mendelian randomization analyses.
    """
    genomics = "genomics"
    """
    The study of genomes, including genome structure, evolution, function, mapping, and editing.
    """
    geographic_information_systems = "geographic information systems"
    """
    Geospatial data, including place names, administrative boundaries, and infrastructure maps.
    """
    glycomics = "glycomics"
    """
    The study of glycans and glycoconjugates.
    """
    high_throughput_screening = "high-throughput screening"
    """
    Large-scale screening of chemical or genetic perturbations, including cell line sensitivity and perturbation profiling.
    """
    host_pathogen_interactions = "host-pathogen interactions"
    """
    Interactions between pathogens and their hosts, including pathogen genomics and virulence.
    """
    human_populations = "human populations"
    """
    Human population groups, including ancestry, ethnicity, and demographic groups.
    """
    humanities_and_cultural_heritage = "humanities and cultural heritage"
    """
    The humanities and the cultural heritage domain, including art history, architecture, musicology, media and performing arts, archaeology, and history, along with the collections, archives, and museum holdings that document them.
    """
    immunology = "immunology"
    """
    The study of the immune system, including its structure and function, disorders, and therapeutic applications.
    """
    infectious_disease = "infectious disease"
    """
    Infectious diseases, including their pathogens, transmission, epidemiology, diagnosis, and treatment.
    """
    information_technology = "information technology"
    """
    The information technology and informatics sciences, including software, computational methods, simulation and modeling, and digital health technologies.
    """
    insects = "insects"
    """
    Insects, including their anatomy, behavior, and genomics.
    """
    literature = "literature"
    """
    The literature and publications of a domain.
    """
    machine_learning = "machine learning"
    """
    Machine learning and artificial intelligence, including AI-ready data and models.
    """
    medical_imaging = "medical imaging"
    """
    Techniques and processes for creating visual representations of the interior of a body for clinical analysis and medical intervention.
    """
    mental_disorders = "mental disorders"
    """
    Mental and psychiatric disorders, including substance use disorders.
    """
    metabolism = "metabolism"
    """
    Metabolic pathways and genome-scale metabolic network reconstructions.
    """
    metabolomics = "metabolomics"
    """
    The large-scale study of metabolites and lipids, including mass spectrometry and NMR data.
    """
    metadata = "metadata"
    """
    Metadata vocabularies and standards for describing resources, datasets, and provenance.
    """
    microbiology = "microbiology"
    """
    The microbiological sciences, including the study of microbial communities (microbiomes) and their influence on hosts and environments.
    """
    microbiome = "microbiome"
    """
    Microbial communities, including host-associated microbiomes and metagenomes.
    """
    model_organisms = "model organisms"
    """
    Model organisms and the databases that serve their research communities.
    """
    molecular_evolution = "molecular evolution"
    """
    The evolution of genes and proteins, including orthology, gene families, and comparative analysis.
    """
    natural_language_processing = "natural language processing"
    """
    Text mining and natural language processing of the literature, including text-mined knowledge graphs and annotated corpora.
    """
    natural_products = "natural products"
    """
    Compounds derived from plants, microorganisms, or animals, including traditional medicines.
    """
    neurodegenerative_disease = "neurodegenerative disease"
    """
    Neurodegenerative diseases, including Alzheimer disease and related dementias.
    """
    neuroscience = "neuroscience"
    """
    The scientific study of the nervous system, including brain structure, function, and disorders.
    """
    non_coding_RNA = "non-coding RNA"
    """
    RNAs that are not translated into protein, including microRNAs, long non-coding RNAs, and ribosomal and transfer RNAs.
    """
    nutrition = "nutrition"
    """
    The nutritional sciences, including diet and metabolomics.
    """
    organisms = "organisms"
    """
    Specific organisms or taxa.
    """
    other = "other"
    """
    Another domain not defined here.
    """
    pathways = "pathways"
    """
    Biological pathways, including metabolic, signaling, and regulatory networks that control cellular processes.
    """
    pharmacogenomics = "pharmacogenomics"
    """
    The influence of genetic variation on drug response.
    """
    pharmacology = "pharmacology"
    """
    The study of how drugs interact with biological systems, including drug discovery, development, and therapeutic uses.
    """
    pharmacovigilance = "pharmacovigilance"
    """
    The monitoring of drug and device safety, including adverse event reports and side effects.
    """
    phenotype = "phenotype"
    """
    The phenotypes of organisms.
    """
    plants = "plants"
    """
    Plants, including crops and their anatomy, traits, and genomics.
    """
    population_genetics = "population genetics"
    """
    Genetic variation within and between populations, including human ancestry.
    """
    post_translational_modification = "post-translational modification"
    """
    Post-translational modifications of proteins, such as phosphorylation.
    """
    precision_medicine = "precision medicine"
    """
    An approach to disease treatment and prevention that takes into account individual variability in genes, environment, and lifestyle.
    """
    protein_domains = "protein domains"
    """
    Protein families, domains, and functional sites.
    """
    protein_interactions = "protein interactions"
    """
    Physical interactions between proteins, including protein complexes.
    """
    protein_structure = "protein structure"
    """
    The three-dimensional structure of proteins, whether determined experimentally or predicted.
    """
    proteomics = "proteomics"
    """
    The large-scale study of proteins, their structures, functions, and interactions.
    """
    public_health = "public health"
    """
    The science of protecting and improving the health of people and their communities, including epidemiology, population health, and the social determinants of health.
    """
    rare_disease = "rare disease"
    """
    Rare diseases, including rare Mendelian and other genetic disorders, their phenotypes, genes, and treatments.
    """
    research_funding = "research funding"
    """
    The funding and administration of research, including research projects, grants and their payments, funding programmes, the organizations that fund or carry out research, and the outputs attributed to that funding.
    """
    scholarly_communication = "scholarly communication"
    """
    Scholarly publications and their metadata, including citations, authors, and research contributions.
    """
    signal_transduction = "signal transduction"
    """
    Signaling pathways and networks that transmit signals within and between cells.
    """
    single_cell_analysis = "single-cell analysis"
    """
    Data and methods that measure molecules in individual cells, including single-cell and spatial atlases.
    """
    social_determinants_of_health = "social determinants of health"
    """
    The social and economic conditions that shape health, including housing, income, services, and rurality.
    """
    software = "software"
    """
    Software, including package registries, software supply chains, and vulnerabilities.
    """
    sustainability = "sustainability"
    """
    Sustainability and environmental, social, and governance (ESG) reporting.
    """
    systems_biology = "systems biology"
    """
    The computational and mathematical analysis of complex biological systems and their interactions.
    """
    taxonomy = "taxonomy"
    """
    The naming and classification of organisms and the relationships among taxa.
    """
    toxicology = "toxicology"
    """
    The study of the adverse effects of chemicals on living organisms.
    """
    transportation = "transportation"
    """
    Transportation and transport infrastructure, including railway, road, air, and maritime networks, the assets and parameters that describe them, and the movement of people and goods over them.
    """
    vaccines = "vaccines"
    """
    Vaccines and vaccination, including vaccine adverse events.
    """
    water_resources = "water resources"
    """
    Surface water, groundwater, drinking water, and hydrology.
    """
    wildfires = "wildfires"
    """
    Wildfires and their burn severity and smoke.
    """
    stub = "stub"
    """
    This is not a domain, but rather a category for resources that are not yet categorized and exist only as a placeholder.
    """


class StandardEnum(str, Enum):
    """
    The standard or standards that a product conforms to. These are not serializations, but rather the higher-level frameworks that the product is built on.
    """
    biolink = "biolink"
    """
    The Biolink Model, a standard for representing biological entities and relationships.
    """
    kghub = "kghub"
    """
    The KG-Hub standard, which is a general-purpose knowledge graph standard.
    """


class TagEnum(str, Enum):
    """
    General-purpose tags that can be associated with resources.
    """
    biopragmatics = "biopragmatics"
    """
    A resource or product aggregated by the BioPragmatics project.
    """
    core = "core"
    """
    A core KG-Hub resource.
    """
    translator = "translator"
    """
    A resource used by the NCATS Translator program.
    """


class UsageEnum(str, Enum):
    """
    The type of usage of a resource.
    """
    actual = "actual"
    """
    The resource is actually used in the specified way.
    """
    experimental = "experimental"
    """
    The resource is used in the specified way for experimental purposes.
    """
    theoretical = "theoretical"
    """
    The resource is not used in the specified way, but it could be.
    """
    other = "other"
    """
    The resource is used in a way not defined here.
    """


class CollectionEnum(str, Enum):
    """
    Specific collections for grouping KG-Registry entries.
    """
    aop = "aop"
    """
    This entity incorporates the Adverse Outcome Pathways (AOP) framework in some manner.
    """
    ber = "ber"
    """
    A resource or product relevant to the US Department of Energy Biological and Environmental Research (BER) program.
    """
    omop = "omop"
    """
    This entity is part of the OMOP Common Data Model ecosystem, including vocabularies and related standards used in OHDSI workflows.
    """
    translator = "translator"
    """
    This entity is part of those developed and used by the NCATS Biomedical Translator program.
    """
    obo_foundry = "obo-foundry"
    """
    This entity is an ontology from the OBO Foundry, a collaborative effort to create reference ontologies in the biomedical domain.
    """
    okn = "okn"
    """
    This entity is part of the Prototype Open Knowledge Network (OKN), a knowledge graph network supported by the National Science Foundation (NSF).
    """
    nams = "nams"
    """
    This entity provides data, models, or methods for New Approach Methodologies (NAMs), such as in vitro, in chemico, in silico, organoid, and microphysiological approaches, including resources supporting their development, validation, and regulatory use.
    """



class NamedThing(ConfiguredBaseModel):
    """
    A generic grouping for any identifiable entity
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'schema:Thing',
         'from_schema': 'https://w3id.org/knowledge-graph-hub/kg_registry_schema'})

    id: str = Field(default=..., description="""The identifier of an entity. This is used to identify it within the registry. It is a KG-Registry page key, not a CURIE prefix or namespace for the entity's own identifiers, and need not match prefixes used by other registries (see semantic_farm_prefixes).""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization'], 'slot_uri': 'dcterms:identifier'} })
    category: Optional[str] = Field(default=None, description="""The category of the entity. This should be identical to its class name.""", json_schema_extra = { "linkml_meta": {'domain': 'NamedThing', 'domain_of': ['NamedThing', 'Contact'], 'is_a': 'type'} })
    warnings: Optional[list[str]] = Field(default=None, description="""A list of warnings about an item to be displayed in the interface. These should primarily warn users about unavailable resources, broken links, and other obstacles to using a resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    collection: Optional[list[CollectionEnum]] = Field(default=None, description="""A collection of entries in the registry. This is used to group related entries together. This is multivalued to allow for multiple collections.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    layout: Optional[str] = Field(default=None, description="""The layout of the entity. This is used to determine how to display the entity in the web interface. For resources, this is generally 'resource_detail'. For products, this is generally 'product_detail'. If a value for this slot is not specified, pages won't contain anything from their header metadata.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    creation_date: Optional[datetime ] = Field(default=None, description="""The date the entry was created. This is used to determine the age of the entity. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    last_modified_date: Optional[datetime ] = Field(default=None, description="""The date the entry was last modified. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })


class Registry(ConfiguredBaseModel):
    """
    A registry of knowledge graphs and their components.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/knowledge-graph-hub/kg_registry_schema'})

    resources: Optional[list[Resource]] = Field(default=None, description="""A list of entries in the registry.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Registry']} })


class Contact(ConfiguredBaseModel):
    """
    A contact point for a resource or product, or a curator of a resource or product.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/knowledge-graph-hub/kg_registry_schema'})

    category: Optional[str] = Field(default=None, description="""The category of the entity. This should be identical to its class name.""", json_schema_extra = { "linkml_meta": {'domain': 'NamedThing', 'domain_of': ['NamedThing', 'Contact'], 'is_a': 'type'} })
    contact_details: Optional[list[ContactDetails]] = Field(default=None, description="""A field for contact details, including email, GitHub, and contact-specific URLs.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Contact']} })


class Resource(NamedThing):
    """
    A top-level class for all resources in the knowledge graph registry. Each resource may have multiple products or representations, but they will all be considered part of a the same parent resource.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'close_mappings': ['schema:CreativeWork'],
         'from_schema': 'https://w3id.org/knowledge-graph-hub/kg_registry_schema',
         'slot_usage': {'layout': {'name': 'layout', 'required': True}}})

    activity_status: Optional[ActivityStatusEnum] = Field(default=None, description="""The status of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    use_instead: Optional[list[str]] = Field(default=None, description="""The identifier(s) of one or more other KG-Registry Resources that should be used in place of this one. This is intended for resources that are no longer active (e.g., inactive, orphaned, or unresponsive) and have a clear replacement, such as when a newer resource is meant to supersede an older one or when the resource has been subsumed by another. Each value should be a KG-Registry Resource ID.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    name: str = Field(default=..., description="""The human-readable name of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    description: Optional[str] = Field(default=None, description="""A description of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product', 'Organization', 'Usage']} })
    homepage_url: Optional[str] = Field(default=None, description="""The primary URL of the resource. This may be a link to download a specific file, a base URL to an API, or a link to a graphical interface, but it should preferentially be the main page documenting the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Organization']} })
    repository: Optional[str] = Field(default=None, description="""A main version control repository for the resource. Specific products may have their own repositories.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    license: Optional[License] = Field(default=None, description="""The license of the resource. Individual products may have their own licenses. For KnowledgeGraph and Aggregator resources that declare no license, the build process fills this in with the most restrictive license among the resource's sources and marks it with a status of inferred. See the status, inferred_from, and unresolved_sources fields of License.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    version: Optional[str] = Field(default=None, description="""The version of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'StandardCompatibility'],
         'exact_mappings': ['schema:version', 'dcterms:hasVersion']} })
    language: Optional[str] = Field(default=None, description="""The human language of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    contacts: Optional[list[Contact]] = Field(default=None, description="""The contact point(s) for the resource. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    curators: Optional[list[Contact]] = Field(default=None, description="""The curator(s) of the resource. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    products: Optional[list[Product]] = Field(default=None, description="""The products or representations of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    domains: list[DomainEnum] = Field(default=..., description="""The domain(s) that the resource is relevant to.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    tags: Optional[list[TagEnum]] = Field(default=None, description="""Tags associated with the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    funding: Optional[list[str]] = Field(default=None, description="""The funding source(s) for the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    publications: Optional[list[Publication]] = Field(default=None, description="""Publications associated with the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Usage']} })
    usages: Optional[list[Usage]] = Field(default=None, description="""The usage(s) of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    fairsharing_id: Optional[str] = Field(default=None, description="""The FAIRsharing ID of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    infores_id: Optional[str] = Field(default=None, description="""The Infores ID of the resource. Do not include the 'infores' prefix.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    rrid: Optional[str] = Field(default=None, description="""The SciCrunch Research Resource Identifier (RRID) of the resource. Do not include the 'RRID:' prefix (e.g. use 'SCR_005065').""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    semantic_farm_prefixes: Optional[list[str]] = Field(default=None, description="""Prefixes registered for the resource in the Semantic Farm registry (https://semantic.farm/registry/), which currently shares its prefixes with the Bioregistry. A resource may have several, e.g. one per identifier space. Use the registry key exactly, without a trailing colon (e.g. 'ctd.gene').""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    taxon: Optional[list[str]] = Field(default=None, description="""The taxon or taxa that the resource is relevant to. This is preferably an NCBI Taxonomy identifier, in CURIE format.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    synonyms: Optional[list[str]] = Field(default=None, description="""A list of synonyms for the resource. These may include acronyms, abbreviations, or other alternate names for the resource. They are not necessarily unique across resources.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    id: str = Field(default=..., description="""The identifier of an entity. This is used to identify it within the registry. It is a KG-Registry page key, not a CURIE prefix or namespace for the entity's own identifiers, and need not match prefixes used by other registries (see semantic_farm_prefixes).""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization'], 'slot_uri': 'dcterms:identifier'} })
    category: Optional[str] = Field(default=None, description="""The category of the entity. This should be identical to its class name.""", json_schema_extra = { "linkml_meta": {'domain': 'NamedThing', 'domain_of': ['NamedThing', 'Contact'], 'is_a': 'type'} })
    warnings: Optional[list[str]] = Field(default=None, description="""A list of warnings about an item to be displayed in the interface. These should primarily warn users about unavailable resources, broken links, and other obstacles to using a resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    collection: Optional[list[CollectionEnum]] = Field(default=None, description="""A collection of entries in the registry. This is used to group related entries together. This is multivalued to allow for multiple collections.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    layout: str = Field(default=..., description="""The layout of the entity. This is used to determine how to display the entity in the web interface. For resources, this is generally 'resource_detail'. For products, this is generally 'product_detail'. If a value for this slot is not specified, pages won't contain anything from their header metadata.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    creation_date: Optional[datetime ] = Field(default=None, description="""The date the entry was created. This is used to determine the age of the entity. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    last_modified_date: Optional[datetime ] = Field(default=None, description="""The date the entry was last modified. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })

    @field_validator('rrid')
    def pattern_rrid(cls, v):
        pattern=re.compile(r"^[A-Za-z]+_[A-Za-z0-9_.-]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid rrid format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid rrid format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('semantic_farm_prefixes')
    def pattern_semantic_farm_prefixes(cls, v):
        pattern=re.compile(r"^[a-z0-9_][a-z0-9_.-]*$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid semantic_farm_prefixes format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid semantic_farm_prefixes format: {v}"
            raise ValueError(err_msg)
        return v


class KnowledgeGraph(Resource):
    """
    A knowledge graph resource. This is any heterogeneous collection of data that is represented as nodes (entities) and edges (relationships) between them. The nodes and edges may have attributes associated with them. This is not identical to the graph *product*, as a single KnowledgeGraph may have multiple products or representations.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'aliases': ['kg', 'heterogeneous graph'],
         'from_schema': 'https://w3id.org/knowledge-graph-hub/kg_registry_schema'})

    creator: Optional[str] = Field(default=None, description="""The person or organization responsible for creating the knowledge graph.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KnowledgeGraph']} })
    date_created: Optional[str] = Field(default=None, description="""The date the knowledge graph was created.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KnowledgeGraph']} })
    date_modified: Optional[str] = Field(default=None, description="""The date the knowledge graph was last modified.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KnowledgeGraph']} })
    contributors: Optional[str] = Field(default=None, description="""Contributors to the knowledge graph.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KnowledgeGraph']} })
    components: Optional[list[str]] = Field(default=None, description="""The components of the knowledge graph.""", json_schema_extra = { "linkml_meta": {'domain_of': ['KnowledgeGraph']} })
    activity_status: Optional[ActivityStatusEnum] = Field(default=None, description="""The status of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    use_instead: Optional[list[str]] = Field(default=None, description="""The identifier(s) of one or more other KG-Registry Resources that should be used in place of this one. This is intended for resources that are no longer active (e.g., inactive, orphaned, or unresponsive) and have a clear replacement, such as when a newer resource is meant to supersede an older one or when the resource has been subsumed by another. Each value should be a KG-Registry Resource ID.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    name: str = Field(default=..., description="""The human-readable name of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    description: Optional[str] = Field(default=None, description="""A description of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product', 'Organization', 'Usage']} })
    homepage_url: Optional[str] = Field(default=None, description="""The primary URL of the resource. This may be a link to download a specific file, a base URL to an API, or a link to a graphical interface, but it should preferentially be the main page documenting the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Organization']} })
    repository: Optional[str] = Field(default=None, description="""A main version control repository for the resource. Specific products may have their own repositories.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    license: Optional[License] = Field(default=None, description="""The license of the resource. Individual products may have their own licenses. For KnowledgeGraph and Aggregator resources that declare no license, the build process fills this in with the most restrictive license among the resource's sources and marks it with a status of inferred. See the status, inferred_from, and unresolved_sources fields of License.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    version: Optional[str] = Field(default=None, description="""The version of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'StandardCompatibility'],
         'exact_mappings': ['schema:version', 'dcterms:hasVersion']} })
    language: Optional[str] = Field(default=None, description="""The human language of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    contacts: Optional[list[Contact]] = Field(default=None, description="""The contact point(s) for the resource. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    curators: Optional[list[Contact]] = Field(default=None, description="""The curator(s) of the resource. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    products: Optional[list[Product]] = Field(default=None, description="""The products or representations of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    domains: list[DomainEnum] = Field(default=..., description="""The domain(s) that the resource is relevant to.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    tags: Optional[list[TagEnum]] = Field(default=None, description="""Tags associated with the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    funding: Optional[list[str]] = Field(default=None, description="""The funding source(s) for the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    publications: Optional[list[Publication]] = Field(default=None, description="""Publications associated with the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Usage']} })
    usages: Optional[list[Usage]] = Field(default=None, description="""The usage(s) of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    fairsharing_id: Optional[str] = Field(default=None, description="""The FAIRsharing ID of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    infores_id: Optional[str] = Field(default=None, description="""The Infores ID of the resource. Do not include the 'infores' prefix.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    rrid: Optional[str] = Field(default=None, description="""The SciCrunch Research Resource Identifier (RRID) of the resource. Do not include the 'RRID:' prefix (e.g. use 'SCR_005065').""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    semantic_farm_prefixes: Optional[list[str]] = Field(default=None, description="""Prefixes registered for the resource in the Semantic Farm registry (https://semantic.farm/registry/), which currently shares its prefixes with the Bioregistry. A resource may have several, e.g. one per identifier space. Use the registry key exactly, without a trailing colon (e.g. 'ctd.gene').""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    taxon: Optional[list[str]] = Field(default=None, description="""The taxon or taxa that the resource is relevant to. This is preferably an NCBI Taxonomy identifier, in CURIE format.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    synonyms: Optional[list[str]] = Field(default=None, description="""A list of synonyms for the resource. These may include acronyms, abbreviations, or other alternate names for the resource. They are not necessarily unique across resources.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    id: str = Field(default=..., description="""The identifier of an entity. This is used to identify it within the registry. It is a KG-Registry page key, not a CURIE prefix or namespace for the entity's own identifiers, and need not match prefixes used by other registries (see semantic_farm_prefixes).""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization'], 'slot_uri': 'dcterms:identifier'} })
    category: Optional[str] = Field(default=None, description="""The category of the entity. This should be identical to its class name.""", json_schema_extra = { "linkml_meta": {'domain': 'NamedThing', 'domain_of': ['NamedThing', 'Contact'], 'is_a': 'type'} })
    warnings: Optional[list[str]] = Field(default=None, description="""A list of warnings about an item to be displayed in the interface. These should primarily warn users about unavailable resources, broken links, and other obstacles to using a resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    collection: Optional[list[CollectionEnum]] = Field(default=None, description="""A collection of entries in the registry. This is used to group related entries together. This is multivalued to allow for multiple collections.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    layout: str = Field(default=..., description="""The layout of the entity. This is used to determine how to display the entity in the web interface. For resources, this is generally 'resource_detail'. For products, this is generally 'product_detail'. If a value for this slot is not specified, pages won't contain anything from their header metadata.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    creation_date: Optional[datetime ] = Field(default=None, description="""The date the entry was created. This is used to determine the age of the entity. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    last_modified_date: Optional[datetime ] = Field(default=None, description="""The date the entry was last modified. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })

    @field_validator('rrid')
    def pattern_rrid(cls, v):
        pattern=re.compile(r"^[A-Za-z]+_[A-Za-z0-9_.-]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid rrid format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid rrid format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('semantic_farm_prefixes')
    def pattern_semantic_farm_prefixes(cls, v):
        pattern=re.compile(r"^[a-z0-9_][a-z0-9_.-]*$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid semantic_farm_prefixes format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid semantic_farm_prefixes format: {v}"
            raise ValueError(err_msg)
        return v


class DataSource(Resource):
    """
    A data source. One data source may have multiple products.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/knowledge-graph-hub/kg_registry_schema'})

    activity_status: Optional[ActivityStatusEnum] = Field(default=None, description="""The status of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    use_instead: Optional[list[str]] = Field(default=None, description="""The identifier(s) of one or more other KG-Registry Resources that should be used in place of this one. This is intended for resources that are no longer active (e.g., inactive, orphaned, or unresponsive) and have a clear replacement, such as when a newer resource is meant to supersede an older one or when the resource has been subsumed by another. Each value should be a KG-Registry Resource ID.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    name: str = Field(default=..., description="""The human-readable name of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    description: Optional[str] = Field(default=None, description="""A description of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product', 'Organization', 'Usage']} })
    homepage_url: Optional[str] = Field(default=None, description="""The primary URL of the resource. This may be a link to download a specific file, a base URL to an API, or a link to a graphical interface, but it should preferentially be the main page documenting the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Organization']} })
    repository: Optional[str] = Field(default=None, description="""A main version control repository for the resource. Specific products may have their own repositories.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    license: Optional[License] = Field(default=None, description="""The license of the resource. Individual products may have their own licenses. For KnowledgeGraph and Aggregator resources that declare no license, the build process fills this in with the most restrictive license among the resource's sources and marks it with a status of inferred. See the status, inferred_from, and unresolved_sources fields of License.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    version: Optional[str] = Field(default=None, description="""The version of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'StandardCompatibility'],
         'exact_mappings': ['schema:version', 'dcterms:hasVersion']} })
    language: Optional[str] = Field(default=None, description="""The human language of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    contacts: Optional[list[Contact]] = Field(default=None, description="""The contact point(s) for the resource. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    curators: Optional[list[Contact]] = Field(default=None, description="""The curator(s) of the resource. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    products: Optional[list[Product]] = Field(default=None, description="""The products or representations of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    domains: list[DomainEnum] = Field(default=..., description="""The domain(s) that the resource is relevant to.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    tags: Optional[list[TagEnum]] = Field(default=None, description="""Tags associated with the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    funding: Optional[list[str]] = Field(default=None, description="""The funding source(s) for the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    publications: Optional[list[Publication]] = Field(default=None, description="""Publications associated with the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Usage']} })
    usages: Optional[list[Usage]] = Field(default=None, description="""The usage(s) of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    fairsharing_id: Optional[str] = Field(default=None, description="""The FAIRsharing ID of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    infores_id: Optional[str] = Field(default=None, description="""The Infores ID of the resource. Do not include the 'infores' prefix.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    rrid: Optional[str] = Field(default=None, description="""The SciCrunch Research Resource Identifier (RRID) of the resource. Do not include the 'RRID:' prefix (e.g. use 'SCR_005065').""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    semantic_farm_prefixes: Optional[list[str]] = Field(default=None, description="""Prefixes registered for the resource in the Semantic Farm registry (https://semantic.farm/registry/), which currently shares its prefixes with the Bioregistry. A resource may have several, e.g. one per identifier space. Use the registry key exactly, without a trailing colon (e.g. 'ctd.gene').""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    taxon: Optional[list[str]] = Field(default=None, description="""The taxon or taxa that the resource is relevant to. This is preferably an NCBI Taxonomy identifier, in CURIE format.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    synonyms: Optional[list[str]] = Field(default=None, description="""A list of synonyms for the resource. These may include acronyms, abbreviations, or other alternate names for the resource. They are not necessarily unique across resources.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    id: str = Field(default=..., description="""The identifier of an entity. This is used to identify it within the registry. It is a KG-Registry page key, not a CURIE prefix or namespace for the entity's own identifiers, and need not match prefixes used by other registries (see semantic_farm_prefixes).""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization'], 'slot_uri': 'dcterms:identifier'} })
    category: Optional[str] = Field(default=None, description="""The category of the entity. This should be identical to its class name.""", json_schema_extra = { "linkml_meta": {'domain': 'NamedThing', 'domain_of': ['NamedThing', 'Contact'], 'is_a': 'type'} })
    warnings: Optional[list[str]] = Field(default=None, description="""A list of warnings about an item to be displayed in the interface. These should primarily warn users about unavailable resources, broken links, and other obstacles to using a resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    collection: Optional[list[CollectionEnum]] = Field(default=None, description="""A collection of entries in the registry. This is used to group related entries together. This is multivalued to allow for multiple collections.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    layout: str = Field(default=..., description="""The layout of the entity. This is used to determine how to display the entity in the web interface. For resources, this is generally 'resource_detail'. For products, this is generally 'product_detail'. If a value for this slot is not specified, pages won't contain anything from their header metadata.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    creation_date: Optional[datetime ] = Field(default=None, description="""The date the entry was created. This is used to determine the age of the entity. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    last_modified_date: Optional[datetime ] = Field(default=None, description="""The date the entry was last modified. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })

    @field_validator('rrid')
    def pattern_rrid(cls, v):
        pattern=re.compile(r"^[A-Za-z]+_[A-Za-z0-9_.-]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid rrid format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid rrid format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('semantic_farm_prefixes')
    def pattern_semantic_farm_prefixes(cls, v):
        pattern=re.compile(r"^[a-z0-9_][a-z0-9_.-]*$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid semantic_farm_prefixes format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid semantic_farm_prefixes format: {v}"
            raise ValueError(err_msg)
        return v


class DataModel(Resource):
    """
    A data model is a formal representation of concepts and relationships within a specific domain. It defines the structure and organization of data, including entities, attributes, and relationships. May be used in construction of a knowledge graph.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/knowledge-graph-hub/kg_registry_schema'})

    activity_status: Optional[ActivityStatusEnum] = Field(default=None, description="""The status of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    use_instead: Optional[list[str]] = Field(default=None, description="""The identifier(s) of one or more other KG-Registry Resources that should be used in place of this one. This is intended for resources that are no longer active (e.g., inactive, orphaned, or unresponsive) and have a clear replacement, such as when a newer resource is meant to supersede an older one or when the resource has been subsumed by another. Each value should be a KG-Registry Resource ID.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    name: str = Field(default=..., description="""The human-readable name of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    description: Optional[str] = Field(default=None, description="""A description of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product', 'Organization', 'Usage']} })
    homepage_url: Optional[str] = Field(default=None, description="""The primary URL of the resource. This may be a link to download a specific file, a base URL to an API, or a link to a graphical interface, but it should preferentially be the main page documenting the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Organization']} })
    repository: Optional[str] = Field(default=None, description="""A main version control repository for the resource. Specific products may have their own repositories.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    license: Optional[License] = Field(default=None, description="""The license of the resource. Individual products may have their own licenses. For KnowledgeGraph and Aggregator resources that declare no license, the build process fills this in with the most restrictive license among the resource's sources and marks it with a status of inferred. See the status, inferred_from, and unresolved_sources fields of License.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    version: Optional[str] = Field(default=None, description="""The version of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'StandardCompatibility'],
         'exact_mappings': ['schema:version', 'dcterms:hasVersion']} })
    language: Optional[str] = Field(default=None, description="""The human language of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    contacts: Optional[list[Contact]] = Field(default=None, description="""The contact point(s) for the resource. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    curators: Optional[list[Contact]] = Field(default=None, description="""The curator(s) of the resource. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    products: Optional[list[Product]] = Field(default=None, description="""The products or representations of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    domains: list[DomainEnum] = Field(default=..., description="""The domain(s) that the resource is relevant to.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    tags: Optional[list[TagEnum]] = Field(default=None, description="""Tags associated with the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    funding: Optional[list[str]] = Field(default=None, description="""The funding source(s) for the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    publications: Optional[list[Publication]] = Field(default=None, description="""Publications associated with the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Usage']} })
    usages: Optional[list[Usage]] = Field(default=None, description="""The usage(s) of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    fairsharing_id: Optional[str] = Field(default=None, description="""The FAIRsharing ID of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    infores_id: Optional[str] = Field(default=None, description="""The Infores ID of the resource. Do not include the 'infores' prefix.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    rrid: Optional[str] = Field(default=None, description="""The SciCrunch Research Resource Identifier (RRID) of the resource. Do not include the 'RRID:' prefix (e.g. use 'SCR_005065').""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    semantic_farm_prefixes: Optional[list[str]] = Field(default=None, description="""Prefixes registered for the resource in the Semantic Farm registry (https://semantic.farm/registry/), which currently shares its prefixes with the Bioregistry. A resource may have several, e.g. one per identifier space. Use the registry key exactly, without a trailing colon (e.g. 'ctd.gene').""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    taxon: Optional[list[str]] = Field(default=None, description="""The taxon or taxa that the resource is relevant to. This is preferably an NCBI Taxonomy identifier, in CURIE format.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    synonyms: Optional[list[str]] = Field(default=None, description="""A list of synonyms for the resource. These may include acronyms, abbreviations, or other alternate names for the resource. They are not necessarily unique across resources.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    id: str = Field(default=..., description="""The identifier of an entity. This is used to identify it within the registry. It is a KG-Registry page key, not a CURIE prefix or namespace for the entity's own identifiers, and need not match prefixes used by other registries (see semantic_farm_prefixes).""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization'], 'slot_uri': 'dcterms:identifier'} })
    category: Optional[str] = Field(default=None, description="""The category of the entity. This should be identical to its class name.""", json_schema_extra = { "linkml_meta": {'domain': 'NamedThing', 'domain_of': ['NamedThing', 'Contact'], 'is_a': 'type'} })
    warnings: Optional[list[str]] = Field(default=None, description="""A list of warnings about an item to be displayed in the interface. These should primarily warn users about unavailable resources, broken links, and other obstacles to using a resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    collection: Optional[list[CollectionEnum]] = Field(default=None, description="""A collection of entries in the registry. This is used to group related entries together. This is multivalued to allow for multiple collections.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    layout: str = Field(default=..., description="""The layout of the entity. This is used to determine how to display the entity in the web interface. For resources, this is generally 'resource_detail'. For products, this is generally 'product_detail'. If a value for this slot is not specified, pages won't contain anything from their header metadata.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    creation_date: Optional[datetime ] = Field(default=None, description="""The date the entry was created. This is used to determine the age of the entity. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    last_modified_date: Optional[datetime ] = Field(default=None, description="""The date the entry was last modified. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })

    @field_validator('rrid')
    def pattern_rrid(cls, v):
        pattern=re.compile(r"^[A-Za-z]+_[A-Za-z0-9_.-]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid rrid format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid rrid format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('semantic_farm_prefixes')
    def pattern_semantic_farm_prefixes(cls, v):
        pattern=re.compile(r"^[a-z0-9_][a-z0-9_.-]*$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid semantic_farm_prefixes format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid semantic_farm_prefixes format: {v}"
            raise ValueError(err_msg)
        return v


class Ontology(Resource):
    """
    An ontology is a formal representation of a set of concepts within a domain and the relationships between those concepts. It is used to reason about the properties of that domain and may be used in construction of a knowledge graph.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/knowledge-graph-hub/kg_registry_schema'})

    activity_status: Optional[ActivityStatusEnum] = Field(default=None, description="""The status of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    use_instead: Optional[list[str]] = Field(default=None, description="""The identifier(s) of one or more other KG-Registry Resources that should be used in place of this one. This is intended for resources that are no longer active (e.g., inactive, orphaned, or unresponsive) and have a clear replacement, such as when a newer resource is meant to supersede an older one or when the resource has been subsumed by another. Each value should be a KG-Registry Resource ID.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    name: str = Field(default=..., description="""The human-readable name of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    description: Optional[str] = Field(default=None, description="""A description of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product', 'Organization', 'Usage']} })
    homepage_url: Optional[str] = Field(default=None, description="""The primary URL of the resource. This may be a link to download a specific file, a base URL to an API, or a link to a graphical interface, but it should preferentially be the main page documenting the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Organization']} })
    repository: Optional[str] = Field(default=None, description="""A main version control repository for the resource. Specific products may have their own repositories.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    license: Optional[License] = Field(default=None, description="""The license of the resource. Individual products may have their own licenses. For KnowledgeGraph and Aggregator resources that declare no license, the build process fills this in with the most restrictive license among the resource's sources and marks it with a status of inferred. See the status, inferred_from, and unresolved_sources fields of License.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    version: Optional[str] = Field(default=None, description="""The version of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'StandardCompatibility'],
         'exact_mappings': ['schema:version', 'dcterms:hasVersion']} })
    language: Optional[str] = Field(default=None, description="""The human language of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    contacts: Optional[list[Contact]] = Field(default=None, description="""The contact point(s) for the resource. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    curators: Optional[list[Contact]] = Field(default=None, description="""The curator(s) of the resource. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    products: Optional[list[Product]] = Field(default=None, description="""The products or representations of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    domains: list[DomainEnum] = Field(default=..., description="""The domain(s) that the resource is relevant to.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    tags: Optional[list[TagEnum]] = Field(default=None, description="""Tags associated with the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    funding: Optional[list[str]] = Field(default=None, description="""The funding source(s) for the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    publications: Optional[list[Publication]] = Field(default=None, description="""Publications associated with the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Usage']} })
    usages: Optional[list[Usage]] = Field(default=None, description="""The usage(s) of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    fairsharing_id: Optional[str] = Field(default=None, description="""The FAIRsharing ID of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    infores_id: Optional[str] = Field(default=None, description="""The Infores ID of the resource. Do not include the 'infores' prefix.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    rrid: Optional[str] = Field(default=None, description="""The SciCrunch Research Resource Identifier (RRID) of the resource. Do not include the 'RRID:' prefix (e.g. use 'SCR_005065').""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    semantic_farm_prefixes: Optional[list[str]] = Field(default=None, description="""Prefixes registered for the resource in the Semantic Farm registry (https://semantic.farm/registry/), which currently shares its prefixes with the Bioregistry. A resource may have several, e.g. one per identifier space. Use the registry key exactly, without a trailing colon (e.g. 'ctd.gene').""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    taxon: Optional[list[str]] = Field(default=None, description="""The taxon or taxa that the resource is relevant to. This is preferably an NCBI Taxonomy identifier, in CURIE format.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    synonyms: Optional[list[str]] = Field(default=None, description="""A list of synonyms for the resource. These may include acronyms, abbreviations, or other alternate names for the resource. They are not necessarily unique across resources.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    id: str = Field(default=..., description="""The identifier of an entity. This is used to identify it within the registry. It is a KG-Registry page key, not a CURIE prefix or namespace for the entity's own identifiers, and need not match prefixes used by other registries (see semantic_farm_prefixes).""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization'], 'slot_uri': 'dcterms:identifier'} })
    category: Optional[str] = Field(default=None, description="""The category of the entity. This should be identical to its class name.""", json_schema_extra = { "linkml_meta": {'domain': 'NamedThing', 'domain_of': ['NamedThing', 'Contact'], 'is_a': 'type'} })
    warnings: Optional[list[str]] = Field(default=None, description="""A list of warnings about an item to be displayed in the interface. These should primarily warn users about unavailable resources, broken links, and other obstacles to using a resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    collection: Optional[list[CollectionEnum]] = Field(default=None, description="""A collection of entries in the registry. This is used to group related entries together. This is multivalued to allow for multiple collections.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    layout: str = Field(default=..., description="""The layout of the entity. This is used to determine how to display the entity in the web interface. For resources, this is generally 'resource_detail'. For products, this is generally 'product_detail'. If a value for this slot is not specified, pages won't contain anything from their header metadata.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    creation_date: Optional[datetime ] = Field(default=None, description="""The date the entry was created. This is used to determine the age of the entity. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    last_modified_date: Optional[datetime ] = Field(default=None, description="""The date the entry was last modified. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })

    @field_validator('rrid')
    def pattern_rrid(cls, v):
        pattern=re.compile(r"^[A-Za-z]+_[A-Za-z0-9_.-]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid rrid format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid rrid format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('semantic_farm_prefixes')
    def pattern_semantic_farm_prefixes(cls, v):
        pattern=re.compile(r"^[a-z0-9_][a-z0-9_.-]*$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid semantic_farm_prefixes format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid semantic_farm_prefixes format: {v}"
            raise ValueError(err_msg)
        return v


class Aggregator(Resource):
    """
    An aggregator of data sources. Note that this may be a data source itself, and its products may undergo changes in the process of their inclusion in the aggregator.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/knowledge-graph-hub/kg_registry_schema'})

    activity_status: Optional[ActivityStatusEnum] = Field(default=None, description="""The status of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    use_instead: Optional[list[str]] = Field(default=None, description="""The identifier(s) of one or more other KG-Registry Resources that should be used in place of this one. This is intended for resources that are no longer active (e.g., inactive, orphaned, or unresponsive) and have a clear replacement, such as when a newer resource is meant to supersede an older one or when the resource has been subsumed by another. Each value should be a KG-Registry Resource ID.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    name: str = Field(default=..., description="""The human-readable name of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    description: Optional[str] = Field(default=None, description="""A description of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product', 'Organization', 'Usage']} })
    homepage_url: Optional[str] = Field(default=None, description="""The primary URL of the resource. This may be a link to download a specific file, a base URL to an API, or a link to a graphical interface, but it should preferentially be the main page documenting the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Organization']} })
    repository: Optional[str] = Field(default=None, description="""A main version control repository for the resource. Specific products may have their own repositories.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    license: Optional[License] = Field(default=None, description="""The license of the resource. Individual products may have their own licenses. For KnowledgeGraph and Aggregator resources that declare no license, the build process fills this in with the most restrictive license among the resource's sources and marks it with a status of inferred. See the status, inferred_from, and unresolved_sources fields of License.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    version: Optional[str] = Field(default=None, description="""The version of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'StandardCompatibility'],
         'exact_mappings': ['schema:version', 'dcterms:hasVersion']} })
    language: Optional[str] = Field(default=None, description="""The human language of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    contacts: Optional[list[Contact]] = Field(default=None, description="""The contact point(s) for the resource. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    curators: Optional[list[Contact]] = Field(default=None, description="""The curator(s) of the resource. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    products: Optional[list[Product]] = Field(default=None, description="""The products or representations of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    domains: list[DomainEnum] = Field(default=..., description="""The domain(s) that the resource is relevant to.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    tags: Optional[list[TagEnum]] = Field(default=None, description="""Tags associated with the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    funding: Optional[list[str]] = Field(default=None, description="""The funding source(s) for the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    publications: Optional[list[Publication]] = Field(default=None, description="""Publications associated with the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Usage']} })
    usages: Optional[list[Usage]] = Field(default=None, description="""The usage(s) of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    fairsharing_id: Optional[str] = Field(default=None, description="""The FAIRsharing ID of the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    infores_id: Optional[str] = Field(default=None, description="""The Infores ID of the resource. Do not include the 'infores' prefix.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    rrid: Optional[str] = Field(default=None, description="""The SciCrunch Research Resource Identifier (RRID) of the resource. Do not include the 'RRID:' prefix (e.g. use 'SCR_005065').""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    semantic_farm_prefixes: Optional[list[str]] = Field(default=None, description="""Prefixes registered for the resource in the Semantic Farm registry (https://semantic.farm/registry/), which currently shares its prefixes with the Bioregistry. A resource may have several, e.g. one per identifier space. Use the registry key exactly, without a trailing colon (e.g. 'ctd.gene').""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    taxon: Optional[list[str]] = Field(default=None, description="""The taxon or taxa that the resource is relevant to. This is preferably an NCBI Taxonomy identifier, in CURIE format.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    synonyms: Optional[list[str]] = Field(default=None, description="""A list of synonyms for the resource. These may include acronyms, abbreviations, or other alternate names for the resource. They are not necessarily unique across resources.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource']} })
    id: str = Field(default=..., description="""The identifier of an entity. This is used to identify it within the registry. It is a KG-Registry page key, not a CURIE prefix or namespace for the entity's own identifiers, and need not match prefixes used by other registries (see semantic_farm_prefixes).""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization'], 'slot_uri': 'dcterms:identifier'} })
    category: Optional[str] = Field(default=None, description="""The category of the entity. This should be identical to its class name.""", json_schema_extra = { "linkml_meta": {'domain': 'NamedThing', 'domain_of': ['NamedThing', 'Contact'], 'is_a': 'type'} })
    warnings: Optional[list[str]] = Field(default=None, description="""A list of warnings about an item to be displayed in the interface. These should primarily warn users about unavailable resources, broken links, and other obstacles to using a resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    collection: Optional[list[CollectionEnum]] = Field(default=None, description="""A collection of entries in the registry. This is used to group related entries together. This is multivalued to allow for multiple collections.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    layout: str = Field(default=..., description="""The layout of the entity. This is used to determine how to display the entity in the web interface. For resources, this is generally 'resource_detail'. For products, this is generally 'product_detail'. If a value for this slot is not specified, pages won't contain anything from their header metadata.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    creation_date: Optional[datetime ] = Field(default=None, description="""The date the entry was created. This is used to determine the age of the entity. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    last_modified_date: Optional[datetime ] = Field(default=None, description="""The date the entry was last modified. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })

    @field_validator('rrid')
    def pattern_rrid(cls, v):
        pattern=re.compile(r"^[A-Za-z]+_[A-Za-z0-9_.-]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid rrid format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid rrid format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('semantic_farm_prefixes')
    def pattern_semantic_farm_prefixes(cls, v):
        pattern=re.compile(r"^[a-z0-9_][a-z0-9_.-]*$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid semantic_farm_prefixes format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid semantic_farm_prefixes format: {v}"
            raise ValueError(err_msg)
        return v


class Product(NamedThing):
    """
    A top-level class for all products in the knowledge graph registry. This includes any specific files, APIs, or any other accessible representations of a resource.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/knowledge-graph-hub/kg_registry_schema'})

    name: str = Field(default=..., description="""The human-readable name of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    description: Optional[str] = Field(default=None, description="""A description of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product', 'Organization', 'Usage']} })
    original_source: Optional[list[SourceAssociation]] = Field(default=None, description="""The original source(s) of the product, with the provenance relation describing how the product relates to each source. This may be the parent resource or another resource. This may also be a specific product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    secondary_source: Optional[list[SourceAssociation]] = Field(default=None, description="""The source(s) of the product, other than its original source, with the provenance relation describing how the product relates to each source. This may be an Aggregator or another resource. This may also be a specific product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    product_url: Optional[str] = Field(default=None, description="""The URL of the product. This may be a link to download a specific file, a base URL to an API, or a link to a graphical interface.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    product_file_size: Optional[int] = Field(default=None, description="""The size of the product file, in bytes. The build process will attempt to determine this based on the file header and populate the metadata where possible.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    produced_by: Optional[list[str]] = Field(default=None, description="""The process(es) that produced the product, referred to by the identifier of each process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    repository: Optional[str] = Field(default=None, description="""A main version control repository for the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    license: Optional[License] = Field(default=None, description="""The license of the product. This may differ from that of the parent resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    compression: Optional[CompressionEnum] = Field(default=None, description="""The type of compression used with the product. If this is not specified, it is assumed to be uncompressed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    contacts: Optional[list[Contact]] = Field(default=None, description="""The contact points for the product. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    curators: Optional[list[Contact]] = Field(default=None, description="""The curator(s) of the product. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    tags: Optional[list[TagEnum]] = Field(default=None, description="""Tags associated with the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    fairsharing_id: Optional[str] = Field(default=None, description="""The FAIRsharing ID of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    infores_id: Optional[str] = Field(default=None, description="""The Infores ID of the product. Do not include the 'infores' prefix.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    rrid: Optional[str] = Field(default=None, description="""The SciCrunch Research Resource Identifier (RRID) of the product. Do not include the 'RRID:' prefix (e.g. use 'SCR_005065').""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    compatibility: Optional[list[StandardCompatibility]] = Field(default=None, description="""A list of standards that the product conforms to. This is not the same as its serialization/format.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    format: Optional[FormatEnum] = Field(default=None, description="""The format or serialization of the product. Generally corresponds to the file extension.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    dump_format: Optional[DumpFormatEnum] = Field(default=None, description="""The format of a dump of the product as a file. Note the product may also be compressed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    versions: Optional[list[str]] = Field(default=None, description="""A list of names of versions of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product'],
         'exact_mappings': ['schema:version', 'dcterms:hasVersion']} })
    latest_version: Optional[str] = Field(default=None, description="""The latest version of the product, or the most recent version curated in the registry. If the product is available at a permanent link, this may be something like \"latest\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    id: str = Field(default=..., description="""The identifier of an entity. This is used to identify it within the registry. It is a KG-Registry page key, not a CURIE prefix or namespace for the entity's own identifiers, and need not match prefixes used by other registries (see semantic_farm_prefixes).""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization'], 'slot_uri': 'dcterms:identifier'} })
    category: Optional[str] = Field(default=None, description="""The category of the entity. This should be identical to its class name.""", json_schema_extra = { "linkml_meta": {'domain': 'NamedThing', 'domain_of': ['NamedThing', 'Contact'], 'is_a': 'type'} })
    warnings: Optional[list[str]] = Field(default=None, description="""A list of warnings about an item to be displayed in the interface. These should primarily warn users about unavailable resources, broken links, and other obstacles to using a resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    collection: Optional[list[CollectionEnum]] = Field(default=None, description="""A collection of entries in the registry. This is used to group related entries together. This is multivalued to allow for multiple collections.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    layout: Optional[str] = Field(default=None, description="""The layout of the entity. This is used to determine how to display the entity in the web interface. For resources, this is generally 'resource_detail'. For products, this is generally 'product_detail'. If a value for this slot is not specified, pages won't contain anything from their header metadata.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    creation_date: Optional[datetime ] = Field(default=None, description="""The date the entry was created. This is used to determine the age of the entity. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    last_modified_date: Optional[datetime ] = Field(default=None, description="""The date the entry was last modified. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })

    @field_validator('rrid')
    def pattern_rrid(cls, v):
        pattern=re.compile(r"^[A-Za-z]+_[A-Za-z0-9_.-]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid rrid format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid rrid format: {v}"
            raise ValueError(err_msg)
        return v


class GraphProduct(Product):
    """
    A product that is a graph, represented as nodes and edges.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/knowledge-graph-hub/kg_registry_schema'})

    edge_count: Optional[int] = Field(default=None, description="""The number of edges in the graph.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GraphProduct']} })
    node_count: Optional[int] = Field(default=None, description="""The number of nodes in the graph.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GraphProduct']} })
    predicates: Optional[list[str]] = Field(default=None, description="""The predicate types in the graph.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GraphProduct']} })
    node_categories: Optional[list[str]] = Field(default=None, description="""The node categories in the graph.""", json_schema_extra = { "linkml_meta": {'domain_of': ['GraphProduct']} })
    name: str = Field(default=..., description="""The human-readable name of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    description: Optional[str] = Field(default=None, description="""A description of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product', 'Organization', 'Usage']} })
    original_source: Optional[list[SourceAssociation]] = Field(default=None, description="""The original source(s) of the product, with the provenance relation describing how the product relates to each source. This may be the parent resource or another resource. This may also be a specific product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    secondary_source: Optional[list[SourceAssociation]] = Field(default=None, description="""The source(s) of the product, other than its original source, with the provenance relation describing how the product relates to each source. This may be an Aggregator or another resource. This may also be a specific product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    product_url: Optional[str] = Field(default=None, description="""The URL of the product. This may be a link to download a specific file, a base URL to an API, or a link to a graphical interface.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    product_file_size: Optional[int] = Field(default=None, description="""The size of the product file, in bytes. The build process will attempt to determine this based on the file header and populate the metadata where possible.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    produced_by: Optional[list[str]] = Field(default=None, description="""The process(es) that produced the product, referred to by the identifier of each process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    repository: Optional[str] = Field(default=None, description="""A main version control repository for the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    license: Optional[License] = Field(default=None, description="""The license of the product. This may differ from that of the parent resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    compression: Optional[CompressionEnum] = Field(default=None, description="""The type of compression used with the product. If this is not specified, it is assumed to be uncompressed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    contacts: Optional[list[Contact]] = Field(default=None, description="""The contact points for the product. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    curators: Optional[list[Contact]] = Field(default=None, description="""The curator(s) of the product. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    tags: Optional[list[TagEnum]] = Field(default=None, description="""Tags associated with the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    fairsharing_id: Optional[str] = Field(default=None, description="""The FAIRsharing ID of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    infores_id: Optional[str] = Field(default=None, description="""The Infores ID of the product. Do not include the 'infores' prefix.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    rrid: Optional[str] = Field(default=None, description="""The SciCrunch Research Resource Identifier (RRID) of the product. Do not include the 'RRID:' prefix (e.g. use 'SCR_005065').""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    compatibility: Optional[list[StandardCompatibility]] = Field(default=None, description="""A list of standards that the product conforms to. This is not the same as its serialization/format.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    format: Optional[FormatEnum] = Field(default=None, description="""The format or serialization of the product. Generally corresponds to the file extension.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    dump_format: Optional[DumpFormatEnum] = Field(default=None, description="""The format of a dump of the product as a file. Note the product may also be compressed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    versions: Optional[list[str]] = Field(default=None, description="""A list of names of versions of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product'],
         'exact_mappings': ['schema:version', 'dcterms:hasVersion']} })
    latest_version: Optional[str] = Field(default=None, description="""The latest version of the product, or the most recent version curated in the registry. If the product is available at a permanent link, this may be something like \"latest\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    id: str = Field(default=..., description="""The identifier of an entity. This is used to identify it within the registry. It is a KG-Registry page key, not a CURIE prefix or namespace for the entity's own identifiers, and need not match prefixes used by other registries (see semantic_farm_prefixes).""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization'], 'slot_uri': 'dcterms:identifier'} })
    category: Optional[str] = Field(default=None, description="""The category of the entity. This should be identical to its class name.""", json_schema_extra = { "linkml_meta": {'domain': 'NamedThing', 'domain_of': ['NamedThing', 'Contact'], 'is_a': 'type'} })
    warnings: Optional[list[str]] = Field(default=None, description="""A list of warnings about an item to be displayed in the interface. These should primarily warn users about unavailable resources, broken links, and other obstacles to using a resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    collection: Optional[list[CollectionEnum]] = Field(default=None, description="""A collection of entries in the registry. This is used to group related entries together. This is multivalued to allow for multiple collections.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    layout: Optional[str] = Field(default=None, description="""The layout of the entity. This is used to determine how to display the entity in the web interface. For resources, this is generally 'resource_detail'. For products, this is generally 'product_detail'. If a value for this slot is not specified, pages won't contain anything from their header metadata.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    creation_date: Optional[datetime ] = Field(default=None, description="""The date the entry was created. This is used to determine the age of the entity. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    last_modified_date: Optional[datetime ] = Field(default=None, description="""The date the entry was last modified. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })

    @field_validator('rrid')
    def pattern_rrid(cls, v):
        pattern=re.compile(r"^[A-Za-z]+_[A-Za-z0-9_.-]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid rrid format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid rrid format: {v}"
            raise ValueError(err_msg)
        return v


class DataModelProduct(Product):
    """
    A product that provides the rules of a data model.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/knowledge-graph-hub/kg_registry_schema'})

    name: str = Field(default=..., description="""The human-readable name of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    description: Optional[str] = Field(default=None, description="""A description of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product', 'Organization', 'Usage']} })
    original_source: Optional[list[SourceAssociation]] = Field(default=None, description="""The original source(s) of the product, with the provenance relation describing how the product relates to each source. This may be the parent resource or another resource. This may also be a specific product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    secondary_source: Optional[list[SourceAssociation]] = Field(default=None, description="""The source(s) of the product, other than its original source, with the provenance relation describing how the product relates to each source. This may be an Aggregator or another resource. This may also be a specific product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    product_url: Optional[str] = Field(default=None, description="""The URL of the product. This may be a link to download a specific file, a base URL to an API, or a link to a graphical interface.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    product_file_size: Optional[int] = Field(default=None, description="""The size of the product file, in bytes. The build process will attempt to determine this based on the file header and populate the metadata where possible.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    produced_by: Optional[list[str]] = Field(default=None, description="""The process(es) that produced the product, referred to by the identifier of each process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    repository: Optional[str] = Field(default=None, description="""A main version control repository for the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    license: Optional[License] = Field(default=None, description="""The license of the product. This may differ from that of the parent resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    compression: Optional[CompressionEnum] = Field(default=None, description="""The type of compression used with the product. If this is not specified, it is assumed to be uncompressed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    contacts: Optional[list[Contact]] = Field(default=None, description="""The contact points for the product. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    curators: Optional[list[Contact]] = Field(default=None, description="""The curator(s) of the product. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    tags: Optional[list[TagEnum]] = Field(default=None, description="""Tags associated with the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    fairsharing_id: Optional[str] = Field(default=None, description="""The FAIRsharing ID of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    infores_id: Optional[str] = Field(default=None, description="""The Infores ID of the product. Do not include the 'infores' prefix.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    rrid: Optional[str] = Field(default=None, description="""The SciCrunch Research Resource Identifier (RRID) of the product. Do not include the 'RRID:' prefix (e.g. use 'SCR_005065').""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    compatibility: Optional[list[StandardCompatibility]] = Field(default=None, description="""A list of standards that the product conforms to. This is not the same as its serialization/format.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    format: Optional[FormatEnum] = Field(default=None, description="""The format or serialization of the product. Generally corresponds to the file extension.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    dump_format: Optional[DumpFormatEnum] = Field(default=None, description="""The format of a dump of the product as a file. Note the product may also be compressed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    versions: Optional[list[str]] = Field(default=None, description="""A list of names of versions of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product'],
         'exact_mappings': ['schema:version', 'dcterms:hasVersion']} })
    latest_version: Optional[str] = Field(default=None, description="""The latest version of the product, or the most recent version curated in the registry. If the product is available at a permanent link, this may be something like \"latest\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    id: str = Field(default=..., description="""The identifier of an entity. This is used to identify it within the registry. It is a KG-Registry page key, not a CURIE prefix or namespace for the entity's own identifiers, and need not match prefixes used by other registries (see semantic_farm_prefixes).""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization'], 'slot_uri': 'dcterms:identifier'} })
    category: Optional[str] = Field(default=None, description="""The category of the entity. This should be identical to its class name.""", json_schema_extra = { "linkml_meta": {'domain': 'NamedThing', 'domain_of': ['NamedThing', 'Contact'], 'is_a': 'type'} })
    warnings: Optional[list[str]] = Field(default=None, description="""A list of warnings about an item to be displayed in the interface. These should primarily warn users about unavailable resources, broken links, and other obstacles to using a resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    collection: Optional[list[CollectionEnum]] = Field(default=None, description="""A collection of entries in the registry. This is used to group related entries together. This is multivalued to allow for multiple collections.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    layout: Optional[str] = Field(default=None, description="""The layout of the entity. This is used to determine how to display the entity in the web interface. For resources, this is generally 'resource_detail'. For products, this is generally 'product_detail'. If a value for this slot is not specified, pages won't contain anything from their header metadata.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    creation_date: Optional[datetime ] = Field(default=None, description="""The date the entry was created. This is used to determine the age of the entity. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    last_modified_date: Optional[datetime ] = Field(default=None, description="""The date the entry was last modified. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })

    @field_validator('rrid')
    def pattern_rrid(cls, v):
        pattern=re.compile(r"^[A-Za-z]+_[A-Za-z0-9_.-]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid rrid format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid rrid format: {v}"
            raise ValueError(err_msg)
        return v


class OntologyProduct(Product):
    """
    A product that is an ontology, a formal representation of a set of concepts within a domain and the relationships between those concepts.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/knowledge-graph-hub/kg_registry_schema'})

    name: str = Field(default=..., description="""The human-readable name of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    description: Optional[str] = Field(default=None, description="""A description of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product', 'Organization', 'Usage']} })
    original_source: Optional[list[SourceAssociation]] = Field(default=None, description="""The original source(s) of the product, with the provenance relation describing how the product relates to each source. This may be the parent resource or another resource. This may also be a specific product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    secondary_source: Optional[list[SourceAssociation]] = Field(default=None, description="""The source(s) of the product, other than its original source, with the provenance relation describing how the product relates to each source. This may be an Aggregator or another resource. This may also be a specific product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    product_url: Optional[str] = Field(default=None, description="""The URL of the product. This may be a link to download a specific file, a base URL to an API, or a link to a graphical interface.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    product_file_size: Optional[int] = Field(default=None, description="""The size of the product file, in bytes. The build process will attempt to determine this based on the file header and populate the metadata where possible.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    produced_by: Optional[list[str]] = Field(default=None, description="""The process(es) that produced the product, referred to by the identifier of each process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    repository: Optional[str] = Field(default=None, description="""A main version control repository for the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    license: Optional[License] = Field(default=None, description="""The license of the product. This may differ from that of the parent resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    compression: Optional[CompressionEnum] = Field(default=None, description="""The type of compression used with the product. If this is not specified, it is assumed to be uncompressed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    contacts: Optional[list[Contact]] = Field(default=None, description="""The contact points for the product. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    curators: Optional[list[Contact]] = Field(default=None, description="""The curator(s) of the product. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    tags: Optional[list[TagEnum]] = Field(default=None, description="""Tags associated with the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    fairsharing_id: Optional[str] = Field(default=None, description="""The FAIRsharing ID of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    infores_id: Optional[str] = Field(default=None, description="""The Infores ID of the product. Do not include the 'infores' prefix.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    rrid: Optional[str] = Field(default=None, description="""The SciCrunch Research Resource Identifier (RRID) of the product. Do not include the 'RRID:' prefix (e.g. use 'SCR_005065').""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    compatibility: Optional[list[StandardCompatibility]] = Field(default=None, description="""A list of standards that the product conforms to. This is not the same as its serialization/format.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    format: Optional[FormatEnum] = Field(default=None, description="""The format or serialization of the product. Generally corresponds to the file extension.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    dump_format: Optional[DumpFormatEnum] = Field(default=None, description="""The format of a dump of the product as a file. Note the product may also be compressed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    versions: Optional[list[str]] = Field(default=None, description="""A list of names of versions of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product'],
         'exact_mappings': ['schema:version', 'dcterms:hasVersion']} })
    latest_version: Optional[str] = Field(default=None, description="""The latest version of the product, or the most recent version curated in the registry. If the product is available at a permanent link, this may be something like \"latest\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    id: str = Field(default=..., description="""The identifier of an entity. This is used to identify it within the registry. It is a KG-Registry page key, not a CURIE prefix or namespace for the entity's own identifiers, and need not match prefixes used by other registries (see semantic_farm_prefixes).""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization'], 'slot_uri': 'dcterms:identifier'} })
    category: Optional[str] = Field(default=None, description="""The category of the entity. This should be identical to its class name.""", json_schema_extra = { "linkml_meta": {'domain': 'NamedThing', 'domain_of': ['NamedThing', 'Contact'], 'is_a': 'type'} })
    warnings: Optional[list[str]] = Field(default=None, description="""A list of warnings about an item to be displayed in the interface. These should primarily warn users about unavailable resources, broken links, and other obstacles to using a resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    collection: Optional[list[CollectionEnum]] = Field(default=None, description="""A collection of entries in the registry. This is used to group related entries together. This is multivalued to allow for multiple collections.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    layout: Optional[str] = Field(default=None, description="""The layout of the entity. This is used to determine how to display the entity in the web interface. For resources, this is generally 'resource_detail'. For products, this is generally 'product_detail'. If a value for this slot is not specified, pages won't contain anything from their header metadata.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    creation_date: Optional[datetime ] = Field(default=None, description="""The date the entry was created. This is used to determine the age of the entity. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    last_modified_date: Optional[datetime ] = Field(default=None, description="""The date the entry was last modified. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })

    @field_validator('rrid')
    def pattern_rrid(cls, v):
        pattern=re.compile(r"^[A-Za-z]+_[A-Za-z0-9_.-]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid rrid format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid rrid format: {v}"
            raise ValueError(err_msg)
        return v


class MappingProduct(Product):
    """
    A product that is a mapping between two or more data sources. The sources should be identified in the original_source field.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/knowledge-graph-hub/kg_registry_schema'})

    name: str = Field(default=..., description="""The human-readable name of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    description: Optional[str] = Field(default=None, description="""A description of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product', 'Organization', 'Usage']} })
    original_source: Optional[list[SourceAssociation]] = Field(default=None, description="""The original source(s) of the product, with the provenance relation describing how the product relates to each source. This may be the parent resource or another resource. This may also be a specific product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    secondary_source: Optional[list[SourceAssociation]] = Field(default=None, description="""The source(s) of the product, other than its original source, with the provenance relation describing how the product relates to each source. This may be an Aggregator or another resource. This may also be a specific product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    product_url: Optional[str] = Field(default=None, description="""The URL of the product. This may be a link to download a specific file, a base URL to an API, or a link to a graphical interface.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    product_file_size: Optional[int] = Field(default=None, description="""The size of the product file, in bytes. The build process will attempt to determine this based on the file header and populate the metadata where possible.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    produced_by: Optional[list[str]] = Field(default=None, description="""The process(es) that produced the product, referred to by the identifier of each process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    repository: Optional[str] = Field(default=None, description="""A main version control repository for the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    license: Optional[License] = Field(default=None, description="""The license of the product. This may differ from that of the parent resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    compression: Optional[CompressionEnum] = Field(default=None, description="""The type of compression used with the product. If this is not specified, it is assumed to be uncompressed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    contacts: Optional[list[Contact]] = Field(default=None, description="""The contact points for the product. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    curators: Optional[list[Contact]] = Field(default=None, description="""The curator(s) of the product. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    tags: Optional[list[TagEnum]] = Field(default=None, description="""Tags associated with the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    fairsharing_id: Optional[str] = Field(default=None, description="""The FAIRsharing ID of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    infores_id: Optional[str] = Field(default=None, description="""The Infores ID of the product. Do not include the 'infores' prefix.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    rrid: Optional[str] = Field(default=None, description="""The SciCrunch Research Resource Identifier (RRID) of the product. Do not include the 'RRID:' prefix (e.g. use 'SCR_005065').""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    compatibility: Optional[list[StandardCompatibility]] = Field(default=None, description="""A list of standards that the product conforms to. This is not the same as its serialization/format.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    format: Optional[FormatEnum] = Field(default=None, description="""The format or serialization of the product. Generally corresponds to the file extension.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    dump_format: Optional[DumpFormatEnum] = Field(default=None, description="""The format of a dump of the product as a file. Note the product may also be compressed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    versions: Optional[list[str]] = Field(default=None, description="""A list of names of versions of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product'],
         'exact_mappings': ['schema:version', 'dcterms:hasVersion']} })
    latest_version: Optional[str] = Field(default=None, description="""The latest version of the product, or the most recent version curated in the registry. If the product is available at a permanent link, this may be something like \"latest\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    id: str = Field(default=..., description="""The identifier of an entity. This is used to identify it within the registry. It is a KG-Registry page key, not a CURIE prefix or namespace for the entity's own identifiers, and need not match prefixes used by other registries (see semantic_farm_prefixes).""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization'], 'slot_uri': 'dcterms:identifier'} })
    category: Optional[str] = Field(default=None, description="""The category of the entity. This should be identical to its class name.""", json_schema_extra = { "linkml_meta": {'domain': 'NamedThing', 'domain_of': ['NamedThing', 'Contact'], 'is_a': 'type'} })
    warnings: Optional[list[str]] = Field(default=None, description="""A list of warnings about an item to be displayed in the interface. These should primarily warn users about unavailable resources, broken links, and other obstacles to using a resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    collection: Optional[list[CollectionEnum]] = Field(default=None, description="""A collection of entries in the registry. This is used to group related entries together. This is multivalued to allow for multiple collections.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    layout: Optional[str] = Field(default=None, description="""The layout of the entity. This is used to determine how to display the entity in the web interface. For resources, this is generally 'resource_detail'. For products, this is generally 'product_detail'. If a value for this slot is not specified, pages won't contain anything from their header metadata.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    creation_date: Optional[datetime ] = Field(default=None, description="""The date the entry was created. This is used to determine the age of the entity. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    last_modified_date: Optional[datetime ] = Field(default=None, description="""The date the entry was last modified. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })

    @field_validator('rrid')
    def pattern_rrid(cls, v):
        pattern=re.compile(r"^[A-Za-z]+_[A-Za-z0-9_.-]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid rrid format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid rrid format: {v}"
            raise ValueError(err_msg)
        return v


class ProcessProduct(Product):
    """
    A product that is a process or algorithm.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/knowledge-graph-hub/kg_registry_schema'})

    name: str = Field(default=..., description="""The human-readable name of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    description: Optional[str] = Field(default=None, description="""A description of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product', 'Organization', 'Usage']} })
    original_source: Optional[list[SourceAssociation]] = Field(default=None, description="""The original source(s) of the product, with the provenance relation describing how the product relates to each source. This may be the parent resource or another resource. This may also be a specific product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    secondary_source: Optional[list[SourceAssociation]] = Field(default=None, description="""The source(s) of the product, other than its original source, with the provenance relation describing how the product relates to each source. This may be an Aggregator or another resource. This may also be a specific product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    product_url: Optional[str] = Field(default=None, description="""The URL of the product. This may be a link to download a specific file, a base URL to an API, or a link to a graphical interface.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    product_file_size: Optional[int] = Field(default=None, description="""The size of the product file, in bytes. The build process will attempt to determine this based on the file header and populate the metadata where possible.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    produced_by: Optional[list[str]] = Field(default=None, description="""The process(es) that produced the product, referred to by the identifier of each process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    repository: Optional[str] = Field(default=None, description="""A main version control repository for the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    license: Optional[License] = Field(default=None, description="""The license of the product. This may differ from that of the parent resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    compression: Optional[CompressionEnum] = Field(default=None, description="""The type of compression used with the product. If this is not specified, it is assumed to be uncompressed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    contacts: Optional[list[Contact]] = Field(default=None, description="""The contact points for the product. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    curators: Optional[list[Contact]] = Field(default=None, description="""The curator(s) of the product. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    tags: Optional[list[TagEnum]] = Field(default=None, description="""Tags associated with the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    fairsharing_id: Optional[str] = Field(default=None, description="""The FAIRsharing ID of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    infores_id: Optional[str] = Field(default=None, description="""The Infores ID of the product. Do not include the 'infores' prefix.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    rrid: Optional[str] = Field(default=None, description="""The SciCrunch Research Resource Identifier (RRID) of the product. Do not include the 'RRID:' prefix (e.g. use 'SCR_005065').""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    compatibility: Optional[list[StandardCompatibility]] = Field(default=None, description="""A list of standards that the product conforms to. This is not the same as its serialization/format.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    format: Optional[FormatEnum] = Field(default=None, description="""The format or serialization of the product. Generally corresponds to the file extension.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    dump_format: Optional[DumpFormatEnum] = Field(default=None, description="""The format of a dump of the product as a file. Note the product may also be compressed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    versions: Optional[list[str]] = Field(default=None, description="""A list of names of versions of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product'],
         'exact_mappings': ['schema:version', 'dcterms:hasVersion']} })
    latest_version: Optional[str] = Field(default=None, description="""The latest version of the product, or the most recent version curated in the registry. If the product is available at a permanent link, this may be something like \"latest\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    id: str = Field(default=..., description="""The identifier of an entity. This is used to identify it within the registry. It is a KG-Registry page key, not a CURIE prefix or namespace for the entity's own identifiers, and need not match prefixes used by other registries (see semantic_farm_prefixes).""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization'], 'slot_uri': 'dcterms:identifier'} })
    category: Optional[str] = Field(default=None, description="""The category of the entity. This should be identical to its class name.""", json_schema_extra = { "linkml_meta": {'domain': 'NamedThing', 'domain_of': ['NamedThing', 'Contact'], 'is_a': 'type'} })
    warnings: Optional[list[str]] = Field(default=None, description="""A list of warnings about an item to be displayed in the interface. These should primarily warn users about unavailable resources, broken links, and other obstacles to using a resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    collection: Optional[list[CollectionEnum]] = Field(default=None, description="""A collection of entries in the registry. This is used to group related entries together. This is multivalued to allow for multiple collections.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    layout: Optional[str] = Field(default=None, description="""The layout of the entity. This is used to determine how to display the entity in the web interface. For resources, this is generally 'resource_detail'. For products, this is generally 'product_detail'. If a value for this slot is not specified, pages won't contain anything from their header metadata.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    creation_date: Optional[datetime ] = Field(default=None, description="""The date the entry was created. This is used to determine the age of the entity. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    last_modified_date: Optional[datetime ] = Field(default=None, description="""The date the entry was last modified. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })

    @field_validator('rrid')
    def pattern_rrid(cls, v):
        pattern=re.compile(r"^[A-Za-z]+_[A-Za-z0-9_.-]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid rrid format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid rrid format: {v}"
            raise ValueError(err_msg)
        return v


class GraphicalInterface(Product):
    """
    A product that is a graphical interface to a resource. Similar to the \"browsers\" field in OBO Foundry.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/knowledge-graph-hub/kg_registry_schema'})

    name: str = Field(default=..., description="""The human-readable name of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    description: Optional[str] = Field(default=None, description="""A description of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product', 'Organization', 'Usage']} })
    original_source: Optional[list[SourceAssociation]] = Field(default=None, description="""The original source(s) of the product, with the provenance relation describing how the product relates to each source. This may be the parent resource or another resource. This may also be a specific product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    secondary_source: Optional[list[SourceAssociation]] = Field(default=None, description="""The source(s) of the product, other than its original source, with the provenance relation describing how the product relates to each source. This may be an Aggregator or another resource. This may also be a specific product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    product_url: Optional[str] = Field(default=None, description="""The URL of the product. This may be a link to download a specific file, a base URL to an API, or a link to a graphical interface.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    product_file_size: Optional[int] = Field(default=None, description="""The size of the product file, in bytes. The build process will attempt to determine this based on the file header and populate the metadata where possible.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    produced_by: Optional[list[str]] = Field(default=None, description="""The process(es) that produced the product, referred to by the identifier of each process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    repository: Optional[str] = Field(default=None, description="""A main version control repository for the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    license: Optional[License] = Field(default=None, description="""The license of the product. This may differ from that of the parent resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    compression: Optional[CompressionEnum] = Field(default=None, description="""The type of compression used with the product. If this is not specified, it is assumed to be uncompressed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    contacts: Optional[list[Contact]] = Field(default=None, description="""The contact points for the product. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    curators: Optional[list[Contact]] = Field(default=None, description="""The curator(s) of the product. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    tags: Optional[list[TagEnum]] = Field(default=None, description="""Tags associated with the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    fairsharing_id: Optional[str] = Field(default=None, description="""The FAIRsharing ID of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    infores_id: Optional[str] = Field(default=None, description="""The Infores ID of the product. Do not include the 'infores' prefix.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    rrid: Optional[str] = Field(default=None, description="""The SciCrunch Research Resource Identifier (RRID) of the product. Do not include the 'RRID:' prefix (e.g. use 'SCR_005065').""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    compatibility: Optional[list[StandardCompatibility]] = Field(default=None, description="""A list of standards that the product conforms to. This is not the same as its serialization/format.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    format: Optional[FormatEnum] = Field(default=None, description="""The format or serialization of the product. Generally corresponds to the file extension.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    dump_format: Optional[DumpFormatEnum] = Field(default=None, description="""The format of a dump of the product as a file. Note the product may also be compressed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    versions: Optional[list[str]] = Field(default=None, description="""A list of names of versions of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product'],
         'exact_mappings': ['schema:version', 'dcterms:hasVersion']} })
    latest_version: Optional[str] = Field(default=None, description="""The latest version of the product, or the most recent version curated in the registry. If the product is available at a permanent link, this may be something like \"latest\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    id: str = Field(default=..., description="""The identifier of an entity. This is used to identify it within the registry. It is a KG-Registry page key, not a CURIE prefix or namespace for the entity's own identifiers, and need not match prefixes used by other registries (see semantic_farm_prefixes).""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization'], 'slot_uri': 'dcterms:identifier'} })
    category: Optional[str] = Field(default=None, description="""The category of the entity. This should be identical to its class name.""", json_schema_extra = { "linkml_meta": {'domain': 'NamedThing', 'domain_of': ['NamedThing', 'Contact'], 'is_a': 'type'} })
    warnings: Optional[list[str]] = Field(default=None, description="""A list of warnings about an item to be displayed in the interface. These should primarily warn users about unavailable resources, broken links, and other obstacles to using a resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    collection: Optional[list[CollectionEnum]] = Field(default=None, description="""A collection of entries in the registry. This is used to group related entries together. This is multivalued to allow for multiple collections.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    layout: Optional[str] = Field(default=None, description="""The layout of the entity. This is used to determine how to display the entity in the web interface. For resources, this is generally 'resource_detail'. For products, this is generally 'product_detail'. If a value for this slot is not specified, pages won't contain anything from their header metadata.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    creation_date: Optional[datetime ] = Field(default=None, description="""The date the entry was created. This is used to determine the age of the entity. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    last_modified_date: Optional[datetime ] = Field(default=None, description="""The date the entry was last modified. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })

    @field_validator('rrid')
    def pattern_rrid(cls, v):
        pattern=re.compile(r"^[A-Za-z]+_[A-Za-z0-9_.-]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid rrid format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid rrid format: {v}"
            raise ValueError(err_msg)
        return v


class ProgrammingInterface(Product):
    """
    A product that is a programming interface (API) to a resource.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/knowledge-graph-hub/kg_registry_schema'})

    is_public: Optional[bool] = Field(default=None, description="""Whether the API is publicly accessible, or requires only publicly provided credentials.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProgrammingInterface']} })
    is_neo4j: Optional[bool] = Field(default=None, description="""Whether the API is for a Neo4j database.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProgrammingInterface']} })
    connection_url: Optional[str] = Field(default=None, description="""A URL specific to the product. For example, a URL to a specific Neo4j database. Do not include a prefix.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProgrammingInterface']} })
    name: str = Field(default=..., description="""The human-readable name of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    description: Optional[str] = Field(default=None, description="""A description of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product', 'Organization', 'Usage']} })
    original_source: Optional[list[SourceAssociation]] = Field(default=None, description="""The original source(s) of the product, with the provenance relation describing how the product relates to each source. This may be the parent resource or another resource. This may also be a specific product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    secondary_source: Optional[list[SourceAssociation]] = Field(default=None, description="""The source(s) of the product, other than its original source, with the provenance relation describing how the product relates to each source. This may be an Aggregator or another resource. This may also be a specific product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    product_url: Optional[str] = Field(default=None, description="""The URL of the product. This may be a link to download a specific file, a base URL to an API, or a link to a graphical interface.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    product_file_size: Optional[int] = Field(default=None, description="""The size of the product file, in bytes. The build process will attempt to determine this based on the file header and populate the metadata where possible.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    produced_by: Optional[list[str]] = Field(default=None, description="""The process(es) that produced the product, referred to by the identifier of each process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    repository: Optional[str] = Field(default=None, description="""A main version control repository for the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    license: Optional[License] = Field(default=None, description="""The license of the product. This may differ from that of the parent resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    compression: Optional[CompressionEnum] = Field(default=None, description="""The type of compression used with the product. If this is not specified, it is assumed to be uncompressed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    contacts: Optional[list[Contact]] = Field(default=None, description="""The contact points for the product. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    curators: Optional[list[Contact]] = Field(default=None, description="""The curator(s) of the product. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    tags: Optional[list[TagEnum]] = Field(default=None, description="""Tags associated with the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    fairsharing_id: Optional[str] = Field(default=None, description="""The FAIRsharing ID of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    infores_id: Optional[str] = Field(default=None, description="""The Infores ID of the product. Do not include the 'infores' prefix.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    rrid: Optional[str] = Field(default=None, description="""The SciCrunch Research Resource Identifier (RRID) of the product. Do not include the 'RRID:' prefix (e.g. use 'SCR_005065').""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    compatibility: Optional[list[StandardCompatibility]] = Field(default=None, description="""A list of standards that the product conforms to. This is not the same as its serialization/format.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    format: Optional[FormatEnum] = Field(default=None, description="""The format or serialization of the product. Generally corresponds to the file extension.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    dump_format: Optional[DumpFormatEnum] = Field(default=None, description="""The format of a dump of the product as a file. Note the product may also be compressed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    versions: Optional[list[str]] = Field(default=None, description="""A list of names of versions of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product'],
         'exact_mappings': ['schema:version', 'dcterms:hasVersion']} })
    latest_version: Optional[str] = Field(default=None, description="""The latest version of the product, or the most recent version curated in the registry. If the product is available at a permanent link, this may be something like \"latest\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    id: str = Field(default=..., description="""The identifier of an entity. This is used to identify it within the registry. It is a KG-Registry page key, not a CURIE prefix or namespace for the entity's own identifiers, and need not match prefixes used by other registries (see semantic_farm_prefixes).""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization'], 'slot_uri': 'dcterms:identifier'} })
    category: Optional[str] = Field(default=None, description="""The category of the entity. This should be identical to its class name.""", json_schema_extra = { "linkml_meta": {'domain': 'NamedThing', 'domain_of': ['NamedThing', 'Contact'], 'is_a': 'type'} })
    warnings: Optional[list[str]] = Field(default=None, description="""A list of warnings about an item to be displayed in the interface. These should primarily warn users about unavailable resources, broken links, and other obstacles to using a resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    collection: Optional[list[CollectionEnum]] = Field(default=None, description="""A collection of entries in the registry. This is used to group related entries together. This is multivalued to allow for multiple collections.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    layout: Optional[str] = Field(default=None, description="""The layout of the entity. This is used to determine how to display the entity in the web interface. For resources, this is generally 'resource_detail'. For products, this is generally 'product_detail'. If a value for this slot is not specified, pages won't contain anything from their header metadata.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    creation_date: Optional[datetime ] = Field(default=None, description="""The date the entry was created. This is used to determine the age of the entity. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    last_modified_date: Optional[datetime ] = Field(default=None, description="""The date the entry was last modified. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })

    @field_validator('rrid')
    def pattern_rrid(cls, v):
        pattern=re.compile(r"^[A-Za-z]+_[A-Za-z0-9_.-]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid rrid format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid rrid format: {v}"
            raise ValueError(err_msg)
        return v


class DocumentationProduct(Product):
    """
    A product that is documentation for a resource. This may be a website, a stand-alone document, or a collection of documents.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/knowledge-graph-hub/kg_registry_schema'})

    name: str = Field(default=..., description="""The human-readable name of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    description: Optional[str] = Field(default=None, description="""A description of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product', 'Organization', 'Usage']} })
    original_source: Optional[list[SourceAssociation]] = Field(default=None, description="""The original source(s) of the product, with the provenance relation describing how the product relates to each source. This may be the parent resource or another resource. This may also be a specific product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    secondary_source: Optional[list[SourceAssociation]] = Field(default=None, description="""The source(s) of the product, other than its original source, with the provenance relation describing how the product relates to each source. This may be an Aggregator or another resource. This may also be a specific product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    product_url: Optional[str] = Field(default=None, description="""The URL of the product. This may be a link to download a specific file, a base URL to an API, or a link to a graphical interface.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    product_file_size: Optional[int] = Field(default=None, description="""The size of the product file, in bytes. The build process will attempt to determine this based on the file header and populate the metadata where possible.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    produced_by: Optional[list[str]] = Field(default=None, description="""The process(es) that produced the product, referred to by the identifier of each process.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    repository: Optional[str] = Field(default=None, description="""A main version control repository for the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    license: Optional[License] = Field(default=None, description="""The license of the product. This may differ from that of the parent resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    compression: Optional[CompressionEnum] = Field(default=None, description="""The type of compression used with the product. If this is not specified, it is assumed to be uncompressed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    contacts: Optional[list[Contact]] = Field(default=None, description="""The contact points for the product. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    curators: Optional[list[Contact]] = Field(default=None, description="""The curator(s) of the product. May be an individual or organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    tags: Optional[list[TagEnum]] = Field(default=None, description="""Tags associated with the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    fairsharing_id: Optional[str] = Field(default=None, description="""The FAIRsharing ID of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    infores_id: Optional[str] = Field(default=None, description="""The Infores ID of the product. Do not include the 'infores' prefix.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    rrid: Optional[str] = Field(default=None, description="""The SciCrunch Research Resource Identifier (RRID) of the product. Do not include the 'RRID:' prefix (e.g. use 'SCR_005065').""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product']} })
    compatibility: Optional[list[StandardCompatibility]] = Field(default=None, description="""A list of standards that the product conforms to. This is not the same as its serialization/format.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    format: Optional[FormatEnum] = Field(default=None, description="""The format or serialization of the product. Generally corresponds to the file extension.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    dump_format: Optional[DumpFormatEnum] = Field(default=None, description="""The format of a dump of the product as a file. Note the product may also be compressed.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    versions: Optional[list[str]] = Field(default=None, description="""A list of names of versions of the product.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product'],
         'exact_mappings': ['schema:version', 'dcterms:hasVersion']} })
    latest_version: Optional[str] = Field(default=None, description="""The latest version of the product, or the most recent version curated in the registry. If the product is available at a permanent link, this may be something like \"latest\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['Product']} })
    id: str = Field(default=..., description="""The identifier of an entity. This is used to identify it within the registry. It is a KG-Registry page key, not a CURIE prefix or namespace for the entity's own identifiers, and need not match prefixes used by other registries (see semantic_farm_prefixes).""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization'], 'slot_uri': 'dcterms:identifier'} })
    category: Optional[str] = Field(default=None, description="""The category of the entity. This should be identical to its class name.""", json_schema_extra = { "linkml_meta": {'domain': 'NamedThing', 'domain_of': ['NamedThing', 'Contact'], 'is_a': 'type'} })
    warnings: Optional[list[str]] = Field(default=None, description="""A list of warnings about an item to be displayed in the interface. These should primarily warn users about unavailable resources, broken links, and other obstacles to using a resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    collection: Optional[list[CollectionEnum]] = Field(default=None, description="""A collection of entries in the registry. This is used to group related entries together. This is multivalued to allow for multiple collections.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    layout: Optional[str] = Field(default=None, description="""The layout of the entity. This is used to determine how to display the entity in the web interface. For resources, this is generally 'resource_detail'. For products, this is generally 'product_detail'. If a value for this slot is not specified, pages won't contain anything from their header metadata.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    creation_date: Optional[datetime ] = Field(default=None, description="""The date the entry was created. This is used to determine the age of the entity. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    last_modified_date: Optional[datetime ] = Field(default=None, description="""The date the entry was last modified. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })

    @field_validator('rrid')
    def pattern_rrid(cls, v):
        pattern=re.compile(r"^[A-Za-z]+_[A-Za-z0-9_.-]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid rrid format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid rrid format: {v}"
            raise ValueError(err_msg)
        return v


class ContactDetails(ConfiguredBaseModel):
    """
    A field for details about how to contact a person or organization.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/knowledge-graph-hub/kg_registry_schema'})

    contact_type: ContactTypeEnum = Field(default=..., description="""The type of contact detail.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ContactDetails']} })
    contact_type_name: Optional[str] = Field(default=None, description="""The name of the contact detail, if the contact_type is \"other\". For example, if the contact value is a username at the Gumball Project's GitLab, this may be \"Gumball Project GitLab\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['ContactDetails']} })
    contact_type_url: Optional[str] = Field(default=None, description="""The URL of the contact detail, if the contact_type is \"other\". For example, if the contact value is a username at the Gumball Project's GitLab, this may be \"https://gitlab.gumballproject.org/\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['ContactDetails']} })
    value: str = Field(default=..., description="""The value of the contact detail. For example, an email address or URL. Do not include a prefix.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ContactDetails']} })


class SourceAssociation(ConfiguredBaseModel):
    """
    A typed provenance association from a product to another resource or product that served as a source, input, influence, or other provenance-related contributor.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/knowledge-graph-hub/kg_registry_schema'})

    source: str = Field(default=..., description="""The identifier of the resource or product that is related to the product through this provenance association.""", json_schema_extra = { "linkml_meta": {'any_of': [{'range': 'Resource'}, {'range': 'Product'}],
         'domain_of': ['SourceAssociation']} })
    relation_type: ProvenanceRelationEnum = Field(default=..., description="""The PROV-O relation type that describes how the product is related to the source.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SourceAssociation']} })


class Individual(Contact):
    """
    An individual person.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/knowledge-graph-hub/kg_registry_schema'})

    label: Optional[str] = Field(default=None, description="""The name of the individual.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Individual',
                       'Organization',
                       'FundingSource',
                       'License',
                       'Usage']} })
    orcid: Optional[str] = Field(default=None, description="""The ORCID of the individual. Do not include the \"https://orcid.org/\" prefix.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Individual']} })
    category: Optional[str] = Field(default=None, description="""The category of the entity. This should be identical to its class name.""", json_schema_extra = { "linkml_meta": {'domain': 'NamedThing', 'domain_of': ['NamedThing', 'Contact'], 'is_a': 'type'} })
    contact_details: Optional[list[ContactDetails]] = Field(default=None, description="""A field for contact details, including email, GitHub, and contact-specific URLs.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Contact']} })

    @field_validator('orcid')
    def pattern_orcid(cls, v):
        pattern=re.compile(r"^\d{4}-\d{4}-\d{4}-\d{3}(\d|X)$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid orcid format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid orcid format: {v}"
            raise ValueError(err_msg)
        return v


class Organization(Contact):
    """
    An organization.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/knowledge-graph-hub/kg_registry_schema'})

    id: str = Field(default=..., description="""The identifier of an entity. This is used to identify it within the registry. It is a KG-Registry page key, not a CURIE prefix or namespace for the entity's own identifiers, and need not match prefixes used by other registries (see semantic_farm_prefixes).""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization'], 'slot_uri': 'dcterms:identifier'} })
    layout: Optional[str] = Field(default=None, description="""The layout of the entity. This is used to determine how to display the entity in the web interface. For resources, this is generally 'resource_detail'. For products, this is generally 'product_detail'. If a value for this slot is not specified, pages won't contain anything from their header metadata.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    creation_date: Optional[datetime ] = Field(default=None, description="""The date the entry was created. This is used to determine the age of the entity. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    last_modified_date: Optional[datetime ] = Field(default=None, description="""The date the entry was last modified. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    label: Optional[str] = Field(default=None, description="""The name of the organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Individual',
                       'Organization',
                       'FundingSource',
                       'License',
                       'Usage']} })
    short_id: Optional[str] = Field(default=None, description="""A short identifier for the organization. This may be an acronym or abbreviation.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Organization']} })
    description: Optional[str] = Field(default=None, description="""A description of the organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product', 'Organization', 'Usage']} })
    homepage_url: Optional[str] = Field(default=None, description="""The homepage URL of the organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Organization']} })
    github_url: Optional[str] = Field(default=None, description="""The GitHub URL of the organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Organization']} })
    category: Optional[str] = Field(default=None, description="""The category of the entity. This should be identical to its class name.""", json_schema_extra = { "linkml_meta": {'domain': 'NamedThing', 'domain_of': ['NamedThing', 'Contact'], 'is_a': 'type'} })
    contact_details: Optional[list[ContactDetails]] = Field(default=None, description="""A field for contact details, including email, GitHub, and contact-specific URLs.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Contact']} })


class FundingSource(NamedThing):
    """
    A funding source for a resource.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/knowledge-graph-hub/kg_registry_schema'})

    label: Optional[str] = Field(default=None, description="""The organization providing the funding.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Individual',
                       'Organization',
                       'FundingSource',
                       'License',
                       'Usage']} })
    id: str = Field(default=..., description="""The identifier of an entity. This is used to identify it within the registry. It is a KG-Registry page key, not a CURIE prefix or namespace for the entity's own identifiers, and need not match prefixes used by other registries (see semantic_farm_prefixes).""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization'], 'slot_uri': 'dcterms:identifier'} })
    category: Optional[str] = Field(default=None, description="""The category of the entity. This should be identical to its class name.""", json_schema_extra = { "linkml_meta": {'domain': 'NamedThing', 'domain_of': ['NamedThing', 'Contact'], 'is_a': 'type'} })
    warnings: Optional[list[str]] = Field(default=None, description="""A list of warnings about an item to be displayed in the interface. These should primarily warn users about unavailable resources, broken links, and other obstacles to using a resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    collection: Optional[list[CollectionEnum]] = Field(default=None, description="""A collection of entries in the registry. This is used to group related entries together. This is multivalued to allow for multiple collections.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    layout: Optional[str] = Field(default=None, description="""The layout of the entity. This is used to determine how to display the entity in the web interface. For resources, this is generally 'resource_detail'. For products, this is generally 'product_detail'. If a value for this slot is not specified, pages won't contain anything from their header metadata.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    creation_date: Optional[datetime ] = Field(default=None, description="""The date the entry was created. This is used to determine the age of the entity. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    last_modified_date: Optional[datetime ] = Field(default=None, description="""The date the entry was last modified. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })


class License(NamedThing):
    """
    A license for a resource or product. The id field should be a URL to the license text, e.g., https://creativecommons.org/licenses/by/4.0/
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/knowledge-graph-hub/kg_registry_schema'})

    label: Optional[str] = Field(default=None, description="""The name of the license.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Individual',
                       'Organization',
                       'FundingSource',
                       'License',
                       'Usage']} })
    logo: Optional[str] = Field(default=None, description="""The URL of a logo for the license. This is added at metadata parsing time.""", json_schema_extra = { "linkml_meta": {'domain_of': ['License']} })
    status: Optional[LicenseStatusEnum] = Field(default=None, description="""Whether the license was provided by the resource's curators or maintainers, or inferred by the build process from the licenses of the resource's upstream sources. If absent, the license is provided.""", json_schema_extra = { "linkml_meta": {'domain_of': ['License']} })
    restrictiveness: Optional[LicenseRestrictivenessEnum] = Field(default=None, description="""Where this license sits on the restrictiveness ladder used to choose among source licenses. Set for inferred licenses.""", json_schema_extra = { "linkml_meta": {'domain_of': ['License']} })
    inferred_from: Optional[list[str]] = Field(default=None, description="""For an inferred license, the identifiers of the sources (resources or products) whose licenses sit at the chosen restrictiveness tier. Any one of them is enough to impose this license.""", json_schema_extra = { "linkml_meta": {'domain_of': ['License']} })
    unresolved_sources: Optional[list[str]] = Field(default=None, description="""For an inferred license, the identifiers of sources for which no license could be found, either directly or through their own sources. The inferred license does not account for these.""", json_schema_extra = { "linkml_meta": {'domain_of': ['License']} })
    display_note: Optional[str] = Field(default=None, description="""For an inferred license, a sentence explaining where the license came from, for display beside it. The build composes this from the other inferred fields so that every view of the registry shows the same wording; a curator does not write it, and anything written here is overwritten.""", json_schema_extra = { "linkml_meta": {'domain_of': ['License']} })
    id: str = Field(default=..., description="""The identifier of an entity. This is used to identify it within the registry. It is a KG-Registry page key, not a CURIE prefix or namespace for the entity's own identifiers, and need not match prefixes used by other registries (see semantic_farm_prefixes).""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization'], 'slot_uri': 'dcterms:identifier'} })
    category: Optional[str] = Field(default=None, description="""The category of the entity. This should be identical to its class name.""", json_schema_extra = { "linkml_meta": {'domain': 'NamedThing', 'domain_of': ['NamedThing', 'Contact'], 'is_a': 'type'} })
    warnings: Optional[list[str]] = Field(default=None, description="""A list of warnings about an item to be displayed in the interface. These should primarily warn users about unavailable resources, broken links, and other obstacles to using a resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    collection: Optional[list[CollectionEnum]] = Field(default=None, description="""A collection of entries in the registry. This is used to group related entries together. This is multivalued to allow for multiple collections.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    layout: Optional[str] = Field(default=None, description="""The layout of the entity. This is used to determine how to display the entity in the web interface. For resources, this is generally 'resource_detail'. For products, this is generally 'product_detail'. If a value for this slot is not specified, pages won't contain anything from their header metadata.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    creation_date: Optional[datetime ] = Field(default=None, description="""The date the entry was created. This is used to determine the age of the entity. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    last_modified_date: Optional[datetime ] = Field(default=None, description="""The date the entry was last modified. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })


class Publication(NamedThing):
    """
    A publication associated with a resource. Its id should be in CURIE format, so it may be a DOI (with prefix) or a URL.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/knowledge-graph-hub/kg_registry_schema'})

    preferred: Optional[bool] = Field(default=None, description="""Whether this is the preferred publication for the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Publication']} })
    title: Optional[str] = Field(default=None, description="""The title of the publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Publication']} })
    authors: Optional[list[str]] = Field(default=None, description="""The authors of the publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Publication']} })
    journal: Optional[str] = Field(default=None, description="""The journal the publication was published in.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Publication']} })
    year: Optional[str] = Field(default=None, description="""The year the publication was published.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Publication']} })
    doi: Optional[str] = Field(default=None, description="""The DOI of the publication. This does not need to include a prefix of any kind, as it will be formatted as a URL.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Publication']} })
    id: str = Field(default=..., description="""The identifier of an entity. This is used to identify it within the registry. It is a KG-Registry page key, not a CURIE prefix or namespace for the entity's own identifiers, and need not match prefixes used by other registries (see semantic_farm_prefixes).""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization'], 'slot_uri': 'dcterms:identifier'} })
    category: Optional[str] = Field(default=None, description="""The category of the entity. This should be identical to its class name.""", json_schema_extra = { "linkml_meta": {'domain': 'NamedThing', 'domain_of': ['NamedThing', 'Contact'], 'is_a': 'type'} })
    warnings: Optional[list[str]] = Field(default=None, description="""A list of warnings about an item to be displayed in the interface. These should primarily warn users about unavailable resources, broken links, and other obstacles to using a resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    collection: Optional[list[CollectionEnum]] = Field(default=None, description="""A collection of entries in the registry. This is used to group related entries together. This is multivalued to allow for multiple collections.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    layout: Optional[str] = Field(default=None, description="""The layout of the entity. This is used to determine how to display the entity in the web interface. For resources, this is generally 'resource_detail'. For products, this is generally 'product_detail'. If a value for this slot is not specified, pages won't contain anything from their header metadata.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    creation_date: Optional[datetime ] = Field(default=None, description="""The date the entry was created. This is used to determine the age of the entity. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    last_modified_date: Optional[datetime ] = Field(default=None, description="""The date the entry was last modified. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })


class Usage(NamedThing):
    """
    The usage of a resource. This may be actual, experimental, or theoretical.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/knowledge-graph-hub/kg_registry_schema'})

    label: Optional[str] = Field(default=None, description="""The label of the usage.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Individual',
                       'Organization',
                       'FundingSource',
                       'License',
                       'Usage']} })
    description: Optional[str] = Field(default=None, description="""A description of the usage.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Product', 'Organization', 'Usage']} })
    url: Optional[str] = Field(default=None, description="""A URL for a description or example of the usage.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Usage']} })
    users: Optional[list[Contact]] = Field(default=None, description="""The user implementing or working with the resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Usage']} })
    publications: Optional[list[Publication]] = Field(default=None, description="""Publications associated with the usage.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'Usage']} })
    type: Optional[UsageEnum] = Field(default=None, description="""The type of usage.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Usage']} })
    id: str = Field(default=..., description="""The identifier of an entity. This is used to identify it within the registry. It is a KG-Registry page key, not a CURIE prefix or namespace for the entity's own identifiers, and need not match prefixes used by other registries (see semantic_farm_prefixes).""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization'], 'slot_uri': 'dcterms:identifier'} })
    category: Optional[str] = Field(default=None, description="""The category of the entity. This should be identical to its class name.""", json_schema_extra = { "linkml_meta": {'domain': 'NamedThing', 'domain_of': ['NamedThing', 'Contact'], 'is_a': 'type'} })
    warnings: Optional[list[str]] = Field(default=None, description="""A list of warnings about an item to be displayed in the interface. These should primarily warn users about unavailable resources, broken links, and other obstacles to using a resource.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    collection: Optional[list[CollectionEnum]] = Field(default=None, description="""A collection of entries in the registry. This is used to group related entries together. This is multivalued to allow for multiple collections.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing']} })
    layout: Optional[str] = Field(default=None, description="""The layout of the entity. This is used to determine how to display the entity in the web interface. For resources, this is generally 'resource_detail'. For products, this is generally 'product_detail'. If a value for this slot is not specified, pages won't contain anything from their header metadata.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    creation_date: Optional[datetime ] = Field(default=None, description="""The date the entry was created. This is used to determine the age of the entity. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })
    last_modified_date: Optional[datetime ] = Field(default=None, description="""The date the entry was last modified. It should be in ISO 8601 format, e.g., 2024-02-12T00:00:00Z.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Organization']} })


class StandardCompatibility(ConfiguredBaseModel):
    """
    Details about the compatibility of a product with a particular standard, including data models such as Biolink Model and graph standards such as KGX.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/knowledge-graph-hub/kg_registry_schema'})

    standard: Optional[StandardEnum] = Field(default=None, description="""The name of the standard that the product is compatible with.""", json_schema_extra = { "linkml_meta": {'domain_of': ['StandardCompatibility']} })
    version: Optional[str] = Field(default=None, description="""If applicable, the most recent version of the standard that the product is known to be compatible with, e.g., 4.2.5""", json_schema_extra = { "linkml_meta": {'domain_of': ['Resource', 'StandardCompatibility']} })


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
NamedThing.model_rebuild()
Registry.model_rebuild()
Contact.model_rebuild()
Resource.model_rebuild()
KnowledgeGraph.model_rebuild()
DataSource.model_rebuild()
DataModel.model_rebuild()
Ontology.model_rebuild()
Aggregator.model_rebuild()
Product.model_rebuild()
GraphProduct.model_rebuild()
DataModelProduct.model_rebuild()
OntologyProduct.model_rebuild()
MappingProduct.model_rebuild()
ProcessProduct.model_rebuild()
GraphicalInterface.model_rebuild()
ProgrammingInterface.model_rebuild()
DocumentationProduct.model_rebuild()
ContactDetails.model_rebuild()
SourceAssociation.model_rebuild()
Individual.model_rebuild()
Organization.model_rebuild()
FundingSource.model_rebuild()
License.model_rebuild()
Publication.model_rebuild()
Usage.model_rebuild()
StandardCompatibility.model_rebuild()
