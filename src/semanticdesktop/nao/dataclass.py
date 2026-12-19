# Copyright 2007, NEPOMUK Consortium
# Copyright 2007-2009, DFKI
# Copyright 2009-2010, Evgeny Egorochkin <phreedom.stdin@gmail.com>
# Copyright 2009, Leo Sauermann <leo.sauermann@dfki.de>
# Copyright 2009-2012, Sebastian Trueg <trueg@kde.org>
# Copyright 2010, Andrew Lake <jamboarder@yahoo.com>
# Licence: https://semanticdesktop.link/licence/

# id: https://w3id.org/semanticdesktop/nao
# description: The NAO vocabulary, adapted from its upstream source.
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

from linkml_runtime.linkml_model.types import Boolean, Datetime, Float, Integer, String, Uriorcurie
from linkml_runtime.utils.metamodelcore import Bool, URIorCURIE, XSDDateTime

metamodel_version = "1.12.0"
version = "0.2.1"

# Namespaces
BASE = CurieNamespace('base', 'https://w3id.org/semanticdesktop/base#')
LEGACY_NAO = CurieNamespace('legacy_nao', 'http://www.semanticdesktop.org/ontologies/2007/08/15/nao#')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
NAO = CurieNamespace('nao', 'https://w3id.org/semanticdesktop/nao#')
RDFS = CurieNamespace('rdfs', 'http://www.w3.org/2000/01/rdf-schema#')
XSD = CurieNamespace('xsd', 'http://www.w3.org/2001/XMLSchema#')
DEFAULT_ = NAO


# Types
class XsdDuration(String):
    """ A length of time in the XML Schema duration form. """
    type_class_uri = XSD["duration"]
    type_class_curie = "xsd:duration"
    type_name = "xsdDuration"
    type_model_uri = NAO.XsdDuration


# Class references
class ResourceId(URIorCURIE):
    pass


class AgentId(ResourceId):
    pass


class PartyId(ResourceId):
    pass


class SymbolId(ResourceId):
    pass


class FreeDesktopIconId(SymbolId):
    pass


class TagId(ResourceId):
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
    class_model_uri: ClassVar[URIRef] = NAO.Resource

    id: Union[str, ResourceId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ResourceId):
            self.id = ResourceId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Agent(Resource):
    """
    An agent is the artificial counterpart to nao:Party. It can be a software component or some service.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NAO["Agent"]
    class_class_curie: ClassVar[str] = "nao:Agent"
    class_name: ClassVar[str] = "Agent"
    class_model_uri: ClassVar[URIRef] = NAO.Agent

    id: Union[str, AgentId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, AgentId):
            self.id = AgentId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Party(Resource):
    """
    Represents a single or a group of individuals
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NAO["Party"]
    class_class_curie: ClassVar[str] = "nao:Party"
    class_name: ClassVar[str] = "Party"
    class_model_uri: ClassVar[URIRef] = NAO.Party

    id: Union[str, PartyId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, PartyId):
            self.id = PartyId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Symbol(Resource):
    """
    Represents a symbol, a visual representation of a resource. Typically a local or remote file would be double-typed
    to be used as a symbol. An alternative is nao:FreeDesktopIcon.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NAO["Symbol"]
    class_class_curie: ClassVar[str] = "nao:Symbol"
    class_name: ClassVar[str] = "Symbol"
    class_model_uri: ClassVar[URIRef] = NAO.Symbol

    id: Union[str, SymbolId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SymbolId):
            self.id = SymbolId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class FreeDesktopIcon(Symbol):
    """
    Represents a desktop icon as defined in the FreeDesktop Icon Naming Standard
    (http://standards.freedesktop.org/icon-naming-spec/icon-naming-spec-latest.html).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NAO["FreeDesktopIcon"]
    class_class_curie: ClassVar[str] = "nao:FreeDesktopIcon"
    class_name: ClassVar[str] = "FreeDesktopIcon"
    class_model_uri: ClassVar[URIRef] = NAO.FreeDesktopIcon

    id: Union[str, FreeDesktopIconId] = None
    iconName: Union[str, list[str]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, FreeDesktopIconId):
            self.id = FreeDesktopIconId(self.id)

        if self._is_empty(self.iconName):
            self.MissingRequiredField("iconName")
        if not isinstance(self.iconName, list):
            self.iconName = [self.iconName] if self.iconName is not None else []
        self.iconName = [v if isinstance(v, str) else str(v) for v in self.iconName]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Tag(Resource):
    """
    Represents a generic tag
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NAO["Tag"]
    class_class_curie: ClassVar[str] = "nao:Tag"
    class_name: ClassVar[str] = "Tag"
    class_model_uri: ClassVar[URIRef] = NAO.Tag

    id: Union[str, TagId] = None
    isTagFor: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TagId):
            self.id = TagId(self.id)

        if not isinstance(self.isTagFor, list):
            self.isTagFor = [self.isTagFor] if self.isTagFor is not None else []
        self.isTagFor = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.isTagFor]

        super().__post_init__(**kwargs)


# Enumerations


# Slots
class slots:
    pass

slots.altLabel = Slot(uri=NAO.altLabel, name="altLabel", curie=NAO.curie('altLabel'),
                   model_uri=NAO.altLabel, domain=None, range=Optional[Union[str, list[str]]])

slots.altSymbol = Slot(uri=NAO.altSymbol, name="altSymbol", curie=NAO.curie('altSymbol'),
                   model_uri=NAO.altSymbol, domain=None, range=Optional[Union[Union[str, SymbolId], list[Union[str, SymbolId]]]])

slots.annotation = Slot(uri=NAO.annotation, name="annotation", curie=NAO.curie('annotation'),
                   model_uri=NAO.annotation, domain=None, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.contributor = Slot(uri=NAO.contributor, name="contributor", curie=NAO.curie('contributor'),
                   model_uri=NAO.contributor, domain=None, range=Optional[Union[Union[str, PartyId], list[Union[str, PartyId]]]])

slots.created = Slot(uri=NAO.created, name="created", curie=NAO.curie('created'),
                   model_uri=NAO.created, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.creator = Slot(uri=NAO.creator, name="creator", curie=NAO.curie('creator'),
                   model_uri=NAO.creator, domain=None, range=Optional[Union[str, PartyId]])

slots.deprecated = Slot(uri=NAO.deprecated, name="deprecated", curie=NAO.curie('deprecated'),
                   model_uri=NAO.deprecated, domain=None, range=Optional[Union[str, ResourceId]])

slots.description = Slot(uri=NAO.description, name="description", curie=NAO.curie('description'),
                   model_uri=NAO.description, domain=None, range=Optional[Union[str, list[str]]])

slots.engineeringTool = Slot(uri=NAO.engineeringTool, name="engineeringTool", curie=NAO.curie('engineeringTool'),
                   model_uri=NAO.engineeringTool, domain=None, range=Optional[Union[str, list[str]]])

slots.hasDefaultNamespace = Slot(uri=NAO.hasDefaultNamespace, name="hasDefaultNamespace", curie=NAO.curie('hasDefaultNamespace'),
                   model_uri=NAO.hasDefaultNamespace, domain=None, range=Optional[str])

slots.hasDefaultNamespaceAbbreviation = Slot(uri=NAO.hasDefaultNamespaceAbbreviation, name="hasDefaultNamespaceAbbreviation", curie=NAO.curie('hasDefaultNamespaceAbbreviation'),
                   model_uri=NAO.hasDefaultNamespaceAbbreviation, domain=None, range=Optional[str])

slots.hasSubResource = Slot(uri=NAO.hasSubResource, name="hasSubResource", curie=NAO.curie('hasSubResource'),
                   model_uri=NAO.hasSubResource, domain=Resource, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.hasSuperResource = Slot(uri=NAO.hasSuperResource, name="hasSuperResource", curie=NAO.curie('hasSuperResource'),
                   model_uri=NAO.hasSuperResource, domain=Resource, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.hasSymbol = Slot(uri=NAO.hasSymbol, name="hasSymbol", curie=NAO.curie('hasSymbol'),
                   model_uri=NAO.hasSymbol, domain=None, range=Optional[Union[Union[str, SymbolId], list[Union[str, SymbolId]]]])

slots.hasTag = Slot(uri=NAO.hasTag, name="hasTag", curie=NAO.curie('hasTag'),
                   model_uri=NAO.hasTag, domain=Resource, range=Optional[Union[Union[str, TagId], list[Union[str, TagId]]]])

slots.hasTopic = Slot(uri=NAO.hasTopic, name="hasTopic", curie=NAO.curie('hasTopic'),
                   model_uri=NAO.hasTopic, domain=Resource, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.iconName = Slot(uri=NAO.iconName, name="iconName", curie=NAO.curie('iconName'),
                   model_uri=NAO.iconName, domain=FreeDesktopIcon, range=Union[str, list[str]])

slots.identifier = Slot(uri=NAO.identifier, name="identifier", curie=NAO.curie('identifier'),
                   model_uri=NAO.identifier, domain=None, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.isDataGraphFor = Slot(uri=NAO.isDataGraphFor, name="isDataGraphFor", curie=NAO.curie('isDataGraphFor'),
                   model_uri=NAO.isDataGraphFor, domain=None, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.isRelated = Slot(uri=NAO.isRelated, name="isRelated", curie=NAO.curie('isRelated'),
                   model_uri=NAO.isRelated, domain=None, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.isTagFor = Slot(uri=NAO.isTagFor, name="isTagFor", curie=NAO.curie('isTagFor'),
                   model_uri=NAO.isTagFor, domain=Tag, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.isTopicOf = Slot(uri=NAO.isTopicOf, name="isTopicOf", curie=NAO.curie('isTopicOf'),
                   model_uri=NAO.isTopicOf, domain=Resource, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.lastModified = Slot(uri=NAO.lastModified, name="lastModified", curie=NAO.curie('lastModified'),
                   model_uri=NAO.lastModified, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.maintainedBy = Slot(uri=NAO.maintainedBy, name="maintainedBy", curie=NAO.curie('maintainedBy'),
                   model_uri=NAO.maintainedBy, domain=None, range=Optional[Union[Union[str, AgentId], list[Union[str, AgentId]]]])

slots.modified = Slot(uri=NAO.modified, name="modified", curie=NAO.curie('modified'),
                   model_uri=NAO.modified, domain=None, range=Optional[Union[Union[str, XSDDateTime], list[Union[str, XSDDateTime]]]])

slots.numericRating = Slot(uri=NAO.numericRating, name="numericRating", curie=NAO.curie('numericRating'),
                   model_uri=NAO.numericRating, domain=None, range=Optional[int])

slots.personalIdentifier = Slot(uri=NAO.personalIdentifier, name="personalIdentifier", curie=NAO.curie('personalIdentifier'),
                   model_uri=NAO.personalIdentifier, domain=None, range=Optional[Union[str, list[str]]])

slots.pluralPrefLabel = Slot(uri=NAO.pluralPrefLabel, name="pluralPrefLabel", curie=NAO.curie('pluralPrefLabel'),
                   model_uri=NAO.pluralPrefLabel, domain=None, range=Optional[str])

slots.prefLabel = Slot(uri=NAO.prefLabel, name="prefLabel", curie=NAO.curie('prefLabel'),
                   model_uri=NAO.prefLabel, domain=None, range=Optional[str])

slots.prefSymbol = Slot(uri=NAO.prefSymbol, name="prefSymbol", curie=NAO.curie('prefSymbol'),
                   model_uri=NAO.prefSymbol, domain=None, range=Optional[Union[str, SymbolId]])

slots.rating = Slot(uri=NAO.rating, name="rating", curie=NAO.curie('rating'),
                   model_uri=NAO.rating, domain=None, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.score = Slot(uri=NAO.score, name="score", curie=NAO.curie('score'),
                   model_uri=NAO.score, domain=None, range=Optional[float])

slots.scoreParameter = Slot(uri=NAO.scoreParameter, name="scoreParameter", curie=NAO.curie('scoreParameter'),
                   model_uri=NAO.scoreParameter, domain=None, range=Optional[Union[float, list[float]]])

slots.serializationLanguage = Slot(uri=NAO.serializationLanguage, name="serializationLanguage", curie=NAO.curie('serializationLanguage'),
                   model_uri=NAO.serializationLanguage, domain=None, range=Optional[str])

slots.status = Slot(uri=NAO.status, name="status", curie=NAO.curie('status'),
                   model_uri=NAO.status, domain=None, range=Optional[str])

slots.userVisible = Slot(uri=NAO.userVisible, name="userVisible", curie=NAO.curie('userVisible'),
                   model_uri=NAO.userVisible, domain=None, range=Optional[Union[bool, Bool]])

slots.version = Slot(uri=NAO.version, name="version", curie=NAO.curie('version'),
                   model_uri=NAO.version, domain=None, range=Optional[float])

slots.id = Slot(uri=BASE.id, name="id", curie=BASE.curie('id'),
                   model_uri=NAO.id, domain=None, range=URIRef)

