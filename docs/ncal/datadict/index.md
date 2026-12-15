
# NCAL


**metamodel version:** 1.12.0

**version:** 0.1.0


The NCAL vocabulary, adapted from its upstream source.


## Diagram Legend


An ERD line runs from the class that owns a slot to the class that is the range of the slot. The label is the slot name. The owner end is always exactly one. The shape at the range end shows the cardinality of the slot.

| Cardinality | Shape at the range end | Meaning | Slot |
| --- | --- | --- | --- |
| 1..1 | ![two bars](images/erd_legend_exactly_one.svg#only-light)![two bars](images/erd_legend_exactly_one_dark.svg#only-dark) | Exactly one | Required |
| 0..1 | ![circle and bar](images/erd_legend_zero_or_one.svg#only-light)![circle and bar](images/erd_legend_zero_or_one_dark.svg#only-dark) | Zero or one | Optional |
| 1..\* | ![crow's foot and bar](images/erd_legend_one_or_more.svg#only-light)![crow's foot and bar](images/erd_legend_one_or_more_dark.svg#only-dark) | One or more | Required, multivalued |
| 0..\* | ![crow's foot and circle](images/erd_legend_zero_or_more.svg#only-light)![crow's foot and circle](images/erd_legend_zero_or_more_dark.svg#only-dark) | Zero or more | Optional, multivalued |


A many-to-many link appears as two one-to-many lines that meet at an association class. In the class diagram, a solid line with a hollow triangle joins a parent class to a class that inherits from it (`is_a`). A dashed arrow joins a class to a mixin that it uses. In the diagram of a class section, the class itself has a yellow fill.

![class_diagram_legend](images/class_diagram_legend.svg#only-light)![class_diagram_legend_dark](images/class_diagram_legend_dark.svg#only-dark)

## Class Diagram

![class_diagram](images/class_diagram.svg#only-light)![class_diagram_dark](images/class_diagram_dark.svg#only-dark)

## ERD Diagram

![erd_diagram](images/erd_diagram.svg#only-light)![erd_diagram_dark](images/erd_diagram_dark.svg#only-dark)

## Sources

| Section | Schema | Classes | Enums |
| --- | --- | --- | --- |
| [Semantic Desktop base](#semantic-desktop-base) | `https://w3id.org/semanticdesktop/base` | 1 | 0 |
| [NCAL vocabulary](#ncal-vocabulary) | `https://w3id.org/semanticdesktop/ncal` | 51 | 16 |

## Semantic Desktop base

Schema `https://w3id.org/semanticdesktop/base`

The root of the class hierarchy that every vocabulary module imports.

| Name | Kind | Description |
| --- | --- | --- |
| [Resource](#resource) | Class | Anything that has an identifier; the root of every module. |

### Resource

Anything that has an identifier; the root of every module.

URI: [rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource)

![class_resource_erd](images/class_resource_erd.svg#only-light)![class_resource_erd_dark](images/class_resource_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Children

 * [AccessClassification](#accessclassification) - Access classification of a calendar component. Introduced to express 
 * [AlarmAction](#alarmaction) - Action to be performed on alarm. This class has been introduced to express the limited set of values of the ncal:action property. Please refer to the documentation of ncal:action for details.
 * [Attachment](#attachment) - An object attached to a calendar entity. This class has been introduced to serve as a structured value of the ncal:attach property. See the documentation of ncal:attach for details.
 * [AttachmentEncoding](#attachmentencoding) - Attachment encoding. This class has been introduced to express the limited vocabulary of values for the ncal:encoding property. See the documentation of ncal:encoding for details.
 * [AttendeeOrOrganizer](#attendeeororganizer) - A common superclass for ncal:Attendee and ncal:Organizer.
 * [AttendeeRole](#attendeerole) - A role the attendee is going to play during an event. This class has been introduced to express the limited vocabulary for the values of ncal:role property. Please refer to the documentation of ncal:role for details.
 * [BydayRulePart](#bydayrulepart) - Expresses the compound value of a byday part of a recurrence rule. It stores the weekday and the integer modifier. Inspired by RFC 2445 sec. 4.3.10
 * [Calendar](#calendar) - A calendar. Inspirations for this class can be traced to the VCALENDAR component defined in RFC 2445 sec. 4.4, but it may just as well be used to represent any kind of Calendar.
 * [CalendarDataObject](#calendardataobject) - A DataObject found in a calendar. It is usually interpreted as one of the calendar entity types (e.g. Event, Journal, Todo etc.)
 * [CalendarScale](#calendarscale) - A calendar scale. This class has been introduced to provide the limited vocabulary for the ncal:calscale property.
 * [CalendarUserType](#calendarusertype) - A calendar user type. This class has been introduced to express the limited vocabulary for the ncal:cutype property. See documentation of ncal:cutype for details.
 * [EventStatus](#eventstatus) - A status of an event. This class has been introduced to express
 * [FreebusyType](#freebusytype) - Type of a Freebusy indication. This class has been introduced to serve as a limited set of values for the ncal:fbtype property. See the documentation of ncal:fbtype for details.
 * [JournalStatus](#journalstatus) - A status of a journal entry. This class has been introduced to express
 * [NcalTimeEntity](#ncaltimeentity) - A time entity. Conceived as a common superclass for NcalDateTime and NcalPeriod. According to RFC 2445 both DateTime and Period can be interpreted in different timezones. The first case is explored in many properties. The second case is theoretically possible in ncal:rdate property. Therefore the timezone properties have been defined at this level.
 * [ParticipationStatus](#participationstatus) - Participation Status. This class has been introduced to express the limited vocabulary of values for the ncal:partstat property. See the documentation of ncal:partstat for details.
 * [RecurrenceFrequency](#recurrencefrequency) - Frequency of a recurrence rule. This class has been introduced to express a limited set of allowed values for the ncal:freq property. See the documentation of ncal:freq for details.
 * [RecurrenceIdentifier](#recurrenceidentifier) - Recurrence Identifier. Introduced to provide a structure for the value of ncal:recurrenceId property. See the documentation of ncal:recurrenceId for details.
 * [RecurrenceIdentifierRange](#recurrenceidentifierrange) - Recurrence Identifier Range. This class has been created to provide means to express the limited set of values for the ncal:range property. See documentation for ncal:range for details.
 * [RecurrenceRule](#recurrencerule) - The source gives no description.
 * [RequestStatus](#requeststatus) - Request Status. A class that was introduced to provide a structure for the value of ncal:requestStatus property. See documentation for ncal:requestStatus for details.
 * [TimeTransparency](#timetransparency) - Time transparency. Introduced to provide a way to express
 * [TodoStatus](#todostatus) - A status of a calendar entity. This class has been introduced to express
 * [Trigger](#trigger) - An alarm trigger. This class has been created to serve as the range of ncal:trigger property. See the documentation for ncal:trigger for more details.
 * [TriggerRelation](#triggerrelation) - The relation between the trigger and its parent calendar component. This class has been introduced to express the limited vocabulary for the ncal:related property. See the documentation for ncal:related for more details.
 * [UnionParentClass](#unionparentclass) - The source gives no description.
 * [Weekday](#weekday) - Day of the week. This class has been created to provide the limited vocabulary for ncal:byday property. See the documentation for ncal:byday for details.

#### Referenced by:

 *  **[Attachment](#attachment)** : attachmentUri  <sub>0..1</sub> 
 *  **[UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo](#unionoftimezoneobservanceeventfreebusyjournaltimezonetodo)** : commentAltRep  <sub>0..\*</sub> 
 *  **[UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo)** : contactAltRep  <sub>0..\*</sub> 
 *  **[Attendee](#attendee)** : delegatedFrom  <sub>0..\*</sub> 
 *  **[Attendee](#attendee)** : delegatedTo  <sub>0..\*</sub> 
 *  **[UnionOfAlarmEventJournalTodo](#unionofalarmeventjournaltodo)** : descriptionAltRep  <sub>0..\*</sub> 
 *  **[AttendeeOrOrganizer](#attendeeororganizer)** : dir  <sub>0..\*</sub> 
 *  **[UnionOfEventTodo](#unionofeventtodo)** : geo  <sub>0..1</sub> 
 *  **[AttendeeOrOrganizer](#attendeeororganizer)** : involvedContact  <sub>0..\*</sub> 
 *  **[UnionOfEventTodo](#unionofeventtodo)** : locationAltRep  <sub>0..\*</sub> 
 *  **[Attendee](#attendee)** : member  <sub>0..\*</sub> 
 *  **[UnionOfEventTodo](#unionofeventtodo)** : resourcesAltRep  <sub>0..\*</sub> 
 *  **[AttendeeOrOrganizer](#attendeeororganizer)** : sentBy  <sub>0..\*</sub> 
 *  **[UnionOfAlarmEventJournalTodo](#unionofalarmeventjournaltodo)** : summaryAltRep  <sub>0..\*</sub> 
 *  **[Timezone](#timezone)** : tzurl  <sub>0..\*</sub> 
 *  **[UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo)** : url  <sub>0..1</sub> 




## NCAL vocabulary

Schema `https://w3id.org/semanticdesktop/ncal`

The NCAL vocabulary, adapted from its upstream source.

| Name | Kind | Description |
| --- | --- | --- |
| [AccessClassification](#accessclassification) | Class | Access classification of a calendar component. Introduced to express the set of values for the ncal:class property. The user may use instances provided with this ontology or create his/her own with desired semantics. See the documentation of ncal:class for details. |
| [Alarm](#alarm) | Class | Provide a grouping of component properties that define an alarm. |
| [AlarmAction](#alarmaction) | Class | Action to be performed on alarm. This class has been introduced to express the limited set of values of the ncal:action property. Please refer to the documentation of ncal:action for details. |
| [Attachment](#attachment) | Class | An object attached to a calendar entity. This class has been introduced to serve as a structured value of the ncal:attach property. See the documentation of ncal:attach for details. |
| [AttachmentEncoding](#attachmentencoding) | Class | Attachment encoding. This class has been introduced to express the limited vocabulary of values for the ncal:encoding property. See the documentation of ncal:encoding for details. |
| [Attendee](#attendee) | Class | An attendee of an event. This class has been introduced to serve as the range for ncal:attendee property. See documentation of ncal:attendee for details. |
| [AttendeeOrOrganizer](#attendeeororganizer) | Class | A common superclass for ncal:Attendee and ncal:Organizer. |
| [AttendeeRole](#attendeerole) | Class | A role the attendee is going to play during an event. This class has been introduced to express the limited vocabulary for the values of ncal:role property. Please refer to the documentation of ncal:role for details. |
| [BydayRulePart](#bydayrulepart) | Class | Expresses the compound value of a byday part of a recurrence rule. It stores the weekday and the integer modifier. Inspired by RFC 2445 sec. 4.3.10 |
| [Calendar](#calendar) | Class | A calendar. Inspirations for this class can be traced to the VCALENDAR component defined in RFC 2445 sec. 4.4, but it may just as well be used to represent any kind of Calendar. |
| [CalendarDataObject](#calendardataobject) | Class | A DataObject found in a calendar. It is usually interpreted as one of the calendar entity types (e.g. Event, Journal, Todo etc.) |
| [CalendarScale](#calendarscale) | Class | A calendar scale. This class has been introduced to provide the limited vocabulary for the ncal:calscale property. |
| [CalendarUserType](#calendarusertype) | Class | A calendar user type. This class has been introduced to express the limited vocabulary for the ncal:cutype property. See documentation of ncal:cutype for details. |
| [Event](#event) | Class | Provide a grouping of component properties that describe an event. |
| [EventStatus](#eventstatus) | Class | A status of an event. This class has been introduced to express the limited set of values for the ncal:status property. The user may use the instances provided with this ontology or create his/her own. See the documentation for ncal:eventStatus for details. |
| [Freebusy](#freebusy) | Class | Provide a grouping of component properties that describe either a request for free/busy time, describe a response to a request for free/busy time or describe a published set of busy time. |
| [FreebusyPeriod](#freebusyperiod) | Class | An aggregate of a period and a freebusy type. This class has been introduced to serve as a range of the ncal:freebusy property. See documentation for ncal:freebusy for details. Note that the specification of freebusy property states that the period is to be expressed using UTC time, so the timezone properties should NOT be used for instances of this class. |
| [FreebusyType](#freebusytype) | Class | Type of a Freebusy indication. This class has been introduced to serve as a limited set of values for the ncal:fbtype property. See the documentation of ncal:fbtype for details. |
| [Journal](#journal) | Class | Provide a grouping of component properties that describe a journal entry. |
| [JournalStatus](#journalstatus) | Class | A status of a journal entry. This class has been introduced to express the limited set of values for the ncal:status property. The user may use the instances provided with this ontology or create his/her own. See the documentation for ncal:journalStatus for details. |
| [NcalDateTime](#ncaldatetime) | Class | The source gives no description. |
| [NcalPeriod](#ncalperiod) | Class | A period of time. Inspired by the PERIOD datatype specified in RFC 2445 sec. 4.3.9 |
| [NcalTimeEntity](#ncaltimeentity) | Class | A time entity. Conceived as a common superclass for NcalDateTime and NcalPeriod. According to RFC 2445 both DateTime and Period can be interpreted in different timezones. The first case is explored in many properties. The second case is theoretically possible in ncal:rdate property. Therefore the timezone properties have been defined at this level. |
| [Organizer](#organizer) | Class | An organizer of an event. This class has been introduced to serve as a range of ncal:organizer property. See documentation of ncal:organizer for details. |
| [ParticipationStatus](#participationstatus) | Class | Participation Status. This class has been introduced to express the limited vocabulary of values for the ncal:partstat property. See the documentation of ncal:partstat for details. |
| [RecurrenceFrequency](#recurrencefrequency) | Class | Frequency of a recurrence rule. This class has been introduced to express a limited set of allowed values for the ncal:freq property. See the documentation of ncal:freq for details. |
| [RecurrenceIdentifier](#recurrenceidentifier) | Class | Recurrence Identifier. Introduced to provide a structure for the value of ncal:recurrenceId property. See the documentation of ncal:recurrenceId for details. |
| [RecurrenceIdentifierRange](#recurrenceidentifierrange) | Class | Recurrence Identifier Range. This class has been created to provide means to express the limited set of values for the ncal:range property. See documentation for ncal:range for details. |
| [RecurrenceRule](#recurrencerule) | Class | The source gives no description. |
| [RequestStatus](#requeststatus) | Class | Request Status. A class that was introduced to provide a structure for the value of ncal:requestStatus property. See documentation for ncal:requestStatus for details. |
| [TimeTransparency](#timetransparency) | Class | Time transparency. Introduced to provide a way to express the limited vocabulary for the values of ncal:transp property. See documentation of ncal:transp for details. |
| [Timezone](#timezone) | Class | Provide a grouping of component properties that defines a time zone. |
| [TimezoneObservance](#timezoneobservance) | Class | The source gives no description. |
| [Todo](#todo) | Class | Provide a grouping of calendar properties that describe a to-do. |
| [TodoStatus](#todostatus) | Class | A status of a calendar entity. This class has been introduced to express the limited set of values for the ncal:status property. The user may use the instances provided with this ontology or create his/her own. See the documentation for ncal:todoStatus for details. |
| [Trigger](#trigger) | Class | An alarm trigger. This class has been created to serve as the range of ncal:trigger property. See the documentation for ncal:trigger for more details. |
| [TriggerRelation](#triggerrelation) | Class | The relation between the trigger and its parent calendar component. This class has been introduced to express the limited vocabulary for the ncal:related property. See the documentation for ncal:related for more details. |
| [UnionOfAlarmEventFreebusyJournalTodo](#unionofalarmeventfreebusyjournaltodo) | Class | The source gives no description. |
| [UnionOfAlarmEventFreebusyTodo](#unionofalarmeventfreebusytodo) | Class | The source gives no description. |
| [UnionOfAlarmEventJournalTodo](#unionofalarmeventjournaltodo) | Class | The source gives no description. |
| [UnionOfAlarmEventTodo](#unionofalarmeventtodo) | Class | The source gives no description. |
| [UnionOfEventFreebusy](#unionofeventfreebusy) | Class | The source gives no description. |
| [UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo) | Class | The source gives no description. |
| [UnionOfEventJournalTimezoneTodo](#unionofeventjournaltimezonetodo) | Class | The source gives no description. |
| [UnionOfEventJournalTodo](#unionofeventjournaltodo) | Class | The source gives no description. |
| [UnionOfEventTodo](#unionofeventtodo) | Class | The source gives no description. |
| [UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo](#unionoftimezoneobservanceeventfreebusyjournaltimezonetodo) | Class | The source gives no description. |
| [UnionOfTimezoneObservanceEventFreebusyTimezoneTodo](#unionoftimezoneobservanceeventfreebusytimezonetodo) | Class | The source gives no description. |
| [UnionOfTimezoneObservanceEventJournalTimezoneTodo](#unionoftimezoneobservanceeventjournaltimezonetodo) | Class | The source gives no description. |
| [UnionParentClass](#unionparentclass) | Class | The source gives no description. |
| [Weekday](#weekday) | Class | Day of the week. This class has been created to provide the limited vocabulary for ncal:byday property. See the documentation for ncal:byday for details. |
| [AccessClassificationEnum](#accessclassificationenum) | Enum | Individuals of the class AccessClassification. |
| [AlarmActionEnum](#alarmactionenum) | Enum | Individuals of the class AlarmAction. |
| [AttachmentEncodingEnum](#attachmentencodingenum) | Enum | Individuals of the class AttachmentEncoding. |
| [AttendeeRoleEnum](#attendeeroleenum) | Enum | Individuals of the class AttendeeRole. |
| [CalendarScaleEnum](#calendarscaleenum) | Enum | Individuals of the class CalendarScale. |
| [CalendarUserTypeEnum](#calendarusertypeenum) | Enum | Individuals of the class CalendarUserType. |
| [EventStatusEnum](#eventstatusenum) | Enum | Individuals of the class EventStatus. |
| [FreebusyTypeEnum](#freebusytypeenum) | Enum | Individuals of the class FreebusyType. |
| [JournalStatusEnum](#journalstatusenum) | Enum | Individuals of the class JournalStatus. |
| [ParticipationStatusEnum](#participationstatusenum) | Enum | Individuals of the class ParticipationStatus. |
| [RecurrenceFrequencyEnum](#recurrencefrequencyenum) | Enum | Individuals of the class RecurrenceFrequency. |
| [RecurrenceIdentifierRangeEnum](#recurrenceidentifierrangeenum) | Enum | Individuals of the class RecurrenceIdentifierRange. |
| [TimeTransparencyEnum](#timetransparencyenum) | Enum | Individuals of the class TimeTransparency. |
| [TodoStatusEnum](#todostatusenum) | Enum | Individuals of the class TodoStatus. |
| [TriggerRelationEnum](#triggerrelationenum) | Enum | Individuals of the class TriggerRelation. |
| [WeekdayEnum](#weekdayenum) | Enum | Individuals of the class Weekday. |
![section_ncal_vocabulary_erd](images/section_ncal_vocabulary_erd.svg#only-light)![section_ncal_vocabulary_erd_dark](images/section_ncal_vocabulary_erd_dark.svg#only-dark)

### AccessClassification

Access classification of a calendar component. Introduced to express 
the set of values for the ncal:class property. The user may use instances
provided with this ontology or create his/her own with desired semantics.
See the documentation of ncal:class for details.

URI: [ncal:AccessClassification](https://w3id.org/semanticdesktop/ncal#AccessClassification)

Exact mappings: [legacy_ncal:AccessClassification](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#AccessClassification)

![class_accessclassification_erd](images/class_accessclassification_erd.svg#only-light)![class_accessclassification_erd_dark](images/class_accessclassification_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[UnionOfEventJournalTodo](#unionofeventjournaltodo)** : class  <sub>0..1</sub> 




### Alarm

Provide a grouping of component properties that define an alarm.

URI: [ncal:Alarm](https://w3id.org/semanticdesktop/ncal#Alarm)

Exact mappings: [legacy_ncal:Alarm](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#Alarm)

Broad mappings: [https://w3id.org/semanticdesktop/nie#InformationElement](https://w3id.org/semanticdesktop/nie#InformationElement)

![class_alarm_erd](images/class_alarm_erd.svg#only-light)![class_alarm_erd_dark](images/class_alarm_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[action](#slot-action)** | <sub>0..\*</sub> | [AlarmAction](#alarmaction) | This property defines the action to be invoked when an alarm is triggered. Inspired by RFC 2445 sec 4.8.6.1. Originally this property had a limited set of values. They are expressed as instances of the AlarmAction class. |
| **[repeat](#slot-repeat)** | <sub>0..1</sub> | integer | This property defines the number of time the alarm should be repeated, after the initial trigger. Inspired by RFC 2445 sec. 4.8.6.2 |
| **Inherited from:&nbsp;[UnionOfAlarmEventFreebusyTodo](#unionofalarmeventfreebusytodo)** |  |  |  |
| **[duration](#slot-duration)** | <sub>0..1</sub> | xsdDuration | The property specifies a positive duration of time. Inspired by RFC 2445 sec. 4.8.2.5 |
| **Inherited from:&nbsp;[UnionOfAlarmEventJournalTodo](#unionofalarmeventjournaltodo)** |  |  |  |
| **[description](#slot-description)** | <sub>0..\*</sub> | string | A more complete description of the calendar component, than that provided by the ncal:summary property.Inspired by RFC 2445 sec. 4.8.1.5 with following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the descriptionAltRep property. |
| **[attach](#slot-attach)** | <sub>0..\*</sub> | [Attachment](#attachment) | The property provides the capability to associate a document object with a calendar component. Defined in the RFC 2445 sec. 4.8.1.1 |
| **[descriptionAltRep](#slot-descriptionaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the calendar entity description. Introduced to cover the ALTREP parameter of the DESCRIPTION property. See documentation of ncal:description for details. |
| **[summary](#slot-summary)** | <sub>0..\*</sub> | string | Defines a short summary or subject for the calendar component. Inspired by RFC 2445 sec 4.8.1.12 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the summaryAltRep property. |
| **[summaryAltRep](#slot-summaryaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the comment. Introduced to cover the ALTREP parameter of the SUMMARY property. See documentation of ncal:summary for details. |
| **Inherited from:&nbsp;[UnionOfAlarmEventTodo](#unionofalarmeventtodo)** |  |  |  |
| **[trigger](#slot-trigger)** | <sub>0..\*</sub> | [Trigger](#trigger) | This property specifies when an alarm will trigger. Inspired by RFC 2445 sec. 4.8.6.3 Originally the value of this property could accept two types : duration and date-time. To express this fact a Trigger class has been introduced. It also has a related property to account for the RELATED parameter. |
| **Inherited from:&nbsp;[UnionOfAlarmEventFreebusyJournalTodo](#unionofalarmeventfreebusyjournaltodo)** |  |  |  |
| **[attendee](#slot-attendee)** | <sub>0..\*</sub> | [Attendee](#attendee) | The property defines an "Attendee" within a calendar component. Inspired by RFC 2445 sec. 4.8.4.1. Originally this property accepted many parameters. The Attendee class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. The RFC stated that whenever this property is attached to a Valarm instance, the Attendee cannot have any parameters apart from involvedContact. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [UnionOfAlarmEventFreebusyJournalTodo](#unionofalarmeventfreebusyjournaltodo) ([ncal:UnionOfAlarmEventFreebusyJournalTodo](https://w3id.org/semanticdesktop/ncal#UnionOfAlarmEventFreebusyJournalTodo))
     * [UnionParentClass](#unionparentclass) - The source gives no description. ([ncal:UnionParentClass](https://w3id.org/semanticdesktop/ncal#UnionParentClass))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Uses

 *  mixin: [UnionOfAlarmEventFreebusyTodo](#unionofalarmeventfreebusytodo)
 *  mixin: [UnionOfAlarmEventJournalTodo](#unionofalarmeventjournaltodo)
 *  mixin: [UnionOfAlarmEventTodo](#unionofalarmeventtodo)




### AlarmAction

Action to be performed on alarm. This class has been introduced to express the limited set of values of the ncal:action property. Please refer to the documentation of ncal:action for details.

URI: [ncal:AlarmAction](https://w3id.org/semanticdesktop/ncal#AlarmAction)

Exact mappings: [legacy_ncal:AlarmAction](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#AlarmAction)

![class_alarmaction_erd](images/class_alarmaction_erd.svg#only-light)![class_alarmaction_erd_dark](images/class_alarmaction_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[Alarm](#alarm)** : action  <sub>0..\*</sub> 




### Attachment

An object attached to a calendar entity. This class has been introduced to serve as a structured value of the ncal:attach property. See the documentation of ncal:attach for details.

URI: [ncal:Attachment](https://w3id.org/semanticdesktop/ncal#Attachment)

Exact mappings: [legacy_ncal:Attachment](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#Attachment)

Broad mappings: [https://w3id.org/semanticdesktop/nfo#Attachment](https://w3id.org/semanticdesktop/nfo#Attachment)

![class_attachment_erd](images/class_attachment_erd.svg#only-light)![class_attachment_erd_dark](images/class_attachment_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[attachmentContent](#slot-attachmentcontent)** | <sub>0..\*</sub> | string | The uri of the attachment. Created to express the actual value of the ATTACH property defined in RFC 2445 sec. 4.8.1.1. This property expresses the BINARY datatype of that property. see ncal:attachmentUri for the URI datatype. |
| **[attachmentUri](#slot-attachmenturi)** | <sub>0..1</sub> | [Resource](#resource) | The uri of the attachment. Created to express the actual value of the ATTACH property defined in RFC 2445 sec. 4.8.1.1. This property expresses the default URI datatype of that property. see ncal:attachmentContents for the BINARY datatype. |
| **[encoding](#slot-encoding)** | <sub>0..1</sub> | [AttachmentEncoding](#attachmentencoding) | To specify an alternate inline encoding for the property value. Inspired by RFC 2445 sec. 4.2.7. Originally this property had a limited vocabulary. ('8BIT' and 'BASE64'). The terms of this vocabulary have been expressed as instances of the AttachmentEncoding class |
| **[fmttype](#slot-fmttype)** | <sub>0..1</sub> | string | To specify the content type of a referenced object. Inspired by RFC 2445 sec. 4.2.8. The value of this property should be an IANA-registered content type (e.g. application/binary) |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[UnionOfAlarmEventJournalTodo](#unionofalarmeventjournaltodo)** : attach  <sub>0..\*</sub> 




### AttachmentEncoding

Attachment encoding. This class has been introduced to express the limited vocabulary of values for the ncal:encoding property. See the documentation of ncal:encoding for details.

URI: [ncal:AttachmentEncoding](https://w3id.org/semanticdesktop/ncal#AttachmentEncoding)

Exact mappings: [legacy_ncal:AttachmentEncoding](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#AttachmentEncoding)

![class_attachmentencoding_erd](images/class_attachmentencoding_erd.svg#only-light)![class_attachmentencoding_erd_dark](images/class_attachmentencoding_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[Attachment](#attachment)** : encoding  <sub>0..1</sub> 




### Attendee

An attendee of an event. This class has been introduced to serve as the range for ncal:attendee property. See documentation of ncal:attendee for details.

URI: [ncal:Attendee](https://w3id.org/semanticdesktop/ncal#Attendee)

Exact mappings: [legacy_ncal:Attendee](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#Attendee)

![class_attendee_erd](images/class_attendee_erd.svg#only-light)![class_attendee_erd_dark](images/class_attendee_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[cutype](#slot-cutype)** | <sub>0..\*</sub> | [CalendarUserType](#calendarusertype) | To specify the type of calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.3. This parameter has a limited vocabulary. The terms that may serve as values for this property have been expressed as instances of CalendarUserType class. The user may use instances provided with this ontology or create his own. |
| **[delegatedFrom](#slot-delegatedfrom)** | <sub>0..\*</sub> | [Resource](#resource) | To specify the calendar users that have delegated their participation to the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.4. Originally the value type for this property was CAL-ADDRESS. This has been expressed as nco:Contact to promote integration between NCAL and NCO. |
| **[delegatedTo](#slot-delegatedto)** | <sub>0..\*</sub> | [Resource](#resource) | To specify the calendar users to whom the calendar user specified by the property has delegated participation. Inspired by RFC 2445 sec. 4.2.5. Originally the value type for this parameter was CAL-ADDRESS. This has been expressed as nco:Contact to promote integration between NCAL and NCO. |
| **[member](#slot-member)** | <sub>0..\*</sub> | [Resource](#resource) | To specify the group or list membership of the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.11. Originally this parameter had a value type of CAL-ADDRESS. This has been expressed as nco:Contact to promote integration between NCAL and NCO |
| **[partstat](#slot-partstat)** | <sub>0..\*</sub> | [ParticipationStatus](#participationstatus) | To specify the participation status for the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.12. Originally this parameter had three sets of allowed values. Which set applied to a particular case - depended on the type of calendar entity this parameter occured in. (event, todo, journal entry). This would be awkward to model in RDF so a single ParticipationStatus class has been introduced. Terms of the values vocabulary are expressed as instances of this class. Users are advised to pay attention which instances they use. |
| **[role](#slot-role)** | <sub>0..\*</sub> | [AttendeeRole](#attendeerole) | To specify the participation role for the calendar user specified by the property. Inspired by the RFC 2445 sec. 4.2.16. Originally this property had a limited vocabulary for values. The terms of that vocabulary have been expressed as instances of the AttendeeRole class. |
| **[rsvp](#slot-rsvp)** | <sub>0..1</sub> | boolean | To specify whether there is an expectation of a favor of a reply from the calendar user specified by the property value. Inspired by RFC 2445 sec. 4.2.17 |
| **Inherited from:&nbsp;[AttendeeOrOrganizer](#attendeeororganizer)** |  |  |  |
| **[dir](#slot-dir)** | <sub>0..\*</sub> | [Resource](#resource) | Specifies a reference to a directory entry associated with the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.6. Originally the data type of the value of this parameter was URI (Usually an LDAP URI). This has been expressed as rdfs:resource. |
| **[involvedContact](#slot-involvedcontact)** | <sub>0..\*</sub> | [Resource](#resource) | A contact of the Attendee or the organizer involved in an event or other calendar entity. This property has been introduced to express the actual value of the ATTENDEE and ORGANIZER properties. The contact will also represent the CN parameter of those properties. See documentation of ncal:attendee or ncal:organizer for more details. |
| **[sentBy](#slot-sentby)** | <sub>0..\*</sub> | [Resource](#resource) | To specify the calendar user that is acting on behalf of the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.18. The original data type of this property was a mailto: URI. This has been changed to nco:Contact to promote integration between NCO and NCAL. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [AttendeeOrOrganizer](#attendeeororganizer) - A common superclass for ncal:Attendee and ncal:Organizer. ([ncal:AttendeeOrOrganizer](https://w3id.org/semanticdesktop/ncal#AttendeeOrOrganizer))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[UnionOfAlarmEventFreebusyJournalTodo](#unionofalarmeventfreebusyjournaltodo)** : attendee  <sub>0..\*</sub> 




### AttendeeOrOrganizer

A common superclass for ncal:Attendee and ncal:Organizer.

URI: [ncal:AttendeeOrOrganizer](https://w3id.org/semanticdesktop/ncal#AttendeeOrOrganizer)

Exact mappings: [legacy_ncal:AttendeeOrOrganizer](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#AttendeeOrOrganizer)

![class_attendeeororganizer_erd](images/class_attendeeororganizer_erd.svg#only-light)![class_attendeeororganizer_erd_dark](images/class_attendeeororganizer_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[dir](#slot-dir)** | <sub>0..\*</sub> | [Resource](#resource) | Specifies a reference to a directory entry associated with the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.6. Originally the data type of the value of this parameter was URI (Usually an LDAP URI). This has been expressed as rdfs:resource. |
| **[involvedContact](#slot-involvedcontact)** | <sub>0..\*</sub> | [Resource](#resource) | A contact of the Attendee or the organizer involved in an event or other calendar entity. This property has been introduced to express the actual value of the ATTENDEE and ORGANIZER properties. The contact will also represent the CN parameter of those properties. See documentation of ncal:attendee or ncal:organizer for more details. |
| **[sentBy](#slot-sentby)** | <sub>0..\*</sub> | [Resource](#resource) | To specify the calendar user that is acting on behalf of the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.18. The original data type of this property was a mailto: URI. This has been changed to nco:Contact to promote integration between NCO and NCAL. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [Attendee](#attendee) - An attendee of an event. This class has been introduced to serve as the range for ncal:attendee property. See documentation of ncal:attendee for details.
 * [Organizer](#organizer) - An organizer of an event. This class has been introduced to serve as a range of ncal:organizer property. See documentation of ncal:organizer for details.




### AttendeeRole

A role the attendee is going to play during an event. This class has been introduced to express the limited vocabulary for the values of ncal:role property. Please refer to the documentation of ncal:role for details.

URI: [ncal:AttendeeRole](https://w3id.org/semanticdesktop/ncal#AttendeeRole)

Exact mappings: [legacy_ncal:AttendeeRole](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#AttendeeRole)

![class_attendeerole_erd](images/class_attendeerole_erd.svg#only-light)![class_attendeerole_erd_dark](images/class_attendeerole_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[Attendee](#attendee)** : role  <sub>0..\*</sub> 




### BydayRulePart

Expresses the compound value of a byday part of a recurrence rule. It stores the weekday and the integer modifier. Inspired by RFC 2445 sec. 4.3.10

URI: [ncal:BydayRulePart](https://w3id.org/semanticdesktop/ncal#BydayRulePart)

Exact mappings: [legacy_ncal:BydayRulePart](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#BydayRulePart)

![class_bydayrulepart_erd](images/class_bydayrulepart_erd.svg#only-light)![class_bydayrulepart_erd_dark](images/class_bydayrulepart_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[bydayModifier](#slot-bydaymodifier)** | <sub>0..1</sub> | integer | An integer modifier for the BYDAY rule part. Each BYDAY value can also be preceded by a positive (+n) or negative (-n) integer. If present, this indicates the nth occurrence of the specific day within the MONTHLY or YEARLY RRULE. For example, within a MONTHLY rule, +1MO (or simply 1MO) represents the first Monday within the month, whereas -1MO represents the last Monday of the month. If an integer modifier is not present, it means all days of this type within the specified frequency. For example, within a MONTHLY rule, MO represents all Mondays within the month. Inspired by RFC 2445 sec. 4.3.10 |
| **[bydayWeekday](#slot-bydayweekday)** | <sub>0..\*</sub> | [Weekday](#weekday) | Connects a BydayRulePath with a weekday. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[RecurrenceRule](#recurrencerule)** : byday  <sub>0..\*</sub> 




### Calendar

A calendar. Inspirations for this class can be traced to the VCALENDAR component defined in RFC 2445 sec. 4.4, but it may just as well be used to represent any kind of Calendar.

URI: [ncal:Calendar](https://w3id.org/semanticdesktop/ncal#Calendar)

Exact mappings: [legacy_ncal:Calendar](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#Calendar)

Broad mappings: [https://w3id.org/semanticdesktop/nie#InformationElement](https://w3id.org/semanticdesktop/nie#InformationElement)

![class_calendar_erd](images/class_calendar_erd.svg#only-light)![class_calendar_erd_dark](images/class_calendar_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[calscale](#slot-calscale)** | <sub>0..1</sub> | [CalendarScale](#calendarscale) | This property defines the calendar scale used for the calendar information specified in the iCalendar object. Defined in RFC 2445 sec. 4.7.1 |
| **[component](#slot-component)** | <sub>0..\*</sub> | [CalendarDataObject](#calendardataobject) | Links the Vcalendar instance with the calendar components. This property has no direct equivalent in the RFC specification. It has been introduced to express the containmnent relations. |
| **[method](#slot-method)** | <sub>0..1</sub> | string | This property defines the iCalendar object method associated with the calendar object. Defined in RFC 2445 sec. 4.7.2 |
| **[prodid](#slot-prodid)** | <sub>0..\*</sub> | string | This property specifies the identifier for the product that created the iCalendar object. Defined in RFC 2445 sec. 4.7.2 |
| **[version](#slot-version)** | <sub>0..\*</sub> | string | This property specifies the identifier corresponding to the highest version number or the minimum and maximum range of the iCalendar specification that is required in order to interpret the iCalendar object. Defined in RFC 2445 sec. 4.7.4 |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### CalendarDataObject

A DataObject found in a calendar. It is usually interpreted as one of the calendar entity types (e.g. Event, Journal, Todo etc.)

URI: [ncal:CalendarDataObject](https://w3id.org/semanticdesktop/ncal#CalendarDataObject)

Exact mappings: [legacy_ncal:CalendarDataObject](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#CalendarDataObject)

Broad mappings: [https://w3id.org/semanticdesktop/nie#DataObject](https://w3id.org/semanticdesktop/nie#DataObject)

![class_calendardataobject_erd](images/class_calendardataobject_erd.svg#only-light)![class_calendardataobject_erd_dark](images/class_calendardataobject_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[Calendar](#calendar)** : component  <sub>0..\*</sub> 
 *  **[UnionOfEventTodo](#unionofeventtodo)** : hasAlarm  <sub>0..\*</sub> 




### CalendarScale

A calendar scale. This class has been introduced to provide the limited vocabulary for the ncal:calscale property.

URI: [ncal:CalendarScale](https://w3id.org/semanticdesktop/ncal#CalendarScale)

Exact mappings: [legacy_ncal:CalendarScale](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#CalendarScale)

![class_calendarscale_erd](images/class_calendarscale_erd.svg#only-light)![class_calendarscale_erd_dark](images/class_calendarscale_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[Calendar](#calendar)** : calscale  <sub>0..1</sub> 




### CalendarUserType

A calendar user type. This class has been introduced to express the limited vocabulary for the ncal:cutype property. See documentation of ncal:cutype for details.

URI: [ncal:CalendarUserType](https://w3id.org/semanticdesktop/ncal#CalendarUserType)

Exact mappings: [legacy_ncal:CalendarUserType](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#CalendarUserType)

![class_calendarusertype_erd](images/class_calendarusertype_erd.svg#only-light)![class_calendarusertype_erd_dark](images/class_calendarusertype_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[Attendee](#attendee)** : cutype  <sub>0..\*</sub> 




### Event

Provide a grouping of component properties that describe an event.

URI: [ncal:Event](https://w3id.org/semanticdesktop/ncal#Event)

Exact mappings: [legacy_ncal:Event](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#Event)

Broad mappings: [https://w3id.org/semanticdesktop/nie#InformationElement](https://w3id.org/semanticdesktop/nie#InformationElement)

![class_event_erd](images/class_event_erd.svg#only-light)![class_event_erd_dark](images/class_event_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[eventStatus](#slot-eventstatus)** | <sub>0..1</sub> | [EventStatus](#eventstatus) | Defines the overall status or confirmation for an Event. Based on the STATUS property defined in RFC 2445 sec. 4.8.1.11. |
| **[transp](#slot-transp)** | <sub>0..1</sub> | [TimeTransparency](#timetransparency) | Defines whether an event is transparent or not to busy time searches. Inspired by RFC 2445 sec.4.8.2.7. Values for this property can be chosen from a limited vocabulary. To express this a TimeTransparency class has been introduced. |
| **Inherited from:&nbsp;[UnionOfAlarmEventFreebusyTodo](#unionofalarmeventfreebusytodo)** |  |  |  |
| **[duration](#slot-duration)** | <sub>0..1</sub> | xsdDuration | The property specifies a positive duration of time. Inspired by RFC 2445 sec. 4.8.2.5 |
| **Inherited from:&nbsp;[UnionOfAlarmEventJournalTodo](#unionofalarmeventjournaltodo)** |  |  |  |
| **[description](#slot-description)** | <sub>0..\*</sub> | string | A more complete description of the calendar component, than that provided by the ncal:summary property.Inspired by RFC 2445 sec. 4.8.1.5 with following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the descriptionAltRep property. |
| **[attach](#slot-attach)** | <sub>0..\*</sub> | [Attachment](#attachment) | The property provides the capability to associate a document object with a calendar component. Defined in the RFC 2445 sec. 4.8.1.1 |
| **[descriptionAltRep](#slot-descriptionaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the calendar entity description. Introduced to cover the ALTREP parameter of the DESCRIPTION property. See documentation of ncal:description for details. |
| **[summary](#slot-summary)** | <sub>0..\*</sub> | string | Defines a short summary or subject for the calendar component. Inspired by RFC 2445 sec 4.8.1.12 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the summaryAltRep property. |
| **[summaryAltRep](#slot-summaryaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the comment. Introduced to cover the ALTREP parameter of the SUMMARY property. See documentation of ncal:summary for details. |
| **Inherited from:&nbsp;[UnionOfAlarmEventTodo](#unionofalarmeventtodo)** |  |  |  |
| **[trigger](#slot-trigger)** | <sub>0..\*</sub> | [Trigger](#trigger) | This property specifies when an alarm will trigger. Inspired by RFC 2445 sec. 4.8.6.3 Originally the value of this property could accept two types : duration and date-time. To express this fact a Trigger class has been introduced. It also has a related property to account for the RELATED parameter. |
| **Inherited from:&nbsp;[UnionOfEventFreebusy](#unionofeventfreebusy)** |  |  |  |
| **[dtend](#slot-dtend)** | <sub>0..1</sub> | [NcalDateTime](#ncaldatetime) | This property specifies the date and time that a calendar component ends. Inspired by RFC 2445 sec. 4.8.2.2 |
| **Inherited from:&nbsp;[UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo)** |  |  |  |
| **[contact](#slot-contact)** | <sub>0..\*</sub> | string | The property is used to represent contact information or alternately a reference to contact information associated with the calendar component. Inspired by RFC 2445 sec. 4.8.4.2 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the contactAltRep property.RFC doesn't define any format for the string. |
| **[contactAltRep](#slot-contactaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the contact property. Introduced to cover the ALTREP parameter of the CONTACT property. See documentation of ncal:contact for details. |
| **[dtstamp](#slot-dtstamp)** | <sub>0..1</sub> | datetime | The property indicates the date/time that the instance of the iCalendar object was created. Inspired by RFC 2445 sec. 4.8.7.1. Note that the RFC allows ONLY UTC values for this property. |
| **[organizer](#slot-organizer)** | <sub>0..\*</sub> | [Organizer](#organizer) | The property defines the organizer for a calendar component. Inspired by RFC 2445 sec. 4.8.4.3. Originally this property accepted many parameters. The Organizer class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. |
| **[requestStatus](#slot-requeststatus)** | <sub>0..1</sub> | [RequestStatus](#requeststatus) | This property defines the status code returned for a scheduling request. Inspired by RFC 2445 sec. 4.8.8.2. Original value of this property was a four-element structure. The RequestStatus class has been introduced to express it. In RFC 2445 this property could have the LANGUAGE parameter. This has been discarded in this ontology. Use xml:lang literals to express it if necessary. |
| **[uid](#slot-uid)** | <sub>0..1</sub> | string | This property defines the persistent, globally unique identifier for the calendar component. Inspired by the RFC 2445 sec 4.8.4.7 |
| **[url](#slot-url)** | <sub>0..1</sub> | [Resource](#resource) | This property defines a Uniform Resource Locator (URL) associated with the iCalendar object. Inspired by the RFC 2445 sec. 4.8.4.6. Original range had been specified as URI. |
| **Inherited from:&nbsp;[UnionOfEventJournalTimezoneTodo](#unionofeventjournaltimezonetodo)** |  |  |  |
| **[exdate](#slot-exdate)** | <sub>0..\*</sub> | [NcalDateTime](#ncaldatetime) | This property defines the list of date/time exceptions for a recurring calendar component. Inspired by RFC 2445 sec. 4.8.5.1 |
| **[lastModified](#slot-lastmodified)** | <sub>0..1</sub> | datetime | The property specifies the date and time that the information associated with the calendar component was last revised in the calendar store. Note: This is analogous to the modification date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.3. Note that the RFC allows ONLY UTC time values for this property. |
| **[recurrenceId](#slot-recurrenceid)** | <sub>0..1</sub> | [RecurrenceIdentifier](#recurrenceidentifier) | This property is used in conjunction with the "UID" and "SEQUENCE" property to identify a specific instance of a recurring "VEVENT", "VTODO" or "VJOURNAL" calendar component. The property value is the effective value of the "DTSTART" property of the recurrence instance. Inspired by the RFC 2445 sec. 4.8.4.4 |
| **Inherited from:&nbsp;[UnionOfEventJournalTodo](#unionofeventjournaltodo)** |  |  |  |
| **[categories](#slot-categories)** | <sub>0..\*</sub> | string | Categories for a calendar component. Inspired by RFC 2445 sec 4.8.1.2 with the following reservations: The LANGUAGE parameter has been discarded. Please use xml:lang literals to express multiple languages. This property can specify multiple comma-separated categories. The order of categories doesn't matter. Please use a separate triple for each category. |
| **[class](#slot-class)** | <sub>0..1</sub> | [AccessClassification](#accessclassification) | Defines the access classification for a calendar component. Inspired by RFC 2445 sec. 4.8.1.3 with the following reservations: this property has limited vocabulary. Possible values are: PUBLIC, PRIVATE and CONFIDENTIAL. The default is PUBLIC. Those values are expressed as instances of the AccessClassification class. The user may create his/her own if necessary. |
| **[created](#slot-created)** | <sub>0..1</sub> | datetime | This property specifies the date and time that the calendar information was created by the calendar user agent in the calendar store. Note: This is analogous to the creation date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.1. Note that this property is a subproperty of nie:created. The domain of nie:created is nie:DataObject. It is not a superclass of UnionOf_Vevent_Vjournal_Vtodo, but since that union is conceived as an 'abstract' class, and in real-life all resources referenced by this property will also be DataObjects, than this shouldn't cause too much of a problem. Note that RFC allows ONLY UTC time values for this property. |
| **[exrule](#slot-exrule)** | <sub>0..\*</sub> | [RecurrenceRule](#recurrencerule) | This property defines a rule or repeating pattern for an exception to a recurrence set. Inspired by RFC 2445 sec. 4.8.5.2. |
| **[ncalRelation](#slot-ncalrelation)** | <sub>0..\*</sub> | string | A common superproperty for all types of ncal relations. It is not to be used directly. |
| **[relatedToChild](#slot-relatedtochild)** | <sub>0..\*</sub> | string | The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with RELTYPE=CHILD parameter. |
| **[relatedToParent](#slot-relatedtoparent)** | <sub>0..\*</sub> | string | The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided that it is more natural to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with no RELTYPE parameter (the default value is PARENT), or with explicit RELTYPE=PARENT parameter. |
| **[relatedToSibling](#slot-relatedtosibling)** | <sub>0..\*</sub> | string | The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided that it is more natural to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with RELTYPE=SIBLING parameter. |
| **[sequence](#slot-sequence)** | <sub>0..1</sub> | integer | This property defines the revision sequence number of the calendar component within a sequence of revisions. Inspired by RFC 2445 sec. 4.8.7.4 |
| **Inherited from:&nbsp;[UnionOfEventTodo](#unionofeventtodo)** |  |  |  |
| **[geo](#slot-geo)** | <sub>0..1</sub> | [Resource](#resource) | This property specifies information related to the global position for the activity specified by a calendar component. Inspired by RFC 2445 sec. 4.8.1.6 |
| **[hasAlarm](#slot-hasalarm)** | <sub>0..\*</sub> | [CalendarDataObject](#calendardataobject) | Links an event or a todo with a DataObject that can be interpreted as an alarm. This property has no direct equivalent in the RFC 2445. It has been provided to express this relation. |
| **[location](#slot-location)** | <sub>0..1</sub> | string | Defines the intended venue for the activity defined by a calendar component. Inspired by RFC 2445 sec 4.8.1.7 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the locationAltRep property. |
| **[locationAltRep](#slot-locationaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the event or todo location. Introduced to cover the ALTREP parameter of the LOCATION property. See documentation of ncal:location for details. |
| **[priority](#slot-priority)** | <sub>0..1</sub> | integer | The property defines the relative priority for a calendar component. Inspired by RFC 2445 sec. 4.8.1.9 |
| **[resources](#slot-resources)** | <sub>0..\*</sub> | string | Defines the equipment or resources anticipated for an activity specified by a calendar entity. Inspired by RFC 2445 sec. 4.8.1.10 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the resourcesAltRep property. This property specifies multiple resources. The order is not important. it is recommended to introduce a separate triple for each resource. |
| **[resourcesAltRep](#slot-resourcesaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the resources needed for an event or todo. Introduced to cover the ALTREP parameter of the resources property. See documentation for ncal:resources for details. |
| **Inherited from:&nbsp;[UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo](#unionoftimezoneobservanceeventfreebusyjournaltimezonetodo)** |  |  |  |
| **[comment](#slot-comment)** | <sub>0..\*</sub> | string | Non-processing information intended to provide a comment to the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the commentAltRep property. |
| **[commentAltRep](#slot-commentaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the comment. Introduced to cover the ALTREP parameter of the COMMENT property. See documentation of ncal:comment for details. |
| **Inherited from:&nbsp;[UnionOfTimezoneObservanceEventFreebusyTimezoneTodo](#unionoftimezoneobservanceeventfreebusytimezonetodo)** |  |  |  |
| **[dtstart](#slot-dtstart)** | <sub>0..1</sub> | [NcalDateTime](#ncaldatetime) | This property specifies when the calendar component begins. Inspired by RFC 2445 sec. 4.8.2.4 |
| **Inherited from:&nbsp;[UnionOfTimezoneObservanceEventJournalTimezoneTodo](#unionoftimezoneobservanceeventjournaltimezonetodo)** |  |  |  |
| **[rdate](#slot-rdate)** | <sub>0..\*</sub> | [NcalTimeEntity](#ncaltimeentity) | This property defines the list of date/times for a recurrence set. Inspired by RFC 2445 sec. 4.8.5.3. Note that RFC allows both DATE, DATE-TIME and PERIOD values for this property. That's why the range has been set to NcalTimeEntity. |
| **[rrule](#slot-rrule)** | <sub>0..\*</sub> | [RecurrenceRule](#recurrencerule) | This property defines a rule or repeating pattern for recurring events, to-dos, or time zone definitions. sec. 4.8.5.4 |
| **Inherited from:&nbsp;[UnionOfAlarmEventFreebusyJournalTodo](#unionofalarmeventfreebusyjournaltodo)** |  |  |  |
| **[attendee](#slot-attendee)** | <sub>0..\*</sub> | [Attendee](#attendee) | The property defines an "Attendee" within a calendar component. Inspired by RFC 2445 sec. 4.8.4.1. Originally this property accepted many parameters. The Attendee class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. The RFC stated that whenever this property is attached to a Valarm instance, the Attendee cannot have any parameters apart from involvedContact. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [UnionOfAlarmEventFreebusyJournalTodo](#unionofalarmeventfreebusyjournaltodo) ([ncal:UnionOfAlarmEventFreebusyJournalTodo](https://w3id.org/semanticdesktop/ncal#UnionOfAlarmEventFreebusyJournalTodo))
     * [UnionParentClass](#unionparentclass) - The source gives no description. ([ncal:UnionParentClass](https://w3id.org/semanticdesktop/ncal#UnionParentClass))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Uses

 *  mixin: [UnionOfAlarmEventFreebusyTodo](#unionofalarmeventfreebusytodo)
 *  mixin: [UnionOfAlarmEventJournalTodo](#unionofalarmeventjournaltodo)
 *  mixin: [UnionOfAlarmEventTodo](#unionofalarmeventtodo)
 *  mixin: [UnionOfEventFreebusy](#unionofeventfreebusy)
 *  mixin: [UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo)
 *  mixin: [UnionOfEventJournalTimezoneTodo](#unionofeventjournaltimezonetodo)
 *  mixin: [UnionOfEventJournalTodo](#unionofeventjournaltodo)
 *  mixin: [UnionOfEventTodo](#unionofeventtodo)
 *  mixin: [UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo](#unionoftimezoneobservanceeventfreebusyjournaltimezonetodo)
 *  mixin: [UnionOfTimezoneObservanceEventFreebusyTimezoneTodo](#unionoftimezoneobservanceeventfreebusytimezonetodo)
 *  mixin: [UnionOfTimezoneObservanceEventJournalTimezoneTodo](#unionoftimezoneobservanceeventjournaltimezonetodo)




### EventStatus

A status of an event. This class has been introduced to express
the limited set of values for the ncal:status property. The user may
use the instances provided with this ontology or create his/her own.
See the documentation for ncal:eventStatus for details.

URI: [ncal:EventStatus](https://w3id.org/semanticdesktop/ncal#EventStatus)

Exact mappings: [legacy_ncal:EventStatus](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#EventStatus)

![class_eventstatus_erd](images/class_eventstatus_erd.svg#only-light)![class_eventstatus_erd_dark](images/class_eventstatus_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[Event](#event)** : eventStatus  <sub>0..1</sub> 




### Freebusy

Provide a grouping of component properties that describe either a request for free/busy time, describe a response to a request for free/busy time or describe a published set of busy time.

URI: [ncal:Freebusy](https://w3id.org/semanticdesktop/ncal#Freebusy)

Exact mappings: [legacy_ncal:Freebusy](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#Freebusy)

Broad mappings: [https://w3id.org/semanticdesktop/nie#InformationElement](https://w3id.org/semanticdesktop/nie#InformationElement)

![class_freebusy_erd](images/class_freebusy_erd.svg#only-light)![class_freebusy_erd_dark](images/class_freebusy_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[freebusy](#slot-freebusy)** | <sub>0..\*</sub> | [FreebusyPeriod](#freebusyperiod) | The property defines one or more free or busy time intervals. Inspired by RFC 2445 sec. 4.8.2.6. Note that the periods specified by this property can only be expressed with UTC times. Originally this property could have many comma-separated values. Please use a separate triple for each value. |
| **Inherited from:&nbsp;[UnionOfAlarmEventFreebusyTodo](#unionofalarmeventfreebusytodo)** |  |  |  |
| **[duration](#slot-duration)** | <sub>0..1</sub> | xsdDuration | The property specifies a positive duration of time. Inspired by RFC 2445 sec. 4.8.2.5 |
| **Inherited from:&nbsp;[UnionOfEventFreebusy](#unionofeventfreebusy)** |  |  |  |
| **[dtend](#slot-dtend)** | <sub>0..1</sub> | [NcalDateTime](#ncaldatetime) | This property specifies the date and time that a calendar component ends. Inspired by RFC 2445 sec. 4.8.2.2 |
| **Inherited from:&nbsp;[UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo)** |  |  |  |
| **[contact](#slot-contact)** | <sub>0..\*</sub> | string | The property is used to represent contact information or alternately a reference to contact information associated with the calendar component. Inspired by RFC 2445 sec. 4.8.4.2 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the contactAltRep property.RFC doesn't define any format for the string. |
| **[contactAltRep](#slot-contactaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the contact property. Introduced to cover the ALTREP parameter of the CONTACT property. See documentation of ncal:contact for details. |
| **[dtstamp](#slot-dtstamp)** | <sub>0..1</sub> | datetime | The property indicates the date/time that the instance of the iCalendar object was created. Inspired by RFC 2445 sec. 4.8.7.1. Note that the RFC allows ONLY UTC values for this property. |
| **[organizer](#slot-organizer)** | <sub>0..\*</sub> | [Organizer](#organizer) | The property defines the organizer for a calendar component. Inspired by RFC 2445 sec. 4.8.4.3. Originally this property accepted many parameters. The Organizer class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. |
| **[requestStatus](#slot-requeststatus)** | <sub>0..1</sub> | [RequestStatus](#requeststatus) | This property defines the status code returned for a scheduling request. Inspired by RFC 2445 sec. 4.8.8.2. Original value of this property was a four-element structure. The RequestStatus class has been introduced to express it. In RFC 2445 this property could have the LANGUAGE parameter. This has been discarded in this ontology. Use xml:lang literals to express it if necessary. |
| **[uid](#slot-uid)** | <sub>0..1</sub> | string | This property defines the persistent, globally unique identifier for the calendar component. Inspired by the RFC 2445 sec 4.8.4.7 |
| **[url](#slot-url)** | <sub>0..1</sub> | [Resource](#resource) | This property defines a Uniform Resource Locator (URL) associated with the iCalendar object. Inspired by the RFC 2445 sec. 4.8.4.6. Original range had been specified as URI. |
| **Inherited from:&nbsp;[UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo](#unionoftimezoneobservanceeventfreebusyjournaltimezonetodo)** |  |  |  |
| **[comment](#slot-comment)** | <sub>0..\*</sub> | string | Non-processing information intended to provide a comment to the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the commentAltRep property. |
| **[commentAltRep](#slot-commentaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the comment. Introduced to cover the ALTREP parameter of the COMMENT property. See documentation of ncal:comment for details. |
| **Inherited from:&nbsp;[UnionOfTimezoneObservanceEventFreebusyTimezoneTodo](#unionoftimezoneobservanceeventfreebusytimezonetodo)** |  |  |  |
| **[dtstart](#slot-dtstart)** | <sub>0..1</sub> | [NcalDateTime](#ncaldatetime) | This property specifies when the calendar component begins. Inspired by RFC 2445 sec. 4.8.2.4 |
| **Inherited from:&nbsp;[UnionOfAlarmEventFreebusyJournalTodo](#unionofalarmeventfreebusyjournaltodo)** |  |  |  |
| **[attendee](#slot-attendee)** | <sub>0..\*</sub> | [Attendee](#attendee) | The property defines an "Attendee" within a calendar component. Inspired by RFC 2445 sec. 4.8.4.1. Originally this property accepted many parameters. The Attendee class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. The RFC stated that whenever this property is attached to a Valarm instance, the Attendee cannot have any parameters apart from involvedContact. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [UnionOfAlarmEventFreebusyJournalTodo](#unionofalarmeventfreebusyjournaltodo) ([ncal:UnionOfAlarmEventFreebusyJournalTodo](https://w3id.org/semanticdesktop/ncal#UnionOfAlarmEventFreebusyJournalTodo))
     * [UnionParentClass](#unionparentclass) - The source gives no description. ([ncal:UnionParentClass](https://w3id.org/semanticdesktop/ncal#UnionParentClass))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Uses

 *  mixin: [UnionOfAlarmEventFreebusyTodo](#unionofalarmeventfreebusytodo)
 *  mixin: [UnionOfEventFreebusy](#unionofeventfreebusy)
 *  mixin: [UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo)
 *  mixin: [UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo](#unionoftimezoneobservanceeventfreebusyjournaltimezonetodo)
 *  mixin: [UnionOfTimezoneObservanceEventFreebusyTimezoneTodo](#unionoftimezoneobservanceeventfreebusytimezonetodo)




### FreebusyPeriod

An aggregate of a period and a freebusy type. This class has been introduced to serve as a range of the ncal:freebusy property. See documentation for ncal:freebusy for details. Note that the specification of freebusy property states that the period is to be expressed using UTC time, so the timezone properties should NOT be used for instances of this class.

URI: [ncal:FreebusyPeriod](https://w3id.org/semanticdesktop/ncal#FreebusyPeriod)

Exact mappings: [legacy_ncal:FreebusyPeriod](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#FreebusyPeriod)

![class_freebusyperiod_erd](images/class_freebusyperiod_erd.svg#only-light)![class_freebusyperiod_erd_dark](images/class_freebusyperiod_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[fbtype](#slot-fbtype)** | <sub>0..1</sub> | [FreebusyType](#freebusytype) | To specify the free or busy time type. Inspired by RFC 2445 sec. 4.2.9. The RFC specified a limited vocabulary for the values of this property. The terms of this vocabulary have been expressed as instances of the FreebusyType class. The user can use instances provided with this ontology or create his own. |
| **Inherited from:&nbsp;[NcalPeriod](#ncalperiod)** |  |  |  |
| **[periodBegin](#slot-periodbegin)** | <sub>0..1</sub> | datetime | Beginng of a period. Inspired by the first part of a structured value of the PERIOD datatype specified in RFC 2445 sec. 4.3.9 |
| **[periodDuration](#slot-periodduration)** | <sub>0..1</sub> | xsdDuration | Duration of a period of time. Inspired by the second part of a structured value of the PERIOD datatype specified in RFC 2445 sec. 4.3.9. Note that a single NcalPeriod instance shouldn't have the periodEnd and periodDuration properties specified simultaneously. |
| **[periodEnd](#slot-periodend)** | <sub>0..1</sub> | datetime | End of a period of time. Inspired by the second part of a structured value of a PERIOD datatype specified in RFC 2445 sec. 4.3.9. Note that a single NcalPeriod instance shouldn't have the periodEnd and periodDuration properties specified simultaneously. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [NcalPeriod](#ncalperiod) - A period of time. Inspired by the PERIOD datatype specified in RFC 2445 sec. 4.3.9 ([ncal:NcalPeriod](https://w3id.org/semanticdesktop/ncal#NcalPeriod))
     * [NcalTimeEntity](#ncaltimeentity) - A time entity. Conceived as a common superclass for NcalDateTime and NcalPeriod. According to RFC 2445 both DateTime and Period can be interpreted in different timezones. The first case is explored in many properties. The second case is theoretically possible in ncal:rdate property. Therefore the timezone properties have been defined at this level. ([ncal:NcalTimeEntity](https://w3id.org/semanticdesktop/ncal#NcalTimeEntity))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[Freebusy](#freebusy)** : freebusy  <sub>0..\*</sub> 




### FreebusyType

Type of a Freebusy indication. This class has been introduced to serve as a limited set of values for the ncal:fbtype property. See the documentation of ncal:fbtype for details.

URI: [ncal:FreebusyType](https://w3id.org/semanticdesktop/ncal#FreebusyType)

Exact mappings: [legacy_ncal:FreebusyType](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#FreebusyType)

![class_freebusytype_erd](images/class_freebusytype_erd.svg#only-light)![class_freebusytype_erd_dark](images/class_freebusytype_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[FreebusyPeriod](#freebusyperiod)** : fbtype  <sub>0..1</sub> 




### Journal

Provide a grouping of component properties that describe a journal entry.

URI: [ncal:Journal](https://w3id.org/semanticdesktop/ncal#Journal)

Exact mappings: [legacy_ncal:Journal](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#Journal)

Broad mappings: [https://w3id.org/semanticdesktop/nie#InformationElement](https://w3id.org/semanticdesktop/nie#InformationElement)

![class_journal_erd](images/class_journal_erd.svg#only-light)![class_journal_erd_dark](images/class_journal_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[journalStatus](#slot-journalstatus)** | <sub>0..1</sub> | [JournalStatus](#journalstatus) | Defines the overall status or confirmation for a journal entry. Based on the STATUS property defined in RFC 2445 sec. 4.8.1.11. |
| **Inherited from:&nbsp;[UnionOfAlarmEventJournalTodo](#unionofalarmeventjournaltodo)** |  |  |  |
| **[description](#slot-description)** | <sub>0..\*</sub> | string | A more complete description of the calendar component, than that provided by the ncal:summary property.Inspired by RFC 2445 sec. 4.8.1.5 with following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the descriptionAltRep property. |
| **[attach](#slot-attach)** | <sub>0..\*</sub> | [Attachment](#attachment) | The property provides the capability to associate a document object with a calendar component. Defined in the RFC 2445 sec. 4.8.1.1 |
| **[descriptionAltRep](#slot-descriptionaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the calendar entity description. Introduced to cover the ALTREP parameter of the DESCRIPTION property. See documentation of ncal:description for details. |
| **[summary](#slot-summary)** | <sub>0..\*</sub> | string | Defines a short summary or subject for the calendar component. Inspired by RFC 2445 sec 4.8.1.12 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the summaryAltRep property. |
| **[summaryAltRep](#slot-summaryaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the comment. Introduced to cover the ALTREP parameter of the SUMMARY property. See documentation of ncal:summary for details. |
| **Inherited from:&nbsp;[UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo)** |  |  |  |
| **[contact](#slot-contact)** | <sub>0..\*</sub> | string | The property is used to represent contact information or alternately a reference to contact information associated with the calendar component. Inspired by RFC 2445 sec. 4.8.4.2 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the contactAltRep property.RFC doesn't define any format for the string. |
| **[contactAltRep](#slot-contactaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the contact property. Introduced to cover the ALTREP parameter of the CONTACT property. See documentation of ncal:contact for details. |
| **[dtstamp](#slot-dtstamp)** | <sub>0..1</sub> | datetime | The property indicates the date/time that the instance of the iCalendar object was created. Inspired by RFC 2445 sec. 4.8.7.1. Note that the RFC allows ONLY UTC values for this property. |
| **[organizer](#slot-organizer)** | <sub>0..\*</sub> | [Organizer](#organizer) | The property defines the organizer for a calendar component. Inspired by RFC 2445 sec. 4.8.4.3. Originally this property accepted many parameters. The Organizer class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. |
| **[requestStatus](#slot-requeststatus)** | <sub>0..1</sub> | [RequestStatus](#requeststatus) | This property defines the status code returned for a scheduling request. Inspired by RFC 2445 sec. 4.8.8.2. Original value of this property was a four-element structure. The RequestStatus class has been introduced to express it. In RFC 2445 this property could have the LANGUAGE parameter. This has been discarded in this ontology. Use xml:lang literals to express it if necessary. |
| **[uid](#slot-uid)** | <sub>0..1</sub> | string | This property defines the persistent, globally unique identifier for the calendar component. Inspired by the RFC 2445 sec 4.8.4.7 |
| **[url](#slot-url)** | <sub>0..1</sub> | [Resource](#resource) | This property defines a Uniform Resource Locator (URL) associated with the iCalendar object. Inspired by the RFC 2445 sec. 4.8.4.6. Original range had been specified as URI. |
| **Inherited from:&nbsp;[UnionOfEventJournalTimezoneTodo](#unionofeventjournaltimezonetodo)** |  |  |  |
| **[exdate](#slot-exdate)** | <sub>0..\*</sub> | [NcalDateTime](#ncaldatetime) | This property defines the list of date/time exceptions for a recurring calendar component. Inspired by RFC 2445 sec. 4.8.5.1 |
| **[lastModified](#slot-lastmodified)** | <sub>0..1</sub> | datetime | The property specifies the date and time that the information associated with the calendar component was last revised in the calendar store. Note: This is analogous to the modification date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.3. Note that the RFC allows ONLY UTC time values for this property. |
| **[recurrenceId](#slot-recurrenceid)** | <sub>0..1</sub> | [RecurrenceIdentifier](#recurrenceidentifier) | This property is used in conjunction with the "UID" and "SEQUENCE" property to identify a specific instance of a recurring "VEVENT", "VTODO" or "VJOURNAL" calendar component. The property value is the effective value of the "DTSTART" property of the recurrence instance. Inspired by the RFC 2445 sec. 4.8.4.4 |
| **Inherited from:&nbsp;[UnionOfEventJournalTodo](#unionofeventjournaltodo)** |  |  |  |
| **[categories](#slot-categories)** | <sub>0..\*</sub> | string | Categories for a calendar component. Inspired by RFC 2445 sec 4.8.1.2 with the following reservations: The LANGUAGE parameter has been discarded. Please use xml:lang literals to express multiple languages. This property can specify multiple comma-separated categories. The order of categories doesn't matter. Please use a separate triple for each category. |
| **[class](#slot-class)** | <sub>0..1</sub> | [AccessClassification](#accessclassification) | Defines the access classification for a calendar component. Inspired by RFC 2445 sec. 4.8.1.3 with the following reservations: this property has limited vocabulary. Possible values are: PUBLIC, PRIVATE and CONFIDENTIAL. The default is PUBLIC. Those values are expressed as instances of the AccessClassification class. The user may create his/her own if necessary. |
| **[created](#slot-created)** | <sub>0..1</sub> | datetime | This property specifies the date and time that the calendar information was created by the calendar user agent in the calendar store. Note: This is analogous to the creation date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.1. Note that this property is a subproperty of nie:created. The domain of nie:created is nie:DataObject. It is not a superclass of UnionOf_Vevent_Vjournal_Vtodo, but since that union is conceived as an 'abstract' class, and in real-life all resources referenced by this property will also be DataObjects, than this shouldn't cause too much of a problem. Note that RFC allows ONLY UTC time values for this property. |
| **[exrule](#slot-exrule)** | <sub>0..\*</sub> | [RecurrenceRule](#recurrencerule) | This property defines a rule or repeating pattern for an exception to a recurrence set. Inspired by RFC 2445 sec. 4.8.5.2. |
| **[ncalRelation](#slot-ncalrelation)** | <sub>0..\*</sub> | string | A common superproperty for all types of ncal relations. It is not to be used directly. |
| **[relatedToChild](#slot-relatedtochild)** | <sub>0..\*</sub> | string | The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with RELTYPE=CHILD parameter. |
| **[relatedToParent](#slot-relatedtoparent)** | <sub>0..\*</sub> | string | The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided that it is more natural to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with no RELTYPE parameter (the default value is PARENT), or with explicit RELTYPE=PARENT parameter. |
| **[relatedToSibling](#slot-relatedtosibling)** | <sub>0..\*</sub> | string | The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided that it is more natural to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with RELTYPE=SIBLING parameter. |
| **[sequence](#slot-sequence)** | <sub>0..1</sub> | integer | This property defines the revision sequence number of the calendar component within a sequence of revisions. Inspired by RFC 2445 sec. 4.8.7.4 |
| **Inherited from:&nbsp;[UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo](#unionoftimezoneobservanceeventfreebusyjournaltimezonetodo)** |  |  |  |
| **[comment](#slot-comment)** | <sub>0..\*</sub> | string | Non-processing information intended to provide a comment to the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the commentAltRep property. |
| **[commentAltRep](#slot-commentaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the comment. Introduced to cover the ALTREP parameter of the COMMENT property. See documentation of ncal:comment for details. |
| **Inherited from:&nbsp;[UnionOfTimezoneObservanceEventJournalTimezoneTodo](#unionoftimezoneobservanceeventjournaltimezonetodo)** |  |  |  |
| **[rdate](#slot-rdate)** | <sub>0..\*</sub> | [NcalTimeEntity](#ncaltimeentity) | This property defines the list of date/times for a recurrence set. Inspired by RFC 2445 sec. 4.8.5.3. Note that RFC allows both DATE, DATE-TIME and PERIOD values for this property. That's why the range has been set to NcalTimeEntity. |
| **[rrule](#slot-rrule)** | <sub>0..\*</sub> | [RecurrenceRule](#recurrencerule) | This property defines a rule or repeating pattern for recurring events, to-dos, or time zone definitions. sec. 4.8.5.4 |
| **Inherited from:&nbsp;[UnionOfAlarmEventFreebusyJournalTodo](#unionofalarmeventfreebusyjournaltodo)** |  |  |  |
| **[attendee](#slot-attendee)** | <sub>0..\*</sub> | [Attendee](#attendee) | The property defines an "Attendee" within a calendar component. Inspired by RFC 2445 sec. 4.8.4.1. Originally this property accepted many parameters. The Attendee class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. The RFC stated that whenever this property is attached to a Valarm instance, the Attendee cannot have any parameters apart from involvedContact. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [UnionOfAlarmEventFreebusyJournalTodo](#unionofalarmeventfreebusyjournaltodo) ([ncal:UnionOfAlarmEventFreebusyJournalTodo](https://w3id.org/semanticdesktop/ncal#UnionOfAlarmEventFreebusyJournalTodo))
     * [UnionParentClass](#unionparentclass) - The source gives no description. ([ncal:UnionParentClass](https://w3id.org/semanticdesktop/ncal#UnionParentClass))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Uses

 *  mixin: [UnionOfAlarmEventJournalTodo](#unionofalarmeventjournaltodo)
 *  mixin: [UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo)
 *  mixin: [UnionOfEventJournalTimezoneTodo](#unionofeventjournaltimezonetodo)
 *  mixin: [UnionOfEventJournalTodo](#unionofeventjournaltodo)
 *  mixin: [UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo](#unionoftimezoneobservanceeventfreebusyjournaltimezonetodo)
 *  mixin: [UnionOfTimezoneObservanceEventJournalTimezoneTodo](#unionoftimezoneobservanceeventjournaltimezonetodo)




### JournalStatus

A status of a journal entry. This class has been introduced to express
the limited set of values for the ncal:status property. The user may
use the instances provided with this ontology or create his/her own.
See the documentation for ncal:journalStatus for details.

URI: [ncal:JournalStatus](https://w3id.org/semanticdesktop/ncal#JournalStatus)

Exact mappings: [legacy_ncal:JournalStatus](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#JournalStatus)

![class_journalstatus_erd](images/class_journalstatus_erd.svg#only-light)![class_journalstatus_erd_dark](images/class_journalstatus_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[Journal](#journal)** : journalStatus  <sub>0..1</sub> 




### NcalDateTime

The source gives no description.

URI: [ncal:NcalDateTime](https://w3id.org/semanticdesktop/ncal#NcalDateTime)

Exact mappings: [legacy_ncal:NcalDateTime](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#NcalDateTime)

![class_ncaldatetime_erd](images/class_ncaldatetime_erd.svg#only-light)![class_ncaldatetime_erd_dark](images/class_ncaldatetime_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[date](#slot-date)** | <sub>0..1</sub> | date | Date an instance of NcalDateTime refers to. It was conceived to express values in DATE datatype specified in RFC 2445 4.3.4 |
| **[dateTime](#slot-datetime)** | <sub>0..1</sub> | datetime | Representation of a date an instance of NcalDateTime actually refers to. It's purpose is to express values in DATE-TIME datatype, as defined in RFC 2445 sec. 4.3.5 |
| **[ncalTimezone](#slot-ncaltimezone)** | <sub>0..1</sub> | [Timezone](#timezone) | The timezone instance that should be used to interpret an NcalDateTime. The purpose of this property is similar to the TZID parameter specified in RFC 2445 sec. 4.2.19 |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [NcalTimeEntity](#ncaltimeentity) - A time entity. Conceived as a common superclass for NcalDateTime and NcalPeriod. According to RFC 2445 both DateTime and Period can be interpreted in different timezones. The first case is explored in many properties. The second case is theoretically possible in ncal:rdate property. Therefore the timezone properties have been defined at this level. ([ncal:NcalTimeEntity](https://w3id.org/semanticdesktop/ncal#NcalTimeEntity))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[UnionOfEventFreebusy](#unionofeventfreebusy)** : dtend  <sub>0..1</sub> 
 *  **[UnionOfTimezoneObservanceEventFreebusyTimezoneTodo](#unionoftimezoneobservanceeventfreebusytimezonetodo)** : dtstart  <sub>0..1</sub> 
 *  **[Todo](#todo)** : due  <sub>0..1</sub> 
 *  **[UnionOfEventJournalTimezoneTodo](#unionofeventjournaltimezonetodo)** : exdate  <sub>0..\*</sub> 
 *  **[RecurrenceIdentifier](#recurrenceidentifier)** : recurrenceIdDateTime  <sub>0..1</sub> 




### NcalPeriod

A period of time. Inspired by the PERIOD datatype specified in RFC 2445 sec. 4.3.9

URI: [ncal:NcalPeriod](https://w3id.org/semanticdesktop/ncal#NcalPeriod)

Exact mappings: [legacy_ncal:NcalPeriod](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#NcalPeriod)


#### Local class diagram

![class_ncalperiod_local](images/class_ncalperiod_local.svg#only-light)![class_ncalperiod_local_dark](images/class_ncalperiod_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[periodBegin](#slot-periodbegin)** | <sub>0..1</sub> | datetime | Beginng of a period. Inspired by the first part of a structured value of the PERIOD datatype specified in RFC 2445 sec. 4.3.9 |
| **[periodDuration](#slot-periodduration)** | <sub>0..1</sub> | xsdDuration | Duration of a period of time. Inspired by the second part of a structured value of the PERIOD datatype specified in RFC 2445 sec. 4.3.9. Note that a single NcalPeriod instance shouldn't have the periodEnd and periodDuration properties specified simultaneously. |
| **[periodEnd](#slot-periodend)** | <sub>0..1</sub> | datetime | End of a period of time. Inspired by the second part of a structured value of a PERIOD datatype specified in RFC 2445 sec. 4.3.9. Note that a single NcalPeriod instance shouldn't have the periodEnd and periodDuration properties specified simultaneously. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [NcalTimeEntity](#ncaltimeentity) - A time entity. Conceived as a common superclass for NcalDateTime and NcalPeriod. According to RFC 2445 both DateTime and Period can be interpreted in different timezones. The first case is explored in many properties. The second case is theoretically possible in ncal:rdate property. Therefore the timezone properties have been defined at this level. ([ncal:NcalTimeEntity](https://w3id.org/semanticdesktop/ncal#NcalTimeEntity))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [FreebusyPeriod](#freebusyperiod) - An aggregate of a period and a freebusy type. This class has been introduced to serve as a range of the ncal:freebusy property. See documentation for ncal:freebusy for details. Note that the specification of freebusy property states that the period is to be expressed using UTC time, so the timezone properties should NOT be used for instances of this class.




### NcalTimeEntity

A time entity. Conceived as a common superclass for NcalDateTime and NcalPeriod. According to RFC 2445 both DateTime and Period can be interpreted in different timezones. The first case is explored in many properties. The second case is theoretically possible in ncal:rdate property. Therefore the timezone properties have been defined at this level.

URI: [ncal:NcalTimeEntity](https://w3id.org/semanticdesktop/ncal#NcalTimeEntity)

Exact mappings: [legacy_ncal:NcalTimeEntity](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#NcalTimeEntity)

![class_ncaltimeentity_erd](images/class_ncaltimeentity_erd.svg#only-light)![class_ncaltimeentity_erd_dark](images/class_ncaltimeentity_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [NcalDateTime](#ncaldatetime) - The source gives no description.
 * [NcalPeriod](#ncalperiod) - A period of time. Inspired by the PERIOD datatype specified in RFC 2445 sec. 4.3.9

#### Referenced by:

 *  **[UnionOfTimezoneObservanceEventJournalTimezoneTodo](#unionoftimezoneobservanceeventjournaltimezonetodo)** : rdate  <sub>0..\*</sub> 




### Organizer

An organizer of an event. This class has been introduced to serve as a range of ncal:organizer property. See documentation of ncal:organizer for details.

URI: [ncal:Organizer](https://w3id.org/semanticdesktop/ncal#Organizer)

Exact mappings: [legacy_ncal:Organizer](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#Organizer)

![class_organizer_erd](images/class_organizer_erd.svg#only-light)![class_organizer_erd_dark](images/class_organizer_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[AttendeeOrOrganizer](#attendeeororganizer)** |  |  |  |
| **[dir](#slot-dir)** | <sub>0..\*</sub> | [Resource](#resource) | Specifies a reference to a directory entry associated with the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.6. Originally the data type of the value of this parameter was URI (Usually an LDAP URI). This has been expressed as rdfs:resource. |
| **[involvedContact](#slot-involvedcontact)** | <sub>0..\*</sub> | [Resource](#resource) | A contact of the Attendee or the organizer involved in an event or other calendar entity. This property has been introduced to express the actual value of the ATTENDEE and ORGANIZER properties. The contact will also represent the CN parameter of those properties. See documentation of ncal:attendee or ncal:organizer for more details. |
| **[sentBy](#slot-sentby)** | <sub>0..\*</sub> | [Resource](#resource) | To specify the calendar user that is acting on behalf of the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.18. The original data type of this property was a mailto: URI. This has been changed to nco:Contact to promote integration between NCO and NCAL. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [AttendeeOrOrganizer](#attendeeororganizer) - A common superclass for ncal:Attendee and ncal:Organizer. ([ncal:AttendeeOrOrganizer](https://w3id.org/semanticdesktop/ncal#AttendeeOrOrganizer))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo)** : organizer  <sub>0..\*</sub> 




### ParticipationStatus

Participation Status. This class has been introduced to express the limited vocabulary of values for the ncal:partstat property. See the documentation of ncal:partstat for details.

URI: [ncal:ParticipationStatus](https://w3id.org/semanticdesktop/ncal#ParticipationStatus)

Exact mappings: [legacy_ncal:ParticipationStatus](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#ParticipationStatus)

![class_participationstatus_erd](images/class_participationstatus_erd.svg#only-light)![class_participationstatus_erd_dark](images/class_participationstatus_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[Attendee](#attendee)** : partstat  <sub>0..\*</sub> 




### RecurrenceFrequency

Frequency of a recurrence rule. This class has been introduced to express a limited set of allowed values for the ncal:freq property. See the documentation of ncal:freq for details.

URI: [ncal:RecurrenceFrequency](https://w3id.org/semanticdesktop/ncal#RecurrenceFrequency)

Exact mappings: [legacy_ncal:RecurrenceFrequency](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#RecurrenceFrequency)

![class_recurrencefrequency_erd](images/class_recurrencefrequency_erd.svg#only-light)![class_recurrencefrequency_erd_dark](images/class_recurrencefrequency_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[RecurrenceRule](#recurrencerule)** : freq  <sub>0..1</sub> 




### RecurrenceIdentifier

Recurrence Identifier. Introduced to provide a structure for the value of ncal:recurrenceId property. See the documentation of ncal:recurrenceId for details.

URI: [ncal:RecurrenceIdentifier](https://w3id.org/semanticdesktop/ncal#RecurrenceIdentifier)

Exact mappings: [legacy_ncal:RecurrenceIdentifier](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#RecurrenceIdentifier)

![class_recurrenceidentifier_erd](images/class_recurrenceidentifier_erd.svg#only-light)![class_recurrenceidentifier_erd_dark](images/class_recurrenceidentifier_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[range](#slot-range)** | <sub>0..1</sub> | [RecurrenceIdentifierRange](#recurrenceidentifierrange) | To specify the effective range of recurrence instances from the instance specified by the recurrence identifier specified by the property. It is intended to express the RANGE parameter specified in RFC 2445 sec. 4.2.13. The set of possible values for this property is limited. See also the documentation for ncal:recurrenceId for more details. |
| **[recurrenceIdDateTime](#slot-recurrenceiddatetime)** | <sub>0..1</sub> | [NcalDateTime](#ncaldatetime) | The date and time of a recurrence identifier. Provided to express the actual value of the ncal:recurrenceId property. See documentation for ncal:recurrenceId for details. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[UnionOfEventJournalTimezoneTodo](#unionofeventjournaltimezonetodo)** : recurrenceId  <sub>0..1</sub> 




### RecurrenceIdentifierRange

Recurrence Identifier Range. This class has been created to provide means to express the limited set of values for the ncal:range property. See documentation for ncal:range for details.

URI: [ncal:RecurrenceIdentifierRange](https://w3id.org/semanticdesktop/ncal#RecurrenceIdentifierRange)

Exact mappings: [legacy_ncal:RecurrenceIdentifierRange](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#RecurrenceIdentifierRange)

![class_recurrenceidentifierrange_erd](images/class_recurrenceidentifierrange_erd.svg#only-light)![class_recurrenceidentifierrange_erd_dark](images/class_recurrenceidentifierrange_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[RecurrenceIdentifier](#recurrenceidentifier)** : range  <sub>0..1</sub> 




### RecurrenceRule

The source gives no description.

URI: [ncal:RecurrenceRule](https://w3id.org/semanticdesktop/ncal#RecurrenceRule)

Exact mappings: [legacy_ncal:RecurrenceRule](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#RecurrenceRule)

![class_recurrencerule_erd](images/class_recurrencerule_erd.svg#only-light)![class_recurrencerule_erd_dark](images/class_recurrencerule_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[byday](#slot-byday)** | <sub>0..\*</sub> | [BydayRulePart](#bydayrulepart) | Weekdays the recurrence should occur. Defined in RFC 2445 sec. 4.3.10 |
| **[byhour](#slot-byhour)** | <sub>0..\*</sub> | integer | Hour of recurrence. Defined in RFC 2445 sec. 4.3.10 |
| **[byminute](#slot-byminute)** | <sub>0..\*</sub> | integer | Minute of recurrence. Defined in RFC 2445 sec. 4.3.10 |
| **[bymonth](#slot-bymonth)** | <sub>0..\*</sub> | integer | Number of the month of the recurrence. Valid values are integers from 1 (January) to 12 (December). Defined in RFC 2445 sec. 4.3.10 |
| **[bymonthday](#slot-bymonthday)** | <sub>0..\*</sub> | integer | Day of the month when the event should recur. Defined in RFC 2445 sec. 4.3.10 |
| **[bysecond](#slot-bysecond)** | <sub>0..\*</sub> | integer | Second of a recurrence. Defined in RFC 2445 sec. 4.3.10 |
| **[bysetpos](#slot-bysetpos)** | <sub>0..\*</sub> | integer | The BYSETPOS rule part specify values which correspond to the nth occurrence within the set of events specified by the rule. Valid values are 1 to 366 or -366 to -1. It MUST only be used in conjunction with another BYxxx rule part. For example "the last work day of the month" could be represented as: RRULE: FREQ=MONTHLY; BYDAY=MO, TU, WE, TH, FR; BYSETPOS=-1. Each BYSETPOS value can include a positive (+n) or negative (-n) integer. If present, this indicates the nth occurrence of the specific occurrence within the set of events specified by the rule. Defined in RFC 2445 sec. 4.3.10 |
| **[byweekno](#slot-byweekno)** | <sub>0..\*</sub> | integer | The number of the week an event should recur. Defined in RFC 2445 sec. 4.3.10 |
| **[byyearday](#slot-byyearday)** | <sub>0..\*</sub> | integer | Day of the year the event should occur. Defined in RFC 2445 sec. 4.3.10 |
| **[count](#slot-count)** | <sub>0..1</sub> | integer | How many times should an event be repeated. Defined in RFC 2445 sec. 4.3.10 |
| **[freq](#slot-freq)** | <sub>0..1</sub> | [RecurrenceFrequency](#recurrencefrequency) | Frequency of a recurrence rule. Defined in RFC 2445 sec. 4.3.10 |
| **[interval](#slot-interval)** | <sub>0..1</sub> | integer | The INTERVAL rule part contains a positive integer representing how often the recurrence rule repeats. The default value is "1", meaning every second for a SECONDLY rule, or every minute for a MINUTELY rule, every hour for an HOURLY rule, every day for a DAILY rule, every week for a WEEKLY rule, every month for a MONTHLY rule andevery year for a YEARLY rule. Defined in RFC 2445 sec. 4.3.10 |
| **[until](#slot-until)** | <sub>0..\*</sub> | datetime | The UNTIL rule part defines a date-time value which bounds the recurrence rule in an inclusive manner. If the value specified by UNTIL is synchronized with the specified recurrence, this date or date-time becomes the last instance of the recurrence. If specified as a date-time value, then it MUST be specified in an UTC time format. If not present, and the COUNT rule part is also not present, the RRULE is considered to repeat forever. |
| **[wkst](#slot-wkst)** | <sub>0..1</sub> | [Weekday](#weekday) | The day that's counted as the start of the week. It is used to disambiguate the byweekno rule. Defined in RFC 2445 sec. 4.3.10 |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[UnionOfEventJournalTodo](#unionofeventjournaltodo)** : exrule  <sub>0..\*</sub> 
 *  **[UnionOfTimezoneObservanceEventJournalTimezoneTodo](#unionoftimezoneobservanceeventjournaltimezonetodo)** : rrule  <sub>0..\*</sub> 




### RequestStatus

Request Status. A class that was introduced to provide a structure for the value of ncal:requestStatus property. See documentation for ncal:requestStatus for details.

URI: [ncal:RequestStatus](https://w3id.org/semanticdesktop/ncal#RequestStatus)

Exact mappings: [legacy_ncal:RequestStatus](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#RequestStatus)

![class_requeststatus_erd](images/class_requeststatus_erd.svg#only-light)![class_requeststatus_erd_dark](images/class_requeststatus_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[requestStatusData](#slot-requeststatusdata)** | <sub>0..\*</sub> | string | Additional data associated with a request status. Inspired by the third part of the structured value for the REQUEST-STATUS property defined in RFC 2445 sec. 4.8.8.2 ("Textual exception data. For example, the offending property name and value or complete property line") |
| **[returnStatus](#slot-returnstatus)** | <sub>0..1</sub> | string | Short return status. Inspired by the first element of the structured value of the REQUEST-STATUS property described in RFC 2445 sec. 4.8.8.2. The short return status is a PERIOD character (US-ASCII decimal 46) separated 3-tuple of integers. For example, "3.1.1". The successive levels of integers provide for a successive level of status code granularity. The following are initial classes for the return status code. Individual iCalendar object methods will define specific return status codes for these classes. In addition, other classes for the return status code may be defined using the registration process defined later in this memo. 1.xx - Preliminary success. This class of status of status code indicates that the request has request has been initially processed but that completion is pending. 2.xx -Successful. This class of status code indicates that the request was completed successfuly. However, the exact status code can indicate that a fallback has been taken. 3.xx - Client Error. This class of status code indicates that the request was not successful. The error is the result of either a syntax or a semantic error in the client formatted request. Request should not be retried until the condition in the request is corrected. 4.xx - Scheduling Error. This class of status code indicates that the request was not successful. Some sort of error occurred within the calendaring and scheduling service, not directly related to the request itself. |
| **[statusDescription](#slot-statusdescription)** | <sub>0..1</sub> | string | Longer return status description. Inspired by the second part of the structured value of the REQUEST-STATUS property defined in RFC 2445 sec. 4.8.8.2 |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo)** : requestStatus  <sub>0..1</sub> 




### TimeTransparency

Time transparency. Introduced to provide a way to express
the limited vocabulary for the values of ncal:transp property.
See documentation of ncal:transp for details.

URI: [ncal:TimeTransparency](https://w3id.org/semanticdesktop/ncal#TimeTransparency)

Exact mappings: [legacy_ncal:TimeTransparency](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#TimeTransparency)

![class_timetransparency_erd](images/class_timetransparency_erd.svg#only-light)![class_timetransparency_erd_dark](images/class_timetransparency_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[Event](#event)** : transp  <sub>0..1</sub> 




### Timezone

Provide a grouping of component properties that defines a time zone.

URI: [ncal:Timezone](https://w3id.org/semanticdesktop/ncal#Timezone)

Exact mappings: [legacy_ncal:Timezone](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#Timezone)

Broad mappings: [https://w3id.org/semanticdesktop/nie#InformationElement](https://w3id.org/semanticdesktop/nie#InformationElement)

![class_timezone_erd](images/class_timezone_erd.svg#only-light)![class_timezone_erd_dark](images/class_timezone_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[daylight](#slot-daylight)** | <sub>0..1</sub> | [TimezoneObservance](#timezoneobservance) | Links a timezone with it's daylight observance. This property has no direct equivalent in the RFC 2445. It has been inspired by the structure of the Vtimezone component defined in sec.4.6.5 |
| **[standard](#slot-standard)** | <sub>0..1</sub> | [TimezoneObservance](#timezoneobservance) | Links the timezone with the standard timezone observance. This property has no direct equivalent in the RFC 2445. It has been inspired by the structure of the Vtimezone component defined in sec.4.6.5 |
| **[tzid](#slot-tzid)** | <sub>0..1</sub> | string | This property specifies the text value that uniquely identifies the "VTIMEZONE" calendar component. Inspired by RFC 2445 sec 4.8.3.1 |
| **[tzurl](#slot-tzurl)** | <sub>0..\*</sub> | [Resource](#resource) | The TZURL provides a means for a VTIMEZONE component to point to a network location that can be used to retrieve an up-to- date version of itself. Inspired by RFC 2445 sec. 4.8.3.5. Originally the range of this property had been specified as URI. |
| **Inherited from:&nbsp;[UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo](#unionoftimezoneobservanceeventfreebusyjournaltimezonetodo)** |  |  |  |
| **[comment](#slot-comment)** | <sub>0..\*</sub> | string | Non-processing information intended to provide a comment to the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the commentAltRep property. |
| **[commentAltRep](#slot-commentaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the comment. Introduced to cover the ALTREP parameter of the COMMENT property. See documentation of ncal:comment for details. |
| **Inherited from:&nbsp;[UnionOfTimezoneObservanceEventFreebusyTimezoneTodo](#unionoftimezoneobservanceeventfreebusytimezonetodo)** |  |  |  |
| **[dtstart](#slot-dtstart)** | <sub>0..1</sub> | [NcalDateTime](#ncaldatetime) | This property specifies when the calendar component begins. Inspired by RFC 2445 sec. 4.8.2.4 |
| **Inherited from:&nbsp;[UnionOfTimezoneObservanceEventJournalTimezoneTodo](#unionoftimezoneobservanceeventjournaltimezonetodo)** |  |  |  |
| **[rdate](#slot-rdate)** | <sub>0..\*</sub> | [NcalTimeEntity](#ncaltimeentity) | This property defines the list of date/times for a recurrence set. Inspired by RFC 2445 sec. 4.8.5.3. Note that RFC allows both DATE, DATE-TIME and PERIOD values for this property. That's why the range has been set to NcalTimeEntity. |
| **[rrule](#slot-rrule)** | <sub>0..\*</sub> | [RecurrenceRule](#recurrencerule) | This property defines a rule or repeating pattern for recurring events, to-dos, or time zone definitions. sec. 4.8.5.4 |
| **Inherited from:&nbsp;[UnionOfEventJournalTimezoneTodo](#unionofeventjournaltimezonetodo)** |  |  |  |
| **[exdate](#slot-exdate)** | <sub>0..\*</sub> | [NcalDateTime](#ncaldatetime) | This property defines the list of date/time exceptions for a recurring calendar component. Inspired by RFC 2445 sec. 4.8.5.1 |
| **[lastModified](#slot-lastmodified)** | <sub>0..1</sub> | datetime | The property specifies the date and time that the information associated with the calendar component was last revised in the calendar store. Note: This is analogous to the modification date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.3. Note that the RFC allows ONLY UTC time values for this property. |
| **[recurrenceId](#slot-recurrenceid)** | <sub>0..1</sub> | [RecurrenceIdentifier](#recurrenceidentifier) | This property is used in conjunction with the "UID" and "SEQUENCE" property to identify a specific instance of a recurring "VEVENT", "VTODO" or "VJOURNAL" calendar component. The property value is the effective value of the "DTSTART" property of the recurrence instance. Inspired by the RFC 2445 sec. 4.8.4.4 |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [UnionOfEventJournalTimezoneTodo](#unionofeventjournaltimezonetodo) ([ncal:UnionOfEventJournalTimezoneTodo](https://w3id.org/semanticdesktop/ncal#UnionOfEventJournalTimezoneTodo))
     * [UnionParentClass](#unionparentclass) - The source gives no description. ([ncal:UnionParentClass](https://w3id.org/semanticdesktop/ncal#UnionParentClass))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Uses

 *  mixin: [UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo](#unionoftimezoneobservanceeventfreebusyjournaltimezonetodo)
 *  mixin: [UnionOfTimezoneObservanceEventFreebusyTimezoneTodo](#unionoftimezoneobservanceeventfreebusytimezonetodo)
 *  mixin: [UnionOfTimezoneObservanceEventJournalTimezoneTodo](#unionoftimezoneobservanceeventjournaltimezonetodo)

#### Referenced by:

 *  **[NcalDateTime](#ncaldatetime)** : ncalTimezone  <sub>0..1</sub> 




### TimezoneObservance

The source gives no description.

URI: [ncal:TimezoneObservance](https://w3id.org/semanticdesktop/ncal#TimezoneObservance)

Exact mappings: [legacy_ncal:TimezoneObservance](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#TimezoneObservance)

![class_timezoneobservance_erd](images/class_timezoneobservance_erd.svg#only-light)![class_timezoneobservance_erd_dark](images/class_timezoneobservance_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[tzname](#slot-tzname)** | <sub>0..\*</sub> | string | Specifies the customary designation for a timezone description. Inspired by RFC 2445 sec. 4.8.3.2 The LANGUAGE parameter has been discarded. Please xml:lang literals to express languages. Original specification for the domain of this property stated that it must appear within the timezone component. In this ontology the TimezoneObservance class has been itroduced to clarify this specification. |
| **[tzoffsetfrom](#slot-tzoffsetfrom)** | <sub>0..1</sub> | string | This property specifies the offset which is in use prior to this time zone observance. Inspired by RFC 2445 sec. 4.8.3.3. The original domain was underspecified. It said that this property must appear within a Timezone component. In this ontology a TimezoneObservance class has been introduced to clarify this specification. The original range was UTC-OFFSET. There is no equivalent among the XSD datatypes so plain string was chosen. |
| **[tzoffsetto](#slot-tzoffsetto)** | <sub>0..1</sub> | string | This property specifies the offset which is in use in this time zone observance. nspired by RFC 2445 sec. 4.8.3.4. The original domain was underspecified. It said that this property must appear within a Timezone component. In this ontology a TimezoneObservance class has been introduced to clarify this specification. The original range was UTC-OFFSET. There is no equivalent among the XSD datatypes so plain string was chosen. |
| **Inherited from:&nbsp;[UnionOfTimezoneObservanceEventFreebusyTimezoneTodo](#unionoftimezoneobservanceeventfreebusytimezonetodo)** |  |  |  |
| **[dtstart](#slot-dtstart)** | <sub>0..1</sub> | [NcalDateTime](#ncaldatetime) | This property specifies when the calendar component begins. Inspired by RFC 2445 sec. 4.8.2.4 |
| **Inherited from:&nbsp;[UnionOfTimezoneObservanceEventJournalTimezoneTodo](#unionoftimezoneobservanceeventjournaltimezonetodo)** |  |  |  |
| **[rdate](#slot-rdate)** | <sub>0..\*</sub> | [NcalTimeEntity](#ncaltimeentity) | This property defines the list of date/times for a recurrence set. Inspired by RFC 2445 sec. 4.8.5.3. Note that RFC allows both DATE, DATE-TIME and PERIOD values for this property. That's why the range has been set to NcalTimeEntity. |
| **[rrule](#slot-rrule)** | <sub>0..\*</sub> | [RecurrenceRule](#recurrencerule) | This property defines a rule or repeating pattern for recurring events, to-dos, or time zone definitions. sec. 4.8.5.4 |
| **Inherited from:&nbsp;[UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo](#unionoftimezoneobservanceeventfreebusyjournaltimezonetodo)** |  |  |  |
| **[comment](#slot-comment)** | <sub>0..\*</sub> | string | Non-processing information intended to provide a comment to the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the commentAltRep property. |
| **[commentAltRep](#slot-commentaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the comment. Introduced to cover the ALTREP parameter of the COMMENT property. See documentation of ncal:comment for details. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo](#unionoftimezoneobservanceeventfreebusyjournaltimezonetodo) ([ncal:UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo](https://w3id.org/semanticdesktop/ncal#UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo))
     * [UnionParentClass](#unionparentclass) - The source gives no description. ([ncal:UnionParentClass](https://w3id.org/semanticdesktop/ncal#UnionParentClass))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Uses

 *  mixin: [UnionOfTimezoneObservanceEventFreebusyTimezoneTodo](#unionoftimezoneobservanceeventfreebusytimezonetodo)
 *  mixin: [UnionOfTimezoneObservanceEventJournalTimezoneTodo](#unionoftimezoneobservanceeventjournaltimezonetodo)

#### Referenced by:

 *  **[Timezone](#timezone)** : daylight  <sub>0..1</sub> 
 *  **[Timezone](#timezone)** : standard  <sub>0..1</sub> 




### Todo

Provide a grouping of calendar properties that describe a to-do.

URI: [ncal:Todo](https://w3id.org/semanticdesktop/ncal#Todo)

Exact mappings: [legacy_ncal:Todo](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#Todo)

Broad mappings: [https://w3id.org/semanticdesktop/nie#InformationElement](https://w3id.org/semanticdesktop/nie#InformationElement)

![class_todo_erd](images/class_todo_erd.svg#only-light)![class_todo_erd_dark](images/class_todo_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[completed](#slot-completed)** | <sub>0..1</sub> | datetime | This property defines the date and time that a to-do was actually completed. Inspired by RFC 2445 sec. 4.8.2.1. Note that the RFC allows ONLY UTC time values for this property. |
| **[due](#slot-due)** | <sub>0..1</sub> | [NcalDateTime](#ncaldatetime) | This property defines the date and time that a to-do is expected to be completed. Inspired by RFC 2445 sec. 4.8.2.3 |
| **[percentComplete](#slot-percentcomplete)** | <sub>0..\*</sub> | integer | This property is used by an assignee or delegatee of a to-do to convey the percent completion of a to-do to the Organizer. Inspired by RFC 2445 sec. 4.8.1.8 |
| **[todoStatus](#slot-todostatus)** | <sub>0..1</sub> | [TodoStatus](#todostatus) | Defines the overall status or confirmation for a todo. Based on the STATUS property defined in RFC 2445 sec. 4.8.1.11. |
| **Inherited from:&nbsp;[UnionOfAlarmEventFreebusyTodo](#unionofalarmeventfreebusytodo)** |  |  |  |
| **[duration](#slot-duration)** | <sub>0..1</sub> | xsdDuration | The property specifies a positive duration of time. Inspired by RFC 2445 sec. 4.8.2.5 |
| **Inherited from:&nbsp;[UnionOfAlarmEventJournalTodo](#unionofalarmeventjournaltodo)** |  |  |  |
| **[description](#slot-description)** | <sub>0..\*</sub> | string | A more complete description of the calendar component, than that provided by the ncal:summary property.Inspired by RFC 2445 sec. 4.8.1.5 with following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the descriptionAltRep property. |
| **[attach](#slot-attach)** | <sub>0..\*</sub> | [Attachment](#attachment) | The property provides the capability to associate a document object with a calendar component. Defined in the RFC 2445 sec. 4.8.1.1 |
| **[descriptionAltRep](#slot-descriptionaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the calendar entity description. Introduced to cover the ALTREP parameter of the DESCRIPTION property. See documentation of ncal:description for details. |
| **[summary](#slot-summary)** | <sub>0..\*</sub> | string | Defines a short summary or subject for the calendar component. Inspired by RFC 2445 sec 4.8.1.12 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the summaryAltRep property. |
| **[summaryAltRep](#slot-summaryaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the comment. Introduced to cover the ALTREP parameter of the SUMMARY property. See documentation of ncal:summary for details. |
| **Inherited from:&nbsp;[UnionOfAlarmEventTodo](#unionofalarmeventtodo)** |  |  |  |
| **[trigger](#slot-trigger)** | <sub>0..\*</sub> | [Trigger](#trigger) | This property specifies when an alarm will trigger. Inspired by RFC 2445 sec. 4.8.6.3 Originally the value of this property could accept two types : duration and date-time. To express this fact a Trigger class has been introduced. It also has a related property to account for the RELATED parameter. |
| **Inherited from:&nbsp;[UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo)** |  |  |  |
| **[contact](#slot-contact)** | <sub>0..\*</sub> | string | The property is used to represent contact information or alternately a reference to contact information associated with the calendar component. Inspired by RFC 2445 sec. 4.8.4.2 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the contactAltRep property.RFC doesn't define any format for the string. |
| **[contactAltRep](#slot-contactaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the contact property. Introduced to cover the ALTREP parameter of the CONTACT property. See documentation of ncal:contact for details. |
| **[dtstamp](#slot-dtstamp)** | <sub>0..1</sub> | datetime | The property indicates the date/time that the instance of the iCalendar object was created. Inspired by RFC 2445 sec. 4.8.7.1. Note that the RFC allows ONLY UTC values for this property. |
| **[organizer](#slot-organizer)** | <sub>0..\*</sub> | [Organizer](#organizer) | The property defines the organizer for a calendar component. Inspired by RFC 2445 sec. 4.8.4.3. Originally this property accepted many parameters. The Organizer class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. |
| **[requestStatus](#slot-requeststatus)** | <sub>0..1</sub> | [RequestStatus](#requeststatus) | This property defines the status code returned for a scheduling request. Inspired by RFC 2445 sec. 4.8.8.2. Original value of this property was a four-element structure. The RequestStatus class has been introduced to express it. In RFC 2445 this property could have the LANGUAGE parameter. This has been discarded in this ontology. Use xml:lang literals to express it if necessary. |
| **[uid](#slot-uid)** | <sub>0..1</sub> | string | This property defines the persistent, globally unique identifier for the calendar component. Inspired by the RFC 2445 sec 4.8.4.7 |
| **[url](#slot-url)** | <sub>0..1</sub> | [Resource](#resource) | This property defines a Uniform Resource Locator (URL) associated with the iCalendar object. Inspired by the RFC 2445 sec. 4.8.4.6. Original range had been specified as URI. |
| **Inherited from:&nbsp;[UnionOfEventJournalTimezoneTodo](#unionofeventjournaltimezonetodo)** |  |  |  |
| **[exdate](#slot-exdate)** | <sub>0..\*</sub> | [NcalDateTime](#ncaldatetime) | This property defines the list of date/time exceptions for a recurring calendar component. Inspired by RFC 2445 sec. 4.8.5.1 |
| **[lastModified](#slot-lastmodified)** | <sub>0..1</sub> | datetime | The property specifies the date and time that the information associated with the calendar component was last revised in the calendar store. Note: This is analogous to the modification date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.3. Note that the RFC allows ONLY UTC time values for this property. |
| **[recurrenceId](#slot-recurrenceid)** | <sub>0..1</sub> | [RecurrenceIdentifier](#recurrenceidentifier) | This property is used in conjunction with the "UID" and "SEQUENCE" property to identify a specific instance of a recurring "VEVENT", "VTODO" or "VJOURNAL" calendar component. The property value is the effective value of the "DTSTART" property of the recurrence instance. Inspired by the RFC 2445 sec. 4.8.4.4 |
| **Inherited from:&nbsp;[UnionOfEventJournalTodo](#unionofeventjournaltodo)** |  |  |  |
| **[categories](#slot-categories)** | <sub>0..\*</sub> | string | Categories for a calendar component. Inspired by RFC 2445 sec 4.8.1.2 with the following reservations: The LANGUAGE parameter has been discarded. Please use xml:lang literals to express multiple languages. This property can specify multiple comma-separated categories. The order of categories doesn't matter. Please use a separate triple for each category. |
| **[class](#slot-class)** | <sub>0..1</sub> | [AccessClassification](#accessclassification) | Defines the access classification for a calendar component. Inspired by RFC 2445 sec. 4.8.1.3 with the following reservations: this property has limited vocabulary. Possible values are: PUBLIC, PRIVATE and CONFIDENTIAL. The default is PUBLIC. Those values are expressed as instances of the AccessClassification class. The user may create his/her own if necessary. |
| **[created](#slot-created)** | <sub>0..1</sub> | datetime | This property specifies the date and time that the calendar information was created by the calendar user agent in the calendar store. Note: This is analogous to the creation date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.1. Note that this property is a subproperty of nie:created. The domain of nie:created is nie:DataObject. It is not a superclass of UnionOf_Vevent_Vjournal_Vtodo, but since that union is conceived as an 'abstract' class, and in real-life all resources referenced by this property will also be DataObjects, than this shouldn't cause too much of a problem. Note that RFC allows ONLY UTC time values for this property. |
| **[exrule](#slot-exrule)** | <sub>0..\*</sub> | [RecurrenceRule](#recurrencerule) | This property defines a rule or repeating pattern for an exception to a recurrence set. Inspired by RFC 2445 sec. 4.8.5.2. |
| **[ncalRelation](#slot-ncalrelation)** | <sub>0..\*</sub> | string | A common superproperty for all types of ncal relations. It is not to be used directly. |
| **[relatedToChild](#slot-relatedtochild)** | <sub>0..\*</sub> | string | The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with RELTYPE=CHILD parameter. |
| **[relatedToParent](#slot-relatedtoparent)** | <sub>0..\*</sub> | string | The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided that it is more natural to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with no RELTYPE parameter (the default value is PARENT), or with explicit RELTYPE=PARENT parameter. |
| **[relatedToSibling](#slot-relatedtosibling)** | <sub>0..\*</sub> | string | The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided that it is more natural to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with RELTYPE=SIBLING parameter. |
| **[sequence](#slot-sequence)** | <sub>0..1</sub> | integer | This property defines the revision sequence number of the calendar component within a sequence of revisions. Inspired by RFC 2445 sec. 4.8.7.4 |
| **Inherited from:&nbsp;[UnionOfEventTodo](#unionofeventtodo)** |  |  |  |
| **[geo](#slot-geo)** | <sub>0..1</sub> | [Resource](#resource) | This property specifies information related to the global position for the activity specified by a calendar component. Inspired by RFC 2445 sec. 4.8.1.6 |
| **[hasAlarm](#slot-hasalarm)** | <sub>0..\*</sub> | [CalendarDataObject](#calendardataobject) | Links an event or a todo with a DataObject that can be interpreted as an alarm. This property has no direct equivalent in the RFC 2445. It has been provided to express this relation. |
| **[location](#slot-location)** | <sub>0..1</sub> | string | Defines the intended venue for the activity defined by a calendar component. Inspired by RFC 2445 sec 4.8.1.7 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the locationAltRep property. |
| **[locationAltRep](#slot-locationaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the event or todo location. Introduced to cover the ALTREP parameter of the LOCATION property. See documentation of ncal:location for details. |
| **[priority](#slot-priority)** | <sub>0..1</sub> | integer | The property defines the relative priority for a calendar component. Inspired by RFC 2445 sec. 4.8.1.9 |
| **[resources](#slot-resources)** | <sub>0..\*</sub> | string | Defines the equipment or resources anticipated for an activity specified by a calendar entity. Inspired by RFC 2445 sec. 4.8.1.10 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the resourcesAltRep property. This property specifies multiple resources. The order is not important. it is recommended to introduce a separate triple for each resource. |
| **[resourcesAltRep](#slot-resourcesaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the resources needed for an event or todo. Introduced to cover the ALTREP parameter of the resources property. See documentation for ncal:resources for details. |
| **Inherited from:&nbsp;[UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo](#unionoftimezoneobservanceeventfreebusyjournaltimezonetodo)** |  |  |  |
| **[comment](#slot-comment)** | <sub>0..\*</sub> | string | Non-processing information intended to provide a comment to the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the commentAltRep property. |
| **[commentAltRep](#slot-commentaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the comment. Introduced to cover the ALTREP parameter of the COMMENT property. See documentation of ncal:comment for details. |
| **Inherited from:&nbsp;[UnionOfTimezoneObservanceEventFreebusyTimezoneTodo](#unionoftimezoneobservanceeventfreebusytimezonetodo)** |  |  |  |
| **[dtstart](#slot-dtstart)** | <sub>0..1</sub> | [NcalDateTime](#ncaldatetime) | This property specifies when the calendar component begins. Inspired by RFC 2445 sec. 4.8.2.4 |
| **Inherited from:&nbsp;[UnionOfTimezoneObservanceEventJournalTimezoneTodo](#unionoftimezoneobservanceeventjournaltimezonetodo)** |  |  |  |
| **[rdate](#slot-rdate)** | <sub>0..\*</sub> | [NcalTimeEntity](#ncaltimeentity) | This property defines the list of date/times for a recurrence set. Inspired by RFC 2445 sec. 4.8.5.3. Note that RFC allows both DATE, DATE-TIME and PERIOD values for this property. That's why the range has been set to NcalTimeEntity. |
| **[rrule](#slot-rrule)** | <sub>0..\*</sub> | [RecurrenceRule](#recurrencerule) | This property defines a rule or repeating pattern for recurring events, to-dos, or time zone definitions. sec. 4.8.5.4 |
| **Inherited from:&nbsp;[UnionOfAlarmEventFreebusyJournalTodo](#unionofalarmeventfreebusyjournaltodo)** |  |  |  |
| **[attendee](#slot-attendee)** | <sub>0..\*</sub> | [Attendee](#attendee) | The property defines an "Attendee" within a calendar component. Inspired by RFC 2445 sec. 4.8.4.1. Originally this property accepted many parameters. The Attendee class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. The RFC stated that whenever this property is attached to a Valarm instance, the Attendee cannot have any parameters apart from involvedContact. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [UnionOfAlarmEventFreebusyJournalTodo](#unionofalarmeventfreebusyjournaltodo) ([ncal:UnionOfAlarmEventFreebusyJournalTodo](https://w3id.org/semanticdesktop/ncal#UnionOfAlarmEventFreebusyJournalTodo))
     * [UnionParentClass](#unionparentclass) - The source gives no description. ([ncal:UnionParentClass](https://w3id.org/semanticdesktop/ncal#UnionParentClass))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Uses

 *  mixin: [UnionOfAlarmEventFreebusyTodo](#unionofalarmeventfreebusytodo)
 *  mixin: [UnionOfAlarmEventJournalTodo](#unionofalarmeventjournaltodo)
 *  mixin: [UnionOfAlarmEventTodo](#unionofalarmeventtodo)
 *  mixin: [UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo)
 *  mixin: [UnionOfEventJournalTimezoneTodo](#unionofeventjournaltimezonetodo)
 *  mixin: [UnionOfEventJournalTodo](#unionofeventjournaltodo)
 *  mixin: [UnionOfEventTodo](#unionofeventtodo)
 *  mixin: [UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo](#unionoftimezoneobservanceeventfreebusyjournaltimezonetodo)
 *  mixin: [UnionOfTimezoneObservanceEventFreebusyTimezoneTodo](#unionoftimezoneobservanceeventfreebusytimezonetodo)
 *  mixin: [UnionOfTimezoneObservanceEventJournalTimezoneTodo](#unionoftimezoneobservanceeventjournaltimezonetodo)




### TodoStatus

A status of a calendar entity. This class has been introduced to express
the limited set of values for the ncal:status property. The user may
use the instances provided with this ontology or create his/her own.
See the documentation for ncal:todoStatus for details.

URI: [ncal:TodoStatus](https://w3id.org/semanticdesktop/ncal#TodoStatus)

Exact mappings: [legacy_ncal:TodoStatus](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#TodoStatus)

![class_todostatus_erd](images/class_todostatus_erd.svg#only-light)![class_todostatus_erd_dark](images/class_todostatus_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[Todo](#todo)** : todoStatus  <sub>0..1</sub> 




### Trigger

An alarm trigger. This class has been created to serve as the range of ncal:trigger property. See the documentation for ncal:trigger for more details.

URI: [ncal:Trigger](https://w3id.org/semanticdesktop/ncal#Trigger)

Exact mappings: [legacy_ncal:Trigger](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#Trigger)

![class_trigger_erd](images/class_trigger_erd.svg#only-light)![class_trigger_erd_dark](images/class_trigger_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[related](#slot-related)** | <sub>0..\*</sub> | [TriggerRelation](#triggerrelation) | To specify the relationship of the alarm trigger with respect to the start or end of the calendar component. Inspired by RFC 2445 4.2.14. The RFC has specified two possible values for this property ('START' and 'END') they have been expressed as instances of the TriggerRelation class. |
| **[triggerDateTime](#slot-triggerdatetime)** | <sub>0..1</sub> | datetime | The exact date and time of the trigger. This property has been created to express the VALUE=DATE, and VALUE=DATE-TIME parameters of the TRIGGER property. See the documentation for ncal:trigger for more details |
| **[triggerDuration](#slot-triggerduration)** | <sub>0..1</sub> | xsdDuration | The duration of a trigger. This property has been created to express the VALUE=DURATION parameter of the TRIGGER property. See documentation for ncal:trigger for more details. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[UnionOfAlarmEventTodo](#unionofalarmeventtodo)** : trigger  <sub>0..\*</sub> 




### TriggerRelation

The relation between the trigger and its parent calendar component. This class has been introduced to express the limited vocabulary for the ncal:related property. See the documentation for ncal:related for more details.

URI: [ncal:TriggerRelation](https://w3id.org/semanticdesktop/ncal#TriggerRelation)

Exact mappings: [legacy_ncal:TriggerRelation](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#TriggerRelation)

![class_triggerrelation_erd](images/class_triggerrelation_erd.svg#only-light)![class_triggerrelation_erd_dark](images/class_triggerrelation_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[Trigger](#trigger)** : related  <sub>0..\*</sub> 




### UnionOfAlarmEventFreebusyJournalTodo

The source gives no description.

URI: [ncal:UnionOfAlarmEventFreebusyJournalTodo](https://w3id.org/semanticdesktop/ncal#UnionOfAlarmEventFreebusyJournalTodo)

Exact mappings: [legacy_ncal:UnionOfAlarmEventFreebusyJournalTodo](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#UnionOfAlarmEventFreebusyJournalTodo)

![class_unionofalarmeventfreebusyjournaltodo_erd](images/class_unionofalarmeventfreebusyjournaltodo_erd.svg#only-light)![class_unionofalarmeventfreebusyjournaltodo_erd_dark](images/class_unionofalarmeventfreebusyjournaltodo_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[attendee](#slot-attendee)** | <sub>0..\*</sub> | [Attendee](#attendee) | The property defines an "Attendee" within a calendar component. Inspired by RFC 2445 sec. 4.8.4.1. Originally this property accepted many parameters. The Attendee class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. The RFC stated that whenever this property is attached to a Valarm instance, the Attendee cannot have any parameters apart from involvedContact. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [UnionParentClass](#unionparentclass) - The source gives no description. ([ncal:UnionParentClass](https://w3id.org/semanticdesktop/ncal#UnionParentClass))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [Alarm](#alarm) - Provide a grouping of component properties that define an alarm.
 * [Event](#event) - Provide a grouping of component properties that describe an event.
 * [Freebusy](#freebusy) - Provide a grouping of component properties that describe either a request for free/busy time, describe a response to a request for free/busy time or describe a published set of busy time.
 * [Journal](#journal) - Provide a grouping of component properties that describe a journal entry.
 * [Todo](#todo) - Provide a grouping of calendar properties that describe a to-do.




### UnionOfAlarmEventFreebusyTodo

The source gives no description.

URI: [ncal:UnionOfAlarmEventFreebusyTodo](https://w3id.org/semanticdesktop/ncal#UnionOfAlarmEventFreebusyTodo)

Exact mappings: [legacy_ncal:UnionOfAlarmEventFreebusyTodo](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#UnionOfAlarmEventFreebusyTodo)


#### Local class diagram

![class_unionofalarmeventfreebusytodo_local](images/class_unionofalarmeventfreebusytodo_local.svg#only-light)![class_unionofalarmeventfreebusytodo_local_dark](images/class_unionofalarmeventfreebusytodo_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[duration](#slot-duration)** | <sub>0..1</sub> | xsdDuration | The property specifies a positive duration of time. Inspired by RFC 2445 sec. 4.8.2.5 |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [UnionParentClass](#unionparentclass) - The source gives no description. ([ncal:UnionParentClass](https://w3id.org/semanticdesktop/ncal#UnionParentClass))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Used as mixin by

 * [Alarm](#alarm) - Provide a grouping of component properties that define an alarm.
 * [Event](#event) - Provide a grouping of component properties that describe an event.
 * [Freebusy](#freebusy) - Provide a grouping of component properties that describe either a request for free/busy time, describe a response to a request for free/busy time or describe a published set of busy time.
 * [Todo](#todo) - Provide a grouping of calendar properties that describe a to-do.




### UnionOfAlarmEventJournalTodo

The source gives no description.

URI: [ncal:UnionOfAlarmEventJournalTodo](https://w3id.org/semanticdesktop/ncal#UnionOfAlarmEventJournalTodo)

Exact mappings: [legacy_ncal:UnionOfAlarmEventJournalTodo](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#UnionOfAlarmEventJournalTodo)

![class_unionofalarmeventjournaltodo_erd](images/class_unionofalarmeventjournaltodo_erd.svg#only-light)![class_unionofalarmeventjournaltodo_erd_dark](images/class_unionofalarmeventjournaltodo_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[description](#slot-description)** | <sub>0..\*</sub> | string | A more complete description of the calendar component, than that provided by the ncal:summary property.Inspired by RFC 2445 sec. 4.8.1.5 with following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the descriptionAltRep property. |
| **[attach](#slot-attach)** | <sub>0..\*</sub> | [Attachment](#attachment) | The property provides the capability to associate a document object with a calendar component. Defined in the RFC 2445 sec. 4.8.1.1 |
| **[descriptionAltRep](#slot-descriptionaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the calendar entity description. Introduced to cover the ALTREP parameter of the DESCRIPTION property. See documentation of ncal:description for details. |
| **[summary](#slot-summary)** | <sub>0..\*</sub> | string | Defines a short summary or subject for the calendar component. Inspired by RFC 2445 sec 4.8.1.12 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the summaryAltRep property. |
| **[summaryAltRep](#slot-summaryaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the comment. Introduced to cover the ALTREP parameter of the SUMMARY property. See documentation of ncal:summary for details. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [UnionParentClass](#unionparentclass) - The source gives no description. ([ncal:UnionParentClass](https://w3id.org/semanticdesktop/ncal#UnionParentClass))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Used as mixin by

 * [Alarm](#alarm) - Provide a grouping of component properties that define an alarm.
 * [Event](#event) - Provide a grouping of component properties that describe an event.
 * [Journal](#journal) - Provide a grouping of component properties that describe a journal entry.
 * [Todo](#todo) - Provide a grouping of calendar properties that describe a to-do.




### UnionOfAlarmEventTodo

The source gives no description.

URI: [ncal:UnionOfAlarmEventTodo](https://w3id.org/semanticdesktop/ncal#UnionOfAlarmEventTodo)

Exact mappings: [legacy_ncal:UnionOfAlarmEventTodo](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#UnionOfAlarmEventTodo)

![class_unionofalarmeventtodo_erd](images/class_unionofalarmeventtodo_erd.svg#only-light)![class_unionofalarmeventtodo_erd_dark](images/class_unionofalarmeventtodo_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[trigger](#slot-trigger)** | <sub>0..\*</sub> | [Trigger](#trigger) | This property specifies when an alarm will trigger. Inspired by RFC 2445 sec. 4.8.6.3 Originally the value of this property could accept two types : duration and date-time. To express this fact a Trigger class has been introduced. It also has a related property to account for the RELATED parameter. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [UnionParentClass](#unionparentclass) - The source gives no description. ([ncal:UnionParentClass](https://w3id.org/semanticdesktop/ncal#UnionParentClass))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Used as mixin by

 * [Alarm](#alarm) - Provide a grouping of component properties that define an alarm.
 * [Event](#event) - Provide a grouping of component properties that describe an event.
 * [Todo](#todo) - Provide a grouping of calendar properties that describe a to-do.




### UnionOfEventFreebusy

The source gives no description.

URI: [ncal:UnionOfEventFreebusy](https://w3id.org/semanticdesktop/ncal#UnionOfEventFreebusy)

Exact mappings: [legacy_ncal:UnionOfEventFreebusy](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#UnionOfEventFreebusy)

![class_unionofeventfreebusy_erd](images/class_unionofeventfreebusy_erd.svg#only-light)![class_unionofeventfreebusy_erd_dark](images/class_unionofeventfreebusy_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[dtend](#slot-dtend)** | <sub>0..1</sub> | [NcalDateTime](#ncaldatetime) | This property specifies the date and time that a calendar component ends. Inspired by RFC 2445 sec. 4.8.2.2 |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [UnionParentClass](#unionparentclass) - The source gives no description. ([ncal:UnionParentClass](https://w3id.org/semanticdesktop/ncal#UnionParentClass))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Used as mixin by

 * [Event](#event) - Provide a grouping of component properties that describe an event.
 * [Freebusy](#freebusy) - Provide a grouping of component properties that describe either a request for free/busy time, describe a response to a request for free/busy time or describe a published set of busy time.




### UnionOfEventFreebusyJournalTodo

The source gives no description.

URI: [ncal:UnionOfEventFreebusyJournalTodo](https://w3id.org/semanticdesktop/ncal#UnionOfEventFreebusyJournalTodo)

Exact mappings: [legacy_ncal:UnionOfEventFreebusyJournalTodo](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#UnionOfEventFreebusyJournalTodo)

![class_unionofeventfreebusyjournaltodo_erd](images/class_unionofeventfreebusyjournaltodo_erd.svg#only-light)![class_unionofeventfreebusyjournaltodo_erd_dark](images/class_unionofeventfreebusyjournaltodo_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[contact](#slot-contact)** | <sub>0..\*</sub> | string | The property is used to represent contact information or alternately a reference to contact information associated with the calendar component. Inspired by RFC 2445 sec. 4.8.4.2 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the contactAltRep property.RFC doesn't define any format for the string. |
| **[contactAltRep](#slot-contactaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the contact property. Introduced to cover the ALTREP parameter of the CONTACT property. See documentation of ncal:contact for details. |
| **[dtstamp](#slot-dtstamp)** | <sub>0..1</sub> | datetime | The property indicates the date/time that the instance of the iCalendar object was created. Inspired by RFC 2445 sec. 4.8.7.1. Note that the RFC allows ONLY UTC values for this property. |
| **[organizer](#slot-organizer)** | <sub>0..\*</sub> | [Organizer](#organizer) | The property defines the organizer for a calendar component. Inspired by RFC 2445 sec. 4.8.4.3. Originally this property accepted many parameters. The Organizer class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. |
| **[requestStatus](#slot-requeststatus)** | <sub>0..1</sub> | [RequestStatus](#requeststatus) | This property defines the status code returned for a scheduling request. Inspired by RFC 2445 sec. 4.8.8.2. Original value of this property was a four-element structure. The RequestStatus class has been introduced to express it. In RFC 2445 this property could have the LANGUAGE parameter. This has been discarded in this ontology. Use xml:lang literals to express it if necessary. |
| **[uid](#slot-uid)** | <sub>0..1</sub> | string | This property defines the persistent, globally unique identifier for the calendar component. Inspired by the RFC 2445 sec 4.8.4.7 |
| **[url](#slot-url)** | <sub>0..1</sub> | [Resource](#resource) | This property defines a Uniform Resource Locator (URL) associated with the iCalendar object. Inspired by the RFC 2445 sec. 4.8.4.6. Original range had been specified as URI. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [UnionParentClass](#unionparentclass) - The source gives no description. ([ncal:UnionParentClass](https://w3id.org/semanticdesktop/ncal#UnionParentClass))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Used as mixin by

 * [Event](#event) - Provide a grouping of component properties that describe an event.
 * [Freebusy](#freebusy) - Provide a grouping of component properties that describe either a request for free/busy time, describe a response to a request for free/busy time or describe a published set of busy time.
 * [Journal](#journal) - Provide a grouping of component properties that describe a journal entry.
 * [Todo](#todo) - Provide a grouping of calendar properties that describe a to-do.




### UnionOfEventJournalTimezoneTodo

The source gives no description.

URI: [ncal:UnionOfEventJournalTimezoneTodo](https://w3id.org/semanticdesktop/ncal#UnionOfEventJournalTimezoneTodo)

Exact mappings: [legacy_ncal:UnionOfEventJournalTimezoneTodo](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#UnionOfEventJournalTimezoneTodo)

![class_unionofeventjournaltimezonetodo_erd](images/class_unionofeventjournaltimezonetodo_erd.svg#only-light)![class_unionofeventjournaltimezonetodo_erd_dark](images/class_unionofeventjournaltimezonetodo_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[exdate](#slot-exdate)** | <sub>0..\*</sub> | [NcalDateTime](#ncaldatetime) | This property defines the list of date/time exceptions for a recurring calendar component. Inspired by RFC 2445 sec. 4.8.5.1 |
| **[lastModified](#slot-lastmodified)** | <sub>0..1</sub> | datetime | The property specifies the date and time that the information associated with the calendar component was last revised in the calendar store. Note: This is analogous to the modification date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.3. Note that the RFC allows ONLY UTC time values for this property. |
| **[recurrenceId](#slot-recurrenceid)** | <sub>0..1</sub> | [RecurrenceIdentifier](#recurrenceidentifier) | This property is used in conjunction with the "UID" and "SEQUENCE" property to identify a specific instance of a recurring "VEVENT", "VTODO" or "VJOURNAL" calendar component. The property value is the effective value of the "DTSTART" property of the recurrence instance. Inspired by the RFC 2445 sec. 4.8.4.4 |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [UnionParentClass](#unionparentclass) - The source gives no description. ([ncal:UnionParentClass](https://w3id.org/semanticdesktop/ncal#UnionParentClass))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [Timezone](#timezone) - Provide a grouping of component properties that defines a time zone.

#### Used as mixin by

 * [Event](#event) - Provide a grouping of component properties that describe an event.
 * [Journal](#journal) - Provide a grouping of component properties that describe a journal entry.
 * [Todo](#todo) - Provide a grouping of calendar properties that describe a to-do.




### UnionOfEventJournalTodo

The source gives no description.

URI: [ncal:UnionOfEventJournalTodo](https://w3id.org/semanticdesktop/ncal#UnionOfEventJournalTodo)

Exact mappings: [legacy_ncal:UnionOfEventJournalTodo](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#UnionOfEventJournalTodo)

![class_unionofeventjournaltodo_erd](images/class_unionofeventjournaltodo_erd.svg#only-light)![class_unionofeventjournaltodo_erd_dark](images/class_unionofeventjournaltodo_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[categories](#slot-categories)** | <sub>0..\*</sub> | string | Categories for a calendar component. Inspired by RFC 2445 sec 4.8.1.2 with the following reservations: The LANGUAGE parameter has been discarded. Please use xml:lang literals to express multiple languages. This property can specify multiple comma-separated categories. The order of categories doesn't matter. Please use a separate triple for each category. |
| **[class](#slot-class)** | <sub>0..1</sub> | [AccessClassification](#accessclassification) | Defines the access classification for a calendar component. Inspired by RFC 2445 sec. 4.8.1.3 with the following reservations: this property has limited vocabulary. Possible values are: PUBLIC, PRIVATE and CONFIDENTIAL. The default is PUBLIC. Those values are expressed as instances of the AccessClassification class. The user may create his/her own if necessary. |
| **[created](#slot-created)** | <sub>0..1</sub> | datetime | This property specifies the date and time that the calendar information was created by the calendar user agent in the calendar store. Note: This is analogous to the creation date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.1. Note that this property is a subproperty of nie:created. The domain of nie:created is nie:DataObject. It is not a superclass of UnionOf_Vevent_Vjournal_Vtodo, but since that union is conceived as an 'abstract' class, and in real-life all resources referenced by this property will also be DataObjects, than this shouldn't cause too much of a problem. Note that RFC allows ONLY UTC time values for this property. |
| **[exrule](#slot-exrule)** | <sub>0..\*</sub> | [RecurrenceRule](#recurrencerule) | This property defines a rule or repeating pattern for an exception to a recurrence set. Inspired by RFC 2445 sec. 4.8.5.2. |
| **[ncalRelation](#slot-ncalrelation)** | <sub>0..\*</sub> | string | A common superproperty for all types of ncal relations. It is not to be used directly. |
| **[relatedToChild](#slot-relatedtochild)** | <sub>0..\*</sub> | string | The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with RELTYPE=CHILD parameter. |
| **[relatedToParent](#slot-relatedtoparent)** | <sub>0..\*</sub> | string | The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided that it is more natural to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with no RELTYPE parameter (the default value is PARENT), or with explicit RELTYPE=PARENT parameter. |
| **[relatedToSibling](#slot-relatedtosibling)** | <sub>0..\*</sub> | string | The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided that it is more natural to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with RELTYPE=SIBLING parameter. |
| **[sequence](#slot-sequence)** | <sub>0..1</sub> | integer | This property defines the revision sequence number of the calendar component within a sequence of revisions. Inspired by RFC 2445 sec. 4.8.7.4 |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [UnionParentClass](#unionparentclass) - The source gives no description. ([ncal:UnionParentClass](https://w3id.org/semanticdesktop/ncal#UnionParentClass))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Used as mixin by

 * [Event](#event) - Provide a grouping of component properties that describe an event.
 * [Journal](#journal) - Provide a grouping of component properties that describe a journal entry.
 * [Todo](#todo) - Provide a grouping of calendar properties that describe a to-do.




### UnionOfEventTodo

The source gives no description.

URI: [ncal:UnionOfEventTodo](https://w3id.org/semanticdesktop/ncal#UnionOfEventTodo)

Exact mappings: [legacy_ncal:UnionOfEventTodo](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#UnionOfEventTodo)

![class_unionofeventtodo_erd](images/class_unionofeventtodo_erd.svg#only-light)![class_unionofeventtodo_erd_dark](images/class_unionofeventtodo_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[geo](#slot-geo)** | <sub>0..1</sub> | [Resource](#resource) | This property specifies information related to the global position for the activity specified by a calendar component. Inspired by RFC 2445 sec. 4.8.1.6 |
| **[hasAlarm](#slot-hasalarm)** | <sub>0..\*</sub> | [CalendarDataObject](#calendardataobject) | Links an event or a todo with a DataObject that can be interpreted as an alarm. This property has no direct equivalent in the RFC 2445. It has been provided to express this relation. |
| **[location](#slot-location)** | <sub>0..1</sub> | string | Defines the intended venue for the activity defined by a calendar component. Inspired by RFC 2445 sec 4.8.1.7 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the locationAltRep property. |
| **[locationAltRep](#slot-locationaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the event or todo location. Introduced to cover the ALTREP parameter of the LOCATION property. See documentation of ncal:location for details. |
| **[priority](#slot-priority)** | <sub>0..1</sub> | integer | The property defines the relative priority for a calendar component. Inspired by RFC 2445 sec. 4.8.1.9 |
| **[resources](#slot-resources)** | <sub>0..\*</sub> | string | Defines the equipment or resources anticipated for an activity specified by a calendar entity. Inspired by RFC 2445 sec. 4.8.1.10 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the resourcesAltRep property. This property specifies multiple resources. The order is not important. it is recommended to introduce a separate triple for each resource. |
| **[resourcesAltRep](#slot-resourcesaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the resources needed for an event or todo. Introduced to cover the ALTREP parameter of the resources property. See documentation for ncal:resources for details. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [UnionParentClass](#unionparentclass) - The source gives no description. ([ncal:UnionParentClass](https://w3id.org/semanticdesktop/ncal#UnionParentClass))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Used as mixin by

 * [Event](#event) - Provide a grouping of component properties that describe an event.
 * [Todo](#todo) - Provide a grouping of calendar properties that describe a to-do.




### UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo

The source gives no description.

URI: [ncal:UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo](https://w3id.org/semanticdesktop/ncal#UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo)

Exact mappings: [legacy_ncal:UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo)

![class_unionoftimezoneobservanceeventfreebusyjournaltimezonetodo_erd](images/class_unionoftimezoneobservanceeventfreebusyjournaltimezonetodo_erd.svg#only-light)![class_unionoftimezoneobservanceeventfreebusyjournaltimezonetodo_erd_dark](images/class_unionoftimezoneobservanceeventfreebusyjournaltimezonetodo_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[comment](#slot-comment)** | <sub>0..\*</sub> | string | Non-processing information intended to provide a comment to the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the commentAltRep property. |
| **[commentAltRep](#slot-commentaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the comment. Introduced to cover the ALTREP parameter of the COMMENT property. See documentation of ncal:comment for details. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [UnionParentClass](#unionparentclass) - The source gives no description. ([ncal:UnionParentClass](https://w3id.org/semanticdesktop/ncal#UnionParentClass))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [TimezoneObservance](#timezoneobservance)

#### Used as mixin by

 * [Event](#event) - Provide a grouping of component properties that describe an event.
 * [Freebusy](#freebusy) - Provide a grouping of component properties that describe either a request for free/busy time, describe a response to a request for free/busy time or describe a published set of busy time.
 * [Journal](#journal) - Provide a grouping of component properties that describe a journal entry.
 * [Timezone](#timezone) - Provide a grouping of component properties that defines a time zone.
 * [Todo](#todo) - Provide a grouping of calendar properties that describe a to-do.




### UnionOfTimezoneObservanceEventFreebusyTimezoneTodo

The source gives no description.

URI: [ncal:UnionOfTimezoneObservanceEventFreebusyTimezoneTodo](https://w3id.org/semanticdesktop/ncal#UnionOfTimezoneObservanceEventFreebusyTimezoneTodo)

Exact mappings: [legacy_ncal:UnionOfTimezoneObservanceEventFreebusyTimezoneTodo](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#UnionOfTimezoneObservanceEventFreebusyTimezoneTodo)

![class_unionoftimezoneobservanceeventfreebusytimezonetodo_erd](images/class_unionoftimezoneobservanceeventfreebusytimezonetodo_erd.svg#only-light)![class_unionoftimezoneobservanceeventfreebusytimezonetodo_erd_dark](images/class_unionoftimezoneobservanceeventfreebusytimezonetodo_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[dtstart](#slot-dtstart)** | <sub>0..1</sub> | [NcalDateTime](#ncaldatetime) | This property specifies when the calendar component begins. Inspired by RFC 2445 sec. 4.8.2.4 |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [UnionParentClass](#unionparentclass) - The source gives no description. ([ncal:UnionParentClass](https://w3id.org/semanticdesktop/ncal#UnionParentClass))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Used as mixin by

 * [Event](#event) - Provide a grouping of component properties that describe an event.
 * [Freebusy](#freebusy) - Provide a grouping of component properties that describe either a request for free/busy time, describe a response to a request for free/busy time or describe a published set of busy time.
 * [Timezone](#timezone) - Provide a grouping of component properties that defines a time zone.
 * [TimezoneObservance](#timezoneobservance)
 * [Todo](#todo) - Provide a grouping of calendar properties that describe a to-do.




### UnionOfTimezoneObservanceEventJournalTimezoneTodo

The source gives no description.

URI: [ncal:UnionOfTimezoneObservanceEventJournalTimezoneTodo](https://w3id.org/semanticdesktop/ncal#UnionOfTimezoneObservanceEventJournalTimezoneTodo)

Exact mappings: [legacy_ncal:UnionOfTimezoneObservanceEventJournalTimezoneTodo](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#UnionOfTimezoneObservanceEventJournalTimezoneTodo)

![class_unionoftimezoneobservanceeventjournaltimezonetodo_erd](images/class_unionoftimezoneobservanceeventjournaltimezonetodo_erd.svg#only-light)![class_unionoftimezoneobservanceeventjournaltimezonetodo_erd_dark](images/class_unionoftimezoneobservanceeventjournaltimezonetodo_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[rdate](#slot-rdate)** | <sub>0..\*</sub> | [NcalTimeEntity](#ncaltimeentity) | This property defines the list of date/times for a recurrence set. Inspired by RFC 2445 sec. 4.8.5.3. Note that RFC allows both DATE, DATE-TIME and PERIOD values for this property. That's why the range has been set to NcalTimeEntity. |
| **[rrule](#slot-rrule)** | <sub>0..\*</sub> | [RecurrenceRule](#recurrencerule) | This property defines a rule or repeating pattern for recurring events, to-dos, or time zone definitions. sec. 4.8.5.4 |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [UnionParentClass](#unionparentclass) - The source gives no description. ([ncal:UnionParentClass](https://w3id.org/semanticdesktop/ncal#UnionParentClass))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Used as mixin by

 * [Event](#event) - Provide a grouping of component properties that describe an event.
 * [Journal](#journal) - Provide a grouping of component properties that describe a journal entry.
 * [Timezone](#timezone) - Provide a grouping of component properties that defines a time zone.
 * [TimezoneObservance](#timezoneobservance)
 * [Todo](#todo) - Provide a grouping of calendar properties that describe a to-do.




### UnionParentClass

The source gives no description.

URI: [ncal:UnionParentClass](https://w3id.org/semanticdesktop/ncal#UnionParentClass)

Exact mappings: [legacy_ncal:UnionParentClass](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#UnionParentClass)


#### Local class diagram

![class_unionparentclass_local](images/class_unionparentclass_local.svg#only-light)![class_unionparentclass_local_dark](images/class_unionparentclass_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [UnionOfAlarmEventFreebusyJournalTodo](#unionofalarmeventfreebusyjournaltodo)
 * [UnionOfAlarmEventFreebusyTodo](#unionofalarmeventfreebusytodo)
 * [UnionOfAlarmEventJournalTodo](#unionofalarmeventjournaltodo)
 * [UnionOfAlarmEventTodo](#unionofalarmeventtodo)
 * [UnionOfEventFreebusy](#unionofeventfreebusy)
 * [UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo)
 * [UnionOfEventJournalTimezoneTodo](#unionofeventjournaltimezonetodo)
 * [UnionOfEventJournalTodo](#unionofeventjournaltodo)
 * [UnionOfEventTodo](#unionofeventtodo)
 * [UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo](#unionoftimezoneobservanceeventfreebusyjournaltimezonetodo)
 * [UnionOfTimezoneObservanceEventFreebusyTimezoneTodo](#unionoftimezoneobservanceeventfreebusytimezonetodo)
 * [UnionOfTimezoneObservanceEventJournalTimezoneTodo](#unionoftimezoneobservanceeventjournaltimezonetodo)




### Weekday

Day of the week. This class has been created to provide the limited vocabulary for ncal:byday property. See the documentation for ncal:byday for details.

URI: [ncal:Weekday](https://w3id.org/semanticdesktop/ncal#Weekday)

Exact mappings: [legacy_ncal:Weekday](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#Weekday)

![class_weekday_erd](images/class_weekday_erd.svg#only-light)![class_weekday_erd_dark](images/class_weekday_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[BydayRulePart](#bydayrulepart)** : bydayWeekday  <sub>0..\*</sub> 
 *  **[RecurrenceRule](#recurrencerule)** : wkst  <sub>0..1</sub> 




### AccessClassificationEnum

Individuals of the class AccessClassification.

URI: [ncal:AccessClassificationEnum](https://w3id.org/semanticdesktop/ncal#AccessClassificationEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| confidentialClassification | ncal:confidentialClassification | The source gives no description. |
| privateClassification | ncal:privateClassification | The source gives no description. |
| publicClassification | ncal:publicClassification | The source gives no description. |

### AlarmActionEnum

Individuals of the class AlarmAction.

URI: [ncal:AlarmActionEnum](https://w3id.org/semanticdesktop/ncal#AlarmActionEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| audioAction | ncal:audioAction | The source gives no description. |
| displayAction | ncal:displayAction | The source gives no description. |
| emailAction | ncal:emailAction | The source gives no description. |
| procedureAction | ncal:procedureAction | The source gives no description. |

### AttachmentEncodingEnum

Individuals of the class AttachmentEncoding.

URI: [ncal:AttachmentEncodingEnum](https://w3id.org/semanticdesktop/ncal#AttachmentEncodingEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| _8bitEncoding | ncal:_8bitEncoding | The source gives no description. |
| base64Encoding | ncal:base64Encoding | The source gives no description. |

### AttendeeRoleEnum

Individuals of the class AttendeeRole.

URI: [ncal:AttendeeRoleEnum](https://w3id.org/semanticdesktop/ncal#AttendeeRoleEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| chairRole | ncal:chairRole | The source gives no description. |
| nonParticipantRole | ncal:nonParticipantRole | The source gives no description. |
| optParticipantRole | ncal:optParticipantRole | The source gives no description. |
| reqParticipantRole | ncal:reqParticipantRole | The source gives no description. |

### CalendarScaleEnum

Individuals of the class CalendarScale.

URI: [ncal:CalendarScaleEnum](https://w3id.org/semanticdesktop/ncal#CalendarScaleEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| gregorianCalendarScale | ncal:gregorianCalendarScale | The source gives no description. |

### CalendarUserTypeEnum

Individuals of the class CalendarUserType.

URI: [ncal:CalendarUserTypeEnum](https://w3id.org/semanticdesktop/ncal#CalendarUserTypeEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| groupUserType | ncal:groupUserType | The source gives no description. |
| individualUserType | ncal:individualUserType | The source gives no description. |
| resourceUserType | ncal:resourceUserType | The source gives no description. |
| roomUserType | ncal:roomUserType | The source gives no description. |
| unknownUserType | ncal:unknownUserType | The source gives no description. |

### EventStatusEnum

Individuals of the class EventStatus.

URI: [ncal:EventStatusEnum](https://w3id.org/semanticdesktop/ncal#EventStatusEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| cancelledEventStatus | ncal:cancelledEventStatus | The source gives no description. |
| confirmedStatus | ncal:confirmedStatus | The source gives no description. |
| tentativeStatus | ncal:tentativeStatus | The source gives no description. |

### FreebusyTypeEnum

Individuals of the class FreebusyType.

URI: [ncal:FreebusyTypeEnum](https://w3id.org/semanticdesktop/ncal#FreebusyTypeEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| busyFreebusyType | ncal:busyFreebusyType | The source gives no description. |
| busyTentativeFreebusyType | ncal:busyTentativeFreebusyType | The source gives no description. |
| busyUnavailableFreebusyType | ncal:busyUnavailableFreebusyType | The source gives no description. |
| freeFreebusyType | ncal:freeFreebusyType | The source gives no description. |

### JournalStatusEnum

Individuals of the class JournalStatus.

URI: [ncal:JournalStatusEnum](https://w3id.org/semanticdesktop/ncal#JournalStatusEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| cancelledJournalStatus | ncal:cancelledJournalStatus | The source gives no description. |
| draftStatus | ncal:draftStatus | The source gives no description. |
| finalStatus | ncal:finalStatus | The source gives no description. |

### ParticipationStatusEnum

Individuals of the class ParticipationStatus.

URI: [ncal:ParticipationStatusEnum](https://w3id.org/semanticdesktop/ncal#ParticipationStatusEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| acceptedParticipationStatus | ncal:acceptedParticipationStatus | The source gives no description. |
| completedParticipationStatus | ncal:completedParticipationStatus | The source gives no description. |
| declinedParticipationStatus | ncal:declinedParticipationStatus | The source gives no description. |
| delegatedParticipationStatus | ncal:delegatedParticipationStatus | The source gives no description. |
| inProcessParticipationStatus | ncal:inProcessParticipationStatus | The source gives no description. |
| needsActionParticipationStatus | ncal:needsActionParticipationStatus | The source gives no description. |
| tentativeParticipationStatus | ncal:tentativeParticipationStatus | The source gives no description. |

### RecurrenceFrequencyEnum

Individuals of the class RecurrenceFrequency.

URI: [ncal:RecurrenceFrequencyEnum](https://w3id.org/semanticdesktop/ncal#RecurrenceFrequencyEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| daily | ncal:daily | The source gives no description. |
| hourly | ncal:hourly | The source gives no description. |
| minutely | ncal:minutely | The source gives no description. |
| monthly | ncal:monthly | The source gives no description. |
| secondly | ncal:secondly | The source gives no description. |
| weekly | ncal:weekly | The source gives no description. |
| yearly | ncal:yearly | The source gives no description. |

### RecurrenceIdentifierRangeEnum

Individuals of the class RecurrenceIdentifierRange.

URI: [ncal:RecurrenceIdentifierRangeEnum](https://w3id.org/semanticdesktop/ncal#RecurrenceIdentifierRangeEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| thisAndFutureRange | ncal:thisAndFutureRange | The source gives no description. |
| thisAndPriorRange | ncal:thisAndPriorRange | The source gives no description. |

### TimeTransparencyEnum

Individuals of the class TimeTransparency.

URI: [ncal:TimeTransparencyEnum](https://w3id.org/semanticdesktop/ncal#TimeTransparencyEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| opaqueTransparency | ncal:opaqueTransparency | The source gives no description. |
| transparentTransparency | ncal:transparentTransparency | The source gives no description. |

### TodoStatusEnum

Individuals of the class TodoStatus.

URI: [ncal:TodoStatusEnum](https://w3id.org/semanticdesktop/ncal#TodoStatusEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| cancelledTodoStatus | ncal:cancelledTodoStatus | The source gives no description. |
| completedStatus | ncal:completedStatus | The source gives no description. |
| inProcessStatus | ncal:inProcessStatus | The source gives no description. |
| needsActionStatus | ncal:needsActionStatus | The source gives no description. |

### TriggerRelationEnum

Individuals of the class TriggerRelation.

URI: [ncal:TriggerRelationEnum](https://w3id.org/semanticdesktop/ncal#TriggerRelationEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| endTriggerRelation | ncal:endTriggerRelation | The source gives no description. |
| startTriggerRelation | ncal:startTriggerRelation | The source gives no description. |

### WeekdayEnum

Individuals of the class Weekday.

URI: [ncal:WeekdayEnum](https://w3id.org/semanticdesktop/ncal#WeekdayEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| friday | ncal:friday | The source gives no description. |
| monday | ncal:monday | The source gives no description. |
| saturday | ncal:saturday | The source gives no description. |
| sunday | ncal:sunday | The source gives no description. |
| thursday | ncal:thursday | The source gives no description. |
| tuesday | ncal:tuesday | The source gives no description. |
| wednesday | ncal:wednesday | The source gives no description. |

## Slots


### Semantic Desktop base

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="slot-id"></a>**id**<br/>Identifier of a resource.<br/>URI: [base:id](https://w3id.org/semanticdesktop/base#id) | <sub>1..1</sub><br/>uriorcurie | [AccessClassification](#accessclassification), [Alarm](#alarm), [AlarmAction](#alarmaction), [Attachment](#attachment), [AttachmentEncoding](#attachmentencoding), [Attendee](#attendee), [AttendeeOrOrganizer](#attendeeororganizer), [AttendeeRole](#attendeerole), [BydayRulePart](#bydayrulepart), [Calendar](#calendar), [CalendarDataObject](#calendardataobject), [CalendarScale](#calendarscale), [CalendarUserType](#calendarusertype), [Event](#event), [EventStatus](#eventstatus), [Freebusy](#freebusy), [FreebusyPeriod](#freebusyperiod), [FreebusyType](#freebusytype), [Journal](#journal), [JournalStatus](#journalstatus), [NcalDateTime](#ncaldatetime), [NcalPeriod](#ncalperiod), [NcalTimeEntity](#ncaltimeentity), [Organizer](#organizer), [ParticipationStatus](#participationstatus), [RecurrenceFrequency](#recurrencefrequency), [RecurrenceIdentifier](#recurrenceidentifier), [RecurrenceIdentifierRange](#recurrenceidentifierrange), [RecurrenceRule](#recurrencerule), [RequestStatus](#requeststatus), [Resource](#resource), [TimeTransparency](#timetransparency), [Timezone](#timezone), [TimezoneObservance](#timezoneobservance), [Todo](#todo), [TodoStatus](#todostatus), [Trigger](#trigger), [TriggerRelation](#triggerrelation), [UnionOfAlarmEventFreebusyJournalTodo](#unionofalarmeventfreebusyjournaltodo), [UnionOfAlarmEventFreebusyTodo](#unionofalarmeventfreebusytodo), [UnionOfAlarmEventJournalTodo](#unionofalarmeventjournaltodo), [UnionOfAlarmEventTodo](#unionofalarmeventtodo), [UnionOfEventFreebusy](#unionofeventfreebusy), [UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo), [UnionOfEventJournalTimezoneTodo](#unionofeventjournaltimezonetodo), [UnionOfEventJournalTodo](#unionofeventjournaltodo), [UnionOfEventTodo](#unionofeventtodo), [UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo](#unionoftimezoneobservanceeventfreebusyjournaltimezonetodo), [UnionOfTimezoneObservanceEventFreebusyTimezoneTodo](#unionoftimezoneobservanceeventfreebusytimezonetodo), [UnionOfTimezoneObservanceEventJournalTimezoneTodo](#unionoftimezoneobservanceeventjournaltimezonetodo), [UnionParentClass](#unionparentclass), [Weekday](#weekday) |

### NCAL vocabulary

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="slot-description"></a>**description**<br/>A more complete description of the calendar component, than that provided by the ncal:summary property.Inspired by RFC 2445 sec. 4.8.1.5 with following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the descriptionAltRep property.<br/>URI: [ncal:description](https://w3id.org/semanticdesktop/ncal#description)<br/>Exact mappings: [legacy_ncal:description](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#description)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#description](https://w3id.org/semanticdesktop/nie#description) | <sub>0..\*</sub><br/>string | [Alarm](#alarm), [Event](#event), [Journal](#journal), [Todo](#todo), [UnionOfAlarmEventJournalTodo](#unionofalarmeventjournaltodo) |
| <a id="slot-action"></a>**action**<br/>This property defines the action to be invoked when an alarm is triggered. Inspired by RFC 2445 sec 4.8.6.1. Originally this property had a limited set of values. They are expressed as instances of the AlarmAction class.<br/>URI: [ncal:action](https://w3id.org/semanticdesktop/ncal#action)<br/>Exact mappings: [legacy_ncal:action](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#action) | <sub>0..\*</sub><br/>[AlarmAction](#alarmaction) | [Alarm](#alarm) |
| <a id="slot-attach"></a>**attach**<br/>The property provides the capability to associate a document object with a calendar component. Defined in the RFC 2445 sec. 4.8.1.1<br/>URI: [ncal:attach](https://w3id.org/semanticdesktop/ncal#attach)<br/>Exact mappings: [legacy_ncal:attach](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#attach)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#hasPart](https://w3id.org/semanticdesktop/nie#hasPart) | <sub>0..\*</sub><br/>[Attachment](#attachment) | [Alarm](#alarm), [Event](#event), [Journal](#journal), [Todo](#todo), [UnionOfAlarmEventJournalTodo](#unionofalarmeventjournaltodo) |
| <a id="slot-attachmentcontent"></a>**attachmentContent**<br/>The uri of the attachment. Created to express the actual value of the ATTACH property defined in RFC 2445 sec. 4.8.1.1. This property expresses the BINARY datatype of that property. see ncal:attachmentUri for the URI datatype.<br/>URI: [ncal:attachmentContent](https://w3id.org/semanticdesktop/ncal#attachmentContent)<br/>Exact mappings: [legacy_ncal:attachmentContent](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#attachmentContent) | <sub>0..\*</sub><br/>string | [Attachment](#attachment) |
| <a id="slot-attachmenturi"></a>**attachmentUri**<br/>The uri of the attachment. Created to express the actual value of the ATTACH property defined in RFC 2445 sec. 4.8.1.1. This property expresses the default URI datatype of that property. see ncal:attachmentContents for the BINARY datatype.<br/>URI: [ncal:attachmentUri](https://w3id.org/semanticdesktop/ncal#attachmentUri)<br/>Exact mappings: [legacy_ncal:attachmentUri](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#attachmentUri) | <sub>0..1</sub><br/>[Resource](#resource) | [Attachment](#attachment) |
| <a id="slot-attendee"></a>**attendee**<br/>The property defines an "Attendee" within a calendar component. Inspired by RFC 2445 sec. 4.8.4.1. Originally this property accepted many parameters. The Attendee class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. The RFC stated that whenever this property is attached to a Valarm instance, the Attendee cannot have any parameters apart from involvedContact.<br/>URI: [ncal:attendee](https://w3id.org/semanticdesktop/ncal#attendee)<br/>Exact mappings: [legacy_ncal:attendee](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#attendee) | <sub>0..\*</sub><br/>[Attendee](#attendee) | [Alarm](#alarm), [Event](#event), [Freebusy](#freebusy), [Journal](#journal), [Todo](#todo), [UnionOfAlarmEventFreebusyJournalTodo](#unionofalarmeventfreebusyjournaltodo) |
| <a id="slot-byday"></a>**byday**<br/>Weekdays the recurrence should occur. Defined in RFC 2445 sec. 4.3.10<br/>URI: [ncal:byday](https://w3id.org/semanticdesktop/ncal#byday)<br/>Exact mappings: [legacy_ncal:byday](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#byday) | <sub>0..\*</sub><br/>[BydayRulePart](#bydayrulepart) | [RecurrenceRule](#recurrencerule) |
| <a id="slot-bydaymodifier"></a>**bydayModifier**<br/>An integer modifier for the BYDAY rule part. Each BYDAY value can also be preceded by a positive (+n) or negative (-n) integer. If present, this indicates the nth occurrence of the specific day within the MONTHLY or YEARLY RRULE. For example, within a MONTHLY rule, +1MO (or simply 1MO) represents the first Monday within the month, whereas -1MO represents the last Monday of the month. If an integer modifier is not present, it means all days of this type within the specified frequency. For example, within a MONTHLY rule, MO represents all Mondays within the month. Inspired by RFC 2445 sec. 4.3.10<br/>URI: [ncal:bydayModifier](https://w3id.org/semanticdesktop/ncal#bydayModifier)<br/>Exact mappings: [legacy_ncal:bydayModifier](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#bydayModifier) | <sub>0..1</sub><br/>integer | [BydayRulePart](#bydayrulepart) |
| <a id="slot-bydayweekday"></a>**bydayWeekday**<br/>Connects a BydayRulePath with a weekday.<br/>URI: [ncal:bydayWeekday](https://w3id.org/semanticdesktop/ncal#bydayWeekday)<br/>Exact mappings: [legacy_ncal:bydayWeekday](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#bydayWeekday) | <sub>0..\*</sub><br/>[Weekday](#weekday) | [BydayRulePart](#bydayrulepart) |
| <a id="slot-byhour"></a>**byhour**<br/>Hour of recurrence. Defined in RFC 2445 sec. 4.3.10<br/>URI: [ncal:byhour](https://w3id.org/semanticdesktop/ncal#byhour)<br/>Exact mappings: [legacy_ncal:byhour](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#byhour) | <sub>0..\*</sub><br/>integer | [RecurrenceRule](#recurrencerule) |
| <a id="slot-byminute"></a>**byminute**<br/>Minute of recurrence. Defined in RFC 2445 sec. 4.3.10<br/>URI: [ncal:byminute](https://w3id.org/semanticdesktop/ncal#byminute)<br/>Exact mappings: [legacy_ncal:byminute](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#byminute) | <sub>0..\*</sub><br/>integer | [RecurrenceRule](#recurrencerule) |
| <a id="slot-bymonth"></a>**bymonth**<br/>Number of the month of the recurrence. Valid values are integers from 1 (January) to 12 (December). Defined in RFC 2445 sec. 4.3.10<br/>URI: [ncal:bymonth](https://w3id.org/semanticdesktop/ncal#bymonth)<br/>Exact mappings: [legacy_ncal:bymonth](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#bymonth) | <sub>0..\*</sub><br/>integer | [RecurrenceRule](#recurrencerule) |
| <a id="slot-bymonthday"></a>**bymonthday**<br/>Day of the month when the event should recur. Defined in RFC 2445 sec. 4.3.10<br/>URI: [ncal:bymonthday](https://w3id.org/semanticdesktop/ncal#bymonthday)<br/>Exact mappings: [legacy_ncal:bymonthday](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#bymonthday) | <sub>0..\*</sub><br/>integer | [RecurrenceRule](#recurrencerule) |
| <a id="slot-bysecond"></a>**bysecond**<br/>Second of a recurrence. Defined in RFC 2445 sec. 4.3.10<br/>URI: [ncal:bysecond](https://w3id.org/semanticdesktop/ncal#bysecond)<br/>Exact mappings: [legacy_ncal:bysecond](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#bysecond) | <sub>0..\*</sub><br/>integer | [RecurrenceRule](#recurrencerule) |
| <a id="slot-bysetpos"></a>**bysetpos**<br/>The BYSETPOS rule part specify values which correspond to the nth occurrence within the set of events specified by the rule. Valid values are 1 to 366 or -366 to -1. It MUST only be used in conjunction with another BYxxx rule part. For example "the last work day of the month" could be represented as: RRULE: FREQ=MONTHLY; BYDAY=MO, TU, WE, TH, FR; BYSETPOS=-1. Each BYSETPOS value can include a positive (+n) or negative (-n) integer. If present, this indicates the nth occurrence of the specific occurrence within the set of events specified by the rule. Defined in RFC 2445 sec. 4.3.10<br/>URI: [ncal:bysetpos](https://w3id.org/semanticdesktop/ncal#bysetpos)<br/>Exact mappings: [legacy_ncal:bysetpos](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#bysetpos) | <sub>0..\*</sub><br/>integer | [RecurrenceRule](#recurrencerule) |
| <a id="slot-byweekno"></a>**byweekno**<br/>The number of the week an event should recur. Defined in RFC 2445 sec. 4.3.10<br/>URI: [ncal:byweekno](https://w3id.org/semanticdesktop/ncal#byweekno)<br/>Exact mappings: [legacy_ncal:byweekno](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#byweekno) | <sub>0..\*</sub><br/>integer | [RecurrenceRule](#recurrencerule) |
| <a id="slot-byyearday"></a>**byyearday**<br/>Day of the year the event should occur. Defined in RFC 2445 sec. 4.3.10<br/>URI: [ncal:byyearday](https://w3id.org/semanticdesktop/ncal#byyearday)<br/>Exact mappings: [legacy_ncal:byyearday](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#byyearday) | <sub>0..\*</sub><br/>integer | [RecurrenceRule](#recurrencerule) |
| <a id="slot-calscale"></a>**calscale**<br/>This property defines the calendar scale used for the calendar information specified in the iCalendar object. Defined in RFC 2445 sec. 4.7.1<br/>URI: [ncal:calscale](https://w3id.org/semanticdesktop/ncal#calscale)<br/>Exact mappings: [legacy_ncal:calscale](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#calscale) | <sub>0..1</sub><br/>[CalendarScale](#calendarscale) | [Calendar](#calendar) |
| <a id="slot-categories"></a>**categories**<br/>Categories for a calendar component. Inspired by RFC 2445 sec 4.8.1.2 with the following reservations: The LANGUAGE parameter has been discarded. Please use xml:lang literals to express multiple languages. This property can specify multiple comma-separated categories. The order of categories doesn't matter. Please use a separate triple for each category.<br/>URI: [ncal:categories](https://w3id.org/semanticdesktop/ncal#categories)<br/>Exact mappings: [legacy_ncal:categories](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#categories) | <sub>0..\*</sub><br/>string | [Event](#event), [Journal](#journal), [Todo](#todo), [UnionOfEventJournalTodo](#unionofeventjournaltodo) |
| <a id="slot-class"></a>**class**<br/>Defines the access classification for a calendar component. Inspired by RFC 2445 sec. 4.8.1.3 with the following reservations: this property has limited vocabulary. Possible values are: PUBLIC, PRIVATE and CONFIDENTIAL. The default is PUBLIC. Those values are expressed as instances of the AccessClassification class. The user may create his/her own if necessary.<br/>URI: [ncal:class](https://w3id.org/semanticdesktop/ncal#class)<br/>Exact mappings: [legacy_ncal:class](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#class) | <sub>0..1</sub><br/>[AccessClassification](#accessclassification) | [Event](#event), [Journal](#journal), [Todo](#todo), [UnionOfEventJournalTodo](#unionofeventjournaltodo) |
| <a id="slot-comment"></a>**comment**<br/>Non-processing information intended to provide a comment to the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the commentAltRep property.<br/>URI: [ncal:comment](https://w3id.org/semanticdesktop/ncal#comment)<br/>Exact mappings: [legacy_ncal:comment](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#comment)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#comment](https://w3id.org/semanticdesktop/nie#comment) | <sub>0..\*</sub><br/>string | [Event](#event), [Freebusy](#freebusy), [Journal](#journal), [Timezone](#timezone), [TimezoneObservance](#timezoneobservance), [Todo](#todo), [UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo](#unionoftimezoneobservanceeventfreebusyjournaltimezonetodo) |
| <a id="slot-commentaltrep"></a>**commentAltRep**<br/>Alternate representation of the comment. Introduced to cover the ALTREP parameter of the COMMENT property. See documentation of ncal:comment for details.<br/>URI: [ncal:commentAltRep](https://w3id.org/semanticdesktop/ncal#commentAltRep)<br/>Exact mappings: [legacy_ncal:commentAltRep](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#commentAltRep) | <sub>0..\*</sub><br/>[Resource](#resource) | [Event](#event), [Freebusy](#freebusy), [Journal](#journal), [Timezone](#timezone), [TimezoneObservance](#timezoneobservance), [Todo](#todo), [UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo](#unionoftimezoneobservanceeventfreebusyjournaltimezonetodo) |
| <a id="slot-completed"></a>**completed**<br/>This property defines the date and time that a to-do was actually completed. Inspired by RFC 2445 sec. 4.8.2.1. Note that the RFC allows ONLY UTC time values for this property.<br/>URI: [ncal:completed](https://w3id.org/semanticdesktop/ncal#completed)<br/>Exact mappings: [legacy_ncal:completed](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#completed) | <sub>0..1</sub><br/>datetime | [Todo](#todo) |
| <a id="slot-component"></a>**component**<br/>Links the Vcalendar instance with the calendar components. This property has no direct equivalent in the RFC specification. It has been introduced to express the containmnent relations.<br/>URI: [ncal:component](https://w3id.org/semanticdesktop/ncal#component)<br/>Exact mappings: [legacy_ncal:component](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#component)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#hasPart](https://w3id.org/semanticdesktop/nie#hasPart) | <sub>0..\*</sub><br/>[CalendarDataObject](#calendardataobject) | [Calendar](#calendar) |
| <a id="slot-contact"></a>**contact**<br/>The property is used to represent contact information or alternately a reference to contact information associated with the calendar component. Inspired by RFC 2445 sec. 4.8.4.2 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the contactAltRep property.RFC doesn't define any format for the string.<br/>URI: [ncal:contact](https://w3id.org/semanticdesktop/ncal#contact)<br/>Exact mappings: [legacy_ncal:contact](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#contact) | <sub>0..\*</sub><br/>string | [Event](#event), [Freebusy](#freebusy), [Journal](#journal), [Todo](#todo), [UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo) |
| <a id="slot-contactaltrep"></a>**contactAltRep**<br/>Alternate representation of the contact property. Introduced to cover the ALTREP parameter of the CONTACT property. See documentation of ncal:contact for details.<br/>URI: [ncal:contactAltRep](https://w3id.org/semanticdesktop/ncal#contactAltRep)<br/>Exact mappings: [legacy_ncal:contactAltRep](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#contactAltRep) | <sub>0..\*</sub><br/>[Resource](#resource) | [Event](#event), [Freebusy](#freebusy), [Journal](#journal), [Todo](#todo), [UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo) |
| <a id="slot-count"></a>**count**<br/>How many times should an event be repeated. Defined in RFC 2445 sec. 4.3.10<br/>URI: [ncal:count](https://w3id.org/semanticdesktop/ncal#count)<br/>Exact mappings: [legacy_ncal:count](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#count) | <sub>0..1</sub><br/>integer | [RecurrenceRule](#recurrencerule) |
| <a id="slot-created"></a>**created**<br/>This property specifies the date and time that the calendar information was created by the calendar user agent in the calendar store. Note: This is analogous to the creation date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.1. Note that this property is a subproperty of nie:created. The domain of nie:created is nie:DataObject. It is not a superclass of UnionOf_Vevent_Vjournal_Vtodo, but since that union is conceived as an 'abstract' class, and in real-life all resources referenced by this property will also be DataObjects, than this shouldn't cause too much of a problem. Note that RFC allows ONLY UTC time values for this property.<br/>URI: [ncal:created](https://w3id.org/semanticdesktop/ncal#created)<br/>Exact mappings: [legacy_ncal:created](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#created)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#created](https://w3id.org/semanticdesktop/nie#created) | <sub>0..1</sub><br/>datetime | [Event](#event), [Journal](#journal), [Todo](#todo), [UnionOfEventJournalTodo](#unionofeventjournaltodo) |
| <a id="slot-cutype"></a>**cutype**<br/>To specify the type of calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.3. This parameter has a limited vocabulary. The terms that may serve as values for this property have been expressed as instances of CalendarUserType class. The user may use instances provided with this ontology or create his own.<br/>URI: [ncal:cutype](https://w3id.org/semanticdesktop/ncal#cutype)<br/>Exact mappings: [legacy_ncal:cutype](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#cutype) | <sub>0..\*</sub><br/>[CalendarUserType](#calendarusertype) | [Attendee](#attendee) |
| <a id="slot-date"></a>**date**<br/>Date an instance of NcalDateTime refers to. It was conceived to express values in DATE datatype specified in RFC 2445 4.3.4<br/>URI: [ncal:date](https://w3id.org/semanticdesktop/ncal#date)<br/>Exact mappings: [legacy_ncal:date](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#date) | <sub>0..1</sub><br/>date | [NcalDateTime](#ncaldatetime) |
| <a id="slot-datetime"></a>**dateTime**<br/>Representation of a date an instance of NcalDateTime actually refers to. It's purpose is to express values in DATE-TIME datatype, as defined in RFC 2445 sec. 4.3.5<br/>URI: [ncal:dateTime](https://w3id.org/semanticdesktop/ncal#dateTime)<br/>Exact mappings: [legacy_ncal:dateTime](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#dateTime) | <sub>0..1</sub><br/>datetime | [NcalDateTime](#ncaldatetime) |
| <a id="slot-daylight"></a>**daylight**<br/>Links a timezone with it's daylight observance. This property has no direct equivalent in the RFC 2445. It has been inspired by the structure of the Vtimezone component defined in sec.4.6.5<br/>URI: [ncal:daylight](https://w3id.org/semanticdesktop/ncal#daylight)<br/>Exact mappings: [legacy_ncal:daylight](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#daylight) | <sub>0..1</sub><br/>[TimezoneObservance](#timezoneobservance) | [Timezone](#timezone) |
| <a id="slot-delegatedfrom"></a>**delegatedFrom**<br/>To specify the calendar users that have delegated their participation to the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.4. Originally the value type for this property was CAL-ADDRESS. This has been expressed as nco:Contact to promote integration between NCAL and NCO.<br/>URI: [ncal:delegatedFrom](https://w3id.org/semanticdesktop/ncal#delegatedFrom)<br/>Exact mappings: [legacy_ncal:delegatedFrom](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#delegatedFrom) | <sub>0..\*</sub><br/>[Resource](#resource) | [Attendee](#attendee) |
| <a id="slot-delegatedto"></a>**delegatedTo**<br/>To specify the calendar users to whom the calendar user specified by the property has delegated participation. Inspired by RFC 2445 sec. 4.2.5. Originally the value type for this parameter was CAL-ADDRESS. This has been expressed as nco:Contact to promote integration between NCAL and NCO.<br/>URI: [ncal:delegatedTo](https://w3id.org/semanticdesktop/ncal#delegatedTo)<br/>Exact mappings: [legacy_ncal:delegatedTo](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#delegatedTo) | <sub>0..\*</sub><br/>[Resource](#resource) | [Attendee](#attendee) |
| <a id="slot-descriptionaltrep"></a>**descriptionAltRep**<br/>Alternate representation of the calendar entity description. Introduced to cover the ALTREP parameter of the DESCRIPTION property. See documentation of ncal:description for details.<br/>URI: [ncal:descriptionAltRep](https://w3id.org/semanticdesktop/ncal#descriptionAltRep)<br/>Exact mappings: [legacy_ncal:descriptionAltRep](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#descriptionAltRep) | <sub>0..\*</sub><br/>[Resource](#resource) | [Alarm](#alarm), [Event](#event), [Journal](#journal), [Todo](#todo), [UnionOfAlarmEventJournalTodo](#unionofalarmeventjournaltodo) |
| <a id="slot-dir"></a>**dir**<br/>Specifies a reference to a directory entry associated with the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.6. Originally the data type of the value of this parameter was URI (Usually an LDAP URI). This has been expressed as rdfs:resource.<br/>URI: [ncal:dir](https://w3id.org/semanticdesktop/ncal#dir)<br/>Exact mappings: [legacy_ncal:dir](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#dir) | <sub>0..\*</sub><br/>[Resource](#resource) | [Attendee](#attendee), [AttendeeOrOrganizer](#attendeeororganizer), [Organizer](#organizer) |
| <a id="slot-dtend"></a>**dtend**<br/>This property specifies the date and time that a calendar component ends. Inspired by RFC 2445 sec. 4.8.2.2<br/>URI: [ncal:dtend](https://w3id.org/semanticdesktop/ncal#dtend)<br/>Exact mappings: [legacy_ncal:dtend](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#dtend) | <sub>0..1</sub><br/>[NcalDateTime](#ncaldatetime) | [Event](#event), [Freebusy](#freebusy), [UnionOfEventFreebusy](#unionofeventfreebusy) |
| <a id="slot-dtstamp"></a>**dtstamp**<br/>The property indicates the date/time that the instance of the iCalendar object was created. Inspired by RFC 2445 sec. 4.8.7.1. Note that the RFC allows ONLY UTC values for this property.<br/>URI: [ncal:dtstamp](https://w3id.org/semanticdesktop/ncal#dtstamp)<br/>Exact mappings: [legacy_ncal:dtstamp](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#dtstamp) | <sub>0..1</sub><br/>datetime | [Event](#event), [Freebusy](#freebusy), [Journal](#journal), [Todo](#todo), [UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo) |
| <a id="slot-dtstart"></a>**dtstart**<br/>This property specifies when the calendar component begins. Inspired by RFC 2445 sec. 4.8.2.4<br/>URI: [ncal:dtstart](https://w3id.org/semanticdesktop/ncal#dtstart)<br/>Exact mappings: [legacy_ncal:dtstart](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#dtstart) | <sub>0..1</sub><br/>[NcalDateTime](#ncaldatetime) | [Event](#event), [Freebusy](#freebusy), [Timezone](#timezone), [TimezoneObservance](#timezoneobservance), [Todo](#todo), [UnionOfTimezoneObservanceEventFreebusyTimezoneTodo](#unionoftimezoneobservanceeventfreebusytimezonetodo) |
| <a id="slot-due"></a>**due**<br/>This property defines the date and time that a to-do is expected to be completed. Inspired by RFC 2445 sec. 4.8.2.3<br/>URI: [ncal:due](https://w3id.org/semanticdesktop/ncal#due)<br/>Exact mappings: [legacy_ncal:due](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#due) | <sub>0..1</sub><br/>[NcalDateTime](#ncaldatetime) | [Todo](#todo) |
| <a id="slot-duration"></a>**duration**<br/>The property specifies a positive duration of time. Inspired by RFC 2445 sec. 4.8.2.5<br/>URI: [ncal:duration](https://w3id.org/semanticdesktop/ncal#duration)<br/>Exact mappings: [legacy_ncal:duration](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#duration) | <sub>0..1</sub><br/>xsdDuration | [Alarm](#alarm), [Event](#event), [Freebusy](#freebusy), [Todo](#todo), [UnionOfAlarmEventFreebusyTodo](#unionofalarmeventfreebusytodo) |
| <a id="slot-encoding"></a>**encoding**<br/>To specify an alternate inline encoding for the property value. Inspired by RFC 2445 sec. 4.2.7. Originally this property had a limited vocabulary. ('8BIT' and 'BASE64'). The terms of this vocabulary have been expressed as instances of the AttachmentEncoding class<br/>URI: [ncal:encoding](https://w3id.org/semanticdesktop/ncal#encoding)<br/>Exact mappings: [legacy_ncal:encoding](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#encoding) | <sub>0..1</sub><br/>[AttachmentEncoding](#attachmentencoding) | [Attachment](#attachment) |
| <a id="slot-eventstatus"></a>**eventStatus**<br/>Defines the overall status or confirmation for an Event. Based on the STATUS property defined in RFC 2445 sec. 4.8.1.11.<br/>URI: [ncal:eventStatus](https://w3id.org/semanticdesktop/ncal#eventStatus)<br/>Exact mappings: [legacy_ncal:eventStatus](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#eventStatus) | <sub>0..1</sub><br/>[EventStatus](#eventstatus) | [Event](#event) |
| <a id="slot-exdate"></a>**exdate**<br/>This property defines the list of date/time exceptions for a recurring calendar component. Inspired by RFC 2445 sec. 4.8.5.1<br/>URI: [ncal:exdate](https://w3id.org/semanticdesktop/ncal#exdate)<br/>Exact mappings: [legacy_ncal:exdate](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#exdate) | <sub>0..\*</sub><br/>[NcalDateTime](#ncaldatetime) | [Event](#event), [Journal](#journal), [Timezone](#timezone), [Todo](#todo), [UnionOfEventJournalTimezoneTodo](#unionofeventjournaltimezonetodo) |
| <a id="slot-exrule"></a>**exrule**<br/>This property defines a rule or repeating pattern for an exception to a recurrence set. Inspired by RFC 2445 sec. 4.8.5.2.<br/>URI: [ncal:exrule](https://w3id.org/semanticdesktop/ncal#exrule)<br/>Exact mappings: [legacy_ncal:exrule](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#exrule) | <sub>0..\*</sub><br/>[RecurrenceRule](#recurrencerule) | [Event](#event), [Journal](#journal), [Todo](#todo), [UnionOfEventJournalTodo](#unionofeventjournaltodo) |
| <a id="slot-fbtype"></a>**fbtype**<br/>To specify the free or busy time type. Inspired by RFC 2445 sec. 4.2.9. The RFC specified a limited vocabulary for the values of this property. The terms of this vocabulary have been expressed as instances of the FreebusyType class. The user can use instances provided with this ontology or create his own.<br/>URI: [ncal:fbtype](https://w3id.org/semanticdesktop/ncal#fbtype)<br/>Exact mappings: [legacy_ncal:fbtype](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#fbtype) | <sub>0..1</sub><br/>[FreebusyType](#freebusytype) | [FreebusyPeriod](#freebusyperiod) |
| <a id="slot-fmttype"></a>**fmttype**<br/>To specify the content type of a referenced object. Inspired by RFC 2445 sec. 4.2.8. The value of this property should be an IANA-registered content type (e.g. application/binary)<br/>URI: [ncal:fmttype](https://w3id.org/semanticdesktop/ncal#fmttype)<br/>Exact mappings: [legacy_ncal:fmttype](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#fmttype) | <sub>0..1</sub><br/>string | [Attachment](#attachment) |
| <a id="slot-freebusy"></a>**freebusy**<br/>The property defines one or more free or busy time intervals. Inspired by RFC 2445 sec. 4.8.2.6. Note that the periods specified by this property can only be expressed with UTC times. Originally this property could have many comma-separated values. Please use a separate triple for each value.<br/>URI: [ncal:freebusy](https://w3id.org/semanticdesktop/ncal#freebusy)<br/>Exact mappings: [legacy_ncal:freebusy](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#freebusy) | <sub>0..\*</sub><br/>[FreebusyPeriod](#freebusyperiod) | [Freebusy](#freebusy) |
| <a id="slot-freq"></a>**freq**<br/>Frequency of a recurrence rule. Defined in RFC 2445 sec. 4.3.10<br/>URI: [ncal:freq](https://w3id.org/semanticdesktop/ncal#freq)<br/>Exact mappings: [legacy_ncal:freq](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#freq) | <sub>0..1</sub><br/>[RecurrenceFrequency](#recurrencefrequency) | [RecurrenceRule](#recurrencerule) |
| <a id="slot-geo"></a>**geo**<br/>This property specifies information related to the global position for the activity specified by a calendar component. Inspired by RFC 2445 sec. 4.8.1.6<br/>URI: [ncal:geo](https://w3id.org/semanticdesktop/ncal#geo)<br/>Exact mappings: [legacy_ncal:geo](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#geo) | <sub>0..1</sub><br/>[Resource](#resource) | [Event](#event), [Todo](#todo), [UnionOfEventTodo](#unionofeventtodo) |
| <a id="slot-hasalarm"></a>**hasAlarm**<br/>Links an event or a todo with a DataObject that can be interpreted as an alarm. This property has no direct equivalent in the RFC 2445. It has been provided to express this relation.<br/>URI: [ncal:hasAlarm](https://w3id.org/semanticdesktop/ncal#hasAlarm)<br/>Exact mappings: [legacy_ncal:hasAlarm](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#hasAlarm)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#hasPart](https://w3id.org/semanticdesktop/nie#hasPart) | <sub>0..\*</sub><br/>[CalendarDataObject](#calendardataobject) | [Event](#event), [Todo](#todo), [UnionOfEventTodo](#unionofeventtodo) |
| <a id="slot-interval"></a>**interval**<br/>The INTERVAL rule part contains a positive integer representing how often the recurrence rule repeats. The default value is "1", meaning every second for a SECONDLY rule, or every minute for a MINUTELY rule, every hour for an HOURLY rule, every day for a DAILY rule, every week for a WEEKLY rule, every month for a MONTHLY rule andevery year for a YEARLY rule. Defined in RFC 2445 sec. 4.3.10<br/>URI: [ncal:interval](https://w3id.org/semanticdesktop/ncal#interval)<br/>Exact mappings: [legacy_ncal:interval](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#interval) | <sub>0..1</sub><br/>integer | [RecurrenceRule](#recurrencerule) |
| <a id="slot-involvedcontact"></a>**involvedContact**<br/>A contact of the Attendee or the organizer involved in an event or other calendar entity. This property has been introduced to express the actual value of the ATTENDEE and ORGANIZER properties. The contact will also represent the CN parameter of those properties. See documentation of ncal:attendee or ncal:organizer for more details.<br/>URI: [ncal:involvedContact](https://w3id.org/semanticdesktop/ncal#involvedContact)<br/>Exact mappings: [legacy_ncal:involvedContact](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#involvedContact) | <sub>0..\*</sub><br/>[Resource](#resource) | [Attendee](#attendee), [AttendeeOrOrganizer](#attendeeororganizer), [Organizer](#organizer) |
| <a id="slot-journalstatus"></a>**journalStatus**<br/>Defines the overall status or confirmation for a journal entry. Based on the STATUS property defined in RFC 2445 sec. 4.8.1.11.<br/>URI: [ncal:journalStatus](https://w3id.org/semanticdesktop/ncal#journalStatus)<br/>Exact mappings: [legacy_ncal:journalStatus](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#journalStatus) | <sub>0..1</sub><br/>[JournalStatus](#journalstatus) | [Journal](#journal) |
| <a id="slot-lastmodified"></a>**lastModified**<br/>The property specifies the date and time that the information associated with the calendar component was last revised in the calendar store. Note: This is analogous to the modification date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.3. Note that the RFC allows ONLY UTC time values for this property.<br/>URI: [ncal:lastModified](https://w3id.org/semanticdesktop/ncal#lastModified)<br/>Exact mappings: [legacy_ncal:lastModified](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#lastModified) | <sub>0..1</sub><br/>datetime | [Event](#event), [Journal](#journal), [Timezone](#timezone), [Todo](#todo), [UnionOfEventJournalTimezoneTodo](#unionofeventjournaltimezonetodo) |
| <a id="slot-location"></a>**location**<br/>Defines the intended venue for the activity defined by a calendar component. Inspired by RFC 2445 sec 4.8.1.7 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the locationAltRep property.<br/>URI: [ncal:location](https://w3id.org/semanticdesktop/ncal#location)<br/>Exact mappings: [legacy_ncal:location](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#location) | <sub>0..1</sub><br/>string | [Event](#event), [Todo](#todo), [UnionOfEventTodo](#unionofeventtodo) |
| <a id="slot-locationaltrep"></a>**locationAltRep**<br/>Alternate representation of the event or todo location. Introduced to cover the ALTREP parameter of the LOCATION property. See documentation of ncal:location for details.<br/>URI: [ncal:locationAltRep](https://w3id.org/semanticdesktop/ncal#locationAltRep)<br/>Exact mappings: [legacy_ncal:locationAltRep](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#locationAltRep) | <sub>0..\*</sub><br/>[Resource](#resource) | [Event](#event), [Todo](#todo), [UnionOfEventTodo](#unionofeventtodo) |
| <a id="slot-member"></a>**member**<br/>To specify the group or list membership of the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.11. Originally this parameter had a value type of CAL-ADDRESS. This has been expressed as nco:Contact to promote integration between NCAL and NCO<br/>URI: [ncal:member](https://w3id.org/semanticdesktop/ncal#member)<br/>Exact mappings: [legacy_ncal:member](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#member) | <sub>0..\*</sub><br/>[Resource](#resource) | [Attendee](#attendee) |
| <a id="slot-method"></a>**method**<br/>This property defines the iCalendar object method associated with the calendar object. Defined in RFC 2445 sec. 4.7.2<br/>URI: [ncal:method](https://w3id.org/semanticdesktop/ncal#method)<br/>Exact mappings: [legacy_ncal:method](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#method) | <sub>0..1</sub><br/>string | [Calendar](#calendar) |
| <a id="slot-ncalrelation"></a>**ncalRelation**<br/>A common superproperty for all types of ncal relations. It is not to be used directly.<br/>URI: [ncal:ncalRelation](https://w3id.org/semanticdesktop/ncal#ncalRelation)<br/>Exact mappings: [legacy_ncal:ncalRelation](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#ncalRelation)<br/>Broad mappings: [http://purl.org/dc/elements/1.1/relation](http://purl.org/dc/elements/1.1/relation) | <sub>0..\*</sub><br/>string | [Event](#event), [Journal](#journal), [Todo](#todo), [UnionOfEventJournalTodo](#unionofeventjournaltodo) |
| <a id="slot-ncaltimezone"></a>**ncalTimezone**<br/>The timezone instance that should be used to interpret an NcalDateTime. The purpose of this property is similar to the TZID parameter specified in RFC 2445 sec. 4.2.19<br/>URI: [ncal:ncalTimezone](https://w3id.org/semanticdesktop/ncal#ncalTimezone)<br/>Exact mappings: [legacy_ncal:ncalTimezone](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#ncalTimezone) | <sub>0..1</sub><br/>[Timezone](#timezone) | [NcalDateTime](#ncaldatetime) |
| <a id="slot-organizer"></a>**organizer**<br/>The property defines the organizer for a calendar component. Inspired by RFC 2445 sec. 4.8.4.3. Originally this property accepted many parameters. The Organizer class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance.<br/>URI: [ncal:organizer](https://w3id.org/semanticdesktop/ncal#organizer)<br/>Exact mappings: [legacy_ncal:organizer](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#organizer) | <sub>0..\*</sub><br/>[Organizer](#organizer) | [Event](#event), [Freebusy](#freebusy), [Journal](#journal), [Todo](#todo), [UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo) |
| <a id="slot-partstat"></a>**partstat**<br/>To specify the participation status for the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.12. Originally this parameter had three sets of allowed values. Which set applied to a particular case - depended on the type of calendar entity this parameter occured in. (event, todo, journal entry). This would be awkward to model in RDF so a single ParticipationStatus class has been introduced. Terms of the values vocabulary are expressed as instances of this class. Users are advised to pay attention which instances they use.<br/>URI: [ncal:partstat](https://w3id.org/semanticdesktop/ncal#partstat)<br/>Exact mappings: [legacy_ncal:partstat](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#partstat) | <sub>0..\*</sub><br/>[ParticipationStatus](#participationstatus) | [Attendee](#attendee) |
| <a id="slot-percentcomplete"></a>**percentComplete**<br/>This property is used by an assignee or delegatee of a to-do to convey the percent completion of a to-do to the Organizer. Inspired by RFC 2445 sec. 4.8.1.8<br/>URI: [ncal:percentComplete](https://w3id.org/semanticdesktop/ncal#percentComplete)<br/>Exact mappings: [legacy_ncal:percentComplete](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#percentComplete) | <sub>0..\*</sub><br/>integer | [Todo](#todo) |
| <a id="slot-periodbegin"></a>**periodBegin**<br/>Beginng of a period. Inspired by the first part of a structured value of the PERIOD datatype specified in RFC 2445 sec. 4.3.9<br/>URI: [ncal:periodBegin](https://w3id.org/semanticdesktop/ncal#periodBegin)<br/>Exact mappings: [legacy_ncal:periodBegin](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#periodBegin) | <sub>0..1</sub><br/>datetime | [FreebusyPeriod](#freebusyperiod), [NcalPeriod](#ncalperiod) |
| <a id="slot-periodduration"></a>**periodDuration**<br/>Duration of a period of time. Inspired by the second part of a structured value of the PERIOD datatype specified in RFC 2445 sec. 4.3.9. Note that a single NcalPeriod instance shouldn't have the periodEnd and periodDuration properties specified simultaneously.<br/>URI: [ncal:periodDuration](https://w3id.org/semanticdesktop/ncal#periodDuration)<br/>Exact mappings: [legacy_ncal:periodDuration](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#periodDuration) | <sub>0..1</sub><br/>xsdDuration | [FreebusyPeriod](#freebusyperiod), [NcalPeriod](#ncalperiod) |
| <a id="slot-periodend"></a>**periodEnd**<br/>End of a period of time. Inspired by the second part of a structured value of a PERIOD datatype specified in RFC 2445 sec. 4.3.9. Note that a single NcalPeriod instance shouldn't have the periodEnd and periodDuration properties specified simultaneously.<br/>URI: [ncal:periodEnd](https://w3id.org/semanticdesktop/ncal#periodEnd)<br/>Exact mappings: [legacy_ncal:periodEnd](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#periodEnd) | <sub>0..1</sub><br/>datetime | [FreebusyPeriod](#freebusyperiod), [NcalPeriod](#ncalperiod) |
| <a id="slot-priority"></a>**priority**<br/>The property defines the relative priority for a calendar component. Inspired by RFC 2445 sec. 4.8.1.9<br/>URI: [ncal:priority](https://w3id.org/semanticdesktop/ncal#priority)<br/>Exact mappings: [legacy_ncal:priority](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#priority) | <sub>0..1</sub><br/>integer | [Event](#event), [Todo](#todo), [UnionOfEventTodo](#unionofeventtodo) |
| <a id="slot-prodid"></a>**prodid**<br/>This property specifies the identifier for the product that created the iCalendar object. Defined in RFC 2445 sec. 4.7.2<br/>URI: [ncal:prodid](https://w3id.org/semanticdesktop/ncal#prodid)<br/>Exact mappings: [legacy_ncal:prodid](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#prodid)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#generator](https://w3id.org/semanticdesktop/nie#generator) | <sub>0..\*</sub><br/>string | [Calendar](#calendar) |
| <a id="slot-range"></a>**range**<br/>To specify the effective range of recurrence instances from the instance specified by the recurrence identifier specified by the property. It is intended to express the RANGE parameter specified in RFC 2445 sec. 4.2.13. The set of possible values for this property is limited. See also the documentation for ncal:recurrenceId for more details.<br/>URI: [ncal:range](https://w3id.org/semanticdesktop/ncal#range)<br/>Exact mappings: [legacy_ncal:range](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#range) | <sub>0..1</sub><br/>[RecurrenceIdentifierRange](#recurrenceidentifierrange) | [RecurrenceIdentifier](#recurrenceidentifier) |
| <a id="slot-rdate"></a>**rdate**<br/>This property defines the list of date/times for a recurrence set. Inspired by RFC 2445 sec. 4.8.5.3. Note that RFC allows both DATE, DATE-TIME and PERIOD values for this property. That's why the range has been set to NcalTimeEntity.<br/>URI: [ncal:rdate](https://w3id.org/semanticdesktop/ncal#rdate)<br/>Exact mappings: [legacy_ncal:rdate](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#rdate) | <sub>0..\*</sub><br/>[NcalTimeEntity](#ncaltimeentity) | [Event](#event), [Journal](#journal), [Timezone](#timezone), [TimezoneObservance](#timezoneobservance), [Todo](#todo), [UnionOfTimezoneObservanceEventJournalTimezoneTodo](#unionoftimezoneobservanceeventjournaltimezonetodo) |
| <a id="slot-recurrenceid"></a>**recurrenceId**<br/>This property is used in conjunction with the "UID" and "SEQUENCE" property to identify a specific instance of a recurring "VEVENT", "VTODO" or "VJOURNAL" calendar component. The property value is the effective value of the "DTSTART" property of the recurrence instance. Inspired by the RFC 2445 sec. 4.8.4.4<br/>URI: [ncal:recurrenceId](https://w3id.org/semanticdesktop/ncal#recurrenceId)<br/>Exact mappings: [legacy_ncal:recurrenceId](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#recurrenceId) | <sub>0..1</sub><br/>[RecurrenceIdentifier](#recurrenceidentifier) | [Event](#event), [Journal](#journal), [Timezone](#timezone), [Todo](#todo), [UnionOfEventJournalTimezoneTodo](#unionofeventjournaltimezonetodo) |
| <a id="slot-recurrenceiddatetime"></a>**recurrenceIdDateTime**<br/>The date and time of a recurrence identifier. Provided to express the actual value of the ncal:recurrenceId property. See documentation for ncal:recurrenceId for details.<br/>URI: [ncal:recurrenceIdDateTime](https://w3id.org/semanticdesktop/ncal#recurrenceIdDateTime)<br/>Exact mappings: [legacy_ncal:recurrenceIdDateTime](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#recurrenceIdDateTime) | <sub>0..1</sub><br/>[NcalDateTime](#ncaldatetime) | [RecurrenceIdentifier](#recurrenceidentifier) |
| <a id="slot-related"></a>**related**<br/>To specify the relationship of the alarm trigger with respect to the start or end of the calendar component. Inspired by RFC 2445 4.2.14. The RFC has specified two possible values for this property ('START' and 'END') they have been expressed as instances of the TriggerRelation class.<br/>URI: [ncal:related](https://w3id.org/semanticdesktop/ncal#related)<br/>Exact mappings: [legacy_ncal:related](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#related) | <sub>0..\*</sub><br/>[TriggerRelation](#triggerrelation) | [Trigger](#trigger) |
| <a id="slot-relatedtochild"></a>**relatedToChild**<br/>The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with RELTYPE=CHILD parameter.<br/>URI: [ncal:relatedToChild](https://w3id.org/semanticdesktop/ncal#relatedToChild)<br/>Exact mappings: [legacy_ncal:relatedToChild](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#relatedToChild) | <sub>0..\*</sub><br/>string | [Event](#event), [Journal](#journal), [Todo](#todo), [UnionOfEventJournalTodo](#unionofeventjournaltodo) |
| <a id="slot-relatedtoparent"></a>**relatedToParent**<br/>The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided that it is more natural to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with no RELTYPE parameter (the default value is PARENT), or with explicit RELTYPE=PARENT parameter.<br/>URI: [ncal:relatedToParent](https://w3id.org/semanticdesktop/ncal#relatedToParent)<br/>Exact mappings: [legacy_ncal:relatedToParent](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#relatedToParent) | <sub>0..\*</sub><br/>string | [Event](#event), [Journal](#journal), [Todo](#todo), [UnionOfEventJournalTodo](#unionofeventjournaltodo) |
| <a id="slot-relatedtosibling"></a>**relatedToSibling**<br/>The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided that it is more natural to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with RELTYPE=SIBLING parameter.<br/>URI: [ncal:relatedToSibling](https://w3id.org/semanticdesktop/ncal#relatedToSibling)<br/>Exact mappings: [legacy_ncal:relatedToSibling](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#relatedToSibling) | <sub>0..\*</sub><br/>string | [Event](#event), [Journal](#journal), [Todo](#todo), [UnionOfEventJournalTodo](#unionofeventjournaltodo) |
| <a id="slot-repeat"></a>**repeat**<br/>This property defines the number of time the alarm should be repeated, after the initial trigger. Inspired by RFC 2445 sec. 4.8.6.2<br/>URI: [ncal:repeat](https://w3id.org/semanticdesktop/ncal#repeat)<br/>Exact mappings: [legacy_ncal:repeat](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#repeat) | <sub>0..1</sub><br/>integer | [Alarm](#alarm) |
| <a id="slot-requeststatus"></a>**requestStatus**<br/>This property defines the status code returned for a scheduling request. Inspired by RFC 2445 sec. 4.8.8.2. Original value of this property was a four-element structure. The RequestStatus class has been introduced to express it. In RFC 2445 this property could have the LANGUAGE parameter. This has been discarded in this ontology. Use xml:lang literals to express it if necessary.<br/>URI: [ncal:requestStatus](https://w3id.org/semanticdesktop/ncal#requestStatus)<br/>Exact mappings: [legacy_ncal:requestStatus](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#requestStatus) | <sub>0..1</sub><br/>[RequestStatus](#requeststatus) | [Event](#event), [Freebusy](#freebusy), [Journal](#journal), [Todo](#todo), [UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo) |
| <a id="slot-requeststatusdata"></a>**requestStatusData**<br/>Additional data associated with a request status. Inspired by the third part of the structured value for the REQUEST-STATUS property defined in RFC 2445 sec. 4.8.8.2 ("Textual exception data. For example, the offending property name and value or complete property line")<br/>URI: [ncal:requestStatusData](https://w3id.org/semanticdesktop/ncal#requestStatusData)<br/>Exact mappings: [legacy_ncal:requestStatusData](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#requestStatusData) | <sub>0..\*</sub><br/>string | [RequestStatus](#requeststatus) |
| <a id="slot-resources"></a>**resources**<br/>Defines the equipment or resources anticipated for an activity specified by a calendar entity. Inspired by RFC 2445 sec. 4.8.1.10 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the resourcesAltRep property. This property specifies multiple resources. The order is not important. it is recommended to introduce a separate triple for each resource.<br/>URI: [ncal:resources](https://w3id.org/semanticdesktop/ncal#resources)<br/>Exact mappings: [legacy_ncal:resources](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#resources) | <sub>0..\*</sub><br/>string | [Event](#event), [Todo](#todo), [UnionOfEventTodo](#unionofeventtodo) |
| <a id="slot-resourcesaltrep"></a>**resourcesAltRep**<br/>Alternate representation of the resources needed for an event or todo. Introduced to cover the ALTREP parameter of the resources property. See documentation for ncal:resources for details.<br/>URI: [ncal:resourcesAltRep](https://w3id.org/semanticdesktop/ncal#resourcesAltRep)<br/>Exact mappings: [legacy_ncal:resourcesAltRep](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#resourcesAltRep) | <sub>0..\*</sub><br/>[Resource](#resource) | [Event](#event), [Todo](#todo), [UnionOfEventTodo](#unionofeventtodo) |
| <a id="slot-returnstatus"></a>**returnStatus**<br/>Short return status. Inspired by the first element of the structured value of the REQUEST-STATUS property described in RFC 2445 sec. 4.8.8.2. The short return status is a PERIOD character (US-ASCII decimal 46) separated 3-tuple of integers. For example, "3.1.1". The successive levels of integers provide for a successive level of status code granularity. The following are initial classes for the return status code. Individual iCalendar object methods will define specific return status codes for these classes. In addition, other classes for the return status code may be defined using the registration process defined later in this memo. 1.xx - Preliminary success. This class of status of status code indicates that the request has request has been initially processed but that completion is pending. 2.xx -Successful. This class of status code indicates that the request was completed successfuly. However, the exact status code can indicate that a fallback has been taken. 3.xx - Client Error. This class of status code indicates that the request was not successful. The error is the result of either a syntax or a semantic error in the client formatted request. Request should not be retried until the condition in the request is corrected. 4.xx - Scheduling Error. This class of status code indicates that the request was not successful. Some sort of error occurred within the calendaring and scheduling service, not directly related to the request itself.<br/>URI: [ncal:returnStatus](https://w3id.org/semanticdesktop/ncal#returnStatus)<br/>Exact mappings: [legacy_ncal:returnStatus](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#returnStatus) | <sub>0..1</sub><br/>string | [RequestStatus](#requeststatus) |
| <a id="slot-role"></a>**role**<br/>To specify the participation role for the calendar user specified by the property. Inspired by the RFC 2445 sec. 4.2.16. Originally this property had a limited vocabulary for values. The terms of that vocabulary have been expressed as instances of the AttendeeRole class.<br/>URI: [ncal:role](https://w3id.org/semanticdesktop/ncal#role)<br/>Exact mappings: [legacy_ncal:role](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#role) | <sub>0..\*</sub><br/>[AttendeeRole](#attendeerole) | [Attendee](#attendee) |
| <a id="slot-rrule"></a>**rrule**<br/>This property defines a rule or repeating pattern for recurring events, to-dos, or time zone definitions. sec. 4.8.5.4<br/>URI: [ncal:rrule](https://w3id.org/semanticdesktop/ncal#rrule)<br/>Exact mappings: [legacy_ncal:rrule](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#rrule) | <sub>0..\*</sub><br/>[RecurrenceRule](#recurrencerule) | [Event](#event), [Journal](#journal), [Timezone](#timezone), [TimezoneObservance](#timezoneobservance), [Todo](#todo), [UnionOfTimezoneObservanceEventJournalTimezoneTodo](#unionoftimezoneobservanceeventjournaltimezonetodo) |
| <a id="slot-rsvp"></a>**rsvp**<br/>To specify whether there is an expectation of a favor of a reply from the calendar user specified by the property value. Inspired by RFC 2445 sec. 4.2.17<br/>URI: [ncal:rsvp](https://w3id.org/semanticdesktop/ncal#rsvp)<br/>Exact mappings: [legacy_ncal:rsvp](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#rsvp) | <sub>0..1</sub><br/>boolean | [Attendee](#attendee) |
| <a id="slot-sentby"></a>**sentBy**<br/>To specify the calendar user that is acting on behalf of the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.18. The original data type of this property was a mailto: URI. This has been changed to nco:Contact to promote integration between NCO and NCAL.<br/>URI: [ncal:sentBy](https://w3id.org/semanticdesktop/ncal#sentBy)<br/>Exact mappings: [legacy_ncal:sentBy](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#sentBy) | <sub>0..\*</sub><br/>[Resource](#resource) | [Attendee](#attendee), [AttendeeOrOrganizer](#attendeeororganizer), [Organizer](#organizer) |
| <a id="slot-sequence"></a>**sequence**<br/>This property defines the revision sequence number of the calendar component within a sequence of revisions. Inspired by RFC 2445 sec. 4.8.7.4<br/>URI: [ncal:sequence](https://w3id.org/semanticdesktop/ncal#sequence)<br/>Exact mappings: [legacy_ncal:sequence](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#sequence) | <sub>0..1</sub><br/>integer | [Event](#event), [Journal](#journal), [Todo](#todo), [UnionOfEventJournalTodo](#unionofeventjournaltodo) |
| <a id="slot-standard"></a>**standard**<br/>Links the timezone with the standard timezone observance. This property has no direct equivalent in the RFC 2445. It has been inspired by the structure of the Vtimezone component defined in sec.4.6.5<br/>URI: [ncal:standard](https://w3id.org/semanticdesktop/ncal#standard)<br/>Exact mappings: [legacy_ncal:standard](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#standard) | <sub>0..1</sub><br/>[TimezoneObservance](#timezoneobservance) | [Timezone](#timezone) |
| <a id="slot-statusdescription"></a>**statusDescription**<br/>Longer return status description. Inspired by the second part of the structured value of the REQUEST-STATUS property defined in RFC 2445 sec. 4.8.8.2<br/>URI: [ncal:statusDescription](https://w3id.org/semanticdesktop/ncal#statusDescription)<br/>Exact mappings: [legacy_ncal:statusDescription](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#statusDescription) | <sub>0..1</sub><br/>string | [RequestStatus](#requeststatus) |
| <a id="slot-summary"></a>**summary**<br/>Defines a short summary or subject for the calendar component. Inspired by RFC 2445 sec 4.8.1.12 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the summaryAltRep property.<br/>URI: [ncal:summary](https://w3id.org/semanticdesktop/ncal#summary)<br/>Exact mappings: [legacy_ncal:summary](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#summary) | <sub>0..\*</sub><br/>string | [Alarm](#alarm), [Event](#event), [Journal](#journal), [Todo](#todo), [UnionOfAlarmEventJournalTodo](#unionofalarmeventjournaltodo) |
| <a id="slot-summaryaltrep"></a>**summaryAltRep**<br/>Alternate representation of the comment. Introduced to cover the ALTREP parameter of the SUMMARY property. See documentation of ncal:summary for details.<br/>URI: [ncal:summaryAltRep](https://w3id.org/semanticdesktop/ncal#summaryAltRep)<br/>Exact mappings: [legacy_ncal:summaryAltRep](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#summaryAltRep) | <sub>0..\*</sub><br/>[Resource](#resource) | [Alarm](#alarm), [Event](#event), [Journal](#journal), [Todo](#todo), [UnionOfAlarmEventJournalTodo](#unionofalarmeventjournaltodo) |
| <a id="slot-todostatus"></a>**todoStatus**<br/>Defines the overall status or confirmation for a todo. Based on the STATUS property defined in RFC 2445 sec. 4.8.1.11.<br/>URI: [ncal:todoStatus](https://w3id.org/semanticdesktop/ncal#todoStatus)<br/>Exact mappings: [legacy_ncal:todoStatus](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#todoStatus) | <sub>0..1</sub><br/>[TodoStatus](#todostatus) | [Todo](#todo) |
| <a id="slot-transp"></a>**transp**<br/>Defines whether an event is transparent or not to busy time searches. Inspired by RFC 2445 sec.4.8.2.7. Values for this property can be chosen from a limited vocabulary. To express this a TimeTransparency class has been introduced.<br/>URI: [ncal:transp](https://w3id.org/semanticdesktop/ncal#transp)<br/>Exact mappings: [legacy_ncal:transp](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#transp) | <sub>0..1</sub><br/>[TimeTransparency](#timetransparency) | [Event](#event) |
| <a id="slot-trigger"></a>**trigger**<br/>This property specifies when an alarm will trigger. Inspired by RFC 2445 sec. 4.8.6.3 Originally the value of this property could accept two types : duration and date-time. To express this fact a Trigger class has been introduced. It also has a related property to account for the RELATED parameter.<br/>URI: [ncal:trigger](https://w3id.org/semanticdesktop/ncal#trigger)<br/>Exact mappings: [legacy_ncal:trigger](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#trigger) | <sub>0..\*</sub><br/>[Trigger](#trigger) | [Alarm](#alarm), [Event](#event), [Todo](#todo), [UnionOfAlarmEventTodo](#unionofalarmeventtodo) |
| <a id="slot-triggerdatetime"></a>**triggerDateTime**<br/>The exact date and time of the trigger. This property has been created to express the VALUE=DATE, and VALUE=DATE-TIME parameters of the TRIGGER property. See the documentation for ncal:trigger for more details<br/>URI: [ncal:triggerDateTime](https://w3id.org/semanticdesktop/ncal#triggerDateTime)<br/>Exact mappings: [legacy_ncal:triggerDateTime](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#triggerDateTime) | <sub>0..1</sub><br/>datetime | [Trigger](#trigger) |
| <a id="slot-triggerduration"></a>**triggerDuration**<br/>The duration of a trigger. This property has been created to express the VALUE=DURATION parameter of the TRIGGER property. See documentation for ncal:trigger for more details.<br/>URI: [ncal:triggerDuration](https://w3id.org/semanticdesktop/ncal#triggerDuration)<br/>Exact mappings: [legacy_ncal:triggerDuration](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#triggerDuration) | <sub>0..1</sub><br/>xsdDuration | [Trigger](#trigger) |
| <a id="slot-tzid"></a>**tzid**<br/>This property specifies the text value that uniquely identifies the "VTIMEZONE" calendar component. Inspired by RFC 2445 sec 4.8.3.1<br/>URI: [ncal:tzid](https://w3id.org/semanticdesktop/ncal#tzid)<br/>Exact mappings: [legacy_ncal:tzid](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#tzid) | <sub>0..1</sub><br/>string | [Timezone](#timezone) |
| <a id="slot-tzname"></a>**tzname**<br/>Specifies the customary designation for a timezone description. Inspired by RFC 2445 sec. 4.8.3.2 The LANGUAGE parameter has been discarded. Please xml:lang literals to express languages. Original specification for the domain of this property stated that it must appear within the timezone component. In this ontology the TimezoneObservance class has been itroduced to clarify this specification.<br/>URI: [ncal:tzname](https://w3id.org/semanticdesktop/ncal#tzname)<br/>Exact mappings: [legacy_ncal:tzname](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#tzname) | <sub>0..\*</sub><br/>string | [TimezoneObservance](#timezoneobservance) |
| <a id="slot-tzoffsetfrom"></a>**tzoffsetfrom**<br/>This property specifies the offset which is in use prior to this time zone observance. Inspired by RFC 2445 sec. 4.8.3.3. The original domain was underspecified. It said that this property must appear within a Timezone component. In this ontology a TimezoneObservance class has been introduced to clarify this specification. The original range was UTC-OFFSET. There is no equivalent among the XSD datatypes so plain string was chosen.<br/>URI: [ncal:tzoffsetfrom](https://w3id.org/semanticdesktop/ncal#tzoffsetfrom)<br/>Exact mappings: [legacy_ncal:tzoffsetfrom](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#tzoffsetfrom) | <sub>0..1</sub><br/>string | [TimezoneObservance](#timezoneobservance) |
| <a id="slot-tzoffsetto"></a>**tzoffsetto**<br/>This property specifies the offset which is in use in this time zone observance. nspired by RFC 2445 sec. 4.8.3.4. The original domain was underspecified. It said that this property must appear within a Timezone component. In this ontology a TimezoneObservance class has been introduced to clarify this specification. The original range was UTC-OFFSET. There is no equivalent among the XSD datatypes so plain string was chosen.<br/>URI: [ncal:tzoffsetto](https://w3id.org/semanticdesktop/ncal#tzoffsetto)<br/>Exact mappings: [legacy_ncal:tzoffsetto](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#tzoffsetto) | <sub>0..1</sub><br/>string | [TimezoneObservance](#timezoneobservance) |
| <a id="slot-tzurl"></a>**tzurl**<br/>The TZURL provides a means for a VTIMEZONE component to point to a network location that can be used to retrieve an up-to- date version of itself. Inspired by RFC 2445 sec. 4.8.3.5. Originally the range of this property had been specified as URI.<br/>URI: [ncal:tzurl](https://w3id.org/semanticdesktop/ncal#tzurl)<br/>Exact mappings: [legacy_ncal:tzurl](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#tzurl) | <sub>0..\*</sub><br/>[Resource](#resource) | [Timezone](#timezone) |
| <a id="slot-uid"></a>**uid**<br/>This property defines the persistent, globally unique identifier for the calendar component. Inspired by the RFC 2445 sec 4.8.4.7<br/>URI: [ncal:uid](https://w3id.org/semanticdesktop/ncal#uid)<br/>Exact mappings: [legacy_ncal:uid](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#uid)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#identifier](https://w3id.org/semanticdesktop/nie#identifier) | <sub>0..1</sub><br/>string | [Event](#event), [Freebusy](#freebusy), [Journal](#journal), [Todo](#todo), [UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo) |
| <a id="slot-until"></a>**until**<br/>The UNTIL rule part defines a date-time value which bounds the recurrence rule in an inclusive manner. If the value specified by UNTIL is synchronized with the specified recurrence, this date or date-time becomes the last instance of the recurrence. If specified as a date-time value, then it MUST be specified in an UTC time format. If not present, and the COUNT rule part is also not present, the RRULE is considered to repeat forever.<br/>URI: [ncal:until](https://w3id.org/semanticdesktop/ncal#until)<br/>Exact mappings: [legacy_ncal:until](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#until) | <sub>0..\*</sub><br/>datetime | [RecurrenceRule](#recurrencerule) |
| <a id="slot-url"></a>**url**<br/>This property defines a Uniform Resource Locator (URL) associated with the iCalendar object. Inspired by the RFC 2445 sec. 4.8.4.6. Original range had been specified as URI.<br/>URI: [ncal:url](https://w3id.org/semanticdesktop/ncal#url)<br/>Exact mappings: [legacy_ncal:url](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#url) | <sub>0..1</sub><br/>[Resource](#resource) | [Event](#event), [Freebusy](#freebusy), [Journal](#journal), [Todo](#todo), [UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo) |
| <a id="slot-version"></a>**version**<br/>This property specifies the identifier corresponding to the highest version number or the minimum and maximum range of the iCalendar specification that is required in order to interpret the iCalendar object. Defined in RFC 2445 sec. 4.7.4<br/>URI: [ncal:version](https://w3id.org/semanticdesktop/ncal#version)<br/>Exact mappings: [legacy_ncal:version](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#version)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#generatorOption](https://w3id.org/semanticdesktop/nie#generatorOption) | <sub>0..\*</sub><br/>string | [Calendar](#calendar) |
| <a id="slot-wkst"></a>**wkst**<br/>The day that's counted as the start of the week. It is used to disambiguate the byweekno rule. Defined in RFC 2445 sec. 4.3.10<br/>URI: [ncal:wkst](https://w3id.org/semanticdesktop/ncal#wkst)<br/>Exact mappings: [legacy_ncal:wkst](http://www.semanticdesktop.org/ontologies/2007/04/02/ncal#wkst) | <sub>0..1</sub><br/>[Weekday](#weekday) | [RecurrenceRule](#recurrencerule) |

