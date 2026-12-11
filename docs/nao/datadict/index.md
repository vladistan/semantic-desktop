
# NAO


**metamodel version:** 1.12.0

**version:** 0.1.0


The NAO vocabulary, adapted from its upstream source.


## Class Diagram

![class_diagram](images/class_diagram.svg)

## ERD Diagram

![erd_diagram](images/erd_diagram.svg)

## Classes


### Agent

An agent is the artificial counterpart to nao:Party. It can be a software component or some service.


#### Local class diagram

![class_agent_local](images/class_agent_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:





### FreeDesktopIcon

Represents a desktop icon as defined in the FreeDesktop Icon Naming Standard (http://standards.freedesktop.org/icon-naming-spec/icon-naming-spec-latest.html).


#### Local class diagram

![class_freedesktopicon_local](images/class_freedesktopicon_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[iconName](#iconname)** | <sub>1..\*</sub> | string | Defines a name for a FreeDesktop Icon as defined in the FreeDesktop Icon Naming Standard |

#### Parents

 * [Symbol](#symbol) - Represents a symbol, a visual representation of a resource. Typically a local or remote file would be double-typed to be used as a symbol. An alternative is nao:FreeDesktopIcon.




### Party

Represents a single or a group of individuals


#### Local class diagram

![class_party_local](images/class_party_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:





### Resource

Anything that has an identifier; the root of every module.

![class_resource_erd](images/class_resource_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Children

 * [Agent](#agent) - An agent is the artificial counterpart to nao:Party. It can be a software component or some service.
 * [Party](#party) - Represents a single or a group of individuals
 * [Symbol](#symbol) - Represents a symbol, a visual representation of a resource. Typically a local or remote file would be double-typed to be used as a symbol. An alternative is nao:FreeDesktopIcon.
 * [Tag](#tag) - Represents a generic tag

#### Referenced by:

 *  **[Tag](#tag)** : isTagFor  <sub>0..\*</sub> 




### Symbol

Represents a symbol, a visual representation of a resource. Typically a local or remote file would be double-typed to be used as a symbol. An alternative is nao:FreeDesktopIcon.


#### Local class diagram

![class_symbol_local](images/class_symbol_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Children

 * [FreeDesktopIcon](#freedesktopicon) - Represents a desktop icon as defined in the FreeDesktop Icon Naming Standard (http://standards.freedesktop.org/icon-naming-spec/icon-naming-spec-latest.html).

#### Referenced by:





### Tag

Represents a generic tag

![class_tag_erd](images/class_tag_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[isTagFor](#istagfor)** | <sub>0..\*</sub> | [Resource](#resource) | States which resources a tag is associated with |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:





## Slots

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="id"></a>**id**<br/>Identifier of a resource. | <sub>1..1</sub><br/>uriorcurie | [Agent](#agent), [FreeDesktopIcon](#freedesktopicon), [Party](#party), [Resource](#resource), [Symbol](#symbol), [Tag](#tag) |
| <a id="description"></a>**description**<br/>A non-technical textual annotation for a resource | <sub>0..\*</sub><br/>string |  |
| <a id="altlabel"></a>**altLabel**<br/>An alternative label alongside the preferred label for a resource | <sub>0..\*</sub><br/>string |  |
| <a id="altsymbol"></a>**altSymbol**<br/>An alternative symbol representation for a resource | <sub>0..\*</sub><br/>[Symbol](#symbol) |  |
| <a id="annotation"></a>**annotation**<br/>Generic annotation for a resource | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="contributor"></a>**contributor**<br/>Refers to a single or a group of individuals that contributed to a resource | <sub>0..\*</sub><br/>[Party](#party) |  |
| <a id="created"></a>**created**<br/>States the creation, or first modification time for a resource | <sub>0..1</sub><br/>datetime |  |
| <a id="creator"></a>**creator**<br/>Refers to the single or group of individuals that created the resource | <sub>0..1</sub><br/>[Party](#party) |  |
| <a id="deprecated"></a>**deprecated**<br/>If this property is assigned, the subject class, property, or resource, is deprecated and should not be used in production systems any longer. It may be removed without further notice. | <sub>0..1</sub><br/>[Resource](#resource) |  |
| <a id="engineeringtool"></a>**engineeringTool**<br/>Specifies the engineering tool used to generate the graph | <sub>0..\*</sub><br/>string |  |
| <a id="hasdefaultnamespace"></a>**hasDefaultNamespace**<br/>Defines the default static namespace for a graph | <sub>0..1</sub><br/>string |  |
| <a id="hasdefaultnamespaceabbreviation"></a>**hasDefaultNamespaceAbbreviation**<br/>Defines the default static namespace abbreviation for a graph | <sub>0..1</sub><br/>string |  |
| <a id="hassubresource"></a>**hasSubResource**<br/>Defines a relationship between a resource and one or more sub resources. Descriptions of sub-resources are only interpretable when the super-resource exists. Deleting a super-resource should then also delete all sub-resources, and transferring a super-resource (for example, sending it to another user) must also include the sub-resource. | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="hassuperresource"></a>**hasSuperResource**<br/>Defines a relationship between a resource and one or more super resources | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="hassymbol"></a>**hasSymbol**<br/>Annotation for a resource in the form of a visual representation. Typically the symbol is a double-typed image file or a nao:FreeDesktopIcon. | <sub>0..\*</sub><br/>[Symbol](#symbol) |  |
| <a id="hastag"></a>**hasTag**<br/>Defines an existing tag for a resource | <sub>0..\*</sub><br/>[Tag](#tag) |  |
| <a id="hastopic"></a>**hasTopic**<br/>Defines a relationship between two resources, where the object is a topic of the subject | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="iconname"></a>**iconName**<br/>Defines a name for a FreeDesktop Icon as defined in the FreeDesktop Icon Naming Standard | <sub>1..\*</sub><br/>string | [FreeDesktopIcon](#freedesktopicon) |
| <a id="identifier"></a>**identifier**<br/>Defines a generic identifier for a resource | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="isdatagraphfor"></a>**isDataGraphFor**<br/>Links a named graph to the resource for which it contains metadata. Its typical usage would be to link the graph containing extracted file metadata to the file resource. This allows for easy maintenance later on. | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="isrelated"></a>**isRelated**<br/>Defines an annotation for a resource in the form of a relationship between the subject resource and another resource | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="istagfor"></a>**isTagFor**<br/>States which resources a tag is associated with | <sub>0..\*</sub><br/>[Resource](#resource) | [Tag](#tag) |
| <a id="istopicof"></a>**isTopicOf**<br/>Defines a relationship between two resources, where the subject is a topic of the object | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="lastmodified"></a>**lastModified**<br/>States the last modification time for a resource | <sub>0..1</sub><br/>datetime |  |
| <a id="maintainedby"></a>**maintainedBy**<br/>The agent that maintains this resource, ie. created it and knows what to do with it. | <sub>0..\*</sub><br/>[Agent](#agent) |  |
| <a id="modified"></a>**modified**<br/>States the modification time for a resource | <sub>0..\*</sub><br/>datetime |  |
| <a id="numericrating"></a>**numericRating**<br/>Annotation for a resource in the form of a numeric rating (float value), allowed values are between 1 and 10 whereas 0 is interpreted as not set | <sub>0..1</sub><br/>integer |  |
| <a id="personalidentifier"></a>**personalIdentifier**<br/>Defines a personal string identifier for a resource | <sub>0..\*</sub><br/>string |  |
| <a id="pluralpreflabel"></a>**pluralPrefLabel**<br/>The plural form of the preferred label for a resource | <sub>0..1</sub><br/>string |  |
| <a id="preflabel"></a>**prefLabel**<br/>A preferred label for a resource | <sub>0..1</sub><br/>string |  |
| <a id="prefsymbol"></a>**prefSymbol**<br/>A unique preferred symbol representation for a resource | <sub>0..1</sub><br/>[Symbol](#symbol) |  |
| <a id="rating"></a>**rating**<br/>Annotation for a resource in the form of an unrestricted rating | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="score"></a>**score**<br/>An authoritative score for an item valued between 0 and 1 | <sub>0..1</sub><br/>float |  |
| <a id="scoreparameter"></a>**scoreParameter**<br/>A marker property to mark selected properties which are input to a mathematical algorithm to generate scores for resources. Properties are marked by being defined as subproperties of this property | <sub>0..\*</sub><br/>float |  |
| <a id="serializationlanguage"></a>**serializationLanguage**<br/>States the serialization language for a named graph that is represented within a document | <sub>0..1</sub><br/>string |  |
| <a id="status"></a>**status**<br/>Specifies the status of a graph, stable, unstable or testing | <sub>0..1</sub><br/>string |  |
| <a id="uservisible"></a>**userVisible**<br/>Mark a property, class, or even resource as user visible or not. Non-user-visible entities should never be presented to the user. By default everything is user-visible. | <sub>0..1</sub><br/>boolean |  |
| <a id="version"></a>**version**<br/>Specifies the version of a graph, in numeric format | <sub>0..1</sub><br/>float |  |

