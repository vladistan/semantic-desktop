
# NUAO


**metamodel version:** 1.12.0

**version:** 0.1.0


The NUAO vocabulary, adapted from its upstream source.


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
| [NUAO vocabulary](#nuao-vocabulary) | `https://w3id.org/semanticdesktop/nuao` | 5 | 0 |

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

 * [Event](#event) - An event: activity that have a specific start datetime and possibly a duration

#### Referenced by:

 *  **[Event](#event)** : initiatingAgent  <sub>1..1</sub> 
 *  **[Event](#event)** : involves  <sub>0..\*</sub> 
 *  **[Event](#event)** : targettedResource  <sub>1..\*</sub> 




## NUAO vocabulary

Schema `https://w3id.org/semanticdesktop/nuao`

The NUAO vocabulary, adapted from its upstream source.

| Name | Kind | Description |
| --- | --- | --- |
| [DesktopEvent](#desktopevent) | Class | A desktop event: activity performed by an user. A "hook" class that should be extended by other ontologies such as desktop service ontology to specify which application or service was involved in the desktop event. |
| [Event](#event) | Class | An event: activity that have a specific start datetime and possibly a duration |
| [FocusEvent](#focusevent) | Class | An event which refers to the timespan in which a resource was in the focus of the user. |
| [ModificationEvent](#modificationevent) | Class | An event that lead to changes of the resource that are meaningful to the user |
| [UsageEvent](#usageevent) | Class | An event of primary or intended use of the resource by the user. Primary or intended use is defined as the use by the consumer of the resource, such as watching a movie or listening to a song. Not to be confused with a low-level read on a file. |
![section_nuao_vocabulary_erd](images/section_nuao_vocabulary_erd.svg#only-light)![section_nuao_vocabulary_erd_dark](images/section_nuao_vocabulary_erd_dark.svg#only-dark)

### DesktopEvent

A desktop event: activity performed by an user. A "hook" class that should be extended by other ontologies such as desktop service ontology to specify which application or service was involved in the desktop event.

URI: [nuao:DesktopEvent](https://w3id.org/semanticdesktop/nuao#DesktopEvent)

Exact mappings: [legacy_nuao:DesktopEvent](http://www.semanticdesktop.org/ontologies/2010/01/25/nuao#DesktopEvent)

![class_desktopevent_erd](images/class_desktopevent_erd.svg#only-light)![class_desktopevent_erd_dark](images/class_desktopevent_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Event](#event)** |  |  |  |
| **[duration](#slot-duration)** | <sub>0..1</sub> | xsdDuration | Duration of the event. Deprecated in favor of nuao:end. |
| **[end](#slot-end)** | <sub>0..1</sub> | datetime | The time the event finished |
| **[initiatingAgent](#slot-initiatingagent)** | <sub>1..\*</sub> | [Resource](#resource) | Relates an event to the agent initiating the event. |
| **[involves](#slot-involves)** | <sub>0..\*</sub> | [Resource](#resource) | Relates an event to the resources that are involved in the event. |
| **[start](#slot-start)** | <sub>0..1</sub> | datetime | The time of the start of the event |
| **[targettedResource](#slot-targettedresource)** | <sub>1..\*</sub> | [Resource](#resource) | Relates an event to the resource that was targetted in the event. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Event](#event) - An event: activity that have a specific start datetime and possibly a duration ([nuao:Event](https://w3id.org/semanticdesktop/nuao#Event))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [FocusEvent](#focusevent) - An event which refers to the timespan in which a resource was in the focus of the user.
 * [ModificationEvent](#modificationevent) - An event that lead to changes of the resource that are meaningful to the user
 * [UsageEvent](#usageevent) - An event of primary or intended use of the resource by the user. Primary or intended use is defined as the use by the consumer of the resource, such as watching a movie or listening to a song. Not to be confused with a low-level read on a file.




### Event

An event: activity that have a specific start datetime and possibly a duration

URI: [nuao:Event](https://w3id.org/semanticdesktop/nuao#Event)

Exact mappings: [legacy_nuao:Event](http://www.semanticdesktop.org/ontologies/2010/01/25/nuao#Event)

![class_event_erd](images/class_event_erd.svg#only-light)![class_event_erd_dark](images/class_event_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[duration](#slot-duration)** | <sub>0..1</sub> | xsdDuration | Duration of the event. Deprecated in favor of nuao:end. |
| **[end](#slot-end)** | <sub>0..1</sub> | datetime | The time the event finished |
| **[initiatingAgent](#slot-initiatingagent)** | <sub>1..\*</sub> | [Resource](#resource) | Relates an event to the agent initiating the event. |
| **[involves](#slot-involves)** | <sub>0..\*</sub> | [Resource](#resource) | Relates an event to the resources that are involved in the event. |
| **[start](#slot-start)** | <sub>0..1</sub> | datetime | The time of the start of the event |
| **[targettedResource](#slot-targettedresource)** | <sub>1..\*</sub> | [Resource](#resource) | Relates an event to the resource that was targetted in the event. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [DesktopEvent](#desktopevent) - A desktop event: activity performed by an user. A "hook" class that should be extended by other ontologies such as desktop service ontology to specify which application or service was involved in the desktop event.




### FocusEvent

An event which refers to the timespan in which a resource was in the focus of the user.

URI: [nuao:FocusEvent](https://w3id.org/semanticdesktop/nuao#FocusEvent)

Exact mappings: [legacy_nuao:FocusEvent](http://www.semanticdesktop.org/ontologies/2010/01/25/nuao#FocusEvent)

![class_focusevent_erd](images/class_focusevent_erd.svg#only-light)![class_focusevent_erd_dark](images/class_focusevent_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Event](#event)** |  |  |  |
| **[duration](#slot-duration)** | <sub>0..1</sub> | xsdDuration | Duration of the event. Deprecated in favor of nuao:end. |
| **[end](#slot-end)** | <sub>0..1</sub> | datetime | The time the event finished |
| **[initiatingAgent](#slot-initiatingagent)** | <sub>1..\*</sub> | [Resource](#resource) | Relates an event to the agent initiating the event. |
| **[involves](#slot-involves)** | <sub>0..\*</sub> | [Resource](#resource) | Relates an event to the resources that are involved in the event. |
| **[start](#slot-start)** | <sub>0..1</sub> | datetime | The time of the start of the event |
| **[targettedResource](#slot-targettedresource)** | <sub>1..\*</sub> | [Resource](#resource) | Relates an event to the resource that was targetted in the event. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [DesktopEvent](#desktopevent) - A desktop event: activity performed by an user. A "hook" class that should be extended by other ontologies such as desktop service ontology to specify which application or service was involved in the desktop event. ([nuao:DesktopEvent](https://w3id.org/semanticdesktop/nuao#DesktopEvent))
     * [Event](#event) - An event: activity that have a specific start datetime and possibly a duration ([nuao:Event](https://w3id.org/semanticdesktop/nuao#Event))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### ModificationEvent

An event that lead to changes of the resource that are meaningful to the user

URI: [nuao:ModificationEvent](https://w3id.org/semanticdesktop/nuao#ModificationEvent)

Exact mappings: [legacy_nuao:ModificationEvent](http://www.semanticdesktop.org/ontologies/2010/01/25/nuao#ModificationEvent)

![class_modificationevent_erd](images/class_modificationevent_erd.svg#only-light)![class_modificationevent_erd_dark](images/class_modificationevent_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Event](#event)** |  |  |  |
| **[duration](#slot-duration)** | <sub>0..1</sub> | xsdDuration | Duration of the event. Deprecated in favor of nuao:end. |
| **[end](#slot-end)** | <sub>0..1</sub> | datetime | The time the event finished |
| **[initiatingAgent](#slot-initiatingagent)** | <sub>1..\*</sub> | [Resource](#resource) | Relates an event to the agent initiating the event. |
| **[involves](#slot-involves)** | <sub>0..\*</sub> | [Resource](#resource) | Relates an event to the resources that are involved in the event. |
| **[start](#slot-start)** | <sub>0..1</sub> | datetime | The time of the start of the event |
| **[targettedResource](#slot-targettedresource)** | <sub>1..\*</sub> | [Resource](#resource) | Relates an event to the resource that was targetted in the event. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [DesktopEvent](#desktopevent) - A desktop event: activity performed by an user. A "hook" class that should be extended by other ontologies such as desktop service ontology to specify which application or service was involved in the desktop event. ([nuao:DesktopEvent](https://w3id.org/semanticdesktop/nuao#DesktopEvent))
     * [Event](#event) - An event: activity that have a specific start datetime and possibly a duration ([nuao:Event](https://w3id.org/semanticdesktop/nuao#Event))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### UsageEvent

An event of primary or intended use of the resource by the user. Primary or intended use is defined as the use by the consumer of the resource, such as watching a movie or listening to a song. Not to be confused with a low-level read on a file.

URI: [nuao:UsageEvent](https://w3id.org/semanticdesktop/nuao#UsageEvent)

Exact mappings: [legacy_nuao:UsageEvent](http://www.semanticdesktop.org/ontologies/2010/01/25/nuao#UsageEvent)

![class_usageevent_erd](images/class_usageevent_erd.svg#only-light)![class_usageevent_erd_dark](images/class_usageevent_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Event](#event)** |  |  |  |
| **[duration](#slot-duration)** | <sub>0..1</sub> | xsdDuration | Duration of the event. Deprecated in favor of nuao:end. |
| **[end](#slot-end)** | <sub>0..1</sub> | datetime | The time the event finished |
| **[initiatingAgent](#slot-initiatingagent)** | <sub>1..\*</sub> | [Resource](#resource) | Relates an event to the agent initiating the event. |
| **[involves](#slot-involves)** | <sub>0..\*</sub> | [Resource](#resource) | Relates an event to the resources that are involved in the event. |
| **[start](#slot-start)** | <sub>0..1</sub> | datetime | The time of the start of the event |
| **[targettedResource](#slot-targettedresource)** | <sub>1..\*</sub> | [Resource](#resource) | Relates an event to the resource that was targetted in the event. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [DesktopEvent](#desktopevent) - A desktop event: activity performed by an user. A "hook" class that should be extended by other ontologies such as desktop service ontology to specify which application or service was involved in the desktop event. ([nuao:DesktopEvent](https://w3id.org/semanticdesktop/nuao#DesktopEvent))
     * [Event](#event) - An event: activity that have a specific start datetime and possibly a duration ([nuao:Event](https://w3id.org/semanticdesktop/nuao#Event))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




## Slots


### Semantic Desktop base

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="slot-id"></a>**id**<br/>Identifier of a resource.<br/>URI: [base:id](https://w3id.org/semanticdesktop/base#id) | <sub>1..1</sub><br/>uriorcurie | [DesktopEvent](#desktopevent), [Event](#event), [FocusEvent](#focusevent), [ModificationEvent](#modificationevent), [Resource](#resource), [UsageEvent](#usageevent) |

### NUAO vocabulary

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="slot-duration"></a>**duration**<br/>Duration of the event. Deprecated in favor of nuao:end.<br/>URI: [nuao:duration](https://w3id.org/semanticdesktop/nuao#duration)<br/>Exact mappings: [legacy_nuao:duration](http://www.semanticdesktop.org/ontologies/2010/01/25/nuao#duration) | <sub>0..1</sub><br/>xsdDuration | [DesktopEvent](#desktopevent), [Event](#event), [FocusEvent](#focusevent), [ModificationEvent](#modificationevent), [UsageEvent](#usageevent) |
| <a id="slot-end"></a>**end**<br/>The time the event finished<br/>URI: [nuao:end](https://w3id.org/semanticdesktop/nuao#end)<br/>Exact mappings: [legacy_nuao:end](http://www.semanticdesktop.org/ontologies/2010/01/25/nuao#end) | <sub>0..1</sub><br/>datetime | [DesktopEvent](#desktopevent), [Event](#event), [FocusEvent](#focusevent), [ModificationEvent](#modificationevent), [UsageEvent](#usageevent) |
| <a id="slot-eventcount"></a>**eventCount**<br/>The total number of events<br/>URI: [nuao:eventCount](https://w3id.org/semanticdesktop/nuao#eventCount)<br/>Exact mappings: [legacy_nuao:eventCount](http://www.semanticdesktop.org/ontologies/2010/01/25/nuao#eventCount) | <sub>0..1</sub><br/>integer |  |
| <a id="slot-firstevent"></a>**firstEvent**<br/>The start time of the first event<br/>URI: [nuao:firstEvent](https://w3id.org/semanticdesktop/nuao#firstEvent)<br/>Exact mappings: [legacy_nuao:firstEvent](http://www.semanticdesktop.org/ontologies/2010/01/25/nuao#firstEvent) | <sub>0..1</sub><br/>datetime |  |
| <a id="slot-firstmodification"></a>**firstModification**<br/>The start time of the first modification<br/>URI: [nuao:firstModification](https://w3id.org/semanticdesktop/nuao#firstModification)<br/>Exact mappings: [legacy_nuao:firstModification](http://www.semanticdesktop.org/ontologies/2010/01/25/nuao#firstModification) | <sub>0..1</sub><br/>datetime |  |
| <a id="slot-firstusage"></a>**firstUsage**<br/>The start time of the first usage<br/>URI: [nuao:firstUsage](https://w3id.org/semanticdesktop/nuao#firstUsage)<br/>Exact mappings: [legacy_nuao:firstUsage](http://www.semanticdesktop.org/ontologies/2010/01/25/nuao#firstUsage) | <sub>0..1</sub><br/>datetime |  |
| <a id="slot-initiatingagent"></a>**initiatingAgent**<br/>Relates an event to the agent initiating the event.<br/>URI: [nuao:initiatingAgent](https://w3id.org/semanticdesktop/nuao#initiatingAgent)<br/>Exact mappings: [legacy_nuao:initiatingAgent](http://www.semanticdesktop.org/ontologies/2010/01/25/nuao#initiatingAgent) | <sub>1..\*</sub><br/>[Resource](#resource) | [DesktopEvent](#desktopevent), [Event](#event), [FocusEvent](#focusevent), [ModificationEvent](#modificationevent), [UsageEvent](#usageevent) |
| <a id="slot-involves"></a>**involves**<br/>Relates an event to the resources that are involved in the event.<br/>URI: [nuao:involves](https://w3id.org/semanticdesktop/nuao#involves)<br/>Exact mappings: [legacy_nuao:involves](http://www.semanticdesktop.org/ontologies/2010/01/25/nuao#involves) | <sub>0..\*</sub><br/>[Resource](#resource) | [DesktopEvent](#desktopevent), [Event](#event), [FocusEvent](#focusevent), [ModificationEvent](#modificationevent), [UsageEvent](#usageevent) |
| <a id="slot-lastevent"></a>**lastEvent**<br/>The start time of the last event<br/>URI: [nuao:lastEvent](https://w3id.org/semanticdesktop/nuao#lastEvent)<br/>Exact mappings: [legacy_nuao:lastEvent](http://www.semanticdesktop.org/ontologies/2010/01/25/nuao#lastEvent) | <sub>0..1</sub><br/>datetime |  |
| <a id="slot-lastmodification"></a>**lastModification**<br/>The start time of the last modification<br/>URI: [nuao:lastModification](https://w3id.org/semanticdesktop/nuao#lastModification)<br/>Exact mappings: [legacy_nuao:lastModification](http://www.semanticdesktop.org/ontologies/2010/01/25/nuao#lastModification) | <sub>0..1</sub><br/>datetime |  |
| <a id="slot-lastusage"></a>**lastUsage**<br/>The start time of the last usage<br/>URI: [nuao:lastUsage](https://w3id.org/semanticdesktop/nuao#lastUsage)<br/>Exact mappings: [legacy_nuao:lastUsage](http://www.semanticdesktop.org/ontologies/2010/01/25/nuao#lastUsage) | <sub>0..1</sub><br/>datetime |  |
| <a id="slot-modificationcount"></a>**modificationCount**<br/>The total number of modifications<br/>URI: [nuao:modificationCount](https://w3id.org/semanticdesktop/nuao#modificationCount)<br/>Exact mappings: [legacy_nuao:modificationCount](http://www.semanticdesktop.org/ontologies/2010/01/25/nuao#modificationCount) | <sub>0..1</sub><br/>integer |  |
| <a id="slot-start"></a>**start**<br/>The time of the start of the event<br/>URI: [nuao:start](https://w3id.org/semanticdesktop/nuao#start)<br/>Exact mappings: [legacy_nuao:start](http://www.semanticdesktop.org/ontologies/2010/01/25/nuao#start) | <sub>0..1</sub><br/>datetime | [DesktopEvent](#desktopevent), [Event](#event), [FocusEvent](#focusevent), [ModificationEvent](#modificationevent), [UsageEvent](#usageevent) |
| <a id="slot-targettedresource"></a>**targettedResource**<br/>Relates an event to the resource that was targetted in the event.<br/>URI: [nuao:targettedResource](https://w3id.org/semanticdesktop/nuao#targettedResource)<br/>Exact mappings: [legacy_nuao:targettedResource](http://www.semanticdesktop.org/ontologies/2010/01/25/nuao#targettedResource) | <sub>1..\*</sub><br/>[Resource](#resource) | [DesktopEvent](#desktopevent), [Event](#event), [FocusEvent](#focusevent), [ModificationEvent](#modificationevent), [UsageEvent](#usageevent) |
| <a id="slot-totaleventduration"></a>**totalEventDuration**<br/>The total duration of all events<br/>URI: [nuao:totalEventDuration](https://w3id.org/semanticdesktop/nuao#totalEventDuration)<br/>Exact mappings: [legacy_nuao:totalEventDuration](http://www.semanticdesktop.org/ontologies/2010/01/25/nuao#totalEventDuration) | <sub>0..1</sub><br/>xsdDuration |  |
| <a id="slot-totalfocusduration"></a>**totalFocusDuration**<br/>The total amount of time a resource was in focus during a UsageEvent. This property should be used to 'compress' several FocusEvent instances into the essential information.<br/>URI: [nuao:totalFocusDuration](https://w3id.org/semanticdesktop/nuao#totalFocusDuration)<br/>Exact mappings: [legacy_nuao:totalFocusDuration](http://www.semanticdesktop.org/ontologies/2010/01/25/nuao#totalFocusDuration) | <sub>0..1</sub><br/>xsdDuration |  |
| <a id="slot-totalmodificationduration"></a>**totalModificationDuration**<br/>The total duration of all modifications<br/>URI: [nuao:totalModificationDuration](https://w3id.org/semanticdesktop/nuao#totalModificationDuration)<br/>Exact mappings: [legacy_nuao:totalModificationDuration](http://www.semanticdesktop.org/ontologies/2010/01/25/nuao#totalModificationDuration) | <sub>0..1</sub><br/>xsdDuration |  |
| <a id="slot-totalusageduration"></a>**totalUsageDuration**<br/>The total duration of all usages<br/>URI: [nuao:totalUsageDuration](https://w3id.org/semanticdesktop/nuao#totalUsageDuration)<br/>Exact mappings: [legacy_nuao:totalUsageDuration](http://www.semanticdesktop.org/ontologies/2010/01/25/nuao#totalUsageDuration) | <sub>0..1</sub><br/>xsdDuration |  |
| <a id="slot-usagecount"></a>**usageCount**<br/>The total number of usages<br/>URI: [nuao:usageCount](https://w3id.org/semanticdesktop/nuao#usageCount)<br/>Exact mappings: [legacy_nuao:usageCount](http://www.semanticdesktop.org/ontologies/2010/01/25/nuao#usageCount) | <sub>0..1</sub><br/>integer |  |

