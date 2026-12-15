
# NCAL


**metamodel version:** 1.12.0

**version:** 0.1.0


The NCAL vocabulary, adapted from its upstream source.


## Class Diagram

![class_diagram](images/class_diagram.svg)

## ERD Diagram

![erd_diagram](images/erd_diagram.svg)

## Classes


### AccessClassification

Access classification of a calendar component. Introduced to express 
the set of values for the ncal:class property. The user may use instances
provided with this ontology or create his/her own with desired semantics.
See the documentation of ncal:class for details.

![class_accessclassification_erd](images/class_accessclassification_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[UnionOfEventJournalTodo](#unionofeventjournaltodo)** : class  <sub>0..1</sub> 




### Alarm

Provide a grouping of component properties that define an alarm.

![class_alarm_erd](images/class_alarm_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[description](#description)** | <sub>0..\*</sub> | string | A more complete description of the calendar component, than that provided by the ncal:summary property.Inspired by RFC 2445 sec. 4.8.1.5 with following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the descriptionAltRep property. |
| **[attendee](#attendee)** | <sub>0..\*</sub> | [Attendee](#attendee) | The property defines an "Attendee" within a calendar component. Inspired by RFC 2445 sec. 4.8.4.1. Originally this property accepted many parameters. The Attendee class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. The RFC stated that whenever this property is attached to a Valarm instance, the Attendee cannot have any parameters apart from involvedContact. |
| **[attach](#attach)** | <sub>0..\*</sub> | [Attachment](#attachment) | The property provides the capability to associate a document object with a calendar component. Defined in the RFC 2445 sec. 4.8.1.1 |
| **[descriptionAltRep](#descriptionaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the calendar entity description. Introduced to cover the ALTREP parameter of the DESCRIPTION property. See documentation of ncal:description for details. |
| **[duration](#duration)** | <sub>0..1</sub> | xsdDuration | The property specifies a positive duration of time. Inspired by RFC 2445 sec. 4.8.2.5 |
| **[summary](#summary)** | <sub>0..\*</sub> | string | Defines a short summary or subject for the calendar component. Inspired by RFC 2445 sec 4.8.1.12 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the summaryAltRep property. |
| **[summaryAltRep](#summaryaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the comment. Introduced to cover the ALTREP parameter of the SUMMARY property. See documentation of ncal:summary for details. |
| **[trigger](#trigger)** | <sub>0..\*</sub> | [Trigger](#trigger) | This property specifies when an alarm will trigger. Inspired by RFC 2445 sec. 4.8.6.3 Originally the value of this property could accept two types : duration and date-time. To express this fact a Trigger class has been introduced. It also has a related property to account for the RELATED parameter. |
| **[action](#action)** | <sub>0..\*</sub> | [AlarmAction](#alarmaction) | This property defines the action to be invoked when an alarm is triggered. Inspired by RFC 2445 sec 4.8.6.1. Originally this property had a limited set of values. They are expressed as instances of the AlarmAction class. |
| **[repeat](#repeat)** | <sub>0..1</sub> | integer | This property defines the number of time the alarm should be repeated, after the initial trigger. Inspired by RFC 2445 sec. 4.8.6.2 |

#### Parents

 * [UnionOfAlarmEventFreebusyJournalTodo](#unionofalarmeventfreebusyjournaltodo)

#### Uses

 *  mixin: [UnionOfAlarmEventFreebusyTodo](#unionofalarmeventfreebusytodo)
 *  mixin: [UnionOfAlarmEventJournalTodo](#unionofalarmeventjournaltodo)
 *  mixin: [UnionOfAlarmEventTodo](#unionofalarmeventtodo)




### AlarmAction

Action to be performed on alarm. This class has been introduced to express the limited set of values of the ncal:action property. Please refer to the documentation of ncal:action for details.

![class_alarmaction_erd](images/class_alarmaction_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[Alarm](#alarm)** : action  <sub>0..\*</sub> 




### Attachment

An object attached to a calendar entity. This class has been introduced to serve as a structured value of the ncal:attach property. See the documentation of ncal:attach for details.

![class_attachment_erd](images/class_attachment_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[attachmentContent](#attachmentcontent)** | <sub>0..\*</sub> | string | The uri of the attachment. Created to express the actual value of the ATTACH property defined in RFC 2445 sec. 4.8.1.1. This property expresses the BINARY datatype of that property. see ncal:attachmentUri for the URI datatype. |
| **[attachmentUri](#attachmenturi)** | <sub>0..1</sub> | [Resource](#resource) | The uri of the attachment. Created to express the actual value of the ATTACH property defined in RFC 2445 sec. 4.8.1.1. This property expresses the default URI datatype of that property. see ncal:attachmentContents for the BINARY datatype. |
| **[encoding](#encoding)** | <sub>0..1</sub> | [AttachmentEncoding](#attachmentencoding) | To specify an alternate inline encoding for the property value. Inspired by RFC 2445 sec. 4.2.7. Originally this property had a limited vocabulary. ('8BIT' and 'BASE64'). The terms of this vocabulary have been expressed as instances of the AttachmentEncoding class |
| **[fmttype](#fmttype)** | <sub>0..1</sub> | string | To specify the content type of a referenced object. Inspired by RFC 2445 sec. 4.2.8. The value of this property should be an IANA-registered content type (e.g. application/binary) |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[UnionOfAlarmEventJournalTodo](#unionofalarmeventjournaltodo)** : attach  <sub>0..\*</sub> 




### AttachmentEncoding

Attachment encoding. This class has been introduced to express the limited vocabulary of values for the ncal:encoding property. See the documentation of ncal:encoding for details.

![class_attachmentencoding_erd](images/class_attachmentencoding_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[Attachment](#attachment)** : encoding  <sub>0..1</sub> 




### Attendee

An attendee of an event. This class has been introduced to serve as the range for ncal:attendee property. See documentation of ncal:attendee for details.

![class_attendee_erd](images/class_attendee_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[dir](#dir)** | <sub>0..\*</sub> | [Resource](#resource) | Specifies a reference to a directory entry associated with the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.6. Originally the data type of the value of this parameter was URI (Usually an LDAP URI). This has been expressed as rdfs:resource. |
| **[involvedContact](#involvedcontact)** | <sub>0..\*</sub> | [Resource](#resource) | A contact of the Attendee or the organizer involved in an event or other calendar entity. This property has been introduced to express the actual value of the ATTENDEE and ORGANIZER properties. The contact will also represent the CN parameter of those properties. See documentation of ncal:attendee or ncal:organizer for more details. |
| **[sentBy](#sentby)** | <sub>0..\*</sub> | [Resource](#resource) | To specify the calendar user that is acting on behalf of the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.18. The original data type of this property was a mailto: URI. This has been changed to nco:Contact to promote integration between NCO and NCAL. |
| **[cutype](#cutype)** | <sub>0..\*</sub> | [CalendarUserType](#calendarusertype) | To specify the type of calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.3. This parameter has a limited vocabulary. The terms that may serve as values for this property have been expressed as instances of CalendarUserType class. The user may use instances provided with this ontology or create his own. |
| **[delegatedFrom](#delegatedfrom)** | <sub>0..\*</sub> | [Resource](#resource) | To specify the calendar users that have delegated their participation to the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.4. Originally the value type for this property was CAL-ADDRESS. This has been expressed as nco:Contact to promote integration between NCAL and NCO. |
| **[delegatedTo](#delegatedto)** | <sub>0..\*</sub> | [Resource](#resource) | To specify the calendar users to whom the calendar user specified by the property has delegated participation. Inspired by RFC 2445 sec. 4.2.5. Originally the value type for this parameter was CAL-ADDRESS. This has been expressed as nco:Contact to promote integration between NCAL and NCO. |
| **[member](#member)** | <sub>0..\*</sub> | [Resource](#resource) | To specify the group or list membership of the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.11. Originally this parameter had a value type of CAL-ADDRESS. This has been expressed as nco:Contact to promote integration between NCAL and NCO |
| **[partstat](#partstat)** | <sub>0..\*</sub> | [ParticipationStatus](#participationstatus) | To specify the participation status for the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.12. Originally this parameter had three sets of allowed values. Which set applied to a particular case - depended on the type of calendar entity this parameter occured in. (event, todo, journal entry). This would be awkward to model in RDF so a single ParticipationStatus class has been introduced. Terms of the values vocabulary are expressed as instances of this class. Users are advised to pay attention which instances they use. |
| **[role](#role)** | <sub>0..\*</sub> | [AttendeeRole](#attendeerole) | To specify the participation role for the calendar user specified by the property. Inspired by the RFC 2445 sec. 4.2.16. Originally this property had a limited vocabulary for values. The terms of that vocabulary have been expressed as instances of the AttendeeRole class. |
| **[rsvp](#rsvp)** | <sub>0..1</sub> | boolean | To specify whether there is an expectation of a favor of a reply from the calendar user specified by the property value. Inspired by RFC 2445 sec. 4.2.17 |

#### Parents

 * [AttendeeOrOrganizer](#attendeeororganizer) - A common superclass for ncal:Attendee and ncal:Organizer.

#### Referenced by:

 *  **[UnionOfAlarmEventFreebusyJournalTodo](#unionofalarmeventfreebusyjournaltodo)** : attendee  <sub>0..\*</sub> 




### AttendeeOrOrganizer

A common superclass for ncal:Attendee and ncal:Organizer.

![class_attendeeororganizer_erd](images/class_attendeeororganizer_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[dir](#dir)** | <sub>0..\*</sub> | [Resource](#resource) | Specifies a reference to a directory entry associated with the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.6. Originally the data type of the value of this parameter was URI (Usually an LDAP URI). This has been expressed as rdfs:resource. |
| **[involvedContact](#involvedcontact)** | <sub>0..\*</sub> | [Resource](#resource) | A contact of the Attendee or the organizer involved in an event or other calendar entity. This property has been introduced to express the actual value of the ATTENDEE and ORGANIZER properties. The contact will also represent the CN parameter of those properties. See documentation of ncal:attendee or ncal:organizer for more details. |
| **[sentBy](#sentby)** | <sub>0..\*</sub> | [Resource](#resource) | To specify the calendar user that is acting on behalf of the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.18. The original data type of this property was a mailto: URI. This has been changed to nco:Contact to promote integration between NCO and NCAL. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Children

 * [Attendee](#attendee) - An attendee of an event. This class has been introduced to serve as the range for ncal:attendee property. See documentation of ncal:attendee for details.
 * [Organizer](#organizer) - An organizer of an event. This class has been introduced to serve as a range of ncal:organizer property. See documentation of ncal:organizer for details.




### AttendeeRole

A role the attendee is going to play during an event. This class has been introduced to express the limited vocabulary for the values of ncal:role property. Please refer to the documentation of ncal:role for details.

![class_attendeerole_erd](images/class_attendeerole_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[Attendee](#attendee)** : role  <sub>0..\*</sub> 




### BydayRulePart

Expresses the compound value of a byday part of a recurrence rule. It stores the weekday and the integer modifier. Inspired by RFC 2445 sec. 4.3.10

![class_bydayrulepart_erd](images/class_bydayrulepart_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[bydayModifier](#bydaymodifier)** | <sub>0..1</sub> | integer | An integer modifier for the BYDAY rule part. Each BYDAY value can also be preceded by a positive (+n) or negative (-n) integer. If present, this indicates the nth occurrence of the specific day within the MONTHLY or YEARLY RRULE. For example, within a MONTHLY rule, +1MO (or simply 1MO) represents the first Monday within the month, whereas -1MO represents the last Monday of the month. If an integer modifier is not present, it means all days of this type within the specified frequency. For example, within a MONTHLY rule, MO represents all Mondays within the month. Inspired by RFC 2445 sec. 4.3.10 |
| **[bydayWeekday](#bydayweekday)** | <sub>0..\*</sub> | [Weekday](#weekday) | Connects a BydayRulePath with a weekday. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[RecurrenceRule](#recurrencerule)** : byday  <sub>0..\*</sub> 




### Calendar

A calendar. Inspirations for this class can be traced to the VCALENDAR component defined in RFC 2445 sec. 4.4, but it may just as well be used to represent any kind of Calendar.

![class_calendar_erd](images/class_calendar_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[calscale](#calscale)** | <sub>0..1</sub> | [CalendarScale](#calendarscale) | This property defines the calendar scale used for the calendar information specified in the iCalendar object. Defined in RFC 2445 sec. 4.7.1 |
| **[component](#component)** | <sub>0..\*</sub> | [CalendarDataObject](#calendardataobject) | Links the Vcalendar instance with the calendar components. This property has no direct equivalent in the RFC specification. It has been introduced to express the containmnent relations. |
| **[method](#method)** | <sub>0..1</sub> | string | This property defines the iCalendar object method associated with the calendar object. Defined in RFC 2445 sec. 4.7.2 |
| **[prodid](#prodid)** | <sub>0..\*</sub> | string | This property specifies the identifier for the product that created the iCalendar object. Defined in RFC 2445 sec. 4.7.2 |
| **[version](#version)** | <sub>0..\*</sub> | string | This property specifies the identifier corresponding to the highest version number or the minimum and maximum range of the iCalendar specification that is required in order to interpret the iCalendar object. Defined in RFC 2445 sec. 4.7.4 |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.




### CalendarDataObject

A DataObject found in a calendar. It is usually interpreted as one of the calendar entity types (e.g. Event, Journal, Todo etc.)

![class_calendardataobject_erd](images/class_calendardataobject_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[Calendar](#calendar)** : component  <sub>0..\*</sub> 
 *  **[UnionOfEventTodo](#unionofeventtodo)** : hasAlarm  <sub>0..\*</sub> 




### CalendarScale

A calendar scale. This class has been introduced to provide the limited vocabulary for the ncal:calscale property.

![class_calendarscale_erd](images/class_calendarscale_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[Calendar](#calendar)** : calscale  <sub>0..1</sub> 




### CalendarUserType

A calendar user type. This class has been introduced to express the limited vocabulary for the ncal:cutype property. See documentation of ncal:cutype for details.

![class_calendarusertype_erd](images/class_calendarusertype_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[Attendee](#attendee)** : cutype  <sub>0..\*</sub> 




### Event

Provide a grouping of component properties that describe an event.

![class_event_erd](images/class_event_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[description](#description)** | <sub>0..\*</sub> | string | A more complete description of the calendar component, than that provided by the ncal:summary property.Inspired by RFC 2445 sec. 4.8.1.5 with following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the descriptionAltRep property. |
| **[attendee](#attendee)** | <sub>0..\*</sub> | [Attendee](#attendee) | The property defines an "Attendee" within a calendar component. Inspired by RFC 2445 sec. 4.8.4.1. Originally this property accepted many parameters. The Attendee class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. The RFC stated that whenever this property is attached to a Valarm instance, the Attendee cannot have any parameters apart from involvedContact. |
| **[attach](#attach)** | <sub>0..\*</sub> | [Attachment](#attachment) | The property provides the capability to associate a document object with a calendar component. Defined in the RFC 2445 sec. 4.8.1.1 |
| **[categories](#categories)** | <sub>0..\*</sub> | string | Categories for a calendar component. Inspired by RFC 2445 sec 4.8.1.2 with the following reservations: The LANGUAGE parameter has been discarded. Please use xml:lang literals to express multiple languages. This property can specify multiple comma-separated categories. The order of categories doesn't matter. Please use a separate triple for each category. |
| **[class](#class)** | <sub>0..1</sub> | [AccessClassification](#accessclassification) | Defines the access classification for a calendar component. Inspired by RFC 2445 sec. 4.8.1.3 with the following reservations: this property has limited vocabulary. Possible values are: PUBLIC, PRIVATE and CONFIDENTIAL. The default is PUBLIC. Those values are expressed as instances of the AccessClassification class. The user may create his/her own if necessary. |
| **[comment](#comment)** | <sub>0..\*</sub> | string | Non-processing information intended to provide a comment to the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the commentAltRep property. |
| **[commentAltRep](#commentaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the comment. Introduced to cover the ALTREP parameter of the COMMENT property. See documentation of ncal:comment for details. |
| **[contact](#contact)** | <sub>0..\*</sub> | string | The property is used to represent contact information or alternately a reference to contact information associated with the calendar component. Inspired by RFC 2445 sec. 4.8.4.2 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the contactAltRep property.RFC doesn't define any format for the string. |
| **[contactAltRep](#contactaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the contact property. Introduced to cover the ALTREP parameter of the CONTACT property. See documentation of ncal:contact for details. |
| **[created](#created)** | <sub>0..1</sub> | datetime | This property specifies the date and time that the calendar information was created by the calendar user agent in the calendar store. Note: This is analogous to the creation date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.1. Note that this property is a subproperty of nie:created. The domain of nie:created is nie:DataObject. It is not a superclass of UnionOf_Vevent_Vjournal_Vtodo, but since that union is conceived as an 'abstract' class, and in real-life all resources referenced by this property will also be DataObjects, than this shouldn't cause too much of a problem. Note that RFC allows ONLY UTC time values for this property. |
| **[descriptionAltRep](#descriptionaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the calendar entity description. Introduced to cover the ALTREP parameter of the DESCRIPTION property. See documentation of ncal:description for details. |
| **[dtend](#dtend)** | <sub>0..1</sub> | [NcalDateTime](#ncaldatetime) | This property specifies the date and time that a calendar component ends. Inspired by RFC 2445 sec. 4.8.2.2 |
| **[dtstamp](#dtstamp)** | <sub>0..1</sub> | datetime | The property indicates the date/time that the instance of the iCalendar object was created. Inspired by RFC 2445 sec. 4.8.7.1. Note that the RFC allows ONLY UTC values for this property. |
| **[dtstart](#dtstart)** | <sub>0..1</sub> | [NcalDateTime](#ncaldatetime) | This property specifies when the calendar component begins. Inspired by RFC 2445 sec. 4.8.2.4 |
| **[duration](#duration)** | <sub>0..1</sub> | xsdDuration | The property specifies a positive duration of time. Inspired by RFC 2445 sec. 4.8.2.5 |
| **[exdate](#exdate)** | <sub>0..\*</sub> | [NcalDateTime](#ncaldatetime) | This property defines the list of date/time exceptions for a recurring calendar component. Inspired by RFC 2445 sec. 4.8.5.1 |
| **[exrule](#exrule)** | <sub>0..\*</sub> | [RecurrenceRule](#recurrencerule) | This property defines a rule or repeating pattern for an exception to a recurrence set. Inspired by RFC 2445 sec. 4.8.5.2. |
| **[geo](#geo)** | <sub>0..1</sub> | [Resource](#resource) | This property specifies information related to the global position for the activity specified by a calendar component. Inspired by RFC 2445 sec. 4.8.1.6 |
| **[hasAlarm](#hasalarm)** | <sub>0..\*</sub> | [CalendarDataObject](#calendardataobject) | Links an event or a todo with a DataObject that can be interpreted as an alarm. This property has no direct equivalent in the RFC 2445. It has been provided to express this relation. |
| **[lastModified](#lastmodified)** | <sub>0..1</sub> | datetime | The property specifies the date and time that the information associated with the calendar component was last revised in the calendar store. Note: This is analogous to the modification date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.3. Note that the RFC allows ONLY UTC time values for this property. |
| **[location](#location)** | <sub>0..1</sub> | string | Defines the intended venue for the activity defined by a calendar component. Inspired by RFC 2445 sec 4.8.1.7 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the locationAltRep property. |
| **[locationAltRep](#locationaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the event or todo location. Introduced to cover the ALTREP parameter of the LOCATION property. See documentation of ncal:location for details. |
| **[ncalRelation](#ncalrelation)** | <sub>0..\*</sub> | string | A common superproperty for all types of ncal relations. It is not to be used directly. |
| **[organizer](#organizer)** | <sub>0..\*</sub> | [Organizer](#organizer) | The property defines the organizer for a calendar component. Inspired by RFC 2445 sec. 4.8.4.3. Originally this property accepted many parameters. The Organizer class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. |
| **[priority](#priority)** | <sub>0..1</sub> | integer | The property defines the relative priority for a calendar component. Inspired by RFC 2445 sec. 4.8.1.9 |
| **[rdate](#rdate)** | <sub>0..\*</sub> | [NcalTimeEntity](#ncaltimeentity) | This property defines the list of date/times for a recurrence set. Inspired by RFC 2445 sec. 4.8.5.3. Note that RFC allows both DATE, DATE-TIME and PERIOD values for this property. That's why the range has been set to NcalTimeEntity. |
| **[recurrenceId](#recurrenceid)** | <sub>0..1</sub> | [RecurrenceIdentifier](#recurrenceidentifier) | This property is used in conjunction with the "UID" and "SEQUENCE" property to identify a specific instance of a recurring "VEVENT", "VTODO" or "VJOURNAL" calendar component. The property value is the effective value of the "DTSTART" property of the recurrence instance. Inspired by the RFC 2445 sec. 4.8.4.4 |
| **[relatedToChild](#relatedtochild)** | <sub>0..\*</sub> | string | The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with RELTYPE=CHILD parameter. |
| **[relatedToParent](#relatedtoparent)** | <sub>0..\*</sub> | string | The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided that it is more natural to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with no RELTYPE parameter (the default value is PARENT), or with explicit RELTYPE=PARENT parameter. |
| **[relatedToSibling](#relatedtosibling)** | <sub>0..\*</sub> | string | The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided that it is more natural to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with RELTYPE=SIBLING parameter. |
| **[requestStatus](#requeststatus)** | <sub>0..1</sub> | [RequestStatus](#requeststatus) | This property defines the status code returned for a scheduling request. Inspired by RFC 2445 sec. 4.8.8.2. Original value of this property was a four-element structure. The RequestStatus class has been introduced to express it. In RFC 2445 this property could have the LANGUAGE parameter. This has been discarded in this ontology. Use xml:lang literals to express it if necessary. |
| **[resources](#resources)** | <sub>0..\*</sub> | string | Defines the equipment or resources anticipated for an activity specified by a calendar entity. Inspired by RFC 2445 sec. 4.8.1.10 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the resourcesAltRep property. This property specifies multiple resources. The order is not important. it is recommended to introduce a separate triple for each resource. |
| **[resourcesAltRep](#resourcesaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the resources needed for an event or todo. Introduced to cover the ALTREP parameter of the resources property. See documentation for ncal:resources for details. |
| **[rrule](#rrule)** | <sub>0..\*</sub> | [RecurrenceRule](#recurrencerule) | This property defines a rule or repeating pattern for recurring events, to-dos, or time zone definitions. sec. 4.8.5.4 |
| **[sequence](#sequence)** | <sub>0..1</sub> | integer | This property defines the revision sequence number of the calendar component within a sequence of revisions. Inspired by RFC 2445 sec. 4.8.7.4 |
| **[summary](#summary)** | <sub>0..\*</sub> | string | Defines a short summary or subject for the calendar component. Inspired by RFC 2445 sec 4.8.1.12 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the summaryAltRep property. |
| **[summaryAltRep](#summaryaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the comment. Introduced to cover the ALTREP parameter of the SUMMARY property. See documentation of ncal:summary for details. |
| **[trigger](#trigger)** | <sub>0..\*</sub> | [Trigger](#trigger) | This property specifies when an alarm will trigger. Inspired by RFC 2445 sec. 4.8.6.3 Originally the value of this property could accept two types : duration and date-time. To express this fact a Trigger class has been introduced. It also has a related property to account for the RELATED parameter. |
| **[uid](#uid)** | <sub>0..1</sub> | string | This property defines the persistent, globally unique identifier for the calendar component. Inspired by the RFC 2445 sec 4.8.4.7 |
| **[url](#url)** | <sub>0..1</sub> | [Resource](#resource) | This property defines a Uniform Resource Locator (URL) associated with the iCalendar object. Inspired by the RFC 2445 sec. 4.8.4.6. Original range had been specified as URI. |
| **[eventStatus](#eventstatus)** | <sub>0..1</sub> | [EventStatus](#eventstatus) | Defines the overall status or confirmation for an Event. Based on the STATUS property defined in RFC 2445 sec. 4.8.1.11. |
| **[transp](#transp)** | <sub>0..1</sub> | [TimeTransparency](#timetransparency) | Defines whether an event is transparent or not to busy time searches. Inspired by RFC 2445 sec.4.8.2.7. Values for this property can be chosen from a limited vocabulary. To express this a TimeTransparency class has been introduced. |

#### Parents

 * [UnionOfAlarmEventFreebusyJournalTodo](#unionofalarmeventfreebusyjournaltodo)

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

![class_eventstatus_erd](images/class_eventstatus_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[Event](#event)** : eventStatus  <sub>0..1</sub> 




### Freebusy

Provide a grouping of component properties that describe either a request for free/busy time, describe a response to a request for free/busy time or describe a published set of busy time.

![class_freebusy_erd](images/class_freebusy_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[attendee](#attendee)** | <sub>0..\*</sub> | [Attendee](#attendee) | The property defines an "Attendee" within a calendar component. Inspired by RFC 2445 sec. 4.8.4.1. Originally this property accepted many parameters. The Attendee class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. The RFC stated that whenever this property is attached to a Valarm instance, the Attendee cannot have any parameters apart from involvedContact. |
| **[comment](#comment)** | <sub>0..\*</sub> | string | Non-processing information intended to provide a comment to the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the commentAltRep property. |
| **[commentAltRep](#commentaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the comment. Introduced to cover the ALTREP parameter of the COMMENT property. See documentation of ncal:comment for details. |
| **[contact](#contact)** | <sub>0..\*</sub> | string | The property is used to represent contact information or alternately a reference to contact information associated with the calendar component. Inspired by RFC 2445 sec. 4.8.4.2 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the contactAltRep property.RFC doesn't define any format for the string. |
| **[contactAltRep](#contactaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the contact property. Introduced to cover the ALTREP parameter of the CONTACT property. See documentation of ncal:contact for details. |
| **[dtend](#dtend)** | <sub>0..1</sub> | [NcalDateTime](#ncaldatetime) | This property specifies the date and time that a calendar component ends. Inspired by RFC 2445 sec. 4.8.2.2 |
| **[dtstamp](#dtstamp)** | <sub>0..1</sub> | datetime | The property indicates the date/time that the instance of the iCalendar object was created. Inspired by RFC 2445 sec. 4.8.7.1. Note that the RFC allows ONLY UTC values for this property. |
| **[dtstart](#dtstart)** | <sub>0..1</sub> | [NcalDateTime](#ncaldatetime) | This property specifies when the calendar component begins. Inspired by RFC 2445 sec. 4.8.2.4 |
| **[duration](#duration)** | <sub>0..1</sub> | xsdDuration | The property specifies a positive duration of time. Inspired by RFC 2445 sec. 4.8.2.5 |
| **[organizer](#organizer)** | <sub>0..\*</sub> | [Organizer](#organizer) | The property defines the organizer for a calendar component. Inspired by RFC 2445 sec. 4.8.4.3. Originally this property accepted many parameters. The Organizer class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. |
| **[requestStatus](#requeststatus)** | <sub>0..1</sub> | [RequestStatus](#requeststatus) | This property defines the status code returned for a scheduling request. Inspired by RFC 2445 sec. 4.8.8.2. Original value of this property was a four-element structure. The RequestStatus class has been introduced to express it. In RFC 2445 this property could have the LANGUAGE parameter. This has been discarded in this ontology. Use xml:lang literals to express it if necessary. |
| **[uid](#uid)** | <sub>0..1</sub> | string | This property defines the persistent, globally unique identifier for the calendar component. Inspired by the RFC 2445 sec 4.8.4.7 |
| **[url](#url)** | <sub>0..1</sub> | [Resource](#resource) | This property defines a Uniform Resource Locator (URL) associated with the iCalendar object. Inspired by the RFC 2445 sec. 4.8.4.6. Original range had been specified as URI. |
| **[freebusy](#freebusy)** | <sub>0..\*</sub> | [FreebusyPeriod](#freebusyperiod) | The property defines one or more free or busy time intervals. Inspired by RFC 2445 sec. 4.8.2.6. Note that the periods specified by this property can only be expressed with UTC times. Originally this property could have many comma-separated values. Please use a separate triple for each value. |

#### Parents

 * [UnionOfAlarmEventFreebusyJournalTodo](#unionofalarmeventfreebusyjournaltodo)

#### Uses

 *  mixin: [UnionOfAlarmEventFreebusyTodo](#unionofalarmeventfreebusytodo)
 *  mixin: [UnionOfEventFreebusy](#unionofeventfreebusy)
 *  mixin: [UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo)
 *  mixin: [UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo](#unionoftimezoneobservanceeventfreebusyjournaltimezonetodo)
 *  mixin: [UnionOfTimezoneObservanceEventFreebusyTimezoneTodo](#unionoftimezoneobservanceeventfreebusytimezonetodo)




### FreebusyPeriod

An aggregate of a period and a freebusy type. This class has been introduced to serve as a range of the ncal:freebusy property. See documentation for ncal:freebusy for details. Note that the specification of freebusy property states that the period is to be expressed using UTC time, so the timezone properties should NOT be used for instances of this class.

![class_freebusyperiod_erd](images/class_freebusyperiod_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[periodBegin](#periodbegin)** | <sub>0..1</sub> | datetime | Beginng of a period. Inspired by the first part of a structured value of the PERIOD datatype specified in RFC 2445 sec. 4.3.9 |
| **[periodDuration](#periodduration)** | <sub>0..1</sub> | xsdDuration | Duration of a period of time. Inspired by the second part of a structured value of the PERIOD datatype specified in RFC 2445 sec. 4.3.9. Note that a single NcalPeriod instance shouldn't have the periodEnd and periodDuration properties specified simultaneously. |
| **[periodEnd](#periodend)** | <sub>0..1</sub> | datetime | End of a period of time. Inspired by the second part of a structured value of a PERIOD datatype specified in RFC 2445 sec. 4.3.9. Note that a single NcalPeriod instance shouldn't have the periodEnd and periodDuration properties specified simultaneously. |
| **[fbtype](#fbtype)** | <sub>0..1</sub> | [FreebusyType](#freebusytype) | To specify the free or busy time type. Inspired by RFC 2445 sec. 4.2.9. The RFC specified a limited vocabulary for the values of this property. The terms of this vocabulary have been expressed as instances of the FreebusyType class. The user can use instances provided with this ontology or create his own. |

#### Parents

 * [NcalPeriod](#ncalperiod) - A period of time. Inspired by the PERIOD datatype specified in RFC 2445 sec. 4.3.9

#### Referenced by:

 *  **[Freebusy](#freebusy)** : freebusy  <sub>0..\*</sub> 




### FreebusyType

Type of a Freebusy indication. This class has been introduced to serve as a limited set of values for the ncal:fbtype property. See the documentation of ncal:fbtype for details.

![class_freebusytype_erd](images/class_freebusytype_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[FreebusyPeriod](#freebusyperiod)** : fbtype  <sub>0..1</sub> 




### Journal

Provide a grouping of component properties that describe a journal entry.

![class_journal_erd](images/class_journal_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[description](#description)** | <sub>0..\*</sub> | string | A more complete description of the calendar component, than that provided by the ncal:summary property.Inspired by RFC 2445 sec. 4.8.1.5 with following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the descriptionAltRep property. |
| **[attendee](#attendee)** | <sub>0..\*</sub> | [Attendee](#attendee) | The property defines an "Attendee" within a calendar component. Inspired by RFC 2445 sec. 4.8.4.1. Originally this property accepted many parameters. The Attendee class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. The RFC stated that whenever this property is attached to a Valarm instance, the Attendee cannot have any parameters apart from involvedContact. |
| **[attach](#attach)** | <sub>0..\*</sub> | [Attachment](#attachment) | The property provides the capability to associate a document object with a calendar component. Defined in the RFC 2445 sec. 4.8.1.1 |
| **[categories](#categories)** | <sub>0..\*</sub> | string | Categories for a calendar component. Inspired by RFC 2445 sec 4.8.1.2 with the following reservations: The LANGUAGE parameter has been discarded. Please use xml:lang literals to express multiple languages. This property can specify multiple comma-separated categories. The order of categories doesn't matter. Please use a separate triple for each category. |
| **[class](#class)** | <sub>0..1</sub> | [AccessClassification](#accessclassification) | Defines the access classification for a calendar component. Inspired by RFC 2445 sec. 4.8.1.3 with the following reservations: this property has limited vocabulary. Possible values are: PUBLIC, PRIVATE and CONFIDENTIAL. The default is PUBLIC. Those values are expressed as instances of the AccessClassification class. The user may create his/her own if necessary. |
| **[comment](#comment)** | <sub>0..\*</sub> | string | Non-processing information intended to provide a comment to the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the commentAltRep property. |
| **[commentAltRep](#commentaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the comment. Introduced to cover the ALTREP parameter of the COMMENT property. See documentation of ncal:comment for details. |
| **[contact](#contact)** | <sub>0..\*</sub> | string | The property is used to represent contact information or alternately a reference to contact information associated with the calendar component. Inspired by RFC 2445 sec. 4.8.4.2 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the contactAltRep property.RFC doesn't define any format for the string. |
| **[contactAltRep](#contactaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the contact property. Introduced to cover the ALTREP parameter of the CONTACT property. See documentation of ncal:contact for details. |
| **[created](#created)** | <sub>0..1</sub> | datetime | This property specifies the date and time that the calendar information was created by the calendar user agent in the calendar store. Note: This is analogous to the creation date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.1. Note that this property is a subproperty of nie:created. The domain of nie:created is nie:DataObject. It is not a superclass of UnionOf_Vevent_Vjournal_Vtodo, but since that union is conceived as an 'abstract' class, and in real-life all resources referenced by this property will also be DataObjects, than this shouldn't cause too much of a problem. Note that RFC allows ONLY UTC time values for this property. |
| **[descriptionAltRep](#descriptionaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the calendar entity description. Introduced to cover the ALTREP parameter of the DESCRIPTION property. See documentation of ncal:description for details. |
| **[dtstamp](#dtstamp)** | <sub>0..1</sub> | datetime | The property indicates the date/time that the instance of the iCalendar object was created. Inspired by RFC 2445 sec. 4.8.7.1. Note that the RFC allows ONLY UTC values for this property. |
| **[exdate](#exdate)** | <sub>0..\*</sub> | [NcalDateTime](#ncaldatetime) | This property defines the list of date/time exceptions for a recurring calendar component. Inspired by RFC 2445 sec. 4.8.5.1 |
| **[exrule](#exrule)** | <sub>0..\*</sub> | [RecurrenceRule](#recurrencerule) | This property defines a rule or repeating pattern for an exception to a recurrence set. Inspired by RFC 2445 sec. 4.8.5.2. |
| **[lastModified](#lastmodified)** | <sub>0..1</sub> | datetime | The property specifies the date and time that the information associated with the calendar component was last revised in the calendar store. Note: This is analogous to the modification date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.3. Note that the RFC allows ONLY UTC time values for this property. |
| **[ncalRelation](#ncalrelation)** | <sub>0..\*</sub> | string | A common superproperty for all types of ncal relations. It is not to be used directly. |
| **[organizer](#organizer)** | <sub>0..\*</sub> | [Organizer](#organizer) | The property defines the organizer for a calendar component. Inspired by RFC 2445 sec. 4.8.4.3. Originally this property accepted many parameters. The Organizer class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. |
| **[rdate](#rdate)** | <sub>0..\*</sub> | [NcalTimeEntity](#ncaltimeentity) | This property defines the list of date/times for a recurrence set. Inspired by RFC 2445 sec. 4.8.5.3. Note that RFC allows both DATE, DATE-TIME and PERIOD values for this property. That's why the range has been set to NcalTimeEntity. |
| **[recurrenceId](#recurrenceid)** | <sub>0..1</sub> | [RecurrenceIdentifier](#recurrenceidentifier) | This property is used in conjunction with the "UID" and "SEQUENCE" property to identify a specific instance of a recurring "VEVENT", "VTODO" or "VJOURNAL" calendar component. The property value is the effective value of the "DTSTART" property of the recurrence instance. Inspired by the RFC 2445 sec. 4.8.4.4 |
| **[relatedToChild](#relatedtochild)** | <sub>0..\*</sub> | string | The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with RELTYPE=CHILD parameter. |
| **[relatedToParent](#relatedtoparent)** | <sub>0..\*</sub> | string | The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided that it is more natural to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with no RELTYPE parameter (the default value is PARENT), or with explicit RELTYPE=PARENT parameter. |
| **[relatedToSibling](#relatedtosibling)** | <sub>0..\*</sub> | string | The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided that it is more natural to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with RELTYPE=SIBLING parameter. |
| **[requestStatus](#requeststatus)** | <sub>0..1</sub> | [RequestStatus](#requeststatus) | This property defines the status code returned for a scheduling request. Inspired by RFC 2445 sec. 4.8.8.2. Original value of this property was a four-element structure. The RequestStatus class has been introduced to express it. In RFC 2445 this property could have the LANGUAGE parameter. This has been discarded in this ontology. Use xml:lang literals to express it if necessary. |
| **[rrule](#rrule)** | <sub>0..\*</sub> | [RecurrenceRule](#recurrencerule) | This property defines a rule or repeating pattern for recurring events, to-dos, or time zone definitions. sec. 4.8.5.4 |
| **[sequence](#sequence)** | <sub>0..1</sub> | integer | This property defines the revision sequence number of the calendar component within a sequence of revisions. Inspired by RFC 2445 sec. 4.8.7.4 |
| **[summary](#summary)** | <sub>0..\*</sub> | string | Defines a short summary or subject for the calendar component. Inspired by RFC 2445 sec 4.8.1.12 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the summaryAltRep property. |
| **[summaryAltRep](#summaryaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the comment. Introduced to cover the ALTREP parameter of the SUMMARY property. See documentation of ncal:summary for details. |
| **[uid](#uid)** | <sub>0..1</sub> | string | This property defines the persistent, globally unique identifier for the calendar component. Inspired by the RFC 2445 sec 4.8.4.7 |
| **[url](#url)** | <sub>0..1</sub> | [Resource](#resource) | This property defines a Uniform Resource Locator (URL) associated with the iCalendar object. Inspired by the RFC 2445 sec. 4.8.4.6. Original range had been specified as URI. |
| **[journalStatus](#journalstatus)** | <sub>0..1</sub> | [JournalStatus](#journalstatus) | Defines the overall status or confirmation for a journal entry. Based on the STATUS property defined in RFC 2445 sec. 4.8.1.11. |

#### Parents

 * [UnionOfAlarmEventFreebusyJournalTodo](#unionofalarmeventfreebusyjournaltodo)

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

![class_journalstatus_erd](images/class_journalstatus_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[Journal](#journal)** : journalStatus  <sub>0..1</sub> 




### NcalDateTime

The source gives no description.

![class_ncaldatetime_erd](images/class_ncaldatetime_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[date](#date)** | <sub>0..1</sub> | date | Date an instance of NcalDateTime refers to. It was conceived to express values in DATE datatype specified in RFC 2445 4.3.4 |
| **[dateTime](#datetime)** | <sub>0..1</sub> | datetime | Representation of a date an instance of NcalDateTime actually refers to. It's purpose is to express values in DATE-TIME datatype, as defined in RFC 2445 sec. 4.3.5 |
| **[ncalTimezone](#ncaltimezone)** | <sub>0..1</sub> | [Timezone](#timezone) | The timezone instance that should be used to interpret an NcalDateTime. The purpose of this property is similar to the TZID parameter specified in RFC 2445 sec. 4.2.19 |

#### Parents

 * [NcalTimeEntity](#ncaltimeentity) - A time entity. Conceived as a common superclass for NcalDateTime and NcalPeriod. According to RFC 2445 both DateTime and Period can be interpreted in different timezones. The first case is explored in many properties. The second case is theoretically possible in ncal:rdate property. Therefore the timezone properties have been defined at this level.

#### Referenced by:

 *  **[UnionOfEventFreebusy](#unionofeventfreebusy)** : dtend  <sub>0..1</sub> 
 *  **[UnionOfTimezoneObservanceEventFreebusyTimezoneTodo](#unionoftimezoneobservanceeventfreebusytimezonetodo)** : dtstart  <sub>0..1</sub> 
 *  **[Todo](#todo)** : due  <sub>0..1</sub> 
 *  **[UnionOfEventJournalTimezoneTodo](#unionofeventjournaltimezonetodo)** : exdate  <sub>0..\*</sub> 
 *  **[RecurrenceIdentifier](#recurrenceidentifier)** : recurrenceIdDateTime  <sub>0..1</sub> 




### NcalPeriod

A period of time. Inspired by the PERIOD datatype specified in RFC 2445 sec. 4.3.9


#### Local class diagram

![class_ncalperiod_local](images/class_ncalperiod_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[periodBegin](#periodbegin)** | <sub>0..1</sub> | datetime | Beginng of a period. Inspired by the first part of a structured value of the PERIOD datatype specified in RFC 2445 sec. 4.3.9 |
| **[periodDuration](#periodduration)** | <sub>0..1</sub> | xsdDuration | Duration of a period of time. Inspired by the second part of a structured value of the PERIOD datatype specified in RFC 2445 sec. 4.3.9. Note that a single NcalPeriod instance shouldn't have the periodEnd and periodDuration properties specified simultaneously. |
| **[periodEnd](#periodend)** | <sub>0..1</sub> | datetime | End of a period of time. Inspired by the second part of a structured value of a PERIOD datatype specified in RFC 2445 sec. 4.3.9. Note that a single NcalPeriod instance shouldn't have the periodEnd and periodDuration properties specified simultaneously. |

#### Parents

 * [NcalTimeEntity](#ncaltimeentity) - A time entity. Conceived as a common superclass for NcalDateTime and NcalPeriod. According to RFC 2445 both DateTime and Period can be interpreted in different timezones. The first case is explored in many properties. The second case is theoretically possible in ncal:rdate property. Therefore the timezone properties have been defined at this level.

#### Children

 * [FreebusyPeriod](#freebusyperiod) - An aggregate of a period and a freebusy type. This class has been introduced to serve as a range of the ncal:freebusy property. See documentation for ncal:freebusy for details. Note that the specification of freebusy property states that the period is to be expressed using UTC time, so the timezone properties should NOT be used for instances of this class.




### NcalTimeEntity

A time entity. Conceived as a common superclass for NcalDateTime and NcalPeriod. According to RFC 2445 both DateTime and Period can be interpreted in different timezones. The first case is explored in many properties. The second case is theoretically possible in ncal:rdate property. Therefore the timezone properties have been defined at this level.

![class_ncaltimeentity_erd](images/class_ncaltimeentity_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Children

 * [NcalDateTime](#ncaldatetime) - The source gives no description.
 * [NcalPeriod](#ncalperiod) - A period of time. Inspired by the PERIOD datatype specified in RFC 2445 sec. 4.3.9

#### Referenced by:

 *  **[UnionOfTimezoneObservanceEventJournalTimezoneTodo](#unionoftimezoneobservanceeventjournaltimezonetodo)** : rdate  <sub>0..\*</sub> 




### Organizer

An organizer of an event. This class has been introduced to serve as a range of ncal:organizer property. See documentation of ncal:organizer for details.

![class_organizer_erd](images/class_organizer_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[dir](#dir)** | <sub>0..\*</sub> | [Resource](#resource) | Specifies a reference to a directory entry associated with the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.6. Originally the data type of the value of this parameter was URI (Usually an LDAP URI). This has been expressed as rdfs:resource. |
| **[involvedContact](#involvedcontact)** | <sub>0..\*</sub> | [Resource](#resource) | A contact of the Attendee or the organizer involved in an event or other calendar entity. This property has been introduced to express the actual value of the ATTENDEE and ORGANIZER properties. The contact will also represent the CN parameter of those properties. See documentation of ncal:attendee or ncal:organizer for more details. |
| **[sentBy](#sentby)** | <sub>0..\*</sub> | [Resource](#resource) | To specify the calendar user that is acting on behalf of the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.18. The original data type of this property was a mailto: URI. This has been changed to nco:Contact to promote integration between NCO and NCAL. |

#### Parents

 * [AttendeeOrOrganizer](#attendeeororganizer) - A common superclass for ncal:Attendee and ncal:Organizer.

#### Referenced by:

 *  **[UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo)** : organizer  <sub>0..\*</sub> 




### ParticipationStatus

Participation Status. This class has been introduced to express the limited vocabulary of values for the ncal:partstat property. See the documentation of ncal:partstat for details.

![class_participationstatus_erd](images/class_participationstatus_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[Attendee](#attendee)** : partstat  <sub>0..\*</sub> 




### RecurrenceFrequency

Frequency of a recurrence rule. This class has been introduced to express a limited set of allowed values for the ncal:freq property. See the documentation of ncal:freq for details.

![class_recurrencefrequency_erd](images/class_recurrencefrequency_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[RecurrenceRule](#recurrencerule)** : freq  <sub>0..1</sub> 




### RecurrenceIdentifier

Recurrence Identifier. Introduced to provide a structure for the value of ncal:recurrenceId property. See the documentation of ncal:recurrenceId for details.

![class_recurrenceidentifier_erd](images/class_recurrenceidentifier_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[range](#range)** | <sub>0..1</sub> | [RecurrenceIdentifierRange](#recurrenceidentifierrange) | To specify the effective range of recurrence instances from the instance specified by the recurrence identifier specified by the property. It is intended to express the RANGE parameter specified in RFC 2445 sec. 4.2.13. The set of possible values for this property is limited. See also the documentation for ncal:recurrenceId for more details. |
| **[recurrenceIdDateTime](#recurrenceiddatetime)** | <sub>0..1</sub> | [NcalDateTime](#ncaldatetime) | The date and time of a recurrence identifier. Provided to express the actual value of the ncal:recurrenceId property. See documentation for ncal:recurrenceId for details. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[UnionOfEventJournalTimezoneTodo](#unionofeventjournaltimezonetodo)** : recurrenceId  <sub>0..1</sub> 




### RecurrenceIdentifierRange

Recurrence Identifier Range. This class has been created to provide means to express the limited set of values for the ncal:range property. See documentation for ncal:range for details.

![class_recurrenceidentifierrange_erd](images/class_recurrenceidentifierrange_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[RecurrenceIdentifier](#recurrenceidentifier)** : range  <sub>0..1</sub> 




### RecurrenceRule

The source gives no description.

![class_recurrencerule_erd](images/class_recurrencerule_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[byday](#byday)** | <sub>0..\*</sub> | [BydayRulePart](#bydayrulepart) | Weekdays the recurrence should occur. Defined in RFC 2445 sec. 4.3.10 |
| **[byhour](#byhour)** | <sub>0..\*</sub> | integer | Hour of recurrence. Defined in RFC 2445 sec. 4.3.10 |
| **[byminute](#byminute)** | <sub>0..\*</sub> | integer | Minute of recurrence. Defined in RFC 2445 sec. 4.3.10 |
| **[bymonth](#bymonth)** | <sub>0..\*</sub> | integer | Number of the month of the recurrence. Valid values are integers from 1 (January) to 12 (December). Defined in RFC 2445 sec. 4.3.10 |
| **[bymonthday](#bymonthday)** | <sub>0..\*</sub> | integer | Day of the month when the event should recur. Defined in RFC 2445 sec. 4.3.10 |
| **[bysecond](#bysecond)** | <sub>0..\*</sub> | integer | Second of a recurrence. Defined in RFC 2445 sec. 4.3.10 |
| **[bysetpos](#bysetpos)** | <sub>0..\*</sub> | integer | The BYSETPOS rule part specify values which correspond to the nth occurrence within the set of events specified by the rule. Valid values are 1 to 366 or -366 to -1. It MUST only be used in conjunction with another BYxxx rule part. For example "the last work day of the month" could be represented as: RRULE: FREQ=MONTHLY; BYDAY=MO, TU, WE, TH, FR; BYSETPOS=-1. Each BYSETPOS value can include a positive (+n) or negative (-n) integer. If present, this indicates the nth occurrence of the specific occurrence within the set of events specified by the rule. Defined in RFC 2445 sec. 4.3.10 |
| **[byweekno](#byweekno)** | <sub>0..\*</sub> | integer | The number of the week an event should recur. Defined in RFC 2445 sec. 4.3.10 |
| **[byyearday](#byyearday)** | <sub>0..\*</sub> | integer | Day of the year the event should occur. Defined in RFC 2445 sec. 4.3.10 |
| **[count](#count)** | <sub>0..1</sub> | integer | How many times should an event be repeated. Defined in RFC 2445 sec. 4.3.10 |
| **[freq](#freq)** | <sub>0..1</sub> | [RecurrenceFrequency](#recurrencefrequency) | Frequency of a recurrence rule. Defined in RFC 2445 sec. 4.3.10 |
| **[interval](#interval)** | <sub>0..1</sub> | integer | The INTERVAL rule part contains a positive integer representing how often the recurrence rule repeats. The default value is "1", meaning every second for a SECONDLY rule, or every minute for a MINUTELY rule, every hour for an HOURLY rule, every day for a DAILY rule, every week for a WEEKLY rule, every month for a MONTHLY rule andevery year for a YEARLY rule. Defined in RFC 2445 sec. 4.3.10 |
| **[until](#until)** | <sub>0..\*</sub> | datetime | The UNTIL rule part defines a date-time value which bounds the recurrence rule in an inclusive manner. If the value specified by UNTIL is synchronized with the specified recurrence, this date or date-time becomes the last instance of the recurrence. If specified as a date-time value, then it MUST be specified in an UTC time format. If not present, and the COUNT rule part is also not present, the RRULE is considered to repeat forever. |
| **[wkst](#wkst)** | <sub>0..1</sub> | [Weekday](#weekday) | The day that's counted as the start of the week. It is used to disambiguate the byweekno rule. Defined in RFC 2445 sec. 4.3.10 |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[UnionOfEventJournalTodo](#unionofeventjournaltodo)** : exrule  <sub>0..\*</sub> 
 *  **[UnionOfTimezoneObservanceEventJournalTimezoneTodo](#unionoftimezoneobservanceeventjournaltimezonetodo)** : rrule  <sub>0..\*</sub> 




### RequestStatus

Request Status. A class that was introduced to provide a structure for the value of ncal:requestStatus property. See documentation for ncal:requestStatus for details.

![class_requeststatus_erd](images/class_requeststatus_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[requestStatusData](#requeststatusdata)** | <sub>0..\*</sub> | string | Additional data associated with a request status. Inspired by the third part of the structured value for the REQUEST-STATUS property defined in RFC 2445 sec. 4.8.8.2 ("Textual exception data. For example, the offending property name and value or complete property line") |
| **[returnStatus](#returnstatus)** | <sub>0..1</sub> | string | Short return status. Inspired by the first element of the structured value of the REQUEST-STATUS property described in RFC 2445 sec. 4.8.8.2. The short return status is a PERIOD character (US-ASCII decimal 46) separated 3-tuple of integers. For example, "3.1.1". The successive levels of integers provide for a successive level of status code granularity. The following are initial classes for the return status code. Individual iCalendar object methods will define specific return status codes for these classes. In addition, other classes for the return status code may be defined using the registration process defined later in this memo. 1.xx - Preliminary success. This class of status of status code indicates that the request has request has been initially processed but that completion is pending. 2.xx -Successful. This class of status code indicates that the request was completed successfuly. However, the exact status code can indicate that a fallback has been taken. 3.xx - Client Error. This class of status code indicates that the request was not successful. The error is the result of either a syntax or a semantic error in the client formatted request. Request should not be retried until the condition in the request is corrected. 4.xx - Scheduling Error. This class of status code indicates that the request was not successful. Some sort of error occurred within the calendaring and scheduling service, not directly related to the request itself. |
| **[statusDescription](#statusdescription)** | <sub>0..1</sub> | string | Longer return status description. Inspired by the second part of the structured value of the REQUEST-STATUS property defined in RFC 2445 sec. 4.8.8.2 |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo)** : requestStatus  <sub>0..1</sub> 




### Resource

Anything that has an identifier; the root of every module.

![class_resource_erd](images/class_resource_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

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




### TimeTransparency

Time transparency. Introduced to provide a way to express
the limited vocabulary for the values of ncal:transp property.
See documentation of ncal:transp for details.

![class_timetransparency_erd](images/class_timetransparency_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[Event](#event)** : transp  <sub>0..1</sub> 




### Timezone

Provide a grouping of component properties that defines a time zone.

![class_timezone_erd](images/class_timezone_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[exdate](#exdate)** | <sub>0..\*</sub> | [NcalDateTime](#ncaldatetime) | This property defines the list of date/time exceptions for a recurring calendar component. Inspired by RFC 2445 sec. 4.8.5.1 |
| **[lastModified](#lastmodified)** | <sub>0..1</sub> | datetime | The property specifies the date and time that the information associated with the calendar component was last revised in the calendar store. Note: This is analogous to the modification date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.3. Note that the RFC allows ONLY UTC time values for this property. |
| **[recurrenceId](#recurrenceid)** | <sub>0..1</sub> | [RecurrenceIdentifier](#recurrenceidentifier) | This property is used in conjunction with the "UID" and "SEQUENCE" property to identify a specific instance of a recurring "VEVENT", "VTODO" or "VJOURNAL" calendar component. The property value is the effective value of the "DTSTART" property of the recurrence instance. Inspired by the RFC 2445 sec. 4.8.4.4 |
| **[comment](#comment)** | <sub>0..\*</sub> | string | Non-processing information intended to provide a comment to the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the commentAltRep property. |
| **[commentAltRep](#commentaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the comment. Introduced to cover the ALTREP parameter of the COMMENT property. See documentation of ncal:comment for details. |
| **[dtstart](#dtstart)** | <sub>0..1</sub> | [NcalDateTime](#ncaldatetime) | This property specifies when the calendar component begins. Inspired by RFC 2445 sec. 4.8.2.4 |
| **[rdate](#rdate)** | <sub>0..\*</sub> | [NcalTimeEntity](#ncaltimeentity) | This property defines the list of date/times for a recurrence set. Inspired by RFC 2445 sec. 4.8.5.3. Note that RFC allows both DATE, DATE-TIME and PERIOD values for this property. That's why the range has been set to NcalTimeEntity. |
| **[rrule](#rrule)** | <sub>0..\*</sub> | [RecurrenceRule](#recurrencerule) | This property defines a rule or repeating pattern for recurring events, to-dos, or time zone definitions. sec. 4.8.5.4 |
| **[daylight](#daylight)** | <sub>0..1</sub> | [TimezoneObservance](#timezoneobservance) | Links a timezone with it's daylight observance. This property has no direct equivalent in the RFC 2445. It has been inspired by the structure of the Vtimezone component defined in sec.4.6.5 |
| **[standard](#standard)** | <sub>0..1</sub> | [TimezoneObservance](#timezoneobservance) | Links the timezone with the standard timezone observance. This property has no direct equivalent in the RFC 2445. It has been inspired by the structure of the Vtimezone component defined in sec.4.6.5 |
| **[tzid](#tzid)** | <sub>0..1</sub> | string | This property specifies the text value that uniquely identifies the "VTIMEZONE" calendar component. Inspired by RFC 2445 sec 4.8.3.1 |
| **[tzurl](#tzurl)** | <sub>0..\*</sub> | [Resource](#resource) | The TZURL provides a means for a VTIMEZONE component to point to a network location that can be used to retrieve an up-to- date version of itself. Inspired by RFC 2445 sec. 4.8.3.5. Originally the range of this property had been specified as URI. |

#### Parents

 * [UnionOfEventJournalTimezoneTodo](#unionofeventjournaltimezonetodo)

#### Uses

 *  mixin: [UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo](#unionoftimezoneobservanceeventfreebusyjournaltimezonetodo)
 *  mixin: [UnionOfTimezoneObservanceEventFreebusyTimezoneTodo](#unionoftimezoneobservanceeventfreebusytimezonetodo)
 *  mixin: [UnionOfTimezoneObservanceEventJournalTimezoneTodo](#unionoftimezoneobservanceeventjournaltimezonetodo)

#### Referenced by:

 *  **[NcalDateTime](#ncaldatetime)** : ncalTimezone  <sub>0..1</sub> 




### TimezoneObservance

The source gives no description.

![class_timezoneobservance_erd](images/class_timezoneobservance_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[comment](#comment)** | <sub>0..\*</sub> | string | Non-processing information intended to provide a comment to the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the commentAltRep property. |
| **[commentAltRep](#commentaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the comment. Introduced to cover the ALTREP parameter of the COMMENT property. See documentation of ncal:comment for details. |
| **[dtstart](#dtstart)** | <sub>0..1</sub> | [NcalDateTime](#ncaldatetime) | This property specifies when the calendar component begins. Inspired by RFC 2445 sec. 4.8.2.4 |
| **[rdate](#rdate)** | <sub>0..\*</sub> | [NcalTimeEntity](#ncaltimeentity) | This property defines the list of date/times for a recurrence set. Inspired by RFC 2445 sec. 4.8.5.3. Note that RFC allows both DATE, DATE-TIME and PERIOD values for this property. That's why the range has been set to NcalTimeEntity. |
| **[rrule](#rrule)** | <sub>0..\*</sub> | [RecurrenceRule](#recurrencerule) | This property defines a rule or repeating pattern for recurring events, to-dos, or time zone definitions. sec. 4.8.5.4 |
| **[tzname](#tzname)** | <sub>0..\*</sub> | string | Specifies the customary designation for a timezone description. Inspired by RFC 2445 sec. 4.8.3.2 The LANGUAGE parameter has been discarded. Please xml:lang literals to express languages. Original specification for the domain of this property stated that it must appear within the timezone component. In this ontology the TimezoneObservance class has been itroduced to clarify this specification. |
| **[tzoffsetfrom](#tzoffsetfrom)** | <sub>0..1</sub> | string | This property specifies the offset which is in use prior to this time zone observance. Inspired by RFC 2445 sec. 4.8.3.3. The original domain was underspecified. It said that this property must appear within a Timezone component. In this ontology a TimezoneObservance class has been introduced to clarify this specification. The original range was UTC-OFFSET. There is no equivalent among the XSD datatypes so plain string was chosen. |
| **[tzoffsetto](#tzoffsetto)** | <sub>0..1</sub> | string | This property specifies the offset which is in use in this time zone observance. nspired by RFC 2445 sec. 4.8.3.4. The original domain was underspecified. It said that this property must appear within a Timezone component. In this ontology a TimezoneObservance class has been introduced to clarify this specification. The original range was UTC-OFFSET. There is no equivalent among the XSD datatypes so plain string was chosen. |

#### Parents

 * [UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo](#unionoftimezoneobservanceeventfreebusyjournaltimezonetodo)

#### Uses

 *  mixin: [UnionOfTimezoneObservanceEventFreebusyTimezoneTodo](#unionoftimezoneobservanceeventfreebusytimezonetodo)
 *  mixin: [UnionOfTimezoneObservanceEventJournalTimezoneTodo](#unionoftimezoneobservanceeventjournaltimezonetodo)

#### Referenced by:

 *  **[Timezone](#timezone)** : daylight  <sub>0..1</sub> 
 *  **[Timezone](#timezone)** : standard  <sub>0..1</sub> 




### Todo

Provide a grouping of calendar properties that describe a to-do.

![class_todo_erd](images/class_todo_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[description](#description)** | <sub>0..\*</sub> | string | A more complete description of the calendar component, than that provided by the ncal:summary property.Inspired by RFC 2445 sec. 4.8.1.5 with following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the descriptionAltRep property. |
| **[attendee](#attendee)** | <sub>0..\*</sub> | [Attendee](#attendee) | The property defines an "Attendee" within a calendar component. Inspired by RFC 2445 sec. 4.8.4.1. Originally this property accepted many parameters. The Attendee class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. The RFC stated that whenever this property is attached to a Valarm instance, the Attendee cannot have any parameters apart from involvedContact. |
| **[attach](#attach)** | <sub>0..\*</sub> | [Attachment](#attachment) | The property provides the capability to associate a document object with a calendar component. Defined in the RFC 2445 sec. 4.8.1.1 |
| **[categories](#categories)** | <sub>0..\*</sub> | string | Categories for a calendar component. Inspired by RFC 2445 sec 4.8.1.2 with the following reservations: The LANGUAGE parameter has been discarded. Please use xml:lang literals to express multiple languages. This property can specify multiple comma-separated categories. The order of categories doesn't matter. Please use a separate triple for each category. |
| **[class](#class)** | <sub>0..1</sub> | [AccessClassification](#accessclassification) | Defines the access classification for a calendar component. Inspired by RFC 2445 sec. 4.8.1.3 with the following reservations: this property has limited vocabulary. Possible values are: PUBLIC, PRIVATE and CONFIDENTIAL. The default is PUBLIC. Those values are expressed as instances of the AccessClassification class. The user may create his/her own if necessary. |
| **[comment](#comment)** | <sub>0..\*</sub> | string | Non-processing information intended to provide a comment to the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the commentAltRep property. |
| **[commentAltRep](#commentaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the comment. Introduced to cover the ALTREP parameter of the COMMENT property. See documentation of ncal:comment for details. |
| **[contact](#contact)** | <sub>0..\*</sub> | string | The property is used to represent contact information or alternately a reference to contact information associated with the calendar component. Inspired by RFC 2445 sec. 4.8.4.2 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the contactAltRep property.RFC doesn't define any format for the string. |
| **[contactAltRep](#contactaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the contact property. Introduced to cover the ALTREP parameter of the CONTACT property. See documentation of ncal:contact for details. |
| **[created](#created)** | <sub>0..1</sub> | datetime | This property specifies the date and time that the calendar information was created by the calendar user agent in the calendar store. Note: This is analogous to the creation date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.1. Note that this property is a subproperty of nie:created. The domain of nie:created is nie:DataObject. It is not a superclass of UnionOf_Vevent_Vjournal_Vtodo, but since that union is conceived as an 'abstract' class, and in real-life all resources referenced by this property will also be DataObjects, than this shouldn't cause too much of a problem. Note that RFC allows ONLY UTC time values for this property. |
| **[descriptionAltRep](#descriptionaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the calendar entity description. Introduced to cover the ALTREP parameter of the DESCRIPTION property. See documentation of ncal:description for details. |
| **[dtstamp](#dtstamp)** | <sub>0..1</sub> | datetime | The property indicates the date/time that the instance of the iCalendar object was created. Inspired by RFC 2445 sec. 4.8.7.1. Note that the RFC allows ONLY UTC values for this property. |
| **[dtstart](#dtstart)** | <sub>0..1</sub> | [NcalDateTime](#ncaldatetime) | This property specifies when the calendar component begins. Inspired by RFC 2445 sec. 4.8.2.4 |
| **[duration](#duration)** | <sub>0..1</sub> | xsdDuration | The property specifies a positive duration of time. Inspired by RFC 2445 sec. 4.8.2.5 |
| **[exdate](#exdate)** | <sub>0..\*</sub> | [NcalDateTime](#ncaldatetime) | This property defines the list of date/time exceptions for a recurring calendar component. Inspired by RFC 2445 sec. 4.8.5.1 |
| **[exrule](#exrule)** | <sub>0..\*</sub> | [RecurrenceRule](#recurrencerule) | This property defines a rule or repeating pattern for an exception to a recurrence set. Inspired by RFC 2445 sec. 4.8.5.2. |
| **[geo](#geo)** | <sub>0..1</sub> | [Resource](#resource) | This property specifies information related to the global position for the activity specified by a calendar component. Inspired by RFC 2445 sec. 4.8.1.6 |
| **[hasAlarm](#hasalarm)** | <sub>0..\*</sub> | [CalendarDataObject](#calendardataobject) | Links an event or a todo with a DataObject that can be interpreted as an alarm. This property has no direct equivalent in the RFC 2445. It has been provided to express this relation. |
| **[lastModified](#lastmodified)** | <sub>0..1</sub> | datetime | The property specifies the date and time that the information associated with the calendar component was last revised in the calendar store. Note: This is analogous to the modification date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.3. Note that the RFC allows ONLY UTC time values for this property. |
| **[location](#location)** | <sub>0..1</sub> | string | Defines the intended venue for the activity defined by a calendar component. Inspired by RFC 2445 sec 4.8.1.7 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the locationAltRep property. |
| **[locationAltRep](#locationaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the event or todo location. Introduced to cover the ALTREP parameter of the LOCATION property. See documentation of ncal:location for details. |
| **[ncalRelation](#ncalrelation)** | <sub>0..\*</sub> | string | A common superproperty for all types of ncal relations. It is not to be used directly. |
| **[organizer](#organizer)** | <sub>0..\*</sub> | [Organizer](#organizer) | The property defines the organizer for a calendar component. Inspired by RFC 2445 sec. 4.8.4.3. Originally this property accepted many parameters. The Organizer class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. |
| **[priority](#priority)** | <sub>0..1</sub> | integer | The property defines the relative priority for a calendar component. Inspired by RFC 2445 sec. 4.8.1.9 |
| **[rdate](#rdate)** | <sub>0..\*</sub> | [NcalTimeEntity](#ncaltimeentity) | This property defines the list of date/times for a recurrence set. Inspired by RFC 2445 sec. 4.8.5.3. Note that RFC allows both DATE, DATE-TIME and PERIOD values for this property. That's why the range has been set to NcalTimeEntity. |
| **[recurrenceId](#recurrenceid)** | <sub>0..1</sub> | [RecurrenceIdentifier](#recurrenceidentifier) | This property is used in conjunction with the "UID" and "SEQUENCE" property to identify a specific instance of a recurring "VEVENT", "VTODO" or "VJOURNAL" calendar component. The property value is the effective value of the "DTSTART" property of the recurrence instance. Inspired by the RFC 2445 sec. 4.8.4.4 |
| **[relatedToChild](#relatedtochild)** | <sub>0..\*</sub> | string | The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with RELTYPE=CHILD parameter. |
| **[relatedToParent](#relatedtoparent)** | <sub>0..\*</sub> | string | The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided that it is more natural to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with no RELTYPE parameter (the default value is PARENT), or with explicit RELTYPE=PARENT parameter. |
| **[relatedToSibling](#relatedtosibling)** | <sub>0..\*</sub> | string | The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided that it is more natural to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with RELTYPE=SIBLING parameter. |
| **[requestStatus](#requeststatus)** | <sub>0..1</sub> | [RequestStatus](#requeststatus) | This property defines the status code returned for a scheduling request. Inspired by RFC 2445 sec. 4.8.8.2. Original value of this property was a four-element structure. The RequestStatus class has been introduced to express it. In RFC 2445 this property could have the LANGUAGE parameter. This has been discarded in this ontology. Use xml:lang literals to express it if necessary. |
| **[resources](#resources)** | <sub>0..\*</sub> | string | Defines the equipment or resources anticipated for an activity specified by a calendar entity. Inspired by RFC 2445 sec. 4.8.1.10 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the resourcesAltRep property. This property specifies multiple resources. The order is not important. it is recommended to introduce a separate triple for each resource. |
| **[resourcesAltRep](#resourcesaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the resources needed for an event or todo. Introduced to cover the ALTREP parameter of the resources property. See documentation for ncal:resources for details. |
| **[rrule](#rrule)** | <sub>0..\*</sub> | [RecurrenceRule](#recurrencerule) | This property defines a rule or repeating pattern for recurring events, to-dos, or time zone definitions. sec. 4.8.5.4 |
| **[sequence](#sequence)** | <sub>0..1</sub> | integer | This property defines the revision sequence number of the calendar component within a sequence of revisions. Inspired by RFC 2445 sec. 4.8.7.4 |
| **[summary](#summary)** | <sub>0..\*</sub> | string | Defines a short summary or subject for the calendar component. Inspired by RFC 2445 sec 4.8.1.12 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the summaryAltRep property. |
| **[summaryAltRep](#summaryaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the comment. Introduced to cover the ALTREP parameter of the SUMMARY property. See documentation of ncal:summary for details. |
| **[trigger](#trigger)** | <sub>0..\*</sub> | [Trigger](#trigger) | This property specifies when an alarm will trigger. Inspired by RFC 2445 sec. 4.8.6.3 Originally the value of this property could accept two types : duration and date-time. To express this fact a Trigger class has been introduced. It also has a related property to account for the RELATED parameter. |
| **[uid](#uid)** | <sub>0..1</sub> | string | This property defines the persistent, globally unique identifier for the calendar component. Inspired by the RFC 2445 sec 4.8.4.7 |
| **[url](#url)** | <sub>0..1</sub> | [Resource](#resource) | This property defines a Uniform Resource Locator (URL) associated with the iCalendar object. Inspired by the RFC 2445 sec. 4.8.4.6. Original range had been specified as URI. |
| **[completed](#completed)** | <sub>0..1</sub> | datetime | This property defines the date and time that a to-do was actually completed. Inspired by RFC 2445 sec. 4.8.2.1. Note that the RFC allows ONLY UTC time values for this property. |
| **[due](#due)** | <sub>0..1</sub> | [NcalDateTime](#ncaldatetime) | This property defines the date and time that a to-do is expected to be completed. Inspired by RFC 2445 sec. 4.8.2.3 |
| **[percentComplete](#percentcomplete)** | <sub>0..\*</sub> | integer | This property is used by an assignee or delegatee of a to-do to convey the percent completion of a to-do to the Organizer. Inspired by RFC 2445 sec. 4.8.1.8 |
| **[todoStatus](#todostatus)** | <sub>0..1</sub> | [TodoStatus](#todostatus) | Defines the overall status or confirmation for a todo. Based on the STATUS property defined in RFC 2445 sec. 4.8.1.11. |

#### Parents

 * [UnionOfAlarmEventFreebusyJournalTodo](#unionofalarmeventfreebusyjournaltodo)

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

![class_todostatus_erd](images/class_todostatus_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[Todo](#todo)** : todoStatus  <sub>0..1</sub> 




### Trigger

An alarm trigger. This class has been created to serve as the range of ncal:trigger property. See the documentation for ncal:trigger for more details.

![class_trigger_erd](images/class_trigger_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[related](#related)** | <sub>0..\*</sub> | [TriggerRelation](#triggerrelation) | To specify the relationship of the alarm trigger with respect to the start or end of the calendar component. Inspired by RFC 2445 4.2.14. The RFC has specified two possible values for this property ('START' and 'END') they have been expressed as instances of the TriggerRelation class. |
| **[triggerDateTime](#triggerdatetime)** | <sub>0..1</sub> | datetime | The exact date and time of the trigger. This property has been created to express the VALUE=DATE, and VALUE=DATE-TIME parameters of the TRIGGER property. See the documentation for ncal:trigger for more details |
| **[triggerDuration](#triggerduration)** | <sub>0..1</sub> | xsdDuration | The duration of a trigger. This property has been created to express the VALUE=DURATION parameter of the TRIGGER property. See documentation for ncal:trigger for more details. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[UnionOfAlarmEventTodo](#unionofalarmeventtodo)** : trigger  <sub>0..\*</sub> 




### TriggerRelation

The relation between the trigger and its parent calendar component. This class has been introduced to express the limited vocabulary for the ncal:related property. See the documentation for ncal:related for more details.

![class_triggerrelation_erd](images/class_triggerrelation_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[Trigger](#trigger)** : related  <sub>0..\*</sub> 




### UnionOfAlarmEventFreebusyJournalTodo

The source gives no description.

![class_unionofalarmeventfreebusyjournaltodo_erd](images/class_unionofalarmeventfreebusyjournaltodo_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[attendee](#attendee)** | <sub>0..\*</sub> | [Attendee](#attendee) | The property defines an "Attendee" within a calendar component. Inspired by RFC 2445 sec. 4.8.4.1. Originally this property accepted many parameters. The Attendee class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. The RFC stated that whenever this property is attached to a Valarm instance, the Attendee cannot have any parameters apart from involvedContact. |

#### Parents

 * [UnionParentClass](#unionparentclass) - The source gives no description.

#### Children

 * [Alarm](#alarm) - Provide a grouping of component properties that define an alarm.
 * [Event](#event) - Provide a grouping of component properties that describe an event.
 * [Freebusy](#freebusy) - Provide a grouping of component properties that describe either a request for free/busy time, describe a response to a request for free/busy time or describe a published set of busy time.
 * [Journal](#journal) - Provide a grouping of component properties that describe a journal entry.
 * [Todo](#todo) - Provide a grouping of calendar properties that describe a to-do.




### UnionOfAlarmEventFreebusyTodo

The source gives no description.


#### Local class diagram

![class_unionofalarmeventfreebusytodo_local](images/class_unionofalarmeventfreebusytodo_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[duration](#duration)** | <sub>0..1</sub> | xsdDuration | The property specifies a positive duration of time. Inspired by RFC 2445 sec. 4.8.2.5 |

#### Parents

 * [UnionParentClass](#unionparentclass) - The source gives no description.

#### Used as mixin by

 * [Alarm](#alarm) - Provide a grouping of component properties that define an alarm.
 * [Event](#event) - Provide a grouping of component properties that describe an event.
 * [Freebusy](#freebusy) - Provide a grouping of component properties that describe either a request for free/busy time, describe a response to a request for free/busy time or describe a published set of busy time.
 * [Todo](#todo) - Provide a grouping of calendar properties that describe a to-do.




### UnionOfAlarmEventJournalTodo

The source gives no description.

![class_unionofalarmeventjournaltodo_erd](images/class_unionofalarmeventjournaltodo_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[description](#description)** | <sub>0..\*</sub> | string | A more complete description of the calendar component, than that provided by the ncal:summary property.Inspired by RFC 2445 sec. 4.8.1.5 with following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the descriptionAltRep property. |
| **[attach](#attach)** | <sub>0..\*</sub> | [Attachment](#attachment) | The property provides the capability to associate a document object with a calendar component. Defined in the RFC 2445 sec. 4.8.1.1 |
| **[descriptionAltRep](#descriptionaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the calendar entity description. Introduced to cover the ALTREP parameter of the DESCRIPTION property. See documentation of ncal:description for details. |
| **[summary](#summary)** | <sub>0..\*</sub> | string | Defines a short summary or subject for the calendar component. Inspired by RFC 2445 sec 4.8.1.12 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the summaryAltRep property. |
| **[summaryAltRep](#summaryaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the comment. Introduced to cover the ALTREP parameter of the SUMMARY property. See documentation of ncal:summary for details. |

#### Parents

 * [UnionParentClass](#unionparentclass) - The source gives no description.

#### Used as mixin by

 * [Alarm](#alarm) - Provide a grouping of component properties that define an alarm.
 * [Event](#event) - Provide a grouping of component properties that describe an event.
 * [Journal](#journal) - Provide a grouping of component properties that describe a journal entry.
 * [Todo](#todo) - Provide a grouping of calendar properties that describe a to-do.




### UnionOfAlarmEventTodo

The source gives no description.

![class_unionofalarmeventtodo_erd](images/class_unionofalarmeventtodo_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[trigger](#trigger)** | <sub>0..\*</sub> | [Trigger](#trigger) | This property specifies when an alarm will trigger. Inspired by RFC 2445 sec. 4.8.6.3 Originally the value of this property could accept two types : duration and date-time. To express this fact a Trigger class has been introduced. It also has a related property to account for the RELATED parameter. |

#### Parents

 * [UnionParentClass](#unionparentclass) - The source gives no description.

#### Used as mixin by

 * [Alarm](#alarm) - Provide a grouping of component properties that define an alarm.
 * [Event](#event) - Provide a grouping of component properties that describe an event.
 * [Todo](#todo) - Provide a grouping of calendar properties that describe a to-do.




### UnionOfEventFreebusy

The source gives no description.

![class_unionofeventfreebusy_erd](images/class_unionofeventfreebusy_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[dtend](#dtend)** | <sub>0..1</sub> | [NcalDateTime](#ncaldatetime) | This property specifies the date and time that a calendar component ends. Inspired by RFC 2445 sec. 4.8.2.2 |

#### Parents

 * [UnionParentClass](#unionparentclass) - The source gives no description.

#### Used as mixin by

 * [Event](#event) - Provide a grouping of component properties that describe an event.
 * [Freebusy](#freebusy) - Provide a grouping of component properties that describe either a request for free/busy time, describe a response to a request for free/busy time or describe a published set of busy time.




### UnionOfEventFreebusyJournalTodo

The source gives no description.

![class_unionofeventfreebusyjournaltodo_erd](images/class_unionofeventfreebusyjournaltodo_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[contact](#contact)** | <sub>0..\*</sub> | string | The property is used to represent contact information or alternately a reference to contact information associated with the calendar component. Inspired by RFC 2445 sec. 4.8.4.2 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the contactAltRep property.RFC doesn't define any format for the string. |
| **[contactAltRep](#contactaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the contact property. Introduced to cover the ALTREP parameter of the CONTACT property. See documentation of ncal:contact for details. |
| **[dtstamp](#dtstamp)** | <sub>0..1</sub> | datetime | The property indicates the date/time that the instance of the iCalendar object was created. Inspired by RFC 2445 sec. 4.8.7.1. Note that the RFC allows ONLY UTC values for this property. |
| **[organizer](#organizer)** | <sub>0..\*</sub> | [Organizer](#organizer) | The property defines the organizer for a calendar component. Inspired by RFC 2445 sec. 4.8.4.3. Originally this property accepted many parameters. The Organizer class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. |
| **[requestStatus](#requeststatus)** | <sub>0..1</sub> | [RequestStatus](#requeststatus) | This property defines the status code returned for a scheduling request. Inspired by RFC 2445 sec. 4.8.8.2. Original value of this property was a four-element structure. The RequestStatus class has been introduced to express it. In RFC 2445 this property could have the LANGUAGE parameter. This has been discarded in this ontology. Use xml:lang literals to express it if necessary. |
| **[uid](#uid)** | <sub>0..1</sub> | string | This property defines the persistent, globally unique identifier for the calendar component. Inspired by the RFC 2445 sec 4.8.4.7 |
| **[url](#url)** | <sub>0..1</sub> | [Resource](#resource) | This property defines a Uniform Resource Locator (URL) associated with the iCalendar object. Inspired by the RFC 2445 sec. 4.8.4.6. Original range had been specified as URI. |

#### Parents

 * [UnionParentClass](#unionparentclass) - The source gives no description.

#### Used as mixin by

 * [Event](#event) - Provide a grouping of component properties that describe an event.
 * [Freebusy](#freebusy) - Provide a grouping of component properties that describe either a request for free/busy time, describe a response to a request for free/busy time or describe a published set of busy time.
 * [Journal](#journal) - Provide a grouping of component properties that describe a journal entry.
 * [Todo](#todo) - Provide a grouping of calendar properties that describe a to-do.




### UnionOfEventJournalTimezoneTodo

The source gives no description.

![class_unionofeventjournaltimezonetodo_erd](images/class_unionofeventjournaltimezonetodo_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[exdate](#exdate)** | <sub>0..\*</sub> | [NcalDateTime](#ncaldatetime) | This property defines the list of date/time exceptions for a recurring calendar component. Inspired by RFC 2445 sec. 4.8.5.1 |
| **[lastModified](#lastmodified)** | <sub>0..1</sub> | datetime | The property specifies the date and time that the information associated with the calendar component was last revised in the calendar store. Note: This is analogous to the modification date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.3. Note that the RFC allows ONLY UTC time values for this property. |
| **[recurrenceId](#recurrenceid)** | <sub>0..1</sub> | [RecurrenceIdentifier](#recurrenceidentifier) | This property is used in conjunction with the "UID" and "SEQUENCE" property to identify a specific instance of a recurring "VEVENT", "VTODO" or "VJOURNAL" calendar component. The property value is the effective value of the "DTSTART" property of the recurrence instance. Inspired by the RFC 2445 sec. 4.8.4.4 |

#### Parents

 * [UnionParentClass](#unionparentclass) - The source gives no description.

#### Children

 * [Timezone](#timezone) - Provide a grouping of component properties that defines a time zone.

#### Used as mixin by

 * [Event](#event) - Provide a grouping of component properties that describe an event.
 * [Journal](#journal) - Provide a grouping of component properties that describe a journal entry.
 * [Todo](#todo) - Provide a grouping of calendar properties that describe a to-do.




### UnionOfEventJournalTodo

The source gives no description.

![class_unionofeventjournaltodo_erd](images/class_unionofeventjournaltodo_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[categories](#categories)** | <sub>0..\*</sub> | string | Categories for a calendar component. Inspired by RFC 2445 sec 4.8.1.2 with the following reservations: The LANGUAGE parameter has been discarded. Please use xml:lang literals to express multiple languages. This property can specify multiple comma-separated categories. The order of categories doesn't matter. Please use a separate triple for each category. |
| **[class](#class)** | <sub>0..1</sub> | [AccessClassification](#accessclassification) | Defines the access classification for a calendar component. Inspired by RFC 2445 sec. 4.8.1.3 with the following reservations: this property has limited vocabulary. Possible values are: PUBLIC, PRIVATE and CONFIDENTIAL. The default is PUBLIC. Those values are expressed as instances of the AccessClassification class. The user may create his/her own if necessary. |
| **[created](#created)** | <sub>0..1</sub> | datetime | This property specifies the date and time that the calendar information was created by the calendar user agent in the calendar store. Note: This is analogous to the creation date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.1. Note that this property is a subproperty of nie:created. The domain of nie:created is nie:DataObject. It is not a superclass of UnionOf_Vevent_Vjournal_Vtodo, but since that union is conceived as an 'abstract' class, and in real-life all resources referenced by this property will also be DataObjects, than this shouldn't cause too much of a problem. Note that RFC allows ONLY UTC time values for this property. |
| **[exrule](#exrule)** | <sub>0..\*</sub> | [RecurrenceRule](#recurrencerule) | This property defines a rule or repeating pattern for an exception to a recurrence set. Inspired by RFC 2445 sec. 4.8.5.2. |
| **[ncalRelation](#ncalrelation)** | <sub>0..\*</sub> | string | A common superproperty for all types of ncal relations. It is not to be used directly. |
| **[relatedToChild](#relatedtochild)** | <sub>0..\*</sub> | string | The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with RELTYPE=CHILD parameter. |
| **[relatedToParent](#relatedtoparent)** | <sub>0..\*</sub> | string | The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided that it is more natural to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with no RELTYPE parameter (the default value is PARENT), or with explicit RELTYPE=PARENT parameter. |
| **[relatedToSibling](#relatedtosibling)** | <sub>0..\*</sub> | string | The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided that it is more natural to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with RELTYPE=SIBLING parameter. |
| **[sequence](#sequence)** | <sub>0..1</sub> | integer | This property defines the revision sequence number of the calendar component within a sequence of revisions. Inspired by RFC 2445 sec. 4.8.7.4 |

#### Parents

 * [UnionParentClass](#unionparentclass) - The source gives no description.

#### Used as mixin by

 * [Event](#event) - Provide a grouping of component properties that describe an event.
 * [Journal](#journal) - Provide a grouping of component properties that describe a journal entry.
 * [Todo](#todo) - Provide a grouping of calendar properties that describe a to-do.




### UnionOfEventTodo

The source gives no description.

![class_unionofeventtodo_erd](images/class_unionofeventtodo_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[geo](#geo)** | <sub>0..1</sub> | [Resource](#resource) | This property specifies information related to the global position for the activity specified by a calendar component. Inspired by RFC 2445 sec. 4.8.1.6 |
| **[hasAlarm](#hasalarm)** | <sub>0..\*</sub> | [CalendarDataObject](#calendardataobject) | Links an event or a todo with a DataObject that can be interpreted as an alarm. This property has no direct equivalent in the RFC 2445. It has been provided to express this relation. |
| **[location](#location)** | <sub>0..1</sub> | string | Defines the intended venue for the activity defined by a calendar component. Inspired by RFC 2445 sec 4.8.1.7 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the locationAltRep property. |
| **[locationAltRep](#locationaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the event or todo location. Introduced to cover the ALTREP parameter of the LOCATION property. See documentation of ncal:location for details. |
| **[priority](#priority)** | <sub>0..1</sub> | integer | The property defines the relative priority for a calendar component. Inspired by RFC 2445 sec. 4.8.1.9 |
| **[resources](#resources)** | <sub>0..\*</sub> | string | Defines the equipment or resources anticipated for an activity specified by a calendar entity. Inspired by RFC 2445 sec. 4.8.1.10 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the resourcesAltRep property. This property specifies multiple resources. The order is not important. it is recommended to introduce a separate triple for each resource. |
| **[resourcesAltRep](#resourcesaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the resources needed for an event or todo. Introduced to cover the ALTREP parameter of the resources property. See documentation for ncal:resources for details. |

#### Parents

 * [UnionParentClass](#unionparentclass) - The source gives no description.

#### Used as mixin by

 * [Event](#event) - Provide a grouping of component properties that describe an event.
 * [Todo](#todo) - Provide a grouping of calendar properties that describe a to-do.




### UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo

The source gives no description.

![class_unionoftimezoneobservanceeventfreebusyjournaltimezonetodo_erd](images/class_unionoftimezoneobservanceeventfreebusyjournaltimezonetodo_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[comment](#comment)** | <sub>0..\*</sub> | string | Non-processing information intended to provide a comment to the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the commentAltRep property. |
| **[commentAltRep](#commentaltrep)** | <sub>0..\*</sub> | [Resource](#resource) | Alternate representation of the comment. Introduced to cover the ALTREP parameter of the COMMENT property. See documentation of ncal:comment for details. |

#### Parents

 * [UnionParentClass](#unionparentclass) - The source gives no description.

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

![class_unionoftimezoneobservanceeventfreebusytimezonetodo_erd](images/class_unionoftimezoneobservanceeventfreebusytimezonetodo_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[dtstart](#dtstart)** | <sub>0..1</sub> | [NcalDateTime](#ncaldatetime) | This property specifies when the calendar component begins. Inspired by RFC 2445 sec. 4.8.2.4 |

#### Parents

 * [UnionParentClass](#unionparentclass) - The source gives no description.

#### Used as mixin by

 * [Event](#event) - Provide a grouping of component properties that describe an event.
 * [Freebusy](#freebusy) - Provide a grouping of component properties that describe either a request for free/busy time, describe a response to a request for free/busy time or describe a published set of busy time.
 * [Timezone](#timezone) - Provide a grouping of component properties that defines a time zone.
 * [TimezoneObservance](#timezoneobservance)
 * [Todo](#todo) - Provide a grouping of calendar properties that describe a to-do.




### UnionOfTimezoneObservanceEventJournalTimezoneTodo

The source gives no description.

![class_unionoftimezoneobservanceeventjournaltimezonetodo_erd](images/class_unionoftimezoneobservanceeventjournaltimezonetodo_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[rdate](#rdate)** | <sub>0..\*</sub> | [NcalTimeEntity](#ncaltimeentity) | This property defines the list of date/times for a recurrence set. Inspired by RFC 2445 sec. 4.8.5.3. Note that RFC allows both DATE, DATE-TIME and PERIOD values for this property. That's why the range has been set to NcalTimeEntity. |
| **[rrule](#rrule)** | <sub>0..\*</sub> | [RecurrenceRule](#recurrencerule) | This property defines a rule or repeating pattern for recurring events, to-dos, or time zone definitions. sec. 4.8.5.4 |

#### Parents

 * [UnionParentClass](#unionparentclass) - The source gives no description.

#### Used as mixin by

 * [Event](#event) - Provide a grouping of component properties that describe an event.
 * [Journal](#journal) - Provide a grouping of component properties that describe a journal entry.
 * [Timezone](#timezone) - Provide a grouping of component properties that defines a time zone.
 * [TimezoneObservance](#timezoneobservance)
 * [Todo](#todo) - Provide a grouping of calendar properties that describe a to-do.




### UnionParentClass

The source gives no description.


#### Local class diagram

![class_unionparentclass_local](images/class_unionparentclass_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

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

![class_weekday_erd](images/class_weekday_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[BydayRulePart](#bydayrulepart)** : bydayWeekday  <sub>0..\*</sub> 
 *  **[RecurrenceRule](#recurrencerule)** : wkst  <sub>0..1</sub> 




## Slots

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="id"></a>**id**<br/>Identifier of a resource. | <sub>1..1</sub><br/>uriorcurie | [AccessClassification](#accessclassification), [Alarm](#alarm), [AlarmAction](#alarmaction), [Attachment](#attachment), [AttachmentEncoding](#attachmentencoding), [Attendee](#attendee), [AttendeeOrOrganizer](#attendeeororganizer), [AttendeeRole](#attendeerole), [BydayRulePart](#bydayrulepart), [Calendar](#calendar), [CalendarDataObject](#calendardataobject), [CalendarScale](#calendarscale), [CalendarUserType](#calendarusertype), [Event](#event), [EventStatus](#eventstatus), [Freebusy](#freebusy), [FreebusyPeriod](#freebusyperiod), [FreebusyType](#freebusytype), [Journal](#journal), [JournalStatus](#journalstatus), [NcalDateTime](#ncaldatetime), [NcalPeriod](#ncalperiod), [NcalTimeEntity](#ncaltimeentity), [Organizer](#organizer), [ParticipationStatus](#participationstatus), [RecurrenceFrequency](#recurrencefrequency), [RecurrenceIdentifier](#recurrenceidentifier), [RecurrenceIdentifierRange](#recurrenceidentifierrange), [RecurrenceRule](#recurrencerule), [RequestStatus](#requeststatus), [Resource](#resource), [TimeTransparency](#timetransparency), [Timezone](#timezone), [TimezoneObservance](#timezoneobservance), [Todo](#todo), [TodoStatus](#todostatus), [Trigger](#trigger), [TriggerRelation](#triggerrelation), [UnionOfAlarmEventFreebusyJournalTodo](#unionofalarmeventfreebusyjournaltodo), [UnionOfAlarmEventFreebusyTodo](#unionofalarmeventfreebusytodo), [UnionOfAlarmEventJournalTodo](#unionofalarmeventjournaltodo), [UnionOfAlarmEventTodo](#unionofalarmeventtodo), [UnionOfEventFreebusy](#unionofeventfreebusy), [UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo), [UnionOfEventJournalTimezoneTodo](#unionofeventjournaltimezonetodo), [UnionOfEventJournalTodo](#unionofeventjournaltodo), [UnionOfEventTodo](#unionofeventtodo), [UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo](#unionoftimezoneobservanceeventfreebusyjournaltimezonetodo), [UnionOfTimezoneObservanceEventFreebusyTimezoneTodo](#unionoftimezoneobservanceeventfreebusytimezonetodo), [UnionOfTimezoneObservanceEventJournalTimezoneTodo](#unionoftimezoneobservanceeventjournaltimezonetodo), [UnionParentClass](#unionparentclass), [Weekday](#weekday) |
| <a id="description"></a>**description**<br/>A more complete description of the calendar component, than that provided by the ncal:summary property.Inspired by RFC 2445 sec. 4.8.1.5 with following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the descriptionAltRep property. | <sub>0..\*</sub><br/>string | [Alarm](#alarm), [Event](#event), [Journal](#journal), [Todo](#todo), [UnionOfAlarmEventJournalTodo](#unionofalarmeventjournaltodo) |
| <a id="action"></a>**action**<br/>This property defines the action to be invoked when an alarm is triggered. Inspired by RFC 2445 sec 4.8.6.1. Originally this property had a limited set of values. They are expressed as instances of the AlarmAction class. | <sub>0..\*</sub><br/>[AlarmAction](#alarmaction) | [Alarm](#alarm) |
| <a id="attach"></a>**attach**<br/>The property provides the capability to associate a document object with a calendar component. Defined in the RFC 2445 sec. 4.8.1.1 | <sub>0..\*</sub><br/>[Attachment](#attachment) | [Alarm](#alarm), [Event](#event), [Journal](#journal), [Todo](#todo), [UnionOfAlarmEventJournalTodo](#unionofalarmeventjournaltodo) |
| <a id="attachmentcontent"></a>**attachmentContent**<br/>The uri of the attachment. Created to express the actual value of the ATTACH property defined in RFC 2445 sec. 4.8.1.1. This property expresses the BINARY datatype of that property. see ncal:attachmentUri for the URI datatype. | <sub>0..\*</sub><br/>string | [Attachment](#attachment) |
| <a id="attachmenturi"></a>**attachmentUri**<br/>The uri of the attachment. Created to express the actual value of the ATTACH property defined in RFC 2445 sec. 4.8.1.1. This property expresses the default URI datatype of that property. see ncal:attachmentContents for the BINARY datatype. | <sub>0..1</sub><br/>[Resource](#resource) | [Attachment](#attachment) |
| <a id="attendee"></a>**attendee**<br/>The property defines an "Attendee" within a calendar component. Inspired by RFC 2445 sec. 4.8.4.1. Originally this property accepted many parameters. The Attendee class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. The RFC stated that whenever this property is attached to a Valarm instance, the Attendee cannot have any parameters apart from involvedContact. | <sub>0..\*</sub><br/>[Attendee](#attendee) | [Alarm](#alarm), [Event](#event), [Freebusy](#freebusy), [Journal](#journal), [Todo](#todo), [UnionOfAlarmEventFreebusyJournalTodo](#unionofalarmeventfreebusyjournaltodo) |
| <a id="byday"></a>**byday**<br/>Weekdays the recurrence should occur. Defined in RFC 2445 sec. 4.3.10 | <sub>0..\*</sub><br/>[BydayRulePart](#bydayrulepart) | [RecurrenceRule](#recurrencerule) |
| <a id="bydaymodifier"></a>**bydayModifier**<br/>An integer modifier for the BYDAY rule part. Each BYDAY value can also be preceded by a positive (+n) or negative (-n) integer. If present, this indicates the nth occurrence of the specific day within the MONTHLY or YEARLY RRULE. For example, within a MONTHLY rule, +1MO (or simply 1MO) represents the first Monday within the month, whereas -1MO represents the last Monday of the month. If an integer modifier is not present, it means all days of this type within the specified frequency. For example, within a MONTHLY rule, MO represents all Mondays within the month. Inspired by RFC 2445 sec. 4.3.10 | <sub>0..1</sub><br/>integer | [BydayRulePart](#bydayrulepart) |
| <a id="bydayweekday"></a>**bydayWeekday**<br/>Connects a BydayRulePath with a weekday. | <sub>0..\*</sub><br/>[Weekday](#weekday) | [BydayRulePart](#bydayrulepart) |
| <a id="byhour"></a>**byhour**<br/>Hour of recurrence. Defined in RFC 2445 sec. 4.3.10 | <sub>0..\*</sub><br/>integer | [RecurrenceRule](#recurrencerule) |
| <a id="byminute"></a>**byminute**<br/>Minute of recurrence. Defined in RFC 2445 sec. 4.3.10 | <sub>0..\*</sub><br/>integer | [RecurrenceRule](#recurrencerule) |
| <a id="bymonth"></a>**bymonth**<br/>Number of the month of the recurrence. Valid values are integers from 1 (January) to 12 (December). Defined in RFC 2445 sec. 4.3.10 | <sub>0..\*</sub><br/>integer | [RecurrenceRule](#recurrencerule) |
| <a id="bymonthday"></a>**bymonthday**<br/>Day of the month when the event should recur. Defined in RFC 2445 sec. 4.3.10 | <sub>0..\*</sub><br/>integer | [RecurrenceRule](#recurrencerule) |
| <a id="bysecond"></a>**bysecond**<br/>Second of a recurrence. Defined in RFC 2445 sec. 4.3.10 | <sub>0..\*</sub><br/>integer | [RecurrenceRule](#recurrencerule) |
| <a id="bysetpos"></a>**bysetpos**<br/>The BYSETPOS rule part specify values which correspond to the nth occurrence within the set of events specified by the rule. Valid values are 1 to 366 or -366 to -1. It MUST only be used in conjunction with another BYxxx rule part. For example "the last work day of the month" could be represented as: RRULE: FREQ=MONTHLY; BYDAY=MO, TU, WE, TH, FR; BYSETPOS=-1. Each BYSETPOS value can include a positive (+n) or negative (-n) integer. If present, this indicates the nth occurrence of the specific occurrence within the set of events specified by the rule. Defined in RFC 2445 sec. 4.3.10 | <sub>0..\*</sub><br/>integer | [RecurrenceRule](#recurrencerule) |
| <a id="byweekno"></a>**byweekno**<br/>The number of the week an event should recur. Defined in RFC 2445 sec. 4.3.10 | <sub>0..\*</sub><br/>integer | [RecurrenceRule](#recurrencerule) |
| <a id="byyearday"></a>**byyearday**<br/>Day of the year the event should occur. Defined in RFC 2445 sec. 4.3.10 | <sub>0..\*</sub><br/>integer | [RecurrenceRule](#recurrencerule) |
| <a id="calscale"></a>**calscale**<br/>This property defines the calendar scale used for the calendar information specified in the iCalendar object. Defined in RFC 2445 sec. 4.7.1 | <sub>0..1</sub><br/>[CalendarScale](#calendarscale) | [Calendar](#calendar) |
| <a id="categories"></a>**categories**<br/>Categories for a calendar component. Inspired by RFC 2445 sec 4.8.1.2 with the following reservations: The LANGUAGE parameter has been discarded. Please use xml:lang literals to express multiple languages. This property can specify multiple comma-separated categories. The order of categories doesn't matter. Please use a separate triple for each category. | <sub>0..\*</sub><br/>string | [Event](#event), [Journal](#journal), [Todo](#todo), [UnionOfEventJournalTodo](#unionofeventjournaltodo) |
| <a id="class"></a>**class**<br/>Defines the access classification for a calendar component. Inspired by RFC 2445 sec. 4.8.1.3 with the following reservations: this property has limited vocabulary. Possible values are: PUBLIC, PRIVATE and CONFIDENTIAL. The default is PUBLIC. Those values are expressed as instances of the AccessClassification class. The user may create his/her own if necessary. | <sub>0..1</sub><br/>[AccessClassification](#accessclassification) | [Event](#event), [Journal](#journal), [Todo](#todo), [UnionOfEventJournalTodo](#unionofeventjournaltodo) |
| <a id="comment"></a>**comment**<br/>Non-processing information intended to provide a comment to the calendar user. Inspired by RFC 2445 sec. 4.8.1.4 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the commentAltRep property. | <sub>0..\*</sub><br/>string | [Event](#event), [Freebusy](#freebusy), [Journal](#journal), [Timezone](#timezone), [TimezoneObservance](#timezoneobservance), [Todo](#todo), [UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo](#unionoftimezoneobservanceeventfreebusyjournaltimezonetodo) |
| <a id="commentaltrep"></a>**commentAltRep**<br/>Alternate representation of the comment. Introduced to cover the ALTREP parameter of the COMMENT property. See documentation of ncal:comment for details. | <sub>0..\*</sub><br/>[Resource](#resource) | [Event](#event), [Freebusy](#freebusy), [Journal](#journal), [Timezone](#timezone), [TimezoneObservance](#timezoneobservance), [Todo](#todo), [UnionOfTimezoneObservanceEventFreebusyJournalTimezoneTodo](#unionoftimezoneobservanceeventfreebusyjournaltimezonetodo) |
| <a id="completed"></a>**completed**<br/>This property defines the date and time that a to-do was actually completed. Inspired by RFC 2445 sec. 4.8.2.1. Note that the RFC allows ONLY UTC time values for this property. | <sub>0..1</sub><br/>datetime | [Todo](#todo) |
| <a id="component"></a>**component**<br/>Links the Vcalendar instance with the calendar components. This property has no direct equivalent in the RFC specification. It has been introduced to express the containmnent relations. | <sub>0..\*</sub><br/>[CalendarDataObject](#calendardataobject) | [Calendar](#calendar) |
| <a id="contact"></a>**contact**<br/>The property is used to represent contact information or alternately a reference to contact information associated with the calendar component. Inspired by RFC 2445 sec. 4.8.4.2 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the contactAltRep property.RFC doesn't define any format for the string. | <sub>0..\*</sub><br/>string | [Event](#event), [Freebusy](#freebusy), [Journal](#journal), [Todo](#todo), [UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo) |
| <a id="contactaltrep"></a>**contactAltRep**<br/>Alternate representation of the contact property. Introduced to cover the ALTREP parameter of the CONTACT property. See documentation of ncal:contact for details. | <sub>0..\*</sub><br/>[Resource](#resource) | [Event](#event), [Freebusy](#freebusy), [Journal](#journal), [Todo](#todo), [UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo) |
| <a id="count"></a>**count**<br/>How many times should an event be repeated. Defined in RFC 2445 sec. 4.3.10 | <sub>0..1</sub><br/>integer | [RecurrenceRule](#recurrencerule) |
| <a id="created"></a>**created**<br/>This property specifies the date and time that the calendar information was created by the calendar user agent in the calendar store. Note: This is analogous to the creation date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.1. Note that this property is a subproperty of nie:created. The domain of nie:created is nie:DataObject. It is not a superclass of UnionOf_Vevent_Vjournal_Vtodo, but since that union is conceived as an 'abstract' class, and in real-life all resources referenced by this property will also be DataObjects, than this shouldn't cause too much of a problem. Note that RFC allows ONLY UTC time values for this property. | <sub>0..1</sub><br/>datetime | [Event](#event), [Journal](#journal), [Todo](#todo), [UnionOfEventJournalTodo](#unionofeventjournaltodo) |
| <a id="cutype"></a>**cutype**<br/>To specify the type of calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.3. This parameter has a limited vocabulary. The terms that may serve as values for this property have been expressed as instances of CalendarUserType class. The user may use instances provided with this ontology or create his own. | <sub>0..\*</sub><br/>[CalendarUserType](#calendarusertype) | [Attendee](#attendee) |
| <a id="date"></a>**date**<br/>Date an instance of NcalDateTime refers to. It was conceived to express values in DATE datatype specified in RFC 2445 4.3.4 | <sub>0..1</sub><br/>date | [NcalDateTime](#ncaldatetime) |
| <a id="datetime"></a>**dateTime**<br/>Representation of a date an instance of NcalDateTime actually refers to. It's purpose is to express values in DATE-TIME datatype, as defined in RFC 2445 sec. 4.3.5 | <sub>0..1</sub><br/>datetime | [NcalDateTime](#ncaldatetime) |
| <a id="daylight"></a>**daylight**<br/>Links a timezone with it's daylight observance. This property has no direct equivalent in the RFC 2445. It has been inspired by the structure of the Vtimezone component defined in sec.4.6.5 | <sub>0..1</sub><br/>[TimezoneObservance](#timezoneobservance) | [Timezone](#timezone) |
| <a id="delegatedfrom"></a>**delegatedFrom**<br/>To specify the calendar users that have delegated their participation to the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.4. Originally the value type for this property was CAL-ADDRESS. This has been expressed as nco:Contact to promote integration between NCAL and NCO. | <sub>0..\*</sub><br/>[Resource](#resource) | [Attendee](#attendee) |
| <a id="delegatedto"></a>**delegatedTo**<br/>To specify the calendar users to whom the calendar user specified by the property has delegated participation. Inspired by RFC 2445 sec. 4.2.5. Originally the value type for this parameter was CAL-ADDRESS. This has been expressed as nco:Contact to promote integration between NCAL and NCO. | <sub>0..\*</sub><br/>[Resource](#resource) | [Attendee](#attendee) |
| <a id="descriptionaltrep"></a>**descriptionAltRep**<br/>Alternate representation of the calendar entity description. Introduced to cover the ALTREP parameter of the DESCRIPTION property. See documentation of ncal:description for details. | <sub>0..\*</sub><br/>[Resource](#resource) | [Alarm](#alarm), [Event](#event), [Journal](#journal), [Todo](#todo), [UnionOfAlarmEventJournalTodo](#unionofalarmeventjournaltodo) |
| <a id="dir"></a>**dir**<br/>Specifies a reference to a directory entry associated with the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.6. Originally the data type of the value of this parameter was URI (Usually an LDAP URI). This has been expressed as rdfs:resource. | <sub>0..\*</sub><br/>[Resource](#resource) | [Attendee](#attendee), [AttendeeOrOrganizer](#attendeeororganizer), [Organizer](#organizer) |
| <a id="dtend"></a>**dtend**<br/>This property specifies the date and time that a calendar component ends. Inspired by RFC 2445 sec. 4.8.2.2 | <sub>0..1</sub><br/>[NcalDateTime](#ncaldatetime) | [Event](#event), [Freebusy](#freebusy), [UnionOfEventFreebusy](#unionofeventfreebusy) |
| <a id="dtstamp"></a>**dtstamp**<br/>The property indicates the date/time that the instance of the iCalendar object was created. Inspired by RFC 2445 sec. 4.8.7.1. Note that the RFC allows ONLY UTC values for this property. | <sub>0..1</sub><br/>datetime | [Event](#event), [Freebusy](#freebusy), [Journal](#journal), [Todo](#todo), [UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo) |
| <a id="dtstart"></a>**dtstart**<br/>This property specifies when the calendar component begins. Inspired by RFC 2445 sec. 4.8.2.4 | <sub>0..1</sub><br/>[NcalDateTime](#ncaldatetime) | [Event](#event), [Freebusy](#freebusy), [Timezone](#timezone), [TimezoneObservance](#timezoneobservance), [Todo](#todo), [UnionOfTimezoneObservanceEventFreebusyTimezoneTodo](#unionoftimezoneobservanceeventfreebusytimezonetodo) |
| <a id="due"></a>**due**<br/>This property defines the date and time that a to-do is expected to be completed. Inspired by RFC 2445 sec. 4.8.2.3 | <sub>0..1</sub><br/>[NcalDateTime](#ncaldatetime) | [Todo](#todo) |
| <a id="duration"></a>**duration**<br/>The property specifies a positive duration of time. Inspired by RFC 2445 sec. 4.8.2.5 | <sub>0..1</sub><br/>xsdDuration | [Alarm](#alarm), [Event](#event), [Freebusy](#freebusy), [Todo](#todo), [UnionOfAlarmEventFreebusyTodo](#unionofalarmeventfreebusytodo) |
| <a id="encoding"></a>**encoding**<br/>To specify an alternate inline encoding for the property value. Inspired by RFC 2445 sec. 4.2.7. Originally this property had a limited vocabulary. ('8BIT' and 'BASE64'). The terms of this vocabulary have been expressed as instances of the AttachmentEncoding class | <sub>0..1</sub><br/>[AttachmentEncoding](#attachmentencoding) | [Attachment](#attachment) |
| <a id="eventstatus"></a>**eventStatus**<br/>Defines the overall status or confirmation for an Event. Based on the STATUS property defined in RFC 2445 sec. 4.8.1.11. | <sub>0..1</sub><br/>[EventStatus](#eventstatus) | [Event](#event) |
| <a id="exdate"></a>**exdate**<br/>This property defines the list of date/time exceptions for a recurring calendar component. Inspired by RFC 2445 sec. 4.8.5.1 | <sub>0..\*</sub><br/>[NcalDateTime](#ncaldatetime) | [Event](#event), [Journal](#journal), [Timezone](#timezone), [Todo](#todo), [UnionOfEventJournalTimezoneTodo](#unionofeventjournaltimezonetodo) |
| <a id="exrule"></a>**exrule**<br/>This property defines a rule or repeating pattern for an exception to a recurrence set. Inspired by RFC 2445 sec. 4.8.5.2. | <sub>0..\*</sub><br/>[RecurrenceRule](#recurrencerule) | [Event](#event), [Journal](#journal), [Todo](#todo), [UnionOfEventJournalTodo](#unionofeventjournaltodo) |
| <a id="fbtype"></a>**fbtype**<br/>To specify the free or busy time type. Inspired by RFC 2445 sec. 4.2.9. The RFC specified a limited vocabulary for the values of this property. The terms of this vocabulary have been expressed as instances of the FreebusyType class. The user can use instances provided with this ontology or create his own. | <sub>0..1</sub><br/>[FreebusyType](#freebusytype) | [FreebusyPeriod](#freebusyperiod) |
| <a id="fmttype"></a>**fmttype**<br/>To specify the content type of a referenced object. Inspired by RFC 2445 sec. 4.2.8. The value of this property should be an IANA-registered content type (e.g. application/binary) | <sub>0..1</sub><br/>string | [Attachment](#attachment) |
| <a id="freebusy"></a>**freebusy**<br/>The property defines one or more free or busy time intervals. Inspired by RFC 2445 sec. 4.8.2.6. Note that the periods specified by this property can only be expressed with UTC times. Originally this property could have many comma-separated values. Please use a separate triple for each value. | <sub>0..\*</sub><br/>[FreebusyPeriod](#freebusyperiod) | [Freebusy](#freebusy) |
| <a id="freq"></a>**freq**<br/>Frequency of a recurrence rule. Defined in RFC 2445 sec. 4.3.10 | <sub>0..1</sub><br/>[RecurrenceFrequency](#recurrencefrequency) | [RecurrenceRule](#recurrencerule) |
| <a id="geo"></a>**geo**<br/>This property specifies information related to the global position for the activity specified by a calendar component. Inspired by RFC 2445 sec. 4.8.1.6 | <sub>0..1</sub><br/>[Resource](#resource) | [Event](#event), [Todo](#todo), [UnionOfEventTodo](#unionofeventtodo) |
| <a id="hasalarm"></a>**hasAlarm**<br/>Links an event or a todo with a DataObject that can be interpreted as an alarm. This property has no direct equivalent in the RFC 2445. It has been provided to express this relation. | <sub>0..\*</sub><br/>[CalendarDataObject](#calendardataobject) | [Event](#event), [Todo](#todo), [UnionOfEventTodo](#unionofeventtodo) |
| <a id="interval"></a>**interval**<br/>The INTERVAL rule part contains a positive integer representing how often the recurrence rule repeats. The default value is "1", meaning every second for a SECONDLY rule, or every minute for a MINUTELY rule, every hour for an HOURLY rule, every day for a DAILY rule, every week for a WEEKLY rule, every month for a MONTHLY rule andevery year for a YEARLY rule. Defined in RFC 2445 sec. 4.3.10 | <sub>0..1</sub><br/>integer | [RecurrenceRule](#recurrencerule) |
| <a id="involvedcontact"></a>**involvedContact**<br/>A contact of the Attendee or the organizer involved in an event or other calendar entity. This property has been introduced to express the actual value of the ATTENDEE and ORGANIZER properties. The contact will also represent the CN parameter of those properties. See documentation of ncal:attendee or ncal:organizer for more details. | <sub>0..\*</sub><br/>[Resource](#resource) | [Attendee](#attendee), [AttendeeOrOrganizer](#attendeeororganizer), [Organizer](#organizer) |
| <a id="journalstatus"></a>**journalStatus**<br/>Defines the overall status or confirmation for a journal entry. Based on the STATUS property defined in RFC 2445 sec. 4.8.1.11. | <sub>0..1</sub><br/>[JournalStatus](#journalstatus) | [Journal](#journal) |
| <a id="lastmodified"></a>**lastModified**<br/>The property specifies the date and time that the information associated with the calendar component was last revised in the calendar store. Note: This is analogous to the modification date and time for a file in the file system. Inspired by RFC 2445 sec. 4.8.7.3. Note that the RFC allows ONLY UTC time values for this property. | <sub>0..1</sub><br/>datetime | [Event](#event), [Journal](#journal), [Timezone](#timezone), [Todo](#todo), [UnionOfEventJournalTimezoneTodo](#unionofeventjournaltimezonetodo) |
| <a id="location"></a>**location**<br/>Defines the intended venue for the activity defined by a calendar component. Inspired by RFC 2445 sec 4.8.1.7 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the locationAltRep property. | <sub>0..1</sub><br/>string | [Event](#event), [Todo](#todo), [UnionOfEventTodo](#unionofeventtodo) |
| <a id="locationaltrep"></a>**locationAltRep**<br/>Alternate representation of the event or todo location. Introduced to cover the ALTREP parameter of the LOCATION property. See documentation of ncal:location for details. | <sub>0..\*</sub><br/>[Resource](#resource) | [Event](#event), [Todo](#todo), [UnionOfEventTodo](#unionofeventtodo) |
| <a id="member"></a>**member**<br/>To specify the group or list membership of the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.11. Originally this parameter had a value type of CAL-ADDRESS. This has been expressed as nco:Contact to promote integration between NCAL and NCO | <sub>0..\*</sub><br/>[Resource](#resource) | [Attendee](#attendee) |
| <a id="method"></a>**method**<br/>This property defines the iCalendar object method associated with the calendar object. Defined in RFC 2445 sec. 4.7.2 | <sub>0..1</sub><br/>string | [Calendar](#calendar) |
| <a id="ncalrelation"></a>**ncalRelation**<br/>A common superproperty for all types of ncal relations. It is not to be used directly. | <sub>0..\*</sub><br/>string | [Event](#event), [Journal](#journal), [Todo](#todo), [UnionOfEventJournalTodo](#unionofeventjournaltodo) |
| <a id="ncaltimezone"></a>**ncalTimezone**<br/>The timezone instance that should be used to interpret an NcalDateTime. The purpose of this property is similar to the TZID parameter specified in RFC 2445 sec. 4.2.19 | <sub>0..1</sub><br/>[Timezone](#timezone) | [NcalDateTime](#ncaldatetime) |
| <a id="organizer"></a>**organizer**<br/>The property defines the organizer for a calendar component. Inspired by RFC 2445 sec. 4.8.4.3. Originally this property accepted many parameters. The Organizer class has been introduced to express them all. Note that NCAL is aligned with NCO. The actual value (of the CAL-ADDRESS type) is expressed as an instance of nco:Contact. Remember that the CN parameter has been removed from NCAL. Instead that value should be expressed using nco:fullname property of the above mentioned nco:Contact instance. | <sub>0..\*</sub><br/>[Organizer](#organizer) | [Event](#event), [Freebusy](#freebusy), [Journal](#journal), [Todo](#todo), [UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo) |
| <a id="partstat"></a>**partstat**<br/>To specify the participation status for the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.12. Originally this parameter had three sets of allowed values. Which set applied to a particular case - depended on the type of calendar entity this parameter occured in. (event, todo, journal entry). This would be awkward to model in RDF so a single ParticipationStatus class has been introduced. Terms of the values vocabulary are expressed as instances of this class. Users are advised to pay attention which instances they use. | <sub>0..\*</sub><br/>[ParticipationStatus](#participationstatus) | [Attendee](#attendee) |
| <a id="percentcomplete"></a>**percentComplete**<br/>This property is used by an assignee or delegatee of a to-do to convey the percent completion of a to-do to the Organizer. Inspired by RFC 2445 sec. 4.8.1.8 | <sub>0..\*</sub><br/>integer | [Todo](#todo) |
| <a id="periodbegin"></a>**periodBegin**<br/>Beginng of a period. Inspired by the first part of a structured value of the PERIOD datatype specified in RFC 2445 sec. 4.3.9 | <sub>0..1</sub><br/>datetime | [FreebusyPeriod](#freebusyperiod), [NcalPeriod](#ncalperiod) |
| <a id="periodduration"></a>**periodDuration**<br/>Duration of a period of time. Inspired by the second part of a structured value of the PERIOD datatype specified in RFC 2445 sec. 4.3.9. Note that a single NcalPeriod instance shouldn't have the periodEnd and periodDuration properties specified simultaneously. | <sub>0..1</sub><br/>xsdDuration | [FreebusyPeriod](#freebusyperiod), [NcalPeriod](#ncalperiod) |
| <a id="periodend"></a>**periodEnd**<br/>End of a period of time. Inspired by the second part of a structured value of a PERIOD datatype specified in RFC 2445 sec. 4.3.9. Note that a single NcalPeriod instance shouldn't have the periodEnd and periodDuration properties specified simultaneously. | <sub>0..1</sub><br/>datetime | [FreebusyPeriod](#freebusyperiod), [NcalPeriod](#ncalperiod) |
| <a id="priority"></a>**priority**<br/>The property defines the relative priority for a calendar component. Inspired by RFC 2445 sec. 4.8.1.9 | <sub>0..1</sub><br/>integer | [Event](#event), [Todo](#todo), [UnionOfEventTodo](#unionofeventtodo) |
| <a id="prodid"></a>**prodid**<br/>This property specifies the identifier for the product that created the iCalendar object. Defined in RFC 2445 sec. 4.7.2 | <sub>0..\*</sub><br/>string | [Calendar](#calendar) |
| <a id="range"></a>**range**<br/>To specify the effective range of recurrence instances from the instance specified by the recurrence identifier specified by the property. It is intended to express the RANGE parameter specified in RFC 2445 sec. 4.2.13. The set of possible values for this property is limited. See also the documentation for ncal:recurrenceId for more details. | <sub>0..1</sub><br/>[RecurrenceIdentifierRange](#recurrenceidentifierrange) | [RecurrenceIdentifier](#recurrenceidentifier) |
| <a id="rdate"></a>**rdate**<br/>This property defines the list of date/times for a recurrence set. Inspired by RFC 2445 sec. 4.8.5.3. Note that RFC allows both DATE, DATE-TIME and PERIOD values for this property. That's why the range has been set to NcalTimeEntity. | <sub>0..\*</sub><br/>[NcalTimeEntity](#ncaltimeentity) | [Event](#event), [Journal](#journal), [Timezone](#timezone), [TimezoneObservance](#timezoneobservance), [Todo](#todo), [UnionOfTimezoneObservanceEventJournalTimezoneTodo](#unionoftimezoneobservanceeventjournaltimezonetodo) |
| <a id="recurrenceid"></a>**recurrenceId**<br/>This property is used in conjunction with the "UID" and "SEQUENCE" property to identify a specific instance of a recurring "VEVENT", "VTODO" or "VJOURNAL" calendar component. The property value is the effective value of the "DTSTART" property of the recurrence instance. Inspired by the RFC 2445 sec. 4.8.4.4 | <sub>0..1</sub><br/>[RecurrenceIdentifier](#recurrenceidentifier) | [Event](#event), [Journal](#journal), [Timezone](#timezone), [Todo](#todo), [UnionOfEventJournalTimezoneTodo](#unionofeventjournaltimezonetodo) |
| <a id="recurrenceiddatetime"></a>**recurrenceIdDateTime**<br/>The date and time of a recurrence identifier. Provided to express the actual value of the ncal:recurrenceId property. See documentation for ncal:recurrenceId for details. | <sub>0..1</sub><br/>[NcalDateTime](#ncaldatetime) | [RecurrenceIdentifier](#recurrenceidentifier) |
| <a id="related"></a>**related**<br/>To specify the relationship of the alarm trigger with respect to the start or end of the calendar component. Inspired by RFC 2445 4.2.14. The RFC has specified two possible values for this property ('START' and 'END') they have been expressed as instances of the TriggerRelation class. | <sub>0..\*</sub><br/>[TriggerRelation](#triggerrelation) | [Trigger](#trigger) |
| <a id="relatedtochild"></a>**relatedToChild**<br/>The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with RELTYPE=CHILD parameter. | <sub>0..\*</sub><br/>string | [Event](#event), [Journal](#journal), [Todo](#todo), [UnionOfEventJournalTodo](#unionofeventjournaltodo) |
| <a id="relatedtoparent"></a>**relatedToParent**<br/>The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided that it is more natural to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with no RELTYPE parameter (the default value is PARENT), or with explicit RELTYPE=PARENT parameter. | <sub>0..\*</sub><br/>string | [Event](#event), [Journal](#journal), [Todo](#todo), [UnionOfEventJournalTodo](#unionofeventjournaltodo) |
| <a id="relatedtosibling"></a>**relatedToSibling**<br/>The property is used to represent a relationship or reference between one calendar component and another. Inspired by RFC 2445 sec. 4.8.4.5. Originally this property had a RELTYPE parameter. It has been decided that it is more natural to introduce three different properties to express the values of that parameter. This property expresses the RELATED-TO property with RELTYPE=SIBLING parameter. | <sub>0..\*</sub><br/>string | [Event](#event), [Journal](#journal), [Todo](#todo), [UnionOfEventJournalTodo](#unionofeventjournaltodo) |
| <a id="repeat"></a>**repeat**<br/>This property defines the number of time the alarm should be repeated, after the initial trigger. Inspired by RFC 2445 sec. 4.8.6.2 | <sub>0..1</sub><br/>integer | [Alarm](#alarm) |
| <a id="requeststatus"></a>**requestStatus**<br/>This property defines the status code returned for a scheduling request. Inspired by RFC 2445 sec. 4.8.8.2. Original value of this property was a four-element structure. The RequestStatus class has been introduced to express it. In RFC 2445 this property could have the LANGUAGE parameter. This has been discarded in this ontology. Use xml:lang literals to express it if necessary. | <sub>0..1</sub><br/>[RequestStatus](#requeststatus) | [Event](#event), [Freebusy](#freebusy), [Journal](#journal), [Todo](#todo), [UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo) |
| <a id="requeststatusdata"></a>**requestStatusData**<br/>Additional data associated with a request status. Inspired by the third part of the structured value for the REQUEST-STATUS property defined in RFC 2445 sec. 4.8.8.2 ("Textual exception data. For example, the offending property name and value or complete property line") | <sub>0..\*</sub><br/>string | [RequestStatus](#requeststatus) |
| <a id="resources"></a>**resources**<br/>Defines the equipment or resources anticipated for an activity specified by a calendar entity. Inspired by RFC 2445 sec. 4.8.1.10 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the resourcesAltRep property. This property specifies multiple resources. The order is not important. it is recommended to introduce a separate triple for each resource. | <sub>0..\*</sub><br/>string | [Event](#event), [Todo](#todo), [UnionOfEventTodo](#unionofeventtodo) |
| <a id="resourcesaltrep"></a>**resourcesAltRep**<br/>Alternate representation of the resources needed for an event or todo. Introduced to cover the ALTREP parameter of the resources property. See documentation for ncal:resources for details. | <sub>0..\*</sub><br/>[Resource](#resource) | [Event](#event), [Todo](#todo), [UnionOfEventTodo](#unionofeventtodo) |
| <a id="returnstatus"></a>**returnStatus**<br/>Short return status. Inspired by the first element of the structured value of the REQUEST-STATUS property described in RFC 2445 sec. 4.8.8.2. The short return status is a PERIOD character (US-ASCII decimal 46) separated 3-tuple of integers. For example, "3.1.1". The successive levels of integers provide for a successive level of status code granularity. The following are initial classes for the return status code. Individual iCalendar object methods will define specific return status codes for these classes. In addition, other classes for the return status code may be defined using the registration process defined later in this memo. 1.xx - Preliminary success. This class of status of status code indicates that the request has request has been initially processed but that completion is pending. 2.xx -Successful. This class of status code indicates that the request was completed successfuly. However, the exact status code can indicate that a fallback has been taken. 3.xx - Client Error. This class of status code indicates that the request was not successful. The error is the result of either a syntax or a semantic error in the client formatted request. Request should not be retried until the condition in the request is corrected. 4.xx - Scheduling Error. This class of status code indicates that the request was not successful. Some sort of error occurred within the calendaring and scheduling service, not directly related to the request itself. | <sub>0..1</sub><br/>string | [RequestStatus](#requeststatus) |
| <a id="role"></a>**role**<br/>To specify the participation role for the calendar user specified by the property. Inspired by the RFC 2445 sec. 4.2.16. Originally this property had a limited vocabulary for values. The terms of that vocabulary have been expressed as instances of the AttendeeRole class. | <sub>0..\*</sub><br/>[AttendeeRole](#attendeerole) | [Attendee](#attendee) |
| <a id="rrule"></a>**rrule**<br/>This property defines a rule or repeating pattern for recurring events, to-dos, or time zone definitions. sec. 4.8.5.4 | <sub>0..\*</sub><br/>[RecurrenceRule](#recurrencerule) | [Event](#event), [Journal](#journal), [Timezone](#timezone), [TimezoneObservance](#timezoneobservance), [Todo](#todo), [UnionOfTimezoneObservanceEventJournalTimezoneTodo](#unionoftimezoneobservanceeventjournaltimezonetodo) |
| <a id="rsvp"></a>**rsvp**<br/>To specify whether there is an expectation of a favor of a reply from the calendar user specified by the property value. Inspired by RFC 2445 sec. 4.2.17 | <sub>0..1</sub><br/>boolean | [Attendee](#attendee) |
| <a id="sentby"></a>**sentBy**<br/>To specify the calendar user that is acting on behalf of the calendar user specified by the property. Inspired by RFC 2445 sec. 4.2.18. The original data type of this property was a mailto: URI. This has been changed to nco:Contact to promote integration between NCO and NCAL. | <sub>0..\*</sub><br/>[Resource](#resource) | [Attendee](#attendee), [AttendeeOrOrganizer](#attendeeororganizer), [Organizer](#organizer) |
| <a id="sequence"></a>**sequence**<br/>This property defines the revision sequence number of the calendar component within a sequence of revisions. Inspired by RFC 2445 sec. 4.8.7.4 | <sub>0..1</sub><br/>integer | [Event](#event), [Journal](#journal), [Todo](#todo), [UnionOfEventJournalTodo](#unionofeventjournaltodo) |
| <a id="standard"></a>**standard**<br/>Links the timezone with the standard timezone observance. This property has no direct equivalent in the RFC 2445. It has been inspired by the structure of the Vtimezone component defined in sec.4.6.5 | <sub>0..1</sub><br/>[TimezoneObservance](#timezoneobservance) | [Timezone](#timezone) |
| <a id="statusdescription"></a>**statusDescription**<br/>Longer return status description. Inspired by the second part of the structured value of the REQUEST-STATUS property defined in RFC 2445 sec. 4.8.8.2 | <sub>0..1</sub><br/>string | [RequestStatus](#requeststatus) |
| <a id="summary"></a>**summary**<br/>Defines a short summary or subject for the calendar component. Inspired by RFC 2445 sec 4.8.1.12 with the following reservations: the LANGUAGE parameter has been discarded. Please use xml:lang literals to express language. For the ALTREP parameter use the summaryAltRep property. | <sub>0..\*</sub><br/>string | [Alarm](#alarm), [Event](#event), [Journal](#journal), [Todo](#todo), [UnionOfAlarmEventJournalTodo](#unionofalarmeventjournaltodo) |
| <a id="summaryaltrep"></a>**summaryAltRep**<br/>Alternate representation of the comment. Introduced to cover the ALTREP parameter of the SUMMARY property. See documentation of ncal:summary for details. | <sub>0..\*</sub><br/>[Resource](#resource) | [Alarm](#alarm), [Event](#event), [Journal](#journal), [Todo](#todo), [UnionOfAlarmEventJournalTodo](#unionofalarmeventjournaltodo) |
| <a id="todostatus"></a>**todoStatus**<br/>Defines the overall status or confirmation for a todo. Based on the STATUS property defined in RFC 2445 sec. 4.8.1.11. | <sub>0..1</sub><br/>[TodoStatus](#todostatus) | [Todo](#todo) |
| <a id="transp"></a>**transp**<br/>Defines whether an event is transparent or not to busy time searches. Inspired by RFC 2445 sec.4.8.2.7. Values for this property can be chosen from a limited vocabulary. To express this a TimeTransparency class has been introduced. | <sub>0..1</sub><br/>[TimeTransparency](#timetransparency) | [Event](#event) |
| <a id="trigger"></a>**trigger**<br/>This property specifies when an alarm will trigger. Inspired by RFC 2445 sec. 4.8.6.3 Originally the value of this property could accept two types : duration and date-time. To express this fact a Trigger class has been introduced. It also has a related property to account for the RELATED parameter. | <sub>0..\*</sub><br/>[Trigger](#trigger) | [Alarm](#alarm), [Event](#event), [Todo](#todo), [UnionOfAlarmEventTodo](#unionofalarmeventtodo) |
| <a id="triggerdatetime"></a>**triggerDateTime**<br/>The exact date and time of the trigger. This property has been created to express the VALUE=DATE, and VALUE=DATE-TIME parameters of the TRIGGER property. See the documentation for ncal:trigger for more details | <sub>0..1</sub><br/>datetime | [Trigger](#trigger) |
| <a id="triggerduration"></a>**triggerDuration**<br/>The duration of a trigger. This property has been created to express the VALUE=DURATION parameter of the TRIGGER property. See documentation for ncal:trigger for more details. | <sub>0..1</sub><br/>xsdDuration | [Trigger](#trigger) |
| <a id="tzid"></a>**tzid**<br/>This property specifies the text value that uniquely identifies the "VTIMEZONE" calendar component. Inspired by RFC 2445 sec 4.8.3.1 | <sub>0..1</sub><br/>string | [Timezone](#timezone) |
| <a id="tzname"></a>**tzname**<br/>Specifies the customary designation for a timezone description. Inspired by RFC 2445 sec. 4.8.3.2 The LANGUAGE parameter has been discarded. Please xml:lang literals to express languages. Original specification for the domain of this property stated that it must appear within the timezone component. In this ontology the TimezoneObservance class has been itroduced to clarify this specification. | <sub>0..\*</sub><br/>string | [TimezoneObservance](#timezoneobservance) |
| <a id="tzoffsetfrom"></a>**tzoffsetfrom**<br/>This property specifies the offset which is in use prior to this time zone observance. Inspired by RFC 2445 sec. 4.8.3.3. The original domain was underspecified. It said that this property must appear within a Timezone component. In this ontology a TimezoneObservance class has been introduced to clarify this specification. The original range was UTC-OFFSET. There is no equivalent among the XSD datatypes so plain string was chosen. | <sub>0..1</sub><br/>string | [TimezoneObservance](#timezoneobservance) |
| <a id="tzoffsetto"></a>**tzoffsetto**<br/>This property specifies the offset which is in use in this time zone observance. nspired by RFC 2445 sec. 4.8.3.4. The original domain was underspecified. It said that this property must appear within a Timezone component. In this ontology a TimezoneObservance class has been introduced to clarify this specification. The original range was UTC-OFFSET. There is no equivalent among the XSD datatypes so plain string was chosen. | <sub>0..1</sub><br/>string | [TimezoneObservance](#timezoneobservance) |
| <a id="tzurl"></a>**tzurl**<br/>The TZURL provides a means for a VTIMEZONE component to point to a network location that can be used to retrieve an up-to- date version of itself. Inspired by RFC 2445 sec. 4.8.3.5. Originally the range of this property had been specified as URI. | <sub>0..\*</sub><br/>[Resource](#resource) | [Timezone](#timezone) |
| <a id="uid"></a>**uid**<br/>This property defines the persistent, globally unique identifier for the calendar component. Inspired by the RFC 2445 sec 4.8.4.7 | <sub>0..1</sub><br/>string | [Event](#event), [Freebusy](#freebusy), [Journal](#journal), [Todo](#todo), [UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo) |
| <a id="until"></a>**until**<br/>The UNTIL rule part defines a date-time value which bounds the recurrence rule in an inclusive manner. If the value specified by UNTIL is synchronized with the specified recurrence, this date or date-time becomes the last instance of the recurrence. If specified as a date-time value, then it MUST be specified in an UTC time format. If not present, and the COUNT rule part is also not present, the RRULE is considered to repeat forever. | <sub>0..\*</sub><br/>datetime | [RecurrenceRule](#recurrencerule) |
| <a id="url"></a>**url**<br/>This property defines a Uniform Resource Locator (URL) associated with the iCalendar object. Inspired by the RFC 2445 sec. 4.8.4.6. Original range had been specified as URI. | <sub>0..1</sub><br/>[Resource](#resource) | [Event](#event), [Freebusy](#freebusy), [Journal](#journal), [Todo](#todo), [UnionOfEventFreebusyJournalTodo](#unionofeventfreebusyjournaltodo) |
| <a id="version"></a>**version**<br/>This property specifies the identifier corresponding to the highest version number or the minimum and maximum range of the iCalendar specification that is required in order to interpret the iCalendar object. Defined in RFC 2445 sec. 4.7.4 | <sub>0..\*</sub><br/>string | [Calendar](#calendar) |
| <a id="wkst"></a>**wkst**<br/>The day that's counted as the start of the week. It is used to disambiguate the byweekno rule. Defined in RFC 2445 sec. 4.3.10 | <sub>0..1</sub><br/>[Weekday](#weekday) | [RecurrenceRule](#recurrencerule) |

## Enums


### AccessClassificationEnum

Individuals of the class AccessClassification.

| Text | Meaning: | Description |
| --- | --- | --- |
| confidentialClassification | ncal:confidentialClassification | The source gives no description. |
| privateClassification | ncal:privateClassification | The source gives no description. |
| publicClassification | ncal:publicClassification | The source gives no description. |

### AlarmActionEnum

Individuals of the class AlarmAction.

| Text | Meaning: | Description |
| --- | --- | --- |
| audioAction | ncal:audioAction | The source gives no description. |
| displayAction | ncal:displayAction | The source gives no description. |
| emailAction | ncal:emailAction | The source gives no description. |
| procedureAction | ncal:procedureAction | The source gives no description. |

### AttachmentEncodingEnum

Individuals of the class AttachmentEncoding.

| Text | Meaning: | Description |
| --- | --- | --- |
| _8bitEncoding | ncal:_8bitEncoding | The source gives no description. |
| base64Encoding | ncal:base64Encoding | The source gives no description. |

### AttendeeRoleEnum

Individuals of the class AttendeeRole.

| Text | Meaning: | Description |
| --- | --- | --- |
| chairRole | ncal:chairRole | The source gives no description. |
| nonParticipantRole | ncal:nonParticipantRole | The source gives no description. |
| optParticipantRole | ncal:optParticipantRole | The source gives no description. |
| reqParticipantRole | ncal:reqParticipantRole | The source gives no description. |

### CalendarScaleEnum

Individuals of the class CalendarScale.

| Text | Meaning: | Description |
| --- | --- | --- |
| gregorianCalendarScale | ncal:gregorianCalendarScale | The source gives no description. |

### CalendarUserTypeEnum

Individuals of the class CalendarUserType.

| Text | Meaning: | Description |
| --- | --- | --- |
| groupUserType | ncal:groupUserType | The source gives no description. |
| individualUserType | ncal:individualUserType | The source gives no description. |
| resourceUserType | ncal:resourceUserType | The source gives no description. |
| roomUserType | ncal:roomUserType | The source gives no description. |
| unknownUserType | ncal:unknownUserType | The source gives no description. |

### EventStatusEnum

Individuals of the class EventStatus.

| Text | Meaning: | Description |
| --- | --- | --- |
| cancelledEventStatus | ncal:cancelledEventStatus | The source gives no description. |
| confirmedStatus | ncal:confirmedStatus | The source gives no description. |
| tentativeStatus | ncal:tentativeStatus | The source gives no description. |

### FreebusyTypeEnum

Individuals of the class FreebusyType.

| Text | Meaning: | Description |
| --- | --- | --- |
| busyFreebusyType | ncal:busyFreebusyType | The source gives no description. |
| busyTentativeFreebusyType | ncal:busyTentativeFreebusyType | The source gives no description. |
| busyUnavailableFreebusyType | ncal:busyUnavailableFreebusyType | The source gives no description. |
| freeFreebusyType | ncal:freeFreebusyType | The source gives no description. |

### JournalStatusEnum

Individuals of the class JournalStatus.

| Text | Meaning: | Description |
| --- | --- | --- |
| cancelledJournalStatus | ncal:cancelledJournalStatus | The source gives no description. |
| draftStatus | ncal:draftStatus | The source gives no description. |
| finalStatus | ncal:finalStatus | The source gives no description. |

### ParticipationStatusEnum

Individuals of the class ParticipationStatus.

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

| Text | Meaning: | Description |
| --- | --- | --- |
| thisAndFutureRange | ncal:thisAndFutureRange | The source gives no description. |
| thisAndPriorRange | ncal:thisAndPriorRange | The source gives no description. |

### TimeTransparencyEnum

Individuals of the class TimeTransparency.

| Text | Meaning: | Description |
| --- | --- | --- |
| opaqueTransparency | ncal:opaqueTransparency | The source gives no description. |
| transparentTransparency | ncal:transparentTransparency | The source gives no description. |

### TodoStatusEnum

Individuals of the class TodoStatus.

| Text | Meaning: | Description |
| --- | --- | --- |
| cancelledTodoStatus | ncal:cancelledTodoStatus | The source gives no description. |
| completedStatus | ncal:completedStatus | The source gives no description. |
| inProcessStatus | ncal:inProcessStatus | The source gives no description. |
| needsActionStatus | ncal:needsActionStatus | The source gives no description. |

### TriggerRelationEnum

Individuals of the class TriggerRelation.

| Text | Meaning: | Description |
| --- | --- | --- |
| endTriggerRelation | ncal:endTriggerRelation | The source gives no description. |
| startTriggerRelation | ncal:startTriggerRelation | The source gives no description. |

### WeekdayEnum

Individuals of the class Weekday.

| Text | Meaning: | Description |
| --- | --- | --- |
| friday | ncal:friday | The source gives no description. |
| monday | ncal:monday | The source gives no description. |
| saturday | ncal:saturday | The source gives no description. |
| sunday | ncal:sunday | The source gives no description. |
| thursday | ncal:thursday | The source gives no description. |
| tuesday | ncal:tuesday | The source gives no description. |
| wednesday | ncal:wednesday | The source gives no description. |

