# Copyright 2007, NEPOMUK Consortium
# Copyright 2007-2009, DFKI
# Copyright 2009-2010, Evgeny Egorochkin <phreedom.stdin@gmail.com>
# Copyright 2009, Leo Sauermann <leo.sauermann@dfki.de>
# Copyright 2009-2012, Sebastian Trueg <trueg@kde.org>
# Copyright 2010, Andrew Lake <jamboarder@yahoo.com>
# Licence: https://semanticdesktop.link/licence/

# id: https://w3id.org/semanticdesktop/ncal
# description: The NCAL vocabulary, adapted from its upstream source.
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

from linkml_runtime.linkml_model.types import Boolean, Date, Datetime, Integer, String, Uriorcurie
from linkml_runtime.utils.metamodelcore import Bool, URIorCURIE, XSDDate, XSDDateTime

metamodel_version = "1.12.0"
version = "0.2.1"

# Namespaces
BASE = CurieNamespace('base', 'https://w3id.org/semanticdesktop/base#')
LEGACY_NCAL = CurieNamespace('legacy_ncal', 'http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
NCAL = CurieNamespace('ncal', 'https://w3id.org/semanticdesktop/ncal#')
RDFS = CurieNamespace('rdfs', 'http://www.w3.org/2000/01/rdf-schema#')
XSD = CurieNamespace('xsd', 'http://www.w3.org/2001/XMLSchema#')
DEFAULT_ = NCAL


# Types
class XsdDuration(String):
    """ A length of time in the XML Schema duration form. """
    type_class_uri = XSD["duration"]
    type_class_curie = "xsd:duration"
    type_name = "xsdDuration"
    type_model_uri = NCAL.XsdDuration


# Class references
class ResourceId(URIorCURIE):
    pass


class AccessClassificationId(ResourceId):
    pass


class AlarmActionId(ResourceId):
    pass


class AttachmentId(ResourceId):
    pass


class AttachmentEncodingId(ResourceId):
    pass


class AttendeeOrOrganizerId(ResourceId):
    pass


class AttendeeId(AttendeeOrOrganizerId):
    pass


class AttendeeRoleId(ResourceId):
    pass


class BydayRulePartId(ResourceId):
    pass


class CalendarId(ResourceId):
    pass


class CalendarDataObjectId(ResourceId):
    pass


class CalendarScaleId(ResourceId):
    pass


class CalendarUserTypeId(ResourceId):
    pass


class EventStatusId(ResourceId):
    pass


class FreebusyTypeId(ResourceId):
    pass


class JournalStatusId(ResourceId):
    pass


class NcalTimeEntityId(ResourceId):
    pass


class NcalDateTimeId(NcalTimeEntityId):
    pass


class NcalPeriodId(NcalTimeEntityId):
    pass


class FreebusyPeriodId(NcalPeriodId):
    pass


class OrganizerId(AttendeeOrOrganizerId):
    pass


class ParticipationStatusId(ResourceId):
    pass


class RecurrenceFrequencyId(ResourceId):
    pass


class RecurrenceIdentifierId(ResourceId):
    pass


class RecurrenceIdentifierRangeId(ResourceId):
    pass


class RecurrenceRuleId(ResourceId):
    pass


class RequestStatusId(ResourceId):
    pass


class TimeTransparencyId(ResourceId):
    pass


class TodoStatusId(ResourceId):
    pass


class TriggerId(ResourceId):
    pass


class TriggerRelationId(ResourceId):
    pass


class UnionParentClassId(ResourceId):
    pass


class UnionOfAlarmEventFreebusyJournalTodoId(UnionParentClassId):
    pass


class AlarmId(UnionOfAlarmEventFreebusyJournalTodoId):
    pass


class EventId(UnionOfAlarmEventFreebusyJournalTodoId):
    pass


class FreebusyId(UnionOfAlarmEventFreebusyJournalTodoId):
    pass


class JournalId(UnionOfAlarmEventFreebusyJournalTodoId):
    pass


class TodoId(UnionOfAlarmEventFreebusyJournalTodoId):
    pass


class UnionOfAlarmEventFreebusyTodoId(UnionParentClassId):
    pass


class UnionOfAlarmEventJournalTodoId(UnionParentClassId):
    pass


class UnionOfAlarmEventTodoId(UnionParentClassId):
    pass


class UnionOfEventFreebusyId(UnionParentClassId):
    pass


class UnionOfEventFreebusyJournalTodoId(UnionParentClassId):
    pass


class UnionOfEventJournalTimezoneTodoId(UnionParentClassId):
    pass


class TimezoneId(UnionOfEventJournalTimezoneTodoId):
    pass


class UnionOfEventJournalTodoId(UnionParentClassId):
    pass


class UnionOfEventTodoId(UnionParentClassId):
    pass


class UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodoId(UnionParentClassId):
    pass


class TimezoneObservanceId(UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodoId):
    pass


class UnionOfTimezoneObservanceEventFreebusyTimezoneTodoId(UnionParentClassId):
    pass


class UnionOfTimezoneObservanceEventJournalTimezoneTodoId(UnionParentClassId):
    pass


class WeekdayId(ResourceId):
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
    class_model_uri: ClassVar[URIRef] = NCAL.Resource

    id: Union[str, ResourceId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ResourceId):
            self.id = ResourceId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AccessClassification(Resource):
    """
    Access classification of a calendar component. Introduced to express
    the set of values for the ncal:class property. The user may use instances
    provided with this ontology or create his/her own with desired semantics.
    See the documentation of ncal:class for details.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["AccessClassification"]
    class_class_curie: ClassVar[str] = "ncal:AccessClassification"
    class_name: ClassVar[str] = "AccessClassification"
    class_model_uri: ClassVar[URIRef] = NCAL.AccessClassification

    id: Union[str, AccessClassificationId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, AccessClassificationId):
            self.id = AccessClassificationId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AlarmAction(Resource):
    """
    Action to be performed on alarm. This class has been introduced to express the limited set of values of the
    ncal:action property. Please refer to the documentation of ncal:action for details.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["AlarmAction"]
    class_class_curie: ClassVar[str] = "ncal:AlarmAction"
    class_name: ClassVar[str] = "AlarmAction"
    class_model_uri: ClassVar[URIRef] = NCAL.AlarmAction

    id: Union[str, AlarmActionId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, AlarmActionId):
            self.id = AlarmActionId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Attachment(Resource):
    """
    An object attached to a calendar entity. This class has been introduced to serve as a structured value of the
    ncal:attach property. See the documentation of ncal:attach for details.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["Attachment"]
    class_class_curie: ClassVar[str] = "ncal:Attachment"
    class_name: ClassVar[str] = "Attachment"
    class_model_uri: ClassVar[URIRef] = NCAL.Attachment

    id: Union[str, AttachmentId] = None
    attachmentContent: Optional[Union[str, list[str]]] = empty_list()
    attachmentUri: Optional[Union[str, ResourceId]] = None
    encoding: Optional[Union[str, AttachmentEncodingId]] = None
    fmttype: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, AttachmentId):
            self.id = AttachmentId(self.id)

        if not isinstance(self.attachmentContent, list):
            self.attachmentContent = [self.attachmentContent] if self.attachmentContent is not None else []
        self.attachmentContent = [v if isinstance(v, str) else str(v) for v in self.attachmentContent]

        if self.attachmentUri is not None and not isinstance(self.attachmentUri, ResourceId):
            self.attachmentUri = ResourceId(self.attachmentUri)

        if self.encoding is not None and not isinstance(self.encoding, AttachmentEncodingId):
            self.encoding = AttachmentEncodingId(self.encoding)

        if self.fmttype is not None and not isinstance(self.fmttype, str):
            self.fmttype = str(self.fmttype)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AttachmentEncoding(Resource):
    """
    Attachment encoding. This class has been introduced to express the limited vocabulary of values for the
    ncal:encoding property. See the documentation of ncal:encoding for details.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["AttachmentEncoding"]
    class_class_curie: ClassVar[str] = "ncal:AttachmentEncoding"
    class_name: ClassVar[str] = "AttachmentEncoding"
    class_model_uri: ClassVar[URIRef] = NCAL.AttachmentEncoding

    id: Union[str, AttachmentEncodingId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, AttachmentEncodingId):
            self.id = AttachmentEncodingId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AttendeeOrOrganizer(Resource):
    """
    A common superclass for ncal:Attendee and ncal:Organizer.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["AttendeeOrOrganizer"]
    class_class_curie: ClassVar[str] = "ncal:AttendeeOrOrganizer"
    class_name: ClassVar[str] = "AttendeeOrOrganizer"
    class_model_uri: ClassVar[URIRef] = NCAL.AttendeeOrOrganizer

    id: Union[str, AttendeeOrOrganizerId] = None
    dir: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    involvedContact: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    sentBy: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, AttendeeOrOrganizerId):
            self.id = AttendeeOrOrganizerId(self.id)

        if not isinstance(self.dir, list):
            self.dir = [self.dir] if self.dir is not None else []
        self.dir = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.dir]

        if not isinstance(self.involvedContact, list):
            self.involvedContact = [self.involvedContact] if self.involvedContact is not None else []
        self.involvedContact = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.involvedContact]

        if not isinstance(self.sentBy, list):
            self.sentBy = [self.sentBy] if self.sentBy is not None else []
        self.sentBy = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.sentBy]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Attendee(AttendeeOrOrganizer):
    """
    An attendee of an event. This class has been introduced to serve as the range for ncal:attendee property. See
    documentation of ncal:attendee for details.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["Attendee"]
    class_class_curie: ClassVar[str] = "ncal:Attendee"
    class_name: ClassVar[str] = "Attendee"
    class_model_uri: ClassVar[URIRef] = NCAL.Attendee

    id: Union[str, AttendeeId] = None
    cutype: Optional[Union[Union[str, CalendarUserTypeId], list[Union[str, CalendarUserTypeId]]]] = empty_list()
    delegatedFrom: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    delegatedTo: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    member: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    partstat: Optional[Union[Union[str, ParticipationStatusId], list[Union[str, ParticipationStatusId]]]] = empty_list()
    role: Optional[Union[Union[str, AttendeeRoleId], list[Union[str, AttendeeRoleId]]]] = empty_list()
    rsvp: Optional[Union[bool, Bool]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, AttendeeId):
            self.id = AttendeeId(self.id)

        if not isinstance(self.cutype, list):
            self.cutype = [self.cutype] if self.cutype is not None else []
        self.cutype = [v if isinstance(v, CalendarUserTypeId) else CalendarUserTypeId(v) for v in self.cutype]

        if not isinstance(self.delegatedFrom, list):
            self.delegatedFrom = [self.delegatedFrom] if self.delegatedFrom is not None else []
        self.delegatedFrom = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.delegatedFrom]

        if not isinstance(self.delegatedTo, list):
            self.delegatedTo = [self.delegatedTo] if self.delegatedTo is not None else []
        self.delegatedTo = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.delegatedTo]

        if not isinstance(self.member, list):
            self.member = [self.member] if self.member is not None else []
        self.member = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.member]

        if not isinstance(self.partstat, list):
            self.partstat = [self.partstat] if self.partstat is not None else []
        self.partstat = [v if isinstance(v, ParticipationStatusId) else ParticipationStatusId(v) for v in self.partstat]

        if not isinstance(self.role, list):
            self.role = [self.role] if self.role is not None else []
        self.role = [v if isinstance(v, AttendeeRoleId) else AttendeeRoleId(v) for v in self.role]

        if self.rsvp is not None and not isinstance(self.rsvp, Bool):
            self.rsvp = Bool(self.rsvp)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AttendeeRole(Resource):
    """
    A role the attendee is going to play during an event. This class has been introduced to express the limited
    vocabulary for the values of ncal:role property. Please refer to the documentation of ncal:role for details.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["AttendeeRole"]
    class_class_curie: ClassVar[str] = "ncal:AttendeeRole"
    class_name: ClassVar[str] = "AttendeeRole"
    class_model_uri: ClassVar[URIRef] = NCAL.AttendeeRole

    id: Union[str, AttendeeRoleId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, AttendeeRoleId):
            self.id = AttendeeRoleId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class BydayRulePart(Resource):
    """
    Expresses the compound value of a byday part of a recurrence rule. It stores the weekday and the integer modifier.
    Inspired by RFC 2445 sec. 4.3.10
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["BydayRulePart"]
    class_class_curie: ClassVar[str] = "ncal:BydayRulePart"
    class_name: ClassVar[str] = "BydayRulePart"
    class_model_uri: ClassVar[URIRef] = NCAL.BydayRulePart

    id: Union[str, BydayRulePartId] = None
    bydayModifier: Optional[int] = None
    bydayWeekday: Optional[Union[Union[str, WeekdayId], list[Union[str, WeekdayId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, BydayRulePartId):
            self.id = BydayRulePartId(self.id)

        if self.bydayModifier is not None and not isinstance(self.bydayModifier, int):
            self.bydayModifier = int(self.bydayModifier)

        if not isinstance(self.bydayWeekday, list):
            self.bydayWeekday = [self.bydayWeekday] if self.bydayWeekday is not None else []
        self.bydayWeekday = [v if isinstance(v, WeekdayId) else WeekdayId(v) for v in self.bydayWeekday]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Calendar(Resource):
    """
    A calendar. Inspirations for this class can be traced to the VCALENDAR component defined in RFC 2445 sec. 4.4, but
    it may just as well be used to represent any kind of Calendar.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["Calendar"]
    class_class_curie: ClassVar[str] = "ncal:Calendar"
    class_name: ClassVar[str] = "Calendar"
    class_model_uri: ClassVar[URIRef] = NCAL.Calendar

    id: Union[str, CalendarId] = None
    calscale: Optional[Union[str, CalendarScaleId]] = None
    component: Optional[Union[Union[str, CalendarDataObjectId], list[Union[str, CalendarDataObjectId]]]] = empty_list()
    method: Optional[str] = None
    prodid: Optional[Union[str, list[str]]] = empty_list()
    version: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, CalendarId):
            self.id = CalendarId(self.id)

        if self.calscale is not None and not isinstance(self.calscale, CalendarScaleId):
            self.calscale = CalendarScaleId(self.calscale)

        if not isinstance(self.component, list):
            self.component = [self.component] if self.component is not None else []
        self.component = [v if isinstance(v, CalendarDataObjectId) else CalendarDataObjectId(v) for v in self.component]

        if self.method is not None and not isinstance(self.method, str):
            self.method = str(self.method)

        if not isinstance(self.prodid, list):
            self.prodid = [self.prodid] if self.prodid is not None else []
        self.prodid = [v if isinstance(v, str) else str(v) for v in self.prodid]

        if not isinstance(self.version, list):
            self.version = [self.version] if self.version is not None else []
        self.version = [v if isinstance(v, str) else str(v) for v in self.version]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CalendarDataObject(Resource):
    """
    A DataObject found in a calendar. It is usually interpreted as one of the calendar entity types (e.g. Event,
    Journal, Todo etc.)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["CalendarDataObject"]
    class_class_curie: ClassVar[str] = "ncal:CalendarDataObject"
    class_name: ClassVar[str] = "CalendarDataObject"
    class_model_uri: ClassVar[URIRef] = NCAL.CalendarDataObject

    id: Union[str, CalendarDataObjectId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, CalendarDataObjectId):
            self.id = CalendarDataObjectId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CalendarScale(Resource):
    """
    A calendar scale. This class has been introduced to provide the limited vocabulary for the ncal:calscale property.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["CalendarScale"]
    class_class_curie: ClassVar[str] = "ncal:CalendarScale"
    class_name: ClassVar[str] = "CalendarScale"
    class_model_uri: ClassVar[URIRef] = NCAL.CalendarScale

    id: Union[str, CalendarScaleId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, CalendarScaleId):
            self.id = CalendarScaleId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CalendarUserType(Resource):
    """
    A calendar user type. This class has been introduced to express the limited vocabulary for the ncal:cutype
    property. See documentation of ncal:cutype for details.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["CalendarUserType"]
    class_class_curie: ClassVar[str] = "ncal:CalendarUserType"
    class_name: ClassVar[str] = "CalendarUserType"
    class_model_uri: ClassVar[URIRef] = NCAL.CalendarUserType

    id: Union[str, CalendarUserTypeId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, CalendarUserTypeId):
            self.id = CalendarUserTypeId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class EventStatus(Resource):
    """
    A status of an event. This class has been introduced to express
    the limited set of values for the ncal:status property. The user may
    use the instances provided with this ontology or create his/her own.
    See the documentation for ncal:eventStatus for details.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["EventStatus"]
    class_class_curie: ClassVar[str] = "ncal:EventStatus"
    class_name: ClassVar[str] = "EventStatus"
    class_model_uri: ClassVar[URIRef] = NCAL.EventStatus

    id: Union[str, EventStatusId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, EventStatusId):
            self.id = EventStatusId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class FreebusyType(Resource):
    """
    Type of a Freebusy indication. This class has been introduced to serve as a limited set of values for the
    ncal:fbtype property. See the documentation of ncal:fbtype for details.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["FreebusyType"]
    class_class_curie: ClassVar[str] = "ncal:FreebusyType"
    class_name: ClassVar[str] = "FreebusyType"
    class_model_uri: ClassVar[URIRef] = NCAL.FreebusyType

    id: Union[str, FreebusyTypeId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, FreebusyTypeId):
            self.id = FreebusyTypeId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class JournalStatus(Resource):
    """
    A status of a journal entry. This class has been introduced to express
    the limited set of values for the ncal:status property. The user may
    use the instances provided with this ontology or create his/her own.
    See the documentation for ncal:journalStatus for details.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["JournalStatus"]
    class_class_curie: ClassVar[str] = "ncal:JournalStatus"
    class_name: ClassVar[str] = "JournalStatus"
    class_model_uri: ClassVar[URIRef] = NCAL.JournalStatus

    id: Union[str, JournalStatusId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, JournalStatusId):
            self.id = JournalStatusId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class NcalTimeEntity(Resource):
    """
    A time entity. Conceived as a common superclass for NcalDateTime and NcalPeriod. According to RFC 2445 both
    DateTime and Period can be interpreted in different timezones. The first case is explored in many properties. The
    second case is theoretically possible in ncal:rdate property. Therefore the timezone properties have been defined
    at this level.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["NcalTimeEntity"]
    class_class_curie: ClassVar[str] = "ncal:NcalTimeEntity"
    class_name: ClassVar[str] = "NcalTimeEntity"
    class_model_uri: ClassVar[URIRef] = NCAL.NcalTimeEntity

    id: Union[str, NcalTimeEntityId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, NcalTimeEntityId):
            self.id = NcalTimeEntityId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class NcalDateTime(NcalTimeEntity):
    """
    The source gives no description.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["NcalDateTime"]
    class_class_curie: ClassVar[str] = "ncal:NcalDateTime"
    class_name: ClassVar[str] = "NcalDateTime"
    class_model_uri: ClassVar[URIRef] = NCAL.NcalDateTime

    id: Union[str, NcalDateTimeId] = None
    date: Optional[Union[str, XSDDate]] = None
    dateTime: Optional[Union[str, XSDDateTime]] = None
    ncalTimezone: Optional[Union[str, TimezoneId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, NcalDateTimeId):
            self.id = NcalDateTimeId(self.id)

        if self.date is not None and not isinstance(self.date, XSDDate):
            self.date = XSDDate(self.date)

        if self.dateTime is not None and not isinstance(self.dateTime, XSDDateTime):
            self.dateTime = XSDDateTime(self.dateTime)

        if self.ncalTimezone is not None and not isinstance(self.ncalTimezone, TimezoneId):
            self.ncalTimezone = TimezoneId(self.ncalTimezone)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class NcalPeriod(NcalTimeEntity):
    """
    A period of time. Inspired by the PERIOD datatype specified in RFC 2445 sec. 4.3.9
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["NcalPeriod"]
    class_class_curie: ClassVar[str] = "ncal:NcalPeriod"
    class_name: ClassVar[str] = "NcalPeriod"
    class_model_uri: ClassVar[URIRef] = NCAL.NcalPeriod

    id: Union[str, NcalPeriodId] = None
    periodBegin: Optional[Union[str, XSDDateTime]] = None
    periodDuration: Optional[Union[str, XsdDuration]] = None
    periodEnd: Optional[Union[str, XSDDateTime]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, NcalPeriodId):
            self.id = NcalPeriodId(self.id)

        if self.periodBegin is not None and not isinstance(self.periodBegin, XSDDateTime):
            self.periodBegin = XSDDateTime(self.periodBegin)

        if self.periodDuration is not None and not isinstance(self.periodDuration, XsdDuration):
            self.periodDuration = XsdDuration(self.periodDuration)

        if self.periodEnd is not None and not isinstance(self.periodEnd, XSDDateTime):
            self.periodEnd = XSDDateTime(self.periodEnd)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class FreebusyPeriod(NcalPeriod):
    """
    An aggregate of a period and a freebusy type. This class has been introduced to serve as a range of the
    ncal:freebusy property. See documentation for ncal:freebusy for details. Note that the specification of freebusy
    property states that the period is to be expressed using UTC time, so the timezone properties should NOT be used
    for instances of this class.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["FreebusyPeriod"]
    class_class_curie: ClassVar[str] = "ncal:FreebusyPeriod"
    class_name: ClassVar[str] = "FreebusyPeriod"
    class_model_uri: ClassVar[URIRef] = NCAL.FreebusyPeriod

    id: Union[str, FreebusyPeriodId] = None
    fbtype: Optional[Union[str, FreebusyTypeId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, FreebusyPeriodId):
            self.id = FreebusyPeriodId(self.id)

        if self.fbtype is not None and not isinstance(self.fbtype, FreebusyTypeId):
            self.fbtype = FreebusyTypeId(self.fbtype)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Organizer(AttendeeOrOrganizer):
    """
    An organizer of an event. This class has been introduced to serve as a range of ncal:organizer property. See
    documentation of ncal:organizer for details.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["Organizer"]
    class_class_curie: ClassVar[str] = "ncal:Organizer"
    class_name: ClassVar[str] = "Organizer"
    class_model_uri: ClassVar[URIRef] = NCAL.Organizer

    id: Union[str, OrganizerId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, OrganizerId):
            self.id = OrganizerId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ParticipationStatus(Resource):
    """
    Participation Status. This class has been introduced to express the limited vocabulary of values for the
    ncal:partstat property. See the documentation of ncal:partstat for details.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["ParticipationStatus"]
    class_class_curie: ClassVar[str] = "ncal:ParticipationStatus"
    class_name: ClassVar[str] = "ParticipationStatus"
    class_model_uri: ClassVar[URIRef] = NCAL.ParticipationStatus

    id: Union[str, ParticipationStatusId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ParticipationStatusId):
            self.id = ParticipationStatusId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class RecurrenceFrequency(Resource):
    """
    Frequency of a recurrence rule. This class has been introduced to express a limited set of allowed values for the
    ncal:freq property. See the documentation of ncal:freq for details.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["RecurrenceFrequency"]
    class_class_curie: ClassVar[str] = "ncal:RecurrenceFrequency"
    class_name: ClassVar[str] = "RecurrenceFrequency"
    class_model_uri: ClassVar[URIRef] = NCAL.RecurrenceFrequency

    id: Union[str, RecurrenceFrequencyId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, RecurrenceFrequencyId):
            self.id = RecurrenceFrequencyId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class RecurrenceIdentifier(Resource):
    """
    Recurrence Identifier. Introduced to provide a structure for the value of ncal:recurrenceId property. See the
    documentation of ncal:recurrenceId for details.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["RecurrenceIdentifier"]
    class_class_curie: ClassVar[str] = "ncal:RecurrenceIdentifier"
    class_name: ClassVar[str] = "RecurrenceIdentifier"
    class_model_uri: ClassVar[URIRef] = NCAL.RecurrenceIdentifier

    id: Union[str, RecurrenceIdentifierId] = None
    range: Optional[Union[str, RecurrenceIdentifierRangeId]] = None
    recurrenceIdDateTime: Optional[Union[str, NcalDateTimeId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, RecurrenceIdentifierId):
            self.id = RecurrenceIdentifierId(self.id)

        if self.range is not None and not isinstance(self.range, RecurrenceIdentifierRangeId):
            self.range = RecurrenceIdentifierRangeId(self.range)

        if self.recurrenceIdDateTime is not None and not isinstance(self.recurrenceIdDateTime, NcalDateTimeId):
            self.recurrenceIdDateTime = NcalDateTimeId(self.recurrenceIdDateTime)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class RecurrenceIdentifierRange(Resource):
    """
    Recurrence Identifier Range. This class has been created to provide means to express the limited set of values for
    the ncal:range property. See documentation for ncal:range for details.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["RecurrenceIdentifierRange"]
    class_class_curie: ClassVar[str] = "ncal:RecurrenceIdentifierRange"
    class_name: ClassVar[str] = "RecurrenceIdentifierRange"
    class_model_uri: ClassVar[URIRef] = NCAL.RecurrenceIdentifierRange

    id: Union[str, RecurrenceIdentifierRangeId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, RecurrenceIdentifierRangeId):
            self.id = RecurrenceIdentifierRangeId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class RecurrenceRule(Resource):
    """
    The source gives no description.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["RecurrenceRule"]
    class_class_curie: ClassVar[str] = "ncal:RecurrenceRule"
    class_name: ClassVar[str] = "RecurrenceRule"
    class_model_uri: ClassVar[URIRef] = NCAL.RecurrenceRule

    id: Union[str, RecurrenceRuleId] = None
    byday: Optional[Union[Union[str, BydayRulePartId], list[Union[str, BydayRulePartId]]]] = empty_list()
    byhour: Optional[Union[int, list[int]]] = empty_list()
    byminute: Optional[Union[int, list[int]]] = empty_list()
    bymonth: Optional[Union[int, list[int]]] = empty_list()
    bymonthday: Optional[Union[int, list[int]]] = empty_list()
    bysecond: Optional[Union[int, list[int]]] = empty_list()
    bysetpos: Optional[Union[int, list[int]]] = empty_list()
    byweekno: Optional[Union[int, list[int]]] = empty_list()
    byyearday: Optional[Union[int, list[int]]] = empty_list()
    count: Optional[int] = None
    freq: Optional[Union[str, RecurrenceFrequencyId]] = None
    interval: Optional[int] = None
    until: Optional[Union[Union[str, XSDDateTime], list[Union[str, XSDDateTime]]]] = empty_list()
    wkst: Optional[Union[str, WeekdayId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, RecurrenceRuleId):
            self.id = RecurrenceRuleId(self.id)

        if not isinstance(self.byday, list):
            self.byday = [self.byday] if self.byday is not None else []
        self.byday = [v if isinstance(v, BydayRulePartId) else BydayRulePartId(v) for v in self.byday]

        if not isinstance(self.byhour, list):
            self.byhour = [self.byhour] if self.byhour is not None else []
        self.byhour = [v if isinstance(v, int) else int(v) for v in self.byhour]

        if not isinstance(self.byminute, list):
            self.byminute = [self.byminute] if self.byminute is not None else []
        self.byminute = [v if isinstance(v, int) else int(v) for v in self.byminute]

        if not isinstance(self.bymonth, list):
            self.bymonth = [self.bymonth] if self.bymonth is not None else []
        self.bymonth = [v if isinstance(v, int) else int(v) for v in self.bymonth]

        if not isinstance(self.bymonthday, list):
            self.bymonthday = [self.bymonthday] if self.bymonthday is not None else []
        self.bymonthday = [v if isinstance(v, int) else int(v) for v in self.bymonthday]

        if not isinstance(self.bysecond, list):
            self.bysecond = [self.bysecond] if self.bysecond is not None else []
        self.bysecond = [v if isinstance(v, int) else int(v) for v in self.bysecond]

        if not isinstance(self.bysetpos, list):
            self.bysetpos = [self.bysetpos] if self.bysetpos is not None else []
        self.bysetpos = [v if isinstance(v, int) else int(v) for v in self.bysetpos]

        if not isinstance(self.byweekno, list):
            self.byweekno = [self.byweekno] if self.byweekno is not None else []
        self.byweekno = [v if isinstance(v, int) else int(v) for v in self.byweekno]

        if not isinstance(self.byyearday, list):
            self.byyearday = [self.byyearday] if self.byyearday is not None else []
        self.byyearday = [v if isinstance(v, int) else int(v) for v in self.byyearday]

        if self.count is not None and not isinstance(self.count, int):
            self.count = int(self.count)

        if self.freq is not None and not isinstance(self.freq, RecurrenceFrequencyId):
            self.freq = RecurrenceFrequencyId(self.freq)

        if self.interval is not None and not isinstance(self.interval, int):
            self.interval = int(self.interval)

        if not isinstance(self.until, list):
            self.until = [self.until] if self.until is not None else []
        self.until = [v if isinstance(v, XSDDateTime) else XSDDateTime(v) for v in self.until]

        if self.wkst is not None and not isinstance(self.wkst, WeekdayId):
            self.wkst = WeekdayId(self.wkst)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class RequestStatus(Resource):
    """
    Request Status. A class that was introduced to provide a structure for the value of ncal:requestStatus property.
    See documentation for ncal:requestStatus for details.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["RequestStatus"]
    class_class_curie: ClassVar[str] = "ncal:RequestStatus"
    class_name: ClassVar[str] = "RequestStatus"
    class_model_uri: ClassVar[URIRef] = NCAL.RequestStatus

    id: Union[str, RequestStatusId] = None
    requestStatusData: Optional[Union[str, list[str]]] = empty_list()
    returnStatus: Optional[str] = None
    statusDescription: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, RequestStatusId):
            self.id = RequestStatusId(self.id)

        if not isinstance(self.requestStatusData, list):
            self.requestStatusData = [self.requestStatusData] if self.requestStatusData is not None else []
        self.requestStatusData = [v if isinstance(v, str) else str(v) for v in self.requestStatusData]

        if self.returnStatus is not None and not isinstance(self.returnStatus, str):
            self.returnStatus = str(self.returnStatus)

        if self.statusDescription is not None and not isinstance(self.statusDescription, str):
            self.statusDescription = str(self.statusDescription)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TimeTransparency(Resource):
    """
    Time transparency. Introduced to provide a way to express
    the limited vocabulary for the values of ncal:transp property.
    See documentation of ncal:transp for details.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["TimeTransparency"]
    class_class_curie: ClassVar[str] = "ncal:TimeTransparency"
    class_name: ClassVar[str] = "TimeTransparency"
    class_model_uri: ClassVar[URIRef] = NCAL.TimeTransparency

    id: Union[str, TimeTransparencyId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TimeTransparencyId):
            self.id = TimeTransparencyId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TodoStatus(Resource):
    """
    A status of a calendar entity. This class has been introduced to express
    the limited set of values for the ncal:status property. The user may
    use the instances provided with this ontology or create his/her own.
    See the documentation for ncal:todoStatus for details.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["TodoStatus"]
    class_class_curie: ClassVar[str] = "ncal:TodoStatus"
    class_name: ClassVar[str] = "TodoStatus"
    class_model_uri: ClassVar[URIRef] = NCAL.TodoStatus

    id: Union[str, TodoStatusId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TodoStatusId):
            self.id = TodoStatusId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Trigger(Resource):
    """
    An alarm trigger. This class has been created to serve as the range of ncal:trigger property. See the
    documentation for ncal:trigger for more details.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["Trigger"]
    class_class_curie: ClassVar[str] = "ncal:Trigger"
    class_name: ClassVar[str] = "Trigger"
    class_model_uri: ClassVar[URIRef] = NCAL.Trigger

    id: Union[str, TriggerId] = None
    related: Optional[Union[Union[str, TriggerRelationId], list[Union[str, TriggerRelationId]]]] = empty_list()
    triggerDateTime: Optional[Union[str, XSDDateTime]] = None
    triggerDuration: Optional[Union[str, XsdDuration]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TriggerId):
            self.id = TriggerId(self.id)

        if not isinstance(self.related, list):
            self.related = [self.related] if self.related is not None else []
        self.related = [v if isinstance(v, TriggerRelationId) else TriggerRelationId(v) for v in self.related]

        if self.triggerDateTime is not None and not isinstance(self.triggerDateTime, XSDDateTime):
            self.triggerDateTime = XSDDateTime(self.triggerDateTime)

        if self.triggerDuration is not None and not isinstance(self.triggerDuration, XsdDuration):
            self.triggerDuration = XsdDuration(self.triggerDuration)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TriggerRelation(Resource):
    """
    The relation between the trigger and its parent calendar component. This class has been introduced to express the
    limited vocabulary for the ncal:related property. See the documentation for ncal:related for more details.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["TriggerRelation"]
    class_class_curie: ClassVar[str] = "ncal:TriggerRelation"
    class_name: ClassVar[str] = "TriggerRelation"
    class_model_uri: ClassVar[URIRef] = NCAL.TriggerRelation

    id: Union[str, TriggerRelationId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TriggerRelationId):
            self.id = TriggerRelationId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UnionParentClass(Resource):
    """
    The source gives no description.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["UnionParentClass"]
    class_class_curie: ClassVar[str] = "ncal:UnionParentClass"
    class_name: ClassVar[str] = "UnionParentClass"
    class_model_uri: ClassVar[URIRef] = NCAL.UnionParentClass

    id: Union[str, UnionParentClassId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, UnionParentClassId):
            self.id = UnionParentClassId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UnionOfAlarmEventFreebusyJournalTodo(UnionParentClass):
    """
    The source gives no description.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["UnionOfAlarmEventFreebusyJournalTodo"]
    class_class_curie: ClassVar[str] = "ncal:UnionOfAlarmEventFreebusyJournalTodo"
    class_name: ClassVar[str] = "UnionOfAlarmEventFreebusyJournalTodo"
    class_model_uri: ClassVar[URIRef] = NCAL.UnionOfAlarmEventFreebusyJournalTodo

    id: Union[str, UnionOfAlarmEventFreebusyJournalTodoId] = None
    attendee: Optional[Union[Union[str, AttendeeId], list[Union[str, AttendeeId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, UnionOfAlarmEventFreebusyJournalTodoId):
            self.id = UnionOfAlarmEventFreebusyJournalTodoId(self.id)

        if not isinstance(self.attendee, list):
            self.attendee = [self.attendee] if self.attendee is not None else []
        self.attendee = [v if isinstance(v, AttendeeId) else AttendeeId(v) for v in self.attendee]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Alarm(UnionOfAlarmEventFreebusyJournalTodo):
    """
    Provide a grouping of component properties that define an alarm.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["Alarm"]
    class_class_curie: ClassVar[str] = "ncal:Alarm"
    class_name: ClassVar[str] = "Alarm"
    class_model_uri: ClassVar[URIRef] = NCAL.Alarm

    id: Union[str, AlarmId] = None
    action: Optional[Union[Union[str, AlarmActionId], list[Union[str, AlarmActionId]]]] = empty_list()
    repeat: Optional[int] = None
    duration: Optional[Union[str, XsdDuration]] = None
    attach: Optional[Union[Union[str, AttachmentId], list[Union[str, AttachmentId]]]] = empty_list()
    description: Optional[Union[str, list[str]]] = empty_list()
    descriptionAltRep: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    summary: Optional[Union[str, list[str]]] = empty_list()
    summaryAltRep: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    trigger: Optional[Union[Union[str, TriggerId], list[Union[str, TriggerId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, AlarmId):
            self.id = AlarmId(self.id)

        if not isinstance(self.action, list):
            self.action = [self.action] if self.action is not None else []
        self.action = [v if isinstance(v, AlarmActionId) else AlarmActionId(v) for v in self.action]

        if self.repeat is not None and not isinstance(self.repeat, int):
            self.repeat = int(self.repeat)

        if self.duration is not None and not isinstance(self.duration, XsdDuration):
            self.duration = XsdDuration(self.duration)

        if not isinstance(self.attach, list):
            self.attach = [self.attach] if self.attach is not None else []
        self.attach = [v if isinstance(v, AttachmentId) else AttachmentId(v) for v in self.attach]

        if not isinstance(self.description, list):
            self.description = [self.description] if self.description is not None else []
        self.description = [v if isinstance(v, str) else str(v) for v in self.description]

        if not isinstance(self.descriptionAltRep, list):
            self.descriptionAltRep = [self.descriptionAltRep] if self.descriptionAltRep is not None else []
        self.descriptionAltRep = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.descriptionAltRep]

        if not isinstance(self.summary, list):
            self.summary = [self.summary] if self.summary is not None else []
        self.summary = [v if isinstance(v, str) else str(v) for v in self.summary]

        if not isinstance(self.summaryAltRep, list):
            self.summaryAltRep = [self.summaryAltRep] if self.summaryAltRep is not None else []
        self.summaryAltRep = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.summaryAltRep]

        if not isinstance(self.trigger, list):
            self.trigger = [self.trigger] if self.trigger is not None else []
        self.trigger = [v if isinstance(v, TriggerId) else TriggerId(v) for v in self.trigger]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Event(UnionOfAlarmEventFreebusyJournalTodo):
    """
    Provide a grouping of component properties that describe an event.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["Event"]
    class_class_curie: ClassVar[str] = "ncal:Event"
    class_name: ClassVar[str] = "Event"
    class_model_uri: ClassVar[URIRef] = NCAL.Event

    id: Union[str, EventId] = None
    eventStatus: Optional[Union[str, EventStatusId]] = None
    transp: Optional[Union[str, TimeTransparencyId]] = None
    duration: Optional[Union[str, XsdDuration]] = None
    attach: Optional[Union[Union[str, AttachmentId], list[Union[str, AttachmentId]]]] = empty_list()
    description: Optional[Union[str, list[str]]] = empty_list()
    descriptionAltRep: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    summary: Optional[Union[str, list[str]]] = empty_list()
    summaryAltRep: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    trigger: Optional[Union[Union[str, TriggerId], list[Union[str, TriggerId]]]] = empty_list()
    dtend: Optional[Union[str, NcalDateTimeId]] = None
    contact: Optional[Union[str, list[str]]] = empty_list()
    contactAltRep: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    dtstamp: Optional[Union[str, XSDDateTime]] = None
    organizer: Optional[Union[Union[str, OrganizerId], list[Union[str, OrganizerId]]]] = empty_list()
    requestStatus: Optional[Union[str, RequestStatusId]] = None
    uid: Optional[str] = None
    url: Optional[Union[str, ResourceId]] = None
    exdate: Optional[Union[Union[str, NcalDateTimeId], list[Union[str, NcalDateTimeId]]]] = empty_list()
    lastModified: Optional[Union[str, XSDDateTime]] = None
    recurrenceId: Optional[Union[str, RecurrenceIdentifierId]] = None
    categories: Optional[Union[str, list[str]]] = empty_list()
    class_: Optional[Union[str, AccessClassificationId]] = None
    created: Optional[Union[str, XSDDateTime]] = None
    exrule: Optional[Union[Union[str, RecurrenceRuleId], list[Union[str, RecurrenceRuleId]]]] = empty_list()
    ncalRelation: Optional[Union[str, list[str]]] = empty_list()
    relatedToChild: Optional[Union[str, list[str]]] = empty_list()
    relatedToParent: Optional[Union[str, list[str]]] = empty_list()
    relatedToSibling: Optional[Union[str, list[str]]] = empty_list()
    sequence: Optional[int] = None
    geo: Optional[Union[str, ResourceId]] = None
    hasAlarm: Optional[Union[Union[str, CalendarDataObjectId], list[Union[str, CalendarDataObjectId]]]] = empty_list()
    location: Optional[str] = None
    locationAltRep: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    priority: Optional[int] = None
    resources: Optional[Union[str, list[str]]] = empty_list()
    resourcesAltRep: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    comment: Optional[Union[str, list[str]]] = empty_list()
    commentAltRep: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    dtstart: Optional[Union[str, NcalDateTimeId]] = None
    rdate: Optional[Union[Union[str, NcalTimeEntityId], list[Union[str, NcalTimeEntityId]]]] = empty_list()
    rrule: Optional[Union[Union[str, RecurrenceRuleId], list[Union[str, RecurrenceRuleId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, EventId):
            self.id = EventId(self.id)

        if self.eventStatus is not None and not isinstance(self.eventStatus, EventStatusId):
            self.eventStatus = EventStatusId(self.eventStatus)

        if self.transp is not None and not isinstance(self.transp, TimeTransparencyId):
            self.transp = TimeTransparencyId(self.transp)

        if self.duration is not None and not isinstance(self.duration, XsdDuration):
            self.duration = XsdDuration(self.duration)

        if not isinstance(self.attach, list):
            self.attach = [self.attach] if self.attach is not None else []
        self.attach = [v if isinstance(v, AttachmentId) else AttachmentId(v) for v in self.attach]

        if not isinstance(self.description, list):
            self.description = [self.description] if self.description is not None else []
        self.description = [v if isinstance(v, str) else str(v) for v in self.description]

        if not isinstance(self.descriptionAltRep, list):
            self.descriptionAltRep = [self.descriptionAltRep] if self.descriptionAltRep is not None else []
        self.descriptionAltRep = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.descriptionAltRep]

        if not isinstance(self.summary, list):
            self.summary = [self.summary] if self.summary is not None else []
        self.summary = [v if isinstance(v, str) else str(v) for v in self.summary]

        if not isinstance(self.summaryAltRep, list):
            self.summaryAltRep = [self.summaryAltRep] if self.summaryAltRep is not None else []
        self.summaryAltRep = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.summaryAltRep]

        if not isinstance(self.trigger, list):
            self.trigger = [self.trigger] if self.trigger is not None else []
        self.trigger = [v if isinstance(v, TriggerId) else TriggerId(v) for v in self.trigger]

        if self.dtend is not None and not isinstance(self.dtend, NcalDateTimeId):
            self.dtend = NcalDateTimeId(self.dtend)

        if not isinstance(self.contact, list):
            self.contact = [self.contact] if self.contact is not None else []
        self.contact = [v if isinstance(v, str) else str(v) for v in self.contact]

        if not isinstance(self.contactAltRep, list):
            self.contactAltRep = [self.contactAltRep] if self.contactAltRep is not None else []
        self.contactAltRep = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.contactAltRep]

        if self.dtstamp is not None and not isinstance(self.dtstamp, XSDDateTime):
            self.dtstamp = XSDDateTime(self.dtstamp)

        if not isinstance(self.organizer, list):
            self.organizer = [self.organizer] if self.organizer is not None else []
        self.organizer = [v if isinstance(v, OrganizerId) else OrganizerId(v) for v in self.organizer]

        if self.requestStatus is not None and not isinstance(self.requestStatus, RequestStatusId):
            self.requestStatus = RequestStatusId(self.requestStatus)

        if self.uid is not None and not isinstance(self.uid, str):
            self.uid = str(self.uid)

        if self.url is not None and not isinstance(self.url, ResourceId):
            self.url = ResourceId(self.url)

        if not isinstance(self.exdate, list):
            self.exdate = [self.exdate] if self.exdate is not None else []
        self.exdate = [v if isinstance(v, NcalDateTimeId) else NcalDateTimeId(v) for v in self.exdate]

        if self.lastModified is not None and not isinstance(self.lastModified, XSDDateTime):
            self.lastModified = XSDDateTime(self.lastModified)

        if self.recurrenceId is not None and not isinstance(self.recurrenceId, RecurrenceIdentifierId):
            self.recurrenceId = RecurrenceIdentifierId(self.recurrenceId)

        if not isinstance(self.categories, list):
            self.categories = [self.categories] if self.categories is not None else []
        self.categories = [v if isinstance(v, str) else str(v) for v in self.categories]

        if self.class_ is not None and not isinstance(self.class_, AccessClassificationId):
            self.class_ = AccessClassificationId(self.class_)

        if self.created is not None and not isinstance(self.created, XSDDateTime):
            self.created = XSDDateTime(self.created)

        if not isinstance(self.exrule, list):
            self.exrule = [self.exrule] if self.exrule is not None else []
        self.exrule = [v if isinstance(v, RecurrenceRuleId) else RecurrenceRuleId(v) for v in self.exrule]

        if not isinstance(self.ncalRelation, list):
            self.ncalRelation = [self.ncalRelation] if self.ncalRelation is not None else []
        self.ncalRelation = [v if isinstance(v, str) else str(v) for v in self.ncalRelation]

        if not isinstance(self.relatedToChild, list):
            self.relatedToChild = [self.relatedToChild] if self.relatedToChild is not None else []
        self.relatedToChild = [v if isinstance(v, str) else str(v) for v in self.relatedToChild]

        if not isinstance(self.relatedToParent, list):
            self.relatedToParent = [self.relatedToParent] if self.relatedToParent is not None else []
        self.relatedToParent = [v if isinstance(v, str) else str(v) for v in self.relatedToParent]

        if not isinstance(self.relatedToSibling, list):
            self.relatedToSibling = [self.relatedToSibling] if self.relatedToSibling is not None else []
        self.relatedToSibling = [v if isinstance(v, str) else str(v) for v in self.relatedToSibling]

        if self.sequence is not None and not isinstance(self.sequence, int):
            self.sequence = int(self.sequence)

        if self.geo is not None and not isinstance(self.geo, ResourceId):
            self.geo = ResourceId(self.geo)

        if not isinstance(self.hasAlarm, list):
            self.hasAlarm = [self.hasAlarm] if self.hasAlarm is not None else []
        self.hasAlarm = [v if isinstance(v, CalendarDataObjectId) else CalendarDataObjectId(v) for v in self.hasAlarm]

        if self.location is not None and not isinstance(self.location, str):
            self.location = str(self.location)

        if not isinstance(self.locationAltRep, list):
            self.locationAltRep = [self.locationAltRep] if self.locationAltRep is not None else []
        self.locationAltRep = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.locationAltRep]

        if self.priority is not None and not isinstance(self.priority, int):
            self.priority = int(self.priority)

        if not isinstance(self.resources, list):
            self.resources = [self.resources] if self.resources is not None else []
        self.resources = [v if isinstance(v, str) else str(v) for v in self.resources]

        if not isinstance(self.resourcesAltRep, list):
            self.resourcesAltRep = [self.resourcesAltRep] if self.resourcesAltRep is not None else []
        self.resourcesAltRep = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.resourcesAltRep]

        if not isinstance(self.comment, list):
            self.comment = [self.comment] if self.comment is not None else []
        self.comment = [v if isinstance(v, str) else str(v) for v in self.comment]

        if not isinstance(self.commentAltRep, list):
            self.commentAltRep = [self.commentAltRep] if self.commentAltRep is not None else []
        self.commentAltRep = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.commentAltRep]

        if self.dtstart is not None and not isinstance(self.dtstart, NcalDateTimeId):
            self.dtstart = NcalDateTimeId(self.dtstart)

        if not isinstance(self.rdate, list):
            self.rdate = [self.rdate] if self.rdate is not None else []
        self.rdate = [v if isinstance(v, NcalTimeEntityId) else NcalTimeEntityId(v) for v in self.rdate]

        if not isinstance(self.rrule, list):
            self.rrule = [self.rrule] if self.rrule is not None else []
        self.rrule = [v if isinstance(v, RecurrenceRuleId) else RecurrenceRuleId(v) for v in self.rrule]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Freebusy(UnionOfAlarmEventFreebusyJournalTodo):
    """
    Provide a grouping of component properties that describe either a request for free/busy time, describe a response
    to a request for free/busy time or describe a published set of busy time.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["Freebusy"]
    class_class_curie: ClassVar[str] = "ncal:Freebusy"
    class_name: ClassVar[str] = "Freebusy"
    class_model_uri: ClassVar[URIRef] = NCAL.Freebusy

    id: Union[str, FreebusyId] = None
    freebusy: Optional[Union[Union[str, FreebusyPeriodId], list[Union[str, FreebusyPeriodId]]]] = empty_list()
    duration: Optional[Union[str, XsdDuration]] = None
    dtend: Optional[Union[str, NcalDateTimeId]] = None
    contact: Optional[Union[str, list[str]]] = empty_list()
    contactAltRep: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    dtstamp: Optional[Union[str, XSDDateTime]] = None
    organizer: Optional[Union[Union[str, OrganizerId], list[Union[str, OrganizerId]]]] = empty_list()
    requestStatus: Optional[Union[str, RequestStatusId]] = None
    uid: Optional[str] = None
    url: Optional[Union[str, ResourceId]] = None
    comment: Optional[Union[str, list[str]]] = empty_list()
    commentAltRep: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    dtstart: Optional[Union[str, NcalDateTimeId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, FreebusyId):
            self.id = FreebusyId(self.id)

        if not isinstance(self.freebusy, list):
            self.freebusy = [self.freebusy] if self.freebusy is not None else []
        self.freebusy = [v if isinstance(v, FreebusyPeriodId) else FreebusyPeriodId(v) for v in self.freebusy]

        if self.duration is not None and not isinstance(self.duration, XsdDuration):
            self.duration = XsdDuration(self.duration)

        if self.dtend is not None and not isinstance(self.dtend, NcalDateTimeId):
            self.dtend = NcalDateTimeId(self.dtend)

        if not isinstance(self.contact, list):
            self.contact = [self.contact] if self.contact is not None else []
        self.contact = [v if isinstance(v, str) else str(v) for v in self.contact]

        if not isinstance(self.contactAltRep, list):
            self.contactAltRep = [self.contactAltRep] if self.contactAltRep is not None else []
        self.contactAltRep = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.contactAltRep]

        if self.dtstamp is not None and not isinstance(self.dtstamp, XSDDateTime):
            self.dtstamp = XSDDateTime(self.dtstamp)

        if not isinstance(self.organizer, list):
            self.organizer = [self.organizer] if self.organizer is not None else []
        self.organizer = [v if isinstance(v, OrganizerId) else OrganizerId(v) for v in self.organizer]

        if self.requestStatus is not None and not isinstance(self.requestStatus, RequestStatusId):
            self.requestStatus = RequestStatusId(self.requestStatus)

        if self.uid is not None and not isinstance(self.uid, str):
            self.uid = str(self.uid)

        if self.url is not None and not isinstance(self.url, ResourceId):
            self.url = ResourceId(self.url)

        if not isinstance(self.comment, list):
            self.comment = [self.comment] if self.comment is not None else []
        self.comment = [v if isinstance(v, str) else str(v) for v in self.comment]

        if not isinstance(self.commentAltRep, list):
            self.commentAltRep = [self.commentAltRep] if self.commentAltRep is not None else []
        self.commentAltRep = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.commentAltRep]

        if self.dtstart is not None and not isinstance(self.dtstart, NcalDateTimeId):
            self.dtstart = NcalDateTimeId(self.dtstart)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Journal(UnionOfAlarmEventFreebusyJournalTodo):
    """
    Provide a grouping of component properties that describe a journal entry.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["Journal"]
    class_class_curie: ClassVar[str] = "ncal:Journal"
    class_name: ClassVar[str] = "Journal"
    class_model_uri: ClassVar[URIRef] = NCAL.Journal

    id: Union[str, JournalId] = None
    journalStatus: Optional[Union[str, JournalStatusId]] = None
    attach: Optional[Union[Union[str, AttachmentId], list[Union[str, AttachmentId]]]] = empty_list()
    description: Optional[Union[str, list[str]]] = empty_list()
    descriptionAltRep: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    summary: Optional[Union[str, list[str]]] = empty_list()
    summaryAltRep: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    contact: Optional[Union[str, list[str]]] = empty_list()
    contactAltRep: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    dtstamp: Optional[Union[str, XSDDateTime]] = None
    organizer: Optional[Union[Union[str, OrganizerId], list[Union[str, OrganizerId]]]] = empty_list()
    requestStatus: Optional[Union[str, RequestStatusId]] = None
    uid: Optional[str] = None
    url: Optional[Union[str, ResourceId]] = None
    exdate: Optional[Union[Union[str, NcalDateTimeId], list[Union[str, NcalDateTimeId]]]] = empty_list()
    lastModified: Optional[Union[str, XSDDateTime]] = None
    recurrenceId: Optional[Union[str, RecurrenceIdentifierId]] = None
    categories: Optional[Union[str, list[str]]] = empty_list()
    class_: Optional[Union[str, AccessClassificationId]] = None
    created: Optional[Union[str, XSDDateTime]] = None
    exrule: Optional[Union[Union[str, RecurrenceRuleId], list[Union[str, RecurrenceRuleId]]]] = empty_list()
    ncalRelation: Optional[Union[str, list[str]]] = empty_list()
    relatedToChild: Optional[Union[str, list[str]]] = empty_list()
    relatedToParent: Optional[Union[str, list[str]]] = empty_list()
    relatedToSibling: Optional[Union[str, list[str]]] = empty_list()
    sequence: Optional[int] = None
    comment: Optional[Union[str, list[str]]] = empty_list()
    commentAltRep: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    rdate: Optional[Union[Union[str, NcalTimeEntityId], list[Union[str, NcalTimeEntityId]]]] = empty_list()
    rrule: Optional[Union[Union[str, RecurrenceRuleId], list[Union[str, RecurrenceRuleId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, JournalId):
            self.id = JournalId(self.id)

        if self.journalStatus is not None and not isinstance(self.journalStatus, JournalStatusId):
            self.journalStatus = JournalStatusId(self.journalStatus)

        if not isinstance(self.attach, list):
            self.attach = [self.attach] if self.attach is not None else []
        self.attach = [v if isinstance(v, AttachmentId) else AttachmentId(v) for v in self.attach]

        if not isinstance(self.description, list):
            self.description = [self.description] if self.description is not None else []
        self.description = [v if isinstance(v, str) else str(v) for v in self.description]

        if not isinstance(self.descriptionAltRep, list):
            self.descriptionAltRep = [self.descriptionAltRep] if self.descriptionAltRep is not None else []
        self.descriptionAltRep = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.descriptionAltRep]

        if not isinstance(self.summary, list):
            self.summary = [self.summary] if self.summary is not None else []
        self.summary = [v if isinstance(v, str) else str(v) for v in self.summary]

        if not isinstance(self.summaryAltRep, list):
            self.summaryAltRep = [self.summaryAltRep] if self.summaryAltRep is not None else []
        self.summaryAltRep = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.summaryAltRep]

        if not isinstance(self.contact, list):
            self.contact = [self.contact] if self.contact is not None else []
        self.contact = [v if isinstance(v, str) else str(v) for v in self.contact]

        if not isinstance(self.contactAltRep, list):
            self.contactAltRep = [self.contactAltRep] if self.contactAltRep is not None else []
        self.contactAltRep = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.contactAltRep]

        if self.dtstamp is not None and not isinstance(self.dtstamp, XSDDateTime):
            self.dtstamp = XSDDateTime(self.dtstamp)

        if not isinstance(self.organizer, list):
            self.organizer = [self.organizer] if self.organizer is not None else []
        self.organizer = [v if isinstance(v, OrganizerId) else OrganizerId(v) for v in self.organizer]

        if self.requestStatus is not None and not isinstance(self.requestStatus, RequestStatusId):
            self.requestStatus = RequestStatusId(self.requestStatus)

        if self.uid is not None and not isinstance(self.uid, str):
            self.uid = str(self.uid)

        if self.url is not None and not isinstance(self.url, ResourceId):
            self.url = ResourceId(self.url)

        if not isinstance(self.exdate, list):
            self.exdate = [self.exdate] if self.exdate is not None else []
        self.exdate = [v if isinstance(v, NcalDateTimeId) else NcalDateTimeId(v) for v in self.exdate]

        if self.lastModified is not None and not isinstance(self.lastModified, XSDDateTime):
            self.lastModified = XSDDateTime(self.lastModified)

        if self.recurrenceId is not None and not isinstance(self.recurrenceId, RecurrenceIdentifierId):
            self.recurrenceId = RecurrenceIdentifierId(self.recurrenceId)

        if not isinstance(self.categories, list):
            self.categories = [self.categories] if self.categories is not None else []
        self.categories = [v if isinstance(v, str) else str(v) for v in self.categories]

        if self.class_ is not None and not isinstance(self.class_, AccessClassificationId):
            self.class_ = AccessClassificationId(self.class_)

        if self.created is not None and not isinstance(self.created, XSDDateTime):
            self.created = XSDDateTime(self.created)

        if not isinstance(self.exrule, list):
            self.exrule = [self.exrule] if self.exrule is not None else []
        self.exrule = [v if isinstance(v, RecurrenceRuleId) else RecurrenceRuleId(v) for v in self.exrule]

        if not isinstance(self.ncalRelation, list):
            self.ncalRelation = [self.ncalRelation] if self.ncalRelation is not None else []
        self.ncalRelation = [v if isinstance(v, str) else str(v) for v in self.ncalRelation]

        if not isinstance(self.relatedToChild, list):
            self.relatedToChild = [self.relatedToChild] if self.relatedToChild is not None else []
        self.relatedToChild = [v if isinstance(v, str) else str(v) for v in self.relatedToChild]

        if not isinstance(self.relatedToParent, list):
            self.relatedToParent = [self.relatedToParent] if self.relatedToParent is not None else []
        self.relatedToParent = [v if isinstance(v, str) else str(v) for v in self.relatedToParent]

        if not isinstance(self.relatedToSibling, list):
            self.relatedToSibling = [self.relatedToSibling] if self.relatedToSibling is not None else []
        self.relatedToSibling = [v if isinstance(v, str) else str(v) for v in self.relatedToSibling]

        if self.sequence is not None and not isinstance(self.sequence, int):
            self.sequence = int(self.sequence)

        if not isinstance(self.comment, list):
            self.comment = [self.comment] if self.comment is not None else []
        self.comment = [v if isinstance(v, str) else str(v) for v in self.comment]

        if not isinstance(self.commentAltRep, list):
            self.commentAltRep = [self.commentAltRep] if self.commentAltRep is not None else []
        self.commentAltRep = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.commentAltRep]

        if not isinstance(self.rdate, list):
            self.rdate = [self.rdate] if self.rdate is not None else []
        self.rdate = [v if isinstance(v, NcalTimeEntityId) else NcalTimeEntityId(v) for v in self.rdate]

        if not isinstance(self.rrule, list):
            self.rrule = [self.rrule] if self.rrule is not None else []
        self.rrule = [v if isinstance(v, RecurrenceRuleId) else RecurrenceRuleId(v) for v in self.rrule]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Todo(UnionOfAlarmEventFreebusyJournalTodo):
    """
    Provide a grouping of calendar properties that describe a to-do.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["Todo"]
    class_class_curie: ClassVar[str] = "ncal:Todo"
    class_name: ClassVar[str] = "Todo"
    class_model_uri: ClassVar[URIRef] = NCAL.Todo

    id: Union[str, TodoId] = None
    completed: Optional[Union[str, XSDDateTime]] = None
    due: Optional[Union[str, NcalDateTimeId]] = None
    percentComplete: Optional[Union[int, list[int]]] = empty_list()
    todoStatus: Optional[Union[str, TodoStatusId]] = None
    duration: Optional[Union[str, XsdDuration]] = None
    attach: Optional[Union[Union[str, AttachmentId], list[Union[str, AttachmentId]]]] = empty_list()
    description: Optional[Union[str, list[str]]] = empty_list()
    descriptionAltRep: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    summary: Optional[Union[str, list[str]]] = empty_list()
    summaryAltRep: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    trigger: Optional[Union[Union[str, TriggerId], list[Union[str, TriggerId]]]] = empty_list()
    contact: Optional[Union[str, list[str]]] = empty_list()
    contactAltRep: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    dtstamp: Optional[Union[str, XSDDateTime]] = None
    organizer: Optional[Union[Union[str, OrganizerId], list[Union[str, OrganizerId]]]] = empty_list()
    requestStatus: Optional[Union[str, RequestStatusId]] = None
    uid: Optional[str] = None
    url: Optional[Union[str, ResourceId]] = None
    exdate: Optional[Union[Union[str, NcalDateTimeId], list[Union[str, NcalDateTimeId]]]] = empty_list()
    lastModified: Optional[Union[str, XSDDateTime]] = None
    recurrenceId: Optional[Union[str, RecurrenceIdentifierId]] = None
    categories: Optional[Union[str, list[str]]] = empty_list()
    class_: Optional[Union[str, AccessClassificationId]] = None
    created: Optional[Union[str, XSDDateTime]] = None
    exrule: Optional[Union[Union[str, RecurrenceRuleId], list[Union[str, RecurrenceRuleId]]]] = empty_list()
    ncalRelation: Optional[Union[str, list[str]]] = empty_list()
    relatedToChild: Optional[Union[str, list[str]]] = empty_list()
    relatedToParent: Optional[Union[str, list[str]]] = empty_list()
    relatedToSibling: Optional[Union[str, list[str]]] = empty_list()
    sequence: Optional[int] = None
    geo: Optional[Union[str, ResourceId]] = None
    hasAlarm: Optional[Union[Union[str, CalendarDataObjectId], list[Union[str, CalendarDataObjectId]]]] = empty_list()
    location: Optional[str] = None
    locationAltRep: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    priority: Optional[int] = None
    resources: Optional[Union[str, list[str]]] = empty_list()
    resourcesAltRep: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    comment: Optional[Union[str, list[str]]] = empty_list()
    commentAltRep: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    dtstart: Optional[Union[str, NcalDateTimeId]] = None
    rdate: Optional[Union[Union[str, NcalTimeEntityId], list[Union[str, NcalTimeEntityId]]]] = empty_list()
    rrule: Optional[Union[Union[str, RecurrenceRuleId], list[Union[str, RecurrenceRuleId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TodoId):
            self.id = TodoId(self.id)

        if self.completed is not None and not isinstance(self.completed, XSDDateTime):
            self.completed = XSDDateTime(self.completed)

        if self.due is not None and not isinstance(self.due, NcalDateTimeId):
            self.due = NcalDateTimeId(self.due)

        if not isinstance(self.percentComplete, list):
            self.percentComplete = [self.percentComplete] if self.percentComplete is not None else []
        self.percentComplete = [v if isinstance(v, int) else int(v) for v in self.percentComplete]

        if self.todoStatus is not None and not isinstance(self.todoStatus, TodoStatusId):
            self.todoStatus = TodoStatusId(self.todoStatus)

        if self.duration is not None and not isinstance(self.duration, XsdDuration):
            self.duration = XsdDuration(self.duration)

        if not isinstance(self.attach, list):
            self.attach = [self.attach] if self.attach is not None else []
        self.attach = [v if isinstance(v, AttachmentId) else AttachmentId(v) for v in self.attach]

        if not isinstance(self.description, list):
            self.description = [self.description] if self.description is not None else []
        self.description = [v if isinstance(v, str) else str(v) for v in self.description]

        if not isinstance(self.descriptionAltRep, list):
            self.descriptionAltRep = [self.descriptionAltRep] if self.descriptionAltRep is not None else []
        self.descriptionAltRep = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.descriptionAltRep]

        if not isinstance(self.summary, list):
            self.summary = [self.summary] if self.summary is not None else []
        self.summary = [v if isinstance(v, str) else str(v) for v in self.summary]

        if not isinstance(self.summaryAltRep, list):
            self.summaryAltRep = [self.summaryAltRep] if self.summaryAltRep is not None else []
        self.summaryAltRep = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.summaryAltRep]

        if not isinstance(self.trigger, list):
            self.trigger = [self.trigger] if self.trigger is not None else []
        self.trigger = [v if isinstance(v, TriggerId) else TriggerId(v) for v in self.trigger]

        if not isinstance(self.contact, list):
            self.contact = [self.contact] if self.contact is not None else []
        self.contact = [v if isinstance(v, str) else str(v) for v in self.contact]

        if not isinstance(self.contactAltRep, list):
            self.contactAltRep = [self.contactAltRep] if self.contactAltRep is not None else []
        self.contactAltRep = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.contactAltRep]

        if self.dtstamp is not None and not isinstance(self.dtstamp, XSDDateTime):
            self.dtstamp = XSDDateTime(self.dtstamp)

        if not isinstance(self.organizer, list):
            self.organizer = [self.organizer] if self.organizer is not None else []
        self.organizer = [v if isinstance(v, OrganizerId) else OrganizerId(v) for v in self.organizer]

        if self.requestStatus is not None and not isinstance(self.requestStatus, RequestStatusId):
            self.requestStatus = RequestStatusId(self.requestStatus)

        if self.uid is not None and not isinstance(self.uid, str):
            self.uid = str(self.uid)

        if self.url is not None and not isinstance(self.url, ResourceId):
            self.url = ResourceId(self.url)

        if not isinstance(self.exdate, list):
            self.exdate = [self.exdate] if self.exdate is not None else []
        self.exdate = [v if isinstance(v, NcalDateTimeId) else NcalDateTimeId(v) for v in self.exdate]

        if self.lastModified is not None and not isinstance(self.lastModified, XSDDateTime):
            self.lastModified = XSDDateTime(self.lastModified)

        if self.recurrenceId is not None and not isinstance(self.recurrenceId, RecurrenceIdentifierId):
            self.recurrenceId = RecurrenceIdentifierId(self.recurrenceId)

        if not isinstance(self.categories, list):
            self.categories = [self.categories] if self.categories is not None else []
        self.categories = [v if isinstance(v, str) else str(v) for v in self.categories]

        if self.class_ is not None and not isinstance(self.class_, AccessClassificationId):
            self.class_ = AccessClassificationId(self.class_)

        if self.created is not None and not isinstance(self.created, XSDDateTime):
            self.created = XSDDateTime(self.created)

        if not isinstance(self.exrule, list):
            self.exrule = [self.exrule] if self.exrule is not None else []
        self.exrule = [v if isinstance(v, RecurrenceRuleId) else RecurrenceRuleId(v) for v in self.exrule]

        if not isinstance(self.ncalRelation, list):
            self.ncalRelation = [self.ncalRelation] if self.ncalRelation is not None else []
        self.ncalRelation = [v if isinstance(v, str) else str(v) for v in self.ncalRelation]

        if not isinstance(self.relatedToChild, list):
            self.relatedToChild = [self.relatedToChild] if self.relatedToChild is not None else []
        self.relatedToChild = [v if isinstance(v, str) else str(v) for v in self.relatedToChild]

        if not isinstance(self.relatedToParent, list):
            self.relatedToParent = [self.relatedToParent] if self.relatedToParent is not None else []
        self.relatedToParent = [v if isinstance(v, str) else str(v) for v in self.relatedToParent]

        if not isinstance(self.relatedToSibling, list):
            self.relatedToSibling = [self.relatedToSibling] if self.relatedToSibling is not None else []
        self.relatedToSibling = [v if isinstance(v, str) else str(v) for v in self.relatedToSibling]

        if self.sequence is not None and not isinstance(self.sequence, int):
            self.sequence = int(self.sequence)

        if self.geo is not None and not isinstance(self.geo, ResourceId):
            self.geo = ResourceId(self.geo)

        if not isinstance(self.hasAlarm, list):
            self.hasAlarm = [self.hasAlarm] if self.hasAlarm is not None else []
        self.hasAlarm = [v if isinstance(v, CalendarDataObjectId) else CalendarDataObjectId(v) for v in self.hasAlarm]

        if self.location is not None and not isinstance(self.location, str):
            self.location = str(self.location)

        if not isinstance(self.locationAltRep, list):
            self.locationAltRep = [self.locationAltRep] if self.locationAltRep is not None else []
        self.locationAltRep = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.locationAltRep]

        if self.priority is not None and not isinstance(self.priority, int):
            self.priority = int(self.priority)

        if not isinstance(self.resources, list):
            self.resources = [self.resources] if self.resources is not None else []
        self.resources = [v if isinstance(v, str) else str(v) for v in self.resources]

        if not isinstance(self.resourcesAltRep, list):
            self.resourcesAltRep = [self.resourcesAltRep] if self.resourcesAltRep is not None else []
        self.resourcesAltRep = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.resourcesAltRep]

        if not isinstance(self.comment, list):
            self.comment = [self.comment] if self.comment is not None else []
        self.comment = [v if isinstance(v, str) else str(v) for v in self.comment]

        if not isinstance(self.commentAltRep, list):
            self.commentAltRep = [self.commentAltRep] if self.commentAltRep is not None else []
        self.commentAltRep = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.commentAltRep]

        if self.dtstart is not None and not isinstance(self.dtstart, NcalDateTimeId):
            self.dtstart = NcalDateTimeId(self.dtstart)

        if not isinstance(self.rdate, list):
            self.rdate = [self.rdate] if self.rdate is not None else []
        self.rdate = [v if isinstance(v, NcalTimeEntityId) else NcalTimeEntityId(v) for v in self.rdate]

        if not isinstance(self.rrule, list):
            self.rrule = [self.rrule] if self.rrule is not None else []
        self.rrule = [v if isinstance(v, RecurrenceRuleId) else RecurrenceRuleId(v) for v in self.rrule]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UnionOfAlarmEventFreebusyTodo(UnionParentClass):
    """
    The source gives no description.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["UnionOfAlarmEventFreebusyTodo"]
    class_class_curie: ClassVar[str] = "ncal:UnionOfAlarmEventFreebusyTodo"
    class_name: ClassVar[str] = "UnionOfAlarmEventFreebusyTodo"
    class_model_uri: ClassVar[URIRef] = NCAL.UnionOfAlarmEventFreebusyTodo

    id: Union[str, UnionOfAlarmEventFreebusyTodoId] = None
    duration: Optional[Union[str, XsdDuration]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, UnionOfAlarmEventFreebusyTodoId):
            self.id = UnionOfAlarmEventFreebusyTodoId(self.id)

        if self.duration is not None and not isinstance(self.duration, XsdDuration):
            self.duration = XsdDuration(self.duration)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UnionOfAlarmEventJournalTodo(UnionParentClass):
    """
    The source gives no description.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["UnionOfAlarmEventJournalTodo"]
    class_class_curie: ClassVar[str] = "ncal:UnionOfAlarmEventJournalTodo"
    class_name: ClassVar[str] = "UnionOfAlarmEventJournalTodo"
    class_model_uri: ClassVar[URIRef] = NCAL.UnionOfAlarmEventJournalTodo

    id: Union[str, UnionOfAlarmEventJournalTodoId] = None
    attach: Optional[Union[Union[str, AttachmentId], list[Union[str, AttachmentId]]]] = empty_list()
    description: Optional[Union[str, list[str]]] = empty_list()
    descriptionAltRep: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    summary: Optional[Union[str, list[str]]] = empty_list()
    summaryAltRep: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, UnionOfAlarmEventJournalTodoId):
            self.id = UnionOfAlarmEventJournalTodoId(self.id)

        if not isinstance(self.attach, list):
            self.attach = [self.attach] if self.attach is not None else []
        self.attach = [v if isinstance(v, AttachmentId) else AttachmentId(v) for v in self.attach]

        if not isinstance(self.description, list):
            self.description = [self.description] if self.description is not None else []
        self.description = [v if isinstance(v, str) else str(v) for v in self.description]

        if not isinstance(self.descriptionAltRep, list):
            self.descriptionAltRep = [self.descriptionAltRep] if self.descriptionAltRep is not None else []
        self.descriptionAltRep = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.descriptionAltRep]

        if not isinstance(self.summary, list):
            self.summary = [self.summary] if self.summary is not None else []
        self.summary = [v if isinstance(v, str) else str(v) for v in self.summary]

        if not isinstance(self.summaryAltRep, list):
            self.summaryAltRep = [self.summaryAltRep] if self.summaryAltRep is not None else []
        self.summaryAltRep = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.summaryAltRep]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UnionOfAlarmEventTodo(UnionParentClass):
    """
    The source gives no description.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["UnionOfAlarmEventTodo"]
    class_class_curie: ClassVar[str] = "ncal:UnionOfAlarmEventTodo"
    class_name: ClassVar[str] = "UnionOfAlarmEventTodo"
    class_model_uri: ClassVar[URIRef] = NCAL.UnionOfAlarmEventTodo

    id: Union[str, UnionOfAlarmEventTodoId] = None
    trigger: Optional[Union[Union[str, TriggerId], list[Union[str, TriggerId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, UnionOfAlarmEventTodoId):
            self.id = UnionOfAlarmEventTodoId(self.id)

        if not isinstance(self.trigger, list):
            self.trigger = [self.trigger] if self.trigger is not None else []
        self.trigger = [v if isinstance(v, TriggerId) else TriggerId(v) for v in self.trigger]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UnionOfEventFreebusy(UnionParentClass):
    """
    The source gives no description.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["UnionOfEventFreebusy"]
    class_class_curie: ClassVar[str] = "ncal:UnionOfEventFreebusy"
    class_name: ClassVar[str] = "UnionOfEventFreebusy"
    class_model_uri: ClassVar[URIRef] = NCAL.UnionOfEventFreebusy

    id: Union[str, UnionOfEventFreebusyId] = None
    dtend: Optional[Union[str, NcalDateTimeId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, UnionOfEventFreebusyId):
            self.id = UnionOfEventFreebusyId(self.id)

        if self.dtend is not None and not isinstance(self.dtend, NcalDateTimeId):
            self.dtend = NcalDateTimeId(self.dtend)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UnionOfEventFreebusyJournalTodo(UnionParentClass):
    """
    The source gives no description.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["UnionOfEventFreebusyJournalTodo"]
    class_class_curie: ClassVar[str] = "ncal:UnionOfEventFreebusyJournalTodo"
    class_name: ClassVar[str] = "UnionOfEventFreebusyJournalTodo"
    class_model_uri: ClassVar[URIRef] = NCAL.UnionOfEventFreebusyJournalTodo

    id: Union[str, UnionOfEventFreebusyJournalTodoId] = None
    contact: Optional[Union[str, list[str]]] = empty_list()
    contactAltRep: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    dtstamp: Optional[Union[str, XSDDateTime]] = None
    organizer: Optional[Union[Union[str, OrganizerId], list[Union[str, OrganizerId]]]] = empty_list()
    requestStatus: Optional[Union[str, RequestStatusId]] = None
    uid: Optional[str] = None
    url: Optional[Union[str, ResourceId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, UnionOfEventFreebusyJournalTodoId):
            self.id = UnionOfEventFreebusyJournalTodoId(self.id)

        if not isinstance(self.contact, list):
            self.contact = [self.contact] if self.contact is not None else []
        self.contact = [v if isinstance(v, str) else str(v) for v in self.contact]

        if not isinstance(self.contactAltRep, list):
            self.contactAltRep = [self.contactAltRep] if self.contactAltRep is not None else []
        self.contactAltRep = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.contactAltRep]

        if self.dtstamp is not None and not isinstance(self.dtstamp, XSDDateTime):
            self.dtstamp = XSDDateTime(self.dtstamp)

        if not isinstance(self.organizer, list):
            self.organizer = [self.organizer] if self.organizer is not None else []
        self.organizer = [v if isinstance(v, OrganizerId) else OrganizerId(v) for v in self.organizer]

        if self.requestStatus is not None and not isinstance(self.requestStatus, RequestStatusId):
            self.requestStatus = RequestStatusId(self.requestStatus)

        if self.uid is not None and not isinstance(self.uid, str):
            self.uid = str(self.uid)

        if self.url is not None and not isinstance(self.url, ResourceId):
            self.url = ResourceId(self.url)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UnionOfEventJournalTimezoneTodo(UnionParentClass):
    """
    The source gives no description.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["UnionOfEventJournalTimezoneTodo"]
    class_class_curie: ClassVar[str] = "ncal:UnionOfEventJournalTimezoneTodo"
    class_name: ClassVar[str] = "UnionOfEventJournalTimezoneTodo"
    class_model_uri: ClassVar[URIRef] = NCAL.UnionOfEventJournalTimezoneTodo

    id: Union[str, UnionOfEventJournalTimezoneTodoId] = None
    exdate: Optional[Union[Union[str, NcalDateTimeId], list[Union[str, NcalDateTimeId]]]] = empty_list()
    lastModified: Optional[Union[str, XSDDateTime]] = None
    recurrenceId: Optional[Union[str, RecurrenceIdentifierId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, UnionOfEventJournalTimezoneTodoId):
            self.id = UnionOfEventJournalTimezoneTodoId(self.id)

        if not isinstance(self.exdate, list):
            self.exdate = [self.exdate] if self.exdate is not None else []
        self.exdate = [v if isinstance(v, NcalDateTimeId) else NcalDateTimeId(v) for v in self.exdate]

        if self.lastModified is not None and not isinstance(self.lastModified, XSDDateTime):
            self.lastModified = XSDDateTime(self.lastModified)

        if self.recurrenceId is not None and not isinstance(self.recurrenceId, RecurrenceIdentifierId):
            self.recurrenceId = RecurrenceIdentifierId(self.recurrenceId)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Timezone(UnionOfEventJournalTimezoneTodo):
    """
    Provide a grouping of component properties that defines a time zone.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["Timezone"]
    class_class_curie: ClassVar[str] = "ncal:Timezone"
    class_name: ClassVar[str] = "Timezone"
    class_model_uri: ClassVar[URIRef] = NCAL.Timezone

    id: Union[str, TimezoneId] = None
    daylight: Optional[Union[str, TimezoneObservanceId]] = None
    standard: Optional[Union[str, TimezoneObservanceId]] = None
    tzid: Optional[str] = None
    tzurl: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    comment: Optional[Union[str, list[str]]] = empty_list()
    commentAltRep: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    dtstart: Optional[Union[str, NcalDateTimeId]] = None
    rdate: Optional[Union[Union[str, NcalTimeEntityId], list[Union[str, NcalTimeEntityId]]]] = empty_list()
    rrule: Optional[Union[Union[str, RecurrenceRuleId], list[Union[str, RecurrenceRuleId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TimezoneId):
            self.id = TimezoneId(self.id)

        if self.daylight is not None and not isinstance(self.daylight, TimezoneObservanceId):
            self.daylight = TimezoneObservanceId(self.daylight)

        if self.standard is not None and not isinstance(self.standard, TimezoneObservanceId):
            self.standard = TimezoneObservanceId(self.standard)

        if self.tzid is not None and not isinstance(self.tzid, str):
            self.tzid = str(self.tzid)

        if not isinstance(self.tzurl, list):
            self.tzurl = [self.tzurl] if self.tzurl is not None else []
        self.tzurl = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.tzurl]

        if not isinstance(self.comment, list):
            self.comment = [self.comment] if self.comment is not None else []
        self.comment = [v if isinstance(v, str) else str(v) for v in self.comment]

        if not isinstance(self.commentAltRep, list):
            self.commentAltRep = [self.commentAltRep] if self.commentAltRep is not None else []
        self.commentAltRep = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.commentAltRep]

        if self.dtstart is not None and not isinstance(self.dtstart, NcalDateTimeId):
            self.dtstart = NcalDateTimeId(self.dtstart)

        if not isinstance(self.rdate, list):
            self.rdate = [self.rdate] if self.rdate is not None else []
        self.rdate = [v if isinstance(v, NcalTimeEntityId) else NcalTimeEntityId(v) for v in self.rdate]

        if not isinstance(self.rrule, list):
            self.rrule = [self.rrule] if self.rrule is not None else []
        self.rrule = [v if isinstance(v, RecurrenceRuleId) else RecurrenceRuleId(v) for v in self.rrule]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UnionOfEventJournalTodo(UnionParentClass):
    """
    The source gives no description.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["UnionOfEventJournalTodo"]
    class_class_curie: ClassVar[str] = "ncal:UnionOfEventJournalTodo"
    class_name: ClassVar[str] = "UnionOfEventJournalTodo"
    class_model_uri: ClassVar[URIRef] = NCAL.UnionOfEventJournalTodo

    id: Union[str, UnionOfEventJournalTodoId] = None
    categories: Optional[Union[str, list[str]]] = empty_list()
    class_: Optional[Union[str, AccessClassificationId]] = None
    created: Optional[Union[str, XSDDateTime]] = None
    exrule: Optional[Union[Union[str, RecurrenceRuleId], list[Union[str, RecurrenceRuleId]]]] = empty_list()
    ncalRelation: Optional[Union[str, list[str]]] = empty_list()
    relatedToChild: Optional[Union[str, list[str]]] = empty_list()
    relatedToParent: Optional[Union[str, list[str]]] = empty_list()
    relatedToSibling: Optional[Union[str, list[str]]] = empty_list()
    sequence: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, UnionOfEventJournalTodoId):
            self.id = UnionOfEventJournalTodoId(self.id)

        if not isinstance(self.categories, list):
            self.categories = [self.categories] if self.categories is not None else []
        self.categories = [v if isinstance(v, str) else str(v) for v in self.categories]

        if self.class_ is not None and not isinstance(self.class_, AccessClassificationId):
            self.class_ = AccessClassificationId(self.class_)

        if self.created is not None and not isinstance(self.created, XSDDateTime):
            self.created = XSDDateTime(self.created)

        if not isinstance(self.exrule, list):
            self.exrule = [self.exrule] if self.exrule is not None else []
        self.exrule = [v if isinstance(v, RecurrenceRuleId) else RecurrenceRuleId(v) for v in self.exrule]

        if not isinstance(self.ncalRelation, list):
            self.ncalRelation = [self.ncalRelation] if self.ncalRelation is not None else []
        self.ncalRelation = [v if isinstance(v, str) else str(v) for v in self.ncalRelation]

        if not isinstance(self.relatedToChild, list):
            self.relatedToChild = [self.relatedToChild] if self.relatedToChild is not None else []
        self.relatedToChild = [v if isinstance(v, str) else str(v) for v in self.relatedToChild]

        if not isinstance(self.relatedToParent, list):
            self.relatedToParent = [self.relatedToParent] if self.relatedToParent is not None else []
        self.relatedToParent = [v if isinstance(v, str) else str(v) for v in self.relatedToParent]

        if not isinstance(self.relatedToSibling, list):
            self.relatedToSibling = [self.relatedToSibling] if self.relatedToSibling is not None else []
        self.relatedToSibling = [v if isinstance(v, str) else str(v) for v in self.relatedToSibling]

        if self.sequence is not None and not isinstance(self.sequence, int):
            self.sequence = int(self.sequence)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UnionOfEventTodo(UnionParentClass):
    """
    The source gives no description.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["UnionOfEventTodo"]
    class_class_curie: ClassVar[str] = "ncal:UnionOfEventTodo"
    class_name: ClassVar[str] = "UnionOfEventTodo"
    class_model_uri: ClassVar[URIRef] = NCAL.UnionOfEventTodo

    id: Union[str, UnionOfEventTodoId] = None
    geo: Optional[Union[str, ResourceId]] = None
    hasAlarm: Optional[Union[Union[str, CalendarDataObjectId], list[Union[str, CalendarDataObjectId]]]] = empty_list()
    location: Optional[str] = None
    locationAltRep: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    priority: Optional[int] = None
    resources: Optional[Union[str, list[str]]] = empty_list()
    resourcesAltRep: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, UnionOfEventTodoId):
            self.id = UnionOfEventTodoId(self.id)

        if self.geo is not None and not isinstance(self.geo, ResourceId):
            self.geo = ResourceId(self.geo)

        if not isinstance(self.hasAlarm, list):
            self.hasAlarm = [self.hasAlarm] if self.hasAlarm is not None else []
        self.hasAlarm = [v if isinstance(v, CalendarDataObjectId) else CalendarDataObjectId(v) for v in self.hasAlarm]

        if self.location is not None and not isinstance(self.location, str):
            self.location = str(self.location)

        if not isinstance(self.locationAltRep, list):
            self.locationAltRep = [self.locationAltRep] if self.locationAltRep is not None else []
        self.locationAltRep = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.locationAltRep]

        if self.priority is not None and not isinstance(self.priority, int):
            self.priority = int(self.priority)

        if not isinstance(self.resources, list):
            self.resources = [self.resources] if self.resources is not None else []
        self.resources = [v if isinstance(v, str) else str(v) for v in self.resources]

        if not isinstance(self.resourcesAltRep, list):
            self.resourcesAltRep = [self.resourcesAltRep] if self.resourcesAltRep is not None else []
        self.resourcesAltRep = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.resourcesAltRep]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo(UnionParentClass):
    """
    The source gives no description.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo"]
    class_class_curie: ClassVar[str] = "ncal:UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo"
    class_name: ClassVar[str] = "UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo"
    class_model_uri: ClassVar[URIRef] = NCAL.UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo

    id: Union[str, UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodoId] = None
    comment: Optional[Union[str, list[str]]] = empty_list()
    commentAltRep: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodoId):
            self.id = UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodoId(self.id)

        if not isinstance(self.comment, list):
            self.comment = [self.comment] if self.comment is not None else []
        self.comment = [v if isinstance(v, str) else str(v) for v in self.comment]

        if not isinstance(self.commentAltRep, list):
            self.commentAltRep = [self.commentAltRep] if self.commentAltRep is not None else []
        self.commentAltRep = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.commentAltRep]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TimezoneObservance(UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo):
    """
    The source gives no description.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["TimezoneObservance"]
    class_class_curie: ClassVar[str] = "ncal:TimezoneObservance"
    class_name: ClassVar[str] = "TimezoneObservance"
    class_model_uri: ClassVar[URIRef] = NCAL.TimezoneObservance

    id: Union[str, TimezoneObservanceId] = None
    tzname: Optional[Union[str, list[str]]] = empty_list()
    tzoffsetfrom: Optional[str] = None
    tzoffsetto: Optional[str] = None
    dtstart: Optional[Union[str, NcalDateTimeId]] = None
    rdate: Optional[Union[Union[str, NcalTimeEntityId], list[Union[str, NcalTimeEntityId]]]] = empty_list()
    rrule: Optional[Union[Union[str, RecurrenceRuleId], list[Union[str, RecurrenceRuleId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TimezoneObservanceId):
            self.id = TimezoneObservanceId(self.id)

        if not isinstance(self.tzname, list):
            self.tzname = [self.tzname] if self.tzname is not None else []
        self.tzname = [v if isinstance(v, str) else str(v) for v in self.tzname]

        if self.tzoffsetfrom is not None and not isinstance(self.tzoffsetfrom, str):
            self.tzoffsetfrom = str(self.tzoffsetfrom)

        if self.tzoffsetto is not None and not isinstance(self.tzoffsetto, str):
            self.tzoffsetto = str(self.tzoffsetto)

        if self.dtstart is not None and not isinstance(self.dtstart, NcalDateTimeId):
            self.dtstart = NcalDateTimeId(self.dtstart)

        if not isinstance(self.rdate, list):
            self.rdate = [self.rdate] if self.rdate is not None else []
        self.rdate = [v if isinstance(v, NcalTimeEntityId) else NcalTimeEntityId(v) for v in self.rdate]

        if not isinstance(self.rrule, list):
            self.rrule = [self.rrule] if self.rrule is not None else []
        self.rrule = [v if isinstance(v, RecurrenceRuleId) else RecurrenceRuleId(v) for v in self.rrule]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UnionOfTimezoneObservanceEventFreebusyTimezoneTodo(UnionParentClass):
    """
    The source gives no description.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["UnionOfTimezoneObservanceEventFreebusyTimezoneTodo"]
    class_class_curie: ClassVar[str] = "ncal:UnionOfTimezoneObservanceEventFreebusyTimezoneTodo"
    class_name: ClassVar[str] = "UnionOfTimezoneObservanceEventFreebusyTimezoneTodo"
    class_model_uri: ClassVar[URIRef] = NCAL.UnionOfTimezoneObservanceEventFreebusyTimezoneTodo

    id: Union[str, UnionOfTimezoneObservanceEventFreebusyTimezoneTodoId] = None
    dtstart: Optional[Union[str, NcalDateTimeId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, UnionOfTimezoneObservanceEventFreebusyTimezoneTodoId):
            self.id = UnionOfTimezoneObservanceEventFreebusyTimezoneTodoId(self.id)

        if self.dtstart is not None and not isinstance(self.dtstart, NcalDateTimeId):
            self.dtstart = NcalDateTimeId(self.dtstart)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UnionOfTimezoneObservanceEventJournalTimezoneTodo(UnionParentClass):
    """
    The source gives no description.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["UnionOfTimezoneObservanceEventJournalTimezoneTodo"]
    class_class_curie: ClassVar[str] = "ncal:UnionOfTimezoneObservanceEventJournalTimezoneTodo"
    class_name: ClassVar[str] = "UnionOfTimezoneObservanceEventJournalTimezoneTodo"
    class_model_uri: ClassVar[URIRef] = NCAL.UnionOfTimezoneObservanceEventJournalTimezoneTodo

    id: Union[str, UnionOfTimezoneObservanceEventJournalTimezoneTodoId] = None
    rdate: Optional[Union[Union[str, NcalTimeEntityId], list[Union[str, NcalTimeEntityId]]]] = empty_list()
    rrule: Optional[Union[Union[str, RecurrenceRuleId], list[Union[str, RecurrenceRuleId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, UnionOfTimezoneObservanceEventJournalTimezoneTodoId):
            self.id = UnionOfTimezoneObservanceEventJournalTimezoneTodoId(self.id)

        if not isinstance(self.rdate, list):
            self.rdate = [self.rdate] if self.rdate is not None else []
        self.rdate = [v if isinstance(v, NcalTimeEntityId) else NcalTimeEntityId(v) for v in self.rdate]

        if not isinstance(self.rrule, list):
            self.rrule = [self.rrule] if self.rrule is not None else []
        self.rrule = [v if isinstance(v, RecurrenceRuleId) else RecurrenceRuleId(v) for v in self.rrule]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Weekday(Resource):
    """
    Day of the week. This class has been created to provide the limited vocabulary for ncal:byday property. See the
    documentation for ncal:byday for details.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCAL["Weekday"]
    class_class_curie: ClassVar[str] = "ncal:Weekday"
    class_name: ClassVar[str] = "Weekday"
    class_model_uri: ClassVar[URIRef] = NCAL.Weekday

    id: Union[str, WeekdayId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, WeekdayId):
            self.id = WeekdayId(self.id)

        super().__post_init__(**kwargs)


# Enumerations
class AccessClassificationEnum(EnumDefinitionImpl):
    """
    Individuals of the class AccessClassification.
    """
    confidentialClassification = PermissibleValue(
        text="confidentialClassification",
        title="confidentialClassification",
        description="The source gives no description.",
        meaning=NCAL["confidentialClassification"])
    privateClassification = PermissibleValue(
        text="privateClassification",
        title="privateClassification",
        description="The source gives no description.",
        meaning=NCAL["privateClassification"])
    publicClassification = PermissibleValue(
        text="publicClassification",
        title="publicClassification",
        description="The source gives no description.",
        meaning=NCAL["publicClassification"])

    _defn = EnumDefinition(
        name="AccessClassificationEnum",
        description="Individuals of the class AccessClassification.",
    )

class AlarmActionEnum(EnumDefinitionImpl):
    """
    Individuals of the class AlarmAction.
    """
    audioAction = PermissibleValue(
        text="audioAction",
        title="audioAction",
        description="The source gives no description.",
        meaning=NCAL["audioAction"])
    displayAction = PermissibleValue(
        text="displayAction",
        title="displayAction",
        description="The source gives no description.",
        meaning=NCAL["displayAction"])
    emailAction = PermissibleValue(
        text="emailAction",
        title="emailAction",
        description="The source gives no description.",
        meaning=NCAL["emailAction"])
    procedureAction = PermissibleValue(
        text="procedureAction",
        title="procedureAction",
        description="The source gives no description.",
        meaning=NCAL["procedureAction"])

    _defn = EnumDefinition(
        name="AlarmActionEnum",
        description="Individuals of the class AlarmAction.",
    )

class AttachmentEncodingEnum(EnumDefinitionImpl):
    """
    Individuals of the class AttachmentEncoding.
    """
    _8bitEncoding = PermissibleValue(
        text="_8bitEncoding",
        title="_8bitEncoding",
        description="The source gives no description.",
        meaning=NCAL["_8bitEncoding"])
    base64Encoding = PermissibleValue(
        text="base64Encoding",
        title="base64Encoding",
        description="The source gives no description.",
        meaning=NCAL["base64Encoding"])

    _defn = EnumDefinition(
        name="AttachmentEncodingEnum",
        description="Individuals of the class AttachmentEncoding.",
    )

class AttendeeRoleEnum(EnumDefinitionImpl):
    """
    Individuals of the class AttendeeRole.
    """
    chairRole = PermissibleValue(
        text="chairRole",
        title="chairRole",
        description="The source gives no description.",
        meaning=NCAL["chairRole"])
    nonParticipantRole = PermissibleValue(
        text="nonParticipantRole",
        title="nonParticipantRole",
        description="The source gives no description.",
        meaning=NCAL["nonParticipantRole"])
    optParticipantRole = PermissibleValue(
        text="optParticipantRole",
        title="optParticipantRole",
        description="The source gives no description.",
        meaning=NCAL["optParticipantRole"])
    reqParticipantRole = PermissibleValue(
        text="reqParticipantRole",
        title="reqParticipantRole",
        description="The source gives no description.",
        meaning=NCAL["reqParticipantRole"])

    _defn = EnumDefinition(
        name="AttendeeRoleEnum",
        description="Individuals of the class AttendeeRole.",
    )

class CalendarScaleEnum(EnumDefinitionImpl):
    """
    Individuals of the class CalendarScale.
    """
    gregorianCalendarScale = PermissibleValue(
        text="gregorianCalendarScale",
        title="gregorianCalendarScale",
        description="The source gives no description.",
        meaning=NCAL["gregorianCalendarScale"])

    _defn = EnumDefinition(
        name="CalendarScaleEnum",
        description="Individuals of the class CalendarScale.",
    )

class CalendarUserTypeEnum(EnumDefinitionImpl):
    """
    Individuals of the class CalendarUserType.
    """
    groupUserType = PermissibleValue(
        text="groupUserType",
        title="groupUserType",
        description="The source gives no description.",
        meaning=NCAL["groupUserType"])
    individualUserType = PermissibleValue(
        text="individualUserType",
        title="individualUserType",
        description="The source gives no description.",
        meaning=NCAL["individualUserType"])
    resourceUserType = PermissibleValue(
        text="resourceUserType",
        title="resourceUserType",
        description="The source gives no description.",
        meaning=NCAL["resourceUserType"])
    roomUserType = PermissibleValue(
        text="roomUserType",
        title="roomUserType",
        description="The source gives no description.",
        meaning=NCAL["roomUserType"])
    unknownUserType = PermissibleValue(
        text="unknownUserType",
        title="unknownUserType",
        description="The source gives no description.",
        meaning=NCAL["unknownUserType"])

    _defn = EnumDefinition(
        name="CalendarUserTypeEnum",
        description="Individuals of the class CalendarUserType.",
    )

class EventStatusEnum(EnumDefinitionImpl):
    """
    Individuals of the class EventStatus.
    """
    cancelledEventStatus = PermissibleValue(
        text="cancelledEventStatus",
        title="cancelledEventStatus",
        description="The source gives no description.",
        meaning=NCAL["cancelledEventStatus"])
    confirmedStatus = PermissibleValue(
        text="confirmedStatus",
        title="confirmedStatus",
        description="The source gives no description.",
        meaning=NCAL["confirmedStatus"])
    tentativeStatus = PermissibleValue(
        text="tentativeStatus",
        title="tentativeStatus",
        description="The source gives no description.",
        meaning=NCAL["tentativeStatus"])

    _defn = EnumDefinition(
        name="EventStatusEnum",
        description="Individuals of the class EventStatus.",
    )

class FreebusyTypeEnum(EnumDefinitionImpl):
    """
    Individuals of the class FreebusyType.
    """
    busyFreebusyType = PermissibleValue(
        text="busyFreebusyType",
        title="busyFreebusyType",
        description="The source gives no description.",
        meaning=NCAL["busyFreebusyType"])
    busyTentativeFreebusyType = PermissibleValue(
        text="busyTentativeFreebusyType",
        title="busyTentativeFreebusyType",
        description="The source gives no description.",
        meaning=NCAL["busyTentativeFreebusyType"])
    busyUnavailableFreebusyType = PermissibleValue(
        text="busyUnavailableFreebusyType",
        title="busyUnavailableFreebusyType",
        description="The source gives no description.",
        meaning=NCAL["busyUnavailableFreebusyType"])
    freeFreebusyType = PermissibleValue(
        text="freeFreebusyType",
        title="freeFreebusyType",
        description="The source gives no description.",
        meaning=NCAL["freeFreebusyType"])

    _defn = EnumDefinition(
        name="FreebusyTypeEnum",
        description="Individuals of the class FreebusyType.",
    )

class JournalStatusEnum(EnumDefinitionImpl):
    """
    Individuals of the class JournalStatus.
    """
    cancelledJournalStatus = PermissibleValue(
        text="cancelledJournalStatus",
        title="cancelledJournalStatus",
        description="The source gives no description.",
        meaning=NCAL["cancelledJournalStatus"])
    draftStatus = PermissibleValue(
        text="draftStatus",
        title="draftStatus",
        description="The source gives no description.",
        meaning=NCAL["draftStatus"])
    finalStatus = PermissibleValue(
        text="finalStatus",
        title="finalStatus",
        description="The source gives no description.",
        meaning=NCAL["finalStatus"])

    _defn = EnumDefinition(
        name="JournalStatusEnum",
        description="Individuals of the class JournalStatus.",
    )

class ParticipationStatusEnum(EnumDefinitionImpl):
    """
    Individuals of the class ParticipationStatus.
    """
    acceptedParticipationStatus = PermissibleValue(
        text="acceptedParticipationStatus",
        title="acceptedParticipationStatus",
        description="The source gives no description.",
        meaning=NCAL["acceptedParticipationStatus"])
    completedParticipationStatus = PermissibleValue(
        text="completedParticipationStatus",
        title="completedParticipationStatus",
        description="The source gives no description.",
        meaning=NCAL["completedParticipationStatus"])
    declinedParticipationStatus = PermissibleValue(
        text="declinedParticipationStatus",
        title="declinedParticipationStatus",
        description="The source gives no description.",
        meaning=NCAL["declinedParticipationStatus"])
    delegatedParticipationStatus = PermissibleValue(
        text="delegatedParticipationStatus",
        title="delegatedParticipationStatus",
        description="The source gives no description.",
        meaning=NCAL["delegatedParticipationStatus"])
    inProcessParticipationStatus = PermissibleValue(
        text="inProcessParticipationStatus",
        title="inProcessParticipationStatus",
        description="The source gives no description.",
        meaning=NCAL["inProcessParticipationStatus"])
    needsActionParticipationStatus = PermissibleValue(
        text="needsActionParticipationStatus",
        title="needsActionParticipationStatus",
        description="The source gives no description.",
        meaning=NCAL["needsActionParticipationStatus"])
    tentativeParticipationStatus = PermissibleValue(
        text="tentativeParticipationStatus",
        title="tentativeParticipationStatus",
        description="The source gives no description.",
        meaning=NCAL["tentativeParticipationStatus"])

    _defn = EnumDefinition(
        name="ParticipationStatusEnum",
        description="Individuals of the class ParticipationStatus.",
    )

class RecurrenceFrequencyEnum(EnumDefinitionImpl):
    """
    Individuals of the class RecurrenceFrequency.
    """
    daily = PermissibleValue(
        text="daily",
        title="daily",
        description="The source gives no description.",
        meaning=NCAL["daily"])
    hourly = PermissibleValue(
        text="hourly",
        title="hourly",
        description="The source gives no description.",
        meaning=NCAL["hourly"])
    minutely = PermissibleValue(
        text="minutely",
        title="minutely",
        description="The source gives no description.",
        meaning=NCAL["minutely"])
    monthly = PermissibleValue(
        text="monthly",
        title="monthly",
        description="The source gives no description.",
        meaning=NCAL["monthly"])
    secondly = PermissibleValue(
        text="secondly",
        title="secondly",
        description="The source gives no description.",
        meaning=NCAL["secondly"])
    weekly = PermissibleValue(
        text="weekly",
        title="weekly",
        description="The source gives no description.",
        meaning=NCAL["weekly"])
    yearly = PermissibleValue(
        text="yearly",
        title="yearly",
        description="The source gives no description.",
        meaning=NCAL["yearly"])

    _defn = EnumDefinition(
        name="RecurrenceFrequencyEnum",
        description="Individuals of the class RecurrenceFrequency.",
    )

class RecurrenceIdentifierRangeEnum(EnumDefinitionImpl):
    """
    Individuals of the class RecurrenceIdentifierRange.
    """
    thisAndFutureRange = PermissibleValue(
        text="thisAndFutureRange",
        title="thisAndFutureRange",
        description="The source gives no description.",
        meaning=NCAL["thisAndFutureRange"])
    thisAndPriorRange = PermissibleValue(
        text="thisAndPriorRange",
        title="thisAndPriorRange",
        description="The source gives no description.",
        meaning=NCAL["thisAndPriorRange"])

    _defn = EnumDefinition(
        name="RecurrenceIdentifierRangeEnum",
        description="Individuals of the class RecurrenceIdentifierRange.",
    )

class TimeTransparencyEnum(EnumDefinitionImpl):
    """
    Individuals of the class TimeTransparency.
    """
    opaqueTransparency = PermissibleValue(
        text="opaqueTransparency",
        title="opaqueTransparency",
        description="The source gives no description.",
        meaning=NCAL["opaqueTransparency"])
    transparentTransparency = PermissibleValue(
        text="transparentTransparency",
        title="transparentTransparency",
        description="The source gives no description.",
        meaning=NCAL["transparentTransparency"])

    _defn = EnumDefinition(
        name="TimeTransparencyEnum",
        description="Individuals of the class TimeTransparency.",
    )

class TodoStatusEnum(EnumDefinitionImpl):
    """
    Individuals of the class TodoStatus.
    """
    cancelledTodoStatus = PermissibleValue(
        text="cancelledTodoStatus",
        title="cancelledTodoStatus",
        description="The source gives no description.",
        meaning=NCAL["cancelledTodoStatus"])
    completedStatus = PermissibleValue(
        text="completedStatus",
        title="completedStatus",
        description="The source gives no description.",
        meaning=NCAL["completedStatus"])
    inProcessStatus = PermissibleValue(
        text="inProcessStatus",
        title="inProcessStatus",
        description="The source gives no description.",
        meaning=NCAL["inProcessStatus"])
    needsActionStatus = PermissibleValue(
        text="needsActionStatus",
        title="needsActionStatus",
        description="The source gives no description.",
        meaning=NCAL["needsActionStatus"])

    _defn = EnumDefinition(
        name="TodoStatusEnum",
        description="Individuals of the class TodoStatus.",
    )

class TriggerRelationEnum(EnumDefinitionImpl):
    """
    Individuals of the class TriggerRelation.
    """
    endTriggerRelation = PermissibleValue(
        text="endTriggerRelation",
        title="endTriggerRelation",
        description="The source gives no description.",
        meaning=NCAL["endTriggerRelation"])
    startTriggerRelation = PermissibleValue(
        text="startTriggerRelation",
        title="startTriggerRelation",
        description="The source gives no description.",
        meaning=NCAL["startTriggerRelation"])

    _defn = EnumDefinition(
        name="TriggerRelationEnum",
        description="Individuals of the class TriggerRelation.",
    )

class WeekdayEnum(EnumDefinitionImpl):
    """
    Individuals of the class Weekday.
    """
    friday = PermissibleValue(
        text="friday",
        title="friday",
        description="The source gives no description.",
        meaning=NCAL["friday"])
    monday = PermissibleValue(
        text="monday",
        title="monday",
        description="The source gives no description.",
        meaning=NCAL["monday"])
    saturday = PermissibleValue(
        text="saturday",
        title="saturday",
        description="The source gives no description.",
        meaning=NCAL["saturday"])
    sunday = PermissibleValue(
        text="sunday",
        title="sunday",
        description="The source gives no description.",
        meaning=NCAL["sunday"])
    thursday = PermissibleValue(
        text="thursday",
        title="thursday",
        description="The source gives no description.",
        meaning=NCAL["thursday"])
    tuesday = PermissibleValue(
        text="tuesday",
        title="tuesday",
        description="The source gives no description.",
        meaning=NCAL["tuesday"])
    wednesday = PermissibleValue(
        text="wednesday",
        title="wednesday",
        description="The source gives no description.",
        meaning=NCAL["wednesday"])

    _defn = EnumDefinition(
        name="WeekdayEnum",
        description="Individuals of the class Weekday.",
    )

# Slots
class slots:
    pass

slots.action = Slot(uri=NCAL.action, name="action", curie=NCAL.curie('action'),
                   model_uri=NCAL.action, domain=Alarm, range=Optional[Union[Union[str, AlarmActionId], list[Union[str, AlarmActionId]]]])

slots.attach = Slot(uri=NCAL.attach, name="attach", curie=NCAL.curie('attach'),
                   model_uri=NCAL.attach, domain=UnionOfAlarmEventJournalTodo, range=Optional[Union[Union[str, AttachmentId], list[Union[str, AttachmentId]]]])

slots.attachmentContent = Slot(uri=NCAL.attachmentContent, name="attachmentContent", curie=NCAL.curie('attachmentContent'),
                   model_uri=NCAL.attachmentContent, domain=Attachment, range=Optional[Union[str, list[str]]])

slots.attachmentUri = Slot(uri=NCAL.attachmentUri, name="attachmentUri", curie=NCAL.curie('attachmentUri'),
                   model_uri=NCAL.attachmentUri, domain=Attachment, range=Optional[Union[str, ResourceId]])

slots.attendee = Slot(uri=NCAL.attendee, name="attendee", curie=NCAL.curie('attendee'),
                   model_uri=NCAL.attendee, domain=UnionOfAlarmEventFreebusyJournalTodo, range=Optional[Union[Union[str, AttendeeId], list[Union[str, AttendeeId]]]])

slots.byday = Slot(uri=NCAL.byday, name="byday", curie=NCAL.curie('byday'),
                   model_uri=NCAL.byday, domain=RecurrenceRule, range=Optional[Union[Union[str, BydayRulePartId], list[Union[str, BydayRulePartId]]]])

slots.bydayModifier = Slot(uri=NCAL.bydayModifier, name="bydayModifier", curie=NCAL.curie('bydayModifier'),
                   model_uri=NCAL.bydayModifier, domain=BydayRulePart, range=Optional[int])

slots.bydayWeekday = Slot(uri=NCAL.bydayWeekday, name="bydayWeekday", curie=NCAL.curie('bydayWeekday'),
                   model_uri=NCAL.bydayWeekday, domain=BydayRulePart, range=Optional[Union[Union[str, WeekdayId], list[Union[str, WeekdayId]]]])

slots.byhour = Slot(uri=NCAL.byhour, name="byhour", curie=NCAL.curie('byhour'),
                   model_uri=NCAL.byhour, domain=RecurrenceRule, range=Optional[Union[int, list[int]]])

slots.byminute = Slot(uri=NCAL.byminute, name="byminute", curie=NCAL.curie('byminute'),
                   model_uri=NCAL.byminute, domain=RecurrenceRule, range=Optional[Union[int, list[int]]])

slots.bymonth = Slot(uri=NCAL.bymonth, name="bymonth", curie=NCAL.curie('bymonth'),
                   model_uri=NCAL.bymonth, domain=RecurrenceRule, range=Optional[Union[int, list[int]]])

slots.bymonthday = Slot(uri=NCAL.bymonthday, name="bymonthday", curie=NCAL.curie('bymonthday'),
                   model_uri=NCAL.bymonthday, domain=RecurrenceRule, range=Optional[Union[int, list[int]]])

slots.bysecond = Slot(uri=NCAL.bysecond, name="bysecond", curie=NCAL.curie('bysecond'),
                   model_uri=NCAL.bysecond, domain=RecurrenceRule, range=Optional[Union[int, list[int]]])

slots.bysetpos = Slot(uri=NCAL.bysetpos, name="bysetpos", curie=NCAL.curie('bysetpos'),
                   model_uri=NCAL.bysetpos, domain=RecurrenceRule, range=Optional[Union[int, list[int]]])

slots.byweekno = Slot(uri=NCAL.byweekno, name="byweekno", curie=NCAL.curie('byweekno'),
                   model_uri=NCAL.byweekno, domain=RecurrenceRule, range=Optional[Union[int, list[int]]])

slots.byyearday = Slot(uri=NCAL.byyearday, name="byyearday", curie=NCAL.curie('byyearday'),
                   model_uri=NCAL.byyearday, domain=RecurrenceRule, range=Optional[Union[int, list[int]]])

slots.calscale = Slot(uri=NCAL.calscale, name="calscale", curie=NCAL.curie('calscale'),
                   model_uri=NCAL.calscale, domain=Calendar, range=Optional[Union[str, CalendarScaleId]])

slots.categories = Slot(uri=NCAL.categories, name="categories", curie=NCAL.curie('categories'),
                   model_uri=NCAL.categories, domain=UnionOfEventJournalTodo, range=Optional[Union[str, list[str]]])

slots.class_ = Slot(uri=NCAL['class'], name="class", curie=NCAL.curie('class'),
                   model_uri=NCAL.class_, domain=UnionOfEventJournalTodo, range=Optional[Union[str, AccessClassificationId]])

slots.comment = Slot(uri=NCAL.comment, name="comment", curie=NCAL.curie('comment'),
                   model_uri=NCAL.comment, domain=UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo, range=Optional[Union[str, list[str]]])

slots.commentAltRep = Slot(uri=NCAL.commentAltRep, name="commentAltRep", curie=NCAL.curie('commentAltRep'),
                   model_uri=NCAL.commentAltRep, domain=UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.completed = Slot(uri=NCAL.completed, name="completed", curie=NCAL.curie('completed'),
                   model_uri=NCAL.completed, domain=Todo, range=Optional[Union[str, XSDDateTime]])

slots.component = Slot(uri=NCAL.component, name="component", curie=NCAL.curie('component'),
                   model_uri=NCAL.component, domain=Calendar, range=Optional[Union[Union[str, CalendarDataObjectId], list[Union[str, CalendarDataObjectId]]]])

slots.contact = Slot(uri=NCAL.contact, name="contact", curie=NCAL.curie('contact'),
                   model_uri=NCAL.contact, domain=UnionOfEventFreebusyJournalTodo, range=Optional[Union[str, list[str]]])

slots.contactAltRep = Slot(uri=NCAL.contactAltRep, name="contactAltRep", curie=NCAL.curie('contactAltRep'),
                   model_uri=NCAL.contactAltRep, domain=UnionOfEventFreebusyJournalTodo, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.count = Slot(uri=NCAL.count, name="count", curie=NCAL.curie('count'),
                   model_uri=NCAL.count, domain=RecurrenceRule, range=Optional[int])

slots.created = Slot(uri=NCAL.created, name="created", curie=NCAL.curie('created'),
                   model_uri=NCAL.created, domain=UnionOfEventJournalTodo, range=Optional[Union[str, XSDDateTime]])

slots.cutype = Slot(uri=NCAL.cutype, name="cutype", curie=NCAL.curie('cutype'),
                   model_uri=NCAL.cutype, domain=Attendee, range=Optional[Union[Union[str, CalendarUserTypeId], list[Union[str, CalendarUserTypeId]]]])

slots.date = Slot(uri=NCAL.date, name="date", curie=NCAL.curie('date'),
                   model_uri=NCAL.date, domain=NcalDateTime, range=Optional[Union[str, XSDDate]])

slots.dateTime = Slot(uri=NCAL.dateTime, name="dateTime", curie=NCAL.curie('dateTime'),
                   model_uri=NCAL.dateTime, domain=NcalDateTime, range=Optional[Union[str, XSDDateTime]])

slots.daylight = Slot(uri=NCAL.daylight, name="daylight", curie=NCAL.curie('daylight'),
                   model_uri=NCAL.daylight, domain=Timezone, range=Optional[Union[str, TimezoneObservanceId]])

slots.delegatedFrom = Slot(uri=NCAL.delegatedFrom, name="delegatedFrom", curie=NCAL.curie('delegatedFrom'),
                   model_uri=NCAL.delegatedFrom, domain=Attendee, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.delegatedTo = Slot(uri=NCAL.delegatedTo, name="delegatedTo", curie=NCAL.curie('delegatedTo'),
                   model_uri=NCAL.delegatedTo, domain=Attendee, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.description = Slot(uri=NCAL.description, name="description", curie=NCAL.curie('description'),
                   model_uri=NCAL.description, domain=UnionOfAlarmEventJournalTodo, range=Optional[Union[str, list[str]]])

slots.descriptionAltRep = Slot(uri=NCAL.descriptionAltRep, name="descriptionAltRep", curie=NCAL.curie('descriptionAltRep'),
                   model_uri=NCAL.descriptionAltRep, domain=UnionOfAlarmEventJournalTodo, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.dir = Slot(uri=NCAL.dir, name="dir", curie=NCAL.curie('dir'),
                   model_uri=NCAL.dir, domain=AttendeeOrOrganizer, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.dtend = Slot(uri=NCAL.dtend, name="dtend", curie=NCAL.curie('dtend'),
                   model_uri=NCAL.dtend, domain=UnionOfEventFreebusy, range=Optional[Union[str, NcalDateTimeId]])

slots.dtstamp = Slot(uri=NCAL.dtstamp, name="dtstamp", curie=NCAL.curie('dtstamp'),
                   model_uri=NCAL.dtstamp, domain=UnionOfEventFreebusyJournalTodo, range=Optional[Union[str, XSDDateTime]])

slots.dtstart = Slot(uri=NCAL.dtstart, name="dtstart", curie=NCAL.curie('dtstart'),
                   model_uri=NCAL.dtstart, domain=UnionOfTimezoneObservanceEventFreebusyTimezoneTodo, range=Optional[Union[str, NcalDateTimeId]])

slots.due = Slot(uri=NCAL.due, name="due", curie=NCAL.curie('due'),
                   model_uri=NCAL.due, domain=Todo, range=Optional[Union[str, NcalDateTimeId]])

slots.duration = Slot(uri=NCAL.duration, name="duration", curie=NCAL.curie('duration'),
                   model_uri=NCAL.duration, domain=UnionOfAlarmEventFreebusyTodo, range=Optional[Union[str, XsdDuration]])

slots.encoding = Slot(uri=NCAL.encoding, name="encoding", curie=NCAL.curie('encoding'),
                   model_uri=NCAL.encoding, domain=Attachment, range=Optional[Union[str, AttachmentEncodingId]])

slots.eventStatus = Slot(uri=NCAL.eventStatus, name="eventStatus", curie=NCAL.curie('eventStatus'),
                   model_uri=NCAL.eventStatus, domain=Event, range=Optional[Union[str, EventStatusId]])

slots.exdate = Slot(uri=NCAL.exdate, name="exdate", curie=NCAL.curie('exdate'),
                   model_uri=NCAL.exdate, domain=UnionOfEventJournalTimezoneTodo, range=Optional[Union[Union[str, NcalDateTimeId], list[Union[str, NcalDateTimeId]]]])

slots.exrule = Slot(uri=NCAL.exrule, name="exrule", curie=NCAL.curie('exrule'),
                   model_uri=NCAL.exrule, domain=UnionOfEventJournalTodo, range=Optional[Union[Union[str, RecurrenceRuleId], list[Union[str, RecurrenceRuleId]]]])

slots.fbtype = Slot(uri=NCAL.fbtype, name="fbtype", curie=NCAL.curie('fbtype'),
                   model_uri=NCAL.fbtype, domain=FreebusyPeriod, range=Optional[Union[str, FreebusyTypeId]])

slots.fmttype = Slot(uri=NCAL.fmttype, name="fmttype", curie=NCAL.curie('fmttype'),
                   model_uri=NCAL.fmttype, domain=Attachment, range=Optional[str])

slots.freebusy = Slot(uri=NCAL.freebusy, name="freebusy", curie=NCAL.curie('freebusy'),
                   model_uri=NCAL.freebusy, domain=Freebusy, range=Optional[Union[Union[str, FreebusyPeriodId], list[Union[str, FreebusyPeriodId]]]])

slots.freq = Slot(uri=NCAL.freq, name="freq", curie=NCAL.curie('freq'),
                   model_uri=NCAL.freq, domain=RecurrenceRule, range=Optional[Union[str, RecurrenceFrequencyId]])

slots.geo = Slot(uri=NCAL.geo, name="geo", curie=NCAL.curie('geo'),
                   model_uri=NCAL.geo, domain=UnionOfEventTodo, range=Optional[Union[str, ResourceId]])

slots.hasAlarm = Slot(uri=NCAL.hasAlarm, name="hasAlarm", curie=NCAL.curie('hasAlarm'),
                   model_uri=NCAL.hasAlarm, domain=UnionOfEventTodo, range=Optional[Union[Union[str, CalendarDataObjectId], list[Union[str, CalendarDataObjectId]]]])

slots.interval = Slot(uri=NCAL.interval, name="interval", curie=NCAL.curie('interval'),
                   model_uri=NCAL.interval, domain=RecurrenceRule, range=Optional[int])

slots.involvedContact = Slot(uri=NCAL.involvedContact, name="involvedContact", curie=NCAL.curie('involvedContact'),
                   model_uri=NCAL.involvedContact, domain=AttendeeOrOrganizer, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.journalStatus = Slot(uri=NCAL.journalStatus, name="journalStatus", curie=NCAL.curie('journalStatus'),
                   model_uri=NCAL.journalStatus, domain=Journal, range=Optional[Union[str, JournalStatusId]])

slots.lastModified = Slot(uri=NCAL.lastModified, name="lastModified", curie=NCAL.curie('lastModified'),
                   model_uri=NCAL.lastModified, domain=UnionOfEventJournalTimezoneTodo, range=Optional[Union[str, XSDDateTime]])

slots.location = Slot(uri=NCAL.location, name="location", curie=NCAL.curie('location'),
                   model_uri=NCAL.location, domain=UnionOfEventTodo, range=Optional[str])

slots.locationAltRep = Slot(uri=NCAL.locationAltRep, name="locationAltRep", curie=NCAL.curie('locationAltRep'),
                   model_uri=NCAL.locationAltRep, domain=UnionOfEventTodo, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.member = Slot(uri=NCAL.member, name="member", curie=NCAL.curie('member'),
                   model_uri=NCAL.member, domain=Attendee, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.method = Slot(uri=NCAL.method, name="method", curie=NCAL.curie('method'),
                   model_uri=NCAL.method, domain=Calendar, range=Optional[str])

slots.ncalRelation = Slot(uri=NCAL.ncalRelation, name="ncalRelation", curie=NCAL.curie('ncalRelation'),
                   model_uri=NCAL.ncalRelation, domain=UnionOfEventJournalTodo, range=Optional[Union[str, list[str]]])

slots.ncalTimezone = Slot(uri=NCAL.ncalTimezone, name="ncalTimezone", curie=NCAL.curie('ncalTimezone'),
                   model_uri=NCAL.ncalTimezone, domain=NcalDateTime, range=Optional[Union[str, TimezoneId]])

slots.organizer = Slot(uri=NCAL.organizer, name="organizer", curie=NCAL.curie('organizer'),
                   model_uri=NCAL.organizer, domain=UnionOfEventFreebusyJournalTodo, range=Optional[Union[Union[str, OrganizerId], list[Union[str, OrganizerId]]]])

slots.partstat = Slot(uri=NCAL.partstat, name="partstat", curie=NCAL.curie('partstat'),
                   model_uri=NCAL.partstat, domain=Attendee, range=Optional[Union[Union[str, ParticipationStatusId], list[Union[str, ParticipationStatusId]]]])

slots.percentComplete = Slot(uri=NCAL.percentComplete, name="percentComplete", curie=NCAL.curie('percentComplete'),
                   model_uri=NCAL.percentComplete, domain=Todo, range=Optional[Union[int, list[int]]])

slots.periodBegin = Slot(uri=NCAL.periodBegin, name="periodBegin", curie=NCAL.curie('periodBegin'),
                   model_uri=NCAL.periodBegin, domain=NcalPeriod, range=Optional[Union[str, XSDDateTime]])

slots.periodDuration = Slot(uri=NCAL.periodDuration, name="periodDuration", curie=NCAL.curie('periodDuration'),
                   model_uri=NCAL.periodDuration, domain=NcalPeriod, range=Optional[Union[str, XsdDuration]])

slots.periodEnd = Slot(uri=NCAL.periodEnd, name="periodEnd", curie=NCAL.curie('periodEnd'),
                   model_uri=NCAL.periodEnd, domain=NcalPeriod, range=Optional[Union[str, XSDDateTime]])

slots.priority = Slot(uri=NCAL.priority, name="priority", curie=NCAL.curie('priority'),
                   model_uri=NCAL.priority, domain=UnionOfEventTodo, range=Optional[int])

slots.prodid = Slot(uri=NCAL.prodid, name="prodid", curie=NCAL.curie('prodid'),
                   model_uri=NCAL.prodid, domain=Calendar, range=Optional[Union[str, list[str]]])

slots.range = Slot(uri=NCAL.range, name="range", curie=NCAL.curie('range'),
                   model_uri=NCAL.range, domain=RecurrenceIdentifier, range=Optional[Union[str, RecurrenceIdentifierRangeId]])

slots.rdate = Slot(uri=NCAL.rdate, name="rdate", curie=NCAL.curie('rdate'),
                   model_uri=NCAL.rdate, domain=UnionOfTimezoneObservanceEventJournalTimezoneTodo, range=Optional[Union[Union[str, NcalTimeEntityId], list[Union[str, NcalTimeEntityId]]]])

slots.recurrenceId = Slot(uri=NCAL.recurrenceId, name="recurrenceId", curie=NCAL.curie('recurrenceId'),
                   model_uri=NCAL.recurrenceId, domain=UnionOfEventJournalTimezoneTodo, range=Optional[Union[str, RecurrenceIdentifierId]])

slots.recurrenceIdDateTime = Slot(uri=NCAL.recurrenceIdDateTime, name="recurrenceIdDateTime", curie=NCAL.curie('recurrenceIdDateTime'),
                   model_uri=NCAL.recurrenceIdDateTime, domain=RecurrenceIdentifier, range=Optional[Union[str, NcalDateTimeId]])

slots.related = Slot(uri=NCAL.related, name="related", curie=NCAL.curie('related'),
                   model_uri=NCAL.related, domain=Trigger, range=Optional[Union[Union[str, TriggerRelationId], list[Union[str, TriggerRelationId]]]])

slots.relatedToChild = Slot(uri=NCAL.relatedToChild, name="relatedToChild", curie=NCAL.curie('relatedToChild'),
                   model_uri=NCAL.relatedToChild, domain=UnionOfEventJournalTodo, range=Optional[Union[str, list[str]]])

slots.relatedToParent = Slot(uri=NCAL.relatedToParent, name="relatedToParent", curie=NCAL.curie('relatedToParent'),
                   model_uri=NCAL.relatedToParent, domain=UnionOfEventJournalTodo, range=Optional[Union[str, list[str]]])

slots.relatedToSibling = Slot(uri=NCAL.relatedToSibling, name="relatedToSibling", curie=NCAL.curie('relatedToSibling'),
                   model_uri=NCAL.relatedToSibling, domain=UnionOfEventJournalTodo, range=Optional[Union[str, list[str]]])

slots.repeat = Slot(uri=NCAL.repeat, name="repeat", curie=NCAL.curie('repeat'),
                   model_uri=NCAL.repeat, domain=Alarm, range=Optional[int])

slots.requestStatus = Slot(uri=NCAL.requestStatus, name="requestStatus", curie=NCAL.curie('requestStatus'),
                   model_uri=NCAL.requestStatus, domain=UnionOfEventFreebusyJournalTodo, range=Optional[Union[str, RequestStatusId]])

slots.requestStatusData = Slot(uri=NCAL.requestStatusData, name="requestStatusData", curie=NCAL.curie('requestStatusData'),
                   model_uri=NCAL.requestStatusData, domain=RequestStatus, range=Optional[Union[str, list[str]]])

slots.resources = Slot(uri=NCAL.resources, name="resources", curie=NCAL.curie('resources'),
                   model_uri=NCAL.resources, domain=UnionOfEventTodo, range=Optional[Union[str, list[str]]])

slots.resourcesAltRep = Slot(uri=NCAL.resourcesAltRep, name="resourcesAltRep", curie=NCAL.curie('resourcesAltRep'),
                   model_uri=NCAL.resourcesAltRep, domain=UnionOfEventTodo, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.returnStatus = Slot(uri=NCAL.returnStatus, name="returnStatus", curie=NCAL.curie('returnStatus'),
                   model_uri=NCAL.returnStatus, domain=RequestStatus, range=Optional[str])

slots.role = Slot(uri=NCAL.role, name="role", curie=NCAL.curie('role'),
                   model_uri=NCAL.role, domain=Attendee, range=Optional[Union[Union[str, AttendeeRoleId], list[Union[str, AttendeeRoleId]]]])

slots.rrule = Slot(uri=NCAL.rrule, name="rrule", curie=NCAL.curie('rrule'),
                   model_uri=NCAL.rrule, domain=UnionOfTimezoneObservanceEventJournalTimezoneTodo, range=Optional[Union[Union[str, RecurrenceRuleId], list[Union[str, RecurrenceRuleId]]]])

slots.rsvp = Slot(uri=NCAL.rsvp, name="rsvp", curie=NCAL.curie('rsvp'),
                   model_uri=NCAL.rsvp, domain=Attendee, range=Optional[Union[bool, Bool]])

slots.sentBy = Slot(uri=NCAL.sentBy, name="sentBy", curie=NCAL.curie('sentBy'),
                   model_uri=NCAL.sentBy, domain=AttendeeOrOrganizer, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.sequence = Slot(uri=NCAL.sequence, name="sequence", curie=NCAL.curie('sequence'),
                   model_uri=NCAL.sequence, domain=UnionOfEventJournalTodo, range=Optional[int])

slots.standard = Slot(uri=NCAL.standard, name="standard", curie=NCAL.curie('standard'),
                   model_uri=NCAL.standard, domain=Timezone, range=Optional[Union[str, TimezoneObservanceId]])

slots.statusDescription = Slot(uri=NCAL.statusDescription, name="statusDescription", curie=NCAL.curie('statusDescription'),
                   model_uri=NCAL.statusDescription, domain=RequestStatus, range=Optional[str])

slots.summary = Slot(uri=NCAL.summary, name="summary", curie=NCAL.curie('summary'),
                   model_uri=NCAL.summary, domain=UnionOfAlarmEventJournalTodo, range=Optional[Union[str, list[str]]])

slots.summaryAltRep = Slot(uri=NCAL.summaryAltRep, name="summaryAltRep", curie=NCAL.curie('summaryAltRep'),
                   model_uri=NCAL.summaryAltRep, domain=UnionOfAlarmEventJournalTodo, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.todoStatus = Slot(uri=NCAL.todoStatus, name="todoStatus", curie=NCAL.curie('todoStatus'),
                   model_uri=NCAL.todoStatus, domain=Todo, range=Optional[Union[str, TodoStatusId]])

slots.transp = Slot(uri=NCAL.transp, name="transp", curie=NCAL.curie('transp'),
                   model_uri=NCAL.transp, domain=Event, range=Optional[Union[str, TimeTransparencyId]])

slots.trigger = Slot(uri=NCAL.trigger, name="trigger", curie=NCAL.curie('trigger'),
                   model_uri=NCAL.trigger, domain=UnionOfAlarmEventTodo, range=Optional[Union[Union[str, TriggerId], list[Union[str, TriggerId]]]])

slots.triggerDateTime = Slot(uri=NCAL.triggerDateTime, name="triggerDateTime", curie=NCAL.curie('triggerDateTime'),
                   model_uri=NCAL.triggerDateTime, domain=Trigger, range=Optional[Union[str, XSDDateTime]])

slots.triggerDuration = Slot(uri=NCAL.triggerDuration, name="triggerDuration", curie=NCAL.curie('triggerDuration'),
                   model_uri=NCAL.triggerDuration, domain=Trigger, range=Optional[Union[str, XsdDuration]])

slots.tzid = Slot(uri=NCAL.tzid, name="tzid", curie=NCAL.curie('tzid'),
                   model_uri=NCAL.tzid, domain=Timezone, range=Optional[str])

slots.tzname = Slot(uri=NCAL.tzname, name="tzname", curie=NCAL.curie('tzname'),
                   model_uri=NCAL.tzname, domain=TimezoneObservance, range=Optional[Union[str, list[str]]])

slots.tzoffsetfrom = Slot(uri=NCAL.tzoffsetfrom, name="tzoffsetfrom", curie=NCAL.curie('tzoffsetfrom'),
                   model_uri=NCAL.tzoffsetfrom, domain=TimezoneObservance, range=Optional[str])

slots.tzoffsetto = Slot(uri=NCAL.tzoffsetto, name="tzoffsetto", curie=NCAL.curie('tzoffsetto'),
                   model_uri=NCAL.tzoffsetto, domain=TimezoneObservance, range=Optional[str])

slots.tzurl = Slot(uri=NCAL.tzurl, name="tzurl", curie=NCAL.curie('tzurl'),
                   model_uri=NCAL.tzurl, domain=Timezone, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.uid = Slot(uri=NCAL.uid, name="uid", curie=NCAL.curie('uid'),
                   model_uri=NCAL.uid, domain=UnionOfEventFreebusyJournalTodo, range=Optional[str])

slots.until = Slot(uri=NCAL.until, name="until", curie=NCAL.curie('until'),
                   model_uri=NCAL.until, domain=RecurrenceRule, range=Optional[Union[Union[str, XSDDateTime], list[Union[str, XSDDateTime]]]])

slots.url = Slot(uri=NCAL.url, name="url", curie=NCAL.curie('url'),
                   model_uri=NCAL.url, domain=UnionOfEventFreebusyJournalTodo, range=Optional[Union[str, ResourceId]])

slots.version = Slot(uri=NCAL.version, name="version", curie=NCAL.curie('version'),
                   model_uri=NCAL.version, domain=Calendar, range=Optional[Union[str, list[str]]])

slots.wkst = Slot(uri=NCAL.wkst, name="wkst", curie=NCAL.curie('wkst'),
                   model_uri=NCAL.wkst, domain=RecurrenceRule, range=Optional[Union[str, WeekdayId]])

slots.id = Slot(uri=BASE.id, name="id", curie=BASE.curie('id'),
                   model_uri=NCAL.id, domain=None, range=URIRef)

