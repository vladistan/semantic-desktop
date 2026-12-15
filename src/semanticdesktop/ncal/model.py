# Copyright 2007, NEPOMUK Consortium
# Copyright 2007-2009, DFKI
# Copyright 2009-2010, Evgeny Egorochkin <phreedom.stdin@gmail.com>
# Copyright 2009, Leo Sauermann <leo.sauermann@dfki.de>
# Copyright 2009-2012, Sebastian Trueg <trueg@kde.org>
# Copyright 2010, Andrew Lake <jamboarder@yahoo.com>
# Licence: https://semanticdesktop.link/licence/

from __future__ import annotations

import re
import sys
from datetime import date as date_type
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


metamodel_version = "1.12.0"
version = "0.1.0"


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





class LinkMLMeta(RootModel[dict[str, Any]]):
    root: dict[str, Any] = {}
    model_config = ConfigDict(frozen=True)

    def __getattr__(self, key:str) -> Any:
        return getattr(self.root, key)

    def __getitem__(self, key:str) -> Any:
        return self.root[key]

    def __setitem__(self, key:str, value: Any) -> None:
        self.root[key] = value

    def __contains__(self, key:str) -> bool:
        return key in self.root


linkml_meta = LinkMLMeta({'annotations': {'source_file': {'tag': 'source_file',
                                     'value': 'sources/v011_ncal.trig.in'},
                     'upstream_package': {'tag': 'upstream_package',
                                          'value': 'shared-desktop-ontologies'},
                     'upstream_version': {'tag': 'upstream_version',
                                          'value': '0.11.0-1'}},
     'classes': {'AccessClassification': {'class_uri': 'ncal:AccessClassification',
                                          'description': 'Access classification of '
                                                         'a calendar component. '
                                                         'Introduced to express \n'
                                                         'the set of values for '
                                                         'the ncal:class property. '
                                                         'The user may use '
                                                         'instances\n'
                                                         'provided with this '
                                                         'ontology or create '
                                                         'his/her own with desired '
                                                         'semantics.\n'
                                                         'See the documentation of '
                                                         'ncal:class for details.',
                                          'exact_mappings': ['legacy_ncal:AccessClassification'],
                                          'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                          'is_a': 'Resource',
                                          'name': 'AccessClassification',
                                          'title': 'AccessClassification'},
                 'Alarm': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
                           'class_uri': 'ncal:Alarm',
                           'description': 'Provide a grouping of component '
                                          'properties that define an alarm.',
                           'exact_mappings': ['legacy_ncal:Alarm'],
                           'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                           'is_a': 'UnionOfAlarmEventFreebusyJournalTodo',
                           'mixins': ['UnionOfAlarmEventFreebusyTodo',
                                      'UnionOfAlarmEventJournalTodo',
                                      'UnionOfAlarmEventTodo'],
                           'name': 'Alarm',
                           'slots': ['action', 'repeat'],
                           'title': 'Alarm'},
                 'AlarmAction': {'class_uri': 'ncal:AlarmAction',
                                 'description': 'Action to be performed on alarm. '
                                                'This class has been introduced to '
                                                'express the limited set of values '
                                                'of the ncal:action property. '
                                                'Please refer to the documentation '
                                                'of ncal:action for details.',
                                 'exact_mappings': ['legacy_ncal:AlarmAction'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                 'is_a': 'Resource',
                                 'name': 'AlarmAction',
                                 'title': 'AlarmAction'},
                 'Attachment': {'broad_mappings': ['https://w3id.org/semanticdesktop/nfo#Attachment'],
                                'class_uri': 'ncal:Attachment',
                                'description': 'An object attached to a calendar '
                                               'entity. This class has been '
                                               'introduced to serve as a '
                                               'structured value of the '
                                               'ncal:attach property. See the '
                                               'documentation of ncal:attach for '
                                               'details.',
                                'exact_mappings': ['legacy_ncal:Attachment'],
                                'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                'is_a': 'Resource',
                                'name': 'Attachment',
                                'slots': ['attachmentContent',
                                          'attachmentUri',
                                          'encoding',
                                          'fmttype'],
                                'title': 'Attachment'},
                 'AttachmentEncoding': {'class_uri': 'ncal:AttachmentEncoding',
                                        'description': 'Attachment encoding. This '
                                                       'class has been introduced '
                                                       'to express the limited '
                                                       'vocabulary of values for '
                                                       'the ncal:encoding '
                                                       'property. See the '
                                                       'documentation of '
                                                       'ncal:encoding for details.',
                                        'exact_mappings': ['legacy_ncal:AttachmentEncoding'],
                                        'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                        'is_a': 'Resource',
                                        'name': 'AttachmentEncoding',
                                        'title': 'AttachmentEncoding'},
                 'Attendee': {'class_uri': 'ncal:Attendee',
                              'description': 'An attendee of an event. This class '
                                             'has been introduced to serve as the '
                                             'range for ncal:attendee property. '
                                             'See documentation of ncal:attendee '
                                             'for details.',
                              'exact_mappings': ['legacy_ncal:Attendee'],
                              'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                              'is_a': 'AttendeeOrOrganizer',
                              'name': 'Attendee',
                              'slots': ['cutype',
                                        'delegatedFrom',
                                        'delegatedTo',
                                        'member',
                                        'partstat',
                                        'role',
                                        'rsvp'],
                              'title': 'Attendee'},
                 'AttendeeOrOrganizer': {'class_uri': 'ncal:AttendeeOrOrganizer',
                                         'description': 'A common superclass for '
                                                        'ncal:Attendee and '
                                                        'ncal:Organizer.',
                                         'exact_mappings': ['legacy_ncal:AttendeeOrOrganizer'],
                                         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                         'is_a': 'Resource',
                                         'name': 'AttendeeOrOrganizer',
                                         'slots': ['dir',
                                                   'involvedContact',
                                                   'sentBy'],
                                         'title': 'AttendeeOrOrganizer'},
                 'AttendeeRole': {'class_uri': 'ncal:AttendeeRole',
                                  'description': 'A role the attendee is going to '
                                                 'play during an event. This class '
                                                 'has been introduced to express '
                                                 'the limited vocabulary for the '
                                                 'values of ncal:role property. '
                                                 'Please refer to the '
                                                 'documentation of ncal:role for '
                                                 'details.',
                                  'exact_mappings': ['legacy_ncal:AttendeeRole'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                  'is_a': 'Resource',
                                  'name': 'AttendeeRole',
                                  'title': 'AttendeeRole'},
                 'BydayRulePart': {'class_uri': 'ncal:BydayRulePart',
                                   'description': 'Expresses the compound value of '
                                                  'a byday part of a recurrence '
                                                  'rule. It stores the weekday and '
                                                  'the integer modifier. Inspired '
                                                  'by RFC 2445 sec. 4.3.10',
                                   'exact_mappings': ['legacy_ncal:BydayRulePart'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                   'is_a': 'Resource',
                                   'name': 'BydayRulePart',
                                   'slots': ['bydayModifier', 'bydayWeekday'],
                                   'title': 'BydayRulePart'},
                 'Calendar': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
                              'class_uri': 'ncal:Calendar',
                              'description': 'A calendar. Inspirations for this '
                                             'class can be traced to the VCALENDAR '
                                             'component defined in RFC 2445 sec. '
                                             '4.4, but it may just as well be used '
                                             'to represent any kind of Calendar.',
                              'exact_mappings': ['legacy_ncal:Calendar'],
                              'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                              'is_a': 'Resource',
                              'name': 'Calendar',
                              'slots': ['calscale',
                                        'component',
                                        'method',
                                        'prodid',
                                        'version'],
                              'title': 'Calendar'},
                 'CalendarDataObject': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#DataObject'],
                                        'class_uri': 'ncal:CalendarDataObject',
                                        'description': 'A DataObject found in a '
                                                       'calendar. It is usually '
                                                       'interpreted as one of the '
                                                       'calendar entity types '
                                                       '(e.g. Event, Journal, Todo '
                                                       'etc.)',
                                        'exact_mappings': ['legacy_ncal:CalendarDataObject'],
                                        'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                        'is_a': 'Resource',
                                        'name': 'CalendarDataObject',
                                        'title': 'CalendarDataObject'},
                 'CalendarScale': {'class_uri': 'ncal:CalendarScale',
                                   'description': 'A calendar scale. This class '
                                                  'has been introduced to provide '
                                                  'the limited vocabulary for the '
                                                  'ncal:calscale property.',
                                   'exact_mappings': ['legacy_ncal:CalendarScale'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                   'is_a': 'Resource',
                                   'name': 'CalendarScale',
                                   'title': 'CalendarScale'},
                 'CalendarUserType': {'class_uri': 'ncal:CalendarUserType',
                                      'description': 'A calendar user type. This '
                                                     'class has been introduced to '
                                                     'express the limited '
                                                     'vocabulary for the '
                                                     'ncal:cutype property. See '
                                                     'documentation of ncal:cutype '
                                                     'for details.',
                                      'exact_mappings': ['legacy_ncal:CalendarUserType'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                      'is_a': 'Resource',
                                      'name': 'CalendarUserType',
                                      'title': 'CalendarUserType'},
                 'Event': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
                           'class_uri': 'ncal:Event',
                           'description': 'Provide a grouping of component '
                                          'properties that describe an event.',
                           'exact_mappings': ['legacy_ncal:Event'],
                           'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                           'is_a': 'UnionOfAlarmEventFreebusyJournalTodo',
                           'mixins': ['UnionOfAlarmEventFreebusyTodo',
                                      'UnionOfAlarmEventJournalTodo',
                                      'UnionOfAlarmEventTodo',
                                      'UnionOfEventFreebusy',
                                      'UnionOfEventFreebusyJournalTodo',
                                      'UnionOfEventJournalTimezoneTodo',
                                      'UnionOfEventJournalTodo',
                                      'UnionOfEventTodo',
                                      'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
                                      'UnionOfTimezoneObservanceEventFreebusyTimezoneTodo',
                                      'UnionOfTimezoneObservanceEventJournalTimezoneTodo'],
                           'name': 'Event',
                           'slots': ['eventStatus', 'transp'],
                           'title': 'Event'},
                 'EventStatus': {'class_uri': 'ncal:EventStatus',
                                 'description': 'A status of an event. This class '
                                                'has been introduced to express\n'
                                                'the limited set of values for the '
                                                'ncal:status property. The user '
                                                'may\n'
                                                'use the instances provided with '
                                                'this ontology or create his/her '
                                                'own.\n'
                                                'See the documentation for '
                                                'ncal:eventStatus for details.',
                                 'exact_mappings': ['legacy_ncal:EventStatus'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                 'is_a': 'Resource',
                                 'name': 'EventStatus',
                                 'title': 'EventStatus'},
                 'Freebusy': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
                              'class_uri': 'ncal:Freebusy',
                              'description': 'Provide a grouping of component '
                                             'properties that describe either a '
                                             'request for free/busy time, describe '
                                             'a response to a request for '
                                             'free/busy time or describe a '
                                             'published set of busy time.',
                              'exact_mappings': ['legacy_ncal:Freebusy'],
                              'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                              'is_a': 'UnionOfAlarmEventFreebusyJournalTodo',
                              'mixins': ['UnionOfAlarmEventFreebusyTodo',
                                         'UnionOfEventFreebusy',
                                         'UnionOfEventFreebusyJournalTodo',
                                         'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
                                         'UnionOfTimezoneObservanceEventFreebusyTimezoneTodo'],
                              'name': 'Freebusy',
                              'slots': ['freebusy'],
                              'title': 'Freebusy'},
                 'FreebusyPeriod': {'class_uri': 'ncal:FreebusyPeriod',
                                    'description': 'An aggregate of a period and a '
                                                   'freebusy type. This class has '
                                                   'been introduced to serve as a '
                                                   'range of the ncal:freebusy '
                                                   'property. See documentation '
                                                   'for ncal:freebusy for details. '
                                                   'Note that the specification of '
                                                   'freebusy property states that '
                                                   'the period is to be expressed '
                                                   'using UTC time, so the '
                                                   'timezone properties should NOT '
                                                   'be used for instances of this '
                                                   'class.',
                                    'exact_mappings': ['legacy_ncal:FreebusyPeriod'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                    'is_a': 'NcalPeriod',
                                    'name': 'FreebusyPeriod',
                                    'slots': ['fbtype'],
                                    'title': 'FreebusyPeriod'},
                 'FreebusyType': {'class_uri': 'ncal:FreebusyType',
                                  'description': 'Type of a Freebusy indication. '
                                                 'This class has been introduced '
                                                 'to serve as a limited set of '
                                                 'values for the ncal:fbtype '
                                                 'property. See the documentation '
                                                 'of ncal:fbtype for details.',
                                  'exact_mappings': ['legacy_ncal:FreebusyType'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                  'is_a': 'Resource',
                                  'name': 'FreebusyType',
                                  'title': 'FreebusyType'},
                 'Journal': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
                             'class_uri': 'ncal:Journal',
                             'description': 'Provide a grouping of component '
                                            'properties that describe a journal '
                                            'entry.',
                             'exact_mappings': ['legacy_ncal:Journal'],
                             'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                             'is_a': 'UnionOfAlarmEventFreebusyJournalTodo',
                             'mixins': ['UnionOfAlarmEventJournalTodo',
                                        'UnionOfEventFreebusyJournalTodo',
                                        'UnionOfEventJournalTimezoneTodo',
                                        'UnionOfEventJournalTodo',
                                        'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
                                        'UnionOfTimezoneObservanceEventJournalTimezoneTodo'],
                             'name': 'Journal',
                             'slots': ['journalStatus'],
                             'title': 'Journal'},
                 'JournalStatus': {'class_uri': 'ncal:JournalStatus',
                                   'description': 'A status of a journal entry. '
                                                  'This class has been introduced '
                                                  'to express\n'
                                                  'the limited set of values for '
                                                  'the ncal:status property. The '
                                                  'user may\n'
                                                  'use the instances provided with '
                                                  'this ontology or create his/her '
                                                  'own.\n'
                                                  'See the documentation for '
                                                  'ncal:journalStatus for details.',
                                   'exact_mappings': ['legacy_ncal:JournalStatus'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                   'is_a': 'Resource',
                                   'name': 'JournalStatus',
                                   'title': 'JournalStatus'},
                 'NcalDateTime': {'class_uri': 'ncal:NcalDateTime',
                                  'description': 'The source gives no description.',
                                  'exact_mappings': ['legacy_ncal:NcalDateTime'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                  'is_a': 'NcalTimeEntity',
                                  'name': 'NcalDateTime',
                                  'slots': ['date', 'dateTime', 'ncalTimezone'],
                                  'title': 'NcalDateTime'},
                 'NcalPeriod': {'class_uri': 'ncal:NcalPeriod',
                                'description': 'A period of time. Inspired by the '
                                               'PERIOD datatype specified in RFC '
                                               '2445 sec. 4.3.9',
                                'exact_mappings': ['legacy_ncal:NcalPeriod'],
                                'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                'is_a': 'NcalTimeEntity',
                                'name': 'NcalPeriod',
                                'slots': ['periodBegin',
                                          'periodDuration',
                                          'periodEnd'],
                                'title': 'NcalPeriod'},
                 'NcalTimeEntity': {'class_uri': 'ncal:NcalTimeEntity',
                                    'description': 'A time entity. Conceived as a '
                                                   'common superclass for '
                                                   'NcalDateTime and NcalPeriod. '
                                                   'According to RFC 2445 both '
                                                   'DateTime and Period can be '
                                                   'interpreted in different '
                                                   'timezones. The first case is '
                                                   'explored in many properties. '
                                                   'The second case is '
                                                   'theoretically possible in '
                                                   'ncal:rdate property. Therefore '
                                                   'the timezone properties have '
                                                   'been defined at this level.',
                                    'exact_mappings': ['legacy_ncal:NcalTimeEntity'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                    'is_a': 'Resource',
                                    'name': 'NcalTimeEntity',
                                    'title': 'NcalTimeEntity'},
                 'Organizer': {'class_uri': 'ncal:Organizer',
                               'description': 'An organizer of an event. This '
                                              'class has been introduced to serve '
                                              'as a range of ncal:organizer '
                                              'property. See documentation of '
                                              'ncal:organizer for details.',
                               'exact_mappings': ['legacy_ncal:Organizer'],
                               'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                               'is_a': 'AttendeeOrOrganizer',
                               'name': 'Organizer',
                               'title': 'Organizer'},
                 'ParticipationStatus': {'class_uri': 'ncal:ParticipationStatus',
                                         'description': 'Participation Status. '
                                                        'This class has been '
                                                        'introduced to express the '
                                                        'limited vocabulary of '
                                                        'values for the '
                                                        'ncal:partstat property. '
                                                        'See the documentation of '
                                                        'ncal:partstat for '
                                                        'details.',
                                         'exact_mappings': ['legacy_ncal:ParticipationStatus'],
                                         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                         'is_a': 'Resource',
                                         'name': 'ParticipationStatus',
                                         'title': 'ParticipationStatus'},
                 'RecurrenceFrequency': {'class_uri': 'ncal:RecurrenceFrequency',
                                         'description': 'Frequency of a recurrence '
                                                        'rule. This class has been '
                                                        'introduced to express a '
                                                        'limited set of allowed '
                                                        'values for the ncal:freq '
                                                        'property. See the '
                                                        'documentation of '
                                                        'ncal:freq for details.',
                                         'exact_mappings': ['legacy_ncal:RecurrenceFrequency'],
                                         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                         'is_a': 'Resource',
                                         'name': 'RecurrenceFrequency',
                                         'title': 'RecurrenceFrequency'},
                 'RecurrenceIdentifier': {'class_uri': 'ncal:RecurrenceIdentifier',
                                          'description': 'Recurrence Identifier. '
                                                         'Introduced to provide a '
                                                         'structure for the value '
                                                         'of ncal:recurrenceId '
                                                         'property. See the '
                                                         'documentation of '
                                                         'ncal:recurrenceId for '
                                                         'details.',
                                          'exact_mappings': ['legacy_ncal:RecurrenceIdentifier'],
                                          'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                          'is_a': 'Resource',
                                          'name': 'RecurrenceIdentifier',
                                          'slots': ['range',
                                                    'recurrenceIdDateTime'],
                                          'title': 'RecurrenceIdentifier'},
                 'RecurrenceIdentifierRange': {'class_uri': 'ncal:RecurrenceIdentifierRange',
                                               'description': 'Recurrence '
                                                              'Identifier Range. '
                                                              'This class has been '
                                                              'created to provide '
                                                              'means to express '
                                                              'the limited set of '
                                                              'values for the '
                                                              'ncal:range '
                                                              'property. See '
                                                              'documentation for '
                                                              'ncal:range for '
                                                              'details.',
                                               'exact_mappings': ['legacy_ncal:RecurrenceIdentifierRange'],
                                               'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                               'is_a': 'Resource',
                                               'name': 'RecurrenceIdentifierRange',
                                               'title': 'RecurrenceIdentifierRange'},
                 'RecurrenceRule': {'class_uri': 'ncal:RecurrenceRule',
                                    'description': 'The source gives no '
                                                   'description.',
                                    'exact_mappings': ['legacy_ncal:RecurrenceRule'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                    'is_a': 'Resource',
                                    'name': 'RecurrenceRule',
                                    'slots': ['byday',
                                              'byhour',
                                              'byminute',
                                              'bymonth',
                                              'bymonthday',
                                              'bysecond',
                                              'bysetpos',
                                              'byweekno',
                                              'byyearday',
                                              'count',
                                              'freq',
                                              'interval',
                                              'until',
                                              'wkst'],
                                    'title': 'RecurrenceRule'},
                 'RequestStatus': {'class_uri': 'ncal:RequestStatus',
                                   'description': 'Request Status. A class that '
                                                  'was introduced to provide a '
                                                  'structure for the value of '
                                                  'ncal:requestStatus property. '
                                                  'See documentation for '
                                                  'ncal:requestStatus for details.',
                                   'exact_mappings': ['legacy_ncal:RequestStatus'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                   'is_a': 'Resource',
                                   'name': 'RequestStatus',
                                   'slots': ['requestStatusData',
                                             'returnStatus',
                                             'statusDescription'],
                                   'title': 'RequestStatus'},
                 'TimeTransparency': {'class_uri': 'ncal:TimeTransparency',
                                      'description': 'Time transparency. '
                                                     'Introduced to provide a way '
                                                     'to express\n'
                                                     'the limited vocabulary for '
                                                     'the values of ncal:transp '
                                                     'property.\n'
                                                     'See documentation of '
                                                     'ncal:transp for details.',
                                      'exact_mappings': ['legacy_ncal:TimeTransparency'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                      'is_a': 'Resource',
                                      'name': 'TimeTransparency',
                                      'title': 'TimeTransparency'},
                 'Timezone': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
                              'class_uri': 'ncal:Timezone',
                              'description': 'Provide a grouping of component '
                                             'properties that defines a time zone.',
                              'exact_mappings': ['legacy_ncal:Timezone'],
                              'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                              'is_a': 'UnionOfEventJournalTimezoneTodo',
                              'mixins': ['UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
                                         'UnionOfTimezoneObservanceEventFreebusyTimezoneTodo',
                                         'UnionOfTimezoneObservanceEventJournalTimezoneTodo'],
                              'name': 'Timezone',
                              'slots': ['daylight', 'standard', 'tzid', 'tzurl'],
                              'title': 'Timezone'},
                 'TimezoneObservance': {'class_uri': 'ncal:TimezoneObservance',
                                        'description': 'The source gives no '
                                                       'description.',
                                        'exact_mappings': ['legacy_ncal:TimezoneObservance'],
                                        'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                        'is_a': 'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
                                        'mixins': ['UnionOfTimezoneObservanceEventFreebusyTimezoneTodo',
                                                   'UnionOfTimezoneObservanceEventJournalTimezoneTodo'],
                                        'name': 'TimezoneObservance',
                                        'slots': ['tzname',
                                                  'tzoffsetfrom',
                                                  'tzoffsetto'],
                                        'title': 'TimezoneObservance'},
                 'Todo': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
                          'class_uri': 'ncal:Todo',
                          'description': 'Provide a grouping of calendar '
                                         'properties that describe a to-do.',
                          'exact_mappings': ['legacy_ncal:Todo'],
                          'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                          'is_a': 'UnionOfAlarmEventFreebusyJournalTodo',
                          'mixins': ['UnionOfAlarmEventFreebusyTodo',
                                     'UnionOfAlarmEventJournalTodo',
                                     'UnionOfAlarmEventTodo',
                                     'UnionOfEventFreebusyJournalTodo',
                                     'UnionOfEventJournalTimezoneTodo',
                                     'UnionOfEventJournalTodo',
                                     'UnionOfEventTodo',
                                     'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
                                     'UnionOfTimezoneObservanceEventFreebusyTimezoneTodo',
                                     'UnionOfTimezoneObservanceEventJournalTimezoneTodo'],
                          'name': 'Todo',
                          'slots': ['completed',
                                    'due',
                                    'percentComplete',
                                    'todoStatus'],
                          'title': 'Todo'},
                 'TodoStatus': {'class_uri': 'ncal:TodoStatus',
                                'description': 'A status of a calendar entity. '
                                               'This class has been introduced to '
                                               'express\n'
                                               'the limited set of values for the '
                                               'ncal:status property. The user '
                                               'may\n'
                                               'use the instances provided with '
                                               'this ontology or create his/her '
                                               'own.\n'
                                               'See the documentation for '
                                               'ncal:todoStatus for details.',
                                'exact_mappings': ['legacy_ncal:TodoStatus'],
                                'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                'is_a': 'Resource',
                                'name': 'TodoStatus',
                                'title': 'TodoStatus'},
                 'Trigger': {'class_uri': 'ncal:Trigger',
                             'description': 'An alarm trigger. This class has been '
                                            'created to serve as the range of '
                                            'ncal:trigger property. See the '
                                            'documentation for ncal:trigger for '
                                            'more details.',
                             'exact_mappings': ['legacy_ncal:Trigger'],
                             'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                             'is_a': 'Resource',
                             'name': 'Trigger',
                             'slots': ['related',
                                       'triggerDateTime',
                                       'triggerDuration'],
                             'title': 'Trigger'},
                 'TriggerRelation': {'class_uri': 'ncal:TriggerRelation',
                                     'description': 'The relation between the '
                                                    'trigger and its parent '
                                                    'calendar component. This '
                                                    'class has been introduced to '
                                                    'express the limited '
                                                    'vocabulary for the '
                                                    'ncal:related property. See '
                                                    'the documentation for '
                                                    'ncal:related for more '
                                                    'details.',
                                     'exact_mappings': ['legacy_ncal:TriggerRelation'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                     'is_a': 'Resource',
                                     'name': 'TriggerRelation',
                                     'title': 'TriggerRelation'},
                 'UnionOfAlarmEventFreebusyJournalTodo': {'class_uri': 'ncal:UnionOfAlarmEventFreebusyJournalTodo',
                                                          'description': 'The '
                                                                         'source '
                                                                         'gives no '
                                                                         'description.',
                                                          'exact_mappings': ['legacy_ncal:UnionOfAlarmEventFreebusyJournalTodo'],
                                                          'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                                          'is_a': 'UnionParentClass',
                                                          'name': 'UnionOfAlarmEventFreebusyJournalTodo',
                                                          'slots': ['attendee'],
                                                          'title': 'UnionOfAlarmEventFreebusyJournalTodo'},
                 'UnionOfAlarmEventFreebusyTodo': {'class_uri': 'ncal:UnionOfAlarmEventFreebusyTodo',
                                                   'description': 'The source '
                                                                  'gives no '
                                                                  'description.',
                                                   'exact_mappings': ['legacy_ncal:UnionOfAlarmEventFreebusyTodo'],
                                                   'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                                   'is_a': 'UnionParentClass',
                                                   'name': 'UnionOfAlarmEventFreebusyTodo',
                                                   'slots': ['duration'],
                                                   'title': 'UnionOfAlarmEventFreebusyTodo'},
                 'UnionOfAlarmEventJournalTodo': {'class_uri': 'ncal:UnionOfAlarmEventJournalTodo',
                                                  'description': 'The source gives '
                                                                 'no description.',
                                                  'exact_mappings': ['legacy_ncal:UnionOfAlarmEventJournalTodo'],
                                                  'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                                  'is_a': 'UnionParentClass',
                                                  'name': 'UnionOfAlarmEventJournalTodo',
                                                  'slots': ['attach',
                                                            'description',
                                                            'descriptionAltRep',
                                                            'summary',
                                                            'summaryAltRep'],
                                                  'title': 'UnionOfAlarmEventJournalTodo'},
                 'UnionOfAlarmEventTodo': {'class_uri': 'ncal:UnionOfAlarmEventTodo',
                                           'description': 'The source gives no '
                                                          'description.',
                                           'exact_mappings': ['legacy_ncal:UnionOfAlarmEventTodo'],
                                           'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                           'is_a': 'UnionParentClass',
                                           'name': 'UnionOfAlarmEventTodo',
                                           'slots': ['trigger'],
                                           'title': 'UnionOfAlarmEventTodo'},
                 'UnionOfEventFreebusy': {'class_uri': 'ncal:UnionOfEventFreebusy',
                                          'description': 'The source gives no '
                                                         'description.',
                                          'exact_mappings': ['legacy_ncal:UnionOfEventFreebusy'],
                                          'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                          'is_a': 'UnionParentClass',
                                          'name': 'UnionOfEventFreebusy',
                                          'slots': ['dtend'],
                                          'title': 'UnionOfEventFreebusy'},
                 'UnionOfEventFreebusyJournalTodo': {'class_uri': 'ncal:UnionOfEventFreebusyJournalTodo',
                                                     'description': 'The source '
                                                                    'gives no '
                                                                    'description.',
                                                     'exact_mappings': ['legacy_ncal:UnionOfEventFreebusyJournalTodo'],
                                                     'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                                     'is_a': 'UnionParentClass',
                                                     'name': 'UnionOfEventFreebusyJournalTodo',
                                                     'slots': ['contact',
                                                               'contactAltRep',
                                                               'dtstamp',
                                                               'organizer',
                                                               'requestStatus',
                                                               'uid',
                                                               'url'],
                                                     'title': 'UnionOfEventFreebusyJournalTodo'},
                 'UnionOfEventJournalTimezoneTodo': {'class_uri': 'ncal:UnionOfEventJournalTimezoneTodo',
                                                     'description': 'The source '
                                                                    'gives no '
                                                                    'description.',
                                                     'exact_mappings': ['legacy_ncal:UnionOfEventJournalTimezoneTodo'],
                                                     'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                                     'is_a': 'UnionParentClass',
                                                     'name': 'UnionOfEventJournalTimezoneTodo',
                                                     'slots': ['exdate',
                                                               'lastModified',
                                                               'recurrenceId'],
                                                     'title': 'UnionOfEventJournalTimezoneTodo'},
                 'UnionOfEventJournalTodo': {'class_uri': 'ncal:UnionOfEventJournalTodo',
                                             'description': 'The source gives no '
                                                            'description.',
                                             'exact_mappings': ['legacy_ncal:UnionOfEventJournalTodo'],
                                             'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                             'is_a': 'UnionParentClass',
                                             'name': 'UnionOfEventJournalTodo',
                                             'slots': ['categories',
                                                       'class',
                                                       'created',
                                                       'exrule',
                                                       'ncalRelation',
                                                       'relatedToChild',
                                                       'relatedToParent',
                                                       'relatedToSibling',
                                                       'sequence'],
                                             'title': 'UnionOfEventJournalTodo'},
                 'UnionOfEventTodo': {'class_uri': 'ncal:UnionOfEventTodo',
                                      'description': 'The source gives no '
                                                     'description.',
                                      'exact_mappings': ['legacy_ncal:UnionOfEventTodo'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                      'is_a': 'UnionParentClass',
                                      'name': 'UnionOfEventTodo',
                                      'slots': ['geo',
                                                'hasAlarm',
                                                'location',
                                                'locationAltRep',
                                                'priority',
                                                'resources',
                                                'resourcesAltRep'],
                                      'title': 'UnionOfEventTodo'},
                 'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo': {'class_uri': 'ncal:UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
                                                                               'description': 'The '
                                                                                              'source '
                                                                                              'gives '
                                                                                              'no '
                                                                                              'description.',
                                                                               'exact_mappings': ['legacy_ncal:UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo'],
                                                                               'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                                                               'is_a': 'UnionParentClass',
                                                                               'name': 'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
                                                                               'slots': ['comment',
                                                                                         'commentAltRep'],
                                                                               'title': 'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo'},
                 'UnionOfTimezoneObservanceEventFreebusyTimezoneTodo': {'class_uri': 'ncal:UnionOfTimezoneObservanceEventFreebusyTimezoneTodo',
                                                                        'description': 'The '
                                                                                       'source '
                                                                                       'gives '
                                                                                       'no '
                                                                                       'description.',
                                                                        'exact_mappings': ['legacy_ncal:UnionOfTimezoneObservanceEventFreebusyTimezoneTodo'],
                                                                        'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                                                        'is_a': 'UnionParentClass',
                                                                        'name': 'UnionOfTimezoneObservanceEventFreebusyTimezoneTodo',
                                                                        'slots': ['dtstart'],
                                                                        'title': 'UnionOfTimezoneObservanceEventFreebusyTimezoneTodo'},
                 'UnionOfTimezoneObservanceEventJournalTimezoneTodo': {'class_uri': 'ncal:UnionOfTimezoneObservanceEventJournalTimezoneTodo',
                                                                       'description': 'The '
                                                                                      'source '
                                                                                      'gives '
                                                                                      'no '
                                                                                      'description.',
                                                                       'exact_mappings': ['legacy_ncal:UnionOfTimezoneObservanceEventJournalTimezoneTodo'],
                                                                       'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                                                       'is_a': 'UnionParentClass',
                                                                       'name': 'UnionOfTimezoneObservanceEventJournalTimezoneTodo',
                                                                       'slots': ['rdate',
                                                                                 'rrule'],
                                                                       'title': 'UnionOfTimezoneObservanceEventJournalTimezoneTodo'},
                 'UnionParentClass': {'class_uri': 'ncal:UnionParentClass',
                                      'description': 'The source gives no '
                                                     'description.',
                                      'exact_mappings': ['legacy_ncal:UnionParentClass'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                      'is_a': 'Resource',
                                      'name': 'UnionParentClass',
                                      'title': 'UnionParentClass'},
                 'Weekday': {'class_uri': 'ncal:Weekday',
                             'description': 'Day of the week. This class has been '
                                            'created to provide the limited '
                                            'vocabulary for ncal:byday property. '
                                            'See the documentation for ncal:byday '
                                            'for details.',
                             'exact_mappings': ['legacy_ncal:Weekday'],
                             'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                             'is_a': 'Resource',
                             'name': 'Weekday',
                             'title': 'Weekday'}},
     'default_prefix': 'ncal',
     'default_range': 'string',
     'description': 'The NCAL vocabulary, adapted from its upstream source.',
     'enums': {'AccessClassificationEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                             'value': 'https://w3id.org/semanticdesktop/ncal#AccessClassification'}},
                                            'description': 'Individuals of the '
                                                           'class '
                                                           'AccessClassification.',
                                            'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                            'name': 'AccessClassificationEnum',
                                            'permissible_values': {'confidentialClassification': {'description': 'The '
                                                                                                                 'source '
                                                                                                                 'gives '
                                                                                                                 'no '
                                                                                                                 'description.',
                                                                                                  'exact_mappings': ['legacy_ncal:confidentialClassification'],
                                                                                                  'meaning': 'ncal:confidentialClassification',
                                                                                                  'text': 'confidentialClassification',
                                                                                                  'title': 'confidentialClassification'},
                                                                   'privateClassification': {'description': 'The '
                                                                                                            'source '
                                                                                                            'gives '
                                                                                                            'no '
                                                                                                            'description.',
                                                                                             'exact_mappings': ['legacy_ncal:privateClassification'],
                                                                                             'meaning': 'ncal:privateClassification',
                                                                                             'text': 'privateClassification',
                                                                                             'title': 'privateClassification'},
                                                                   'publicClassification': {'description': 'The '
                                                                                                           'source '
                                                                                                           'gives '
                                                                                                           'no '
                                                                                                           'description.',
                                                                                            'exact_mappings': ['legacy_ncal:publicClassification'],
                                                                                            'meaning': 'ncal:publicClassification',
                                                                                            'text': 'publicClassification',
                                                                                            'title': 'publicClassification'}}},
               'AlarmActionEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                    'value': 'https://w3id.org/semanticdesktop/ncal#AlarmAction'}},
                                   'description': 'Individuals of the class '
                                                  'AlarmAction.',
                                   'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                   'name': 'AlarmActionEnum',
                                   'permissible_values': {'audioAction': {'description': 'The '
                                                                                         'source '
                                                                                         'gives '
                                                                                         'no '
                                                                                         'description.',
                                                                          'exact_mappings': ['legacy_ncal:audioAction'],
                                                                          'meaning': 'ncal:audioAction',
                                                                          'text': 'audioAction',
                                                                          'title': 'audioAction'},
                                                          'displayAction': {'description': 'The '
                                                                                           'source '
                                                                                           'gives '
                                                                                           'no '
                                                                                           'description.',
                                                                            'exact_mappings': ['legacy_ncal:displayAction'],
                                                                            'meaning': 'ncal:displayAction',
                                                                            'text': 'displayAction',
                                                                            'title': 'displayAction'},
                                                          'emailAction': {'description': 'The '
                                                                                         'source '
                                                                                         'gives '
                                                                                         'no '
                                                                                         'description.',
                                                                          'exact_mappings': ['legacy_ncal:emailAction'],
                                                                          'meaning': 'ncal:emailAction',
                                                                          'text': 'emailAction',
                                                                          'title': 'emailAction'},
                                                          'procedureAction': {'description': 'The '
                                                                                             'source '
                                                                                             'gives '
                                                                                             'no '
                                                                                             'description.',
                                                                              'exact_mappings': ['legacy_ncal:procedureAction'],
                                                                              'meaning': 'ncal:procedureAction',
                                                                              'text': 'procedureAction',
                                                                              'title': 'procedureAction'}}},
               'AttachmentEncodingEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                           'value': 'https://w3id.org/semanticdesktop/ncal#AttachmentEncoding'}},
                                          'description': 'Individuals of the class '
                                                         'AttachmentEncoding.',
                                          'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                          'name': 'AttachmentEncodingEnum',
                                          'permissible_values': {'_8bitEncoding': {'description': 'The '
                                                                                                  'source '
                                                                                                  'gives '
                                                                                                  'no '
                                                                                                  'description.',
                                                                                   'exact_mappings': ['legacy_ncal:_8bitEncoding'],
                                                                                   'meaning': 'ncal:_8bitEncoding',
                                                                                   'text': '_8bitEncoding',
                                                                                   'title': '_8bitEncoding'},
                                                                 'base64Encoding': {'description': 'The '
                                                                                                   'source '
                                                                                                   'gives '
                                                                                                   'no '
                                                                                                   'description.',
                                                                                    'exact_mappings': ['legacy_ncal:base64Encoding'],
                                                                                    'meaning': 'ncal:base64Encoding',
                                                                                    'text': 'base64Encoding',
                                                                                    'title': 'base64Encoding'}}},
               'AttendeeRoleEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                     'value': 'https://w3id.org/semanticdesktop/ncal#AttendeeRole'}},
                                    'description': 'Individuals of the class '
                                                   'AttendeeRole.',
                                    'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                    'name': 'AttendeeRoleEnum',
                                    'permissible_values': {'chairRole': {'description': 'The '
                                                                                        'source '
                                                                                        'gives '
                                                                                        'no '
                                                                                        'description.',
                                                                         'exact_mappings': ['legacy_ncal:chairRole'],
                                                                         'meaning': 'ncal:chairRole',
                                                                         'text': 'chairRole',
                                                                         'title': 'chairRole'},
                                                           'nonParticipantRole': {'description': 'The '
                                                                                                 'source '
                                                                                                 'gives '
                                                                                                 'no '
                                                                                                 'description.',
                                                                                  'exact_mappings': ['legacy_ncal:nonParticipantRole'],
                                                                                  'meaning': 'ncal:nonParticipantRole',
                                                                                  'text': 'nonParticipantRole',
                                                                                  'title': 'nonParticipantRole'},
                                                           'optParticipantRole': {'description': 'The '
                                                                                                 'source '
                                                                                                 'gives '
                                                                                                 'no '
                                                                                                 'description.',
                                                                                  'exact_mappings': ['legacy_ncal:optParticipantRole'],
                                                                                  'meaning': 'ncal:optParticipantRole',
                                                                                  'text': 'optParticipantRole',
                                                                                  'title': 'optParticipantRole'},
                                                           'reqParticipantRole': {'description': 'The '
                                                                                                 'source '
                                                                                                 'gives '
                                                                                                 'no '
                                                                                                 'description.',
                                                                                  'exact_mappings': ['legacy_ncal:reqParticipantRole'],
                                                                                  'meaning': 'ncal:reqParticipantRole',
                                                                                  'text': 'reqParticipantRole',
                                                                                  'title': 'reqParticipantRole'}}},
               'CalendarScaleEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                      'value': 'https://w3id.org/semanticdesktop/ncal#CalendarScale'}},
                                     'description': 'Individuals of the class '
                                                    'CalendarScale.',
                                     'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                     'name': 'CalendarScaleEnum',
                                     'permissible_values': {'gregorianCalendarScale': {'description': 'The '
                                                                                                      'source '
                                                                                                      'gives '
                                                                                                      'no '
                                                                                                      'description.',
                                                                                       'exact_mappings': ['legacy_ncal:gregorianCalendarScale'],
                                                                                       'meaning': 'ncal:gregorianCalendarScale',
                                                                                       'text': 'gregorianCalendarScale',
                                                                                       'title': 'gregorianCalendarScale'}}},
               'CalendarUserTypeEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                         'value': 'https://w3id.org/semanticdesktop/ncal#CalendarUserType'}},
                                        'description': 'Individuals of the class '
                                                       'CalendarUserType.',
                                        'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                        'name': 'CalendarUserTypeEnum',
                                        'permissible_values': {'groupUserType': {'description': 'The '
                                                                                                'source '
                                                                                                'gives '
                                                                                                'no '
                                                                                                'description.',
                                                                                 'exact_mappings': ['legacy_ncal:groupUserType'],
                                                                                 'meaning': 'ncal:groupUserType',
                                                                                 'text': 'groupUserType',
                                                                                 'title': 'groupUserType'},
                                                               'individualUserType': {'description': 'The '
                                                                                                     'source '
                                                                                                     'gives '
                                                                                                     'no '
                                                                                                     'description.',
                                                                                      'exact_mappings': ['legacy_ncal:individualUserType'],
                                                                                      'meaning': 'ncal:individualUserType',
                                                                                      'text': 'individualUserType',
                                                                                      'title': 'individualUserType'},
                                                               'resourceUserType': {'description': 'The '
                                                                                                   'source '
                                                                                                   'gives '
                                                                                                   'no '
                                                                                                   'description.',
                                                                                    'exact_mappings': ['legacy_ncal:resourceUserType'],
                                                                                    'meaning': 'ncal:resourceUserType',
                                                                                    'text': 'resourceUserType',
                                                                                    'title': 'resourceUserType'},
                                                               'roomUserType': {'description': 'The '
                                                                                               'source '
                                                                                               'gives '
                                                                                               'no '
                                                                                               'description.',
                                                                                'exact_mappings': ['legacy_ncal:roomUserType'],
                                                                                'meaning': 'ncal:roomUserType',
                                                                                'text': 'roomUserType',
                                                                                'title': 'roomUserType'},
                                                               'unknownUserType': {'description': 'The '
                                                                                                  'source '
                                                                                                  'gives '
                                                                                                  'no '
                                                                                                  'description.',
                                                                                   'exact_mappings': ['legacy_ncal:unknownUserType'],
                                                                                   'meaning': 'ncal:unknownUserType',
                                                                                   'text': 'unknownUserType',
                                                                                   'title': 'unknownUserType'}}},
               'EventStatusEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                    'value': 'https://w3id.org/semanticdesktop/ncal#EventStatus'}},
                                   'description': 'Individuals of the class '
                                                  'EventStatus.',
                                   'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                   'name': 'EventStatusEnum',
                                   'permissible_values': {'cancelledEventStatus': {'description': 'The '
                                                                                                  'source '
                                                                                                  'gives '
                                                                                                  'no '
                                                                                                  'description.',
                                                                                   'exact_mappings': ['legacy_ncal:cancelledEventStatus'],
                                                                                   'meaning': 'ncal:cancelledEventStatus',
                                                                                   'text': 'cancelledEventStatus',
                                                                                   'title': 'cancelledEventStatus'},
                                                          'confirmedStatus': {'description': 'The '
                                                                                             'source '
                                                                                             'gives '
                                                                                             'no '
                                                                                             'description.',
                                                                              'exact_mappings': ['legacy_ncal:confirmedStatus'],
                                                                              'meaning': 'ncal:confirmedStatus',
                                                                              'text': 'confirmedStatus',
                                                                              'title': 'confirmedStatus'},
                                                          'tentativeStatus': {'description': 'The '
                                                                                             'source '
                                                                                             'gives '
                                                                                             'no '
                                                                                             'description.',
                                                                              'exact_mappings': ['legacy_ncal:tentativeStatus'],
                                                                              'meaning': 'ncal:tentativeStatus',
                                                                              'text': 'tentativeStatus',
                                                                              'title': 'tentativeStatus'}}},
               'FreebusyTypeEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                     'value': 'https://w3id.org/semanticdesktop/ncal#FreebusyType'}},
                                    'description': 'Individuals of the class '
                                                   'FreebusyType.',
                                    'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                    'name': 'FreebusyTypeEnum',
                                    'permissible_values': {'busyFreebusyType': {'description': 'The '
                                                                                               'source '
                                                                                               'gives '
                                                                                               'no '
                                                                                               'description.',
                                                                                'exact_mappings': ['legacy_ncal:busyFreebusyType'],
                                                                                'meaning': 'ncal:busyFreebusyType',
                                                                                'text': 'busyFreebusyType',
                                                                                'title': 'busyFreebusyType'},
                                                           'busyTentativeFreebusyType': {'description': 'The '
                                                                                                        'source '
                                                                                                        'gives '
                                                                                                        'no '
                                                                                                        'description.',
                                                                                         'exact_mappings': ['legacy_ncal:busyTentativeFreebusyType'],
                                                                                         'meaning': 'ncal:busyTentativeFreebusyType',
                                                                                         'text': 'busyTentativeFreebusyType',
                                                                                         'title': 'busyTentativeFreebusyType'},
                                                           'busyUnavailableFreebusyType': {'description': 'The '
                                                                                                          'source '
                                                                                                          'gives '
                                                                                                          'no '
                                                                                                          'description.',
                                                                                           'exact_mappings': ['legacy_ncal:busyUnavailableFreebusyType'],
                                                                                           'meaning': 'ncal:busyUnavailableFreebusyType',
                                                                                           'text': 'busyUnavailableFreebusyType',
                                                                                           'title': 'busyUnavailableFreebusyType'},
                                                           'freeFreebusyType': {'description': 'The '
                                                                                               'source '
                                                                                               'gives '
                                                                                               'no '
                                                                                               'description.',
                                                                                'exact_mappings': ['legacy_ncal:freeFreebusyType'],
                                                                                'meaning': 'ncal:freeFreebusyType',
                                                                                'text': 'freeFreebusyType',
                                                                                'title': 'freeFreebusyType'}}},
               'JournalStatusEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                      'value': 'https://w3id.org/semanticdesktop/ncal#JournalStatus'}},
                                     'description': 'Individuals of the class '
                                                    'JournalStatus.',
                                     'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                     'name': 'JournalStatusEnum',
                                     'permissible_values': {'cancelledJournalStatus': {'description': 'The '
                                                                                                      'source '
                                                                                                      'gives '
                                                                                                      'no '
                                                                                                      'description.',
                                                                                       'exact_mappings': ['legacy_ncal:cancelledJournalStatus'],
                                                                                       'meaning': 'ncal:cancelledJournalStatus',
                                                                                       'text': 'cancelledJournalStatus',
                                                                                       'title': 'cancelledJournalStatus'},
                                                            'draftStatus': {'description': 'The '
                                                                                           'source '
                                                                                           'gives '
                                                                                           'no '
                                                                                           'description.',
                                                                            'exact_mappings': ['legacy_ncal:draftStatus'],
                                                                            'meaning': 'ncal:draftStatus',
                                                                            'text': 'draftStatus',
                                                                            'title': 'draftStatus'},
                                                            'finalStatus': {'description': 'The '
                                                                                           'source '
                                                                                           'gives '
                                                                                           'no '
                                                                                           'description.',
                                                                            'exact_mappings': ['legacy_ncal:finalStatus'],
                                                                            'meaning': 'ncal:finalStatus',
                                                                            'text': 'finalStatus',
                                                                            'title': 'finalStatus'}}},
               'ParticipationStatusEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                            'value': 'https://w3id.org/semanticdesktop/ncal#ParticipationStatus'}},
                                           'description': 'Individuals of the '
                                                          'class '
                                                          'ParticipationStatus.',
                                           'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                           'name': 'ParticipationStatusEnum',
                                           'permissible_values': {'acceptedParticipationStatus': {'description': 'The '
                                                                                                                 'source '
                                                                                                                 'gives '
                                                                                                                 'no '
                                                                                                                 'description.',
                                                                                                  'exact_mappings': ['legacy_ncal:acceptedParticipationStatus'],
                                                                                                  'meaning': 'ncal:acceptedParticipationStatus',
                                                                                                  'text': 'acceptedParticipationStatus',
                                                                                                  'title': 'acceptedParticipationStatus'},
                                                                  'completedParticipationStatus': {'description': 'The '
                                                                                                                  'source '
                                                                                                                  'gives '
                                                                                                                  'no '
                                                                                                                  'description.',
                                                                                                   'exact_mappings': ['legacy_ncal:completedParticipationStatus'],
                                                                                                   'meaning': 'ncal:completedParticipationStatus',
                                                                                                   'text': 'completedParticipationStatus',
                                                                                                   'title': 'completedParticipationStatus'},
                                                                  'declinedParticipationStatus': {'description': 'The '
                                                                                                                 'source '
                                                                                                                 'gives '
                                                                                                                 'no '
                                                                                                                 'description.',
                                                                                                  'exact_mappings': ['legacy_ncal:declinedParticipationStatus'],
                                                                                                  'meaning': 'ncal:declinedParticipationStatus',
                                                                                                  'text': 'declinedParticipationStatus',
                                                                                                  'title': 'declinedParticipationStatus'},
                                                                  'delegatedParticipationStatus': {'description': 'The '
                                                                                                                  'source '
                                                                                                                  'gives '
                                                                                                                  'no '
                                                                                                                  'description.',
                                                                                                   'exact_mappings': ['legacy_ncal:delegatedParticipationStatus'],
                                                                                                   'meaning': 'ncal:delegatedParticipationStatus',
                                                                                                   'text': 'delegatedParticipationStatus',
                                                                                                   'title': 'delegatedParticipationStatus'},
                                                                  'inProcessParticipationStatus': {'description': 'The '
                                                                                                                  'source '
                                                                                                                  'gives '
                                                                                                                  'no '
                                                                                                                  'description.',
                                                                                                   'exact_mappings': ['legacy_ncal:inProcessParticipationStatus'],
                                                                                                   'meaning': 'ncal:inProcessParticipationStatus',
                                                                                                   'text': 'inProcessParticipationStatus',
                                                                                                   'title': 'inProcessParticipationStatus'},
                                                                  'needsActionParticipationStatus': {'description': 'The '
                                                                                                                    'source '
                                                                                                                    'gives '
                                                                                                                    'no '
                                                                                                                    'description.',
                                                                                                     'exact_mappings': ['legacy_ncal:needsActionParticipationStatus'],
                                                                                                     'meaning': 'ncal:needsActionParticipationStatus',
                                                                                                     'text': 'needsActionParticipationStatus',
                                                                                                     'title': 'needsActionParticipationStatus'},
                                                                  'tentativeParticipationStatus': {'description': 'The '
                                                                                                                  'source '
                                                                                                                  'gives '
                                                                                                                  'no '
                                                                                                                  'description.',
                                                                                                   'exact_mappings': ['legacy_ncal:tentativeParticipationStatus'],
                                                                                                   'meaning': 'ncal:tentativeParticipationStatus',
                                                                                                   'text': 'tentativeParticipationStatus',
                                                                                                   'title': 'tentativeParticipationStatus'}}},
               'RecurrenceFrequencyEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                            'value': 'https://w3id.org/semanticdesktop/ncal#RecurrenceFrequency'}},
                                           'description': 'Individuals of the '
                                                          'class '
                                                          'RecurrenceFrequency.',
                                           'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                           'name': 'RecurrenceFrequencyEnum',
                                           'permissible_values': {'daily': {'description': 'The '
                                                                                           'source '
                                                                                           'gives '
                                                                                           'no '
                                                                                           'description.',
                                                                            'exact_mappings': ['legacy_ncal:daily'],
                                                                            'meaning': 'ncal:daily',
                                                                            'text': 'daily',
                                                                            'title': 'daily'},
                                                                  'hourly': {'description': 'The '
                                                                                            'source '
                                                                                            'gives '
                                                                                            'no '
                                                                                            'description.',
                                                                             'exact_mappings': ['legacy_ncal:hourly'],
                                                                             'meaning': 'ncal:hourly',
                                                                             'text': 'hourly',
                                                                             'title': 'hourly'},
                                                                  'minutely': {'description': 'The '
                                                                                              'source '
                                                                                              'gives '
                                                                                              'no '
                                                                                              'description.',
                                                                               'exact_mappings': ['legacy_ncal:minutely'],
                                                                               'meaning': 'ncal:minutely',
                                                                               'text': 'minutely',
                                                                               'title': 'minutely'},
                                                                  'monthly': {'description': 'The '
                                                                                             'source '
                                                                                             'gives '
                                                                                             'no '
                                                                                             'description.',
                                                                              'exact_mappings': ['legacy_ncal:monthly'],
                                                                              'meaning': 'ncal:monthly',
                                                                              'text': 'monthly',
                                                                              'title': 'monthly'},
                                                                  'secondly': {'description': 'The '
                                                                                              'source '
                                                                                              'gives '
                                                                                              'no '
                                                                                              'description.',
                                                                               'exact_mappings': ['legacy_ncal:secondly'],
                                                                               'meaning': 'ncal:secondly',
                                                                               'text': 'secondly',
                                                                               'title': 'secondly'},
                                                                  'weekly': {'description': 'The '
                                                                                            'source '
                                                                                            'gives '
                                                                                            'no '
                                                                                            'description.',
                                                                             'exact_mappings': ['legacy_ncal:weekly'],
                                                                             'meaning': 'ncal:weekly',
                                                                             'text': 'weekly',
                                                                             'title': 'weekly'},
                                                                  'yearly': {'description': 'The '
                                                                                            'source '
                                                                                            'gives '
                                                                                            'no '
                                                                                            'description.',
                                                                             'exact_mappings': ['legacy_ncal:yearly'],
                                                                             'meaning': 'ncal:yearly',
                                                                             'text': 'yearly',
                                                                             'title': 'yearly'}}},
               'RecurrenceIdentifierRangeEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                                  'value': 'https://w3id.org/semanticdesktop/ncal#RecurrenceIdentifierRange'}},
                                                 'description': 'Individuals of '
                                                                'the class '
                                                                'RecurrenceIdentifierRange.',
                                                 'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                                 'name': 'RecurrenceIdentifierRangeEnum',
                                                 'permissible_values': {'thisAndFutureRange': {'description': 'The '
                                                                                                              'source '
                                                                                                              'gives '
                                                                                                              'no '
                                                                                                              'description.',
                                                                                               'exact_mappings': ['legacy_ncal:thisAndFutureRange'],
                                                                                               'meaning': 'ncal:thisAndFutureRange',
                                                                                               'text': 'thisAndFutureRange',
                                                                                               'title': 'thisAndFutureRange'},
                                                                        'thisAndPriorRange': {'description': 'The '
                                                                                                             'source '
                                                                                                             'gives '
                                                                                                             'no '
                                                                                                             'description.',
                                                                                              'exact_mappings': ['legacy_ncal:thisAndPriorRange'],
                                                                                              'meaning': 'ncal:thisAndPriorRange',
                                                                                              'text': 'thisAndPriorRange',
                                                                                              'title': 'thisAndPriorRange'}}},
               'TimeTransparencyEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                         'value': 'https://w3id.org/semanticdesktop/ncal#TimeTransparency'}},
                                        'description': 'Individuals of the class '
                                                       'TimeTransparency.',
                                        'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                        'name': 'TimeTransparencyEnum',
                                        'permissible_values': {'opaqueTransparency': {'description': 'The '
                                                                                                     'source '
                                                                                                     'gives '
                                                                                                     'no '
                                                                                                     'description.',
                                                                                      'exact_mappings': ['legacy_ncal:opaqueTransparency'],
                                                                                      'meaning': 'ncal:opaqueTransparency',
                                                                                      'text': 'opaqueTransparency',
                                                                                      'title': 'opaqueTransparency'},
                                                               'transparentTransparency': {'description': 'The '
                                                                                                          'source '
                                                                                                          'gives '
                                                                                                          'no '
                                                                                                          'description.',
                                                                                           'exact_mappings': ['legacy_ncal:transparentTransparency'],
                                                                                           'meaning': 'ncal:transparentTransparency',
                                                                                           'text': 'transparentTransparency',
                                                                                           'title': 'transparentTransparency'}}},
               'TodoStatusEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                   'value': 'https://w3id.org/semanticdesktop/ncal#TodoStatus'}},
                                  'description': 'Individuals of the class '
                                                 'TodoStatus.',
                                  'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                  'name': 'TodoStatusEnum',
                                  'permissible_values': {'cancelledTodoStatus': {'description': 'The '
                                                                                                'source '
                                                                                                'gives '
                                                                                                'no '
                                                                                                'description.',
                                                                                 'exact_mappings': ['legacy_ncal:cancelledTodoStatus'],
                                                                                 'meaning': 'ncal:cancelledTodoStatus',
                                                                                 'text': 'cancelledTodoStatus',
                                                                                 'title': 'cancelledTodoStatus'},
                                                         'completedStatus': {'description': 'The '
                                                                                            'source '
                                                                                            'gives '
                                                                                            'no '
                                                                                            'description.',
                                                                             'exact_mappings': ['legacy_ncal:completedStatus'],
                                                                             'meaning': 'ncal:completedStatus',
                                                                             'text': 'completedStatus',
                                                                             'title': 'completedStatus'},
                                                         'inProcessStatus': {'description': 'The '
                                                                                            'source '
                                                                                            'gives '
                                                                                            'no '
                                                                                            'description.',
                                                                             'exact_mappings': ['legacy_ncal:inProcessStatus'],
                                                                             'meaning': 'ncal:inProcessStatus',
                                                                             'text': 'inProcessStatus',
                                                                             'title': 'inProcessStatus'},
                                                         'needsActionStatus': {'description': 'The '
                                                                                              'source '
                                                                                              'gives '
                                                                                              'no '
                                                                                              'description.',
                                                                               'exact_mappings': ['legacy_ncal:needsActionStatus'],
                                                                               'meaning': 'ncal:needsActionStatus',
                                                                               'text': 'needsActionStatus',
                                                                               'title': 'needsActionStatus'}}},
               'TriggerRelationEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                        'value': 'https://w3id.org/semanticdesktop/ncal#TriggerRelation'}},
                                       'description': 'Individuals of the class '
                                                      'TriggerRelation.',
                                       'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                       'name': 'TriggerRelationEnum',
                                       'permissible_values': {'endTriggerRelation': {'description': 'The '
                                                                                                    'source '
                                                                                                    'gives '
                                                                                                    'no '
                                                                                                    'description.',
                                                                                     'exact_mappings': ['legacy_ncal:endTriggerRelation'],
                                                                                     'meaning': 'ncal:endTriggerRelation',
                                                                                     'text': 'endTriggerRelation',
                                                                                     'title': 'endTriggerRelation'},
                                                              'startTriggerRelation': {'description': 'The '
                                                                                                      'source '
                                                                                                      'gives '
                                                                                                      'no '
                                                                                                      'description.',
                                                                                       'exact_mappings': ['legacy_ncal:startTriggerRelation'],
                                                                                       'meaning': 'ncal:startTriggerRelation',
                                                                                       'text': 'startTriggerRelation',
                                                                                       'title': 'startTriggerRelation'}}},
               'WeekdayEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                'value': 'https://w3id.org/semanticdesktop/ncal#Weekday'}},
                               'description': 'Individuals of the class Weekday.',
                               'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                               'name': 'WeekdayEnum',
                               'permissible_values': {'friday': {'description': 'The '
                                                                                'source '
                                                                                'gives '
                                                                                'no '
                                                                                'description.',
                                                                 'exact_mappings': ['legacy_ncal:friday'],
                                                                 'meaning': 'ncal:friday',
                                                                 'text': 'friday',
                                                                 'title': 'friday'},
                                                      'monday': {'description': 'The '
                                                                                'source '
                                                                                'gives '
                                                                                'no '
                                                                                'description.',
                                                                 'exact_mappings': ['legacy_ncal:monday'],
                                                                 'meaning': 'ncal:monday',
                                                                 'text': 'monday',
                                                                 'title': 'monday'},
                                                      'saturday': {'description': 'The '
                                                                                  'source '
                                                                                  'gives '
                                                                                  'no '
                                                                                  'description.',
                                                                   'exact_mappings': ['legacy_ncal:saturday'],
                                                                   'meaning': 'ncal:saturday',
                                                                   'text': 'saturday',
                                                                   'title': 'saturday'},
                                                      'sunday': {'description': 'The '
                                                                                'source '
                                                                                'gives '
                                                                                'no '
                                                                                'description.',
                                                                 'exact_mappings': ['legacy_ncal:sunday'],
                                                                 'meaning': 'ncal:sunday',
                                                                 'text': 'sunday',
                                                                 'title': 'sunday'},
                                                      'thursday': {'description': 'The '
                                                                                  'source '
                                                                                  'gives '
                                                                                  'no '
                                                                                  'description.',
                                                                   'exact_mappings': ['legacy_ncal:thursday'],
                                                                   'meaning': 'ncal:thursday',
                                                                   'text': 'thursday',
                                                                   'title': 'thursday'},
                                                      'tuesday': {'description': 'The '
                                                                                 'source '
                                                                                 'gives '
                                                                                 'no '
                                                                                 'description.',
                                                                  'exact_mappings': ['legacy_ncal:tuesday'],
                                                                  'meaning': 'ncal:tuesday',
                                                                  'text': 'tuesday',
                                                                  'title': 'tuesday'},
                                                      'wednesday': {'description': 'The '
                                                                                   'source '
                                                                                   'gives '
                                                                                   'no '
                                                                                   'description.',
                                                                    'exact_mappings': ['legacy_ncal:wednesday'],
                                                                    'meaning': 'ncal:wednesday',
                                                                    'text': 'wednesday',
                                                                    'title': 'wednesday'}}}},
     'id': 'https://w3id.org/semanticdesktop/ncal',
     'imports': ['linkml:types', 'base'],
     'license': 'BSD-style terms of the upstream LICENSE (upstream offers '
                'BSD-style or CC BY-SA 3.0): https://semanticdesktop.link/licence/',
     'metamodel_version': '1.12.0',
     'name': 'ncal',
     'prefixes': {'legacy_ncal': {'prefix_prefix': 'legacy_ncal',
                                  'prefix_reference': 'http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#'},
                  'linkml': {'prefix_prefix': 'linkml',
                             'prefix_reference': 'https://w3id.org/linkml/'},
                  'ncal': {'prefix_prefix': 'ncal',
                           'prefix_reference': 'https://w3id.org/semanticdesktop/ncal#'}},
     'see_also': ['https://oscaf.sourceforge.net/ncal.html',
                  'https://semanticdesktop.link/original/oscaf/ncal.html'],
     'slots': {'action': {'description': 'This property defines the action to be '
                                         'invoked when an alarm is triggered. '
                                         'Inspired by RFC 2445 sec 4.8.6.1. '
                                         'Originally this property had a limited '
                                         'set of values. They are expressed as '
                                         'instances of the AlarmAction class.',
                          'domain': 'Alarm',
                          'domain_of': ['Alarm'],
                          'exact_mappings': ['legacy_ncal:action'],
                          'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                          'multivalued': True,
                          'name': 'action',
                          'range': 'AlarmAction',
                          'required': False,
                          'slot_uri': 'ncal:action',
                          'title': 'action'},
               'attach': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasPart'],
                          'description': 'The property provides the capability to '
                                         'associate a document object with a '
                                         'calendar component. Defined in the RFC '
                                         '2445 sec. 4.8.1.1',
                          'domain': 'UnionOfAlarmEventJournalTodo',
                          'domain_of': ['UnionOfAlarmEventJournalTodo'],
                          'exact_mappings': ['legacy_ncal:attach'],
                          'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                          'multivalued': True,
                          'name': 'attach',
                          'range': 'Attachment',
                          'required': False,
                          'slot_uri': 'ncal:attach',
                          'title': 'attach'},
               'attachmentContent': {'description': 'The uri of the attachment. '
                                                    'Created to express the actual '
                                                    'value of the ATTACH property '
                                                    'defined in RFC 2445 sec. '
                                                    '4.8.1.1. This property '
                                                    'expresses the BINARY datatype '
                                                    'of that property. see '
                                                    'ncal:attachmentUri for the '
                                                    'URI datatype.',
                                     'domain': 'Attachment',
                                     'domain_of': ['Attachment'],
                                     'exact_mappings': ['legacy_ncal:attachmentContent'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                     'multivalued': True,
                                     'name': 'attachmentContent',
                                     'range': 'string',
                                     'required': False,
                                     'slot_uri': 'ncal:attachmentContent',
                                     'title': 'attachmentContent'},
               'attachmentUri': {'description': 'The uri of the attachment. '
                                                'Created to express the actual '
                                                'value of the ATTACH property '
                                                'defined in RFC 2445 sec. 4.8.1.1. '
                                                'This property expresses the '
                                                'default URI datatype of that '
                                                'property. see '
                                                'ncal:attachmentContents for the '
                                                'BINARY datatype.',
                                 'domain': 'Attachment',
                                 'domain_of': ['Attachment'],
                                 'exact_mappings': ['legacy_ncal:attachmentUri'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                 'multivalued': False,
                                 'name': 'attachmentUri',
                                 'range': 'Resource',
                                 'required': False,
                                 'slot_uri': 'ncal:attachmentUri',
                                 'title': 'attachmentUri'},
               'attendee': {'description': 'The property defines an "Attendee" '
                                           'within a calendar component. Inspired '
                                           'by RFC 2445 sec. 4.8.4.1. Originally '
                                           'this property accepted many '
                                           'parameters. The Attendee class has '
                                           'been introduced to express them all. '
                                           'Note that NCAL is aligned with NCO. '
                                           'The actual value (of the CAL-ADDRESS '
                                           'type) is expressed as an instance of '
                                           'nco:Contact. Remember that the CN '
                                           'parameter has been removed from NCAL. '
                                           'Instead that value should be expressed '
                                           'using nco:fullname property of the '
                                           'above mentioned nco:Contact instance. '
                                           'The RFC stated that whenever this '
                                           'property is attached to a Valarm '
                                           'instance, the Attendee cannot have any '
                                           'parameters apart from involvedContact.',
                            'domain': 'UnionOfAlarmEventFreebusyJournalTodo',
                            'domain_of': ['UnionOfAlarmEventFreebusyJournalTodo'],
                            'exact_mappings': ['legacy_ncal:attendee'],
                            'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                            'multivalued': True,
                            'name': 'attendee',
                            'range': 'Attendee',
                            'required': False,
                            'slot_uri': 'ncal:attendee',
                            'title': 'attendee'},
               'byday': {'description': 'Weekdays the recurrence should occur. '
                                        'Defined in RFC 2445 sec. 4.3.10',
                         'domain': 'RecurrenceRule',
                         'domain_of': ['RecurrenceRule'],
                         'exact_mappings': ['legacy_ncal:byday'],
                         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                         'multivalued': True,
                         'name': 'byday',
                         'range': 'BydayRulePart',
                         'required': False,
                         'slot_uri': 'ncal:byday',
                         'title': 'byday'},
               'bydayModifier': {'description': 'An integer modifier for the BYDAY '
                                                'rule part.    Each BYDAY value '
                                                'can also be preceded by a '
                                                'positive (+n) or negative  (-n) '
                                                'integer. If present, this '
                                                'indicates the nth occurrence of '
                                                'the specific day within the '
                                                'MONTHLY or YEARLY RRULE. For '
                                                'example, within a MONTHLY rule, '
                                                '+1MO (or simply 1MO) represents '
                                                'the first Monday within the '
                                                'month, whereas -1MO represents '
                                                'the last Monday of the month. If '
                                                'an integer modifier is not '
                                                'present, it means all days of '
                                                'this type within the specified '
                                                'frequency. For example, within a '
                                                'MONTHLY rule, MO represents all '
                                                'Mondays within the month. '
                                                'Inspired by RFC 2445 sec. 4.3.10',
                                 'domain': 'BydayRulePart',
                                 'domain_of': ['BydayRulePart'],
                                 'exact_mappings': ['legacy_ncal:bydayModifier'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                 'multivalued': False,
                                 'name': 'bydayModifier',
                                 'range': 'integer',
                                 'required': False,
                                 'slot_uri': 'ncal:bydayModifier',
                                 'title': 'bydayModifier'},
               'bydayWeekday': {'description': 'Connects a BydayRulePath with a '
                                               'weekday.',
                                'domain': 'BydayRulePart',
                                'domain_of': ['BydayRulePart'],
                                'exact_mappings': ['legacy_ncal:bydayWeekday'],
                                'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                'multivalued': True,
                                'name': 'bydayWeekday',
                                'range': 'Weekday',
                                'required': False,
                                'slot_uri': 'ncal:bydayWeekday',
                                'title': 'bydayWeekday'},
               'byhour': {'description': 'Hour of recurrence. Defined in RFC 2445 '
                                         'sec. 4.3.10',
                          'domain': 'RecurrenceRule',
                          'domain_of': ['RecurrenceRule'],
                          'exact_mappings': ['legacy_ncal:byhour'],
                          'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                          'multivalued': True,
                          'name': 'byhour',
                          'range': 'integer',
                          'required': False,
                          'slot_uri': 'ncal:byhour',
                          'title': 'byhour'},
               'byminute': {'description': 'Minute of recurrence. Defined in RFC '
                                           '2445 sec. 4.3.10',
                            'domain': 'RecurrenceRule',
                            'domain_of': ['RecurrenceRule'],
                            'exact_mappings': ['legacy_ncal:byminute'],
                            'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                            'multivalued': True,
                            'name': 'byminute',
                            'range': 'integer',
                            'required': False,
                            'slot_uri': 'ncal:byminute',
                            'title': 'byminute'},
               'bymonth': {'description': 'Number of the month of the recurrence. '
                                          'Valid values are integers from 1 '
                                          '(January) to 12 (December). Defined in '
                                          'RFC 2445 sec. 4.3.10',
                           'domain': 'RecurrenceRule',
                           'domain_of': ['RecurrenceRule'],
                           'exact_mappings': ['legacy_ncal:bymonth'],
                           'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                           'multivalued': True,
                           'name': 'bymonth',
                           'range': 'integer',
                           'required': False,
                           'slot_uri': 'ncal:bymonth',
                           'title': 'bymonth'},
               'bymonthday': {'description': 'Day of the month when the event '
                                             'should recur. Defined in RFC 2445 '
                                             'sec. 4.3.10',
                              'domain': 'RecurrenceRule',
                              'domain_of': ['RecurrenceRule'],
                              'exact_mappings': ['legacy_ncal:bymonthday'],
                              'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                              'multivalued': True,
                              'name': 'bymonthday',
                              'range': 'integer',
                              'required': False,
                              'slot_uri': 'ncal:bymonthday',
                              'title': 'bymonthday'},
               'bysecond': {'description': 'Second of a recurrence. Defined in RFC '
                                           '2445 sec. 4.3.10',
                            'domain': 'RecurrenceRule',
                            'domain_of': ['RecurrenceRule'],
                            'exact_mappings': ['legacy_ncal:bysecond'],
                            'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                            'multivalued': True,
                            'name': 'bysecond',
                            'range': 'integer',
                            'required': False,
                            'slot_uri': 'ncal:bysecond',
                            'title': 'bysecond'},
               'bysetpos': {'description': 'The BYSETPOS rule part specify values '
                                           'which correspond to the nth occurrence '
                                           'within the set of events specified by '
                                           'the rule. Valid values are 1 to 366 or '
                                           '-366 to -1. It MUST only be used in '
                                           'conjunction with another BYxxx rule '
                                           'part. For example "the last work day '
                                           'of the month" could be represented as: '
                                           'RRULE: FREQ=MONTHLY; BYDAY=MO, TU, WE, '
                                           'TH, FR; BYSETPOS=-1. Each BYSETPOS '
                                           'value can include a positive (+n) or '
                                           'negative (-n)  integer. If present, '
                                           'this indicates the nth occurrence of '
                                           'the  specific occurrence within the '
                                           'set of events specified by the rule. '
                                           'Defined in RFC 2445 sec. 4.3.10',
                            'domain': 'RecurrenceRule',
                            'domain_of': ['RecurrenceRule'],
                            'exact_mappings': ['legacy_ncal:bysetpos'],
                            'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                            'multivalued': True,
                            'name': 'bysetpos',
                            'range': 'integer',
                            'required': False,
                            'slot_uri': 'ncal:bysetpos',
                            'title': 'bysetpos'},
               'byweekno': {'description': 'The number of the week an event should '
                                           'recur. Defined in RFC 2445 sec. 4.3.10',
                            'domain': 'RecurrenceRule',
                            'domain_of': ['RecurrenceRule'],
                            'exact_mappings': ['legacy_ncal:byweekno'],
                            'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                            'multivalued': True,
                            'name': 'byweekno',
                            'range': 'integer',
                            'required': False,
                            'slot_uri': 'ncal:byweekno',
                            'title': 'byweekno'},
               'byyearday': {'description': 'Day of the year the event should '
                                            'occur. Defined in RFC 2445 sec. '
                                            '4.3.10',
                             'domain': 'RecurrenceRule',
                             'domain_of': ['RecurrenceRule'],
                             'exact_mappings': ['legacy_ncal:byyearday'],
                             'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                             'multivalued': True,
                             'name': 'byyearday',
                             'range': 'integer',
                             'required': False,
                             'slot_uri': 'ncal:byyearday',
                             'title': 'byyearday'},
               'calscale': {'description': 'This property defines the calendar '
                                           'scale used for the calendar '
                                           'information specified in the iCalendar '
                                           'object. Defined in RFC 2445 sec. 4.7.1',
                            'domain': 'Calendar',
                            'domain_of': ['Calendar'],
                            'exact_mappings': ['legacy_ncal:calscale'],
                            'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                            'multivalued': False,
                            'name': 'calscale',
                            'range': 'CalendarScale',
                            'required': False,
                            'slot_uri': 'ncal:calscale',
                            'title': 'calscale'},
               'categories': {'description': 'Categories for a calendar component. '
                                             'Inspired by RFC 2445 sec 4.8.1.2 '
                                             'with the following reservations: The '
                                             'LANGUAGE parameter has been '
                                             'discarded. Please use xml:lang '
                                             'literals to express multiple '
                                             'languages. This property can specify '
                                             'multiple comma-separated categories. '
                                             "The order of categories doesn't "
                                             'matter. Please use a separate triple '
                                             'for each category.',
                              'domain': 'UnionOfEventJournalTodo',
                              'domain_of': ['UnionOfEventJournalTodo'],
                              'exact_mappings': ['legacy_ncal:categories'],
                              'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                              'multivalued': True,
                              'name': 'categories',
                              'range': 'string',
                              'required': False,
                              'slot_uri': 'ncal:categories',
                              'title': 'categories'},
               'class': {'description': 'Defines the access classification for a '
                                        'calendar component. Inspired by RFC 2445 '
                                        'sec. 4.8.1.3 with the following '
                                        'reservations:  this property has limited '
                                        'vocabulary. Possible values are:  PUBLIC, '
                                        'PRIVATE and CONFIDENTIAL. The default is '
                                        'PUBLIC. Those values are expressed as '
                                        'instances of the AccessClassification '
                                        'class. The user may create his/her own if '
                                        'necessary.',
                         'domain': 'UnionOfEventJournalTodo',
                         'domain_of': ['UnionOfEventJournalTodo'],
                         'exact_mappings': ['legacy_ncal:class'],
                         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                         'multivalued': False,
                         'name': 'class',
                         'range': 'AccessClassification',
                         'required': False,
                         'slot_uri': 'ncal:class',
                         'title': 'class'},
               'comment': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#comment'],
                           'description': 'Non-processing information intended to '
                                          'provide a comment to the calendar user. '
                                          'Inspired by RFC 2445 sec. 4.8.1.4 with '
                                          'the following reservations:  the '
                                          'LANGUAGE parameter has been discarded. '
                                          'Please use xml:lang literals to express '
                                          'language. For the ALTREP parameter use '
                                          'the commentAltRep property.',
                           'domain': 'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
                           'domain_of': ['UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo'],
                           'exact_mappings': ['legacy_ncal:comment'],
                           'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                           'multivalued': True,
                           'name': 'comment',
                           'range': 'string',
                           'required': False,
                           'slot_uri': 'ncal:comment',
                           'title': 'comment'},
               'commentAltRep': {'description': 'Alternate representation of the '
                                                'comment. Introduced to cover \n'
                                                'the ALTREP parameter of the '
                                                'COMMENT property. See \n'
                                                'documentation of ncal:comment for '
                                                'details.',
                                 'domain': 'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
                                 'domain_of': ['UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo'],
                                 'exact_mappings': ['legacy_ncal:commentAltRep'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                 'multivalued': True,
                                 'name': 'commentAltRep',
                                 'range': 'Resource',
                                 'required': False,
                                 'slot_uri': 'ncal:commentAltRep',
                                 'title': 'commentAltRep'},
               'completed': {'description': 'This property defines the date and '
                                            'time that a to-do was actually '
                                            'completed. Inspired by RFC 2445 sec. '
                                            '4.8.2.1. Note that the RFC allows '
                                            'ONLY UTC time values for this '
                                            'property.',
                             'domain': 'Todo',
                             'domain_of': ['Todo'],
                             'exact_mappings': ['legacy_ncal:completed'],
                             'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                             'multivalued': False,
                             'name': 'completed',
                             'range': 'datetime',
                             'required': False,
                             'slot_uri': 'ncal:completed',
                             'title': 'completed'},
               'component': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasPart'],
                             'description': 'Links the Vcalendar instance with the '
                                            'calendar components. This property '
                                            'has no direct equivalent in the RFC '
                                            'specification. It has been introduced '
                                            'to express the containmnent '
                                            'relations.',
                             'domain': 'Calendar',
                             'domain_of': ['Calendar'],
                             'exact_mappings': ['legacy_ncal:component'],
                             'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                             'multivalued': True,
                             'name': 'component',
                             'range': 'CalendarDataObject',
                             'required': False,
                             'slot_uri': 'ncal:component',
                             'title': 'component'},
               'contact': {'description': 'The property is used to represent '
                                          'contact information or alternately a '
                                          'reference to contact information '
                                          'associated with the calendar component. '
                                          'Inspired by RFC 2445 sec. 4.8.4.2 with '
                                          'the following reservations: the '
                                          'LANGUAGE parameter has been discarded. '
                                          'Please use xml:lang literals to express '
                                          'language. For the ALTREP parameter use '
                                          "the contactAltRep property.RFC doesn't "
                                          'define any format for the string.',
                           'domain': 'UnionOfEventFreebusyJournalTodo',
                           'domain_of': ['UnionOfEventFreebusyJournalTodo'],
                           'exact_mappings': ['legacy_ncal:contact'],
                           'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                           'multivalued': True,
                           'name': 'contact',
                           'range': 'string',
                           'required': False,
                           'slot_uri': 'ncal:contact',
                           'title': 'contact'},
               'contactAltRep': {'description': 'Alternate representation of the '
                                                'contact property. Introduced to '
                                                'cover \n'
                                                'the ALTREP parameter of the '
                                                'CONTACT property. See \n'
                                                'documentation of ncal:contact for '
                                                'details.',
                                 'domain': 'UnionOfEventFreebusyJournalTodo',
                                 'domain_of': ['UnionOfEventFreebusyJournalTodo'],
                                 'exact_mappings': ['legacy_ncal:contactAltRep'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                 'multivalued': True,
                                 'name': 'contactAltRep',
                                 'range': 'Resource',
                                 'required': False,
                                 'slot_uri': 'ncal:contactAltRep',
                                 'title': 'contactAltRep'},
               'count': {'description': 'How many times should an event be '
                                        'repeated. Defined in RFC 2445 sec. 4.3.10',
                         'domain': 'RecurrenceRule',
                         'domain_of': ['RecurrenceRule'],
                         'exact_mappings': ['legacy_ncal:count'],
                         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                         'multivalued': False,
                         'name': 'count',
                         'range': 'integer',
                         'required': False,
                         'slot_uri': 'ncal:count',
                         'title': 'count'},
               'created': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#created'],
                           'description': 'This property specifies the date and '
                                          'time that the calendar information was '
                                          'created by the calendar user agent in '
                                          'the calendar store. Note: This is '
                                          'analogous to the creation date and time '
                                          'for a file in the file system. Inspired '
                                          'by RFC 2445 sec. 4.8.7.1. Note that '
                                          'this property is a subproperty of '
                                          'nie:created. The domain of nie:created '
                                          'is nie:DataObject. It is not a '
                                          'superclass of '
                                          'UnionOf_Vevent_Vjournal_Vtodo, but '
                                          'since that union is conceived as an '
                                          "'abstract' class, and in real-life all "
                                          'resources referenced by this property '
                                          'will also be DataObjects, than this '
                                          "shouldn't cause too much of a problem. "
                                          'Note that RFC allows ONLY UTC time '
                                          'values for this property.',
                           'domain': 'UnionOfEventJournalTodo',
                           'domain_of': ['UnionOfEventJournalTodo'],
                           'exact_mappings': ['legacy_ncal:created'],
                           'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                           'multivalued': False,
                           'name': 'created',
                           'range': 'datetime',
                           'required': False,
                           'slot_uri': 'ncal:created',
                           'title': 'created'},
               'cutype': {'description': 'To specify the type of calendar user '
                                         'specified by the property. Inspired by '
                                         'RFC 2445 sec. 4.2.3. This parameter has '
                                         'a limited vocabulary. The terms that may '
                                         'serve as values for this property have '
                                         'been expressed as instances of '
                                         'CalendarUserType class. The user may use '
                                         'instances provided with this ontology or '
                                         'create his own.',
                          'domain': 'Attendee',
                          'domain_of': ['Attendee'],
                          'exact_mappings': ['legacy_ncal:cutype'],
                          'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                          'multivalued': True,
                          'name': 'cutype',
                          'range': 'CalendarUserType',
                          'required': False,
                          'slot_uri': 'ncal:cutype',
                          'title': 'cutype'},
               'date': {'description': 'Date an instance of NcalDateTime refers '
                                       'to. It was conceived to express values in '
                                       'DATE datatype specified in RFC 2445 4.3.4',
                        'domain': 'NcalDateTime',
                        'domain_of': ['NcalDateTime'],
                        'exact_mappings': ['legacy_ncal:date'],
                        'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                        'multivalued': False,
                        'name': 'date',
                        'range': 'date',
                        'required': False,
                        'slot_uri': 'ncal:date',
                        'title': 'date'},
               'dateTime': {'description': 'Representation of a date an instance '
                                           'of NcalDateTime actually refers to. '
                                           "It's purpose is to express values in "
                                           'DATE-TIME datatype, as defined in RFC '
                                           '2445 sec. 4.3.5',
                            'domain': 'NcalDateTime',
                            'domain_of': ['NcalDateTime'],
                            'exact_mappings': ['legacy_ncal:dateTime'],
                            'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                            'multivalued': False,
                            'name': 'dateTime',
                            'range': 'datetime',
                            'required': False,
                            'slot_uri': 'ncal:dateTime',
                            'title': 'dateTime'},
               'daylight': {'description': "Links a timezone with it's daylight "
                                           'observance. This property has no '
                                           'direct equivalent in the RFC 2445. It '
                                           'has been inspired by the structure of '
                                           'the Vtimezone component defined in '
                                           'sec.4.6.5',
                            'domain': 'Timezone',
                            'domain_of': ['Timezone'],
                            'exact_mappings': ['legacy_ncal:daylight'],
                            'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                            'multivalued': False,
                            'name': 'daylight',
                            'range': 'TimezoneObservance',
                            'required': False,
                            'slot_uri': 'ncal:daylight',
                            'title': 'daylight'},
               'delegatedFrom': {'annotations': {'range_term': {'tag': 'range_term',
                                                                'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
                                 'description': 'To specify the calendar users '
                                                'that have delegated their '
                                                'participation to the calendar '
                                                'user specified by the property. '
                                                'Inspired by RFC 2445 sec. 4.2.4. '
                                                'Originally the value type for '
                                                'this property was CAL-ADDRESS. '
                                                'This has been expressed as '
                                                'nco:Contact to promote '
                                                'integration between NCAL and NCO.',
                                 'domain': 'Attendee',
                                 'domain_of': ['Attendee'],
                                 'exact_mappings': ['legacy_ncal:delegatedFrom'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                 'multivalued': True,
                                 'name': 'delegatedFrom',
                                 'range': 'Resource',
                                 'required': False,
                                 'slot_uri': 'ncal:delegatedFrom',
                                 'title': 'delegatedFrom'},
               'delegatedTo': {'annotations': {'range_term': {'tag': 'range_term',
                                                              'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
                               'description': 'To specify the calendar users to '
                                              'whom the calendar user specified by '
                                              'the property has delegated '
                                              'participation. Inspired by RFC 2445 '
                                              'sec. 4.2.5. Originally the value '
                                              'type for this parameter was '
                                              'CAL-ADDRESS. This has been '
                                              'expressed as nco:Contact to promote '
                                              'integration between NCAL and NCO.',
                               'domain': 'Attendee',
                               'domain_of': ['Attendee'],
                               'exact_mappings': ['legacy_ncal:delegatedTo'],
                               'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                               'multivalued': True,
                               'name': 'delegatedTo',
                               'range': 'Resource',
                               'required': False,
                               'slot_uri': 'ncal:delegatedTo',
                               'title': 'delegatedTo'},
               'description': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#description'],
                               'description': 'A more complete description of the '
                                              'calendar component, than  that '
                                              'provided by the ncal:summary '
                                              'property.Inspired by RFC 2445 sec. '
                                              '4.8.1.5 with following '
                                              'reservations:  the LANGUAGE '
                                              'parameter has been discarded. '
                                              'Please use xml:lang literals to '
                                              'express language. For the ALTREP '
                                              'parameter use the descriptionAltRep '
                                              'property.',
                               'domain': 'UnionOfAlarmEventJournalTodo',
                               'domain_of': ['UnionOfAlarmEventJournalTodo'],
                               'exact_mappings': ['legacy_ncal:description'],
                               'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                               'multivalued': True,
                               'name': 'description',
                               'range': 'string',
                               'required': False,
                               'slot_uri': 'ncal:description',
                               'title': 'description'},
               'descriptionAltRep': {'description': 'Alternate representation of '
                                                    'the calendar entity '
                                                    'description. Introduced to '
                                                    'cover \n'
                                                    'the ALTREP parameter of the '
                                                    'DESCRIPTION property. See \n'
                                                    'documentation of '
                                                    'ncal:description for details.',
                                     'domain': 'UnionOfAlarmEventJournalTodo',
                                     'domain_of': ['UnionOfAlarmEventJournalTodo'],
                                     'exact_mappings': ['legacy_ncal:descriptionAltRep'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                     'multivalued': True,
                                     'name': 'descriptionAltRep',
                                     'range': 'Resource',
                                     'required': False,
                                     'slot_uri': 'ncal:descriptionAltRep',
                                     'title': 'descriptionAltRep'},
               'dir': {'description': 'Specifies a reference to a directory entry '
                                      'associated with the calendar user specified '
                                      'by the property. Inspired by RFC 2445 sec. '
                                      '4.2.6. Originally the data type of the '
                                      'value of this parameter was URI (Usually an '
                                      'LDAP URI). This has been expressed as '
                                      'rdfs:resource.',
                       'domain': 'AttendeeOrOrganizer',
                       'domain_of': ['AttendeeOrOrganizer'],
                       'exact_mappings': ['legacy_ncal:dir'],
                       'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                       'multivalued': True,
                       'name': 'dir',
                       'range': 'Resource',
                       'required': False,
                       'slot_uri': 'ncal:dir',
                       'title': 'dir'},
               'dtend': {'description': 'This property specifies the date and time '
                                        'that a calendar component ends. Inspired '
                                        'by RFC 2445 sec. 4.8.2.2',
                         'domain': 'UnionOfEventFreebusy',
                         'domain_of': ['UnionOfEventFreebusy'],
                         'exact_mappings': ['legacy_ncal:dtend'],
                         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                         'multivalued': False,
                         'name': 'dtend',
                         'range': 'NcalDateTime',
                         'required': False,
                         'slot_uri': 'ncal:dtend',
                         'title': 'dtend'},
               'dtstamp': {'description': 'The property indicates the date/time '
                                          'that the instance of the iCalendar '
                                          'object was created. Inspired by RFC '
                                          '2445 sec. 4.8.7.1. Note that the RFC '
                                          'allows ONLY UTC values for this '
                                          'property.',
                           'domain': 'UnionOfEventFreebusyJournalTodo',
                           'domain_of': ['UnionOfEventFreebusyJournalTodo'],
                           'exact_mappings': ['legacy_ncal:dtstamp'],
                           'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                           'multivalued': False,
                           'name': 'dtstamp',
                           'range': 'datetime',
                           'required': False,
                           'slot_uri': 'ncal:dtstamp',
                           'title': 'dtstamp'},
               'dtstart': {'description': 'This property specifies when the '
                                          'calendar component begins. Inspired by '
                                          'RFC 2445 sec. 4.8.2.4',
                           'domain': 'UnionOfTimezoneObservanceEventFreebusyTimezoneTodo',
                           'domain_of': ['UnionOfTimezoneObservanceEventFreebusyTimezoneTodo'],
                           'exact_mappings': ['legacy_ncal:dtstart'],
                           'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                           'multivalued': False,
                           'name': 'dtstart',
                           'range': 'NcalDateTime',
                           'required': False,
                           'slot_uri': 'ncal:dtstart',
                           'title': 'dtstart'},
               'due': {'description': 'This property defines the date and time '
                                      'that a to-do is expected to be completed. '
                                      'Inspired by RFC 2445 sec. 4.8.2.3',
                       'domain': 'Todo',
                       'domain_of': ['Todo'],
                       'exact_mappings': ['legacy_ncal:due'],
                       'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                       'multivalued': False,
                       'name': 'due',
                       'range': 'NcalDateTime',
                       'required': False,
                       'slot_uri': 'ncal:due',
                       'title': 'due'},
               'duration': {'description': 'The property specifies a positive '
                                           'duration of time. Inspired by RFC 2445 '
                                           'sec. 4.8.2.5',
                            'domain': 'UnionOfAlarmEventFreebusyTodo',
                            'domain_of': ['UnionOfAlarmEventFreebusyTodo'],
                            'exact_mappings': ['legacy_ncal:duration'],
                            'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                            'multivalued': False,
                            'name': 'duration',
                            'range': 'xsdDuration',
                            'required': False,
                            'slot_uri': 'ncal:duration',
                            'title': 'duration'},
               'encoding': {'description': 'To specify an alternate inline '
                                           'encoding for the property value. '
                                           'Inspired by RFC 2445 sec. 4.2.7. '
                                           'Originally this property had a limited '
                                           "vocabulary. ('8BIT' and 'BASE64'). The "
                                           'terms of this vocabulary have been '
                                           'expressed as instances of the '
                                           'AttachmentEncoding class',
                            'domain': 'Attachment',
                            'domain_of': ['Attachment'],
                            'exact_mappings': ['legacy_ncal:encoding'],
                            'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                            'multivalued': False,
                            'name': 'encoding',
                            'range': 'AttachmentEncoding',
                            'required': False,
                            'slot_uri': 'ncal:encoding',
                            'title': 'encoding'},
               'eventStatus': {'description': 'Defines the overall status or '
                                              'confirmation for an Event. Based on '
                                              'the STATUS property defined in RFC '
                                              '2445 sec. 4.8.1.11.',
                               'domain': 'Event',
                               'domain_of': ['Event'],
                               'exact_mappings': ['legacy_ncal:eventStatus'],
                               'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                               'multivalued': False,
                               'name': 'eventStatus',
                               'range': 'EventStatus',
                               'required': False,
                               'slot_uri': 'ncal:eventStatus',
                               'title': 'status'},
               'exdate': {'description': 'This property defines the list of '
                                         'date/time exceptions for a recurring '
                                         'calendar component. Inspired by RFC 2445 '
                                         'sec. 4.8.5.1',
                          'domain': 'UnionOfEventJournalTimezoneTodo',
                          'domain_of': ['UnionOfEventJournalTimezoneTodo'],
                          'exact_mappings': ['legacy_ncal:exdate'],
                          'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                          'multivalued': True,
                          'name': 'exdate',
                          'range': 'NcalDateTime',
                          'required': False,
                          'slot_uri': 'ncal:exdate',
                          'title': 'exdate'},
               'exrule': {'description': 'This property defines a rule or '
                                         'repeating pattern for an exception to a '
                                         'recurrence set. Inspired by RFC 2445 '
                                         'sec. 4.8.5.2.',
                          'domain': 'UnionOfEventJournalTodo',
                          'domain_of': ['UnionOfEventJournalTodo'],
                          'exact_mappings': ['legacy_ncal:exrule'],
                          'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                          'multivalued': True,
                          'name': 'exrule',
                          'range': 'RecurrenceRule',
                          'required': False,
                          'slot_uri': 'ncal:exrule',
                          'title': 'exrule'},
               'fbtype': {'description': 'To specify the free or busy time type. '
                                         'Inspired by RFC 2445 sec. 4.2.9. The RFC '
                                         'specified a limited vocabulary for the '
                                         'values of this property. The terms of '
                                         'this vocabulary have been expressed as '
                                         'instances of the FreebusyType class. The '
                                         'user can use instances provided with '
                                         'this ontology or create his own.',
                          'domain': 'FreebusyPeriod',
                          'domain_of': ['FreebusyPeriod'],
                          'exact_mappings': ['legacy_ncal:fbtype'],
                          'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                          'multivalued': False,
                          'name': 'fbtype',
                          'range': 'FreebusyType',
                          'required': False,
                          'slot_uri': 'ncal:fbtype',
                          'title': 'fbtype'},
               'fmttype': {'description': 'To specify the content type of a '
                                          'referenced object. Inspired by RFC 2445 '
                                          'sec. 4.2.8. The value of this property '
                                          'should be an IANA-registered content '
                                          'type (e.g. application/binary)',
                           'domain': 'Attachment',
                           'domain_of': ['Attachment'],
                           'exact_mappings': ['legacy_ncal:fmttype'],
                           'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                           'multivalued': False,
                           'name': 'fmttype',
                           'range': 'string',
                           'required': False,
                           'slot_uri': 'ncal:fmttype',
                           'title': 'fmttype'},
               'freebusy': {'description': 'The property defines one or more free '
                                           'or busy time intervals. Inspired by '
                                           'RFC 2445 sec. 4.8.2.6. Note that the '
                                           'periods specified by this property can '
                                           'only be expressed with UTC times. '
                                           'Originally this property could have '
                                           'many comma-separated values. Please '
                                           'use a separate triple for each value.',
                            'domain': 'Freebusy',
                            'domain_of': ['Freebusy'],
                            'exact_mappings': ['legacy_ncal:freebusy'],
                            'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                            'multivalued': True,
                            'name': 'freebusy',
                            'range': 'FreebusyPeriod',
                            'required': False,
                            'slot_uri': 'ncal:freebusy',
                            'title': 'freebusy'},
               'freq': {'description': 'Frequency of a recurrence rule. Defined in '
                                       'RFC 2445 sec. 4.3.10',
                        'domain': 'RecurrenceRule',
                        'domain_of': ['RecurrenceRule'],
                        'exact_mappings': ['legacy_ncal:freq'],
                        'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                        'multivalued': False,
                        'name': 'freq',
                        'range': 'RecurrenceFrequency',
                        'required': False,
                        'slot_uri': 'ncal:freq',
                        'title': 'freq'},
               'geo': {'annotations': {'range_term': {'tag': 'range_term',
                                                      'value': 'http://www.w3.org/2003/01/geo/wgs84_pos#Point'}},
                       'description': 'This property specifies information related '
                                      'to the global position for the activity '
                                      'specified by a calendar component. Inspired '
                                      'by RFC 2445 sec. 4.8.1.6',
                       'domain': 'UnionOfEventTodo',
                       'domain_of': ['UnionOfEventTodo'],
                       'exact_mappings': ['legacy_ncal:geo'],
                       'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                       'multivalued': False,
                       'name': 'geo',
                       'range': 'Resource',
                       'required': False,
                       'slot_uri': 'ncal:geo',
                       'title': 'geo'},
               'hasAlarm': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasPart'],
                            'description': 'Links an event or a todo with a '
                                           'DataObject that can be interpreted as '
                                           'an alarm. This property has no direct '
                                           'equivalent in the RFC 2445. It has '
                                           'been provided to express this '
                                           'relation.',
                            'domain': 'UnionOfEventTodo',
                            'domain_of': ['UnionOfEventTodo'],
                            'exact_mappings': ['legacy_ncal:hasAlarm'],
                            'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                            'multivalued': True,
                            'name': 'hasAlarm',
                            'range': 'CalendarDataObject',
                            'required': False,
                            'slot_uri': 'ncal:hasAlarm',
                            'title': 'hasAlarm'},
               'interval': {'description': 'The INTERVAL rule part contains a '
                                           'positive integer representing how '
                                           'often the recurrence rule repeats. The '
                                           'default value is "1", meaning every '
                                           'second for a SECONDLY rule, or every '
                                           'minute for a MINUTELY rule, every hour '
                                           'for an HOURLY rule, every day for a '
                                           'DAILY rule, every week for a WEEKLY '
                                           'rule, every month for a MONTHLY rule '
                                           'andevery year for a YEARLY rule. '
                                           'Defined in RFC 2445 sec. 4.3.10',
                            'domain': 'RecurrenceRule',
                            'domain_of': ['RecurrenceRule'],
                            'exact_mappings': ['legacy_ncal:interval'],
                            'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                            'multivalued': False,
                            'name': 'interval',
                            'range': 'integer',
                            'required': False,
                            'slot_uri': 'ncal:interval',
                            'title': 'interval'},
               'involvedContact': {'annotations': {'range_term': {'tag': 'range_term',
                                                                  'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
                                   'description': 'A contact of the Attendee or '
                                                  'the organizer involved in an '
                                                  'event or other calendar entity. '
                                                  'This property has been '
                                                  'introduced to express the '
                                                  'actual value of the ATTENDEE '
                                                  'and ORGANIZER properties. The '
                                                  'contact will also represent the '
                                                  'CN parameter of those '
                                                  'properties. See documentation '
                                                  'of ncal:attendee or '
                                                  'ncal:organizer for more '
                                                  'details.',
                                   'domain': 'AttendeeOrOrganizer',
                                   'domain_of': ['AttendeeOrOrganizer'],
                                   'exact_mappings': ['legacy_ncal:involvedContact'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                   'multivalued': True,
                                   'name': 'involvedContact',
                                   'range': 'Resource',
                                   'required': False,
                                   'slot_uri': 'ncal:involvedContact',
                                   'title': 'involvedContact'},
               'journalStatus': {'description': 'Defines the overall status or '
                                                'confirmation for a journal entry. '
                                                'Based on the STATUS property '
                                                'defined in RFC 2445 sec. '
                                                '4.8.1.11.',
                                 'domain': 'Journal',
                                 'domain_of': ['Journal'],
                                 'exact_mappings': ['legacy_ncal:journalStatus'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                 'multivalued': False,
                                 'name': 'journalStatus',
                                 'range': 'JournalStatus',
                                 'required': False,
                                 'slot_uri': 'ncal:journalStatus',
                                 'title': 'status'},
               'lastModified': {'description': 'The property specifies the date '
                                               'and time that the information '
                                               'associated with the calendar '
                                               'component was last revised in the '
                                               'calendar store. Note: This is '
                                               'analogous to the modification date '
                                               'and time for a file in the file '
                                               'system. Inspired by RFC 2445 sec. '
                                               '4.8.7.3. Note that the RFC allows '
                                               'ONLY UTC time values for this '
                                               'property.',
                                'domain': 'UnionOfEventJournalTimezoneTodo',
                                'domain_of': ['UnionOfEventJournalTimezoneTodo'],
                                'exact_mappings': ['legacy_ncal:lastModified'],
                                'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                'multivalued': False,
                                'name': 'lastModified',
                                'range': 'datetime',
                                'required': False,
                                'slot_uri': 'ncal:lastModified',
                                'title': 'lastModified'},
               'location': {'description': 'Defines the intended venue for the '
                                           'activity defined by a calendar '
                                           'component. Inspired by RFC 2445 sec '
                                           '4.8.1.7 with the following '
                                           'reservations:  the LANGUAGE parameter '
                                           'has been discarded. Please use '
                                           'xml:lang literals to express '
                                           'language.  For the ALTREP parameter '
                                           'use the locationAltRep property.',
                            'domain': 'UnionOfEventTodo',
                            'domain_of': ['UnionOfEventTodo'],
                            'exact_mappings': ['legacy_ncal:location'],
                            'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                            'multivalued': False,
                            'name': 'location',
                            'range': 'string',
                            'required': False,
                            'slot_uri': 'ncal:location',
                            'title': 'location'},
               'locationAltRep': {'description': 'Alternate representation of the '
                                                 'event or todo location. \n'
                                                 'Introduced to cover the ALTREP '
                                                 'parameter of the LOCATION \n'
                                                 'property. See documentation of '
                                                 'ncal:location for details.',
                                  'domain': 'UnionOfEventTodo',
                                  'domain_of': ['UnionOfEventTodo'],
                                  'exact_mappings': ['legacy_ncal:locationAltRep'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                  'multivalued': True,
                                  'name': 'locationAltRep',
                                  'range': 'Resource',
                                  'required': False,
                                  'slot_uri': 'ncal:locationAltRep',
                                  'title': 'locationAltRep'},
               'member': {'annotations': {'range_term': {'tag': 'range_term',
                                                         'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
                          'description': 'To specify the group or list membership '
                                         'of the calendar user specified by the '
                                         'property. Inspired by RFC 2445 sec. '
                                         '4.2.11. Originally this parameter had a '
                                         'value type of CAL-ADDRESS. This has been '
                                         'expressed as nco:Contact to promote '
                                         'integration between NCAL and NCO',
                          'domain': 'Attendee',
                          'domain_of': ['Attendee'],
                          'exact_mappings': ['legacy_ncal:member'],
                          'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                          'multivalued': True,
                          'name': 'member',
                          'range': 'Resource',
                          'required': False,
                          'slot_uri': 'ncal:member',
                          'title': 'member'},
               'method': {'description': 'This property defines the iCalendar '
                                         'object method associated with the '
                                         'calendar object. Defined in RFC 2445 '
                                         'sec. 4.7.2',
                          'domain': 'Calendar',
                          'domain_of': ['Calendar'],
                          'exact_mappings': ['legacy_ncal:method'],
                          'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                          'multivalued': False,
                          'name': 'method',
                          'range': 'string',
                          'required': False,
                          'slot_uri': 'ncal:method',
                          'title': 'method'},
               'ncalRelation': {'broad_mappings': ['http://purl.org/dc/elements/1.1/relation'],
                                'description': 'A common superproperty for all '
                                               'types of ncal relations. It is not '
                                               'to be used directly.',
                                'domain': 'UnionOfEventJournalTodo',
                                'domain_of': ['UnionOfEventJournalTodo'],
                                'exact_mappings': ['legacy_ncal:ncalRelation'],
                                'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                'multivalued': True,
                                'name': 'ncalRelation',
                                'range': 'string',
                                'required': False,
                                'slot_uri': 'ncal:ncalRelation',
                                'title': 'ncalRelation'},
               'ncalTimezone': {'description': 'The timezone instance that should '
                                               'be used to interpret an '
                                               'NcalDateTime. The purpose of this '
                                               'property is similar to the TZID '
                                               'parameter specified in RFC 2445 '
                                               'sec. 4.2.19',
                                'domain': 'NcalDateTime',
                                'domain_of': ['NcalDateTime'],
                                'exact_mappings': ['legacy_ncal:ncalTimezone'],
                                'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                'multivalued': False,
                                'name': 'ncalTimezone',
                                'range': 'Timezone',
                                'required': False,
                                'slot_uri': 'ncal:ncalTimezone',
                                'title': 'ncalTimezone'},
               'organizer': {'description': 'The property defines the organizer '
                                            'for a calendar component. Inspired by '
                                            'RFC 2445 sec. 4.8.4.3. Originally '
                                            'this property accepted many '
                                            'parameters. The Organizer class has '
                                            'been introduced to express them all. '
                                            'Note that NCAL is aligned with NCO. '
                                            'The actual value (of the CAL-ADDRESS '
                                            'type) is expressed as an instance of '
                                            'nco:Contact. Remember that the CN '
                                            'parameter has been removed from NCAL. '
                                            'Instead that value should be '
                                            'expressed using nco:fullname property '
                                            'of the above mentioned nco:Contact '
                                            'instance.',
                             'domain': 'UnionOfEventFreebusyJournalTodo',
                             'domain_of': ['UnionOfEventFreebusyJournalTodo'],
                             'exact_mappings': ['legacy_ncal:organizer'],
                             'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                             'multivalued': True,
                             'name': 'organizer',
                             'range': 'Organizer',
                             'required': False,
                             'slot_uri': 'ncal:organizer',
                             'title': 'organizer'},
               'partstat': {'description': 'To specify the participation status '
                                           'for the calendar user specified by the '
                                           'property. Inspired by RFC 2445 sec. '
                                           '4.2.12. Originally this parameter had '
                                           'three sets of allowed values. Which '
                                           'set applied to a particular case - '
                                           'depended on the type of calendar '
                                           'entity this parameter occured in. '
                                           '(event, todo, journal entry). This '
                                           'would be awkward to model in RDF so a '
                                           'single ParticipationStatus class has '
                                           'been introduced. Terms of the values '
                                           'vocabulary are expressed as instances '
                                           'of this class. Users are advised to '
                                           'pay attention which instances they '
                                           'use.',
                            'domain': 'Attendee',
                            'domain_of': ['Attendee'],
                            'exact_mappings': ['legacy_ncal:partstat'],
                            'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                            'multivalued': True,
                            'name': 'partstat',
                            'range': 'ParticipationStatus',
                            'required': False,
                            'slot_uri': 'ncal:partstat',
                            'title': 'partstat'},
               'percentComplete': {'description': 'This property is used by an '
                                                  'assignee or delegatee of a '
                                                  'to-do to convey the percent '
                                                  'completion of a to-do to the '
                                                  'Organizer. Inspired by RFC 2445 '
                                                  'sec. 4.8.1.8',
                                   'domain': 'Todo',
                                   'domain_of': ['Todo'],
                                   'exact_mappings': ['legacy_ncal:percentComplete'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                   'multivalued': True,
                                   'name': 'percentComplete',
                                   'range': 'integer',
                                   'required': False,
                                   'slot_uri': 'ncal:percentComplete',
                                   'title': 'percentComplete'},
               'periodBegin': {'description': 'Beginng of a period. Inspired by '
                                              'the first part of a structured '
                                              'value of the PERIOD datatype '
                                              'specified in RFC 2445 sec. 4.3.9',
                               'domain': 'NcalPeriod',
                               'domain_of': ['NcalPeriod'],
                               'exact_mappings': ['legacy_ncal:periodBegin'],
                               'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                               'multivalued': False,
                               'name': 'periodBegin',
                               'range': 'datetime',
                               'required': False,
                               'slot_uri': 'ncal:periodBegin',
                               'title': 'periodBegin'},
               'periodDuration': {'description': 'Duration of a period of time. '
                                                 'Inspired by the second part of a '
                                                 'structured value of the PERIOD '
                                                 'datatype specified in RFC 2445 '
                                                 'sec. 4.3.9. Note that a single '
                                                 "NcalPeriod instance shouldn't "
                                                 'have the periodEnd and '
                                                 'periodDuration properties '
                                                 'specified simultaneously.',
                                  'domain': 'NcalPeriod',
                                  'domain_of': ['NcalPeriod'],
                                  'exact_mappings': ['legacy_ncal:periodDuration'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                  'multivalued': False,
                                  'name': 'periodDuration',
                                  'range': 'xsdDuration',
                                  'required': False,
                                  'slot_uri': 'ncal:periodDuration',
                                  'title': 'periodDuration'},
               'periodEnd': {'description': 'End of a period of time. Inspired by '
                                            'the second part of a structured value '
                                            'of a PERIOD datatype specified in RFC '
                                            '2445 sec. 4.3.9. Note that a single '
                                            "NcalPeriod instance shouldn't have "
                                            'the periodEnd and periodDuration '
                                            'properties specified simultaneously.',
                             'domain': 'NcalPeriod',
                             'domain_of': ['NcalPeriod'],
                             'exact_mappings': ['legacy_ncal:periodEnd'],
                             'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                             'multivalued': False,
                             'name': 'periodEnd',
                             'range': 'datetime',
                             'required': False,
                             'slot_uri': 'ncal:periodEnd',
                             'title': 'periodEnd'},
               'priority': {'description': 'The property defines the relative '
                                           'priority for a calendar component. '
                                           'Inspired by RFC 2445 sec. 4.8.1.9',
                            'domain': 'UnionOfEventTodo',
                            'domain_of': ['UnionOfEventTodo'],
                            'exact_mappings': ['legacy_ncal:priority'],
                            'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                            'multivalued': False,
                            'name': 'priority',
                            'range': 'integer',
                            'required': False,
                            'slot_uri': 'ncal:priority',
                            'title': 'priority'},
               'prodid': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#generator'],
                          'description': 'This property specifies the identifier '
                                         'for the product that created the '
                                         'iCalendar object. Defined in RFC 2445 '
                                         'sec. 4.7.2',
                          'domain': 'Calendar',
                          'domain_of': ['Calendar'],
                          'exact_mappings': ['legacy_ncal:prodid'],
                          'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                          'multivalued': True,
                          'name': 'prodid',
                          'range': 'string',
                          'required': False,
                          'slot_uri': 'ncal:prodid',
                          'title': 'prodid'},
               'range': {'description': 'To specify the effective range of '
                                        'recurrence instances from the instance '
                                        'specified by the recurrence identifier '
                                        'specified by the property. It is intended '
                                        'to express the RANGE parameter specified '
                                        'in RFC 2445 sec. 4.2.13. The set of '
                                        'possible values for this property is '
                                        'limited. See also the documentation for '
                                        'ncal:recurrenceId for more details.',
                         'domain': 'RecurrenceIdentifier',
                         'domain_of': ['RecurrenceIdentifier'],
                         'exact_mappings': ['legacy_ncal:range'],
                         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                         'multivalued': False,
                         'name': 'range',
                         'range': 'RecurrenceIdentifierRange',
                         'required': False,
                         'slot_uri': 'ncal:range',
                         'title': 'range'},
               'rdate': {'description': 'This property defines the list of '
                                        'date/times for a recurrence set. Inspired '
                                        'by RFC 2445 sec. 4.8.5.3. Note that RFC '
                                        'allows both DATE, DATE-TIME and PERIOD '
                                        "values for this property. That's why the "
                                        'range has been set to NcalTimeEntity.',
                         'domain': 'UnionOfTimezoneObservanceEventJournalTimezoneTodo',
                         'domain_of': ['UnionOfTimezoneObservanceEventJournalTimezoneTodo'],
                         'exact_mappings': ['legacy_ncal:rdate'],
                         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                         'multivalued': True,
                         'name': 'rdate',
                         'range': 'NcalTimeEntity',
                         'required': False,
                         'slot_uri': 'ncal:rdate',
                         'title': 'rdate'},
               'recurrenceId': {'description': 'This property is used in '
                                               'conjunction with the "UID" and '
                                               '"SEQUENCE" property to identify a '
                                               'specific instance of a recurring '
                                               '"VEVENT", "VTODO" or "VJOURNAL" '
                                               'calendar component. The property '
                                               'value is the effective value of '
                                               'the "DTSTART" property of the '
                                               'recurrence instance. Inspired by '
                                               'the RFC 2445 sec. 4.8.4.4',
                                'domain': 'UnionOfEventJournalTimezoneTodo',
                                'domain_of': ['UnionOfEventJournalTimezoneTodo'],
                                'exact_mappings': ['legacy_ncal:recurrenceId'],
                                'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                'multivalued': False,
                                'name': 'recurrenceId',
                                'range': 'RecurrenceIdentifier',
                                'required': False,
                                'slot_uri': 'ncal:recurrenceId',
                                'title': 'recurrenceId'},
               'recurrenceIdDateTime': {'description': 'The date and time of a '
                                                       'recurrence identifier. '
                                                       'Provided to express the '
                                                       'actual value of the '
                                                       'ncal:recurrenceId '
                                                       'property. See '
                                                       'documentation for '
                                                       'ncal:recurrenceId for '
                                                       'details.',
                                        'domain': 'RecurrenceIdentifier',
                                        'domain_of': ['RecurrenceIdentifier'],
                                        'exact_mappings': ['legacy_ncal:recurrenceIdDateTime'],
                                        'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                        'multivalued': False,
                                        'name': 'recurrenceIdDateTime',
                                        'range': 'NcalDateTime',
                                        'required': False,
                                        'slot_uri': 'ncal:recurrenceIdDateTime',
                                        'title': 'recurrenceIdDateTime'},
               'related': {'description': 'To specify the relationship of the '
                                          'alarm trigger with respect to the start '
                                          'or end of the calendar component. '
                                          'Inspired by RFC 2445 4.2.14. The RFC '
                                          'has specified two possible values for '
                                          "this property ('START' and 'END') they "
                                          'have been expressed as instances of the '
                                          'TriggerRelation class.',
                           'domain': 'Trigger',
                           'domain_of': ['Trigger'],
                           'exact_mappings': ['legacy_ncal:related'],
                           'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                           'multivalued': True,
                           'name': 'related',
                           'range': 'TriggerRelation',
                           'required': False,
                           'slot_uri': 'ncal:related',
                           'title': 'related'},
               'relatedToChild': {'description': 'The property is used to '
                                                 'represent a relationship or '
                                                 'reference between one calendar '
                                                 'component and another. Inspired '
                                                 'by RFC 2445 sec. 4.8.4.5. '
                                                 'Originally this property had a '
                                                 'RELTYPE parameter. It has been '
                                                 'decided to introduce three '
                                                 'different properties to express '
                                                 'the values of that parameter. '
                                                 'This property expresses the '
                                                 'RELATED-TO property with '
                                                 'RELTYPE=CHILD parameter.',
                                  'domain': 'UnionOfEventJournalTodo',
                                  'domain_of': ['UnionOfEventJournalTodo'],
                                  'exact_mappings': ['legacy_ncal:relatedToChild'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                  'is_a': 'ncalRelation',
                                  'multivalued': True,
                                  'name': 'relatedToChild',
                                  'range': 'string',
                                  'required': False,
                                  'slot_uri': 'ncal:relatedToChild',
                                  'title': 'relatedToChild'},
               'relatedToParent': {'description': 'The property is used to '
                                                  'represent a relationship or '
                                                  'reference between one calendar '
                                                  'component and another. Inspired '
                                                  'by RFC 2445 sec. 4.8.4.5. '
                                                  'Originally this property had a '
                                                  'RELTYPE parameter. It has been '
                                                  'decided that it is more natural '
                                                  'to introduce three different '
                                                  'properties to express the '
                                                  'values of that parameter. This '
                                                  'property expresses the '
                                                  'RELATED-TO property with no '
                                                  'RELTYPE parameter (the default '
                                                  'value is PARENT), or with '
                                                  'explicit RELTYPE=PARENT '
                                                  'parameter.',
                                   'domain': 'UnionOfEventJournalTodo',
                                   'domain_of': ['UnionOfEventJournalTodo'],
                                   'exact_mappings': ['legacy_ncal:relatedToParent'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                   'is_a': 'ncalRelation',
                                   'multivalued': True,
                                   'name': 'relatedToParent',
                                   'range': 'string',
                                   'required': False,
                                   'slot_uri': 'ncal:relatedToParent',
                                   'title': 'relatedToParent'},
               'relatedToSibling': {'description': 'The property is used to '
                                                   'represent a relationship or '
                                                   'reference between one calendar '
                                                   'component and another. '
                                                   'Inspired by RFC 2445 sec. '
                                                   '4.8.4.5. Originally this '
                                                   'property had a RELTYPE '
                                                   'parameter. It has been decided '
                                                   'that it is more natural to '
                                                   'introduce three different '
                                                   'properties to express the '
                                                   'values of that parameter. This '
                                                   'property expresses the '
                                                   'RELATED-TO property with '
                                                   'RELTYPE=SIBLING parameter.',
                                    'domain': 'UnionOfEventJournalTodo',
                                    'domain_of': ['UnionOfEventJournalTodo'],
                                    'exact_mappings': ['legacy_ncal:relatedToSibling'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                    'is_a': 'ncalRelation',
                                    'multivalued': True,
                                    'name': 'relatedToSibling',
                                    'range': 'string',
                                    'required': False,
                                    'slot_uri': 'ncal:relatedToSibling',
                                    'title': 'relatedToSibling'},
               'repeat': {'description': 'This property defines the number of time '
                                         'the alarm should be repeated, after the '
                                         'initial trigger. Inspired by RFC 2445 '
                                         'sec. 4.8.6.2',
                          'domain': 'Alarm',
                          'domain_of': ['Alarm'],
                          'exact_mappings': ['legacy_ncal:repeat'],
                          'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                          'multivalued': False,
                          'name': 'repeat',
                          'range': 'integer',
                          'required': False,
                          'slot_uri': 'ncal:repeat',
                          'title': 'repeat'},
               'requestStatus': {'description': 'This property defines the status '
                                                'code returned for a scheduling '
                                                'request. Inspired by RFC 2445 '
                                                'sec. 4.8.8.2. Original value of '
                                                'this property was a four-element '
                                                'structure. The RequestStatus '
                                                'class has been introduced to '
                                                'express it. In RFC 2445 this '
                                                'property could have the LANGUAGE '
                                                'parameter. This has been '
                                                'discarded in this ontology. Use '
                                                'xml:lang literals to express it '
                                                'if necessary.',
                                 'domain': 'UnionOfEventFreebusyJournalTodo',
                                 'domain_of': ['UnionOfEventFreebusyJournalTodo'],
                                 'exact_mappings': ['legacy_ncal:requestStatus'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                 'multivalued': False,
                                 'name': 'requestStatus',
                                 'range': 'RequestStatus',
                                 'required': False,
                                 'slot_uri': 'ncal:requestStatus',
                                 'title': 'requestStatus'},
               'requestStatusData': {'description': 'Additional data associated '
                                                    'with a request status. '
                                                    'Inspired by the third part of '
                                                    'the structured value for the '
                                                    'REQUEST-STATUS property '
                                                    'defined in RFC 2445 sec. '
                                                    '4.8.8.2 ("Textual exception '
                                                    'data. For example, the '
                                                    'offending property name and '
                                                    'value or complete property '
                                                    'line")',
                                     'domain': 'RequestStatus',
                                     'domain_of': ['RequestStatus'],
                                     'exact_mappings': ['legacy_ncal:requestStatusData'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                     'multivalued': True,
                                     'name': 'requestStatusData',
                                     'range': 'string',
                                     'required': False,
                                     'slot_uri': 'ncal:requestStatusData',
                                     'title': 'requestStatusData'},
               'resources': {'description': 'Defines the equipment or resources '
                                            'anticipated for an activity specified '
                                            'by a calendar entity. Inspired by RFC '
                                            '2445 sec. 4.8.1.10 with the following '
                                            'reservations:  the LANGUAGE parameter '
                                            'has been discarded. Please use '
                                            'xml:lang literals to express '
                                            'language. For the ALTREP parameter '
                                            'use the resourcesAltRep property. '
                                            'This property specifies multiple '
                                            'resources. The order is not '
                                            'important. it is recommended to '
                                            'introduce a separate triple for each '
                                            'resource.',
                             'domain': 'UnionOfEventTodo',
                             'domain_of': ['UnionOfEventTodo'],
                             'exact_mappings': ['legacy_ncal:resources'],
                             'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                             'multivalued': True,
                             'name': 'resources',
                             'range': 'string',
                             'required': False,
                             'slot_uri': 'ncal:resources',
                             'title': 'resources'},
               'resourcesAltRep': {'description': 'Alternate representation of the '
                                                  'resources needed for an event '
                                                  'or todo. Introduced to cover '
                                                  'the ALTREP parameter of the '
                                                  'resources property. See '
                                                  'documentation for '
                                                  'ncal:resources for details.',
                                   'domain': 'UnionOfEventTodo',
                                   'domain_of': ['UnionOfEventTodo'],
                                   'exact_mappings': ['legacy_ncal:resourcesAltRep'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                   'multivalued': True,
                                   'name': 'resourcesAltRep',
                                   'range': 'Resource',
                                   'required': False,
                                   'slot_uri': 'ncal:resourcesAltRep',
                                   'title': 'resourcesAltRep'},
               'returnStatus': {'description': 'Short return status. Inspired by '
                                               'the first element of the '
                                               'structured value of the '
                                               'REQUEST-STATUS property described '
                                               'in RFC 2445 sec. 4.8.8.2.\n'
                                               '\n'
                                               'The short return status is a '
                                               'PERIOD character (US-ASCII decimal '
                                               '46) separated 3-tuple of integers. '
                                               'For example, "3.1.1". The '
                                               'successive  levels of integers '
                                               'provide for a successive level of '
                                               'status code granularity.\n'
                                               '\n'
                                               'The following are initial classes '
                                               'for the return status code. '
                                               'Individual iCalendar object '
                                               'methods will define specific '
                                               'return status codes for these '
                                               'classes. In addition, other '
                                               'classes for the return status code '
                                               'may be defined using the '
                                               'registration process defined later '
                                               'in this memo.\n'
                                               '\n'
                                               ' 1.xx - Preliminary success. This '
                                               'class of status of status code '
                                               'indicates that the request has '
                                               'request has been initially '
                                               'processed but that completion is '
                                               'pending.\n'
                                               '\n'
                                               '2.xx -Successful. This class of '
                                               'status code indicates that the '
                                               'request was completed successfuly. '
                                               'However, the exact status code can '
                                               'indicate that a fallback has been '
                                               'taken.\n'
                                               '\n'
                                               '3.xx - Client Error. This class of '
                                               'status code indicates that the '
                                               'request was not successful. The '
                                               'error is the result of either a '
                                               'syntax or a semantic error in the '
                                               'client formatted request. Request '
                                               'should not be retried until the '
                                               'condition in the request is '
                                               'corrected.\n'
                                               '\n'
                                               '4.xx - Scheduling Error. This '
                                               'class of status code indicates '
                                               'that the request was not '
                                               'successful. Some sort of error '
                                               'occurred within the  calendaring '
                                               'and scheduling service, not '
                                               'directly related to the request '
                                               'itself.',
                                'domain': 'RequestStatus',
                                'domain_of': ['RequestStatus'],
                                'exact_mappings': ['legacy_ncal:returnStatus'],
                                'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                'multivalued': False,
                                'name': 'returnStatus',
                                'range': 'string',
                                'required': False,
                                'slot_uri': 'ncal:returnStatus',
                                'title': 'returnStatus'},
               'role': {'description': 'To specify the participation role for the '
                                       'calendar user specified by the property. '
                                       'Inspired by the RFC 2445 sec. 4.2.16. '
                                       'Originally this property had a limited '
                                       'vocabulary for values. The terms of that '
                                       'vocabulary have been expressed as '
                                       'instances of the AttendeeRole class.',
                        'domain': 'Attendee',
                        'domain_of': ['Attendee'],
                        'exact_mappings': ['legacy_ncal:role'],
                        'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                        'multivalued': True,
                        'name': 'role',
                        'range': 'AttendeeRole',
                        'required': False,
                        'slot_uri': 'ncal:role',
                        'title': 'role'},
               'rrule': {'description': 'This property defines a rule or repeating '
                                        'pattern for recurring events, to-dos, or '
                                        'time zone definitions. sec. 4.8.5.4',
                         'domain': 'UnionOfTimezoneObservanceEventJournalTimezoneTodo',
                         'domain_of': ['UnionOfTimezoneObservanceEventJournalTimezoneTodo'],
                         'exact_mappings': ['legacy_ncal:rrule'],
                         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                         'multivalued': True,
                         'name': 'rrule',
                         'range': 'RecurrenceRule',
                         'required': False,
                         'slot_uri': 'ncal:rrule',
                         'title': 'rrule'},
               'rsvp': {'description': 'To specify whether there is an expectation '
                                       'of a favor of a reply from the calendar '
                                       'user specified by the property value. '
                                       'Inspired by RFC 2445 sec. 4.2.17',
                        'domain': 'Attendee',
                        'domain_of': ['Attendee'],
                        'exact_mappings': ['legacy_ncal:rsvp'],
                        'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                        'multivalued': False,
                        'name': 'rsvp',
                        'range': 'boolean',
                        'required': False,
                        'slot_uri': 'ncal:rsvp',
                        'title': 'rsvp'},
               'sentBy': {'annotations': {'range_term': {'tag': 'range_term',
                                                         'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
                          'description': 'To specify the calendar user that is '
                                         'acting on behalf of the calendar user '
                                         'specified by the property. Inspired by '
                                         'RFC 2445 sec. 4.2.18. The original data '
                                         'type of this property was a mailto: URI. '
                                         'This has been changed to nco:Contact to '
                                         'promote integration between NCO and '
                                         'NCAL.',
                          'domain': 'AttendeeOrOrganizer',
                          'domain_of': ['AttendeeOrOrganizer'],
                          'exact_mappings': ['legacy_ncal:sentBy'],
                          'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                          'multivalued': True,
                          'name': 'sentBy',
                          'range': 'Resource',
                          'required': False,
                          'slot_uri': 'ncal:sentBy',
                          'title': 'sentBy'},
               'sequence': {'description': 'This property defines the revision '
                                           'sequence number of the calendar '
                                           'component within a sequence of '
                                           'revisions. Inspired by RFC 2445 sec. '
                                           '4.8.7.4',
                            'domain': 'UnionOfEventJournalTodo',
                            'domain_of': ['UnionOfEventJournalTodo'],
                            'exact_mappings': ['legacy_ncal:sequence'],
                            'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                            'multivalued': False,
                            'name': 'sequence',
                            'range': 'integer',
                            'required': False,
                            'slot_uri': 'ncal:sequence',
                            'title': 'sequence'},
               'standard': {'description': 'Links the timezone with the standard '
                                           'timezone observance. This property has '
                                           'no direct equivalent in the RFC 2445. '
                                           'It has been inspired by the structure '
                                           'of the Vtimezone component defined in '
                                           'sec.4.6.5',
                            'domain': 'Timezone',
                            'domain_of': ['Timezone'],
                            'exact_mappings': ['legacy_ncal:standard'],
                            'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                            'multivalued': False,
                            'name': 'standard',
                            'range': 'TimezoneObservance',
                            'required': False,
                            'slot_uri': 'ncal:standard',
                            'title': 'standard'},
               'statusDescription': {'description': 'Longer return status '
                                                    'description. Inspired by the '
                                                    'second part of the structured '
                                                    'value of the REQUEST-STATUS '
                                                    'property defined in RFC 2445 '
                                                    'sec. 4.8.8.2',
                                     'domain': 'RequestStatus',
                                     'domain_of': ['RequestStatus'],
                                     'exact_mappings': ['legacy_ncal:statusDescription'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                     'multivalued': False,
                                     'name': 'statusDescription',
                                     'range': 'string',
                                     'required': False,
                                     'slot_uri': 'ncal:statusDescription',
                                     'title': 'statusDescription'},
               'summary': {'description': 'Defines a short summary or subject for '
                                          'the calendar component. Inspired by RFC '
                                          '2445 sec 4.8.1.12 with the following '
                                          'reservations: the LANGUAGE parameter '
                                          'has been discarded. Please use xml:lang '
                                          'literals to express language. For the '
                                          'ALTREP parameter use the summaryAltRep '
                                          'property.',
                           'domain': 'UnionOfAlarmEventJournalTodo',
                           'domain_of': ['UnionOfAlarmEventJournalTodo'],
                           'exact_mappings': ['legacy_ncal:summary'],
                           'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                           'multivalued': True,
                           'name': 'summary',
                           'range': 'string',
                           'required': False,
                           'slot_uri': 'ncal:summary',
                           'title': 'summary'},
               'summaryAltRep': {'description': 'Alternate representation of the '
                                                'comment. Introduced to cover \n'
                                                'the ALTREP parameter of the '
                                                'SUMMARY property. See \n'
                                                'documentation of ncal:summary for '
                                                'details.',
                                 'domain': 'UnionOfAlarmEventJournalTodo',
                                 'domain_of': ['UnionOfAlarmEventJournalTodo'],
                                 'exact_mappings': ['legacy_ncal:summaryAltRep'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                 'multivalued': True,
                                 'name': 'summaryAltRep',
                                 'range': 'Resource',
                                 'required': False,
                                 'slot_uri': 'ncal:summaryAltRep',
                                 'title': 'summaryAltRep'},
               'todoStatus': {'description': 'Defines the overall status or '
                                             'confirmation for a todo. Based on '
                                             'the STATUS property defined in RFC '
                                             '2445 sec. 4.8.1.11.',
                              'domain': 'Todo',
                              'domain_of': ['Todo'],
                              'exact_mappings': ['legacy_ncal:todoStatus'],
                              'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                              'multivalued': False,
                              'name': 'todoStatus',
                              'range': 'TodoStatus',
                              'required': False,
                              'slot_uri': 'ncal:todoStatus',
                              'title': 'status'},
               'transp': {'description': 'Defines whether an event is transparent '
                                         'or not  to busy time searches. Inspired '
                                         'by RFC 2445 sec.4.8.2.7. Values for this '
                                         'property can be chosen from a limited '
                                         'vocabulary. To express this a '
                                         'TimeTransparency class has been '
                                         'introduced.',
                          'domain': 'Event',
                          'domain_of': ['Event'],
                          'exact_mappings': ['legacy_ncal:transp'],
                          'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                          'multivalued': False,
                          'name': 'transp',
                          'range': 'TimeTransparency',
                          'required': False,
                          'slot_uri': 'ncal:transp',
                          'title': 'transp'},
               'trigger': {'description': 'This property specifies when an alarm '
                                          'will trigger. Inspired by RFC 2445 sec. '
                                          '4.8.6.3 Originally the value of this '
                                          'property could accept two types : '
                                          'duration and date-time. To express this '
                                          'fact a Trigger class has been '
                                          'introduced. It also has a related '
                                          'property to account for the RELATED '
                                          'parameter.',
                           'domain': 'UnionOfAlarmEventTodo',
                           'domain_of': ['UnionOfAlarmEventTodo'],
                           'exact_mappings': ['legacy_ncal:trigger'],
                           'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                           'multivalued': True,
                           'name': 'trigger',
                           'range': 'Trigger',
                           'required': False,
                           'slot_uri': 'ncal:trigger',
                           'title': 'trigger'},
               'triggerDateTime': {'description': 'The exact date and time of the '
                                                  'trigger. This property has been '
                                                  'created to express the '
                                                  'VALUE=DATE, and VALUE=DATE-TIME '
                                                  'parameters of the TRIGGER '
                                                  'property. See the documentation '
                                                  'for ncal:trigger for more '
                                                  'details',
                                   'domain': 'Trigger',
                                   'domain_of': ['Trigger'],
                                   'exact_mappings': ['legacy_ncal:triggerDateTime'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                   'multivalued': False,
                                   'name': 'triggerDateTime',
                                   'range': 'datetime',
                                   'required': False,
                                   'slot_uri': 'ncal:triggerDateTime',
                                   'title': 'triggerDateTime'},
               'triggerDuration': {'description': 'The duration of a trigger. This '
                                                  'property has been created to '
                                                  'express the VALUE=DURATION '
                                                  'parameter of the TRIGGER '
                                                  'property. See documentation for '
                                                  'ncal:trigger for more details.',
                                   'domain': 'Trigger',
                                   'domain_of': ['Trigger'],
                                   'exact_mappings': ['legacy_ncal:triggerDuration'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                   'multivalued': False,
                                   'name': 'triggerDuration',
                                   'range': 'xsdDuration',
                                   'required': False,
                                   'slot_uri': 'ncal:triggerDuration',
                                   'title': 'triggerDuration'},
               'tzid': {'description': 'This property specifies the text value '
                                       'that uniquely identifies the "VTIMEZONE" '
                                       'calendar component. Inspired by RFC 2445 '
                                       'sec 4.8.3.1',
                        'domain': 'Timezone',
                        'domain_of': ['Timezone'],
                        'exact_mappings': ['legacy_ncal:tzid'],
                        'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                        'multivalued': False,
                        'name': 'tzid',
                        'range': 'string',
                        'required': False,
                        'slot_uri': 'ncal:tzid',
                        'title': 'tzid'},
               'tzname': {'description': 'Specifies the customary designation for '
                                         'a timezone description. Inspired by RFC '
                                         '2445 sec. 4.8.3.2 The LANGUAGE parameter '
                                         'has been discarded. Please xml:lang '
                                         'literals to express languages. Original '
                                         'specification for the domain of this '
                                         'property stated that it must appear '
                                         'within the timezone component. In this '
                                         'ontology the TimezoneObservance class '
                                         'has been itroduced to clarify this '
                                         'specification.',
                          'domain': 'TimezoneObservance',
                          'domain_of': ['TimezoneObservance'],
                          'exact_mappings': ['legacy_ncal:tzname'],
                          'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                          'multivalued': True,
                          'name': 'tzname',
                          'range': 'string',
                          'required': False,
                          'slot_uri': 'ncal:tzname',
                          'title': 'tzname'},
               'tzoffsetfrom': {'description': 'This property specifies the offset '
                                               'which is in use prior to this time '
                                               'zone observance. Inspired by RFC '
                                               '2445 sec. 4.8.3.3. The original '
                                               'domain was underspecified. It said '
                                               'that this property must appear '
                                               'within a Timezone component. In '
                                               'this ontology a TimezoneObservance '
                                               'class has been introduced to '
                                               'clarify this specification. The '
                                               'original range was UTC-OFFSET. '
                                               'There is no equivalent among the '
                                               'XSD datatypes so plain string was '
                                               'chosen.',
                                'domain': 'TimezoneObservance',
                                'domain_of': ['TimezoneObservance'],
                                'exact_mappings': ['legacy_ncal:tzoffsetfrom'],
                                'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                                'multivalued': False,
                                'name': 'tzoffsetfrom',
                                'range': 'string',
                                'required': False,
                                'slot_uri': 'ncal:tzoffsetfrom',
                                'title': 'tzoffsetfrom'},
               'tzoffsetto': {'description': 'This property specifies the offset '
                                             'which is in use in this time zone '
                                             'observance. nspired by RFC 2445 sec. '
                                             '4.8.3.4. The original domain was '
                                             'underspecified. It said that this '
                                             'property must appear within a '
                                             'Timezone component. In this ontology '
                                             'a TimezoneObservance class has been '
                                             'introduced to clarify this '
                                             'specification. The original range '
                                             'was UTC-OFFSET. There is no '
                                             'equivalent among the XSD datatypes '
                                             'so plain string was chosen.',
                              'domain': 'TimezoneObservance',
                              'domain_of': ['TimezoneObservance'],
                              'exact_mappings': ['legacy_ncal:tzoffsetto'],
                              'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                              'multivalued': False,
                              'name': 'tzoffsetto',
                              'range': 'string',
                              'required': False,
                              'slot_uri': 'ncal:tzoffsetto',
                              'title': 'tzoffsetto'},
               'tzurl': {'description': 'The TZURL provides a means for a '
                                        'VTIMEZONE component to point to a network '
                                        'location that can be used to retrieve an '
                                        'up-to- date version of itself. Inspired '
                                        'by RFC 2445 sec. 4.8.3.5. Originally the '
                                        'range of this property had been specified '
                                        'as URI.',
                         'domain': 'Timezone',
                         'domain_of': ['Timezone'],
                         'exact_mappings': ['legacy_ncal:tzurl'],
                         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                         'multivalued': True,
                         'name': 'tzurl',
                         'range': 'Resource',
                         'required': False,
                         'slot_uri': 'ncal:tzurl',
                         'title': 'tzurl'},
               'uid': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#identifier'],
                       'description': 'This property defines the persistent, '
                                      'globally unique identifier for the calendar '
                                      'component. Inspired by the RFC 2445 sec '
                                      '4.8.4.7',
                       'domain': 'UnionOfEventFreebusyJournalTodo',
                       'domain_of': ['UnionOfEventFreebusyJournalTodo'],
                       'exact_mappings': ['legacy_ncal:uid'],
                       'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                       'multivalued': False,
                       'name': 'uid',
                       'range': 'string',
                       'required': False,
                       'slot_uri': 'ncal:uid',
                       'title': 'uid'},
               'until': {'description': 'The UNTIL rule part defines a date-time '
                                        'value which bounds the recurrence rule in '
                                        'an inclusive manner. If the value '
                                        'specified by UNTIL is synchronized with '
                                        'the specified recurrence, this date or '
                                        'date-time becomes the last instance of '
                                        'the recurrence. If specified as a '
                                        'date-time value, then it MUST be '
                                        'specified in an UTC time format. If not '
                                        'present, and the COUNT rule part is also '
                                        'not present, the RRULE is considered to '
                                        'repeat forever.',
                         'domain': 'RecurrenceRule',
                         'domain_of': ['RecurrenceRule'],
                         'exact_mappings': ['legacy_ncal:until'],
                         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                         'multivalued': True,
                         'name': 'until',
                         'range': 'datetime',
                         'required': False,
                         'slot_uri': 'ncal:until',
                         'title': 'until'},
               'url': {'description': 'This property defines a Uniform Resource '
                                      'Locator (URL) associated with the iCalendar '
                                      'object. Inspired by the RFC 2445 sec. '
                                      '4.8.4.6. Original range had been specified '
                                      'as URI.',
                       'domain': 'UnionOfEventFreebusyJournalTodo',
                       'domain_of': ['UnionOfEventFreebusyJournalTodo'],
                       'exact_mappings': ['legacy_ncal:url'],
                       'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                       'multivalued': False,
                       'name': 'url',
                       'range': 'Resource',
                       'required': False,
                       'slot_uri': 'ncal:url',
                       'title': 'url'},
               'version': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#generatorOption'],
                           'description': 'This property specifies the identifier '
                                          'corresponding to the highest version '
                                          'number or the minimum and maximum range '
                                          'of the iCalendar specification that is '
                                          'required in order to interpret the '
                                          'iCalendar object. Defined in RFC 2445 '
                                          'sec. 4.7.4',
                           'domain': 'Calendar',
                           'domain_of': ['Calendar'],
                           'exact_mappings': ['legacy_ncal:version'],
                           'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                           'multivalued': True,
                           'name': 'version',
                           'range': 'string',
                           'required': False,
                           'slot_uri': 'ncal:version',
                           'title': 'version'},
               'wkst': {'description': "The day that's counted as the start of the "
                                       'week. It is used to disambiguate the '
                                       'byweekno rule. Defined in RFC 2445 sec. '
                                       '4.3.10',
                        'domain': 'RecurrenceRule',
                        'domain_of': ['RecurrenceRule'],
                        'exact_mappings': ['legacy_ncal:wkst'],
                        'from_schema': 'https://w3id.org/semanticdesktop/ncal',
                        'multivalued': False,
                        'name': 'wkst',
                        'range': 'Weekday',
                        'required': False,
                        'slot_uri': 'ncal:wkst',
                        'title': 'wkst'}},
     'source': 'https://sources.debian.org/data/main/s/shared-desktop-ontologies/0.11.0-1/ncal/ncal.trig.in',
     'source_file': 'src/semanticdesktop/schema/ncal.yaml',
     'title': 'NCAL vocabulary',
     'version': '0.1.0'} )

class AccessClassificationEnum(str, Enum):
    """
    Individuals of the class AccessClassification.
    """
    confidentialClassification = "confidentialClassification"
    """
    The source gives no description.
    """
    privateClassification = "privateClassification"
    """
    The source gives no description.
    """
    publicClassification = "publicClassification"
    """
    The source gives no description.
    """


class AlarmActionEnum(str, Enum):
    """
    Individuals of the class AlarmAction.
    """
    audioAction = "audioAction"
    """
    The source gives no description.
    """
    displayAction = "displayAction"
    """
    The source gives no description.
    """
    emailAction = "emailAction"
    """
    The source gives no description.
    """
    procedureAction = "procedureAction"
    """
    The source gives no description.
    """


class AttachmentEncodingEnum(str, Enum):
    """
    Individuals of the class AttachmentEncoding.
    """
    _8bitEncoding = "_8bitEncoding"
    """
    The source gives no description.
    """
    base64Encoding = "base64Encoding"
    """
    The source gives no description.
    """


class AttendeeRoleEnum(str, Enum):
    """
    Individuals of the class AttendeeRole.
    """
    chairRole = "chairRole"
    """
    The source gives no description.
    """
    nonParticipantRole = "nonParticipantRole"
    """
    The source gives no description.
    """
    optParticipantRole = "optParticipantRole"
    """
    The source gives no description.
    """
    reqParticipantRole = "reqParticipantRole"
    """
    The source gives no description.
    """


class CalendarScaleEnum(str, Enum):
    """
    Individuals of the class CalendarScale.
    """
    gregorianCalendarScale = "gregorianCalendarScale"
    """
    The source gives no description.
    """


class CalendarUserTypeEnum(str, Enum):
    """
    Individuals of the class CalendarUserType.
    """
    groupUserType = "groupUserType"
    """
    The source gives no description.
    """
    individualUserType = "individualUserType"
    """
    The source gives no description.
    """
    resourceUserType = "resourceUserType"
    """
    The source gives no description.
    """
    roomUserType = "roomUserType"
    """
    The source gives no description.
    """
    unknownUserType = "unknownUserType"
    """
    The source gives no description.
    """


class EventStatusEnum(str, Enum):
    """
    Individuals of the class EventStatus.
    """
    cancelledEventStatus = "cancelledEventStatus"
    """
    The source gives no description.
    """
    confirmedStatus = "confirmedStatus"
    """
    The source gives no description.
    """
    tentativeStatus = "tentativeStatus"
    """
    The source gives no description.
    """


class FreebusyTypeEnum(str, Enum):
    """
    Individuals of the class FreebusyType.
    """
    busyFreebusyType = "busyFreebusyType"
    """
    The source gives no description.
    """
    busyTentativeFreebusyType = "busyTentativeFreebusyType"
    """
    The source gives no description.
    """
    busyUnavailableFreebusyType = "busyUnavailableFreebusyType"
    """
    The source gives no description.
    """
    freeFreebusyType = "freeFreebusyType"
    """
    The source gives no description.
    """


class JournalStatusEnum(str, Enum):
    """
    Individuals of the class JournalStatus.
    """
    cancelledJournalStatus = "cancelledJournalStatus"
    """
    The source gives no description.
    """
    draftStatus = "draftStatus"
    """
    The source gives no description.
    """
    finalStatus = "finalStatus"
    """
    The source gives no description.
    """


class ParticipationStatusEnum(str, Enum):
    """
    Individuals of the class ParticipationStatus.
    """
    acceptedParticipationStatus = "acceptedParticipationStatus"
    """
    The source gives no description.
    """
    completedParticipationStatus = "completedParticipationStatus"
    """
    The source gives no description.
    """
    declinedParticipationStatus = "declinedParticipationStatus"
    """
    The source gives no description.
    """
    delegatedParticipationStatus = "delegatedParticipationStatus"
    """
    The source gives no description.
    """
    inProcessParticipationStatus = "inProcessParticipationStatus"
    """
    The source gives no description.
    """
    needsActionParticipationStatus = "needsActionParticipationStatus"
    """
    The source gives no description.
    """
    tentativeParticipationStatus = "tentativeParticipationStatus"
    """
    The source gives no description.
    """


class RecurrenceFrequencyEnum(str, Enum):
    """
    Individuals of the class RecurrenceFrequency.
    """
    daily = "daily"
    """
    The source gives no description.
    """
    hourly = "hourly"
    """
    The source gives no description.
    """
    minutely = "minutely"
    """
    The source gives no description.
    """
    monthly = "monthly"
    """
    The source gives no description.
    """
    secondly = "secondly"
    """
    The source gives no description.
    """
    weekly = "weekly"
    """
    The source gives no description.
    """
    yearly = "yearly"
    """
    The source gives no description.
    """


class RecurrenceIdentifierRangeEnum(str, Enum):
    """
    Individuals of the class RecurrenceIdentifierRange.
    """
    thisAndFutureRange = "thisAndFutureRange"
    """
    The source gives no description.
    """
    thisAndPriorRange = "thisAndPriorRange"
    """
    The source gives no description.
    """


class TimeTransparencyEnum(str, Enum):
    """
    Individuals of the class TimeTransparency.
    """
    opaqueTransparency = "opaqueTransparency"
    """
    The source gives no description.
    """
    transparentTransparency = "transparentTransparency"
    """
    The source gives no description.
    """


class TodoStatusEnum(str, Enum):
    """
    Individuals of the class TodoStatus.
    """
    cancelledTodoStatus = "cancelledTodoStatus"
    """
    The source gives no description.
    """
    completedStatus = "completedStatus"
    """
    The source gives no description.
    """
    inProcessStatus = "inProcessStatus"
    """
    The source gives no description.
    """
    needsActionStatus = "needsActionStatus"
    """
    The source gives no description.
    """


class TriggerRelationEnum(str, Enum):
    """
    Individuals of the class TriggerRelation.
    """
    endTriggerRelation = "endTriggerRelation"
    """
    The source gives no description.
    """
    startTriggerRelation = "startTriggerRelation"
    """
    The source gives no description.
    """


class WeekdayEnum(str, Enum):
    """
    Individuals of the class Weekday.
    """
    friday = "friday"
    """
    The source gives no description.
    """
    monday = "monday"
    """
    The source gives no description.
    """
    saturday = "saturday"
    """
    The source gives no description.
    """
    sunday = "sunday"
    """
    The source gives no description.
    """
    thursday = "thursday"
    """
    The source gives no description.
    """
    tuesday = "tuesday"
    """
    The source gives no description.
    """
    wednesday = "wednesday"
    """
    The source gives no description.
    """



class Resource(ConfiguredBaseModel):
    """
    Anything that has an identifier; the root of every module.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'rdfs:Resource',
         'description': 'Anything that has an identifier; the root of every module.',
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'name': 'Resource',
         'slots': ['id'],
         'tree_root': True})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Resource',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class AccessClassification(Resource):
    """
    Access classification of a calendar component. Introduced to express 
    the set of values for the ncal:class property. The user may use instances
    provided with this ontology or create his/her own with desired semantics.
    See the documentation of ncal:class for details.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:AccessClassification',
         'description': 'Access classification of a calendar component. Introduced to '
                        'express \n'
                        'the set of values for the ncal:class property. The user may '
                        'use instances\n'
                        'provided with this ontology or create his/her own with '
                        'desired semantics.\n'
                        'See the documentation of ncal:class for details.',
         'exact_mappings': ['legacy_ncal:AccessClassification'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'Resource',
         'name': 'AccessClassification',
         'title': 'AccessClassification'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'AccessClassification',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class AlarmAction(Resource):
    """
    Action to be performed on alarm. This class has been introduced to express the limited set of values of the ncal:action property. Please refer to the documentation of ncal:action for details.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:AlarmAction',
         'description': 'Action to be performed on alarm. This class has been '
                        'introduced to express the limited set of values of the '
                        'ncal:action property. Please refer to the documentation of '
                        'ncal:action for details.',
         'exact_mappings': ['legacy_ncal:AlarmAction'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'Resource',
         'name': 'AlarmAction',
         'title': 'AlarmAction'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'AlarmAction',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Attachment(Resource):
    """
    An object attached to a calendar entity. This class has been introduced to serve as a structured value of the ncal:attach property. See the documentation of ncal:attach for details.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nfo#Attachment'],
         'class_uri': 'ncal:Attachment',
         'description': 'An object attached to a calendar entity. This class has been '
                        'introduced to serve as a structured value of the ncal:attach '
                        'property. See the documentation of ncal:attach for details.',
         'exact_mappings': ['legacy_ncal:Attachment'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'Resource',
         'name': 'Attachment',
         'slots': ['attachmentContent', 'attachmentUri', 'encoding', 'fmttype'],
         'title': 'Attachment'})

    attachmentContent: Optional[list[str]] = Field(default=None, title="attachmentContent", description="""The uri of the attachment. Created to express the actual value of the ATTACH property defined in RFC 2445 sec. 4.8.1.1. This property expresses the BINARY datatype of that property. see ncal:attachmentUri for the URI datatype.""", json_schema_extra = { "linkml_meta": {'description': 'The uri of the attachment. Created to express the actual '
                        'value of the ATTACH property defined in RFC 2445 sec. '
                        '4.8.1.1. This property expresses the BINARY datatype of that '
                        'property. see ncal:attachmentUri for the URI datatype.',
         'domain': 'Attachment',
         'domain_of': ['Attachment'],
         'exact_mappings': ['legacy_ncal:attachmentContent'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'attachmentContent',
         'owner': 'Attachment',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:attachmentContent',
         'title': 'attachmentContent'} })
    attachmentUri: Optional[str] = Field(default=None, title="attachmentUri", description="""The uri of the attachment. Created to express the actual value of the ATTACH property defined in RFC 2445 sec. 4.8.1.1. This property expresses the default URI datatype of that property. see ncal:attachmentContents for the BINARY datatype.""", json_schema_extra = { "linkml_meta": {'description': 'The uri of the attachment. Created to express the actual '
                        'value of the ATTACH property defined in RFC 2445 sec. '
                        '4.8.1.1. This property expresses the default URI datatype of '
                        'that property. see ncal:attachmentContents for the BINARY '
                        'datatype.',
         'domain': 'Attachment',
         'domain_of': ['Attachment'],
         'exact_mappings': ['legacy_ncal:attachmentUri'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'attachmentUri',
         'owner': 'Attachment',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:attachmentUri',
         'title': 'attachmentUri'} })
    encoding: Optional[str] = Field(default=None, title="encoding", description="""To specify an alternate inline encoding for the property value. Inspired by RFC 2445 sec. 4.2.7. Originally this property had a limited vocabulary. ('8BIT' and 'BASE64'). The terms of this vocabulary have been expressed as instances of the AttachmentEncoding class""", json_schema_extra = { "linkml_meta": {'description': 'To specify an alternate inline encoding for the property '
                        'value. Inspired by RFC 2445 sec. 4.2.7. Originally this '
                        "property had a limited vocabulary. ('8BIT' and 'BASE64'). The "
                        'terms of this vocabulary have been expressed as instances of '
                        'the AttachmentEncoding class',
         'domain': 'Attachment',
         'domain_of': ['Attachment'],
         'exact_mappings': ['legacy_ncal:encoding'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'encoding',
         'owner': 'Attachment',
         'range': 'AttachmentEncoding',
         'required': False,
         'slot_uri': 'ncal:encoding',
         'title': 'encoding'} })
    fmttype: Optional[str] = Field(default=None, title="fmttype", description="""To specify the content type of a referenced object. Inspired by RFC 2445 sec. 4.2.8. The value of this property should be an IANA-registered content type (e.g. application/binary)""", json_schema_extra = { "linkml_meta": {'description': 'To specify the content type of a referenced object. Inspired '
                        'by RFC 2445 sec. 4.2.8. The value of this property should be '
                        'an IANA-registered content type (e.g. application/binary)',
         'domain': 'Attachment',
         'domain_of': ['Attachment'],
         'exact_mappings': ['legacy_ncal:fmttype'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'fmttype',
         'owner': 'Attachment',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:fmttype',
         'title': 'fmttype'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Attachment',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class AttachmentEncoding(Resource):
    """
    Attachment encoding. This class has been introduced to express the limited vocabulary of values for the ncal:encoding property. See the documentation of ncal:encoding for details.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:AttachmentEncoding',
         'description': 'Attachment encoding. This class has been introduced to '
                        'express the limited vocabulary of values for the '
                        'ncal:encoding property. See the documentation of '
                        'ncal:encoding for details.',
         'exact_mappings': ['legacy_ncal:AttachmentEncoding'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'Resource',
         'name': 'AttachmentEncoding',
         'title': 'AttachmentEncoding'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'AttachmentEncoding',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class AttendeeOrOrganizer(Resource):
    """
    A common superclass for ncal:Attendee and ncal:Organizer.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:AttendeeOrOrganizer',
         'description': 'A common superclass for ncal:Attendee and ncal:Organizer.',
         'exact_mappings': ['legacy_ncal:AttendeeOrOrganizer'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'Resource',
         'name': 'AttendeeOrOrganizer',
         'slots': ['dir', 'involvedContact', 'sentBy'],
         'title': 'AttendeeOrOrganizer'})

    dir: Optional[list[str]] = Field(default=None, title="dir", description="""Specifies a reference to a directory entry associated with the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.6. Originally the data type of the value of this parameter was URI (Usually an LDAP URI). This has been expressed as rdfs:resource.""", json_schema_extra = { "linkml_meta": {'description': 'Specifies a reference to a directory entry associated with '
                        'the calendar user specified by the property. Inspired by RFC '
                        '2445 sec. 4.2.6. Originally the data type of the value of '
                        'this parameter was URI (Usually an LDAP URI). This has been '
                        'expressed as rdfs:resource.',
         'domain': 'AttendeeOrOrganizer',
         'domain_of': ['AttendeeOrOrganizer'],
         'exact_mappings': ['legacy_ncal:dir'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'dir',
         'owner': 'AttendeeOrOrganizer',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:dir',
         'title': 'dir'} })
    involvedContact: Optional[list[str]] = Field(default=None, title="involvedContact", description="""A contact of the Attendee or the organizer involved in an event or other calendar entity. This property has been introduced to express the actual value of the ATTENDEE and ORGANIZER properties. The contact will also represent the CN parameter of those properties. See documentation of ncal:attendee or ncal:organizer for more details.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'description': 'A contact of the Attendee or the organizer involved in an '
                        'event or other calendar entity. This property has been '
                        'introduced to express the actual value of the ATTENDEE and '
                        'ORGANIZER properties. The contact will also represent the CN '
                        'parameter of those properties. See documentation of '
                        'ncal:attendee or ncal:organizer for more details.',
         'domain': 'AttendeeOrOrganizer',
         'domain_of': ['AttendeeOrOrganizer'],
         'exact_mappings': ['legacy_ncal:involvedContact'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'involvedContact',
         'owner': 'AttendeeOrOrganizer',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:involvedContact',
         'title': 'involvedContact'} })
    sentBy: Optional[list[str]] = Field(default=None, title="sentBy", description="""To specify the calendar user that is acting on behalf of the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.18. The original data type of this property was a mailto: URI. This has been changed to nco:Contact to promote integration between NCO and NCAL.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'description': 'To specify the calendar user that is acting on behalf of the '
                        'calendar user specified by the property. Inspired by RFC 2445 '
                        'sec. 4.2.18. The original data type of this property was a '
                        'mailto: URI. This has been changed to nco:Contact to promote '
                        'integration between NCO and NCAL.',
         'domain': 'AttendeeOrOrganizer',
         'domain_of': ['AttendeeOrOrganizer'],
         'exact_mappings': ['legacy_ncal:sentBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'sentBy',
         'owner': 'AttendeeOrOrganizer',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:sentBy',
         'title': 'sentBy'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'AttendeeOrOrganizer',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Attendee(AttendeeOrOrganizer):
    """
    An attendee of an event. This class has been introduced to serve as the range for ncal:attendee property. See documentation of ncal:attendee for details.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:Attendee',
         'description': 'An attendee of an event. This class has been introduced to '
                        'serve as the range for ncal:attendee property. See '
                        'documentation of ncal:attendee for details.',
         'exact_mappings': ['legacy_ncal:Attendee'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'AttendeeOrOrganizer',
         'name': 'Attendee',
         'slots': ['cutype',
                   'delegatedFrom',
                   'delegatedTo',
                   'member',
                   'partstat',
                   'role',
                   'rsvp'],
         'title': 'Attendee'})

    cutype: Optional[list[str]] = Field(default=None, title="cutype", description="""To specify the type of calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.3. This parameter has a limited vocabulary. The terms that may serve as values for this property have been expressed as instances of CalendarUserType class. The user may use instances provided with this ontology or create his own.""", json_schema_extra = { "linkml_meta": {'description': 'To specify the type of calendar user specified by the '
                        'property. Inspired by RFC 2445 sec. 4.2.3. This parameter has '
                        'a limited vocabulary. The terms that may serve as values for '
                        'this property have been expressed as instances of '
                        'CalendarUserType class. The user may use instances provided '
                        'with this ontology or create his own.',
         'domain': 'Attendee',
         'domain_of': ['Attendee'],
         'exact_mappings': ['legacy_ncal:cutype'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'cutype',
         'owner': 'Attendee',
         'range': 'CalendarUserType',
         'required': False,
         'slot_uri': 'ncal:cutype',
         'title': 'cutype'} })
    delegatedFrom: Optional[list[str]] = Field(default=None, title="delegatedFrom", description="""To specify the calendar users that have delegated their participation to the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.4. Originally the value type for this property was CAL-ADDRESS. This has been expressed as nco:Contact to promote integration between NCAL and NCO.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'description': 'To specify the calendar users that have delegated their '
                        'participation to the calendar user specified by the property. '
                        'Inspired by RFC 2445 sec. 4.2.4. Originally the value type '
                        'for this property was CAL-ADDRESS. This has been expressed as '
                        'nco:Contact to promote integration between NCAL and NCO.',
         'domain': 'Attendee',
         'domain_of': ['Attendee'],
         'exact_mappings': ['legacy_ncal:delegatedFrom'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'delegatedFrom',
         'owner': 'Attendee',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:delegatedFrom',
         'title': 'delegatedFrom'} })
    delegatedTo: Optional[list[str]] = Field(default=None, title="delegatedTo", description="""To specify the calendar users to whom the calendar user specified by the property has delegated participation. Inspired by RFC 2445 sec. 4.2.5. Originally the value type for this parameter was CAL-ADDRESS. This has been expressed as nco:Contact to promote integration between NCAL and NCO.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'description': 'To specify the calendar users to whom the calendar user '
                        'specified by the property has delegated participation. '
                        'Inspired by RFC 2445 sec. 4.2.5. Originally the value type '
                        'for this parameter was CAL-ADDRESS. This has been expressed '
                        'as nco:Contact to promote integration between NCAL and NCO.',
         'domain': 'Attendee',
         'domain_of': ['Attendee'],
         'exact_mappings': ['legacy_ncal:delegatedTo'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'delegatedTo',
         'owner': 'Attendee',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:delegatedTo',
         'title': 'delegatedTo'} })
    member: Optional[list[str]] = Field(default=None, title="member", description="""To specify the group or list membership of the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.11. Originally this parameter had a value type of CAL-ADDRESS. This has been expressed as nco:Contact to promote integration between NCAL and NCO""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'description': 'To specify the group or list membership of the calendar user '
                        'specified by the property. Inspired by RFC 2445 sec. 4.2.11. '
                        'Originally this parameter had a value type of CAL-ADDRESS. '
                        'This has been expressed as nco:Contact to promote integration '
                        'between NCAL and NCO',
         'domain': 'Attendee',
         'domain_of': ['Attendee'],
         'exact_mappings': ['legacy_ncal:member'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'member',
         'owner': 'Attendee',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:member',
         'title': 'member'} })
    partstat: Optional[list[str]] = Field(default=None, title="partstat", description="""To specify the participation status for the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.12. Originally this parameter had three sets of allowed values. Which set applied to a particular case - depended on the type of calendar entity this parameter occured in. (event, todo, journal entry). This would be awkward to model in RDF so a single ParticipationStatus class has been introduced. Terms of the values vocabulary are expressed as instances of this class. Users are advised to pay attention which instances they use.""", json_schema_extra = { "linkml_meta": {'description': 'To specify the participation status for the calendar user '
                        'specified by the property. Inspired by RFC 2445 sec. 4.2.12. '
                        'Originally this parameter had three sets of allowed values. '
                        'Which set applied to a particular case - depended on the type '
                        'of calendar entity this parameter occured in. (event, todo, '
                        'journal entry). This would be awkward to model in RDF so a '
                        'single ParticipationStatus class has been introduced. Terms '
                        'of the values vocabulary are expressed as instances of this '
                        'class. Users are advised to pay attention which instances '
                        'they use.',
         'domain': 'Attendee',
         'domain_of': ['Attendee'],
         'exact_mappings': ['legacy_ncal:partstat'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'partstat',
         'owner': 'Attendee',
         'range': 'ParticipationStatus',
         'required': False,
         'slot_uri': 'ncal:partstat',
         'title': 'partstat'} })
    role: Optional[list[str]] = Field(default=None, title="role", description="""To specify the participation role for the calendar user specified by the property. Inspired by the RFC 2445 sec. 4.2.16. Originally this property had a limited vocabulary for values. The terms of that vocabulary have been expressed as instances of the AttendeeRole class.""", json_schema_extra = { "linkml_meta": {'description': 'To specify the participation role for the calendar user '
                        'specified by the property. Inspired by the RFC 2445 sec. '
                        '4.2.16. Originally this property had a limited vocabulary for '
                        'values. The terms of that vocabulary have been expressed as '
                        'instances of the AttendeeRole class.',
         'domain': 'Attendee',
         'domain_of': ['Attendee'],
         'exact_mappings': ['legacy_ncal:role'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'role',
         'owner': 'Attendee',
         'range': 'AttendeeRole',
         'required': False,
         'slot_uri': 'ncal:role',
         'title': 'role'} })
    rsvp: Optional[bool] = Field(default=None, title="rsvp", description="""To specify whether there is an expectation of a favor of a reply from the calendar user specified by the property value. Inspired by RFC 2445 sec. 4.2.17""", json_schema_extra = { "linkml_meta": {'description': 'To specify whether there is an expectation of a favor of a '
                        'reply from the calendar user specified by the property value. '
                        'Inspired by RFC 2445 sec. 4.2.17',
         'domain': 'Attendee',
         'domain_of': ['Attendee'],
         'exact_mappings': ['legacy_ncal:rsvp'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'rsvp',
         'owner': 'Attendee',
         'range': 'boolean',
         'required': False,
         'slot_uri': 'ncal:rsvp',
         'title': 'rsvp'} })
    dir: Optional[list[str]] = Field(default=None, title="dir", description="""Specifies a reference to a directory entry associated with the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.6. Originally the data type of the value of this parameter was URI (Usually an LDAP URI). This has been expressed as rdfs:resource.""", json_schema_extra = { "linkml_meta": {'description': 'Specifies a reference to a directory entry associated with '
                        'the calendar user specified by the property. Inspired by RFC '
                        '2445 sec. 4.2.6. Originally the data type of the value of '
                        'this parameter was URI (Usually an LDAP URI). This has been '
                        'expressed as rdfs:resource.',
         'domain': 'AttendeeOrOrganizer',
         'domain_of': ['AttendeeOrOrganizer'],
         'exact_mappings': ['legacy_ncal:dir'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'dir',
         'owner': 'Attendee',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:dir',
         'title': 'dir'} })
    involvedContact: Optional[list[str]] = Field(default=None, title="involvedContact", description="""A contact of the Attendee or the organizer involved in an event or other calendar entity. This property has been introduced to express the actual value of the ATTENDEE and ORGANIZER properties. The contact will also represent the CN parameter of those properties. See documentation of ncal:attendee or ncal:organizer for more details.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'description': 'A contact of the Attendee or the organizer involved in an '
                        'event or other calendar entity. This property has been '
                        'introduced to express the actual value of the ATTENDEE and '
                        'ORGANIZER properties. The contact will also represent the CN '
                        'parameter of those properties. See documentation of '
                        'ncal:attendee or ncal:organizer for more details.',
         'domain': 'AttendeeOrOrganizer',
         'domain_of': ['AttendeeOrOrganizer'],
         'exact_mappings': ['legacy_ncal:involvedContact'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'involvedContact',
         'owner': 'Attendee',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:involvedContact',
         'title': 'involvedContact'} })
    sentBy: Optional[list[str]] = Field(default=None, title="sentBy", description="""To specify the calendar user that is acting on behalf of the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.18. The original data type of this property was a mailto: URI. This has been changed to nco:Contact to promote integration between NCO and NCAL.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'description': 'To specify the calendar user that is acting on behalf of the '
                        'calendar user specified by the property. Inspired by RFC 2445 '
                        'sec. 4.2.18. The original data type of this property was a '
                        'mailto: URI. This has been changed to nco:Contact to promote '
                        'integration between NCO and NCAL.',
         'domain': 'AttendeeOrOrganizer',
         'domain_of': ['AttendeeOrOrganizer'],
         'exact_mappings': ['legacy_ncal:sentBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'sentBy',
         'owner': 'Attendee',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:sentBy',
         'title': 'sentBy'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Attendee',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class AttendeeRole(Resource):
    """
    A role the attendee is going to play during an event. This class has been introduced to express the limited vocabulary for the values of ncal:role property. Please refer to the documentation of ncal:role for details.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:AttendeeRole',
         'description': 'A role the attendee is going to play during an event. This '
                        'class has been introduced to express the limited vocabulary '
                        'for the values of ncal:role property. Please refer to the '
                        'documentation of ncal:role for details.',
         'exact_mappings': ['legacy_ncal:AttendeeRole'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'Resource',
         'name': 'AttendeeRole',
         'title': 'AttendeeRole'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'AttendeeRole',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class BydayRulePart(Resource):
    """
    Expresses the compound value of a byday part of a recurrence rule. It stores the weekday and the integer modifier. Inspired by RFC 2445 sec. 4.3.10
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:BydayRulePart',
         'description': 'Expresses the compound value of a byday part of a recurrence '
                        'rule. It stores the weekday and the integer modifier. '
                        'Inspired by RFC 2445 sec. 4.3.10',
         'exact_mappings': ['legacy_ncal:BydayRulePart'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'Resource',
         'name': 'BydayRulePart',
         'slots': ['bydayModifier', 'bydayWeekday'],
         'title': 'BydayRulePart'})

    bydayModifier: Optional[int] = Field(default=None, title="bydayModifier", description="""An integer modifier for the BYDAY rule part.    Each BYDAY value can also be preceded by a positive (+n) or negative  (-n) integer. If present, this indicates the nth occurrence of the specific day within the MONTHLY or YEARLY RRULE. For example, within a MONTHLY rule, +1MO (or simply 1MO) represents the first Monday within the month, whereas -1MO represents the last Monday of the month. If an integer modifier is not present, it means all days of this type within the specified frequency. For example, within a MONTHLY rule, MO represents all Mondays within the month. Inspired by RFC 2445 sec. 4.3.10""", json_schema_extra = { "linkml_meta": {'description': 'An integer modifier for the BYDAY rule part.    Each BYDAY '
                        'value can also be preceded by a positive (+n) or negative  '
                        '(-n) integer. If present, this indicates the nth occurrence '
                        'of the specific day within the MONTHLY or YEARLY RRULE. For '
                        'example, within a MONTHLY rule, +1MO (or simply 1MO) '
                        'represents the first Monday within the month, whereas -1MO '
                        'represents the last Monday of the month. If an integer '
                        'modifier is not present, it means all days of this type '
                        'within the specified frequency. For example, within a MONTHLY '
                        'rule, MO represents all Mondays within the month. Inspired by '
                        'RFC 2445 sec. 4.3.10',
         'domain': 'BydayRulePart',
         'domain_of': ['BydayRulePart'],
         'exact_mappings': ['legacy_ncal:bydayModifier'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'bydayModifier',
         'owner': 'BydayRulePart',
         'range': 'integer',
         'required': False,
         'slot_uri': 'ncal:bydayModifier',
         'title': 'bydayModifier'} })
    bydayWeekday: Optional[list[str]] = Field(default=None, title="bydayWeekday", description="""Connects a BydayRulePath with a weekday.""", json_schema_extra = { "linkml_meta": {'description': 'Connects a BydayRulePath with a weekday.',
         'domain': 'BydayRulePart',
         'domain_of': ['BydayRulePart'],
         'exact_mappings': ['legacy_ncal:bydayWeekday'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'bydayWeekday',
         'owner': 'BydayRulePart',
         'range': 'Weekday',
         'required': False,
         'slot_uri': 'ncal:bydayWeekday',
         'title': 'bydayWeekday'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'BydayRulePart',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Calendar(Resource):
    """
    A calendar. Inspirations for this class can be traced to the VCALENDAR component defined in RFC 2445 sec. 4.4, but it may just as well be used to represent any kind of Calendar.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
         'class_uri': 'ncal:Calendar',
         'description': 'A calendar. Inspirations for this class can be traced to the '
                        'VCALENDAR component defined in RFC 2445 sec. 4.4, but it may '
                        'just as well be used to represent any kind of Calendar.',
         'exact_mappings': ['legacy_ncal:Calendar'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'Resource',
         'name': 'Calendar',
         'slots': ['calscale', 'component', 'method', 'prodid', 'version'],
         'title': 'Calendar'})

    calscale: Optional[str] = Field(default=None, title="calscale", description="""This property defines the calendar scale used for the calendar information specified in the iCalendar object. Defined in RFC 2445 sec. 4.7.1""", json_schema_extra = { "linkml_meta": {'description': 'This property defines the calendar scale used for the '
                        'calendar information specified in the iCalendar object. '
                        'Defined in RFC 2445 sec. 4.7.1',
         'domain': 'Calendar',
         'domain_of': ['Calendar'],
         'exact_mappings': ['legacy_ncal:calscale'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'calscale',
         'owner': 'Calendar',
         'range': 'CalendarScale',
         'required': False,
         'slot_uri': 'ncal:calscale',
         'title': 'calscale'} })
    component: Optional[list[str]] = Field(default=None, title="component", description="""Links the Vcalendar instance with the calendar components. This property has no direct equivalent in the RFC specification. It has been introduced to express the containmnent relations.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasPart'],
         'description': 'Links the Vcalendar instance with the calendar components. '
                        'This property has no direct equivalent in the RFC '
                        'specification. It has been introduced to express the '
                        'containmnent relations.',
         'domain': 'Calendar',
         'domain_of': ['Calendar'],
         'exact_mappings': ['legacy_ncal:component'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'component',
         'owner': 'Calendar',
         'range': 'CalendarDataObject',
         'required': False,
         'slot_uri': 'ncal:component',
         'title': 'component'} })
    method: Optional[str] = Field(default=None, title="method", description="""This property defines the iCalendar object method associated with the calendar object. Defined in RFC 2445 sec. 4.7.2""", json_schema_extra = { "linkml_meta": {'description': 'This property defines the iCalendar object method associated '
                        'with the calendar object. Defined in RFC 2445 sec. 4.7.2',
         'domain': 'Calendar',
         'domain_of': ['Calendar'],
         'exact_mappings': ['legacy_ncal:method'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'method',
         'owner': 'Calendar',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:method',
         'title': 'method'} })
    prodid: Optional[list[str]] = Field(default=None, title="prodid", description="""This property specifies the identifier for the product that created the iCalendar object. Defined in RFC 2445 sec. 4.7.2""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#generator'],
         'description': 'This property specifies the identifier for the product that '
                        'created the iCalendar object. Defined in RFC 2445 sec. 4.7.2',
         'domain': 'Calendar',
         'domain_of': ['Calendar'],
         'exact_mappings': ['legacy_ncal:prodid'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'prodid',
         'owner': 'Calendar',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:prodid',
         'title': 'prodid'} })
    version: Optional[list[str]] = Field(default=None, title="version", description="""This property specifies the identifier corresponding to the highest version number or the minimum and maximum range of the iCalendar specification that is required in order to interpret the iCalendar object. Defined in RFC 2445 sec. 4.7.4""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#generatorOption'],
         'description': 'This property specifies the identifier corresponding to the '
                        'highest version number or the minimum and maximum range of '
                        'the iCalendar specification that is required in order to '
                        'interpret the iCalendar object. Defined in RFC 2445 sec. '
                        '4.7.4',
         'domain': 'Calendar',
         'domain_of': ['Calendar'],
         'exact_mappings': ['legacy_ncal:version'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'version',
         'owner': 'Calendar',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:version',
         'title': 'version'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Calendar',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class CalendarDataObject(Resource):
    """
    A DataObject found in a calendar. It is usually interpreted as one of the calendar entity types (e.g. Event, Journal, Todo etc.)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nie#DataObject'],
         'class_uri': 'ncal:CalendarDataObject',
         'description': 'A DataObject found in a calendar. It is usually interpreted '
                        'as one of the calendar entity types (e.g. Event, Journal, '
                        'Todo etc.)',
         'exact_mappings': ['legacy_ncal:CalendarDataObject'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'Resource',
         'name': 'CalendarDataObject',
         'title': 'CalendarDataObject'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'CalendarDataObject',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class CalendarScale(Resource):
    """
    A calendar scale. This class has been introduced to provide the limited vocabulary for the ncal:calscale property.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:CalendarScale',
         'description': 'A calendar scale. This class has been introduced to provide '
                        'the limited vocabulary for the ncal:calscale property.',
         'exact_mappings': ['legacy_ncal:CalendarScale'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'Resource',
         'name': 'CalendarScale',
         'title': 'CalendarScale'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'CalendarScale',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class CalendarUserType(Resource):
    """
    A calendar user type. This class has been introduced to express the limited vocabulary for the ncal:cutype property. See documentation of ncal:cutype for details.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:CalendarUserType',
         'description': 'A calendar user type. This class has been introduced to '
                        'express the limited vocabulary for the ncal:cutype property. '
                        'See documentation of ncal:cutype for details.',
         'exact_mappings': ['legacy_ncal:CalendarUserType'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'Resource',
         'name': 'CalendarUserType',
         'title': 'CalendarUserType'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'CalendarUserType',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class EventStatus(Resource):
    """
    A status of an event. This class has been introduced to express
    the limited set of values for the ncal:status property. The user may
    use the instances provided with this ontology or create his/her own.
    See the documentation for ncal:eventStatus for details.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:EventStatus',
         'description': 'A status of an event. This class has been introduced to '
                        'express\n'
                        'the limited set of values for the ncal:status property. The '
                        'user may\n'
                        'use the instances provided with this ontology or create '
                        'his/her own.\n'
                        'See the documentation for ncal:eventStatus for details.',
         'exact_mappings': ['legacy_ncal:EventStatus'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'Resource',
         'name': 'EventStatus',
         'title': 'EventStatus'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'EventStatus',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class FreebusyType(Resource):
    """
    Type of a Freebusy indication. This class has been introduced to serve as a limited set of values for the ncal:fbtype property. See the documentation of ncal:fbtype for details.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:FreebusyType',
         'description': 'Type of a Freebusy indication. This class has been introduced '
                        'to serve as a limited set of values for the ncal:fbtype '
                        'property. See the documentation of ncal:fbtype for details.',
         'exact_mappings': ['legacy_ncal:FreebusyType'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'Resource',
         'name': 'FreebusyType',
         'title': 'FreebusyType'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'FreebusyType',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class JournalStatus(Resource):
    """
    A status of a journal entry. This class has been introduced to express
    the limited set of values for the ncal:status property. The user may
    use the instances provided with this ontology or create his/her own.
    See the documentation for ncal:journalStatus for details.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:JournalStatus',
         'description': 'A status of a journal entry. This class has been introduced '
                        'to express\n'
                        'the limited set of values for the ncal:status property. The '
                        'user may\n'
                        'use the instances provided with this ontology or create '
                        'his/her own.\n'
                        'See the documentation for ncal:journalStatus for details.',
         'exact_mappings': ['legacy_ncal:JournalStatus'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'Resource',
         'name': 'JournalStatus',
         'title': 'JournalStatus'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'JournalStatus',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class NcalTimeEntity(Resource):
    """
    A time entity. Conceived as a common superclass for NcalDateTime and NcalPeriod. According to RFC 2445 both DateTime and Period can be interpreted in different timezones. The first case is explored in many properties. The second case is theoretically possible in ncal:rdate property. Therefore the timezone properties have been defined at this level.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:NcalTimeEntity',
         'description': 'A time entity. Conceived as a common superclass for '
                        'NcalDateTime and NcalPeriod. According to RFC 2445 both '
                        'DateTime and Period can be interpreted in different '
                        'timezones. The first case is explored in many properties. The '
                        'second case is theoretically possible in ncal:rdate property. '
                        'Therefore the timezone properties have been defined at this '
                        'level.',
         'exact_mappings': ['legacy_ncal:NcalTimeEntity'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'Resource',
         'name': 'NcalTimeEntity',
         'title': 'NcalTimeEntity'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'NcalTimeEntity',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class NcalDateTime(NcalTimeEntity):
    """
    The source gives no description.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:NcalDateTime',
         'description': 'The source gives no description.',
         'exact_mappings': ['legacy_ncal:NcalDateTime'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'NcalTimeEntity',
         'name': 'NcalDateTime',
         'slots': ['date', 'dateTime', 'ncalTimezone'],
         'title': 'NcalDateTime'})

    date: Optional[date_type] = Field(default=None, title="date", description="""Date an instance of NcalDateTime refers to. It was conceived to express values in DATE datatype specified in RFC 2445 4.3.4""", json_schema_extra = { "linkml_meta": {'description': 'Date an instance of NcalDateTime refers to. It was conceived '
                        'to express values in DATE datatype specified in RFC 2445 '
                        '4.3.4',
         'domain': 'NcalDateTime',
         'domain_of': ['NcalDateTime'],
         'exact_mappings': ['legacy_ncal:date'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'date',
         'owner': 'NcalDateTime',
         'range': 'date',
         'required': False,
         'slot_uri': 'ncal:date',
         'title': 'date'} })
    dateTime: Optional[datetime ] = Field(default=None, title="dateTime", description="""Representation of a date an instance of NcalDateTime actually refers to. It's purpose is to express values in DATE-TIME datatype, as defined in RFC 2445 sec. 4.3.5""", json_schema_extra = { "linkml_meta": {'description': 'Representation of a date an instance of NcalDateTime actually '
                        "refers to. It's purpose is to express values in DATE-TIME "
                        'datatype, as defined in RFC 2445 sec. 4.3.5',
         'domain': 'NcalDateTime',
         'domain_of': ['NcalDateTime'],
         'exact_mappings': ['legacy_ncal:dateTime'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'dateTime',
         'owner': 'NcalDateTime',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'ncal:dateTime',
         'title': 'dateTime'} })
    ncalTimezone: Optional[str] = Field(default=None, title="ncalTimezone", description="""The timezone instance that should be used to interpret an NcalDateTime. The purpose of this property is similar to the TZID parameter specified in RFC 2445 sec. 4.2.19""", json_schema_extra = { "linkml_meta": {'description': 'The timezone instance that should be used to interpret an '
                        'NcalDateTime. The purpose of this property is similar to the '
                        'TZID parameter specified in RFC 2445 sec. 4.2.19',
         'domain': 'NcalDateTime',
         'domain_of': ['NcalDateTime'],
         'exact_mappings': ['legacy_ncal:ncalTimezone'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'ncalTimezone',
         'owner': 'NcalDateTime',
         'range': 'Timezone',
         'required': False,
         'slot_uri': 'ncal:ncalTimezone',
         'title': 'ncalTimezone'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'NcalDateTime',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class NcalPeriod(NcalTimeEntity):
    """
    A period of time. Inspired by the PERIOD datatype specified in RFC 2445 sec. 4.3.9
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:NcalPeriod',
         'description': 'A period of time. Inspired by the PERIOD datatype specified '
                        'in RFC 2445 sec. 4.3.9',
         'exact_mappings': ['legacy_ncal:NcalPeriod'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'NcalTimeEntity',
         'name': 'NcalPeriod',
         'slots': ['periodBegin', 'periodDuration', 'periodEnd'],
         'title': 'NcalPeriod'})

    periodBegin: Optional[datetime ] = Field(default=None, title="periodBegin", description="""Beginng of a period. Inspired by the first part of a structured value of the PERIOD datatype specified in RFC 2445 sec. 4.3.9""", json_schema_extra = { "linkml_meta": {'description': 'Beginng of a period. Inspired by the first part of a '
                        'structured value of the PERIOD datatype specified in RFC 2445 '
                        'sec. 4.3.9',
         'domain': 'NcalPeriod',
         'domain_of': ['NcalPeriod'],
         'exact_mappings': ['legacy_ncal:periodBegin'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'periodBegin',
         'owner': 'NcalPeriod',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'ncal:periodBegin',
         'title': 'periodBegin'} })
    periodDuration: Optional[str] = Field(default=None, title="periodDuration", description="""Duration of a period of time. Inspired by the second part of a structured value of the PERIOD datatype specified in RFC 2445 sec. 4.3.9. Note that a single NcalPeriod instance shouldn't have the periodEnd and periodDuration properties specified simultaneously.""", json_schema_extra = { "linkml_meta": {'description': 'Duration of a period of time. Inspired by the second part of '
                        'a structured value of the PERIOD datatype specified in RFC '
                        '2445 sec. 4.3.9. Note that a single NcalPeriod instance '
                        "shouldn't have the periodEnd and periodDuration properties "
                        'specified simultaneously.',
         'domain': 'NcalPeriod',
         'domain_of': ['NcalPeriod'],
         'exact_mappings': ['legacy_ncal:periodDuration'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'periodDuration',
         'owner': 'NcalPeriod',
         'range': 'xsdDuration',
         'required': False,
         'slot_uri': 'ncal:periodDuration',
         'title': 'periodDuration'} })
    periodEnd: Optional[datetime ] = Field(default=None, title="periodEnd", description="""End of a period of time. Inspired by the second part of a structured value of a PERIOD datatype specified in RFC 2445 sec. 4.3.9. Note that a single NcalPeriod instance shouldn't have the periodEnd and periodDuration properties specified simultaneously.""", json_schema_extra = { "linkml_meta": {'description': 'End of a period of time. Inspired by the second part of a '
                        'structured value of a PERIOD datatype specified in RFC 2445 '
                        "sec. 4.3.9. Note that a single NcalPeriod instance shouldn't "
                        'have the periodEnd and periodDuration properties specified '
                        'simultaneously.',
         'domain': 'NcalPeriod',
         'domain_of': ['NcalPeriod'],
         'exact_mappings': ['legacy_ncal:periodEnd'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'periodEnd',
         'owner': 'NcalPeriod',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'ncal:periodEnd',
         'title': 'periodEnd'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'NcalPeriod',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class FreebusyPeriod(NcalPeriod):
    """
    An aggregate of a period and a freebusy type. This class has been introduced to serve as a range of the ncal:freebusy property. See documentation for ncal:freebusy for details. Note that the specification of freebusy property states that the period is to be expressed using UTC time, so the timezone properties should NOT be used for instances of this class.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:FreebusyPeriod',
         'description': 'An aggregate of a period and a freebusy type. This class has '
                        'been introduced to serve as a range of the ncal:freebusy '
                        'property. See documentation for ncal:freebusy for details. '
                        'Note that the specification of freebusy property states that '
                        'the period is to be expressed using UTC time, so the timezone '
                        'properties should NOT be used for instances of this class.',
         'exact_mappings': ['legacy_ncal:FreebusyPeriod'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'NcalPeriod',
         'name': 'FreebusyPeriod',
         'slots': ['fbtype'],
         'title': 'FreebusyPeriod'})

    fbtype: Optional[str] = Field(default=None, title="fbtype", description="""To specify the free or busy time type. Inspired by RFC 2445 sec. 4.2.9. The RFC specified a limited vocabulary for the values of this property. The terms of this vocabulary have been expressed as instances of the FreebusyType class. The user can use instances provided with this ontology or create his own.""", json_schema_extra = { "linkml_meta": {'description': 'To specify the free or busy time type. Inspired by RFC 2445 '
                        'sec. 4.2.9. The RFC specified a limited vocabulary for the '
                        'values of this property. The terms of this vocabulary have '
                        'been expressed as instances of the FreebusyType class. The '
                        'user can use instances provided with this ontology or create '
                        'his own.',
         'domain': 'FreebusyPeriod',
         'domain_of': ['FreebusyPeriod'],
         'exact_mappings': ['legacy_ncal:fbtype'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'fbtype',
         'owner': 'FreebusyPeriod',
         'range': 'FreebusyType',
         'required': False,
         'slot_uri': 'ncal:fbtype',
         'title': 'fbtype'} })
    periodBegin: Optional[datetime ] = Field(default=None, title="periodBegin", description="""Beginng of a period. Inspired by the first part of a structured value of the PERIOD datatype specified in RFC 2445 sec. 4.3.9""", json_schema_extra = { "linkml_meta": {'description': 'Beginng of a period. Inspired by the first part of a '
                        'structured value of the PERIOD datatype specified in RFC 2445 '
                        'sec. 4.3.9',
         'domain': 'NcalPeriod',
         'domain_of': ['NcalPeriod'],
         'exact_mappings': ['legacy_ncal:periodBegin'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'periodBegin',
         'owner': 'FreebusyPeriod',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'ncal:periodBegin',
         'title': 'periodBegin'} })
    periodDuration: Optional[str] = Field(default=None, title="periodDuration", description="""Duration of a period of time. Inspired by the second part of a structured value of the PERIOD datatype specified in RFC 2445 sec. 4.3.9. Note that a single NcalPeriod instance shouldn't have the periodEnd and periodDuration properties specified simultaneously.""", json_schema_extra = { "linkml_meta": {'description': 'Duration of a period of time. Inspired by the second part of '
                        'a structured value of the PERIOD datatype specified in RFC '
                        '2445 sec. 4.3.9. Note that a single NcalPeriod instance '
                        "shouldn't have the periodEnd and periodDuration properties "
                        'specified simultaneously.',
         'domain': 'NcalPeriod',
         'domain_of': ['NcalPeriod'],
         'exact_mappings': ['legacy_ncal:periodDuration'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'periodDuration',
         'owner': 'FreebusyPeriod',
         'range': 'xsdDuration',
         'required': False,
         'slot_uri': 'ncal:periodDuration',
         'title': 'periodDuration'} })
    periodEnd: Optional[datetime ] = Field(default=None, title="periodEnd", description="""End of a period of time. Inspired by the second part of a structured value of a PERIOD datatype specified in RFC 2445 sec. 4.3.9. Note that a single NcalPeriod instance shouldn't have the periodEnd and periodDuration properties specified simultaneously.""", json_schema_extra = { "linkml_meta": {'description': 'End of a period of time. Inspired by the second part of a '
                        'structured value of a PERIOD datatype specified in RFC 2445 '
                        "sec. 4.3.9. Note that a single NcalPeriod instance shouldn't "
                        'have the periodEnd and periodDuration properties specified '
                        'simultaneously.',
         'domain': 'NcalPeriod',
         'domain_of': ['NcalPeriod'],
         'exact_mappings': ['legacy_ncal:periodEnd'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'periodEnd',
         'owner': 'FreebusyPeriod',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'ncal:periodEnd',
         'title': 'periodEnd'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'FreebusyPeriod',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Organizer(AttendeeOrOrganizer):
    """
    An organizer of an event. This class has been introduced to serve as a range of ncal:organizer property. See documentation of ncal:organizer for details.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:Organizer',
         'description': 'An organizer of an event. This class has been introduced to '
                        'serve as a range of ncal:organizer property. See '
                        'documentation of ncal:organizer for details.',
         'exact_mappings': ['legacy_ncal:Organizer'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'AttendeeOrOrganizer',
         'name': 'Organizer',
         'title': 'Organizer'})

    dir: Optional[list[str]] = Field(default=None, title="dir", description="""Specifies a reference to a directory entry associated with the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.6. Originally the data type of the value of this parameter was URI (Usually an LDAP URI). This has been expressed as rdfs:resource.""", json_schema_extra = { "linkml_meta": {'description': 'Specifies a reference to a directory entry associated with '
                        'the calendar user specified by the property. Inspired by RFC '
                        '2445 sec. 4.2.6. Originally the data type of the value of '
                        'this parameter was URI (Usually an LDAP URI). This has been '
                        'expressed as rdfs:resource.',
         'domain': 'AttendeeOrOrganizer',
         'domain_of': ['AttendeeOrOrganizer'],
         'exact_mappings': ['legacy_ncal:dir'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'dir',
         'owner': 'Organizer',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:dir',
         'title': 'dir'} })
    involvedContact: Optional[list[str]] = Field(default=None, title="involvedContact", description="""A contact of the Attendee or the organizer involved in an event or other calendar entity. This property has been introduced to express the actual value of the ATTENDEE and ORGANIZER properties. The contact will also represent the CN parameter of those properties. See documentation of ncal:attendee or ncal:organizer for more details.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'description': 'A contact of the Attendee or the organizer involved in an '
                        'event or other calendar entity. This property has been '
                        'introduced to express the actual value of the ATTENDEE and '
                        'ORGANIZER properties. The contact will also represent the CN '
                        'parameter of those properties. See documentation of '
                        'ncal:attendee or ncal:organizer for more details.',
         'domain': 'AttendeeOrOrganizer',
         'domain_of': ['AttendeeOrOrganizer'],
         'exact_mappings': ['legacy_ncal:involvedContact'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'involvedContact',
         'owner': 'Organizer',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:involvedContact',
         'title': 'involvedContact'} })
    sentBy: Optional[list[str]] = Field(default=None, title="sentBy", description="""To specify the calendar user that is acting on behalf of the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.18. The original data type of this property was a mailto: URI. This has been changed to nco:Contact to promote integration between NCO and NCAL.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'description': 'To specify the calendar user that is acting on behalf of the '
                        'calendar user specified by the property. Inspired by RFC 2445 '
                        'sec. 4.2.18. The original data type of this property was a '
                        'mailto: URI. This has been changed to nco:Contact to promote '
                        'integration between NCO and NCAL.',
         'domain': 'AttendeeOrOrganizer',
         'domain_of': ['AttendeeOrOrganizer'],
         'exact_mappings': ['legacy_ncal:sentBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'sentBy',
         'owner': 'Organizer',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:sentBy',
         'title': 'sentBy'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Organizer',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class ParticipationStatus(Resource):
    """
    Participation Status. This class has been introduced to express the limited vocabulary of values for the ncal:partstat property. See the documentation of ncal:partstat for details.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:ParticipationStatus',
         'description': 'Participation Status. This class has been introduced to '
                        'express the limited vocabulary of values for the '
                        'ncal:partstat property. See the documentation of '
                        'ncal:partstat for details.',
         'exact_mappings': ['legacy_ncal:ParticipationStatus'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'Resource',
         'name': 'ParticipationStatus',
         'title': 'ParticipationStatus'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'ParticipationStatus',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class RecurrenceFrequency(Resource):
    """
    Frequency of a recurrence rule. This class has been introduced to express a limited set of allowed values for the ncal:freq property. See the documentation of ncal:freq for details.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:RecurrenceFrequency',
         'description': 'Frequency of a recurrence rule. This class has been '
                        'introduced to express a limited set of allowed values for the '
                        'ncal:freq property. See the documentation of ncal:freq for '
                        'details.',
         'exact_mappings': ['legacy_ncal:RecurrenceFrequency'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'Resource',
         'name': 'RecurrenceFrequency',
         'title': 'RecurrenceFrequency'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'RecurrenceFrequency',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class RecurrenceIdentifier(Resource):
    """
    Recurrence Identifier. Introduced to provide a structure for the value of ncal:recurrenceId property. See the documentation of ncal:recurrenceId for details.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:RecurrenceIdentifier',
         'description': 'Recurrence Identifier. Introduced to provide a structure for '
                        'the value of ncal:recurrenceId property. See the '
                        'documentation of ncal:recurrenceId for details.',
         'exact_mappings': ['legacy_ncal:RecurrenceIdentifier'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'Resource',
         'name': 'RecurrenceIdentifier',
         'slots': ['range', 'recurrenceIdDateTime'],
         'title': 'RecurrenceIdentifier'})

    range: Optional[str] = Field(default=None, title="range", description="""To specify the effective range of recurrence instances from the instance specified by the recurrence identifier specified by the property. It is intended to express the RANGE parameter specified in RFC 2445 sec. 4.2.13. The set of possible values for this property is limited. See also the documentation for ncal:recurrenceId for more details.""", json_schema_extra = { "linkml_meta": {'description': 'To specify the effective range of recurrence instances from '
                        'the instance specified by the recurrence identifier specified '
                        'by the property. It is intended to express the RANGE '
                        'parameter specified in RFC 2445 sec. 4.2.13. The set of '
                        'possible values for this property is limited. See also the '
                        'documentation for ncal:recurrenceId for more details.',
         'domain': 'RecurrenceIdentifier',
         'domain_of': ['RecurrenceIdentifier'],
         'exact_mappings': ['legacy_ncal:range'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'range',
         'owner': 'RecurrenceIdentifier',
         'range': 'RecurrenceIdentifierRange',
         'required': False,
         'slot_uri': 'ncal:range',
         'title': 'range'} })
    recurrenceIdDateTime: Optional[str] = Field(default=None, title="recurrenceIdDateTime", description="""The date and time of a recurrence identifier. Provided to express the actual value of the ncal:recurrenceId property. See documentation for ncal:recurrenceId for details.""", json_schema_extra = { "linkml_meta": {'description': 'The date and time of a recurrence identifier. Provided to '
                        'express the actual value of the ncal:recurrenceId property. '
                        'See documentation for ncal:recurrenceId for details.',
         'domain': 'RecurrenceIdentifier',
         'domain_of': ['RecurrenceIdentifier'],
         'exact_mappings': ['legacy_ncal:recurrenceIdDateTime'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'recurrenceIdDateTime',
         'owner': 'RecurrenceIdentifier',
         'range': 'NcalDateTime',
         'required': False,
         'slot_uri': 'ncal:recurrenceIdDateTime',
         'title': 'recurrenceIdDateTime'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'RecurrenceIdentifier',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class RecurrenceIdentifierRange(Resource):
    """
    Recurrence Identifier Range. This class has been created to provide means to express the limited set of values for the ncal:range property. See documentation for ncal:range for details.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:RecurrenceIdentifierRange',
         'description': 'Recurrence Identifier Range. This class has been created to '
                        'provide means to express the limited set of values for the '
                        'ncal:range property. See documentation for ncal:range for '
                        'details.',
         'exact_mappings': ['legacy_ncal:RecurrenceIdentifierRange'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'Resource',
         'name': 'RecurrenceIdentifierRange',
         'title': 'RecurrenceIdentifierRange'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'RecurrenceIdentifierRange',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class RecurrenceRule(Resource):
    """
    The source gives no description.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:RecurrenceRule',
         'description': 'The source gives no description.',
         'exact_mappings': ['legacy_ncal:RecurrenceRule'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'Resource',
         'name': 'RecurrenceRule',
         'slots': ['byday',
                   'byhour',
                   'byminute',
                   'bymonth',
                   'bymonthday',
                   'bysecond',
                   'bysetpos',
                   'byweekno',
                   'byyearday',
                   'count',
                   'freq',
                   'interval',
                   'until',
                   'wkst'],
         'title': 'RecurrenceRule'})

    byday: Optional[list[str]] = Field(default=None, title="byday", description="""Weekdays the recurrence should occur. Defined in RFC 2445 sec. 4.3.10""", json_schema_extra = { "linkml_meta": {'description': 'Weekdays the recurrence should occur. Defined in RFC 2445 '
                        'sec. 4.3.10',
         'domain': 'RecurrenceRule',
         'domain_of': ['RecurrenceRule'],
         'exact_mappings': ['legacy_ncal:byday'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'byday',
         'owner': 'RecurrenceRule',
         'range': 'BydayRulePart',
         'required': False,
         'slot_uri': 'ncal:byday',
         'title': 'byday'} })
    byhour: Optional[list[int]] = Field(default=None, title="byhour", description="""Hour of recurrence. Defined in RFC 2445 sec. 4.3.10""", json_schema_extra = { "linkml_meta": {'description': 'Hour of recurrence. Defined in RFC 2445 sec. 4.3.10',
         'domain': 'RecurrenceRule',
         'domain_of': ['RecurrenceRule'],
         'exact_mappings': ['legacy_ncal:byhour'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'byhour',
         'owner': 'RecurrenceRule',
         'range': 'integer',
         'required': False,
         'slot_uri': 'ncal:byhour',
         'title': 'byhour'} })
    byminute: Optional[list[int]] = Field(default=None, title="byminute", description="""Minute of recurrence. Defined in RFC 2445 sec. 4.3.10""", json_schema_extra = { "linkml_meta": {'description': 'Minute of recurrence. Defined in RFC 2445 sec. 4.3.10',
         'domain': 'RecurrenceRule',
         'domain_of': ['RecurrenceRule'],
         'exact_mappings': ['legacy_ncal:byminute'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'byminute',
         'owner': 'RecurrenceRule',
         'range': 'integer',
         'required': False,
         'slot_uri': 'ncal:byminute',
         'title': 'byminute'} })
    bymonth: Optional[list[int]] = Field(default=None, title="bymonth", description="""Number of the month of the recurrence. Valid values are integers from 1 (January) to 12 (December). Defined in RFC 2445 sec. 4.3.10""", json_schema_extra = { "linkml_meta": {'description': 'Number of the month of the recurrence. Valid values are '
                        'integers from 1 (January) to 12 (December). Defined in RFC '
                        '2445 sec. 4.3.10',
         'domain': 'RecurrenceRule',
         'domain_of': ['RecurrenceRule'],
         'exact_mappings': ['legacy_ncal:bymonth'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'bymonth',
         'owner': 'RecurrenceRule',
         'range': 'integer',
         'required': False,
         'slot_uri': 'ncal:bymonth',
         'title': 'bymonth'} })
    bymonthday: Optional[list[int]] = Field(default=None, title="bymonthday", description="""Day of the month when the event should recur. Defined in RFC 2445 sec. 4.3.10""", json_schema_extra = { "linkml_meta": {'description': 'Day of the month when the event should recur. Defined in RFC '
                        '2445 sec. 4.3.10',
         'domain': 'RecurrenceRule',
         'domain_of': ['RecurrenceRule'],
         'exact_mappings': ['legacy_ncal:bymonthday'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'bymonthday',
         'owner': 'RecurrenceRule',
         'range': 'integer',
         'required': False,
         'slot_uri': 'ncal:bymonthday',
         'title': 'bymonthday'} })
    bysecond: Optional[list[int]] = Field(default=None, title="bysecond", description="""Second of a recurrence. Defined in RFC 2445 sec. 4.3.10""", json_schema_extra = { "linkml_meta": {'description': 'Second of a recurrence. Defined in RFC 2445 sec. 4.3.10',
         'domain': 'RecurrenceRule',
         'domain_of': ['RecurrenceRule'],
         'exact_mappings': ['legacy_ncal:bysecond'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'bysecond',
         'owner': 'RecurrenceRule',
         'range': 'integer',
         'required': False,
         'slot_uri': 'ncal:bysecond',
         'title': 'bysecond'} })
    bysetpos: Optional[list[int]] = Field(default=None, title="bysetpos", description="""The BYSETPOS rule part specify values which correspond to the nth occurrence within the set of events specified by the rule. Valid values are 1 to 366 or -366 to -1. It MUST only be used in conjunction with another BYxxx rule part. For example \"the last work day of the month\" could be represented as: RRULE: FREQ=MONTHLY; BYDAY=MO, TU, WE, TH, FR; BYSETPOS=-1. Each BYSETPOS value can include a positive (+n) or negative (-n)  integer. If present, this indicates the nth occurrence of the  specific occurrence within the set of events specified by the rule. Defined in RFC 2445 sec. 4.3.10""", json_schema_extra = { "linkml_meta": {'description': 'The BYSETPOS rule part specify values which correspond to the '
                        'nth occurrence within the set of events specified by the '
                        'rule. Valid values are 1 to 366 or -366 to -1. It MUST only '
                        'be used in conjunction with another BYxxx rule part. For '
                        'example "the last work day of the month" could be represented '
                        'as: RRULE: FREQ=MONTHLY; BYDAY=MO, TU, WE, TH, FR; '
                        'BYSETPOS=-1. Each BYSETPOS value can include a positive (+n) '
                        'or negative (-n)  integer. If present, this indicates the nth '
                        'occurrence of the  specific occurrence within the set of '
                        'events specified by the rule. Defined in RFC 2445 sec. 4.3.10',
         'domain': 'RecurrenceRule',
         'domain_of': ['RecurrenceRule'],
         'exact_mappings': ['legacy_ncal:bysetpos'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'bysetpos',
         'owner': 'RecurrenceRule',
         'range': 'integer',
         'required': False,
         'slot_uri': 'ncal:bysetpos',
         'title': 'bysetpos'} })
    byweekno: Optional[list[int]] = Field(default=None, title="byweekno", description="""The number of the week an event should recur. Defined in RFC 2445 sec. 4.3.10""", json_schema_extra = { "linkml_meta": {'description': 'The number of the week an event should recur. Defined in RFC '
                        '2445 sec. 4.3.10',
         'domain': 'RecurrenceRule',
         'domain_of': ['RecurrenceRule'],
         'exact_mappings': ['legacy_ncal:byweekno'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'byweekno',
         'owner': 'RecurrenceRule',
         'range': 'integer',
         'required': False,
         'slot_uri': 'ncal:byweekno',
         'title': 'byweekno'} })
    byyearday: Optional[list[int]] = Field(default=None, title="byyearday", description="""Day of the year the event should occur. Defined in RFC 2445 sec. 4.3.10""", json_schema_extra = { "linkml_meta": {'description': 'Day of the year the event should occur. Defined in RFC 2445 '
                        'sec. 4.3.10',
         'domain': 'RecurrenceRule',
         'domain_of': ['RecurrenceRule'],
         'exact_mappings': ['legacy_ncal:byyearday'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'byyearday',
         'owner': 'RecurrenceRule',
         'range': 'integer',
         'required': False,
         'slot_uri': 'ncal:byyearday',
         'title': 'byyearday'} })
    count: Optional[int] = Field(default=None, title="count", description="""How many times should an event be repeated. Defined in RFC 2445 sec. 4.3.10""", json_schema_extra = { "linkml_meta": {'description': 'How many times should an event be repeated. Defined in RFC '
                        '2445 sec. 4.3.10',
         'domain': 'RecurrenceRule',
         'domain_of': ['RecurrenceRule'],
         'exact_mappings': ['legacy_ncal:count'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'count',
         'owner': 'RecurrenceRule',
         'range': 'integer',
         'required': False,
         'slot_uri': 'ncal:count',
         'title': 'count'} })
    freq: Optional[str] = Field(default=None, title="freq", description="""Frequency of a recurrence rule. Defined in RFC 2445 sec. 4.3.10""", json_schema_extra = { "linkml_meta": {'description': 'Frequency of a recurrence rule. Defined in RFC 2445 sec. '
                        '4.3.10',
         'domain': 'RecurrenceRule',
         'domain_of': ['RecurrenceRule'],
         'exact_mappings': ['legacy_ncal:freq'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'freq',
         'owner': 'RecurrenceRule',
         'range': 'RecurrenceFrequency',
         'required': False,
         'slot_uri': 'ncal:freq',
         'title': 'freq'} })
    interval: Optional[int] = Field(default=None, title="interval", description="""The INTERVAL rule part contains a positive integer representing how often the recurrence rule repeats. The default value is \"1\", meaning every second for a SECONDLY rule, or every minute for a MINUTELY rule, every hour for an HOURLY rule, every day for a DAILY rule, every week for a WEEKLY rule, every month for a MONTHLY rule andevery year for a YEARLY rule. Defined in RFC 2445 sec. 4.3.10""", json_schema_extra = { "linkml_meta": {'description': 'The INTERVAL rule part contains a positive integer '
                        'representing how often the recurrence rule repeats. The '
                        'default value is "1", meaning every second for a SECONDLY '
                        'rule, or every minute for a MINUTELY rule, every hour for an '
                        'HOURLY rule, every day for a DAILY rule, every week for a '
                        'WEEKLY rule, every month for a MONTHLY rule andevery year for '
                        'a YEARLY rule. Defined in RFC 2445 sec. 4.3.10',
         'domain': 'RecurrenceRule',
         'domain_of': ['RecurrenceRule'],
         'exact_mappings': ['legacy_ncal:interval'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'interval',
         'owner': 'RecurrenceRule',
         'range': 'integer',
         'required': False,
         'slot_uri': 'ncal:interval',
         'title': 'interval'} })
    until: Optional[list[datetime ]] = Field(default=None, title="until", description="""The UNTIL rule part defines a date-time value which bounds the recurrence rule in an inclusive manner. If the value specified by UNTIL is synchronized with the specified recurrence, this date or date-time becomes the last instance of the recurrence. If specified as a date-time value, then it MUST be specified in an UTC time format. If not present, and the COUNT rule part is also not present, the RRULE is considered to repeat forever.""", json_schema_extra = { "linkml_meta": {'description': 'The UNTIL rule part defines a date-time value which bounds '
                        'the recurrence rule in an inclusive manner. If the value '
                        'specified by UNTIL is synchronized with the specified '
                        'recurrence, this date or date-time becomes the last instance '
                        'of the recurrence. If specified as a date-time value, then it '
                        'MUST be specified in an UTC time format. If not present, and '
                        'the COUNT rule part is also not present, the RRULE is '
                        'considered to repeat forever.',
         'domain': 'RecurrenceRule',
         'domain_of': ['RecurrenceRule'],
         'exact_mappings': ['legacy_ncal:until'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'until',
         'owner': 'RecurrenceRule',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'ncal:until',
         'title': 'until'} })
    wkst: Optional[str] = Field(default=None, title="wkst", description="""The day that's counted as the start of the week. It is used to disambiguate the byweekno rule. Defined in RFC 2445 sec. 4.3.10""", json_schema_extra = { "linkml_meta": {'description': "The day that's counted as the start of the week. It is used "
                        'to disambiguate the byweekno rule. Defined in RFC 2445 sec. '
                        '4.3.10',
         'domain': 'RecurrenceRule',
         'domain_of': ['RecurrenceRule'],
         'exact_mappings': ['legacy_ncal:wkst'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'wkst',
         'owner': 'RecurrenceRule',
         'range': 'Weekday',
         'required': False,
         'slot_uri': 'ncal:wkst',
         'title': 'wkst'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'RecurrenceRule',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class RequestStatus(Resource):
    """
    Request Status. A class that was introduced to provide a structure for the value of ncal:requestStatus property. See documentation for ncal:requestStatus for details.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:RequestStatus',
         'description': 'Request Status. A class that was introduced to provide a '
                        'structure for the value of ncal:requestStatus property. See '
                        'documentation for ncal:requestStatus for details.',
         'exact_mappings': ['legacy_ncal:RequestStatus'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'Resource',
         'name': 'RequestStatus',
         'slots': ['requestStatusData', 'returnStatus', 'statusDescription'],
         'title': 'RequestStatus'})

    requestStatusData: Optional[list[str]] = Field(default=None, title="requestStatusData", description="""Additional data associated with a request status. Inspired by the third part of the structured value for the REQUEST-STATUS property defined in RFC 2445 sec. 4.8.8.2 (\"Textual exception data. For example, the offending property name and value or complete property line\")""", json_schema_extra = { "linkml_meta": {'description': 'Additional data associated with a request status. Inspired by '
                        'the third part of the structured value for the REQUEST-STATUS '
                        'property defined in RFC 2445 sec. 4.8.8.2 ("Textual exception '
                        'data. For example, the offending property name and value or '
                        'complete property line")',
         'domain': 'RequestStatus',
         'domain_of': ['RequestStatus'],
         'exact_mappings': ['legacy_ncal:requestStatusData'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'requestStatusData',
         'owner': 'RequestStatus',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:requestStatusData',
         'title': 'requestStatusData'} })
    returnStatus: Optional[str] = Field(default=None, title="returnStatus", description="""Short return status. Inspired by the first element of the structured value of the REQUEST-STATUS property described in RFC 2445 sec. 4.8.8.2.

The short return status is a PERIOD character (US-ASCII decimal 46) separated 3-tuple of integers. For example, \"3.1.1\". The successive  levels of integers provide for a successive level of status code granularity.

The following are initial classes for the return status code. Individual iCalendar object methods will define specific return status codes for these classes. In addition, other classes for the return status code may be defined using the registration process defined later in this memo.

 1.xx - Preliminary success. This class of status of status code indicates that the request has request has been initially processed but that completion is pending.

2.xx -Successful. This class of status code indicates that the request was completed successfuly. However, the exact status code can indicate that a fallback has been taken.

3.xx - Client Error. This class of status code indicates that the request was not successful. The error is the result of either a syntax or a semantic error in the client formatted request. Request should not be retried until the condition in the request is corrected.

4.xx - Scheduling Error. This class of status code indicates that the request was not successful. Some sort of error occurred within the  calendaring and scheduling service, not directly related to the request itself.""", json_schema_extra = { "linkml_meta": {'description': 'Short return status. Inspired by the first element of the '
                        'structured value of the REQUEST-STATUS property described in '
                        'RFC 2445 sec. 4.8.8.2.\n'
                        '\n'
                        'The short return status is a PERIOD character (US-ASCII '
                        'decimal 46) separated 3-tuple of integers. For example, '
                        '"3.1.1". The successive  levels of integers provide for a '
                        'successive level of status code granularity.\n'
                        '\n'
                        'The following are initial classes for the return status code. '
                        'Individual iCalendar object methods will define specific '
                        'return status codes for these classes. In addition, other '
                        'classes for the return status code may be defined using the '
                        'registration process defined later in this memo.\n'
                        '\n'
                        ' 1.xx - Preliminary success. This class of status of status '
                        'code indicates that the request has request has been '
                        'initially processed but that completion is pending.\n'
                        '\n'
                        '2.xx -Successful. This class of status code indicates that '
                        'the request was completed successfuly. However, the exact '
                        'status code can indicate that a fallback has been taken.\n'
                        '\n'
                        '3.xx - Client Error. This class of status code indicates that '
                        'the request was not successful. The error is the result of '
                        'either a syntax or a semantic error in the client formatted '
                        'request. Request should not be retried until the condition in '
                        'the request is corrected.\n'
                        '\n'
                        '4.xx - Scheduling Error. This class of status code indicates '
                        'that the request was not successful. Some sort of error '
                        'occurred within the  calendaring and scheduling service, not '
                        'directly related to the request itself.',
         'domain': 'RequestStatus',
         'domain_of': ['RequestStatus'],
         'exact_mappings': ['legacy_ncal:returnStatus'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'returnStatus',
         'owner': 'RequestStatus',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:returnStatus',
         'title': 'returnStatus'} })
    statusDescription: Optional[str] = Field(default=None, title="statusDescription", description="""Longer return status description. Inspired by the second part of the structured value of the REQUEST-STATUS property defined in RFC 2445 sec. 4.8.8.2""", json_schema_extra = { "linkml_meta": {'description': 'Longer return status description. Inspired by the second part '
                        'of the structured value of the REQUEST-STATUS property '
                        'defined in RFC 2445 sec. 4.8.8.2',
         'domain': 'RequestStatus',
         'domain_of': ['RequestStatus'],
         'exact_mappings': ['legacy_ncal:statusDescription'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'statusDescription',
         'owner': 'RequestStatus',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:statusDescription',
         'title': 'statusDescription'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'RequestStatus',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class TimeTransparency(Resource):
    """
    Time transparency. Introduced to provide a way to express
    the limited vocabulary for the values of ncal:transp property.
    See documentation of ncal:transp for details.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:TimeTransparency',
         'description': 'Time transparency. Introduced to provide a way to express\n'
                        'the limited vocabulary for the values of ncal:transp '
                        'property.\n'
                        'See documentation of ncal:transp for details.',
         'exact_mappings': ['legacy_ncal:TimeTransparency'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'Resource',
         'name': 'TimeTransparency',
         'title': 'TimeTransparency'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'TimeTransparency',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class TodoStatus(Resource):
    """
    A status of a calendar entity. This class has been introduced to express
    the limited set of values for the ncal:status property. The user may
    use the instances provided with this ontology or create his/her own.
    See the documentation for ncal:todoStatus for details.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:TodoStatus',
         'description': 'A status of a calendar entity. This class has been introduced '
                        'to express\n'
                        'the limited set of values for the ncal:status property. The '
                        'user may\n'
                        'use the instances provided with this ontology or create '
                        'his/her own.\n'
                        'See the documentation for ncal:todoStatus for details.',
         'exact_mappings': ['legacy_ncal:TodoStatus'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'Resource',
         'name': 'TodoStatus',
         'title': 'TodoStatus'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'TodoStatus',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Trigger(Resource):
    """
    An alarm trigger. This class has been created to serve as the range of ncal:trigger property. See the documentation for ncal:trigger for more details.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:Trigger',
         'description': 'An alarm trigger. This class has been created to serve as the '
                        'range of ncal:trigger property. See the documentation for '
                        'ncal:trigger for more details.',
         'exact_mappings': ['legacy_ncal:Trigger'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'Resource',
         'name': 'Trigger',
         'slots': ['related', 'triggerDateTime', 'triggerDuration'],
         'title': 'Trigger'})

    related: Optional[list[str]] = Field(default=None, title="related", description="""To specify the relationship of the alarm trigger with respect to the start or end of the calendar component. Inspired by RFC 2445 4.2.14. The RFC has specified two possible values for this property ('START' and 'END') they have been expressed as instances of the TriggerRelation class.""", json_schema_extra = { "linkml_meta": {'description': 'To specify the relationship of the alarm trigger with respect '
                        'to the start or end of the calendar component. Inspired by '
                        'RFC 2445 4.2.14. The RFC has specified two possible values '
                        "for this property ('START' and 'END') they have been "
                        'expressed as instances of the TriggerRelation class.',
         'domain': 'Trigger',
         'domain_of': ['Trigger'],
         'exact_mappings': ['legacy_ncal:related'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'related',
         'owner': 'Trigger',
         'range': 'TriggerRelation',
         'required': False,
         'slot_uri': 'ncal:related',
         'title': 'related'} })
    triggerDateTime: Optional[datetime ] = Field(default=None, title="triggerDateTime", description="""The exact date and time of the trigger. This property has been created to express the VALUE=DATE, and VALUE=DATE-TIME parameters of the TRIGGER property. See the documentation for ncal:trigger for more details""", json_schema_extra = { "linkml_meta": {'description': 'The exact date and time of the trigger. This property has '
                        'been created to express the VALUE=DATE, and VALUE=DATE-TIME '
                        'parameters of the TRIGGER property. See the documentation for '
                        'ncal:trigger for more details',
         'domain': 'Trigger',
         'domain_of': ['Trigger'],
         'exact_mappings': ['legacy_ncal:triggerDateTime'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'triggerDateTime',
         'owner': 'Trigger',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'ncal:triggerDateTime',
         'title': 'triggerDateTime'} })
    triggerDuration: Optional[str] = Field(default=None, title="triggerDuration", description="""The duration of a trigger. This property has been created to express the VALUE=DURATION parameter of the TRIGGER property. See documentation for ncal:trigger for more details.""", json_schema_extra = { "linkml_meta": {'description': 'The duration of a trigger. This property has been created to '
                        'express the VALUE=DURATION parameter of the TRIGGER property. '
                        'See documentation for ncal:trigger for more details.',
         'domain': 'Trigger',
         'domain_of': ['Trigger'],
         'exact_mappings': ['legacy_ncal:triggerDuration'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'triggerDuration',
         'owner': 'Trigger',
         'range': 'xsdDuration',
         'required': False,
         'slot_uri': 'ncal:triggerDuration',
         'title': 'triggerDuration'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Trigger',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class TriggerRelation(Resource):
    """
    The relation between the trigger and its parent calendar component. This class has been introduced to express the limited vocabulary for the ncal:related property. See the documentation for ncal:related for more details.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:TriggerRelation',
         'description': 'The relation between the trigger and its parent calendar '
                        'component. This class has been introduced to express the '
                        'limited vocabulary for the ncal:related property. See the '
                        'documentation for ncal:related for more details.',
         'exact_mappings': ['legacy_ncal:TriggerRelation'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'Resource',
         'name': 'TriggerRelation',
         'title': 'TriggerRelation'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'TriggerRelation',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class UnionParentClass(Resource):
    """
    The source gives no description.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:UnionParentClass',
         'description': 'The source gives no description.',
         'exact_mappings': ['legacy_ncal:UnionParentClass'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'Resource',
         'name': 'UnionParentClass',
         'title': 'UnionParentClass'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'UnionParentClass',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class UnionOfAlarmEventFreebusyJournalTodo(UnionParentClass):
    """
    The source gives no description.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:UnionOfAlarmEventFreebusyJournalTodo',
         'description': 'The source gives no description.',
         'exact_mappings': ['legacy_ncal:UnionOfAlarmEventFreebusyJournalTodo'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'UnionParentClass',
         'name': 'UnionOfAlarmEventFreebusyJournalTodo',
         'slots': ['attendee'],
         'title': 'UnionOfAlarmEventFreebusyJournalTodo'})

    attendee: Optional[list[str]] = Field(default=None, title="attendee", description="""The property defines an \"Attendee\" within a calendar component. Inspired by RFC 2445 sec. 4.8.4.1. Originally this property accepted many parameters. The Attendee class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. The RFC stated that whenever this property is attached to a Valarm instance, the Attendee cannot have any parameters apart from involvedContact.""", json_schema_extra = { "linkml_meta": {'description': 'The property defines an "Attendee" within a calendar '
                        'component. Inspired by RFC 2445 sec. 4.8.4.1. Originally this '
                        'property accepted many parameters. The Attendee class has '
                        'been introduced to express them all. Note that NCAL is '
                        'aligned with NCO. The actual value (of the CAL-ADDRESS type) '
                        'is expressed as an instance of nco:Contact. Remember that the '
                        'CN parameter has been removed from NCAL. Instead that value '
                        'should be expressed using nco:fullname property of the above '
                        'mentioned nco:Contact instance. The RFC stated that whenever '
                        'this property is attached to a Valarm instance, the Attendee '
                        'cannot have any parameters apart from involvedContact.',
         'domain': 'UnionOfAlarmEventFreebusyJournalTodo',
         'domain_of': ['UnionOfAlarmEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:attendee'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'attendee',
         'owner': 'UnionOfAlarmEventFreebusyJournalTodo',
         'range': 'Attendee',
         'required': False,
         'slot_uri': 'ncal:attendee',
         'title': 'attendee'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'UnionOfAlarmEventFreebusyJournalTodo',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class UnionOfAlarmEventFreebusyTodo(UnionParentClass):
    """
    The source gives no description.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:UnionOfAlarmEventFreebusyTodo',
         'description': 'The source gives no description.',
         'exact_mappings': ['legacy_ncal:UnionOfAlarmEventFreebusyTodo'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'UnionParentClass',
         'name': 'UnionOfAlarmEventFreebusyTodo',
         'slots': ['duration'],
         'title': 'UnionOfAlarmEventFreebusyTodo'})

    duration: Optional[str] = Field(default=None, title="duration", description="""The property specifies a positive duration of time. Inspired by RFC 2445 sec. 4.8.2.5""", json_schema_extra = { "linkml_meta": {'description': 'The property specifies a positive duration of time. Inspired '
                        'by RFC 2445 sec. 4.8.2.5',
         'domain': 'UnionOfAlarmEventFreebusyTodo',
         'domain_of': ['UnionOfAlarmEventFreebusyTodo'],
         'exact_mappings': ['legacy_ncal:duration'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'duration',
         'owner': 'UnionOfAlarmEventFreebusyTodo',
         'range': 'xsdDuration',
         'required': False,
         'slot_uri': 'ncal:duration',
         'title': 'duration'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'UnionOfAlarmEventFreebusyTodo',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class UnionOfAlarmEventJournalTodo(UnionParentClass):
    """
    The source gives no description.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:UnionOfAlarmEventJournalTodo',
         'description': 'The source gives no description.',
         'exact_mappings': ['legacy_ncal:UnionOfAlarmEventJournalTodo'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'UnionParentClass',
         'name': 'UnionOfAlarmEventJournalTodo',
         'slots': ['attach',
                   'description',
                   'descriptionAltRep',
                   'summary',
                   'summaryAltRep'],
         'title': 'UnionOfAlarmEventJournalTodo'})

    attach: Optional[list[str]] = Field(default=None, title="attach", description="""The property provides the capability to associate a document object with a calendar component. Defined in the RFC 2445 sec. 4.8.1.1""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasPart'],
         'description': 'The property provides the capability to associate a document '
                        'object with a calendar component. Defined in the RFC 2445 '
                        'sec. 4.8.1.1',
         'domain': 'UnionOfAlarmEventJournalTodo',
         'domain_of': ['UnionOfAlarmEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:attach'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'attach',
         'owner': 'UnionOfAlarmEventJournalTodo',
         'range': 'Attachment',
         'required': False,
         'slot_uri': 'ncal:attach',
         'title': 'attach'} })
    description: Optional[list[str]] = Field(default=None, title="description", description="""A more complete description of the calendar component, than  that provided by the ncal:summary property.Inspired by RFC 2445 sec. 4.8.1.5 with following reservations:  the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the descriptionAltRep property.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#description'],
         'description': 'A more complete description of the calendar component, than  '
                        'that provided by the ncal:summary property.Inspired by RFC '
                        '2445 sec. 4.8.1.5 with following reservations:  the LANGUAGE '
                        'parameter has been discarded. Please use xml:lang literals to '
                        'express language. For the ALTREP parameter use the '
                        'descriptionAltRep property.',
         'domain': 'UnionOfAlarmEventJournalTodo',
         'domain_of': ['UnionOfAlarmEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:description'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'description',
         'owner': 'UnionOfAlarmEventJournalTodo',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:description',
         'title': 'description'} })
    descriptionAltRep: Optional[list[str]] = Field(default=None, title="descriptionAltRep", description="""Alternate representation of the calendar entity description. Introduced to cover 
the ALTREP parameter of the DESCRIPTION property. See 
documentation of ncal:description for details.""", json_schema_extra = { "linkml_meta": {'description': 'Alternate representation of the calendar entity description. '
                        'Introduced to cover \n'
                        'the ALTREP parameter of the DESCRIPTION property. See \n'
                        'documentation of ncal:description for details.',
         'domain': 'UnionOfAlarmEventJournalTodo',
         'domain_of': ['UnionOfAlarmEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:descriptionAltRep'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'descriptionAltRep',
         'owner': 'UnionOfAlarmEventJournalTodo',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:descriptionAltRep',
         'title': 'descriptionAltRep'} })
    summary: Optional[list[str]] = Field(default=None, title="summary", description="""Defines a short summary or subject for the calendar component. Inspired by RFC 2445 sec 4.8.1.12 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the summaryAltRep property.""", json_schema_extra = { "linkml_meta": {'description': 'Defines a short summary or subject for the calendar '
                        'component. Inspired by RFC 2445 sec 4.8.1.12 with the '
                        'following reservations: the LANGUAGE parameter has been '
                        'discarded. Please use xml:lang literals to express language. '
                        'For the ALTREP parameter use the summaryAltRep property.',
         'domain': 'UnionOfAlarmEventJournalTodo',
         'domain_of': ['UnionOfAlarmEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:summary'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'summary',
         'owner': 'UnionOfAlarmEventJournalTodo',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:summary',
         'title': 'summary'} })
    summaryAltRep: Optional[list[str]] = Field(default=None, title="summaryAltRep", description="""Alternate representation of the comment. Introduced to cover 
the ALTREP parameter of the SUMMARY property. See 
documentation of ncal:summary for details.""", json_schema_extra = { "linkml_meta": {'description': 'Alternate representation of the comment. Introduced to '
                        'cover \n'
                        'the ALTREP parameter of the SUMMARY property. See \n'
                        'documentation of ncal:summary for details.',
         'domain': 'UnionOfAlarmEventJournalTodo',
         'domain_of': ['UnionOfAlarmEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:summaryAltRep'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'summaryAltRep',
         'owner': 'UnionOfAlarmEventJournalTodo',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:summaryAltRep',
         'title': 'summaryAltRep'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'UnionOfAlarmEventJournalTodo',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class UnionOfAlarmEventTodo(UnionParentClass):
    """
    The source gives no description.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:UnionOfAlarmEventTodo',
         'description': 'The source gives no description.',
         'exact_mappings': ['legacy_ncal:UnionOfAlarmEventTodo'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'UnionParentClass',
         'name': 'UnionOfAlarmEventTodo',
         'slots': ['trigger'],
         'title': 'UnionOfAlarmEventTodo'})

    trigger: Optional[list[str]] = Field(default=None, title="trigger", description="""This property specifies when an alarm will trigger. Inspired by RFC 2445 sec. 4.8.6.3 Originally the value of this property could accept two types : duration and date-time. To express this fact a Trigger class has been introduced. It also has a related property to account for the RELATED parameter.""", json_schema_extra = { "linkml_meta": {'description': 'This property specifies when an alarm will trigger. Inspired '
                        'by RFC 2445 sec. 4.8.6.3 Originally the value of this '
                        'property could accept two types : duration and date-time. To '
                        'express this fact a Trigger class has been introduced. It '
                        'also has a related property to account for the RELATED '
                        'parameter.',
         'domain': 'UnionOfAlarmEventTodo',
         'domain_of': ['UnionOfAlarmEventTodo'],
         'exact_mappings': ['legacy_ncal:trigger'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'trigger',
         'owner': 'UnionOfAlarmEventTodo',
         'range': 'Trigger',
         'required': False,
         'slot_uri': 'ncal:trigger',
         'title': 'trigger'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'UnionOfAlarmEventTodo',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Alarm(UnionOfAlarmEventTodo, UnionOfAlarmEventJournalTodo, UnionOfAlarmEventFreebusyTodo, UnionOfAlarmEventFreebusyJournalTodo):
    """
    Provide a grouping of component properties that define an alarm.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
         'class_uri': 'ncal:Alarm',
         'description': 'Provide a grouping of component properties that define an '
                        'alarm.',
         'exact_mappings': ['legacy_ncal:Alarm'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'UnionOfAlarmEventFreebusyJournalTodo',
         'mixins': ['UnionOfAlarmEventFreebusyTodo',
                    'UnionOfAlarmEventJournalTodo',
                    'UnionOfAlarmEventTodo'],
         'name': 'Alarm',
         'slots': ['action', 'repeat'],
         'title': 'Alarm'})

    action: Optional[list[str]] = Field(default=None, title="action", description="""This property defines the action to be invoked when an alarm is triggered. Inspired by RFC 2445 sec 4.8.6.1. Originally this property had a limited set of values. They are expressed as instances of the AlarmAction class.""", json_schema_extra = { "linkml_meta": {'description': 'This property defines the action to be invoked when an alarm '
                        'is triggered. Inspired by RFC 2445 sec 4.8.6.1. Originally '
                        'this property had a limited set of values. They are expressed '
                        'as instances of the AlarmAction class.',
         'domain': 'Alarm',
         'domain_of': ['Alarm'],
         'exact_mappings': ['legacy_ncal:action'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'action',
         'owner': 'Alarm',
         'range': 'AlarmAction',
         'required': False,
         'slot_uri': 'ncal:action',
         'title': 'action'} })
    repeat: Optional[int] = Field(default=None, title="repeat", description="""This property defines the number of time the alarm should be repeated, after the initial trigger. Inspired by RFC 2445 sec. 4.8.6.2""", json_schema_extra = { "linkml_meta": {'description': 'This property defines the number of time the alarm should be '
                        'repeated, after the initial trigger. Inspired by RFC 2445 '
                        'sec. 4.8.6.2',
         'domain': 'Alarm',
         'domain_of': ['Alarm'],
         'exact_mappings': ['legacy_ncal:repeat'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'repeat',
         'owner': 'Alarm',
         'range': 'integer',
         'required': False,
         'slot_uri': 'ncal:repeat',
         'title': 'repeat'} })
    duration: Optional[str] = Field(default=None, title="duration", description="""The property specifies a positive duration of time. Inspired by RFC 2445 sec. 4.8.2.5""", json_schema_extra = { "linkml_meta": {'description': 'The property specifies a positive duration of time. Inspired '
                        'by RFC 2445 sec. 4.8.2.5',
         'domain': 'UnionOfAlarmEventFreebusyTodo',
         'domain_of': ['UnionOfAlarmEventFreebusyTodo'],
         'exact_mappings': ['legacy_ncal:duration'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'duration',
         'owner': 'Alarm',
         'range': 'xsdDuration',
         'required': False,
         'slot_uri': 'ncal:duration',
         'title': 'duration'} })
    attach: Optional[list[str]] = Field(default=None, title="attach", description="""The property provides the capability to associate a document object with a calendar component. Defined in the RFC 2445 sec. 4.8.1.1""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasPart'],
         'description': 'The property provides the capability to associate a document '
                        'object with a calendar component. Defined in the RFC 2445 '
                        'sec. 4.8.1.1',
         'domain': 'UnionOfAlarmEventJournalTodo',
         'domain_of': ['UnionOfAlarmEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:attach'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'attach',
         'owner': 'Alarm',
         'range': 'Attachment',
         'required': False,
         'slot_uri': 'ncal:attach',
         'title': 'attach'} })
    description: Optional[list[str]] = Field(default=None, title="description", description="""A more complete description of the calendar component, than  that provided by the ncal:summary property.Inspired by RFC 2445 sec. 4.8.1.5 with following reservations:  the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the descriptionAltRep property.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#description'],
         'description': 'A more complete description of the calendar component, than  '
                        'that provided by the ncal:summary property.Inspired by RFC '
                        '2445 sec. 4.8.1.5 with following reservations:  the LANGUAGE '
                        'parameter has been discarded. Please use xml:lang literals to '
                        'express language. For the ALTREP parameter use the '
                        'descriptionAltRep property.',
         'domain': 'UnionOfAlarmEventJournalTodo',
         'domain_of': ['UnionOfAlarmEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:description'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'description',
         'owner': 'Alarm',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:description',
         'title': 'description'} })
    descriptionAltRep: Optional[list[str]] = Field(default=None, title="descriptionAltRep", description="""Alternate representation of the calendar entity description. Introduced to cover 
the ALTREP parameter of the DESCRIPTION property. See 
documentation of ncal:description for details.""", json_schema_extra = { "linkml_meta": {'description': 'Alternate representation of the calendar entity description. '
                        'Introduced to cover \n'
                        'the ALTREP parameter of the DESCRIPTION property. See \n'
                        'documentation of ncal:description for details.',
         'domain': 'UnionOfAlarmEventJournalTodo',
         'domain_of': ['UnionOfAlarmEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:descriptionAltRep'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'descriptionAltRep',
         'owner': 'Alarm',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:descriptionAltRep',
         'title': 'descriptionAltRep'} })
    summary: Optional[list[str]] = Field(default=None, title="summary", description="""Defines a short summary or subject for the calendar component. Inspired by RFC 2445 sec 4.8.1.12 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the summaryAltRep property.""", json_schema_extra = { "linkml_meta": {'description': 'Defines a short summary or subject for the calendar '
                        'component. Inspired by RFC 2445 sec 4.8.1.12 with the '
                        'following reservations: the LANGUAGE parameter has been '
                        'discarded. Please use xml:lang literals to express language. '
                        'For the ALTREP parameter use the summaryAltRep property.',
         'domain': 'UnionOfAlarmEventJournalTodo',
         'domain_of': ['UnionOfAlarmEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:summary'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'summary',
         'owner': 'Alarm',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:summary',
         'title': 'summary'} })
    summaryAltRep: Optional[list[str]] = Field(default=None, title="summaryAltRep", description="""Alternate representation of the comment. Introduced to cover 
the ALTREP parameter of the SUMMARY property. See 
documentation of ncal:summary for details.""", json_schema_extra = { "linkml_meta": {'description': 'Alternate representation of the comment. Introduced to '
                        'cover \n'
                        'the ALTREP parameter of the SUMMARY property. See \n'
                        'documentation of ncal:summary for details.',
         'domain': 'UnionOfAlarmEventJournalTodo',
         'domain_of': ['UnionOfAlarmEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:summaryAltRep'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'summaryAltRep',
         'owner': 'Alarm',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:summaryAltRep',
         'title': 'summaryAltRep'} })
    trigger: Optional[list[str]] = Field(default=None, title="trigger", description="""This property specifies when an alarm will trigger. Inspired by RFC 2445 sec. 4.8.6.3 Originally the value of this property could accept two types : duration and date-time. To express this fact a Trigger class has been introduced. It also has a related property to account for the RELATED parameter.""", json_schema_extra = { "linkml_meta": {'description': 'This property specifies when an alarm will trigger. Inspired '
                        'by RFC 2445 sec. 4.8.6.3 Originally the value of this '
                        'property could accept two types : duration and date-time. To '
                        'express this fact a Trigger class has been introduced. It '
                        'also has a related property to account for the RELATED '
                        'parameter.',
         'domain': 'UnionOfAlarmEventTodo',
         'domain_of': ['UnionOfAlarmEventTodo'],
         'exact_mappings': ['legacy_ncal:trigger'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'trigger',
         'owner': 'Alarm',
         'range': 'Trigger',
         'required': False,
         'slot_uri': 'ncal:trigger',
         'title': 'trigger'} })
    attendee: Optional[list[str]] = Field(default=None, title="attendee", description="""The property defines an \"Attendee\" within a calendar component. Inspired by RFC 2445 sec. 4.8.4.1. Originally this property accepted many parameters. The Attendee class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. The RFC stated that whenever this property is attached to a Valarm instance, the Attendee cannot have any parameters apart from involvedContact.""", json_schema_extra = { "linkml_meta": {'description': 'The property defines an "Attendee" within a calendar '
                        'component. Inspired by RFC 2445 sec. 4.8.4.1. Originally this '
                        'property accepted many parameters. The Attendee class has '
                        'been introduced to express them all. Note that NCAL is '
                        'aligned with NCO. The actual value (of the CAL-ADDRESS type) '
                        'is expressed as an instance of nco:Contact. Remember that the '
                        'CN parameter has been removed from NCAL. Instead that value '
                        'should be expressed using nco:fullname property of the above '
                        'mentioned nco:Contact instance. The RFC stated that whenever '
                        'this property is attached to a Valarm instance, the Attendee '
                        'cannot have any parameters apart from involvedContact.',
         'domain': 'UnionOfAlarmEventFreebusyJournalTodo',
         'domain_of': ['UnionOfAlarmEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:attendee'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'attendee',
         'owner': 'Alarm',
         'range': 'Attendee',
         'required': False,
         'slot_uri': 'ncal:attendee',
         'title': 'attendee'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Alarm',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class UnionOfEventFreebusy(UnionParentClass):
    """
    The source gives no description.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:UnionOfEventFreebusy',
         'description': 'The source gives no description.',
         'exact_mappings': ['legacy_ncal:UnionOfEventFreebusy'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'UnionParentClass',
         'name': 'UnionOfEventFreebusy',
         'slots': ['dtend'],
         'title': 'UnionOfEventFreebusy'})

    dtend: Optional[str] = Field(default=None, title="dtend", description="""This property specifies the date and time that a calendar component ends. Inspired by RFC 2445 sec. 4.8.2.2""", json_schema_extra = { "linkml_meta": {'description': 'This property specifies the date and time that a calendar '
                        'component ends. Inspired by RFC 2445 sec. 4.8.2.2',
         'domain': 'UnionOfEventFreebusy',
         'domain_of': ['UnionOfEventFreebusy'],
         'exact_mappings': ['legacy_ncal:dtend'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'dtend',
         'owner': 'UnionOfEventFreebusy',
         'range': 'NcalDateTime',
         'required': False,
         'slot_uri': 'ncal:dtend',
         'title': 'dtend'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'UnionOfEventFreebusy',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class UnionOfEventFreebusyJournalTodo(UnionParentClass):
    """
    The source gives no description.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:UnionOfEventFreebusyJournalTodo',
         'description': 'The source gives no description.',
         'exact_mappings': ['legacy_ncal:UnionOfEventFreebusyJournalTodo'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'UnionParentClass',
         'name': 'UnionOfEventFreebusyJournalTodo',
         'slots': ['contact',
                   'contactAltRep',
                   'dtstamp',
                   'organizer',
                   'requestStatus',
                   'uid',
                   'url'],
         'title': 'UnionOfEventFreebusyJournalTodo'})

    contact: Optional[list[str]] = Field(default=None, title="contact", description="""The property is used to represent contact information or alternately a reference to contact information associated with the calendar component. Inspired by RFC 2445 sec. 4.8.4.2 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the contactAltRep property.RFC doesn't define any format for the string.""", json_schema_extra = { "linkml_meta": {'description': 'The property is used to represent contact information or '
                        'alternately a reference to contact information associated '
                        'with the calendar component. Inspired by RFC 2445 sec. '
                        '4.8.4.2 with the following reservations: the LANGUAGE '
                        'parameter has been discarded. Please use xml:lang literals to '
                        'express language. For the ALTREP parameter use the '
                        "contactAltRep property.RFC doesn't define any format for the "
                        'string.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:contact'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'contact',
         'owner': 'UnionOfEventFreebusyJournalTodo',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:contact',
         'title': 'contact'} })
    contactAltRep: Optional[list[str]] = Field(default=None, title="contactAltRep", description="""Alternate representation of the contact property. Introduced to cover 
the ALTREP parameter of the CONTACT property. See 
documentation of ncal:contact for details.""", json_schema_extra = { "linkml_meta": {'description': 'Alternate representation of the contact property. Introduced '
                        'to cover \n'
                        'the ALTREP parameter of the CONTACT property. See \n'
                        'documentation of ncal:contact for details.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:contactAltRep'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'contactAltRep',
         'owner': 'UnionOfEventFreebusyJournalTodo',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:contactAltRep',
         'title': 'contactAltRep'} })
    dtstamp: Optional[datetime ] = Field(default=None, title="dtstamp", description="""The property indicates the date/time that the instance of the iCalendar object was created. Inspired by RFC 2445 sec. 4.8.7.1. Note that the RFC allows ONLY UTC values for this property.""", json_schema_extra = { "linkml_meta": {'description': 'The property indicates the date/time that the instance of the '
                        'iCalendar object was created. Inspired by RFC 2445 sec. '
                        '4.8.7.1. Note that the RFC allows ONLY UTC values for this '
                        'property.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:dtstamp'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'dtstamp',
         'owner': 'UnionOfEventFreebusyJournalTodo',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'ncal:dtstamp',
         'title': 'dtstamp'} })
    organizer: Optional[list[str]] = Field(default=None, title="organizer", description="""The property defines the organizer for a calendar component. Inspired by RFC 2445 sec. 4.8.4.3. Originally this property accepted many parameters. The Organizer class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance.""", json_schema_extra = { "linkml_meta": {'description': 'The property defines the organizer for a calendar component. '
                        'Inspired by RFC 2445 sec. 4.8.4.3. Originally this property '
                        'accepted many parameters. The Organizer class has been '
                        'introduced to express them all. Note that NCAL is aligned '
                        'with NCO. The actual value (of the CAL-ADDRESS type) is '
                        'expressed as an instance of nco:Contact. Remember that the CN '
                        'parameter has been removed from NCAL. Instead that value '
                        'should be expressed using nco:fullname property of the above '
                        'mentioned nco:Contact instance.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:organizer'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'organizer',
         'owner': 'UnionOfEventFreebusyJournalTodo',
         'range': 'Organizer',
         'required': False,
         'slot_uri': 'ncal:organizer',
         'title': 'organizer'} })
    requestStatus: Optional[str] = Field(default=None, title="requestStatus", description="""This property defines the status code returned for a scheduling request. Inspired by RFC 2445 sec. 4.8.8.2. Original value of this property was a four-element structure. The RequestStatus class has been introduced to express it. In RFC 2445 this property could have the LANGUAGE parameter. This has been discarded in this ontology. Use xml:lang literals to express it if necessary.""", json_schema_extra = { "linkml_meta": {'description': 'This property defines the status code returned for a '
                        'scheduling request. Inspired by RFC 2445 sec. 4.8.8.2. '
                        'Original value of this property was a four-element structure. '
                        'The RequestStatus class has been introduced to express it. In '
                        'RFC 2445 this property could have the LANGUAGE parameter. '
                        'This has been discarded in this ontology. Use xml:lang '
                        'literals to express it if necessary.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:requestStatus'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'requestStatus',
         'owner': 'UnionOfEventFreebusyJournalTodo',
         'range': 'RequestStatus',
         'required': False,
         'slot_uri': 'ncal:requestStatus',
         'title': 'requestStatus'} })
    uid: Optional[str] = Field(default=None, title="uid", description="""This property defines the persistent, globally unique identifier for the calendar component. Inspired by the RFC 2445 sec 4.8.4.7""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#identifier'],
         'description': 'This property defines the persistent, globally unique '
                        'identifier for the calendar component. Inspired by the RFC '
                        '2445 sec 4.8.4.7',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:uid'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'uid',
         'owner': 'UnionOfEventFreebusyJournalTodo',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:uid',
         'title': 'uid'} })
    url: Optional[str] = Field(default=None, title="url", description="""This property defines a Uniform Resource Locator (URL) associated with the iCalendar object. Inspired by the RFC 2445 sec. 4.8.4.6. Original range had been specified as URI.""", json_schema_extra = { "linkml_meta": {'description': 'This property defines a Uniform Resource Locator (URL) '
                        'associated with the iCalendar object. Inspired by the RFC '
                        '2445 sec. 4.8.4.6. Original range had been specified as URI.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:url'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'url',
         'owner': 'UnionOfEventFreebusyJournalTodo',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:url',
         'title': 'url'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'UnionOfEventFreebusyJournalTodo',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class UnionOfEventJournalTimezoneTodo(UnionParentClass):
    """
    The source gives no description.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:UnionOfEventJournalTimezoneTodo',
         'description': 'The source gives no description.',
         'exact_mappings': ['legacy_ncal:UnionOfEventJournalTimezoneTodo'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'UnionParentClass',
         'name': 'UnionOfEventJournalTimezoneTodo',
         'slots': ['exdate', 'lastModified', 'recurrenceId'],
         'title': 'UnionOfEventJournalTimezoneTodo'})

    exdate: Optional[list[str]] = Field(default=None, title="exdate", description="""This property defines the list of date/time exceptions for a recurring calendar component. Inspired by RFC 2445 sec. 4.8.5.1""", json_schema_extra = { "linkml_meta": {'description': 'This property defines the list of date/time exceptions for a '
                        'recurring calendar component. Inspired by RFC 2445 sec. '
                        '4.8.5.1',
         'domain': 'UnionOfEventJournalTimezoneTodo',
         'domain_of': ['UnionOfEventJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:exdate'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'exdate',
         'owner': 'UnionOfEventJournalTimezoneTodo',
         'range': 'NcalDateTime',
         'required': False,
         'slot_uri': 'ncal:exdate',
         'title': 'exdate'} })
    lastModified: Optional[datetime ] = Field(default=None, title="lastModified", description="""The property specifies the date and time that the information associated with the calendar component was last revised in the calendar store. Note: This is analogous to the modification date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.3. Note that the RFC allows ONLY UTC time values for this property.""", json_schema_extra = { "linkml_meta": {'description': 'The property specifies the date and time that the information '
                        'associated with the calendar component was last revised in '
                        'the calendar store. Note: This is analogous to the '
                        'modification date and time for a file in the file system. '
                        'Inspired by RFC 2445 sec. 4.8.7.3. Note that the RFC allows '
                        'ONLY UTC time values for this property.',
         'domain': 'UnionOfEventJournalTimezoneTodo',
         'domain_of': ['UnionOfEventJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:lastModified'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'lastModified',
         'owner': 'UnionOfEventJournalTimezoneTodo',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'ncal:lastModified',
         'title': 'lastModified'} })
    recurrenceId: Optional[str] = Field(default=None, title="recurrenceId", description="""This property is used in conjunction with the \"UID\" and \"SEQUENCE\" property to identify a specific instance of a recurring \"VEVENT\", \"VTODO\" or \"VJOURNAL\" calendar component. The property value is the effective value of the \"DTSTART\" property of the recurrence instance. Inspired by the RFC 2445 sec. 4.8.4.4""", json_schema_extra = { "linkml_meta": {'description': 'This property is used in conjunction with the "UID" and '
                        '"SEQUENCE" property to identify a specific instance of a '
                        'recurring "VEVENT", "VTODO" or "VJOURNAL" calendar component. '
                        'The property value is the effective value of the "DTSTART" '
                        'property of the recurrence instance. Inspired by the RFC 2445 '
                        'sec. 4.8.4.4',
         'domain': 'UnionOfEventJournalTimezoneTodo',
         'domain_of': ['UnionOfEventJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:recurrenceId'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'recurrenceId',
         'owner': 'UnionOfEventJournalTimezoneTodo',
         'range': 'RecurrenceIdentifier',
         'required': False,
         'slot_uri': 'ncal:recurrenceId',
         'title': 'recurrenceId'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'UnionOfEventJournalTimezoneTodo',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class UnionOfEventJournalTodo(UnionParentClass):
    """
    The source gives no description.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:UnionOfEventJournalTodo',
         'description': 'The source gives no description.',
         'exact_mappings': ['legacy_ncal:UnionOfEventJournalTodo'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'UnionParentClass',
         'name': 'UnionOfEventJournalTodo',
         'slots': ['categories',
                   'class',
                   'created',
                   'exrule',
                   'ncalRelation',
                   'relatedToChild',
                   'relatedToParent',
                   'relatedToSibling',
                   'sequence'],
         'title': 'UnionOfEventJournalTodo'})

    categories: Optional[list[str]] = Field(default=None, title="categories", description="""Categories for a calendar component. Inspired by RFC 2445 sec 4.8.1.2 with the following reservations: The LANGUAGE parameter has been discarded. Please use xml:lang literals to express multiple languages. This property can specify multiple comma-separated categories. The order of categories doesn't matter. Please use a separate triple for each category.""", json_schema_extra = { "linkml_meta": {'description': 'Categories for a calendar component. Inspired by RFC 2445 sec '
                        '4.8.1.2 with the following reservations: The LANGUAGE '
                        'parameter has been discarded. Please use xml:lang literals to '
                        'express multiple languages. This property can specify '
                        'multiple comma-separated categories. The order of categories '
                        "doesn't matter. Please use a separate triple for each "
                        'category.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:categories'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'categories',
         'owner': 'UnionOfEventJournalTodo',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:categories',
         'title': 'categories'} })
    class_: Optional[str] = Field(default=None, alias="class", title="class", description="""Defines the access classification for a calendar component. Inspired by RFC 2445 sec. 4.8.1.3 with the following reservations:  this property has limited vocabulary. Possible values are:  PUBLIC, PRIVATE and CONFIDENTIAL. The default is PUBLIC. Those values are expressed as instances of the AccessClassification class. The user may create his/her own if necessary.""", json_schema_extra = { "linkml_meta": {'description': 'Defines the access classification for a calendar component. '
                        'Inspired by RFC 2445 sec. 4.8.1.3 with the following '
                        'reservations:  this property has limited vocabulary. Possible '
                        'values are:  PUBLIC, PRIVATE and CONFIDENTIAL. The default is '
                        'PUBLIC. Those values are expressed as instances of the '
                        'AccessClassification class. The user may create his/her own '
                        'if necessary.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:class'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'class',
         'owner': 'UnionOfEventJournalTodo',
         'range': 'AccessClassification',
         'required': False,
         'slot_uri': 'ncal:class',
         'title': 'class'} })
    created: Optional[datetime ] = Field(default=None, title="created", description="""This property specifies the date and time that the calendar information was created by the calendar user agent in the calendar store. Note: This is analogous to the creation date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.1. Note that this property is a subproperty of nie:created. The domain of nie:created is nie:DataObject. It is not a superclass of UnionOf_Vevent_Vjournal_Vtodo, but since that union is conceived as an 'abstract' class, and in real-life all resources referenced by this property will also be DataObjects, than this shouldn't cause too much of a problem. Note that RFC allows ONLY UTC time values for this property.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#created'],
         'description': 'This property specifies the date and time that the calendar '
                        'information was created by the calendar user agent in the '
                        'calendar store. Note: This is analogous to the creation date '
                        'and time for a file in the file system. Inspired by RFC 2445 '
                        'sec. 4.8.7.1. Note that this property is a subproperty of '
                        'nie:created. The domain of nie:created is nie:DataObject. It '
                        'is not a superclass of UnionOf_Vevent_Vjournal_Vtodo, but '
                        "since that union is conceived as an 'abstract' class, and in "
                        'real-life all resources referenced by this property will also '
                        "be DataObjects, than this shouldn't cause too much of a "
                        'problem. Note that RFC allows ONLY UTC time values for this '
                        'property.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:created'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'created',
         'owner': 'UnionOfEventJournalTodo',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'ncal:created',
         'title': 'created'} })
    exrule: Optional[list[str]] = Field(default=None, title="exrule", description="""This property defines a rule or repeating pattern for an exception to a recurrence set. Inspired by RFC 2445 sec. 4.8.5.2.""", json_schema_extra = { "linkml_meta": {'description': 'This property defines a rule or repeating pattern for an '
                        'exception to a recurrence set. Inspired by RFC 2445 sec. '
                        '4.8.5.2.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:exrule'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'exrule',
         'owner': 'UnionOfEventJournalTodo',
         'range': 'RecurrenceRule',
         'required': False,
         'slot_uri': 'ncal:exrule',
         'title': 'exrule'} })
    ncalRelation: Optional[list[str]] = Field(default=None, title="ncalRelation", description="""A common superproperty for all types of ncal relations. It is not to be used directly.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/relation'],
         'description': 'A common superproperty for all types of ncal relations. It is '
                        'not to be used directly.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:ncalRelation'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'ncalRelation',
         'owner': 'UnionOfEventJournalTodo',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:ncalRelation',
         'title': 'ncalRelation'} })
    relatedToChild: Optional[list[str]] = Field(default=None, title="relatedToChild", description="""The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with RELTYPE=CHILD parameter.""", json_schema_extra = { "linkml_meta": {'description': 'The property is used to represent a relationship or reference '
                        'between one calendar component and another. Inspired by RFC '
                        '2445 sec. 4.8.4.5. Originally this property had a RELTYPE '
                        'parameter. It has been decided to introduce three different '
                        'properties to express the values of that parameter. This '
                        'property expresses the RELATED-TO property with RELTYPE=CHILD '
                        'parameter.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:relatedToChild'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'ncalRelation',
         'multivalued': True,
         'name': 'relatedToChild',
         'owner': 'UnionOfEventJournalTodo',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:relatedToChild',
         'title': 'relatedToChild'} })
    relatedToParent: Optional[list[str]] = Field(default=None, title="relatedToParent", description="""The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided that it is more natural to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with no RELTYPE parameter (the default value is PARENT), or with explicit RELTYPE=PARENT parameter.""", json_schema_extra = { "linkml_meta": {'description': 'The property is used to represent a relationship or reference '
                        'between one calendar component and another. Inspired by RFC '
                        '2445 sec. 4.8.4.5. Originally this property had a RELTYPE '
                        'parameter. It has been decided that it is more natural to '
                        'introduce three different properties to express the values of '
                        'that parameter. This property expresses the RELATED-TO '
                        'property with no RELTYPE parameter (the default value is '
                        'PARENT), or with explicit RELTYPE=PARENT parameter.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:relatedToParent'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'ncalRelation',
         'multivalued': True,
         'name': 'relatedToParent',
         'owner': 'UnionOfEventJournalTodo',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:relatedToParent',
         'title': 'relatedToParent'} })
    relatedToSibling: Optional[list[str]] = Field(default=None, title="relatedToSibling", description="""The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided that it is more natural to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with RELTYPE=SIBLING parameter.""", json_schema_extra = { "linkml_meta": {'description': 'The property is used to represent a relationship or reference '
                        'between one calendar component and another. Inspired by RFC '
                        '2445 sec. 4.8.4.5. Originally this property had a RELTYPE '
                        'parameter. It has been decided that it is more natural to '
                        'introduce three different properties to express the values of '
                        'that parameter. This property expresses the RELATED-TO '
                        'property with RELTYPE=SIBLING parameter.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:relatedToSibling'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'ncalRelation',
         'multivalued': True,
         'name': 'relatedToSibling',
         'owner': 'UnionOfEventJournalTodo',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:relatedToSibling',
         'title': 'relatedToSibling'} })
    sequence: Optional[int] = Field(default=None, title="sequence", description="""This property defines the revision sequence number of the calendar component within a sequence of revisions. Inspired by RFC 2445 sec. 4.8.7.4""", json_schema_extra = { "linkml_meta": {'description': 'This property defines the revision sequence number of the '
                        'calendar component within a sequence of revisions. Inspired '
                        'by RFC 2445 sec. 4.8.7.4',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:sequence'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'sequence',
         'owner': 'UnionOfEventJournalTodo',
         'range': 'integer',
         'required': False,
         'slot_uri': 'ncal:sequence',
         'title': 'sequence'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'UnionOfEventJournalTodo',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class UnionOfEventTodo(UnionParentClass):
    """
    The source gives no description.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:UnionOfEventTodo',
         'description': 'The source gives no description.',
         'exact_mappings': ['legacy_ncal:UnionOfEventTodo'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'UnionParentClass',
         'name': 'UnionOfEventTodo',
         'slots': ['geo',
                   'hasAlarm',
                   'location',
                   'locationAltRep',
                   'priority',
                   'resources',
                   'resourcesAltRep'],
         'title': 'UnionOfEventTodo'})

    geo: Optional[str] = Field(default=None, title="geo", description="""This property specifies information related to the global position for the activity specified by a calendar component. Inspired by RFC 2445 sec. 4.8.1.6""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'http://www.w3.org/2003/01/geo/wgs84_pos#Point'}},
         'description': 'This property specifies information related to the global '
                        'position for the activity specified by a calendar component. '
                        'Inspired by RFC 2445 sec. 4.8.1.6',
         'domain': 'UnionOfEventTodo',
         'domain_of': ['UnionOfEventTodo'],
         'exact_mappings': ['legacy_ncal:geo'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'geo',
         'owner': 'UnionOfEventTodo',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:geo',
         'title': 'geo'} })
    hasAlarm: Optional[list[str]] = Field(default=None, title="hasAlarm", description="""Links an event or a todo with a DataObject that can be interpreted as an alarm. This property has no direct equivalent in the RFC 2445. It has been provided to express this relation.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasPart'],
         'description': 'Links an event or a todo with a DataObject that can be '
                        'interpreted as an alarm. This property has no direct '
                        'equivalent in the RFC 2445. It has been provided to express '
                        'this relation.',
         'domain': 'UnionOfEventTodo',
         'domain_of': ['UnionOfEventTodo'],
         'exact_mappings': ['legacy_ncal:hasAlarm'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'hasAlarm',
         'owner': 'UnionOfEventTodo',
         'range': 'CalendarDataObject',
         'required': False,
         'slot_uri': 'ncal:hasAlarm',
         'title': 'hasAlarm'} })
    location: Optional[str] = Field(default=None, title="location", description="""Defines the intended venue for the activity defined by a calendar component. Inspired by RFC 2445 sec 4.8.1.7 with the following reservations:  the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language.  For the ALTREP parameter use the locationAltRep property.""", json_schema_extra = { "linkml_meta": {'description': 'Defines the intended venue for the activity defined by a '
                        'calendar component. Inspired by RFC 2445 sec 4.8.1.7 with the '
                        'following reservations:  the LANGUAGE parameter has been '
                        'discarded. Please use xml:lang literals to express language.  '
                        'For the ALTREP parameter use the locationAltRep property.',
         'domain': 'UnionOfEventTodo',
         'domain_of': ['UnionOfEventTodo'],
         'exact_mappings': ['legacy_ncal:location'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'location',
         'owner': 'UnionOfEventTodo',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:location',
         'title': 'location'} })
    locationAltRep: Optional[list[str]] = Field(default=None, title="locationAltRep", description="""Alternate representation of the event or todo location. 
Introduced to cover the ALTREP parameter of the LOCATION 
property. See documentation of ncal:location for details.""", json_schema_extra = { "linkml_meta": {'description': 'Alternate representation of the event or todo location. \n'
                        'Introduced to cover the ALTREP parameter of the LOCATION \n'
                        'property. See documentation of ncal:location for details.',
         'domain': 'UnionOfEventTodo',
         'domain_of': ['UnionOfEventTodo'],
         'exact_mappings': ['legacy_ncal:locationAltRep'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'locationAltRep',
         'owner': 'UnionOfEventTodo',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:locationAltRep',
         'title': 'locationAltRep'} })
    priority: Optional[int] = Field(default=None, title="priority", description="""The property defines the relative priority for a calendar component. Inspired by RFC 2445 sec. 4.8.1.9""", json_schema_extra = { "linkml_meta": {'description': 'The property defines the relative priority for a calendar '
                        'component. Inspired by RFC 2445 sec. 4.8.1.9',
         'domain': 'UnionOfEventTodo',
         'domain_of': ['UnionOfEventTodo'],
         'exact_mappings': ['legacy_ncal:priority'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'priority',
         'owner': 'UnionOfEventTodo',
         'range': 'integer',
         'required': False,
         'slot_uri': 'ncal:priority',
         'title': 'priority'} })
    resources: Optional[list[str]] = Field(default=None, title="resources", description="""Defines the equipment or resources anticipated for an activity specified by a calendar entity. Inspired by RFC 2445 sec. 4.8.1.10 with the following reservations:  the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the resourcesAltRep property. This property specifies multiple resources. The order is not important. it is recommended to introduce a separate triple for each resource.""", json_schema_extra = { "linkml_meta": {'description': 'Defines the equipment or resources anticipated for an '
                        'activity specified by a calendar entity. Inspired by RFC 2445 '
                        'sec. 4.8.1.10 with the following reservations:  the LANGUAGE '
                        'parameter has been discarded. Please use xml:lang literals to '
                        'express language. For the ALTREP parameter use the '
                        'resourcesAltRep property. This property specifies multiple '
                        'resources. The order is not important. it is recommended to '
                        'introduce a separate triple for each resource.',
         'domain': 'UnionOfEventTodo',
         'domain_of': ['UnionOfEventTodo'],
         'exact_mappings': ['legacy_ncal:resources'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'resources',
         'owner': 'UnionOfEventTodo',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:resources',
         'title': 'resources'} })
    resourcesAltRep: Optional[list[str]] = Field(default=None, title="resourcesAltRep", description="""Alternate representation of the resources needed for an event or todo. Introduced to cover the ALTREP parameter of the resources property. See documentation for ncal:resources for details.""", json_schema_extra = { "linkml_meta": {'description': 'Alternate representation of the resources needed for an event '
                        'or todo. Introduced to cover the ALTREP parameter of the '
                        'resources property. See documentation for ncal:resources for '
                        'details.',
         'domain': 'UnionOfEventTodo',
         'domain_of': ['UnionOfEventTodo'],
         'exact_mappings': ['legacy_ncal:resourcesAltRep'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'resourcesAltRep',
         'owner': 'UnionOfEventTodo',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:resourcesAltRep',
         'title': 'resourcesAltRep'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'UnionOfEventTodo',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo(UnionParentClass):
    """
    The source gives no description.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
         'description': 'The source gives no description.',
         'exact_mappings': ['legacy_ncal:UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'UnionParentClass',
         'name': 'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
         'slots': ['comment', 'commentAltRep'],
         'title': 'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo'})

    comment: Optional[list[str]] = Field(default=None, title="comment", description="""Non-processing information intended to provide a comment to the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the following reservations:  the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the commentAltRep property.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#comment'],
         'description': 'Non-processing information intended to provide a comment to '
                        'the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the '
                        'following reservations:  the LANGUAGE parameter has been '
                        'discarded. Please use xml:lang literals to express language. '
                        'For the ALTREP parameter use the commentAltRep property.',
         'domain': 'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:comment'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'comment',
         'owner': 'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:comment',
         'title': 'comment'} })
    commentAltRep: Optional[list[str]] = Field(default=None, title="commentAltRep", description="""Alternate representation of the comment. Introduced to cover 
the ALTREP parameter of the COMMENT property. See 
documentation of ncal:comment for details.""", json_schema_extra = { "linkml_meta": {'description': 'Alternate representation of the comment. Introduced to '
                        'cover \n'
                        'the ALTREP parameter of the COMMENT property. See \n'
                        'documentation of ncal:comment for details.',
         'domain': 'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:commentAltRep'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'commentAltRep',
         'owner': 'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:commentAltRep',
         'title': 'commentAltRep'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class UnionOfTimezoneObservanceEventFreebusyTimezoneTodo(UnionParentClass):
    """
    The source gives no description.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:UnionOfTimezoneObservanceEventFreebusyTimezoneTodo',
         'description': 'The source gives no description.',
         'exact_mappings': ['legacy_ncal:UnionOfTimezoneObservanceEventFreebusyTimezoneTodo'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'UnionParentClass',
         'name': 'UnionOfTimezoneObservanceEventFreebusyTimezoneTodo',
         'slots': ['dtstart'],
         'title': 'UnionOfTimezoneObservanceEventFreebusyTimezoneTodo'})

    dtstart: Optional[str] = Field(default=None, title="dtstart", description="""This property specifies when the calendar component begins. Inspired by RFC 2445 sec. 4.8.2.4""", json_schema_extra = { "linkml_meta": {'description': 'This property specifies when the calendar component begins. '
                        'Inspired by RFC 2445 sec. 4.8.2.4',
         'domain': 'UnionOfTimezoneObservanceEventFreebusyTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventFreebusyTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:dtstart'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'dtstart',
         'owner': 'UnionOfTimezoneObservanceEventFreebusyTimezoneTodo',
         'range': 'NcalDateTime',
         'required': False,
         'slot_uri': 'ncal:dtstart',
         'title': 'dtstart'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'UnionOfTimezoneObservanceEventFreebusyTimezoneTodo',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Freebusy(UnionOfTimezoneObservanceEventFreebusyTimezoneTodo, UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo, UnionOfEventFreebusyJournalTodo, UnionOfEventFreebusy, UnionOfAlarmEventFreebusyTodo, UnionOfAlarmEventFreebusyJournalTodo):
    """
    Provide a grouping of component properties that describe either a request for free/busy time, describe a response to a request for free/busy time or describe a published set of busy time.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
         'class_uri': 'ncal:Freebusy',
         'description': 'Provide a grouping of component properties that describe '
                        'either a request for free/busy time, describe a response to a '
                        'request for free/busy time or describe a published set of '
                        'busy time.',
         'exact_mappings': ['legacy_ncal:Freebusy'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'UnionOfAlarmEventFreebusyJournalTodo',
         'mixins': ['UnionOfAlarmEventFreebusyTodo',
                    'UnionOfEventFreebusy',
                    'UnionOfEventFreebusyJournalTodo',
                    'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
                    'UnionOfTimezoneObservanceEventFreebusyTimezoneTodo'],
         'name': 'Freebusy',
         'slots': ['freebusy'],
         'title': 'Freebusy'})

    freebusy: Optional[list[str]] = Field(default=None, title="freebusy", description="""The property defines one or more free or busy time intervals. Inspired by RFC 2445 sec. 4.8.2.6. Note that the periods specified by this property can only be expressed with UTC times. Originally this property could have many comma-separated values. Please use a separate triple for each value.""", json_schema_extra = { "linkml_meta": {'description': 'The property defines one or more free or busy time intervals. '
                        'Inspired by RFC 2445 sec. 4.8.2.6. Note that the periods '
                        'specified by this property can only be expressed with UTC '
                        'times. Originally this property could have many '
                        'comma-separated values. Please use a separate triple for each '
                        'value.',
         'domain': 'Freebusy',
         'domain_of': ['Freebusy'],
         'exact_mappings': ['legacy_ncal:freebusy'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'freebusy',
         'owner': 'Freebusy',
         'range': 'FreebusyPeriod',
         'required': False,
         'slot_uri': 'ncal:freebusy',
         'title': 'freebusy'} })
    duration: Optional[str] = Field(default=None, title="duration", description="""The property specifies a positive duration of time. Inspired by RFC 2445 sec. 4.8.2.5""", json_schema_extra = { "linkml_meta": {'description': 'The property specifies a positive duration of time. Inspired '
                        'by RFC 2445 sec. 4.8.2.5',
         'domain': 'UnionOfAlarmEventFreebusyTodo',
         'domain_of': ['UnionOfAlarmEventFreebusyTodo'],
         'exact_mappings': ['legacy_ncal:duration'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'duration',
         'owner': 'Freebusy',
         'range': 'xsdDuration',
         'required': False,
         'slot_uri': 'ncal:duration',
         'title': 'duration'} })
    dtend: Optional[str] = Field(default=None, title="dtend", description="""This property specifies the date and time that a calendar component ends. Inspired by RFC 2445 sec. 4.8.2.2""", json_schema_extra = { "linkml_meta": {'description': 'This property specifies the date and time that a calendar '
                        'component ends. Inspired by RFC 2445 sec. 4.8.2.2',
         'domain': 'UnionOfEventFreebusy',
         'domain_of': ['UnionOfEventFreebusy'],
         'exact_mappings': ['legacy_ncal:dtend'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'dtend',
         'owner': 'Freebusy',
         'range': 'NcalDateTime',
         'required': False,
         'slot_uri': 'ncal:dtend',
         'title': 'dtend'} })
    contact: Optional[list[str]] = Field(default=None, title="contact", description="""The property is used to represent contact information or alternately a reference to contact information associated with the calendar component. Inspired by RFC 2445 sec. 4.8.4.2 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the contactAltRep property.RFC doesn't define any format for the string.""", json_schema_extra = { "linkml_meta": {'description': 'The property is used to represent contact information or '
                        'alternately a reference to contact information associated '
                        'with the calendar component. Inspired by RFC 2445 sec. '
                        '4.8.4.2 with the following reservations: the LANGUAGE '
                        'parameter has been discarded. Please use xml:lang literals to '
                        'express language. For the ALTREP parameter use the '
                        "contactAltRep property.RFC doesn't define any format for the "
                        'string.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:contact'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'contact',
         'owner': 'Freebusy',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:contact',
         'title': 'contact'} })
    contactAltRep: Optional[list[str]] = Field(default=None, title="contactAltRep", description="""Alternate representation of the contact property. Introduced to cover 
the ALTREP parameter of the CONTACT property. See 
documentation of ncal:contact for details.""", json_schema_extra = { "linkml_meta": {'description': 'Alternate representation of the contact property. Introduced '
                        'to cover \n'
                        'the ALTREP parameter of the CONTACT property. See \n'
                        'documentation of ncal:contact for details.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:contactAltRep'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'contactAltRep',
         'owner': 'Freebusy',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:contactAltRep',
         'title': 'contactAltRep'} })
    dtstamp: Optional[datetime ] = Field(default=None, title="dtstamp", description="""The property indicates the date/time that the instance of the iCalendar object was created. Inspired by RFC 2445 sec. 4.8.7.1. Note that the RFC allows ONLY UTC values for this property.""", json_schema_extra = { "linkml_meta": {'description': 'The property indicates the date/time that the instance of the '
                        'iCalendar object was created. Inspired by RFC 2445 sec. '
                        '4.8.7.1. Note that the RFC allows ONLY UTC values for this '
                        'property.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:dtstamp'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'dtstamp',
         'owner': 'Freebusy',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'ncal:dtstamp',
         'title': 'dtstamp'} })
    organizer: Optional[list[str]] = Field(default=None, title="organizer", description="""The property defines the organizer for a calendar component. Inspired by RFC 2445 sec. 4.8.4.3. Originally this property accepted many parameters. The Organizer class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance.""", json_schema_extra = { "linkml_meta": {'description': 'The property defines the organizer for a calendar component. '
                        'Inspired by RFC 2445 sec. 4.8.4.3. Originally this property '
                        'accepted many parameters. The Organizer class has been '
                        'introduced to express them all. Note that NCAL is aligned '
                        'with NCO. The actual value (of the CAL-ADDRESS type) is '
                        'expressed as an instance of nco:Contact. Remember that the CN '
                        'parameter has been removed from NCAL. Instead that value '
                        'should be expressed using nco:fullname property of the above '
                        'mentioned nco:Contact instance.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:organizer'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'organizer',
         'owner': 'Freebusy',
         'range': 'Organizer',
         'required': False,
         'slot_uri': 'ncal:organizer',
         'title': 'organizer'} })
    requestStatus: Optional[str] = Field(default=None, title="requestStatus", description="""This property defines the status code returned for a scheduling request. Inspired by RFC 2445 sec. 4.8.8.2. Original value of this property was a four-element structure. The RequestStatus class has been introduced to express it. In RFC 2445 this property could have the LANGUAGE parameter. This has been discarded in this ontology. Use xml:lang literals to express it if necessary.""", json_schema_extra = { "linkml_meta": {'description': 'This property defines the status code returned for a '
                        'scheduling request. Inspired by RFC 2445 sec. 4.8.8.2. '
                        'Original value of this property was a four-element structure. '
                        'The RequestStatus class has been introduced to express it. In '
                        'RFC 2445 this property could have the LANGUAGE parameter. '
                        'This has been discarded in this ontology. Use xml:lang '
                        'literals to express it if necessary.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:requestStatus'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'requestStatus',
         'owner': 'Freebusy',
         'range': 'RequestStatus',
         'required': False,
         'slot_uri': 'ncal:requestStatus',
         'title': 'requestStatus'} })
    uid: Optional[str] = Field(default=None, title="uid", description="""This property defines the persistent, globally unique identifier for the calendar component. Inspired by the RFC 2445 sec 4.8.4.7""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#identifier'],
         'description': 'This property defines the persistent, globally unique '
                        'identifier for the calendar component. Inspired by the RFC '
                        '2445 sec 4.8.4.7',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:uid'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'uid',
         'owner': 'Freebusy',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:uid',
         'title': 'uid'} })
    url: Optional[str] = Field(default=None, title="url", description="""This property defines a Uniform Resource Locator (URL) associated with the iCalendar object. Inspired by the RFC 2445 sec. 4.8.4.6. Original range had been specified as URI.""", json_schema_extra = { "linkml_meta": {'description': 'This property defines a Uniform Resource Locator (URL) '
                        'associated with the iCalendar object. Inspired by the RFC '
                        '2445 sec. 4.8.4.6. Original range had been specified as URI.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:url'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'url',
         'owner': 'Freebusy',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:url',
         'title': 'url'} })
    comment: Optional[list[str]] = Field(default=None, title="comment", description="""Non-processing information intended to provide a comment to the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the following reservations:  the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the commentAltRep property.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#comment'],
         'description': 'Non-processing information intended to provide a comment to '
                        'the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the '
                        'following reservations:  the LANGUAGE parameter has been '
                        'discarded. Please use xml:lang literals to express language. '
                        'For the ALTREP parameter use the commentAltRep property.',
         'domain': 'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:comment'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'comment',
         'owner': 'Freebusy',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:comment',
         'title': 'comment'} })
    commentAltRep: Optional[list[str]] = Field(default=None, title="commentAltRep", description="""Alternate representation of the comment. Introduced to cover 
the ALTREP parameter of the COMMENT property. See 
documentation of ncal:comment for details.""", json_schema_extra = { "linkml_meta": {'description': 'Alternate representation of the comment. Introduced to '
                        'cover \n'
                        'the ALTREP parameter of the COMMENT property. See \n'
                        'documentation of ncal:comment for details.',
         'domain': 'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:commentAltRep'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'commentAltRep',
         'owner': 'Freebusy',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:commentAltRep',
         'title': 'commentAltRep'} })
    dtstart: Optional[str] = Field(default=None, title="dtstart", description="""This property specifies when the calendar component begins. Inspired by RFC 2445 sec. 4.8.2.4""", json_schema_extra = { "linkml_meta": {'description': 'This property specifies when the calendar component begins. '
                        'Inspired by RFC 2445 sec. 4.8.2.4',
         'domain': 'UnionOfTimezoneObservanceEventFreebusyTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventFreebusyTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:dtstart'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'dtstart',
         'owner': 'Freebusy',
         'range': 'NcalDateTime',
         'required': False,
         'slot_uri': 'ncal:dtstart',
         'title': 'dtstart'} })
    attendee: Optional[list[str]] = Field(default=None, title="attendee", description="""The property defines an \"Attendee\" within a calendar component. Inspired by RFC 2445 sec. 4.8.4.1. Originally this property accepted many parameters. The Attendee class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. The RFC stated that whenever this property is attached to a Valarm instance, the Attendee cannot have any parameters apart from involvedContact.""", json_schema_extra = { "linkml_meta": {'description': 'The property defines an "Attendee" within a calendar '
                        'component. Inspired by RFC 2445 sec. 4.8.4.1. Originally this '
                        'property accepted many parameters. The Attendee class has '
                        'been introduced to express them all. Note that NCAL is '
                        'aligned with NCO. The actual value (of the CAL-ADDRESS type) '
                        'is expressed as an instance of nco:Contact. Remember that the '
                        'CN parameter has been removed from NCAL. Instead that value '
                        'should be expressed using nco:fullname property of the above '
                        'mentioned nco:Contact instance. The RFC stated that whenever '
                        'this property is attached to a Valarm instance, the Attendee '
                        'cannot have any parameters apart from involvedContact.',
         'domain': 'UnionOfAlarmEventFreebusyJournalTodo',
         'domain_of': ['UnionOfAlarmEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:attendee'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'attendee',
         'owner': 'Freebusy',
         'range': 'Attendee',
         'required': False,
         'slot_uri': 'ncal:attendee',
         'title': 'attendee'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Freebusy',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class UnionOfTimezoneObservanceEventJournalTimezoneTodo(UnionParentClass):
    """
    The source gives no description.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:UnionOfTimezoneObservanceEventJournalTimezoneTodo',
         'description': 'The source gives no description.',
         'exact_mappings': ['legacy_ncal:UnionOfTimezoneObservanceEventJournalTimezoneTodo'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'UnionParentClass',
         'name': 'UnionOfTimezoneObservanceEventJournalTimezoneTodo',
         'slots': ['rdate', 'rrule'],
         'title': 'UnionOfTimezoneObservanceEventJournalTimezoneTodo'})

    rdate: Optional[list[str]] = Field(default=None, title="rdate", description="""This property defines the list of date/times for a recurrence set. Inspired by RFC 2445 sec. 4.8.5.3. Note that RFC allows both DATE, DATE-TIME and PERIOD values for this property. That's why the range has been set to NcalTimeEntity.""", json_schema_extra = { "linkml_meta": {'description': 'This property defines the list of date/times for a recurrence '
                        'set. Inspired by RFC 2445 sec. 4.8.5.3. Note that RFC allows '
                        'both DATE, DATE-TIME and PERIOD values for this property. '
                        "That's why the range has been set to NcalTimeEntity.",
         'domain': 'UnionOfTimezoneObservanceEventJournalTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:rdate'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'rdate',
         'owner': 'UnionOfTimezoneObservanceEventJournalTimezoneTodo',
         'range': 'NcalTimeEntity',
         'required': False,
         'slot_uri': 'ncal:rdate',
         'title': 'rdate'} })
    rrule: Optional[list[str]] = Field(default=None, title="rrule", description="""This property defines a rule or repeating pattern for recurring events, to-dos, or time zone definitions. sec. 4.8.5.4""", json_schema_extra = { "linkml_meta": {'description': 'This property defines a rule or repeating pattern for '
                        'recurring events, to-dos, or time zone definitions. sec. '
                        '4.8.5.4',
         'domain': 'UnionOfTimezoneObservanceEventJournalTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:rrule'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'rrule',
         'owner': 'UnionOfTimezoneObservanceEventJournalTimezoneTodo',
         'range': 'RecurrenceRule',
         'required': False,
         'slot_uri': 'ncal:rrule',
         'title': 'rrule'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'UnionOfTimezoneObservanceEventJournalTimezoneTodo',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Event(UnionOfTimezoneObservanceEventJournalTimezoneTodo, UnionOfTimezoneObservanceEventFreebusyTimezoneTodo, UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo, UnionOfEventTodo, UnionOfEventJournalTodo, UnionOfEventJournalTimezoneTodo, UnionOfEventFreebusyJournalTodo, UnionOfEventFreebusy, UnionOfAlarmEventTodo, UnionOfAlarmEventJournalTodo, UnionOfAlarmEventFreebusyTodo, UnionOfAlarmEventFreebusyJournalTodo):
    """
    Provide a grouping of component properties that describe an event.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
         'class_uri': 'ncal:Event',
         'description': 'Provide a grouping of component properties that describe an '
                        'event.',
         'exact_mappings': ['legacy_ncal:Event'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'UnionOfAlarmEventFreebusyJournalTodo',
         'mixins': ['UnionOfAlarmEventFreebusyTodo',
                    'UnionOfAlarmEventJournalTodo',
                    'UnionOfAlarmEventTodo',
                    'UnionOfEventFreebusy',
                    'UnionOfEventFreebusyJournalTodo',
                    'UnionOfEventJournalTimezoneTodo',
                    'UnionOfEventJournalTodo',
                    'UnionOfEventTodo',
                    'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
                    'UnionOfTimezoneObservanceEventFreebusyTimezoneTodo',
                    'UnionOfTimezoneObservanceEventJournalTimezoneTodo'],
         'name': 'Event',
         'slots': ['eventStatus', 'transp'],
         'title': 'Event'})

    eventStatus: Optional[str] = Field(default=None, title="status", description="""Defines the overall status or confirmation for an Event. Based on the STATUS property defined in RFC 2445 sec. 4.8.1.11.""", json_schema_extra = { "linkml_meta": {'description': 'Defines the overall status or confirmation for an Event. '
                        'Based on the STATUS property defined in RFC 2445 sec. '
                        '4.8.1.11.',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_ncal:eventStatus'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'eventStatus',
         'owner': 'Event',
         'range': 'EventStatus',
         'required': False,
         'slot_uri': 'ncal:eventStatus',
         'title': 'status'} })
    transp: Optional[str] = Field(default=None, title="transp", description="""Defines whether an event is transparent or not  to busy time searches. Inspired by RFC 2445 sec.4.8.2.7. Values for this property can be chosen from a limited vocabulary. To express this a TimeTransparency class has been introduced.""", json_schema_extra = { "linkml_meta": {'description': 'Defines whether an event is transparent or not  to busy time '
                        'searches. Inspired by RFC 2445 sec.4.8.2.7. Values for this '
                        'property can be chosen from a limited vocabulary. To express '
                        'this a TimeTransparency class has been introduced.',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_ncal:transp'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'transp',
         'owner': 'Event',
         'range': 'TimeTransparency',
         'required': False,
         'slot_uri': 'ncal:transp',
         'title': 'transp'} })
    duration: Optional[str] = Field(default=None, title="duration", description="""The property specifies a positive duration of time. Inspired by RFC 2445 sec. 4.8.2.5""", json_schema_extra = { "linkml_meta": {'description': 'The property specifies a positive duration of time. Inspired '
                        'by RFC 2445 sec. 4.8.2.5',
         'domain': 'UnionOfAlarmEventFreebusyTodo',
         'domain_of': ['UnionOfAlarmEventFreebusyTodo'],
         'exact_mappings': ['legacy_ncal:duration'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'duration',
         'owner': 'Event',
         'range': 'xsdDuration',
         'required': False,
         'slot_uri': 'ncal:duration',
         'title': 'duration'} })
    attach: Optional[list[str]] = Field(default=None, title="attach", description="""The property provides the capability to associate a document object with a calendar component. Defined in the RFC 2445 sec. 4.8.1.1""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasPart'],
         'description': 'The property provides the capability to associate a document '
                        'object with a calendar component. Defined in the RFC 2445 '
                        'sec. 4.8.1.1',
         'domain': 'UnionOfAlarmEventJournalTodo',
         'domain_of': ['UnionOfAlarmEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:attach'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'attach',
         'owner': 'Event',
         'range': 'Attachment',
         'required': False,
         'slot_uri': 'ncal:attach',
         'title': 'attach'} })
    description: Optional[list[str]] = Field(default=None, title="description", description="""A more complete description of the calendar component, than  that provided by the ncal:summary property.Inspired by RFC 2445 sec. 4.8.1.5 with following reservations:  the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the descriptionAltRep property.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#description'],
         'description': 'A more complete description of the calendar component, than  '
                        'that provided by the ncal:summary property.Inspired by RFC '
                        '2445 sec. 4.8.1.5 with following reservations:  the LANGUAGE '
                        'parameter has been discarded. Please use xml:lang literals to '
                        'express language. For the ALTREP parameter use the '
                        'descriptionAltRep property.',
         'domain': 'UnionOfAlarmEventJournalTodo',
         'domain_of': ['UnionOfAlarmEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:description'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'description',
         'owner': 'Event',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:description',
         'title': 'description'} })
    descriptionAltRep: Optional[list[str]] = Field(default=None, title="descriptionAltRep", description="""Alternate representation of the calendar entity description. Introduced to cover 
the ALTREP parameter of the DESCRIPTION property. See 
documentation of ncal:description for details.""", json_schema_extra = { "linkml_meta": {'description': 'Alternate representation of the calendar entity description. '
                        'Introduced to cover \n'
                        'the ALTREP parameter of the DESCRIPTION property. See \n'
                        'documentation of ncal:description for details.',
         'domain': 'UnionOfAlarmEventJournalTodo',
         'domain_of': ['UnionOfAlarmEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:descriptionAltRep'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'descriptionAltRep',
         'owner': 'Event',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:descriptionAltRep',
         'title': 'descriptionAltRep'} })
    summary: Optional[list[str]] = Field(default=None, title="summary", description="""Defines a short summary or subject for the calendar component. Inspired by RFC 2445 sec 4.8.1.12 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the summaryAltRep property.""", json_schema_extra = { "linkml_meta": {'description': 'Defines a short summary or subject for the calendar '
                        'component. Inspired by RFC 2445 sec 4.8.1.12 with the '
                        'following reservations: the LANGUAGE parameter has been '
                        'discarded. Please use xml:lang literals to express language. '
                        'For the ALTREP parameter use the summaryAltRep property.',
         'domain': 'UnionOfAlarmEventJournalTodo',
         'domain_of': ['UnionOfAlarmEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:summary'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'summary',
         'owner': 'Event',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:summary',
         'title': 'summary'} })
    summaryAltRep: Optional[list[str]] = Field(default=None, title="summaryAltRep", description="""Alternate representation of the comment. Introduced to cover 
the ALTREP parameter of the SUMMARY property. See 
documentation of ncal:summary for details.""", json_schema_extra = { "linkml_meta": {'description': 'Alternate representation of the comment. Introduced to '
                        'cover \n'
                        'the ALTREP parameter of the SUMMARY property. See \n'
                        'documentation of ncal:summary for details.',
         'domain': 'UnionOfAlarmEventJournalTodo',
         'domain_of': ['UnionOfAlarmEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:summaryAltRep'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'summaryAltRep',
         'owner': 'Event',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:summaryAltRep',
         'title': 'summaryAltRep'} })
    trigger: Optional[list[str]] = Field(default=None, title="trigger", description="""This property specifies when an alarm will trigger. Inspired by RFC 2445 sec. 4.8.6.3 Originally the value of this property could accept two types : duration and date-time. To express this fact a Trigger class has been introduced. It also has a related property to account for the RELATED parameter.""", json_schema_extra = { "linkml_meta": {'description': 'This property specifies when an alarm will trigger. Inspired '
                        'by RFC 2445 sec. 4.8.6.3 Originally the value of this '
                        'property could accept two types : duration and date-time. To '
                        'express this fact a Trigger class has been introduced. It '
                        'also has a related property to account for the RELATED '
                        'parameter.',
         'domain': 'UnionOfAlarmEventTodo',
         'domain_of': ['UnionOfAlarmEventTodo'],
         'exact_mappings': ['legacy_ncal:trigger'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'trigger',
         'owner': 'Event',
         'range': 'Trigger',
         'required': False,
         'slot_uri': 'ncal:trigger',
         'title': 'trigger'} })
    dtend: Optional[str] = Field(default=None, title="dtend", description="""This property specifies the date and time that a calendar component ends. Inspired by RFC 2445 sec. 4.8.2.2""", json_schema_extra = { "linkml_meta": {'description': 'This property specifies the date and time that a calendar '
                        'component ends. Inspired by RFC 2445 sec. 4.8.2.2',
         'domain': 'UnionOfEventFreebusy',
         'domain_of': ['UnionOfEventFreebusy'],
         'exact_mappings': ['legacy_ncal:dtend'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'dtend',
         'owner': 'Event',
         'range': 'NcalDateTime',
         'required': False,
         'slot_uri': 'ncal:dtend',
         'title': 'dtend'} })
    contact: Optional[list[str]] = Field(default=None, title="contact", description="""The property is used to represent contact information or alternately a reference to contact information associated with the calendar component. Inspired by RFC 2445 sec. 4.8.4.2 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the contactAltRep property.RFC doesn't define any format for the string.""", json_schema_extra = { "linkml_meta": {'description': 'The property is used to represent contact information or '
                        'alternately a reference to contact information associated '
                        'with the calendar component. Inspired by RFC 2445 sec. '
                        '4.8.4.2 with the following reservations: the LANGUAGE '
                        'parameter has been discarded. Please use xml:lang literals to '
                        'express language. For the ALTREP parameter use the '
                        "contactAltRep property.RFC doesn't define any format for the "
                        'string.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:contact'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'contact',
         'owner': 'Event',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:contact',
         'title': 'contact'} })
    contactAltRep: Optional[list[str]] = Field(default=None, title="contactAltRep", description="""Alternate representation of the contact property. Introduced to cover 
the ALTREP parameter of the CONTACT property. See 
documentation of ncal:contact for details.""", json_schema_extra = { "linkml_meta": {'description': 'Alternate representation of the contact property. Introduced '
                        'to cover \n'
                        'the ALTREP parameter of the CONTACT property. See \n'
                        'documentation of ncal:contact for details.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:contactAltRep'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'contactAltRep',
         'owner': 'Event',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:contactAltRep',
         'title': 'contactAltRep'} })
    dtstamp: Optional[datetime ] = Field(default=None, title="dtstamp", description="""The property indicates the date/time that the instance of the iCalendar object was created. Inspired by RFC 2445 sec. 4.8.7.1. Note that the RFC allows ONLY UTC values for this property.""", json_schema_extra = { "linkml_meta": {'description': 'The property indicates the date/time that the instance of the '
                        'iCalendar object was created. Inspired by RFC 2445 sec. '
                        '4.8.7.1. Note that the RFC allows ONLY UTC values for this '
                        'property.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:dtstamp'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'dtstamp',
         'owner': 'Event',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'ncal:dtstamp',
         'title': 'dtstamp'} })
    organizer: Optional[list[str]] = Field(default=None, title="organizer", description="""The property defines the organizer for a calendar component. Inspired by RFC 2445 sec. 4.8.4.3. Originally this property accepted many parameters. The Organizer class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance.""", json_schema_extra = { "linkml_meta": {'description': 'The property defines the organizer for a calendar component. '
                        'Inspired by RFC 2445 sec. 4.8.4.3. Originally this property '
                        'accepted many parameters. The Organizer class has been '
                        'introduced to express them all. Note that NCAL is aligned '
                        'with NCO. The actual value (of the CAL-ADDRESS type) is '
                        'expressed as an instance of nco:Contact. Remember that the CN '
                        'parameter has been removed from NCAL. Instead that value '
                        'should be expressed using nco:fullname property of the above '
                        'mentioned nco:Contact instance.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:organizer'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'organizer',
         'owner': 'Event',
         'range': 'Organizer',
         'required': False,
         'slot_uri': 'ncal:organizer',
         'title': 'organizer'} })
    requestStatus: Optional[str] = Field(default=None, title="requestStatus", description="""This property defines the status code returned for a scheduling request. Inspired by RFC 2445 sec. 4.8.8.2. Original value of this property was a four-element structure. The RequestStatus class has been introduced to express it. In RFC 2445 this property could have the LANGUAGE parameter. This has been discarded in this ontology. Use xml:lang literals to express it if necessary.""", json_schema_extra = { "linkml_meta": {'description': 'This property defines the status code returned for a '
                        'scheduling request. Inspired by RFC 2445 sec. 4.8.8.2. '
                        'Original value of this property was a four-element structure. '
                        'The RequestStatus class has been introduced to express it. In '
                        'RFC 2445 this property could have the LANGUAGE parameter. '
                        'This has been discarded in this ontology. Use xml:lang '
                        'literals to express it if necessary.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:requestStatus'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'requestStatus',
         'owner': 'Event',
         'range': 'RequestStatus',
         'required': False,
         'slot_uri': 'ncal:requestStatus',
         'title': 'requestStatus'} })
    uid: Optional[str] = Field(default=None, title="uid", description="""This property defines the persistent, globally unique identifier for the calendar component. Inspired by the RFC 2445 sec 4.8.4.7""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#identifier'],
         'description': 'This property defines the persistent, globally unique '
                        'identifier for the calendar component. Inspired by the RFC '
                        '2445 sec 4.8.4.7',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:uid'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'uid',
         'owner': 'Event',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:uid',
         'title': 'uid'} })
    url: Optional[str] = Field(default=None, title="url", description="""This property defines a Uniform Resource Locator (URL) associated with the iCalendar object. Inspired by the RFC 2445 sec. 4.8.4.6. Original range had been specified as URI.""", json_schema_extra = { "linkml_meta": {'description': 'This property defines a Uniform Resource Locator (URL) '
                        'associated with the iCalendar object. Inspired by the RFC '
                        '2445 sec. 4.8.4.6. Original range had been specified as URI.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:url'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'url',
         'owner': 'Event',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:url',
         'title': 'url'} })
    exdate: Optional[list[str]] = Field(default=None, title="exdate", description="""This property defines the list of date/time exceptions for a recurring calendar component. Inspired by RFC 2445 sec. 4.8.5.1""", json_schema_extra = { "linkml_meta": {'description': 'This property defines the list of date/time exceptions for a '
                        'recurring calendar component. Inspired by RFC 2445 sec. '
                        '4.8.5.1',
         'domain': 'UnionOfEventJournalTimezoneTodo',
         'domain_of': ['UnionOfEventJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:exdate'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'exdate',
         'owner': 'Event',
         'range': 'NcalDateTime',
         'required': False,
         'slot_uri': 'ncal:exdate',
         'title': 'exdate'} })
    lastModified: Optional[datetime ] = Field(default=None, title="lastModified", description="""The property specifies the date and time that the information associated with the calendar component was last revised in the calendar store. Note: This is analogous to the modification date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.3. Note that the RFC allows ONLY UTC time values for this property.""", json_schema_extra = { "linkml_meta": {'description': 'The property specifies the date and time that the information '
                        'associated with the calendar component was last revised in '
                        'the calendar store. Note: This is analogous to the '
                        'modification date and time for a file in the file system. '
                        'Inspired by RFC 2445 sec. 4.8.7.3. Note that the RFC allows '
                        'ONLY UTC time values for this property.',
         'domain': 'UnionOfEventJournalTimezoneTodo',
         'domain_of': ['UnionOfEventJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:lastModified'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'lastModified',
         'owner': 'Event',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'ncal:lastModified',
         'title': 'lastModified'} })
    recurrenceId: Optional[str] = Field(default=None, title="recurrenceId", description="""This property is used in conjunction with the \"UID\" and \"SEQUENCE\" property to identify a specific instance of a recurring \"VEVENT\", \"VTODO\" or \"VJOURNAL\" calendar component. The property value is the effective value of the \"DTSTART\" property of the recurrence instance. Inspired by the RFC 2445 sec. 4.8.4.4""", json_schema_extra = { "linkml_meta": {'description': 'This property is used in conjunction with the "UID" and '
                        '"SEQUENCE" property to identify a specific instance of a '
                        'recurring "VEVENT", "VTODO" or "VJOURNAL" calendar component. '
                        'The property value is the effective value of the "DTSTART" '
                        'property of the recurrence instance. Inspired by the RFC 2445 '
                        'sec. 4.8.4.4',
         'domain': 'UnionOfEventJournalTimezoneTodo',
         'domain_of': ['UnionOfEventJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:recurrenceId'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'recurrenceId',
         'owner': 'Event',
         'range': 'RecurrenceIdentifier',
         'required': False,
         'slot_uri': 'ncal:recurrenceId',
         'title': 'recurrenceId'} })
    categories: Optional[list[str]] = Field(default=None, title="categories", description="""Categories for a calendar component. Inspired by RFC 2445 sec 4.8.1.2 with the following reservations: The LANGUAGE parameter has been discarded. Please use xml:lang literals to express multiple languages. This property can specify multiple comma-separated categories. The order of categories doesn't matter. Please use a separate triple for each category.""", json_schema_extra = { "linkml_meta": {'description': 'Categories for a calendar component. Inspired by RFC 2445 sec '
                        '4.8.1.2 with the following reservations: The LANGUAGE '
                        'parameter has been discarded. Please use xml:lang literals to '
                        'express multiple languages. This property can specify '
                        'multiple comma-separated categories. The order of categories '
                        "doesn't matter. Please use a separate triple for each "
                        'category.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:categories'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'categories',
         'owner': 'Event',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:categories',
         'title': 'categories'} })
    class_: Optional[str] = Field(default=None, alias="class", title="class", description="""Defines the access classification for a calendar component. Inspired by RFC 2445 sec. 4.8.1.3 with the following reservations:  this property has limited vocabulary. Possible values are:  PUBLIC, PRIVATE and CONFIDENTIAL. The default is PUBLIC. Those values are expressed as instances of the AccessClassification class. The user may create his/her own if necessary.""", json_schema_extra = { "linkml_meta": {'description': 'Defines the access classification for a calendar component. '
                        'Inspired by RFC 2445 sec. 4.8.1.3 with the following '
                        'reservations:  this property has limited vocabulary. Possible '
                        'values are:  PUBLIC, PRIVATE and CONFIDENTIAL. The default is '
                        'PUBLIC. Those values are expressed as instances of the '
                        'AccessClassification class. The user may create his/her own '
                        'if necessary.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:class'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'class',
         'owner': 'Event',
         'range': 'AccessClassification',
         'required': False,
         'slot_uri': 'ncal:class',
         'title': 'class'} })
    created: Optional[datetime ] = Field(default=None, title="created", description="""This property specifies the date and time that the calendar information was created by the calendar user agent in the calendar store. Note: This is analogous to the creation date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.1. Note that this property is a subproperty of nie:created. The domain of nie:created is nie:DataObject. It is not a superclass of UnionOf_Vevent_Vjournal_Vtodo, but since that union is conceived as an 'abstract' class, and in real-life all resources referenced by this property will also be DataObjects, than this shouldn't cause too much of a problem. Note that RFC allows ONLY UTC time values for this property.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#created'],
         'description': 'This property specifies the date and time that the calendar '
                        'information was created by the calendar user agent in the '
                        'calendar store. Note: This is analogous to the creation date '
                        'and time for a file in the file system. Inspired by RFC 2445 '
                        'sec. 4.8.7.1. Note that this property is a subproperty of '
                        'nie:created. The domain of nie:created is nie:DataObject. It '
                        'is not a superclass of UnionOf_Vevent_Vjournal_Vtodo, but '
                        "since that union is conceived as an 'abstract' class, and in "
                        'real-life all resources referenced by this property will also '
                        "be DataObjects, than this shouldn't cause too much of a "
                        'problem. Note that RFC allows ONLY UTC time values for this '
                        'property.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:created'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'created',
         'owner': 'Event',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'ncal:created',
         'title': 'created'} })
    exrule: Optional[list[str]] = Field(default=None, title="exrule", description="""This property defines a rule or repeating pattern for an exception to a recurrence set. Inspired by RFC 2445 sec. 4.8.5.2.""", json_schema_extra = { "linkml_meta": {'description': 'This property defines a rule or repeating pattern for an '
                        'exception to a recurrence set. Inspired by RFC 2445 sec. '
                        '4.8.5.2.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:exrule'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'exrule',
         'owner': 'Event',
         'range': 'RecurrenceRule',
         'required': False,
         'slot_uri': 'ncal:exrule',
         'title': 'exrule'} })
    ncalRelation: Optional[list[str]] = Field(default=None, title="ncalRelation", description="""A common superproperty for all types of ncal relations. It is not to be used directly.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/relation'],
         'description': 'A common superproperty for all types of ncal relations. It is '
                        'not to be used directly.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:ncalRelation'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'ncalRelation',
         'owner': 'Event',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:ncalRelation',
         'title': 'ncalRelation'} })
    relatedToChild: Optional[list[str]] = Field(default=None, title="relatedToChild", description="""The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with RELTYPE=CHILD parameter.""", json_schema_extra = { "linkml_meta": {'description': 'The property is used to represent a relationship or reference '
                        'between one calendar component and another. Inspired by RFC '
                        '2445 sec. 4.8.4.5. Originally this property had a RELTYPE '
                        'parameter. It has been decided to introduce three different '
                        'properties to express the values of that parameter. This '
                        'property expresses the RELATED-TO property with RELTYPE=CHILD '
                        'parameter.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:relatedToChild'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'ncalRelation',
         'multivalued': True,
         'name': 'relatedToChild',
         'owner': 'Event',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:relatedToChild',
         'title': 'relatedToChild'} })
    relatedToParent: Optional[list[str]] = Field(default=None, title="relatedToParent", description="""The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided that it is more natural to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with no RELTYPE parameter (the default value is PARENT), or with explicit RELTYPE=PARENT parameter.""", json_schema_extra = { "linkml_meta": {'description': 'The property is used to represent a relationship or reference '
                        'between one calendar component and another. Inspired by RFC '
                        '2445 sec. 4.8.4.5. Originally this property had a RELTYPE '
                        'parameter. It has been decided that it is more natural to '
                        'introduce three different properties to express the values of '
                        'that parameter. This property expresses the RELATED-TO '
                        'property with no RELTYPE parameter (the default value is '
                        'PARENT), or with explicit RELTYPE=PARENT parameter.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:relatedToParent'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'ncalRelation',
         'multivalued': True,
         'name': 'relatedToParent',
         'owner': 'Event',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:relatedToParent',
         'title': 'relatedToParent'} })
    relatedToSibling: Optional[list[str]] = Field(default=None, title="relatedToSibling", description="""The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided that it is more natural to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with RELTYPE=SIBLING parameter.""", json_schema_extra = { "linkml_meta": {'description': 'The property is used to represent a relationship or reference '
                        'between one calendar component and another. Inspired by RFC '
                        '2445 sec. 4.8.4.5. Originally this property had a RELTYPE '
                        'parameter. It has been decided that it is more natural to '
                        'introduce three different properties to express the values of '
                        'that parameter. This property expresses the RELATED-TO '
                        'property with RELTYPE=SIBLING parameter.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:relatedToSibling'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'ncalRelation',
         'multivalued': True,
         'name': 'relatedToSibling',
         'owner': 'Event',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:relatedToSibling',
         'title': 'relatedToSibling'} })
    sequence: Optional[int] = Field(default=None, title="sequence", description="""This property defines the revision sequence number of the calendar component within a sequence of revisions. Inspired by RFC 2445 sec. 4.8.7.4""", json_schema_extra = { "linkml_meta": {'description': 'This property defines the revision sequence number of the '
                        'calendar component within a sequence of revisions. Inspired '
                        'by RFC 2445 sec. 4.8.7.4',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:sequence'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'sequence',
         'owner': 'Event',
         'range': 'integer',
         'required': False,
         'slot_uri': 'ncal:sequence',
         'title': 'sequence'} })
    geo: Optional[str] = Field(default=None, title="geo", description="""This property specifies information related to the global position for the activity specified by a calendar component. Inspired by RFC 2445 sec. 4.8.1.6""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'http://www.w3.org/2003/01/geo/wgs84_pos#Point'}},
         'description': 'This property specifies information related to the global '
                        'position for the activity specified by a calendar component. '
                        'Inspired by RFC 2445 sec. 4.8.1.6',
         'domain': 'UnionOfEventTodo',
         'domain_of': ['UnionOfEventTodo'],
         'exact_mappings': ['legacy_ncal:geo'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'geo',
         'owner': 'Event',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:geo',
         'title': 'geo'} })
    hasAlarm: Optional[list[str]] = Field(default=None, title="hasAlarm", description="""Links an event or a todo with a DataObject that can be interpreted as an alarm. This property has no direct equivalent in the RFC 2445. It has been provided to express this relation.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasPart'],
         'description': 'Links an event or a todo with a DataObject that can be '
                        'interpreted as an alarm. This property has no direct '
                        'equivalent in the RFC 2445. It has been provided to express '
                        'this relation.',
         'domain': 'UnionOfEventTodo',
         'domain_of': ['UnionOfEventTodo'],
         'exact_mappings': ['legacy_ncal:hasAlarm'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'hasAlarm',
         'owner': 'Event',
         'range': 'CalendarDataObject',
         'required': False,
         'slot_uri': 'ncal:hasAlarm',
         'title': 'hasAlarm'} })
    location: Optional[str] = Field(default=None, title="location", description="""Defines the intended venue for the activity defined by a calendar component. Inspired by RFC 2445 sec 4.8.1.7 with the following reservations:  the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language.  For the ALTREP parameter use the locationAltRep property.""", json_schema_extra = { "linkml_meta": {'description': 'Defines the intended venue for the activity defined by a '
                        'calendar component. Inspired by RFC 2445 sec 4.8.1.7 with the '
                        'following reservations:  the LANGUAGE parameter has been '
                        'discarded. Please use xml:lang literals to express language.  '
                        'For the ALTREP parameter use the locationAltRep property.',
         'domain': 'UnionOfEventTodo',
         'domain_of': ['UnionOfEventTodo'],
         'exact_mappings': ['legacy_ncal:location'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'location',
         'owner': 'Event',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:location',
         'title': 'location'} })
    locationAltRep: Optional[list[str]] = Field(default=None, title="locationAltRep", description="""Alternate representation of the event or todo location. 
Introduced to cover the ALTREP parameter of the LOCATION 
property. See documentation of ncal:location for details.""", json_schema_extra = { "linkml_meta": {'description': 'Alternate representation of the event or todo location. \n'
                        'Introduced to cover the ALTREP parameter of the LOCATION \n'
                        'property. See documentation of ncal:location for details.',
         'domain': 'UnionOfEventTodo',
         'domain_of': ['UnionOfEventTodo'],
         'exact_mappings': ['legacy_ncal:locationAltRep'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'locationAltRep',
         'owner': 'Event',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:locationAltRep',
         'title': 'locationAltRep'} })
    priority: Optional[int] = Field(default=None, title="priority", description="""The property defines the relative priority for a calendar component. Inspired by RFC 2445 sec. 4.8.1.9""", json_schema_extra = { "linkml_meta": {'description': 'The property defines the relative priority for a calendar '
                        'component. Inspired by RFC 2445 sec. 4.8.1.9',
         'domain': 'UnionOfEventTodo',
         'domain_of': ['UnionOfEventTodo'],
         'exact_mappings': ['legacy_ncal:priority'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'priority',
         'owner': 'Event',
         'range': 'integer',
         'required': False,
         'slot_uri': 'ncal:priority',
         'title': 'priority'} })
    resources: Optional[list[str]] = Field(default=None, title="resources", description="""Defines the equipment or resources anticipated for an activity specified by a calendar entity. Inspired by RFC 2445 sec. 4.8.1.10 with the following reservations:  the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the resourcesAltRep property. This property specifies multiple resources. The order is not important. it is recommended to introduce a separate triple for each resource.""", json_schema_extra = { "linkml_meta": {'description': 'Defines the equipment or resources anticipated for an '
                        'activity specified by a calendar entity. Inspired by RFC 2445 '
                        'sec. 4.8.1.10 with the following reservations:  the LANGUAGE '
                        'parameter has been discarded. Please use xml:lang literals to '
                        'express language. For the ALTREP parameter use the '
                        'resourcesAltRep property. This property specifies multiple '
                        'resources. The order is not important. it is recommended to '
                        'introduce a separate triple for each resource.',
         'domain': 'UnionOfEventTodo',
         'domain_of': ['UnionOfEventTodo'],
         'exact_mappings': ['legacy_ncal:resources'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'resources',
         'owner': 'Event',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:resources',
         'title': 'resources'} })
    resourcesAltRep: Optional[list[str]] = Field(default=None, title="resourcesAltRep", description="""Alternate representation of the resources needed for an event or todo. Introduced to cover the ALTREP parameter of the resources property. See documentation for ncal:resources for details.""", json_schema_extra = { "linkml_meta": {'description': 'Alternate representation of the resources needed for an event '
                        'or todo. Introduced to cover the ALTREP parameter of the '
                        'resources property. See documentation for ncal:resources for '
                        'details.',
         'domain': 'UnionOfEventTodo',
         'domain_of': ['UnionOfEventTodo'],
         'exact_mappings': ['legacy_ncal:resourcesAltRep'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'resourcesAltRep',
         'owner': 'Event',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:resourcesAltRep',
         'title': 'resourcesAltRep'} })
    comment: Optional[list[str]] = Field(default=None, title="comment", description="""Non-processing information intended to provide a comment to the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the following reservations:  the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the commentAltRep property.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#comment'],
         'description': 'Non-processing information intended to provide a comment to '
                        'the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the '
                        'following reservations:  the LANGUAGE parameter has been '
                        'discarded. Please use xml:lang literals to express language. '
                        'For the ALTREP parameter use the commentAltRep property.',
         'domain': 'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:comment'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'comment',
         'owner': 'Event',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:comment',
         'title': 'comment'} })
    commentAltRep: Optional[list[str]] = Field(default=None, title="commentAltRep", description="""Alternate representation of the comment. Introduced to cover 
the ALTREP parameter of the COMMENT property. See 
documentation of ncal:comment for details.""", json_schema_extra = { "linkml_meta": {'description': 'Alternate representation of the comment. Introduced to '
                        'cover \n'
                        'the ALTREP parameter of the COMMENT property. See \n'
                        'documentation of ncal:comment for details.',
         'domain': 'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:commentAltRep'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'commentAltRep',
         'owner': 'Event',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:commentAltRep',
         'title': 'commentAltRep'} })
    dtstart: Optional[str] = Field(default=None, title="dtstart", description="""This property specifies when the calendar component begins. Inspired by RFC 2445 sec. 4.8.2.4""", json_schema_extra = { "linkml_meta": {'description': 'This property specifies when the calendar component begins. '
                        'Inspired by RFC 2445 sec. 4.8.2.4',
         'domain': 'UnionOfTimezoneObservanceEventFreebusyTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventFreebusyTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:dtstart'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'dtstart',
         'owner': 'Event',
         'range': 'NcalDateTime',
         'required': False,
         'slot_uri': 'ncal:dtstart',
         'title': 'dtstart'} })
    rdate: Optional[list[str]] = Field(default=None, title="rdate", description="""This property defines the list of date/times for a recurrence set. Inspired by RFC 2445 sec. 4.8.5.3. Note that RFC allows both DATE, DATE-TIME and PERIOD values for this property. That's why the range has been set to NcalTimeEntity.""", json_schema_extra = { "linkml_meta": {'description': 'This property defines the list of date/times for a recurrence '
                        'set. Inspired by RFC 2445 sec. 4.8.5.3. Note that RFC allows '
                        'both DATE, DATE-TIME and PERIOD values for this property. '
                        "That's why the range has been set to NcalTimeEntity.",
         'domain': 'UnionOfTimezoneObservanceEventJournalTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:rdate'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'rdate',
         'owner': 'Event',
         'range': 'NcalTimeEntity',
         'required': False,
         'slot_uri': 'ncal:rdate',
         'title': 'rdate'} })
    rrule: Optional[list[str]] = Field(default=None, title="rrule", description="""This property defines a rule or repeating pattern for recurring events, to-dos, or time zone definitions. sec. 4.8.5.4""", json_schema_extra = { "linkml_meta": {'description': 'This property defines a rule or repeating pattern for '
                        'recurring events, to-dos, or time zone definitions. sec. '
                        '4.8.5.4',
         'domain': 'UnionOfTimezoneObservanceEventJournalTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:rrule'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'rrule',
         'owner': 'Event',
         'range': 'RecurrenceRule',
         'required': False,
         'slot_uri': 'ncal:rrule',
         'title': 'rrule'} })
    attendee: Optional[list[str]] = Field(default=None, title="attendee", description="""The property defines an \"Attendee\" within a calendar component. Inspired by RFC 2445 sec. 4.8.4.1. Originally this property accepted many parameters. The Attendee class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. The RFC stated that whenever this property is attached to a Valarm instance, the Attendee cannot have any parameters apart from involvedContact.""", json_schema_extra = { "linkml_meta": {'description': 'The property defines an "Attendee" within a calendar '
                        'component. Inspired by RFC 2445 sec. 4.8.4.1. Originally this '
                        'property accepted many parameters. The Attendee class has '
                        'been introduced to express them all. Note that NCAL is '
                        'aligned with NCO. The actual value (of the CAL-ADDRESS type) '
                        'is expressed as an instance of nco:Contact. Remember that the '
                        'CN parameter has been removed from NCAL. Instead that value '
                        'should be expressed using nco:fullname property of the above '
                        'mentioned nco:Contact instance. The RFC stated that whenever '
                        'this property is attached to a Valarm instance, the Attendee '
                        'cannot have any parameters apart from involvedContact.',
         'domain': 'UnionOfAlarmEventFreebusyJournalTodo',
         'domain_of': ['UnionOfAlarmEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:attendee'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'attendee',
         'owner': 'Event',
         'range': 'Attendee',
         'required': False,
         'slot_uri': 'ncal:attendee',
         'title': 'attendee'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Event',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Journal(UnionOfTimezoneObservanceEventJournalTimezoneTodo, UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo, UnionOfEventJournalTodo, UnionOfEventJournalTimezoneTodo, UnionOfEventFreebusyJournalTodo, UnionOfAlarmEventJournalTodo, UnionOfAlarmEventFreebusyJournalTodo):
    """
    Provide a grouping of component properties that describe a journal entry.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
         'class_uri': 'ncal:Journal',
         'description': 'Provide a grouping of component properties that describe a '
                        'journal entry.',
         'exact_mappings': ['legacy_ncal:Journal'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'UnionOfAlarmEventFreebusyJournalTodo',
         'mixins': ['UnionOfAlarmEventJournalTodo',
                    'UnionOfEventFreebusyJournalTodo',
                    'UnionOfEventJournalTimezoneTodo',
                    'UnionOfEventJournalTodo',
                    'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
                    'UnionOfTimezoneObservanceEventJournalTimezoneTodo'],
         'name': 'Journal',
         'slots': ['journalStatus'],
         'title': 'Journal'})

    journalStatus: Optional[str] = Field(default=None, title="status", description="""Defines the overall status or confirmation for a journal entry. Based on the STATUS property defined in RFC 2445 sec. 4.8.1.11.""", json_schema_extra = { "linkml_meta": {'description': 'Defines the overall status or confirmation for a journal '
                        'entry. Based on the STATUS property defined in RFC 2445 sec. '
                        '4.8.1.11.',
         'domain': 'Journal',
         'domain_of': ['Journal'],
         'exact_mappings': ['legacy_ncal:journalStatus'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'journalStatus',
         'owner': 'Journal',
         'range': 'JournalStatus',
         'required': False,
         'slot_uri': 'ncal:journalStatus',
         'title': 'status'} })
    attach: Optional[list[str]] = Field(default=None, title="attach", description="""The property provides the capability to associate a document object with a calendar component. Defined in the RFC 2445 sec. 4.8.1.1""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasPart'],
         'description': 'The property provides the capability to associate a document '
                        'object with a calendar component. Defined in the RFC 2445 '
                        'sec. 4.8.1.1',
         'domain': 'UnionOfAlarmEventJournalTodo',
         'domain_of': ['UnionOfAlarmEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:attach'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'attach',
         'owner': 'Journal',
         'range': 'Attachment',
         'required': False,
         'slot_uri': 'ncal:attach',
         'title': 'attach'} })
    description: Optional[list[str]] = Field(default=None, title="description", description="""A more complete description of the calendar component, than  that provided by the ncal:summary property.Inspired by RFC 2445 sec. 4.8.1.5 with following reservations:  the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the descriptionAltRep property.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#description'],
         'description': 'A more complete description of the calendar component, than  '
                        'that provided by the ncal:summary property.Inspired by RFC '
                        '2445 sec. 4.8.1.5 with following reservations:  the LANGUAGE '
                        'parameter has been discarded. Please use xml:lang literals to '
                        'express language. For the ALTREP parameter use the '
                        'descriptionAltRep property.',
         'domain': 'UnionOfAlarmEventJournalTodo',
         'domain_of': ['UnionOfAlarmEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:description'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'description',
         'owner': 'Journal',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:description',
         'title': 'description'} })
    descriptionAltRep: Optional[list[str]] = Field(default=None, title="descriptionAltRep", description="""Alternate representation of the calendar entity description. Introduced to cover 
the ALTREP parameter of the DESCRIPTION property. See 
documentation of ncal:description for details.""", json_schema_extra = { "linkml_meta": {'description': 'Alternate representation of the calendar entity description. '
                        'Introduced to cover \n'
                        'the ALTREP parameter of the DESCRIPTION property. See \n'
                        'documentation of ncal:description for details.',
         'domain': 'UnionOfAlarmEventJournalTodo',
         'domain_of': ['UnionOfAlarmEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:descriptionAltRep'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'descriptionAltRep',
         'owner': 'Journal',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:descriptionAltRep',
         'title': 'descriptionAltRep'} })
    summary: Optional[list[str]] = Field(default=None, title="summary", description="""Defines a short summary or subject for the calendar component. Inspired by RFC 2445 sec 4.8.1.12 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the summaryAltRep property.""", json_schema_extra = { "linkml_meta": {'description': 'Defines a short summary or subject for the calendar '
                        'component. Inspired by RFC 2445 sec 4.8.1.12 with the '
                        'following reservations: the LANGUAGE parameter has been '
                        'discarded. Please use xml:lang literals to express language. '
                        'For the ALTREP parameter use the summaryAltRep property.',
         'domain': 'UnionOfAlarmEventJournalTodo',
         'domain_of': ['UnionOfAlarmEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:summary'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'summary',
         'owner': 'Journal',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:summary',
         'title': 'summary'} })
    summaryAltRep: Optional[list[str]] = Field(default=None, title="summaryAltRep", description="""Alternate representation of the comment. Introduced to cover 
the ALTREP parameter of the SUMMARY property. See 
documentation of ncal:summary for details.""", json_schema_extra = { "linkml_meta": {'description': 'Alternate representation of the comment. Introduced to '
                        'cover \n'
                        'the ALTREP parameter of the SUMMARY property. See \n'
                        'documentation of ncal:summary for details.',
         'domain': 'UnionOfAlarmEventJournalTodo',
         'domain_of': ['UnionOfAlarmEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:summaryAltRep'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'summaryAltRep',
         'owner': 'Journal',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:summaryAltRep',
         'title': 'summaryAltRep'} })
    contact: Optional[list[str]] = Field(default=None, title="contact", description="""The property is used to represent contact information or alternately a reference to contact information associated with the calendar component. Inspired by RFC 2445 sec. 4.8.4.2 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the contactAltRep property.RFC doesn't define any format for the string.""", json_schema_extra = { "linkml_meta": {'description': 'The property is used to represent contact information or '
                        'alternately a reference to contact information associated '
                        'with the calendar component. Inspired by RFC 2445 sec. '
                        '4.8.4.2 with the following reservations: the LANGUAGE '
                        'parameter has been discarded. Please use xml:lang literals to '
                        'express language. For the ALTREP parameter use the '
                        "contactAltRep property.RFC doesn't define any format for the "
                        'string.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:contact'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'contact',
         'owner': 'Journal',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:contact',
         'title': 'contact'} })
    contactAltRep: Optional[list[str]] = Field(default=None, title="contactAltRep", description="""Alternate representation of the contact property. Introduced to cover 
the ALTREP parameter of the CONTACT property. See 
documentation of ncal:contact for details.""", json_schema_extra = { "linkml_meta": {'description': 'Alternate representation of the contact property. Introduced '
                        'to cover \n'
                        'the ALTREP parameter of the CONTACT property. See \n'
                        'documentation of ncal:contact for details.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:contactAltRep'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'contactAltRep',
         'owner': 'Journal',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:contactAltRep',
         'title': 'contactAltRep'} })
    dtstamp: Optional[datetime ] = Field(default=None, title="dtstamp", description="""The property indicates the date/time that the instance of the iCalendar object was created. Inspired by RFC 2445 sec. 4.8.7.1. Note that the RFC allows ONLY UTC values for this property.""", json_schema_extra = { "linkml_meta": {'description': 'The property indicates the date/time that the instance of the '
                        'iCalendar object was created. Inspired by RFC 2445 sec. '
                        '4.8.7.1. Note that the RFC allows ONLY UTC values for this '
                        'property.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:dtstamp'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'dtstamp',
         'owner': 'Journal',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'ncal:dtstamp',
         'title': 'dtstamp'} })
    organizer: Optional[list[str]] = Field(default=None, title="organizer", description="""The property defines the organizer for a calendar component. Inspired by RFC 2445 sec. 4.8.4.3. Originally this property accepted many parameters. The Organizer class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance.""", json_schema_extra = { "linkml_meta": {'description': 'The property defines the organizer for a calendar component. '
                        'Inspired by RFC 2445 sec. 4.8.4.3. Originally this property '
                        'accepted many parameters. The Organizer class has been '
                        'introduced to express them all. Note that NCAL is aligned '
                        'with NCO. The actual value (of the CAL-ADDRESS type) is '
                        'expressed as an instance of nco:Contact. Remember that the CN '
                        'parameter has been removed from NCAL. Instead that value '
                        'should be expressed using nco:fullname property of the above '
                        'mentioned nco:Contact instance.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:organizer'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'organizer',
         'owner': 'Journal',
         'range': 'Organizer',
         'required': False,
         'slot_uri': 'ncal:organizer',
         'title': 'organizer'} })
    requestStatus: Optional[str] = Field(default=None, title="requestStatus", description="""This property defines the status code returned for a scheduling request. Inspired by RFC 2445 sec. 4.8.8.2. Original value of this property was a four-element structure. The RequestStatus class has been introduced to express it. In RFC 2445 this property could have the LANGUAGE parameter. This has been discarded in this ontology. Use xml:lang literals to express it if necessary.""", json_schema_extra = { "linkml_meta": {'description': 'This property defines the status code returned for a '
                        'scheduling request. Inspired by RFC 2445 sec. 4.8.8.2. '
                        'Original value of this property was a four-element structure. '
                        'The RequestStatus class has been introduced to express it. In '
                        'RFC 2445 this property could have the LANGUAGE parameter. '
                        'This has been discarded in this ontology. Use xml:lang '
                        'literals to express it if necessary.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:requestStatus'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'requestStatus',
         'owner': 'Journal',
         'range': 'RequestStatus',
         'required': False,
         'slot_uri': 'ncal:requestStatus',
         'title': 'requestStatus'} })
    uid: Optional[str] = Field(default=None, title="uid", description="""This property defines the persistent, globally unique identifier for the calendar component. Inspired by the RFC 2445 sec 4.8.4.7""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#identifier'],
         'description': 'This property defines the persistent, globally unique '
                        'identifier for the calendar component. Inspired by the RFC '
                        '2445 sec 4.8.4.7',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:uid'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'uid',
         'owner': 'Journal',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:uid',
         'title': 'uid'} })
    url: Optional[str] = Field(default=None, title="url", description="""This property defines a Uniform Resource Locator (URL) associated with the iCalendar object. Inspired by the RFC 2445 sec. 4.8.4.6. Original range had been specified as URI.""", json_schema_extra = { "linkml_meta": {'description': 'This property defines a Uniform Resource Locator (URL) '
                        'associated with the iCalendar object. Inspired by the RFC '
                        '2445 sec. 4.8.4.6. Original range had been specified as URI.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:url'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'url',
         'owner': 'Journal',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:url',
         'title': 'url'} })
    exdate: Optional[list[str]] = Field(default=None, title="exdate", description="""This property defines the list of date/time exceptions for a recurring calendar component. Inspired by RFC 2445 sec. 4.8.5.1""", json_schema_extra = { "linkml_meta": {'description': 'This property defines the list of date/time exceptions for a '
                        'recurring calendar component. Inspired by RFC 2445 sec. '
                        '4.8.5.1',
         'domain': 'UnionOfEventJournalTimezoneTodo',
         'domain_of': ['UnionOfEventJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:exdate'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'exdate',
         'owner': 'Journal',
         'range': 'NcalDateTime',
         'required': False,
         'slot_uri': 'ncal:exdate',
         'title': 'exdate'} })
    lastModified: Optional[datetime ] = Field(default=None, title="lastModified", description="""The property specifies the date and time that the information associated with the calendar component was last revised in the calendar store. Note: This is analogous to the modification date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.3. Note that the RFC allows ONLY UTC time values for this property.""", json_schema_extra = { "linkml_meta": {'description': 'The property specifies the date and time that the information '
                        'associated with the calendar component was last revised in '
                        'the calendar store. Note: This is analogous to the '
                        'modification date and time for a file in the file system. '
                        'Inspired by RFC 2445 sec. 4.8.7.3. Note that the RFC allows '
                        'ONLY UTC time values for this property.',
         'domain': 'UnionOfEventJournalTimezoneTodo',
         'domain_of': ['UnionOfEventJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:lastModified'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'lastModified',
         'owner': 'Journal',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'ncal:lastModified',
         'title': 'lastModified'} })
    recurrenceId: Optional[str] = Field(default=None, title="recurrenceId", description="""This property is used in conjunction with the \"UID\" and \"SEQUENCE\" property to identify a specific instance of a recurring \"VEVENT\", \"VTODO\" or \"VJOURNAL\" calendar component. The property value is the effective value of the \"DTSTART\" property of the recurrence instance. Inspired by the RFC 2445 sec. 4.8.4.4""", json_schema_extra = { "linkml_meta": {'description': 'This property is used in conjunction with the "UID" and '
                        '"SEQUENCE" property to identify a specific instance of a '
                        'recurring "VEVENT", "VTODO" or "VJOURNAL" calendar component. '
                        'The property value is the effective value of the "DTSTART" '
                        'property of the recurrence instance. Inspired by the RFC 2445 '
                        'sec. 4.8.4.4',
         'domain': 'UnionOfEventJournalTimezoneTodo',
         'domain_of': ['UnionOfEventJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:recurrenceId'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'recurrenceId',
         'owner': 'Journal',
         'range': 'RecurrenceIdentifier',
         'required': False,
         'slot_uri': 'ncal:recurrenceId',
         'title': 'recurrenceId'} })
    categories: Optional[list[str]] = Field(default=None, title="categories", description="""Categories for a calendar component. Inspired by RFC 2445 sec 4.8.1.2 with the following reservations: The LANGUAGE parameter has been discarded. Please use xml:lang literals to express multiple languages. This property can specify multiple comma-separated categories. The order of categories doesn't matter. Please use a separate triple for each category.""", json_schema_extra = { "linkml_meta": {'description': 'Categories for a calendar component. Inspired by RFC 2445 sec '
                        '4.8.1.2 with the following reservations: The LANGUAGE '
                        'parameter has been discarded. Please use xml:lang literals to '
                        'express multiple languages. This property can specify '
                        'multiple comma-separated categories. The order of categories '
                        "doesn't matter. Please use a separate triple for each "
                        'category.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:categories'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'categories',
         'owner': 'Journal',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:categories',
         'title': 'categories'} })
    class_: Optional[str] = Field(default=None, alias="class", title="class", description="""Defines the access classification for a calendar component. Inspired by RFC 2445 sec. 4.8.1.3 with the following reservations:  this property has limited vocabulary. Possible values are:  PUBLIC, PRIVATE and CONFIDENTIAL. The default is PUBLIC. Those values are expressed as instances of the AccessClassification class. The user may create his/her own if necessary.""", json_schema_extra = { "linkml_meta": {'description': 'Defines the access classification for a calendar component. '
                        'Inspired by RFC 2445 sec. 4.8.1.3 with the following '
                        'reservations:  this property has limited vocabulary. Possible '
                        'values are:  PUBLIC, PRIVATE and CONFIDENTIAL. The default is '
                        'PUBLIC. Those values are expressed as instances of the '
                        'AccessClassification class. The user may create his/her own '
                        'if necessary.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:class'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'class',
         'owner': 'Journal',
         'range': 'AccessClassification',
         'required': False,
         'slot_uri': 'ncal:class',
         'title': 'class'} })
    created: Optional[datetime ] = Field(default=None, title="created", description="""This property specifies the date and time that the calendar information was created by the calendar user agent in the calendar store. Note: This is analogous to the creation date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.1. Note that this property is a subproperty of nie:created. The domain of nie:created is nie:DataObject. It is not a superclass of UnionOf_Vevent_Vjournal_Vtodo, but since that union is conceived as an 'abstract' class, and in real-life all resources referenced by this property will also be DataObjects, than this shouldn't cause too much of a problem. Note that RFC allows ONLY UTC time values for this property.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#created'],
         'description': 'This property specifies the date and time that the calendar '
                        'information was created by the calendar user agent in the '
                        'calendar store. Note: This is analogous to the creation date '
                        'and time for a file in the file system. Inspired by RFC 2445 '
                        'sec. 4.8.7.1. Note that this property is a subproperty of '
                        'nie:created. The domain of nie:created is nie:DataObject. It '
                        'is not a superclass of UnionOf_Vevent_Vjournal_Vtodo, but '
                        "since that union is conceived as an 'abstract' class, and in "
                        'real-life all resources referenced by this property will also '
                        "be DataObjects, than this shouldn't cause too much of a "
                        'problem. Note that RFC allows ONLY UTC time values for this '
                        'property.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:created'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'created',
         'owner': 'Journal',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'ncal:created',
         'title': 'created'} })
    exrule: Optional[list[str]] = Field(default=None, title="exrule", description="""This property defines a rule or repeating pattern for an exception to a recurrence set. Inspired by RFC 2445 sec. 4.8.5.2.""", json_schema_extra = { "linkml_meta": {'description': 'This property defines a rule or repeating pattern for an '
                        'exception to a recurrence set. Inspired by RFC 2445 sec. '
                        '4.8.5.2.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:exrule'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'exrule',
         'owner': 'Journal',
         'range': 'RecurrenceRule',
         'required': False,
         'slot_uri': 'ncal:exrule',
         'title': 'exrule'} })
    ncalRelation: Optional[list[str]] = Field(default=None, title="ncalRelation", description="""A common superproperty for all types of ncal relations. It is not to be used directly.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/relation'],
         'description': 'A common superproperty for all types of ncal relations. It is '
                        'not to be used directly.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:ncalRelation'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'ncalRelation',
         'owner': 'Journal',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:ncalRelation',
         'title': 'ncalRelation'} })
    relatedToChild: Optional[list[str]] = Field(default=None, title="relatedToChild", description="""The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with RELTYPE=CHILD parameter.""", json_schema_extra = { "linkml_meta": {'description': 'The property is used to represent a relationship or reference '
                        'between one calendar component and another. Inspired by RFC '
                        '2445 sec. 4.8.4.5. Originally this property had a RELTYPE '
                        'parameter. It has been decided to introduce three different '
                        'properties to express the values of that parameter. This '
                        'property expresses the RELATED-TO property with RELTYPE=CHILD '
                        'parameter.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:relatedToChild'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'ncalRelation',
         'multivalued': True,
         'name': 'relatedToChild',
         'owner': 'Journal',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:relatedToChild',
         'title': 'relatedToChild'} })
    relatedToParent: Optional[list[str]] = Field(default=None, title="relatedToParent", description="""The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided that it is more natural to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with no RELTYPE parameter (the default value is PARENT), or with explicit RELTYPE=PARENT parameter.""", json_schema_extra = { "linkml_meta": {'description': 'The property is used to represent a relationship or reference '
                        'between one calendar component and another. Inspired by RFC '
                        '2445 sec. 4.8.4.5. Originally this property had a RELTYPE '
                        'parameter. It has been decided that it is more natural to '
                        'introduce three different properties to express the values of '
                        'that parameter. This property expresses the RELATED-TO '
                        'property with no RELTYPE parameter (the default value is '
                        'PARENT), or with explicit RELTYPE=PARENT parameter.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:relatedToParent'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'ncalRelation',
         'multivalued': True,
         'name': 'relatedToParent',
         'owner': 'Journal',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:relatedToParent',
         'title': 'relatedToParent'} })
    relatedToSibling: Optional[list[str]] = Field(default=None, title="relatedToSibling", description="""The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided that it is more natural to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with RELTYPE=SIBLING parameter.""", json_schema_extra = { "linkml_meta": {'description': 'The property is used to represent a relationship or reference '
                        'between one calendar component and another. Inspired by RFC '
                        '2445 sec. 4.8.4.5. Originally this property had a RELTYPE '
                        'parameter. It has been decided that it is more natural to '
                        'introduce three different properties to express the values of '
                        'that parameter. This property expresses the RELATED-TO '
                        'property with RELTYPE=SIBLING parameter.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:relatedToSibling'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'ncalRelation',
         'multivalued': True,
         'name': 'relatedToSibling',
         'owner': 'Journal',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:relatedToSibling',
         'title': 'relatedToSibling'} })
    sequence: Optional[int] = Field(default=None, title="sequence", description="""This property defines the revision sequence number of the calendar component within a sequence of revisions. Inspired by RFC 2445 sec. 4.8.7.4""", json_schema_extra = { "linkml_meta": {'description': 'This property defines the revision sequence number of the '
                        'calendar component within a sequence of revisions. Inspired '
                        'by RFC 2445 sec. 4.8.7.4',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:sequence'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'sequence',
         'owner': 'Journal',
         'range': 'integer',
         'required': False,
         'slot_uri': 'ncal:sequence',
         'title': 'sequence'} })
    comment: Optional[list[str]] = Field(default=None, title="comment", description="""Non-processing information intended to provide a comment to the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the following reservations:  the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the commentAltRep property.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#comment'],
         'description': 'Non-processing information intended to provide a comment to '
                        'the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the '
                        'following reservations:  the LANGUAGE parameter has been '
                        'discarded. Please use xml:lang literals to express language. '
                        'For the ALTREP parameter use the commentAltRep property.',
         'domain': 'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:comment'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'comment',
         'owner': 'Journal',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:comment',
         'title': 'comment'} })
    commentAltRep: Optional[list[str]] = Field(default=None, title="commentAltRep", description="""Alternate representation of the comment. Introduced to cover 
the ALTREP parameter of the COMMENT property. See 
documentation of ncal:comment for details.""", json_schema_extra = { "linkml_meta": {'description': 'Alternate representation of the comment. Introduced to '
                        'cover \n'
                        'the ALTREP parameter of the COMMENT property. See \n'
                        'documentation of ncal:comment for details.',
         'domain': 'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:commentAltRep'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'commentAltRep',
         'owner': 'Journal',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:commentAltRep',
         'title': 'commentAltRep'} })
    rdate: Optional[list[str]] = Field(default=None, title="rdate", description="""This property defines the list of date/times for a recurrence set. Inspired by RFC 2445 sec. 4.8.5.3. Note that RFC allows both DATE, DATE-TIME and PERIOD values for this property. That's why the range has been set to NcalTimeEntity.""", json_schema_extra = { "linkml_meta": {'description': 'This property defines the list of date/times for a recurrence '
                        'set. Inspired by RFC 2445 sec. 4.8.5.3. Note that RFC allows '
                        'both DATE, DATE-TIME and PERIOD values for this property. '
                        "That's why the range has been set to NcalTimeEntity.",
         'domain': 'UnionOfTimezoneObservanceEventJournalTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:rdate'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'rdate',
         'owner': 'Journal',
         'range': 'NcalTimeEntity',
         'required': False,
         'slot_uri': 'ncal:rdate',
         'title': 'rdate'} })
    rrule: Optional[list[str]] = Field(default=None, title="rrule", description="""This property defines a rule or repeating pattern for recurring events, to-dos, or time zone definitions. sec. 4.8.5.4""", json_schema_extra = { "linkml_meta": {'description': 'This property defines a rule or repeating pattern for '
                        'recurring events, to-dos, or time zone definitions. sec. '
                        '4.8.5.4',
         'domain': 'UnionOfTimezoneObservanceEventJournalTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:rrule'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'rrule',
         'owner': 'Journal',
         'range': 'RecurrenceRule',
         'required': False,
         'slot_uri': 'ncal:rrule',
         'title': 'rrule'} })
    attendee: Optional[list[str]] = Field(default=None, title="attendee", description="""The property defines an \"Attendee\" within a calendar component. Inspired by RFC 2445 sec. 4.8.4.1. Originally this property accepted many parameters. The Attendee class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. The RFC stated that whenever this property is attached to a Valarm instance, the Attendee cannot have any parameters apart from involvedContact.""", json_schema_extra = { "linkml_meta": {'description': 'The property defines an "Attendee" within a calendar '
                        'component. Inspired by RFC 2445 sec. 4.8.4.1. Originally this '
                        'property accepted many parameters. The Attendee class has '
                        'been introduced to express them all. Note that NCAL is '
                        'aligned with NCO. The actual value (of the CAL-ADDRESS type) '
                        'is expressed as an instance of nco:Contact. Remember that the '
                        'CN parameter has been removed from NCAL. Instead that value '
                        'should be expressed using nco:fullname property of the above '
                        'mentioned nco:Contact instance. The RFC stated that whenever '
                        'this property is attached to a Valarm instance, the Attendee '
                        'cannot have any parameters apart from involvedContact.',
         'domain': 'UnionOfAlarmEventFreebusyJournalTodo',
         'domain_of': ['UnionOfAlarmEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:attendee'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'attendee',
         'owner': 'Journal',
         'range': 'Attendee',
         'required': False,
         'slot_uri': 'ncal:attendee',
         'title': 'attendee'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Journal',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Timezone(UnionOfTimezoneObservanceEventJournalTimezoneTodo, UnionOfTimezoneObservanceEventFreebusyTimezoneTodo, UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo, UnionOfEventJournalTimezoneTodo):
    """
    Provide a grouping of component properties that defines a time zone.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
         'class_uri': 'ncal:Timezone',
         'description': 'Provide a grouping of component properties that defines a '
                        'time zone.',
         'exact_mappings': ['legacy_ncal:Timezone'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'UnionOfEventJournalTimezoneTodo',
         'mixins': ['UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
                    'UnionOfTimezoneObservanceEventFreebusyTimezoneTodo',
                    'UnionOfTimezoneObservanceEventJournalTimezoneTodo'],
         'name': 'Timezone',
         'slots': ['daylight', 'standard', 'tzid', 'tzurl'],
         'title': 'Timezone'})

    daylight: Optional[str] = Field(default=None, title="daylight", description="""Links a timezone with it's daylight observance. This property has no direct equivalent in the RFC 2445. It has been inspired by the structure of the Vtimezone component defined in sec.4.6.5""", json_schema_extra = { "linkml_meta": {'description': "Links a timezone with it's daylight observance. This property "
                        'has no direct equivalent in the RFC 2445. It has been '
                        'inspired by the structure of the Vtimezone component defined '
                        'in sec.4.6.5',
         'domain': 'Timezone',
         'domain_of': ['Timezone'],
         'exact_mappings': ['legacy_ncal:daylight'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'daylight',
         'owner': 'Timezone',
         'range': 'TimezoneObservance',
         'required': False,
         'slot_uri': 'ncal:daylight',
         'title': 'daylight'} })
    standard: Optional[str] = Field(default=None, title="standard", description="""Links the timezone with the standard timezone observance. This property has no direct equivalent in the RFC 2445. It has been inspired by the structure of the Vtimezone component defined in sec.4.6.5""", json_schema_extra = { "linkml_meta": {'description': 'Links the timezone with the standard timezone observance. '
                        'This property has no direct equivalent in the RFC 2445. It '
                        'has been inspired by the structure of the Vtimezone component '
                        'defined in sec.4.6.5',
         'domain': 'Timezone',
         'domain_of': ['Timezone'],
         'exact_mappings': ['legacy_ncal:standard'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'standard',
         'owner': 'Timezone',
         'range': 'TimezoneObservance',
         'required': False,
         'slot_uri': 'ncal:standard',
         'title': 'standard'} })
    tzid: Optional[str] = Field(default=None, title="tzid", description="""This property specifies the text value that uniquely identifies the \"VTIMEZONE\" calendar component. Inspired by RFC 2445 sec 4.8.3.1""", json_schema_extra = { "linkml_meta": {'description': 'This property specifies the text value that uniquely '
                        'identifies the "VTIMEZONE" calendar component. Inspired by '
                        'RFC 2445 sec 4.8.3.1',
         'domain': 'Timezone',
         'domain_of': ['Timezone'],
         'exact_mappings': ['legacy_ncal:tzid'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'tzid',
         'owner': 'Timezone',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:tzid',
         'title': 'tzid'} })
    tzurl: Optional[list[str]] = Field(default=None, title="tzurl", description="""The TZURL provides a means for a VTIMEZONE component to point to a network location that can be used to retrieve an up-to- date version of itself. Inspired by RFC 2445 sec. 4.8.3.5. Originally the range of this property had been specified as URI.""", json_schema_extra = { "linkml_meta": {'description': 'The TZURL provides a means for a VTIMEZONE component to point '
                        'to a network location that can be used to retrieve an up-to- '
                        'date version of itself. Inspired by RFC 2445 sec. 4.8.3.5. '
                        'Originally the range of this property had been specified as '
                        'URI.',
         'domain': 'Timezone',
         'domain_of': ['Timezone'],
         'exact_mappings': ['legacy_ncal:tzurl'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'tzurl',
         'owner': 'Timezone',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:tzurl',
         'title': 'tzurl'} })
    comment: Optional[list[str]] = Field(default=None, title="comment", description="""Non-processing information intended to provide a comment to the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the following reservations:  the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the commentAltRep property.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#comment'],
         'description': 'Non-processing information intended to provide a comment to '
                        'the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the '
                        'following reservations:  the LANGUAGE parameter has been '
                        'discarded. Please use xml:lang literals to express language. '
                        'For the ALTREP parameter use the commentAltRep property.',
         'domain': 'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:comment'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'comment',
         'owner': 'Timezone',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:comment',
         'title': 'comment'} })
    commentAltRep: Optional[list[str]] = Field(default=None, title="commentAltRep", description="""Alternate representation of the comment. Introduced to cover 
the ALTREP parameter of the COMMENT property. See 
documentation of ncal:comment for details.""", json_schema_extra = { "linkml_meta": {'description': 'Alternate representation of the comment. Introduced to '
                        'cover \n'
                        'the ALTREP parameter of the COMMENT property. See \n'
                        'documentation of ncal:comment for details.',
         'domain': 'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:commentAltRep'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'commentAltRep',
         'owner': 'Timezone',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:commentAltRep',
         'title': 'commentAltRep'} })
    dtstart: Optional[str] = Field(default=None, title="dtstart", description="""This property specifies when the calendar component begins. Inspired by RFC 2445 sec. 4.8.2.4""", json_schema_extra = { "linkml_meta": {'description': 'This property specifies when the calendar component begins. '
                        'Inspired by RFC 2445 sec. 4.8.2.4',
         'domain': 'UnionOfTimezoneObservanceEventFreebusyTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventFreebusyTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:dtstart'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'dtstart',
         'owner': 'Timezone',
         'range': 'NcalDateTime',
         'required': False,
         'slot_uri': 'ncal:dtstart',
         'title': 'dtstart'} })
    rdate: Optional[list[str]] = Field(default=None, title="rdate", description="""This property defines the list of date/times for a recurrence set. Inspired by RFC 2445 sec. 4.8.5.3. Note that RFC allows both DATE, DATE-TIME and PERIOD values for this property. That's why the range has been set to NcalTimeEntity.""", json_schema_extra = { "linkml_meta": {'description': 'This property defines the list of date/times for a recurrence '
                        'set. Inspired by RFC 2445 sec. 4.8.5.3. Note that RFC allows '
                        'both DATE, DATE-TIME and PERIOD values for this property. '
                        "That's why the range has been set to NcalTimeEntity.",
         'domain': 'UnionOfTimezoneObservanceEventJournalTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:rdate'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'rdate',
         'owner': 'Timezone',
         'range': 'NcalTimeEntity',
         'required': False,
         'slot_uri': 'ncal:rdate',
         'title': 'rdate'} })
    rrule: Optional[list[str]] = Field(default=None, title="rrule", description="""This property defines a rule or repeating pattern for recurring events, to-dos, or time zone definitions. sec. 4.8.5.4""", json_schema_extra = { "linkml_meta": {'description': 'This property defines a rule or repeating pattern for '
                        'recurring events, to-dos, or time zone definitions. sec. '
                        '4.8.5.4',
         'domain': 'UnionOfTimezoneObservanceEventJournalTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:rrule'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'rrule',
         'owner': 'Timezone',
         'range': 'RecurrenceRule',
         'required': False,
         'slot_uri': 'ncal:rrule',
         'title': 'rrule'} })
    exdate: Optional[list[str]] = Field(default=None, title="exdate", description="""This property defines the list of date/time exceptions for a recurring calendar component. Inspired by RFC 2445 sec. 4.8.5.1""", json_schema_extra = { "linkml_meta": {'description': 'This property defines the list of date/time exceptions for a '
                        'recurring calendar component. Inspired by RFC 2445 sec. '
                        '4.8.5.1',
         'domain': 'UnionOfEventJournalTimezoneTodo',
         'domain_of': ['UnionOfEventJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:exdate'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'exdate',
         'owner': 'Timezone',
         'range': 'NcalDateTime',
         'required': False,
         'slot_uri': 'ncal:exdate',
         'title': 'exdate'} })
    lastModified: Optional[datetime ] = Field(default=None, title="lastModified", description="""The property specifies the date and time that the information associated with the calendar component was last revised in the calendar store. Note: This is analogous to the modification date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.3. Note that the RFC allows ONLY UTC time values for this property.""", json_schema_extra = { "linkml_meta": {'description': 'The property specifies the date and time that the information '
                        'associated with the calendar component was last revised in '
                        'the calendar store. Note: This is analogous to the '
                        'modification date and time for a file in the file system. '
                        'Inspired by RFC 2445 sec. 4.8.7.3. Note that the RFC allows '
                        'ONLY UTC time values for this property.',
         'domain': 'UnionOfEventJournalTimezoneTodo',
         'domain_of': ['UnionOfEventJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:lastModified'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'lastModified',
         'owner': 'Timezone',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'ncal:lastModified',
         'title': 'lastModified'} })
    recurrenceId: Optional[str] = Field(default=None, title="recurrenceId", description="""This property is used in conjunction with the \"UID\" and \"SEQUENCE\" property to identify a specific instance of a recurring \"VEVENT\", \"VTODO\" or \"VJOURNAL\" calendar component. The property value is the effective value of the \"DTSTART\" property of the recurrence instance. Inspired by the RFC 2445 sec. 4.8.4.4""", json_schema_extra = { "linkml_meta": {'description': 'This property is used in conjunction with the "UID" and '
                        '"SEQUENCE" property to identify a specific instance of a '
                        'recurring "VEVENT", "VTODO" or "VJOURNAL" calendar component. '
                        'The property value is the effective value of the "DTSTART" '
                        'property of the recurrence instance. Inspired by the RFC 2445 '
                        'sec. 4.8.4.4',
         'domain': 'UnionOfEventJournalTimezoneTodo',
         'domain_of': ['UnionOfEventJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:recurrenceId'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'recurrenceId',
         'owner': 'Timezone',
         'range': 'RecurrenceIdentifier',
         'required': False,
         'slot_uri': 'ncal:recurrenceId',
         'title': 'recurrenceId'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Timezone',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class TimezoneObservance(UnionOfTimezoneObservanceEventJournalTimezoneTodo, UnionOfTimezoneObservanceEventFreebusyTimezoneTodo, UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo):
    """
    The source gives no description.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:TimezoneObservance',
         'description': 'The source gives no description.',
         'exact_mappings': ['legacy_ncal:TimezoneObservance'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
         'mixins': ['UnionOfTimezoneObservanceEventFreebusyTimezoneTodo',
                    'UnionOfTimezoneObservanceEventJournalTimezoneTodo'],
         'name': 'TimezoneObservance',
         'slots': ['tzname', 'tzoffsetfrom', 'tzoffsetto'],
         'title': 'TimezoneObservance'})

    tzname: Optional[list[str]] = Field(default=None, title="tzname", description="""Specifies the customary designation for a timezone description. Inspired by RFC 2445 sec. 4.8.3.2 The LANGUAGE parameter has been discarded. Please xml:lang literals to express languages. Original specification for the domain of this property stated that it must appear within the timezone component. In this ontology the TimezoneObservance class has been itroduced to clarify this specification.""", json_schema_extra = { "linkml_meta": {'description': 'Specifies the customary designation for a timezone '
                        'description. Inspired by RFC 2445 sec. 4.8.3.2 The LANGUAGE '
                        'parameter has been discarded. Please xml:lang literals to '
                        'express languages. Original specification for the domain of '
                        'this property stated that it must appear within the timezone '
                        'component. In this ontology the TimezoneObservance class has '
                        'been itroduced to clarify this specification.',
         'domain': 'TimezoneObservance',
         'domain_of': ['TimezoneObservance'],
         'exact_mappings': ['legacy_ncal:tzname'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'tzname',
         'owner': 'TimezoneObservance',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:tzname',
         'title': 'tzname'} })
    tzoffsetfrom: Optional[str] = Field(default=None, title="tzoffsetfrom", description="""This property specifies the offset which is in use prior to this time zone observance. Inspired by RFC 2445 sec. 4.8.3.3. The original domain was underspecified. It said that this property must appear within a Timezone component. In this ontology a TimezoneObservance class has been introduced to clarify this specification. The original range was UTC-OFFSET. There is no equivalent among the XSD datatypes so plain string was chosen.""", json_schema_extra = { "linkml_meta": {'description': 'This property specifies the offset which is in use prior to '
                        'this time zone observance. Inspired by RFC 2445 sec. 4.8.3.3. '
                        'The original domain was underspecified. It said that this '
                        'property must appear within a Timezone component. In this '
                        'ontology a TimezoneObservance class has been introduced to '
                        'clarify this specification. The original range was '
                        'UTC-OFFSET. There is no equivalent among the XSD datatypes so '
                        'plain string was chosen.',
         'domain': 'TimezoneObservance',
         'domain_of': ['TimezoneObservance'],
         'exact_mappings': ['legacy_ncal:tzoffsetfrom'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'tzoffsetfrom',
         'owner': 'TimezoneObservance',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:tzoffsetfrom',
         'title': 'tzoffsetfrom'} })
    tzoffsetto: Optional[str] = Field(default=None, title="tzoffsetto", description="""This property specifies the offset which is in use in this time zone observance. nspired by RFC 2445 sec. 4.8.3.4. The original domain was underspecified. It said that this property must appear within a Timezone component. In this ontology a TimezoneObservance class has been introduced to clarify this specification. The original range was UTC-OFFSET. There is no equivalent among the XSD datatypes so plain string was chosen.""", json_schema_extra = { "linkml_meta": {'description': 'This property specifies the offset which is in use in this '
                        'time zone observance. nspired by RFC 2445 sec. 4.8.3.4. The '
                        'original domain was underspecified. It said that this '
                        'property must appear within a Timezone component. In this '
                        'ontology a TimezoneObservance class has been introduced to '
                        'clarify this specification. The original range was '
                        'UTC-OFFSET. There is no equivalent among the XSD datatypes so '
                        'plain string was chosen.',
         'domain': 'TimezoneObservance',
         'domain_of': ['TimezoneObservance'],
         'exact_mappings': ['legacy_ncal:tzoffsetto'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'tzoffsetto',
         'owner': 'TimezoneObservance',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:tzoffsetto',
         'title': 'tzoffsetto'} })
    dtstart: Optional[str] = Field(default=None, title="dtstart", description="""This property specifies when the calendar component begins. Inspired by RFC 2445 sec. 4.8.2.4""", json_schema_extra = { "linkml_meta": {'description': 'This property specifies when the calendar component begins. '
                        'Inspired by RFC 2445 sec. 4.8.2.4',
         'domain': 'UnionOfTimezoneObservanceEventFreebusyTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventFreebusyTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:dtstart'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'dtstart',
         'owner': 'TimezoneObservance',
         'range': 'NcalDateTime',
         'required': False,
         'slot_uri': 'ncal:dtstart',
         'title': 'dtstart'} })
    rdate: Optional[list[str]] = Field(default=None, title="rdate", description="""This property defines the list of date/times for a recurrence set. Inspired by RFC 2445 sec. 4.8.5.3. Note that RFC allows both DATE, DATE-TIME and PERIOD values for this property. That's why the range has been set to NcalTimeEntity.""", json_schema_extra = { "linkml_meta": {'description': 'This property defines the list of date/times for a recurrence '
                        'set. Inspired by RFC 2445 sec. 4.8.5.3. Note that RFC allows '
                        'both DATE, DATE-TIME and PERIOD values for this property. '
                        "That's why the range has been set to NcalTimeEntity.",
         'domain': 'UnionOfTimezoneObservanceEventJournalTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:rdate'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'rdate',
         'owner': 'TimezoneObservance',
         'range': 'NcalTimeEntity',
         'required': False,
         'slot_uri': 'ncal:rdate',
         'title': 'rdate'} })
    rrule: Optional[list[str]] = Field(default=None, title="rrule", description="""This property defines a rule or repeating pattern for recurring events, to-dos, or time zone definitions. sec. 4.8.5.4""", json_schema_extra = { "linkml_meta": {'description': 'This property defines a rule or repeating pattern for '
                        'recurring events, to-dos, or time zone definitions. sec. '
                        '4.8.5.4',
         'domain': 'UnionOfTimezoneObservanceEventJournalTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:rrule'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'rrule',
         'owner': 'TimezoneObservance',
         'range': 'RecurrenceRule',
         'required': False,
         'slot_uri': 'ncal:rrule',
         'title': 'rrule'} })
    comment: Optional[list[str]] = Field(default=None, title="comment", description="""Non-processing information intended to provide a comment to the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the following reservations:  the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the commentAltRep property.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#comment'],
         'description': 'Non-processing information intended to provide a comment to '
                        'the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the '
                        'following reservations:  the LANGUAGE parameter has been '
                        'discarded. Please use xml:lang literals to express language. '
                        'For the ALTREP parameter use the commentAltRep property.',
         'domain': 'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:comment'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'comment',
         'owner': 'TimezoneObservance',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:comment',
         'title': 'comment'} })
    commentAltRep: Optional[list[str]] = Field(default=None, title="commentAltRep", description="""Alternate representation of the comment. Introduced to cover 
the ALTREP parameter of the COMMENT property. See 
documentation of ncal:comment for details.""", json_schema_extra = { "linkml_meta": {'description': 'Alternate representation of the comment. Introduced to '
                        'cover \n'
                        'the ALTREP parameter of the COMMENT property. See \n'
                        'documentation of ncal:comment for details.',
         'domain': 'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:commentAltRep'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'commentAltRep',
         'owner': 'TimezoneObservance',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:commentAltRep',
         'title': 'commentAltRep'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'TimezoneObservance',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Todo(UnionOfTimezoneObservanceEventJournalTimezoneTodo, UnionOfTimezoneObservanceEventFreebusyTimezoneTodo, UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo, UnionOfEventTodo, UnionOfEventJournalTodo, UnionOfEventJournalTimezoneTodo, UnionOfEventFreebusyJournalTodo, UnionOfAlarmEventTodo, UnionOfAlarmEventJournalTodo, UnionOfAlarmEventFreebusyTodo, UnionOfAlarmEventFreebusyJournalTodo):
    """
    Provide a grouping of calendar properties that describe a to-do.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
         'class_uri': 'ncal:Todo',
         'description': 'Provide a grouping of calendar properties that describe a '
                        'to-do.',
         'exact_mappings': ['legacy_ncal:Todo'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'UnionOfAlarmEventFreebusyJournalTodo',
         'mixins': ['UnionOfAlarmEventFreebusyTodo',
                    'UnionOfAlarmEventJournalTodo',
                    'UnionOfAlarmEventTodo',
                    'UnionOfEventFreebusyJournalTodo',
                    'UnionOfEventJournalTimezoneTodo',
                    'UnionOfEventJournalTodo',
                    'UnionOfEventTodo',
                    'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
                    'UnionOfTimezoneObservanceEventFreebusyTimezoneTodo',
                    'UnionOfTimezoneObservanceEventJournalTimezoneTodo'],
         'name': 'Todo',
         'slots': ['completed', 'due', 'percentComplete', 'todoStatus'],
         'title': 'Todo'})

    completed: Optional[datetime ] = Field(default=None, title="completed", description="""This property defines the date and time that a to-do was actually completed. Inspired by RFC 2445 sec. 4.8.2.1. Note that the RFC allows ONLY UTC time values for this property.""", json_schema_extra = { "linkml_meta": {'description': 'This property defines the date and time that a to-do was '
                        'actually completed. Inspired by RFC 2445 sec. 4.8.2.1. Note '
                        'that the RFC allows ONLY UTC time values for this property.',
         'domain': 'Todo',
         'domain_of': ['Todo'],
         'exact_mappings': ['legacy_ncal:completed'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'completed',
         'owner': 'Todo',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'ncal:completed',
         'title': 'completed'} })
    due: Optional[str] = Field(default=None, title="due", description="""This property defines the date and time that a to-do is expected to be completed. Inspired by RFC 2445 sec. 4.8.2.3""", json_schema_extra = { "linkml_meta": {'description': 'This property defines the date and time that a to-do is '
                        'expected to be completed. Inspired by RFC 2445 sec. 4.8.2.3',
         'domain': 'Todo',
         'domain_of': ['Todo'],
         'exact_mappings': ['legacy_ncal:due'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'due',
         'owner': 'Todo',
         'range': 'NcalDateTime',
         'required': False,
         'slot_uri': 'ncal:due',
         'title': 'due'} })
    percentComplete: Optional[list[int]] = Field(default=None, title="percentComplete", description="""This property is used by an assignee or delegatee of a to-do to convey the percent completion of a to-do to the Organizer. Inspired by RFC 2445 sec. 4.8.1.8""", json_schema_extra = { "linkml_meta": {'description': 'This property is used by an assignee or delegatee of a to-do '
                        'to convey the percent completion of a to-do to the Organizer. '
                        'Inspired by RFC 2445 sec. 4.8.1.8',
         'domain': 'Todo',
         'domain_of': ['Todo'],
         'exact_mappings': ['legacy_ncal:percentComplete'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'percentComplete',
         'owner': 'Todo',
         'range': 'integer',
         'required': False,
         'slot_uri': 'ncal:percentComplete',
         'title': 'percentComplete'} })
    todoStatus: Optional[str] = Field(default=None, title="status", description="""Defines the overall status or confirmation for a todo. Based on the STATUS property defined in RFC 2445 sec. 4.8.1.11.""", json_schema_extra = { "linkml_meta": {'description': 'Defines the overall status or confirmation for a todo. Based '
                        'on the STATUS property defined in RFC 2445 sec. 4.8.1.11.',
         'domain': 'Todo',
         'domain_of': ['Todo'],
         'exact_mappings': ['legacy_ncal:todoStatus'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'todoStatus',
         'owner': 'Todo',
         'range': 'TodoStatus',
         'required': False,
         'slot_uri': 'ncal:todoStatus',
         'title': 'status'} })
    duration: Optional[str] = Field(default=None, title="duration", description="""The property specifies a positive duration of time. Inspired by RFC 2445 sec. 4.8.2.5""", json_schema_extra = { "linkml_meta": {'description': 'The property specifies a positive duration of time. Inspired '
                        'by RFC 2445 sec. 4.8.2.5',
         'domain': 'UnionOfAlarmEventFreebusyTodo',
         'domain_of': ['UnionOfAlarmEventFreebusyTodo'],
         'exact_mappings': ['legacy_ncal:duration'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'duration',
         'owner': 'Todo',
         'range': 'xsdDuration',
         'required': False,
         'slot_uri': 'ncal:duration',
         'title': 'duration'} })
    attach: Optional[list[str]] = Field(default=None, title="attach", description="""The property provides the capability to associate a document object with a calendar component. Defined in the RFC 2445 sec. 4.8.1.1""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasPart'],
         'description': 'The property provides the capability to associate a document '
                        'object with a calendar component. Defined in the RFC 2445 '
                        'sec. 4.8.1.1',
         'domain': 'UnionOfAlarmEventJournalTodo',
         'domain_of': ['UnionOfAlarmEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:attach'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'attach',
         'owner': 'Todo',
         'range': 'Attachment',
         'required': False,
         'slot_uri': 'ncal:attach',
         'title': 'attach'} })
    description: Optional[list[str]] = Field(default=None, title="description", description="""A more complete description of the calendar component, than  that provided by the ncal:summary property.Inspired by RFC 2445 sec. 4.8.1.5 with following reservations:  the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the descriptionAltRep property.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#description'],
         'description': 'A more complete description of the calendar component, than  '
                        'that provided by the ncal:summary property.Inspired by RFC '
                        '2445 sec. 4.8.1.5 with following reservations:  the LANGUAGE '
                        'parameter has been discarded. Please use xml:lang literals to '
                        'express language. For the ALTREP parameter use the '
                        'descriptionAltRep property.',
         'domain': 'UnionOfAlarmEventJournalTodo',
         'domain_of': ['UnionOfAlarmEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:description'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'description',
         'owner': 'Todo',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:description',
         'title': 'description'} })
    descriptionAltRep: Optional[list[str]] = Field(default=None, title="descriptionAltRep", description="""Alternate representation of the calendar entity description. Introduced to cover 
the ALTREP parameter of the DESCRIPTION property. See 
documentation of ncal:description for details.""", json_schema_extra = { "linkml_meta": {'description': 'Alternate representation of the calendar entity description. '
                        'Introduced to cover \n'
                        'the ALTREP parameter of the DESCRIPTION property. See \n'
                        'documentation of ncal:description for details.',
         'domain': 'UnionOfAlarmEventJournalTodo',
         'domain_of': ['UnionOfAlarmEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:descriptionAltRep'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'descriptionAltRep',
         'owner': 'Todo',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:descriptionAltRep',
         'title': 'descriptionAltRep'} })
    summary: Optional[list[str]] = Field(default=None, title="summary", description="""Defines a short summary or subject for the calendar component. Inspired by RFC 2445 sec 4.8.1.12 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the summaryAltRep property.""", json_schema_extra = { "linkml_meta": {'description': 'Defines a short summary or subject for the calendar '
                        'component. Inspired by RFC 2445 sec 4.8.1.12 with the '
                        'following reservations: the LANGUAGE parameter has been '
                        'discarded. Please use xml:lang literals to express language. '
                        'For the ALTREP parameter use the summaryAltRep property.',
         'domain': 'UnionOfAlarmEventJournalTodo',
         'domain_of': ['UnionOfAlarmEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:summary'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'summary',
         'owner': 'Todo',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:summary',
         'title': 'summary'} })
    summaryAltRep: Optional[list[str]] = Field(default=None, title="summaryAltRep", description="""Alternate representation of the comment. Introduced to cover 
the ALTREP parameter of the SUMMARY property. See 
documentation of ncal:summary for details.""", json_schema_extra = { "linkml_meta": {'description': 'Alternate representation of the comment. Introduced to '
                        'cover \n'
                        'the ALTREP parameter of the SUMMARY property. See \n'
                        'documentation of ncal:summary for details.',
         'domain': 'UnionOfAlarmEventJournalTodo',
         'domain_of': ['UnionOfAlarmEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:summaryAltRep'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'summaryAltRep',
         'owner': 'Todo',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:summaryAltRep',
         'title': 'summaryAltRep'} })
    trigger: Optional[list[str]] = Field(default=None, title="trigger", description="""This property specifies when an alarm will trigger. Inspired by RFC 2445 sec. 4.8.6.3 Originally the value of this property could accept two types : duration and date-time. To express this fact a Trigger class has been introduced. It also has a related property to account for the RELATED parameter.""", json_schema_extra = { "linkml_meta": {'description': 'This property specifies when an alarm will trigger. Inspired '
                        'by RFC 2445 sec. 4.8.6.3 Originally the value of this '
                        'property could accept two types : duration and date-time. To '
                        'express this fact a Trigger class has been introduced. It '
                        'also has a related property to account for the RELATED '
                        'parameter.',
         'domain': 'UnionOfAlarmEventTodo',
         'domain_of': ['UnionOfAlarmEventTodo'],
         'exact_mappings': ['legacy_ncal:trigger'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'trigger',
         'owner': 'Todo',
         'range': 'Trigger',
         'required': False,
         'slot_uri': 'ncal:trigger',
         'title': 'trigger'} })
    contact: Optional[list[str]] = Field(default=None, title="contact", description="""The property is used to represent contact information or alternately a reference to contact information associated with the calendar component. Inspired by RFC 2445 sec. 4.8.4.2 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the contactAltRep property.RFC doesn't define any format for the string.""", json_schema_extra = { "linkml_meta": {'description': 'The property is used to represent contact information or '
                        'alternately a reference to contact information associated '
                        'with the calendar component. Inspired by RFC 2445 sec. '
                        '4.8.4.2 with the following reservations: the LANGUAGE '
                        'parameter has been discarded. Please use xml:lang literals to '
                        'express language. For the ALTREP parameter use the '
                        "contactAltRep property.RFC doesn't define any format for the "
                        'string.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:contact'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'contact',
         'owner': 'Todo',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:contact',
         'title': 'contact'} })
    contactAltRep: Optional[list[str]] = Field(default=None, title="contactAltRep", description="""Alternate representation of the contact property. Introduced to cover 
the ALTREP parameter of the CONTACT property. See 
documentation of ncal:contact for details.""", json_schema_extra = { "linkml_meta": {'description': 'Alternate representation of the contact property. Introduced '
                        'to cover \n'
                        'the ALTREP parameter of the CONTACT property. See \n'
                        'documentation of ncal:contact for details.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:contactAltRep'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'contactAltRep',
         'owner': 'Todo',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:contactAltRep',
         'title': 'contactAltRep'} })
    dtstamp: Optional[datetime ] = Field(default=None, title="dtstamp", description="""The property indicates the date/time that the instance of the iCalendar object was created. Inspired by RFC 2445 sec. 4.8.7.1. Note that the RFC allows ONLY UTC values for this property.""", json_schema_extra = { "linkml_meta": {'description': 'The property indicates the date/time that the instance of the '
                        'iCalendar object was created. Inspired by RFC 2445 sec. '
                        '4.8.7.1. Note that the RFC allows ONLY UTC values for this '
                        'property.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:dtstamp'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'dtstamp',
         'owner': 'Todo',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'ncal:dtstamp',
         'title': 'dtstamp'} })
    organizer: Optional[list[str]] = Field(default=None, title="organizer", description="""The property defines the organizer for a calendar component. Inspired by RFC 2445 sec. 4.8.4.3. Originally this property accepted many parameters. The Organizer class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance.""", json_schema_extra = { "linkml_meta": {'description': 'The property defines the organizer for a calendar component. '
                        'Inspired by RFC 2445 sec. 4.8.4.3. Originally this property '
                        'accepted many parameters. The Organizer class has been '
                        'introduced to express them all. Note that NCAL is aligned '
                        'with NCO. The actual value (of the CAL-ADDRESS type) is '
                        'expressed as an instance of nco:Contact. Remember that the CN '
                        'parameter has been removed from NCAL. Instead that value '
                        'should be expressed using nco:fullname property of the above '
                        'mentioned nco:Contact instance.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:organizer'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'organizer',
         'owner': 'Todo',
         'range': 'Organizer',
         'required': False,
         'slot_uri': 'ncal:organizer',
         'title': 'organizer'} })
    requestStatus: Optional[str] = Field(default=None, title="requestStatus", description="""This property defines the status code returned for a scheduling request. Inspired by RFC 2445 sec. 4.8.8.2. Original value of this property was a four-element structure. The RequestStatus class has been introduced to express it. In RFC 2445 this property could have the LANGUAGE parameter. This has been discarded in this ontology. Use xml:lang literals to express it if necessary.""", json_schema_extra = { "linkml_meta": {'description': 'This property defines the status code returned for a '
                        'scheduling request. Inspired by RFC 2445 sec. 4.8.8.2. '
                        'Original value of this property was a four-element structure. '
                        'The RequestStatus class has been introduced to express it. In '
                        'RFC 2445 this property could have the LANGUAGE parameter. '
                        'This has been discarded in this ontology. Use xml:lang '
                        'literals to express it if necessary.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:requestStatus'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'requestStatus',
         'owner': 'Todo',
         'range': 'RequestStatus',
         'required': False,
         'slot_uri': 'ncal:requestStatus',
         'title': 'requestStatus'} })
    uid: Optional[str] = Field(default=None, title="uid", description="""This property defines the persistent, globally unique identifier for the calendar component. Inspired by the RFC 2445 sec 4.8.4.7""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#identifier'],
         'description': 'This property defines the persistent, globally unique '
                        'identifier for the calendar component. Inspired by the RFC '
                        '2445 sec 4.8.4.7',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:uid'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'uid',
         'owner': 'Todo',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:uid',
         'title': 'uid'} })
    url: Optional[str] = Field(default=None, title="url", description="""This property defines a Uniform Resource Locator (URL) associated with the iCalendar object. Inspired by the RFC 2445 sec. 4.8.4.6. Original range had been specified as URI.""", json_schema_extra = { "linkml_meta": {'description': 'This property defines a Uniform Resource Locator (URL) '
                        'associated with the iCalendar object. Inspired by the RFC '
                        '2445 sec. 4.8.4.6. Original range had been specified as URI.',
         'domain': 'UnionOfEventFreebusyJournalTodo',
         'domain_of': ['UnionOfEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:url'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'url',
         'owner': 'Todo',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:url',
         'title': 'url'} })
    exdate: Optional[list[str]] = Field(default=None, title="exdate", description="""This property defines the list of date/time exceptions for a recurring calendar component. Inspired by RFC 2445 sec. 4.8.5.1""", json_schema_extra = { "linkml_meta": {'description': 'This property defines the list of date/time exceptions for a '
                        'recurring calendar component. Inspired by RFC 2445 sec. '
                        '4.8.5.1',
         'domain': 'UnionOfEventJournalTimezoneTodo',
         'domain_of': ['UnionOfEventJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:exdate'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'exdate',
         'owner': 'Todo',
         'range': 'NcalDateTime',
         'required': False,
         'slot_uri': 'ncal:exdate',
         'title': 'exdate'} })
    lastModified: Optional[datetime ] = Field(default=None, title="lastModified", description="""The property specifies the date and time that the information associated with the calendar component was last revised in the calendar store. Note: This is analogous to the modification date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.3. Note that the RFC allows ONLY UTC time values for this property.""", json_schema_extra = { "linkml_meta": {'description': 'The property specifies the date and time that the information '
                        'associated with the calendar component was last revised in '
                        'the calendar store. Note: This is analogous to the '
                        'modification date and time for a file in the file system. '
                        'Inspired by RFC 2445 sec. 4.8.7.3. Note that the RFC allows '
                        'ONLY UTC time values for this property.',
         'domain': 'UnionOfEventJournalTimezoneTodo',
         'domain_of': ['UnionOfEventJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:lastModified'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'lastModified',
         'owner': 'Todo',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'ncal:lastModified',
         'title': 'lastModified'} })
    recurrenceId: Optional[str] = Field(default=None, title="recurrenceId", description="""This property is used in conjunction with the \"UID\" and \"SEQUENCE\" property to identify a specific instance of a recurring \"VEVENT\", \"VTODO\" or \"VJOURNAL\" calendar component. The property value is the effective value of the \"DTSTART\" property of the recurrence instance. Inspired by the RFC 2445 sec. 4.8.4.4""", json_schema_extra = { "linkml_meta": {'description': 'This property is used in conjunction with the "UID" and '
                        '"SEQUENCE" property to identify a specific instance of a '
                        'recurring "VEVENT", "VTODO" or "VJOURNAL" calendar component. '
                        'The property value is the effective value of the "DTSTART" '
                        'property of the recurrence instance. Inspired by the RFC 2445 '
                        'sec. 4.8.4.4',
         'domain': 'UnionOfEventJournalTimezoneTodo',
         'domain_of': ['UnionOfEventJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:recurrenceId'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'recurrenceId',
         'owner': 'Todo',
         'range': 'RecurrenceIdentifier',
         'required': False,
         'slot_uri': 'ncal:recurrenceId',
         'title': 'recurrenceId'} })
    categories: Optional[list[str]] = Field(default=None, title="categories", description="""Categories for a calendar component. Inspired by RFC 2445 sec 4.8.1.2 with the following reservations: The LANGUAGE parameter has been discarded. Please use xml:lang literals to express multiple languages. This property can specify multiple comma-separated categories. The order of categories doesn't matter. Please use a separate triple for each category.""", json_schema_extra = { "linkml_meta": {'description': 'Categories for a calendar component. Inspired by RFC 2445 sec '
                        '4.8.1.2 with the following reservations: The LANGUAGE '
                        'parameter has been discarded. Please use xml:lang literals to '
                        'express multiple languages. This property can specify '
                        'multiple comma-separated categories. The order of categories '
                        "doesn't matter. Please use a separate triple for each "
                        'category.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:categories'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'categories',
         'owner': 'Todo',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:categories',
         'title': 'categories'} })
    class_: Optional[str] = Field(default=None, alias="class", title="class", description="""Defines the access classification for a calendar component. Inspired by RFC 2445 sec. 4.8.1.3 with the following reservations:  this property has limited vocabulary. Possible values are:  PUBLIC, PRIVATE and CONFIDENTIAL. The default is PUBLIC. Those values are expressed as instances of the AccessClassification class. The user may create his/her own if necessary.""", json_schema_extra = { "linkml_meta": {'description': 'Defines the access classification for a calendar component. '
                        'Inspired by RFC 2445 sec. 4.8.1.3 with the following '
                        'reservations:  this property has limited vocabulary. Possible '
                        'values are:  PUBLIC, PRIVATE and CONFIDENTIAL. The default is '
                        'PUBLIC. Those values are expressed as instances of the '
                        'AccessClassification class. The user may create his/her own '
                        'if necessary.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:class'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'class',
         'owner': 'Todo',
         'range': 'AccessClassification',
         'required': False,
         'slot_uri': 'ncal:class',
         'title': 'class'} })
    created: Optional[datetime ] = Field(default=None, title="created", description="""This property specifies the date and time that the calendar information was created by the calendar user agent in the calendar store. Note: This is analogous to the creation date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.1. Note that this property is a subproperty of nie:created. The domain of nie:created is nie:DataObject. It is not a superclass of UnionOf_Vevent_Vjournal_Vtodo, but since that union is conceived as an 'abstract' class, and in real-life all resources referenced by this property will also be DataObjects, than this shouldn't cause too much of a problem. Note that RFC allows ONLY UTC time values for this property.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#created'],
         'description': 'This property specifies the date and time that the calendar '
                        'information was created by the calendar user agent in the '
                        'calendar store. Note: This is analogous to the creation date '
                        'and time for a file in the file system. Inspired by RFC 2445 '
                        'sec. 4.8.7.1. Note that this property is a subproperty of '
                        'nie:created. The domain of nie:created is nie:DataObject. It '
                        'is not a superclass of UnionOf_Vevent_Vjournal_Vtodo, but '
                        "since that union is conceived as an 'abstract' class, and in "
                        'real-life all resources referenced by this property will also '
                        "be DataObjects, than this shouldn't cause too much of a "
                        'problem. Note that RFC allows ONLY UTC time values for this '
                        'property.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:created'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'created',
         'owner': 'Todo',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'ncal:created',
         'title': 'created'} })
    exrule: Optional[list[str]] = Field(default=None, title="exrule", description="""This property defines a rule or repeating pattern for an exception to a recurrence set. Inspired by RFC 2445 sec. 4.8.5.2.""", json_schema_extra = { "linkml_meta": {'description': 'This property defines a rule or repeating pattern for an '
                        'exception to a recurrence set. Inspired by RFC 2445 sec. '
                        '4.8.5.2.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:exrule'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'exrule',
         'owner': 'Todo',
         'range': 'RecurrenceRule',
         'required': False,
         'slot_uri': 'ncal:exrule',
         'title': 'exrule'} })
    ncalRelation: Optional[list[str]] = Field(default=None, title="ncalRelation", description="""A common superproperty for all types of ncal relations. It is not to be used directly.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/relation'],
         'description': 'A common superproperty for all types of ncal relations. It is '
                        'not to be used directly.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:ncalRelation'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'ncalRelation',
         'owner': 'Todo',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:ncalRelation',
         'title': 'ncalRelation'} })
    relatedToChild: Optional[list[str]] = Field(default=None, title="relatedToChild", description="""The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with RELTYPE=CHILD parameter.""", json_schema_extra = { "linkml_meta": {'description': 'The property is used to represent a relationship or reference '
                        'between one calendar component and another. Inspired by RFC '
                        '2445 sec. 4.8.4.5. Originally this property had a RELTYPE '
                        'parameter. It has been decided to introduce three different '
                        'properties to express the values of that parameter. This '
                        'property expresses the RELATED-TO property with RELTYPE=CHILD '
                        'parameter.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:relatedToChild'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'ncalRelation',
         'multivalued': True,
         'name': 'relatedToChild',
         'owner': 'Todo',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:relatedToChild',
         'title': 'relatedToChild'} })
    relatedToParent: Optional[list[str]] = Field(default=None, title="relatedToParent", description="""The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided that it is more natural to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with no RELTYPE parameter (the default value is PARENT), or with explicit RELTYPE=PARENT parameter.""", json_schema_extra = { "linkml_meta": {'description': 'The property is used to represent a relationship or reference '
                        'between one calendar component and another. Inspired by RFC '
                        '2445 sec. 4.8.4.5. Originally this property had a RELTYPE '
                        'parameter. It has been decided that it is more natural to '
                        'introduce three different properties to express the values of '
                        'that parameter. This property expresses the RELATED-TO '
                        'property with no RELTYPE parameter (the default value is '
                        'PARENT), or with explicit RELTYPE=PARENT parameter.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:relatedToParent'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'ncalRelation',
         'multivalued': True,
         'name': 'relatedToParent',
         'owner': 'Todo',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:relatedToParent',
         'title': 'relatedToParent'} })
    relatedToSibling: Optional[list[str]] = Field(default=None, title="relatedToSibling", description="""The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided that it is more natural to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with RELTYPE=SIBLING parameter.""", json_schema_extra = { "linkml_meta": {'description': 'The property is used to represent a relationship or reference '
                        'between one calendar component and another. Inspired by RFC '
                        '2445 sec. 4.8.4.5. Originally this property had a RELTYPE '
                        'parameter. It has been decided that it is more natural to '
                        'introduce three different properties to express the values of '
                        'that parameter. This property expresses the RELATED-TO '
                        'property with RELTYPE=SIBLING parameter.',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:relatedToSibling'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'ncalRelation',
         'multivalued': True,
         'name': 'relatedToSibling',
         'owner': 'Todo',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:relatedToSibling',
         'title': 'relatedToSibling'} })
    sequence: Optional[int] = Field(default=None, title="sequence", description="""This property defines the revision sequence number of the calendar component within a sequence of revisions. Inspired by RFC 2445 sec. 4.8.7.4""", json_schema_extra = { "linkml_meta": {'description': 'This property defines the revision sequence number of the '
                        'calendar component within a sequence of revisions. Inspired '
                        'by RFC 2445 sec. 4.8.7.4',
         'domain': 'UnionOfEventJournalTodo',
         'domain_of': ['UnionOfEventJournalTodo'],
         'exact_mappings': ['legacy_ncal:sequence'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'sequence',
         'owner': 'Todo',
         'range': 'integer',
         'required': False,
         'slot_uri': 'ncal:sequence',
         'title': 'sequence'} })
    geo: Optional[str] = Field(default=None, title="geo", description="""This property specifies information related to the global position for the activity specified by a calendar component. Inspired by RFC 2445 sec. 4.8.1.6""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'http://www.w3.org/2003/01/geo/wgs84_pos#Point'}},
         'description': 'This property specifies information related to the global '
                        'position for the activity specified by a calendar component. '
                        'Inspired by RFC 2445 sec. 4.8.1.6',
         'domain': 'UnionOfEventTodo',
         'domain_of': ['UnionOfEventTodo'],
         'exact_mappings': ['legacy_ncal:geo'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'geo',
         'owner': 'Todo',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:geo',
         'title': 'geo'} })
    hasAlarm: Optional[list[str]] = Field(default=None, title="hasAlarm", description="""Links an event or a todo with a DataObject that can be interpreted as an alarm. This property has no direct equivalent in the RFC 2445. It has been provided to express this relation.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasPart'],
         'description': 'Links an event or a todo with a DataObject that can be '
                        'interpreted as an alarm. This property has no direct '
                        'equivalent in the RFC 2445. It has been provided to express '
                        'this relation.',
         'domain': 'UnionOfEventTodo',
         'domain_of': ['UnionOfEventTodo'],
         'exact_mappings': ['legacy_ncal:hasAlarm'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'hasAlarm',
         'owner': 'Todo',
         'range': 'CalendarDataObject',
         'required': False,
         'slot_uri': 'ncal:hasAlarm',
         'title': 'hasAlarm'} })
    location: Optional[str] = Field(default=None, title="location", description="""Defines the intended venue for the activity defined by a calendar component. Inspired by RFC 2445 sec 4.8.1.7 with the following reservations:  the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language.  For the ALTREP parameter use the locationAltRep property.""", json_schema_extra = { "linkml_meta": {'description': 'Defines the intended venue for the activity defined by a '
                        'calendar component. Inspired by RFC 2445 sec 4.8.1.7 with the '
                        'following reservations:  the LANGUAGE parameter has been '
                        'discarded. Please use xml:lang literals to express language.  '
                        'For the ALTREP parameter use the locationAltRep property.',
         'domain': 'UnionOfEventTodo',
         'domain_of': ['UnionOfEventTodo'],
         'exact_mappings': ['legacy_ncal:location'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'location',
         'owner': 'Todo',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:location',
         'title': 'location'} })
    locationAltRep: Optional[list[str]] = Field(default=None, title="locationAltRep", description="""Alternate representation of the event or todo location. 
Introduced to cover the ALTREP parameter of the LOCATION 
property. See documentation of ncal:location for details.""", json_schema_extra = { "linkml_meta": {'description': 'Alternate representation of the event or todo location. \n'
                        'Introduced to cover the ALTREP parameter of the LOCATION \n'
                        'property. See documentation of ncal:location for details.',
         'domain': 'UnionOfEventTodo',
         'domain_of': ['UnionOfEventTodo'],
         'exact_mappings': ['legacy_ncal:locationAltRep'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'locationAltRep',
         'owner': 'Todo',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:locationAltRep',
         'title': 'locationAltRep'} })
    priority: Optional[int] = Field(default=None, title="priority", description="""The property defines the relative priority for a calendar component. Inspired by RFC 2445 sec. 4.8.1.9""", json_schema_extra = { "linkml_meta": {'description': 'The property defines the relative priority for a calendar '
                        'component. Inspired by RFC 2445 sec. 4.8.1.9',
         'domain': 'UnionOfEventTodo',
         'domain_of': ['UnionOfEventTodo'],
         'exact_mappings': ['legacy_ncal:priority'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'priority',
         'owner': 'Todo',
         'range': 'integer',
         'required': False,
         'slot_uri': 'ncal:priority',
         'title': 'priority'} })
    resources: Optional[list[str]] = Field(default=None, title="resources", description="""Defines the equipment or resources anticipated for an activity specified by a calendar entity. Inspired by RFC 2445 sec. 4.8.1.10 with the following reservations:  the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the resourcesAltRep property. This property specifies multiple resources. The order is not important. it is recommended to introduce a separate triple for each resource.""", json_schema_extra = { "linkml_meta": {'description': 'Defines the equipment or resources anticipated for an '
                        'activity specified by a calendar entity. Inspired by RFC 2445 '
                        'sec. 4.8.1.10 with the following reservations:  the LANGUAGE '
                        'parameter has been discarded. Please use xml:lang literals to '
                        'express language. For the ALTREP parameter use the '
                        'resourcesAltRep property. This property specifies multiple '
                        'resources. The order is not important. it is recommended to '
                        'introduce a separate triple for each resource.',
         'domain': 'UnionOfEventTodo',
         'domain_of': ['UnionOfEventTodo'],
         'exact_mappings': ['legacy_ncal:resources'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'resources',
         'owner': 'Todo',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:resources',
         'title': 'resources'} })
    resourcesAltRep: Optional[list[str]] = Field(default=None, title="resourcesAltRep", description="""Alternate representation of the resources needed for an event or todo. Introduced to cover the ALTREP parameter of the resources property. See documentation for ncal:resources for details.""", json_schema_extra = { "linkml_meta": {'description': 'Alternate representation of the resources needed for an event '
                        'or todo. Introduced to cover the ALTREP parameter of the '
                        'resources property. See documentation for ncal:resources for '
                        'details.',
         'domain': 'UnionOfEventTodo',
         'domain_of': ['UnionOfEventTodo'],
         'exact_mappings': ['legacy_ncal:resourcesAltRep'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'resourcesAltRep',
         'owner': 'Todo',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:resourcesAltRep',
         'title': 'resourcesAltRep'} })
    comment: Optional[list[str]] = Field(default=None, title="comment", description="""Non-processing information intended to provide a comment to the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the following reservations:  the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the commentAltRep property.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#comment'],
         'description': 'Non-processing information intended to provide a comment to '
                        'the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the '
                        'following reservations:  the LANGUAGE parameter has been '
                        'discarded. Please use xml:lang literals to express language. '
                        'For the ALTREP parameter use the commentAltRep property.',
         'domain': 'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:comment'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'comment',
         'owner': 'Todo',
         'range': 'string',
         'required': False,
         'slot_uri': 'ncal:comment',
         'title': 'comment'} })
    commentAltRep: Optional[list[str]] = Field(default=None, title="commentAltRep", description="""Alternate representation of the comment. Introduced to cover 
the ALTREP parameter of the COMMENT property. See 
documentation of ncal:comment for details.""", json_schema_extra = { "linkml_meta": {'description': 'Alternate representation of the comment. Introduced to '
                        'cover \n'
                        'the ALTREP parameter of the COMMENT property. See \n'
                        'documentation of ncal:comment for details.',
         'domain': 'UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:commentAltRep'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'commentAltRep',
         'owner': 'Todo',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ncal:commentAltRep',
         'title': 'commentAltRep'} })
    dtstart: Optional[str] = Field(default=None, title="dtstart", description="""This property specifies when the calendar component begins. Inspired by RFC 2445 sec. 4.8.2.4""", json_schema_extra = { "linkml_meta": {'description': 'This property specifies when the calendar component begins. '
                        'Inspired by RFC 2445 sec. 4.8.2.4',
         'domain': 'UnionOfTimezoneObservanceEventFreebusyTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventFreebusyTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:dtstart'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': False,
         'name': 'dtstart',
         'owner': 'Todo',
         'range': 'NcalDateTime',
         'required': False,
         'slot_uri': 'ncal:dtstart',
         'title': 'dtstart'} })
    rdate: Optional[list[str]] = Field(default=None, title="rdate", description="""This property defines the list of date/times for a recurrence set. Inspired by RFC 2445 sec. 4.8.5.3. Note that RFC allows both DATE, DATE-TIME and PERIOD values for this property. That's why the range has been set to NcalTimeEntity.""", json_schema_extra = { "linkml_meta": {'description': 'This property defines the list of date/times for a recurrence '
                        'set. Inspired by RFC 2445 sec. 4.8.5.3. Note that RFC allows '
                        'both DATE, DATE-TIME and PERIOD values for this property. '
                        "That's why the range has been set to NcalTimeEntity.",
         'domain': 'UnionOfTimezoneObservanceEventJournalTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:rdate'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'rdate',
         'owner': 'Todo',
         'range': 'NcalTimeEntity',
         'required': False,
         'slot_uri': 'ncal:rdate',
         'title': 'rdate'} })
    rrule: Optional[list[str]] = Field(default=None, title="rrule", description="""This property defines a rule or repeating pattern for recurring events, to-dos, or time zone definitions. sec. 4.8.5.4""", json_schema_extra = { "linkml_meta": {'description': 'This property defines a rule or repeating pattern for '
                        'recurring events, to-dos, or time zone definitions. sec. '
                        '4.8.5.4',
         'domain': 'UnionOfTimezoneObservanceEventJournalTimezoneTodo',
         'domain_of': ['UnionOfTimezoneObservanceEventJournalTimezoneTodo'],
         'exact_mappings': ['legacy_ncal:rrule'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'rrule',
         'owner': 'Todo',
         'range': 'RecurrenceRule',
         'required': False,
         'slot_uri': 'ncal:rrule',
         'title': 'rrule'} })
    attendee: Optional[list[str]] = Field(default=None, title="attendee", description="""The property defines an \"Attendee\" within a calendar component. Inspired by RFC 2445 sec. 4.8.4.1. Originally this property accepted many parameters. The Attendee class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. The RFC stated that whenever this property is attached to a Valarm instance, the Attendee cannot have any parameters apart from involvedContact.""", json_schema_extra = { "linkml_meta": {'description': 'The property defines an "Attendee" within a calendar '
                        'component. Inspired by RFC 2445 sec. 4.8.4.1. Originally this '
                        'property accepted many parameters. The Attendee class has '
                        'been introduced to express them all. Note that NCAL is '
                        'aligned with NCO. The actual value (of the CAL-ADDRESS type) '
                        'is expressed as an instance of nco:Contact. Remember that the '
                        'CN parameter has been removed from NCAL. Instead that value '
                        'should be expressed using nco:fullname property of the above '
                        'mentioned nco:Contact instance. The RFC stated that whenever '
                        'this property is attached to a Valarm instance, the Attendee '
                        'cannot have any parameters apart from involvedContact.',
         'domain': 'UnionOfAlarmEventFreebusyJournalTodo',
         'domain_of': ['UnionOfAlarmEventFreebusyJournalTodo'],
         'exact_mappings': ['legacy_ncal:attendee'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'multivalued': True,
         'name': 'attendee',
         'owner': 'Todo',
         'range': 'Attendee',
         'required': False,
         'slot_uri': 'ncal:attendee',
         'title': 'attendee'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Todo',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Weekday(Resource):
    """
    Day of the week. This class has been created to provide the limited vocabulary for ncal:byday property. See the documentation for ncal:byday for details.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ncal:Weekday',
         'description': 'Day of the week. This class has been created to provide the '
                        'limited vocabulary for ncal:byday property. See the '
                        'documentation for ncal:byday for details.',
         'exact_mappings': ['legacy_ncal:Weekday'],
         'from_schema': 'https://w3id.org/semanticdesktop/ncal',
         'is_a': 'Resource',
         'name': 'Weekday',
         'title': 'Weekday'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Weekday',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
Resource.model_rebuild()
AccessClassification.model_rebuild()
AlarmAction.model_rebuild()
Attachment.model_rebuild()
AttachmentEncoding.model_rebuild()
AttendeeOrOrganizer.model_rebuild()
Attendee.model_rebuild()
AttendeeRole.model_rebuild()
BydayRulePart.model_rebuild()
Calendar.model_rebuild()
CalendarDataObject.model_rebuild()
CalendarScale.model_rebuild()
CalendarUserType.model_rebuild()
EventStatus.model_rebuild()
FreebusyType.model_rebuild()
JournalStatus.model_rebuild()
NcalTimeEntity.model_rebuild()
NcalDateTime.model_rebuild()
NcalPeriod.model_rebuild()
FreebusyPeriod.model_rebuild()
Organizer.model_rebuild()
ParticipationStatus.model_rebuild()
RecurrenceFrequency.model_rebuild()
RecurrenceIdentifier.model_rebuild()
RecurrenceIdentifierRange.model_rebuild()
RecurrenceRule.model_rebuild()
RequestStatus.model_rebuild()
TimeTransparency.model_rebuild()
TodoStatus.model_rebuild()
Trigger.model_rebuild()
TriggerRelation.model_rebuild()
UnionParentClass.model_rebuild()
UnionOfAlarmEventFreebusyJournalTodo.model_rebuild()
UnionOfAlarmEventFreebusyTodo.model_rebuild()
UnionOfAlarmEventJournalTodo.model_rebuild()
UnionOfAlarmEventTodo.model_rebuild()
Alarm.model_rebuild()
UnionOfEventFreebusy.model_rebuild()
UnionOfEventFreebusyJournalTodo.model_rebuild()
UnionOfEventJournalTimezoneTodo.model_rebuild()
UnionOfEventJournalTodo.model_rebuild()
UnionOfEventTodo.model_rebuild()
UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo.model_rebuild()
UnionOfTimezoneObservanceEventFreebusyTimezoneTodo.model_rebuild()
Freebusy.model_rebuild()
UnionOfTimezoneObservanceEventJournalTimezoneTodo.model_rebuild()
Event.model_rebuild()
Journal.model_rebuild()
Timezone.model_rebuild()
TimezoneObservance.model_rebuild()
Todo.model_rebuild()
Weekday.model_rebuild()
