# Copyright 2007, NEPOMUK Consortium
# Copyright 2007-2009, DFKI
# Copyright 2009-2010, Evgeny Egorochkin <phreedom.stdin@gmail.com>
# Copyright 2009, Leo Sauermann <leo.sauermann@dfki.de>
# Copyright 2009-2012, Sebastian Trueg <trueg@kde.org>
# Copyright 2010, Andrew Lake <jamboarder@yahoo.com>
# Licence: https://semanticdesktop.link/licence/

# id: https://w3id.org/semanticdesktop/nie
# description: The NIE vocabulary, adapted from its upstream source.
# license: BSD-style terms of the upstream LICENSE (upstream offers BSD-style or CC BY-SA 3.0): https://semanticdesktop.link/licence/

import dataclasses
import re
from dataclasses import dataclass
from datetime import (
    date,
    datetime,
    time
)
from typing import (
    Any,
    ClassVar,
    Dict,
    List,
    Optional,
    Union
)

from jsonasobj2 import (
    JsonObj,
    as_dict
)
from linkml_runtime.linkml_model.meta import (
    EnumDefinition,
    PermissibleValue,
    PvFormulaOptions
)
from linkml_runtime.utils.curienamespace import CurieNamespace
from linkml_runtime.utils.enumerations import EnumDefinitionImpl
from linkml_runtime.utils.formatutils import (
    camelcase,
    sfx,
    underscore
)
from linkml_runtime.utils.metamodelcore import (
    bnode,
    empty_dict,
    empty_list
)
from linkml_runtime.utils.slot import Slot
from linkml_runtime.utils.yamlutils import (
    YAMLRoot,
    extended_float,
    extended_int,
    extended_str
)
from rdflib import (
    Namespace,
    URIRef
)

from linkml_runtime.linkml_model.types import Datetime, Integer, String, Uriorcurie
from linkml_runtime.utils.metamodelcore import URIorCURIE, XSDDateTime

metamodel_version = "1.12.0"
version = "0.2.1"

# Namespaces
BASE = CurieNamespace('base', 'https://w3id.org/semanticdesktop/base#')
LEGACY_NIE = CurieNamespace('legacy_nie', 'http://www.semanticdesktop.org/ontologies/2007/01/19/nie#')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
NIE = CurieNamespace('nie', 'https://w3id.org/semanticdesktop/nie#')
RDFS = CurieNamespace('rdfs', 'http://www.w3.org/2000/01/rdf-schema#')
XSD = CurieNamespace('xsd', 'http://www.w3.org/2001/XMLSchema#')
DEFAULT_ = NIE


# Types
class XsdDuration(String):
    """ A length of time in the XML Schema duration form. """
    type_class_uri = XSD["duration"]
    type_class_curie = "xsd:duration"
    type_name = "xsdDuration"
    type_model_uri = NIE.XsdDuration


# Class references
class ResourceId(URIorCURIE):
    pass


class DataObjectId(ResourceId):
    pass


class DataSourceId(ResourceId):
    pass


class InformationElementId(ResourceId):
    pass


@dataclass(repr=False)
class Resource(YAMLRoot):
    """
    Anything that has an identifier; the root of every module.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = RDFS["Resource"]
    class_class_curie: ClassVar[str] = "rdfs:Resource"
    class_name: ClassVar[str] = "Resource"
    class_model_uri: ClassVar[URIRef] = NIE.Resource

    id: Union[str, ResourceId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ResourceId):
            self.id = ResourceId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DataObject(Resource):
    """
    A unit of data that is created, annotated and processed on the user desktop. It represents a native structure the
    user works with. The usage of the term 'native' is important. It means that a DataObject can be directly mapped to
    a data structure maintained by a native application. This may be a file, a set of files or a part of a file. The
    granularity depends on the user. This class is not intended to be instantiated by itself. Use more specific
    subclasses.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NIE["DataObject"]
    class_class_curie: ClassVar[str] = "nie:DataObject"
    class_name: ClassVar[str] = "DataObject"
    class_model_uri: ClassVar[URIRef] = NIE.DataObject

    id: Union[str, DataObjectId] = None
    dataSource: Union[Union[str, DataSourceId], list[Union[str, DataSourceId]]] = None
    byteSize: Optional[int] = None
    coreGraph: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    created: Optional[Union[str, XSDDateTime]] = None
    interpretedAs: Optional[Union[Union[str, InformationElementId], list[Union[str, InformationElementId]]]] = empty_list()
    isPartOf: Optional[Union[Union[str, InformationElementId], list[Union[str, InformationElementId]]]] = empty_list()
    lastModified: Optional[Union[str, XSDDateTime]] = None
    lastRefreshed: Optional[Union[str, XSDDateTime]] = None
    modified: Optional[Union[Union[str, XSDDateTime], list[Union[str, XSDDateTime]]]] = empty_list()
    url: Optional[Union[str, ResourceId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DataObjectId):
            self.id = DataObjectId(self.id)

        if self._is_empty(self.dataSource):
            self.MissingRequiredField("dataSource")
        if not isinstance(self.dataSource, list):
            self.dataSource = [self.dataSource] if self.dataSource is not None else []
        self.dataSource = [v if isinstance(v, DataSourceId) else DataSourceId(v) for v in self.dataSource]

        if self.byteSize is not None and not isinstance(self.byteSize, int):
            self.byteSize = int(self.byteSize)

        if not isinstance(self.coreGraph, list):
            self.coreGraph = [self.coreGraph] if self.coreGraph is not None else []
        self.coreGraph = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.coreGraph]

        if self.created is not None and not isinstance(self.created, XSDDateTime):
            self.created = XSDDateTime(self.created)

        if not isinstance(self.interpretedAs, list):
            self.interpretedAs = [self.interpretedAs] if self.interpretedAs is not None else []
        self.interpretedAs = [v if isinstance(v, InformationElementId) else InformationElementId(v) for v in self.interpretedAs]

        if not isinstance(self.isPartOf, list):
            self.isPartOf = [self.isPartOf] if self.isPartOf is not None else []
        self.isPartOf = [v if isinstance(v, InformationElementId) else InformationElementId(v) for v in self.isPartOf]

        if self.lastModified is not None and not isinstance(self.lastModified, XSDDateTime):
            self.lastModified = XSDDateTime(self.lastModified)

        if self.lastRefreshed is not None and not isinstance(self.lastRefreshed, XSDDateTime):
            self.lastRefreshed = XSDDateTime(self.lastRefreshed)

        if not isinstance(self.modified, list):
            self.modified = [self.modified] if self.modified is not None else []
        self.modified = [v if isinstance(v, XSDDateTime) else XSDDateTime(v) for v in self.modified]

        if self.url is not None and not isinstance(self.url, ResourceId):
            self.url = ResourceId(self.url)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DataSource(Resource):
    """
    A superclass for all entities from which DataObjects can be extracted. Each entity represents a native application
    or some other system that manages information that may be of interest to the user of the Semantic Desktop.
    Subclasses may include FileSystems, Mailboxes, Calendars, websites etc. The exact choice of subclasses and their
    properties is considered application-specific. Each data extraction application is supposed to provide it's own
    DataSource ontology. Such an ontology should contain supported data source types coupled with properties necessary
    for the application to gain access to the data sources. (paths, urls, passwords etc...)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NIE["DataSource"]
    class_class_curie: ClassVar[str] = "nie:DataSource"
    class_name: ClassVar[str] = "DataSource"
    class_model_uri: ClassVar[URIRef] = NIE.DataSource

    id: Union[str, DataSourceId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DataSourceId):
            self.id = DataSourceId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class InformationElement(Resource):
    """
    A unit of content the user works with. This is a superclass for all interpretations of a DataObject.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NIE["InformationElement"]
    class_class_curie: ClassVar[str] = "nie:InformationElement"
    class_name: ClassVar[str] = "InformationElement"
    class_model_uri: ClassVar[URIRef] = NIE.InformationElement

    id: Union[str, InformationElementId] = None
    characterSet: Optional[str] = None
    comment: Optional[Union[str, list[str]]] = empty_list()
    contentCreated: Optional[Union[str, XSDDateTime]] = None
    contentLastModified: Optional[Union[str, XSDDateTime]] = None
    contentModified: Optional[Union[Union[str, XSDDateTime], list[Union[str, XSDDateTime]]]] = empty_list()
    contentSize: Optional[int] = None
    description: Optional[Union[str, list[str]]] = empty_list()
    generator: Optional[Union[str, list[str]]] = empty_list()
    generatorOption: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    hasLogicalPart: Optional[Union[Union[str, InformationElementId], list[Union[str, InformationElementId]]]] = empty_list()
    hasPart: Optional[Union[Union[str, DataObjectId], list[Union[str, DataObjectId]]]] = empty_list()
    htmlContent: Optional[str] = None
    identifier: Optional[Union[str, list[str]]] = empty_list()
    informationElementDate: Optional[Union[Union[str, XSDDateTime], list[Union[str, XSDDateTime]]]] = empty_list()
    isLogicalPartOf: Optional[Union[Union[str, InformationElementId], list[Union[str, InformationElementId]]]] = empty_list()
    isStoredAs: Optional[Union[Union[str, DataObjectId], list[Union[str, DataObjectId]]]] = empty_list()
    keyword: Optional[Union[str, list[str]]] = empty_list()
    language: Optional[str] = None
    legal: Optional[Union[str, list[str]]] = empty_list()
    links: Optional[Union[Union[str, DataObjectId], list[Union[str, DataObjectId]]]] = empty_list()
    mimeType: Optional[str] = None
    plainTextContent: Optional[str] = None
    relatedTo: Optional[Union[Union[str, DataObjectId], list[Union[str, DataObjectId]]]] = empty_list()
    rootElementOf: Optional[Union[Union[str, DataSourceId], list[Union[str, DataSourceId]]]] = empty_list()
    subject: Optional[Union[str, list[str]]] = empty_list()
    title: Optional[str] = None
    version: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, InformationElementId):
            self.id = InformationElementId(self.id)

        if self.characterSet is not None and not isinstance(self.characterSet, str):
            self.characterSet = str(self.characterSet)

        if not isinstance(self.comment, list):
            self.comment = [self.comment] if self.comment is not None else []
        self.comment = [v if isinstance(v, str) else str(v) for v in self.comment]

        if self.contentCreated is not None and not isinstance(self.contentCreated, XSDDateTime):
            self.contentCreated = XSDDateTime(self.contentCreated)

        if self.contentLastModified is not None and not isinstance(self.contentLastModified, XSDDateTime):
            self.contentLastModified = XSDDateTime(self.contentLastModified)

        if not isinstance(self.contentModified, list):
            self.contentModified = [self.contentModified] if self.contentModified is not None else []
        self.contentModified = [v if isinstance(v, XSDDateTime) else XSDDateTime(v) for v in self.contentModified]

        if self.contentSize is not None and not isinstance(self.contentSize, int):
            self.contentSize = int(self.contentSize)

        if not isinstance(self.description, list):
            self.description = [self.description] if self.description is not None else []
        self.description = [v if isinstance(v, str) else str(v) for v in self.description]

        if not isinstance(self.generator, list):
            self.generator = [self.generator] if self.generator is not None else []
        self.generator = [v if isinstance(v, str) else str(v) for v in self.generator]

        if not isinstance(self.generatorOption, list):
            self.generatorOption = [self.generatorOption] if self.generatorOption is not None else []
        self.generatorOption = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.generatorOption]

        if not isinstance(self.hasLogicalPart, list):
            self.hasLogicalPart = [self.hasLogicalPart] if self.hasLogicalPart is not None else []
        self.hasLogicalPart = [v if isinstance(v, InformationElementId) else InformationElementId(v) for v in self.hasLogicalPart]

        if not isinstance(self.hasPart, list):
            self.hasPart = [self.hasPart] if self.hasPart is not None else []
        self.hasPart = [v if isinstance(v, DataObjectId) else DataObjectId(v) for v in self.hasPart]

        if self.htmlContent is not None and not isinstance(self.htmlContent, str):
            self.htmlContent = str(self.htmlContent)

        if not isinstance(self.identifier, list):
            self.identifier = [self.identifier] if self.identifier is not None else []
        self.identifier = [v if isinstance(v, str) else str(v) for v in self.identifier]

        if not isinstance(self.informationElementDate, list):
            self.informationElementDate = [self.informationElementDate] if self.informationElementDate is not None else []
        self.informationElementDate = [v if isinstance(v, XSDDateTime) else XSDDateTime(v) for v in self.informationElementDate]

        if not isinstance(self.isLogicalPartOf, list):
            self.isLogicalPartOf = [self.isLogicalPartOf] if self.isLogicalPartOf is not None else []
        self.isLogicalPartOf = [v if isinstance(v, InformationElementId) else InformationElementId(v) for v in self.isLogicalPartOf]

        if not isinstance(self.isStoredAs, list):
            self.isStoredAs = [self.isStoredAs] if self.isStoredAs is not None else []
        self.isStoredAs = [v if isinstance(v, DataObjectId) else DataObjectId(v) for v in self.isStoredAs]

        if not isinstance(self.keyword, list):
            self.keyword = [self.keyword] if self.keyword is not None else []
        self.keyword = [v if isinstance(v, str) else str(v) for v in self.keyword]

        if self.language is not None and not isinstance(self.language, str):
            self.language = str(self.language)

        if not isinstance(self.legal, list):
            self.legal = [self.legal] if self.legal is not None else []
        self.legal = [v if isinstance(v, str) else str(v) for v in self.legal]

        if not isinstance(self.links, list):
            self.links = [self.links] if self.links is not None else []
        self.links = [v if isinstance(v, DataObjectId) else DataObjectId(v) for v in self.links]

        if self.mimeType is not None and not isinstance(self.mimeType, str):
            self.mimeType = str(self.mimeType)

        if self.plainTextContent is not None and not isinstance(self.plainTextContent, str):
            self.plainTextContent = str(self.plainTextContent)

        if not isinstance(self.relatedTo, list):
            self.relatedTo = [self.relatedTo] if self.relatedTo is not None else []
        self.relatedTo = [v if isinstance(v, DataObjectId) else DataObjectId(v) for v in self.relatedTo]

        if not isinstance(self.rootElementOf, list):
            self.rootElementOf = [self.rootElementOf] if self.rootElementOf is not None else []
        self.rootElementOf = [v if isinstance(v, DataSourceId) else DataSourceId(v) for v in self.rootElementOf]

        if not isinstance(self.subject, list):
            self.subject = [self.subject] if self.subject is not None else []
        self.subject = [v if isinstance(v, str) else str(v) for v in self.subject]

        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if not isinstance(self.version, list):
            self.version = [self.version] if self.version is not None else []
        self.version = [v if isinstance(v, str) else str(v) for v in self.version]

        super().__post_init__(**kwargs)


# Enumerations


# Slots
class slots:
    pass

slots.byteSize = Slot(uri=NIE.byteSize, name="byteSize", curie=NIE.curie('byteSize'),
                   model_uri=NIE.byteSize, domain=DataObject, range=Optional[int])

slots.characterSet = Slot(uri=NIE.characterSet, name="characterSet", curie=NIE.curie('characterSet'),
                   model_uri=NIE.characterSet, domain=InformationElement, range=Optional[str])

slots.comment = Slot(uri=NIE.comment, name="comment", curie=NIE.curie('comment'),
                   model_uri=NIE.comment, domain=InformationElement, range=Optional[Union[str, list[str]]])

slots.contentCreated = Slot(uri=NIE.contentCreated, name="contentCreated", curie=NIE.curie('contentCreated'),
                   model_uri=NIE.contentCreated, domain=InformationElement, range=Optional[Union[str, XSDDateTime]])

slots.contentLastModified = Slot(uri=NIE.contentLastModified, name="contentLastModified", curie=NIE.curie('contentLastModified'),
                   model_uri=NIE.contentLastModified, domain=InformationElement, range=Optional[Union[str, XSDDateTime]])

slots.contentModified = Slot(uri=NIE.contentModified, name="contentModified", curie=NIE.curie('contentModified'),
                   model_uri=NIE.contentModified, domain=InformationElement, range=Optional[Union[Union[str, XSDDateTime], list[Union[str, XSDDateTime]]]])

slots.contentSize = Slot(uri=NIE.contentSize, name="contentSize", curie=NIE.curie('contentSize'),
                   model_uri=NIE.contentSize, domain=InformationElement, range=Optional[int])

slots.copyright = Slot(uri=NIE.copyright, name="copyright", curie=NIE.curie('copyright'),
                   model_uri=NIE.copyright, domain=InformationElement, range=Optional[Union[str, list[str]]])

slots.coreGraph = Slot(uri=NIE.coreGraph, name="coreGraph", curie=NIE.curie('coreGraph'),
                   model_uri=NIE.coreGraph, domain=DataObject, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.created = Slot(uri=NIE.created, name="created", curie=NIE.curie('created'),
                   model_uri=NIE.created, domain=DataObject, range=Optional[Union[str, XSDDateTime]])

slots.dataSource = Slot(uri=NIE.dataSource, name="dataSource", curie=NIE.curie('dataSource'),
                   model_uri=NIE.dataSource, domain=DataObject, range=Union[Union[str, DataSourceId], list[Union[str, DataSourceId]]])

slots.depends = Slot(uri=NIE.depends, name="depends", curie=NIE.curie('depends'),
                   model_uri=NIE.depends, domain=InformationElement, range=Optional[Union[Union[str, DataObjectId], list[Union[str, DataObjectId]]]])

slots.description = Slot(uri=NIE.description, name="description", curie=NIE.curie('description'),
                   model_uri=NIE.description, domain=InformationElement, range=Optional[Union[str, list[str]]])

slots.disclaimer = Slot(uri=NIE.disclaimer, name="disclaimer", curie=NIE.curie('disclaimer'),
                   model_uri=NIE.disclaimer, domain=InformationElement, range=Optional[Union[str, list[str]]])

slots.generator = Slot(uri=NIE.generator, name="generator", curie=NIE.curie('generator'),
                   model_uri=NIE.generator, domain=InformationElement, range=Optional[Union[str, list[str]]])

slots.generatorOption = Slot(uri=NIE.generatorOption, name="generatorOption", curie=NIE.curie('generatorOption'),
                   model_uri=NIE.generatorOption, domain=InformationElement, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.hasLogicalPart = Slot(uri=NIE.hasLogicalPart, name="hasLogicalPart", curie=NIE.curie('hasLogicalPart'),
                   model_uri=NIE.hasLogicalPart, domain=InformationElement, range=Optional[Union[Union[str, InformationElementId], list[Union[str, InformationElementId]]]])

slots.hasPart = Slot(uri=NIE.hasPart, name="hasPart", curie=NIE.curie('hasPart'),
                   model_uri=NIE.hasPart, domain=InformationElement, range=Optional[Union[Union[str, DataObjectId], list[Union[str, DataObjectId]]]])

slots.htmlContent = Slot(uri=NIE.htmlContent, name="htmlContent", curie=NIE.curie('htmlContent'),
                   model_uri=NIE.htmlContent, domain=InformationElement, range=Optional[str])

slots.identifier = Slot(uri=NIE.identifier, name="identifier", curie=NIE.curie('identifier'),
                   model_uri=NIE.identifier, domain=InformationElement, range=Optional[Union[str, list[str]]])

slots.informationElementDate = Slot(uri=NIE.informationElementDate, name="informationElementDate", curie=NIE.curie('informationElementDate'),
                   model_uri=NIE.informationElementDate, domain=InformationElement, range=Optional[Union[Union[str, XSDDateTime], list[Union[str, XSDDateTime]]]])

slots.interpretedAs = Slot(uri=NIE.interpretedAs, name="interpretedAs", curie=NIE.curie('interpretedAs'),
                   model_uri=NIE.interpretedAs, domain=DataObject, range=Optional[Union[Union[str, InformationElementId], list[Union[str, InformationElementId]]]])

slots.isLogicalPartOf = Slot(uri=NIE.isLogicalPartOf, name="isLogicalPartOf", curie=NIE.curie('isLogicalPartOf'),
                   model_uri=NIE.isLogicalPartOf, domain=InformationElement, range=Optional[Union[Union[str, InformationElementId], list[Union[str, InformationElementId]]]])

slots.isPartOf = Slot(uri=NIE.isPartOf, name="isPartOf", curie=NIE.curie('isPartOf'),
                   model_uri=NIE.isPartOf, domain=DataObject, range=Optional[Union[Union[str, InformationElementId], list[Union[str, InformationElementId]]]])

slots.isStoredAs = Slot(uri=NIE.isStoredAs, name="isStoredAs", curie=NIE.curie('isStoredAs'),
                   model_uri=NIE.isStoredAs, domain=InformationElement, range=Optional[Union[Union[str, DataObjectId], list[Union[str, DataObjectId]]]])

slots.keyword = Slot(uri=NIE.keyword, name="keyword", curie=NIE.curie('keyword'),
                   model_uri=NIE.keyword, domain=InformationElement, range=Optional[Union[str, list[str]]])

slots.language = Slot(uri=NIE.language, name="language", curie=NIE.curie('language'),
                   model_uri=NIE.language, domain=InformationElement, range=Optional[str])

slots.lastModified = Slot(uri=NIE.lastModified, name="lastModified", curie=NIE.curie('lastModified'),
                   model_uri=NIE.lastModified, domain=DataObject, range=Optional[Union[str, XSDDateTime]])

slots.lastRefreshed = Slot(uri=NIE.lastRefreshed, name="lastRefreshed", curie=NIE.curie('lastRefreshed'),
                   model_uri=NIE.lastRefreshed, domain=DataObject, range=Optional[Union[str, XSDDateTime]])

slots.legal = Slot(uri=NIE.legal, name="legal", curie=NIE.curie('legal'),
                   model_uri=NIE.legal, domain=InformationElement, range=Optional[Union[str, list[str]]])

slots.license = Slot(uri=NIE.license, name="license", curie=NIE.curie('license'),
                   model_uri=NIE.license, domain=InformationElement, range=Optional[Union[str, list[str]]])

slots.licenseType = Slot(uri=NIE.licenseType, name="licenseType", curie=NIE.curie('licenseType'),
                   model_uri=NIE.licenseType, domain=InformationElement, range=Optional[Union[str, list[str]]])

slots.links = Slot(uri=NIE.links, name="links", curie=NIE.curie('links'),
                   model_uri=NIE.links, domain=InformationElement, range=Optional[Union[Union[str, DataObjectId], list[Union[str, DataObjectId]]]])

slots.mimeType = Slot(uri=NIE.mimeType, name="mimeType", curie=NIE.curie('mimeType'),
                   model_uri=NIE.mimeType, domain=InformationElement, range=Optional[str])

slots.modified = Slot(uri=NIE.modified, name="modified", curie=NIE.curie('modified'),
                   model_uri=NIE.modified, domain=DataObject, range=Optional[Union[Union[str, XSDDateTime], list[Union[str, XSDDateTime]]]])

slots.plainTextContent = Slot(uri=NIE.plainTextContent, name="plainTextContent", curie=NIE.curie('plainTextContent'),
                   model_uri=NIE.plainTextContent, domain=InformationElement, range=Optional[str])

slots.relatedTo = Slot(uri=NIE.relatedTo, name="relatedTo", curie=NIE.curie('relatedTo'),
                   model_uri=NIE.relatedTo, domain=InformationElement, range=Optional[Union[Union[str, DataObjectId], list[Union[str, DataObjectId]]]])

slots.rootElementOf = Slot(uri=NIE.rootElementOf, name="rootElementOf", curie=NIE.curie('rootElementOf'),
                   model_uri=NIE.rootElementOf, domain=InformationElement, range=Optional[Union[Union[str, DataSourceId], list[Union[str, DataSourceId]]]])

slots.subject = Slot(uri=NIE.subject, name="subject", curie=NIE.curie('subject'),
                   model_uri=NIE.subject, domain=InformationElement, range=Optional[Union[str, list[str]]])

slots.title = Slot(uri=NIE.title, name="title", curie=NIE.curie('title'),
                   model_uri=NIE.title, domain=InformationElement, range=Optional[str])

slots.url = Slot(uri=NIE.url, name="url", curie=NIE.curie('url'),
                   model_uri=NIE.url, domain=DataObject, range=Optional[Union[str, ResourceId]])

slots.version = Slot(uri=NIE.version, name="version", curie=NIE.curie('version'),
                   model_uri=NIE.version, domain=InformationElement, range=Optional[Union[str, list[str]]])

slots.id = Slot(uri=BASE.id, name="id", curie=BASE.curie('id'),
                   model_uri=NIE.id, domain=None, range=URIRef)

