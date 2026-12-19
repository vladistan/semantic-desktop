# Copyright 2007, NEPOMUK Consortium
# Copyright 2007-2009, DFKI
# Copyright 2009-2010, Evgeny Egorochkin <phreedom.stdin@gmail.com>
# Copyright 2009, Leo Sauermann <leo.sauermann@dfki.de>
# Copyright 2009-2012, Sebastian Trueg <trueg@kde.org>
# Copyright 2010, Andrew Lake <jamboarder@yahoo.com>
# Licence: https://semanticdesktop.link/licence/

# id: https://w3id.org/semanticdesktop/nuao
# description: The NUAO vocabulary, adapted from its upstream source.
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
LEGACY_NUAO = CurieNamespace('legacy_nuao', 'http://www.semanticdesktop.org/ontologies/2010/01/25/nuao#')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
NUAO = CurieNamespace('nuao', 'https://w3id.org/semanticdesktop/nuao#')
RDFS = CurieNamespace('rdfs', 'http://www.w3.org/2000/01/rdf-schema#')
XSD = CurieNamespace('xsd', 'http://www.w3.org/2001/XMLSchema#')
DEFAULT_ = NUAO


# Types
class XsdDuration(String):
    """ A length of time in the XML Schema duration form. """
    type_class_uri = XSD["duration"]
    type_class_curie = "xsd:duration"
    type_name = "xsdDuration"
    type_model_uri = NUAO.XsdDuration


# Class references
class ResourceId(URIorCURIE):
    pass


class EventId(ResourceId):
    pass


class DesktopEventId(EventId):
    pass


class FocusEventId(DesktopEventId):
    pass


class ModificationEventId(DesktopEventId):
    pass


class UsageEventId(DesktopEventId):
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
    class_model_uri: ClassVar[URIRef] = NUAO.Resource

    id: Union[str, ResourceId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ResourceId):
            self.id = ResourceId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Event(Resource):
    """
    An event: activity that have a specific start datetime and possibly a duration
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NUAO["Event"]
    class_class_curie: ClassVar[str] = "nuao:Event"
    class_name: ClassVar[str] = "Event"
    class_model_uri: ClassVar[URIRef] = NUAO.Event

    id: Union[str, EventId] = None
    initiatingAgent: Union[str, ResourceId] = None
    targettedResource: Union[Union[str, ResourceId], list[Union[str, ResourceId]]] = None
    duration: Optional[Union[str, XsdDuration]] = None
    end: Optional[Union[str, XSDDateTime]] = None
    involves: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    start: Optional[Union[str, XSDDateTime]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, EventId):
            self.id = EventId(self.id)

        if self._is_empty(self.initiatingAgent):
            self.MissingRequiredField("initiatingAgent")
        if not isinstance(self.initiatingAgent, ResourceId):
            self.initiatingAgent = ResourceId(self.initiatingAgent)

        if self._is_empty(self.targettedResource):
            self.MissingRequiredField("targettedResource")
        if not isinstance(self.targettedResource, list):
            self.targettedResource = [self.targettedResource] if self.targettedResource is not None else []
        self.targettedResource = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.targettedResource]

        if self.duration is not None and not isinstance(self.duration, XsdDuration):
            self.duration = XsdDuration(self.duration)

        if self.end is not None and not isinstance(self.end, XSDDateTime):
            self.end = XSDDateTime(self.end)

        if not isinstance(self.involves, list):
            self.involves = [self.involves] if self.involves is not None else []
        self.involves = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.involves]

        if self.start is not None and not isinstance(self.start, XSDDateTime):
            self.start = XSDDateTime(self.start)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DesktopEvent(Event):
    """
    A desktop event: activity performed by an user. A "hook" class that should be extended by other ontologies such as
    desktop service ontology to specify which application or service was involved in the desktop event.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NUAO["DesktopEvent"]
    class_class_curie: ClassVar[str] = "nuao:DesktopEvent"
    class_name: ClassVar[str] = "DesktopEvent"
    class_model_uri: ClassVar[URIRef] = NUAO.DesktopEvent

    id: Union[str, DesktopEventId] = None
    initiatingAgent: Union[str, ResourceId] = None
    targettedResource: Union[Union[str, ResourceId], list[Union[str, ResourceId]]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DesktopEventId):
            self.id = DesktopEventId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class FocusEvent(DesktopEvent):
    """
    An event which refers to the timespan in which a resource was in the focus of the user.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NUAO["FocusEvent"]
    class_class_curie: ClassVar[str] = "nuao:FocusEvent"
    class_name: ClassVar[str] = "FocusEvent"
    class_model_uri: ClassVar[URIRef] = NUAO.FocusEvent

    id: Union[str, FocusEventId] = None
    initiatingAgent: Union[str, ResourceId] = None
    targettedResource: Union[Union[str, ResourceId], list[Union[str, ResourceId]]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, FocusEventId):
            self.id = FocusEventId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ModificationEvent(DesktopEvent):
    """
    An event that lead to changes of the resource that are meaningful to the user
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NUAO["ModificationEvent"]
    class_class_curie: ClassVar[str] = "nuao:ModificationEvent"
    class_name: ClassVar[str] = "ModificationEvent"
    class_model_uri: ClassVar[URIRef] = NUAO.ModificationEvent

    id: Union[str, ModificationEventId] = None
    initiatingAgent: Union[str, ResourceId] = None
    targettedResource: Union[Union[str, ResourceId], list[Union[str, ResourceId]]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ModificationEventId):
            self.id = ModificationEventId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UsageEvent(DesktopEvent):
    """
    An event of primary or intended use of the resource by the user. Primary or intended use is defined as the use by
    the consumer of the resource, such as watching a movie or listening to a song. Not to be confused with a low-level
    read on a file.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NUAO["UsageEvent"]
    class_class_curie: ClassVar[str] = "nuao:UsageEvent"
    class_name: ClassVar[str] = "UsageEvent"
    class_model_uri: ClassVar[URIRef] = NUAO.UsageEvent

    id: Union[str, UsageEventId] = None
    initiatingAgent: Union[str, ResourceId] = None
    targettedResource: Union[Union[str, ResourceId], list[Union[str, ResourceId]]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, UsageEventId):
            self.id = UsageEventId(self.id)

        super().__post_init__(**kwargs)


# Enumerations


# Slots
class slots:
    pass

slots.duration = Slot(uri=NUAO.duration, name="duration", curie=NUAO.curie('duration'),
                   model_uri=NUAO.duration, domain=Event, range=Optional[Union[str, XsdDuration]])

slots.end = Slot(uri=NUAO.end, name="end", curie=NUAO.curie('end'),
                   model_uri=NUAO.end, domain=Event, range=Optional[Union[str, XSDDateTime]])

slots.eventCount = Slot(uri=NUAO.eventCount, name="eventCount", curie=NUAO.curie('eventCount'),
                   model_uri=NUAO.eventCount, domain=None, range=Optional[int])

slots.firstEvent = Slot(uri=NUAO.firstEvent, name="firstEvent", curie=NUAO.curie('firstEvent'),
                   model_uri=NUAO.firstEvent, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.firstModification = Slot(uri=NUAO.firstModification, name="firstModification", curie=NUAO.curie('firstModification'),
                   model_uri=NUAO.firstModification, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.firstUsage = Slot(uri=NUAO.firstUsage, name="firstUsage", curie=NUAO.curie('firstUsage'),
                   model_uri=NUAO.firstUsage, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.initiatingAgent = Slot(uri=NUAO.initiatingAgent, name="initiatingAgent", curie=NUAO.curie('initiatingAgent'),
                   model_uri=NUAO.initiatingAgent, domain=Event, range=Union[str, ResourceId])

slots.involves = Slot(uri=NUAO.involves, name="involves", curie=NUAO.curie('involves'),
                   model_uri=NUAO.involves, domain=Event, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.lastEvent = Slot(uri=NUAO.lastEvent, name="lastEvent", curie=NUAO.curie('lastEvent'),
                   model_uri=NUAO.lastEvent, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.lastModification = Slot(uri=NUAO.lastModification, name="lastModification", curie=NUAO.curie('lastModification'),
                   model_uri=NUAO.lastModification, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.lastUsage = Slot(uri=NUAO.lastUsage, name="lastUsage", curie=NUAO.curie('lastUsage'),
                   model_uri=NUAO.lastUsage, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.modificationCount = Slot(uri=NUAO.modificationCount, name="modificationCount", curie=NUAO.curie('modificationCount'),
                   model_uri=NUAO.modificationCount, domain=None, range=Optional[int])

slots.start = Slot(uri=NUAO.start, name="start", curie=NUAO.curie('start'),
                   model_uri=NUAO.start, domain=Event, range=Optional[Union[str, XSDDateTime]])

slots.targettedResource = Slot(uri=NUAO.targettedResource, name="targettedResource", curie=NUAO.curie('targettedResource'),
                   model_uri=NUAO.targettedResource, domain=Event, range=Union[Union[str, ResourceId], list[Union[str, ResourceId]]])

slots.totalEventDuration = Slot(uri=NUAO.totalEventDuration, name="totalEventDuration", curie=NUAO.curie('totalEventDuration'),
                   model_uri=NUAO.totalEventDuration, domain=None, range=Optional[Union[str, XsdDuration]])

slots.totalFocusDuration = Slot(uri=NUAO.totalFocusDuration, name="totalFocusDuration", curie=NUAO.curie('totalFocusDuration'),
                   model_uri=NUAO.totalFocusDuration, domain=None, range=Optional[Union[str, XsdDuration]])

slots.totalModificationDuration = Slot(uri=NUAO.totalModificationDuration, name="totalModificationDuration", curie=NUAO.curie('totalModificationDuration'),
                   model_uri=NUAO.totalModificationDuration, domain=None, range=Optional[Union[str, XsdDuration]])

slots.totalUsageDuration = Slot(uri=NUAO.totalUsageDuration, name="totalUsageDuration", curie=NUAO.curie('totalUsageDuration'),
                   model_uri=NUAO.totalUsageDuration, domain=None, range=Optional[Union[str, XsdDuration]])

slots.usageCount = Slot(uri=NUAO.usageCount, name="usageCount", curie=NUAO.curie('usageCount'),
                   model_uri=NUAO.usageCount, domain=None, range=Optional[int])

slots.id = Slot(uri=BASE.id, name="id", curie=BASE.curie('id'),
                   model_uri=NUAO.id, domain=None, range=URIRef)

