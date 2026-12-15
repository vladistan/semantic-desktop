
# NUAO


**metamodel version:** 1.12.0

**version:** 0.1.0


The NUAO vocabulary, adapted from its upstream source.


## Class Diagram

![class_diagram](images/class_diagram.svg)

## ERD Diagram

![erd_diagram](images/erd_diagram.svg)

## Classes


### DesktopEvent

A desktop event: activity performed by an user. A "hook" class that should be extended by other ontologies such as desktop service ontology to specify which application or service was involved in the desktop event.

![class_desktopevent_erd](images/class_desktopevent_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[duration](#duration)** | <sub>0..1</sub> | xsdDuration | Duration of the event. Deprecated in favor of nuao:end. |
| **[end](#end)** | <sub>0..1</sub> | datetime | The time the event finished |
| **[initiatingAgent](#initiatingagent)** | <sub>1..\*</sub> | [Resource](#resource) | Relates an event to the agent initiating the event. |
| **[involves](#involves)** | <sub>0..\*</sub> | [Resource](#resource) | Relates an event to the resources that are involved in the event. |
| **[start](#start)** | <sub>0..1</sub> | datetime | The time of the start of the event |
| **[targettedResource](#targettedresource)** | <sub>1..\*</sub> | [Resource](#resource) | Relates an event to the resource that was targetted in the event. |

#### Parents

 * [Event](#event) - An event: activity that have a specific start datetime and possibly a duration

#### Children

 * [FocusEvent](#focusevent) - An event which refers to the timespan in which a resource was in the focus of the user.
 * [ModificationEvent](#modificationevent) - An event that lead to changes of the resource that are meaningful to the user
 * [UsageEvent](#usageevent) - An event of primary or intended use of the resource by the user. Primary or intended use is defined as the use by the consumer of the resource, such as watching a movie or listening to a song. Not to be confused with a low-level read on a file.




### Event

An event: activity that have a specific start datetime and possibly a duration

![class_event_erd](images/class_event_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[duration](#duration)** | <sub>0..1</sub> | xsdDuration | Duration of the event. Deprecated in favor of nuao:end. |
| **[end](#end)** | <sub>0..1</sub> | datetime | The time the event finished |
| **[initiatingAgent](#initiatingagent)** | <sub>1..\*</sub> | [Resource](#resource) | Relates an event to the agent initiating the event. |
| **[involves](#involves)** | <sub>0..\*</sub> | [Resource](#resource) | Relates an event to the resources that are involved in the event. |
| **[start](#start)** | <sub>0..1</sub> | datetime | The time of the start of the event |
| **[targettedResource](#targettedresource)** | <sub>1..\*</sub> | [Resource](#resource) | Relates an event to the resource that was targetted in the event. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Children

 * [DesktopEvent](#desktopevent) - A desktop event: activity performed by an user. A "hook" class that should be extended by other ontologies such as desktop service ontology to specify which application or service was involved in the desktop event.




### FocusEvent

An event which refers to the timespan in which a resource was in the focus of the user.

![class_focusevent_erd](images/class_focusevent_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[duration](#duration)** | <sub>0..1</sub> | xsdDuration | Duration of the event. Deprecated in favor of nuao:end. |
| **[end](#end)** | <sub>0..1</sub> | datetime | The time the event finished |
| **[initiatingAgent](#initiatingagent)** | <sub>1..\*</sub> | [Resource](#resource) | Relates an event to the agent initiating the event. |
| **[involves](#involves)** | <sub>0..\*</sub> | [Resource](#resource) | Relates an event to the resources that are involved in the event. |
| **[start](#start)** | <sub>0..1</sub> | datetime | The time of the start of the event |
| **[targettedResource](#targettedresource)** | <sub>1..\*</sub> | [Resource](#resource) | Relates an event to the resource that was targetted in the event. |

#### Parents

 * [DesktopEvent](#desktopevent) - A desktop event: activity performed by an user. A "hook" class that should be extended by other ontologies such as desktop service ontology to specify which application or service was involved in the desktop event.




### ModificationEvent

An event that lead to changes of the resource that are meaningful to the user

![class_modificationevent_erd](images/class_modificationevent_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[duration](#duration)** | <sub>0..1</sub> | xsdDuration | Duration of the event. Deprecated in favor of nuao:end. |
| **[end](#end)** | <sub>0..1</sub> | datetime | The time the event finished |
| **[initiatingAgent](#initiatingagent)** | <sub>1..\*</sub> | [Resource](#resource) | Relates an event to the agent initiating the event. |
| **[involves](#involves)** | <sub>0..\*</sub> | [Resource](#resource) | Relates an event to the resources that are involved in the event. |
| **[start](#start)** | <sub>0..1</sub> | datetime | The time of the start of the event |
| **[targettedResource](#targettedresource)** | <sub>1..\*</sub> | [Resource](#resource) | Relates an event to the resource that was targetted in the event. |

#### Parents

 * [DesktopEvent](#desktopevent) - A desktop event: activity performed by an user. A "hook" class that should be extended by other ontologies such as desktop service ontology to specify which application or service was involved in the desktop event.




### Resource

Anything that has an identifier; the root of every module.

![class_resource_erd](images/class_resource_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Children

 * [Event](#event) - An event: activity that have a specific start datetime and possibly a duration

#### Referenced by:

 *  **[Event](#event)** : initiatingAgent  <sub>1..1</sub> 
 *  **[Event](#event)** : involves  <sub>0..\*</sub> 
 *  **[Event](#event)** : targettedResource  <sub>1..\*</sub> 




### UsageEvent

An event of primary or intended use of the resource by the user. Primary or intended use is defined as the use by the consumer of the resource, such as watching a movie or listening to a song. Not to be confused with a low-level read on a file.

![class_usageevent_erd](images/class_usageevent_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[duration](#duration)** | <sub>0..1</sub> | xsdDuration | Duration of the event. Deprecated in favor of nuao:end. |
| **[end](#end)** | <sub>0..1</sub> | datetime | The time the event finished |
| **[initiatingAgent](#initiatingagent)** | <sub>1..\*</sub> | [Resource](#resource) | Relates an event to the agent initiating the event. |
| **[involves](#involves)** | <sub>0..\*</sub> | [Resource](#resource) | Relates an event to the resources that are involved in the event. |
| **[start](#start)** | <sub>0..1</sub> | datetime | The time of the start of the event |
| **[targettedResource](#targettedresource)** | <sub>1..\*</sub> | [Resource](#resource) | Relates an event to the resource that was targetted in the event. |

#### Parents

 * [DesktopEvent](#desktopevent) - A desktop event: activity performed by an user. A "hook" class that should be extended by other ontologies such as desktop service ontology to specify which application or service was involved in the desktop event.




## Slots

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="id"></a>**id**<br/>Identifier of a resource. | <sub>1..1</sub><br/>uriorcurie | [DesktopEvent](#desktopevent), [Event](#event), [FocusEvent](#focusevent), [ModificationEvent](#modificationevent), [Resource](#resource), [UsageEvent](#usageevent) |
| <a id="duration"></a>**duration**<br/>Duration of the event. Deprecated in favor of nuao:end. | <sub>0..1</sub><br/>xsdDuration | [DesktopEvent](#desktopevent), [Event](#event), [FocusEvent](#focusevent), [ModificationEvent](#modificationevent), [UsageEvent](#usageevent) |
| <a id="end"></a>**end**<br/>The time the event finished | <sub>0..1</sub><br/>datetime | [DesktopEvent](#desktopevent), [Event](#event), [FocusEvent](#focusevent), [ModificationEvent](#modificationevent), [UsageEvent](#usageevent) |
| <a id="eventcount"></a>**eventCount**<br/>The total number of events | <sub>0..1</sub><br/>integer |  |
| <a id="firstevent"></a>**firstEvent**<br/>The start time of the first event | <sub>0..1</sub><br/>datetime |  |
| <a id="firstmodification"></a>**firstModification**<br/>The start time of the first modification | <sub>0..1</sub><br/>datetime |  |
| <a id="firstusage"></a>**firstUsage**<br/>The start time of the first usage | <sub>0..1</sub><br/>datetime |  |
| <a id="initiatingagent"></a>**initiatingAgent**<br/>Relates an event to the agent initiating the event. | <sub>1..1</sub><br/>[Resource](#resource) | [DesktopEvent](#desktopevent), [Event](#event), [FocusEvent](#focusevent), [ModificationEvent](#modificationevent), [UsageEvent](#usageevent) |
| <a id="involves"></a>**involves**<br/>Relates an event to the resources that are involved in the event. | <sub>0..\*</sub><br/>[Resource](#resource) | [DesktopEvent](#desktopevent), [Event](#event), [FocusEvent](#focusevent), [ModificationEvent](#modificationevent), [UsageEvent](#usageevent) |
| <a id="lastevent"></a>**lastEvent**<br/>The start time of the last event | <sub>0..1</sub><br/>datetime |  |
| <a id="lastmodification"></a>**lastModification**<br/>The start time of the last modification | <sub>0..1</sub><br/>datetime |  |
| <a id="lastusage"></a>**lastUsage**<br/>The start time of the last usage | <sub>0..1</sub><br/>datetime |  |
| <a id="modificationcount"></a>**modificationCount**<br/>The total number of modifications | <sub>0..1</sub><br/>integer |  |
| <a id="start"></a>**start**<br/>The time of the start of the event | <sub>0..1</sub><br/>datetime | [DesktopEvent](#desktopevent), [Event](#event), [FocusEvent](#focusevent), [ModificationEvent](#modificationevent), [UsageEvent](#usageevent) |
| <a id="targettedresource"></a>**targettedResource**<br/>Relates an event to the resource that was targetted in the event. | <sub>1..\*</sub><br/>[Resource](#resource) | [DesktopEvent](#desktopevent), [Event](#event), [FocusEvent](#focusevent), [ModificationEvent](#modificationevent), [UsageEvent](#usageevent) |
| <a id="totaleventduration"></a>**totalEventDuration**<br/>The total duration of all events | <sub>0..1</sub><br/>xsdDuration |  |
| <a id="totalfocusduration"></a>**totalFocusDuration**<br/>The total amount of time a resource was in focus during a UsageEvent. This property should be used to 'compress' several FocusEvent instances into the essential information. | <sub>0..1</sub><br/>xsdDuration |  |
| <a id="totalmodificationduration"></a>**totalModificationDuration**<br/>The total duration of all modifications | <sub>0..1</sub><br/>xsdDuration |  |
| <a id="totalusageduration"></a>**totalUsageDuration**<br/>The total duration of all usages | <sub>0..1</sub><br/>xsdDuration |  |
| <a id="usagecount"></a>**usageCount**<br/>The total number of usages | <sub>0..1</sub><br/>integer |  |

