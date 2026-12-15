
# NAO


**metamodel version:** 1.12.0

**version:** 0.1.0


The NAO vocabulary, adapted from its upstream source.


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
| [NAO vocabulary](#nao-vocabulary) | `https://w3id.org/semanticdesktop/nao` | 5 | 0 |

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

 * [Agent](#agent) - An agent is the artificial counterpart to nao:Party. It can be a software component or some service.
 * [Party](#party) - Represents a single or a group of individuals
 * [Symbol](#symbol) - Represents a symbol, a visual representation of a resource. Typically a local or remote file would be double-typed to be used as a symbol. An alternative is nao:FreeDesktopIcon.
 * [Tag](#tag) - Represents a generic tag

#### Referenced by:

 *  **[Tag](#tag)** : isTagFor  <sub>0..\*</sub> 




## NAO vocabulary

Schema `https://w3id.org/semanticdesktop/nao`

The NAO vocabulary, adapted from its upstream source.

| Name | Kind | Description |
| --- | --- | --- |
| [Agent](#agent) | Class | An agent is the artificial counterpart to nao:Party. It can be a software component or some service. |
| [FreeDesktopIcon](#freedesktopicon) | Class | Represents a desktop icon as defined in the FreeDesktop Icon Naming Standard (http://standards.freedesktop.org/icon-naming-spec/icon-naming-spec-latest.html). |
| [Party](#party) | Class | Represents a single or a group of individuals |
| [Symbol](#symbol) | Class | Represents a symbol, a visual representation of a resource. Typically a local or remote file would be double-typed to be used as a symbol. An alternative is nao:FreeDesktopIcon. |
| [Tag](#tag) | Class | Represents a generic tag |
![section_nao_vocabulary_erd](images/section_nao_vocabulary_erd.svg#only-light)![section_nao_vocabulary_erd_dark](images/section_nao_vocabulary_erd_dark.svg#only-dark)

### Agent

An agent is the artificial counterpart to nao:Party. It can be a software component or some service.

URI: [nao:Agent](https://w3id.org/semanticdesktop/nao#Agent)

Exact mappings: [legacy_nao:Agent](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#Agent)


#### Local class diagram

![class_agent_local](images/class_agent_local.svg#only-light)![class_agent_local_dark](images/class_agent_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### FreeDesktopIcon

Represents a desktop icon as defined in the FreeDesktop Icon Naming Standard (http://standards.freedesktop.org/icon-naming-spec/icon-naming-spec-latest.html).

URI: [nao:FreeDesktopIcon](https://w3id.org/semanticdesktop/nao#FreeDesktopIcon)

Exact mappings: [legacy_nao:FreeDesktopIcon](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#FreeDesktopIcon)


#### Local class diagram

![class_freedesktopicon_local](images/class_freedesktopicon_local.svg#only-light)![class_freedesktopicon_local_dark](images/class_freedesktopicon_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[iconName](#slot-iconname)** | <sub>1..\*</sub> | string | Defines a name for a FreeDesktop Icon as defined in the FreeDesktop Icon Naming Standard |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Symbol](#symbol) - Represents a symbol, a visual representation of a resource. Typically a local or remote file would be double-typed to be used as a symbol. An alternative is nao:FreeDesktopIcon. ([nao:Symbol](https://w3id.org/semanticdesktop/nao#Symbol))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### Party

Represents a single or a group of individuals

URI: [nao:Party](https://w3id.org/semanticdesktop/nao#Party)

Exact mappings: [legacy_nao:Party](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#Party)


#### Local class diagram

![class_party_local](images/class_party_local.svg#only-light)![class_party_local_dark](images/class_party_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### Symbol

Represents a symbol, a visual representation of a resource. Typically a local or remote file would be double-typed to be used as a symbol. An alternative is nao:FreeDesktopIcon.

URI: [nao:Symbol](https://w3id.org/semanticdesktop/nao#Symbol)

Exact mappings: [legacy_nao:Symbol](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#Symbol)


#### Local class diagram

![class_symbol_local](images/class_symbol_local.svg#only-light)![class_symbol_local_dark](images/class_symbol_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [FreeDesktopIcon](#freedesktopicon) - Represents a desktop icon as defined in the FreeDesktop Icon Naming Standard (http://standards.freedesktop.org/icon-naming-spec/icon-naming-spec-latest.html).




### Tag

Represents a generic tag

URI: [nao:Tag](https://w3id.org/semanticdesktop/nao#Tag)

Exact mappings: [legacy_nao:Tag](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#Tag)

![class_tag_erd](images/class_tag_erd.svg#only-light)![class_tag_erd_dark](images/class_tag_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[isTagFor](#slot-istagfor)** | <sub>0..\*</sub> | [Resource](#resource) | States which resources a tag is associated with |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




## Slots


### Semantic Desktop base

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="slot-id"></a>**id**<br/>Identifier of a resource.<br/>URI: [base:id](https://w3id.org/semanticdesktop/base#id) | <sub>1..1</sub><br/>uriorcurie | [Agent](#agent), [FreeDesktopIcon](#freedesktopicon), [Party](#party), [Resource](#resource), [Symbol](#symbol), [Tag](#tag) |

### NAO vocabulary

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="slot-description"></a>**description**<br/>A non-technical textual annotation for a resource<br/>URI: [nao:description](https://w3id.org/semanticdesktop/nao#description)<br/>Exact mappings: [legacy_nao:description](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#description)<br/>Broad mappings: [http://www.w3.org/2000/01/rdf-schema#comment](http://www.w3.org/2000/01/rdf-schema#comment) | <sub>0..\*</sub><br/>string |  |
| <a id="slot-altlabel"></a>**altLabel**<br/>An alternative label alongside the preferred label for a resource<br/>URI: [nao:altLabel](https://w3id.org/semanticdesktop/nao#altLabel)<br/>Exact mappings: [legacy_nao:altLabel](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#altLabel)<br/>Broad mappings: [http://www.w3.org/2000/01/rdf-schema#label](http://www.w3.org/2000/01/rdf-schema#label) | <sub>0..\*</sub><br/>string |  |
| <a id="slot-altsymbol"></a>**altSymbol**<br/>An alternative symbol representation for a resource<br/>URI: [nao:altSymbol](https://w3id.org/semanticdesktop/nao#altSymbol)<br/>Exact mappings: [legacy_nao:altSymbol](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#altSymbol) | <sub>0..\*</sub><br/>[Symbol](#symbol) |  |
| <a id="slot-annotation"></a>**annotation**<br/>Generic annotation for a resource<br/>URI: [nao:annotation](https://w3id.org/semanticdesktop/nao#annotation)<br/>Exact mappings: [legacy_nao:annotation](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#annotation) | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="slot-contributor"></a>**contributor**<br/>Refers to a single or a group of individuals that contributed to a resource<br/>URI: [nao:contributor](https://w3id.org/semanticdesktop/nao#contributor)<br/>Exact mappings: [legacy_nao:contributor](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#contributor)<br/>Broad mappings: [http://purl.org/dc/elements/1.1/contributor](http://purl.org/dc/elements/1.1/contributor) | <sub>0..\*</sub><br/>[Party](#party) |  |
| <a id="slot-created"></a>**created**<br/>States the creation, or first modification time for a resource<br/>URI: [nao:created](https://w3id.org/semanticdesktop/nao#created)<br/>Exact mappings: [legacy_nao:created](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#created) | <sub>0..1</sub><br/>datetime |  |
| <a id="slot-creator"></a>**creator**<br/>Refers to the single or group of individuals that created the resource<br/>URI: [nao:creator](https://w3id.org/semanticdesktop/nao#creator)<br/>Exact mappings: [legacy_nao:creator](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#creator)<br/>Broad mappings: [http://purl.org/dc/elements/1.1/creator](http://purl.org/dc/elements/1.1/creator) | <sub>0..1</sub><br/>[Party](#party) |  |
| <a id="slot-deprecated"></a>**deprecated**<br/>If this property is assigned, the subject class, property, or resource, is deprecated and should not be used in production systems any longer. It may be removed without further notice.<br/>URI: [nao:deprecated](https://w3id.org/semanticdesktop/nao#deprecated)<br/>Exact mappings: [legacy_nao:deprecated](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#deprecated) | <sub>0..1</sub><br/>[Resource](#resource) |  |
| <a id="slot-engineeringtool"></a>**engineeringTool**<br/>Specifies the engineering tool used to generate the graph<br/>URI: [nao:engineeringTool](https://w3id.org/semanticdesktop/nao#engineeringTool)<br/>Exact mappings: [legacy_nao:engineeringTool](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#engineeringTool) | <sub>0..\*</sub><br/>string |  |
| <a id="slot-hasdefaultnamespace"></a>**hasDefaultNamespace**<br/>Defines the default static namespace for a graph<br/>URI: [nao:hasDefaultNamespace](https://w3id.org/semanticdesktop/nao#hasDefaultNamespace)<br/>Exact mappings: [legacy_nao:hasDefaultNamespace](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#hasDefaultNamespace) | <sub>0..1</sub><br/>string |  |
| <a id="slot-hasdefaultnamespaceabbreviation"></a>**hasDefaultNamespaceAbbreviation**<br/>Defines the default static namespace abbreviation for a graph<br/>URI: [nao:hasDefaultNamespaceAbbreviation](https://w3id.org/semanticdesktop/nao#hasDefaultNamespaceAbbreviation)<br/>Exact mappings: [legacy_nao:hasDefaultNamespaceAbbreviation](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#hasDefaultNamespaceAbbreviation) | <sub>0..1</sub><br/>string |  |
| <a id="slot-hassubresource"></a>**hasSubResource**<br/>Defines a relationship between a resource and one or more sub resources. Descriptions of sub-resources are only interpretable when the super-resource exists. Deleting a super-resource should then also delete all sub-resources, and transferring a super-resource (for example, sending it to another user) must also include the sub-resource.<br/>URI: [nao:hasSubResource](https://w3id.org/semanticdesktop/nao#hasSubResource)<br/>Exact mappings: [legacy_nao:hasSubResource](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#hasSubResource) | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="slot-hassuperresource"></a>**hasSuperResource**<br/>Defines a relationship between a resource and one or more super resources<br/>URI: [nao:hasSuperResource](https://w3id.org/semanticdesktop/nao#hasSuperResource)<br/>Exact mappings: [legacy_nao:hasSuperResource](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#hasSuperResource) | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="slot-hassymbol"></a>**hasSymbol**<br/>Annotation for a resource in the form of a visual representation. Typically the symbol is a double-typed image file or a nao:FreeDesktopIcon.<br/>URI: [nao:hasSymbol](https://w3id.org/semanticdesktop/nao#hasSymbol)<br/>Exact mappings: [legacy_nao:hasSymbol](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#hasSymbol) | <sub>0..\*</sub><br/>[Symbol](#symbol) |  |
| <a id="slot-hastag"></a>**hasTag**<br/>Defines an existing tag for a resource<br/>URI: [nao:hasTag](https://w3id.org/semanticdesktop/nao#hasTag)<br/>Exact mappings: [legacy_nao:hasTag](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#hasTag) | <sub>0..\*</sub><br/>[Tag](#tag) |  |
| <a id="slot-hastopic"></a>**hasTopic**<br/>Defines a relationship between two resources, where the object is a topic of the subject<br/>URI: [nao:hasTopic](https://w3id.org/semanticdesktop/nao#hasTopic)<br/>Exact mappings: [legacy_nao:hasTopic](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#hasTopic) | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="slot-iconname"></a>**iconName**<br/>Defines a name for a FreeDesktop Icon as defined in the FreeDesktop Icon Naming Standard<br/>URI: [nao:iconName](https://w3id.org/semanticdesktop/nao#iconName)<br/>Exact mappings: [legacy_nao:iconName](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#iconName) | <sub>1..\*</sub><br/>string | [FreeDesktopIcon](#freedesktopicon) |
| <a id="slot-identifier"></a>**identifier**<br/>Defines a generic identifier for a resource<br/>URI: [nao:identifier](https://w3id.org/semanticdesktop/nao#identifier)<br/>Exact mappings: [legacy_nao:identifier](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#identifier) | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="slot-isdatagraphfor"></a>**isDataGraphFor**<br/>Links a named graph to the resource for which it contains metadata. Its typical usage would be to link the graph containing extracted file metadata to the file resource. This allows for easy maintenance later on.<br/>URI: [nao:isDataGraphFor](https://w3id.org/semanticdesktop/nao#isDataGraphFor)<br/>Exact mappings: [legacy_nao:isDataGraphFor](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#isDataGraphFor) | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="slot-isrelated"></a>**isRelated**<br/>Defines an annotation for a resource in the form of a relationship between the subject resource and another resource<br/>URI: [nao:isRelated](https://w3id.org/semanticdesktop/nao#isRelated)<br/>Exact mappings: [legacy_nao:isRelated](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#isRelated) | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="slot-istagfor"></a>**isTagFor**<br/>States which resources a tag is associated with<br/>URI: [nao:isTagFor](https://w3id.org/semanticdesktop/nao#isTagFor)<br/>Exact mappings: [legacy_nao:isTagFor](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#isTagFor) | <sub>0..\*</sub><br/>[Resource](#resource) | [Tag](#tag) |
| <a id="slot-istopicof"></a>**isTopicOf**<br/>Defines a relationship between two resources, where the subject is a topic of the object<br/>URI: [nao:isTopicOf](https://w3id.org/semanticdesktop/nao#isTopicOf)<br/>Exact mappings: [legacy_nao:isTopicOf](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#isTopicOf) | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="slot-lastmodified"></a>**lastModified**<br/>States the last modification time for a resource<br/>URI: [nao:lastModified](https://w3id.org/semanticdesktop/nao#lastModified)<br/>Exact mappings: [legacy_nao:lastModified](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#lastModified) | <sub>0..1</sub><br/>datetime |  |
| <a id="slot-maintainedby"></a>**maintainedBy**<br/>The agent that maintains this resource, ie. created it and knows what to do with it.<br/>URI: [nao:maintainedBy](https://w3id.org/semanticdesktop/nao#maintainedBy)<br/>Exact mappings: [legacy_nao:maintainedBy](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#maintainedBy) | <sub>0..\*</sub><br/>[Agent](#agent) |  |
| <a id="slot-modified"></a>**modified**<br/>States the modification time for a resource<br/>URI: [nao:modified](https://w3id.org/semanticdesktop/nao#modified)<br/>Exact mappings: [legacy_nao:modified](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#modified)<br/>Broad mappings: [http://purl.org/dc/terms/modified](http://purl.org/dc/terms/modified) | <sub>0..\*</sub><br/>datetime |  |
| <a id="slot-numericrating"></a>**numericRating**<br/>Annotation for a resource in the form of a numeric rating (float value), allowed values are between 1 and 10 whereas 0 is interpreted as not set<br/>URI: [nao:numericRating](https://w3id.org/semanticdesktop/nao#numericRating)<br/>Exact mappings: [legacy_nao:numericRating](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#numericRating) | <sub>0..1</sub><br/>integer |  |
| <a id="slot-personalidentifier"></a>**personalIdentifier**<br/>Defines a personal string identifier for a resource<br/>URI: [nao:personalIdentifier](https://w3id.org/semanticdesktop/nao#personalIdentifier)<br/>Exact mappings: [legacy_nao:personalIdentifier](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#personalIdentifier) | <sub>0..\*</sub><br/>string |  |
| <a id="slot-pluralpreflabel"></a>**pluralPrefLabel**<br/>The plural form of the preferred label for a resource<br/>URI: [nao:pluralPrefLabel](https://w3id.org/semanticdesktop/nao#pluralPrefLabel)<br/>Exact mappings: [legacy_nao:pluralPrefLabel](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#pluralPrefLabel)<br/>Broad mappings: [http://www.w3.org/2000/01/rdf-schema#label](http://www.w3.org/2000/01/rdf-schema#label) | <sub>0..1</sub><br/>string |  |
| <a id="slot-preflabel"></a>**prefLabel**<br/>A preferred label for a resource<br/>URI: [nao:prefLabel](https://w3id.org/semanticdesktop/nao#prefLabel)<br/>Exact mappings: [legacy_nao:prefLabel](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#prefLabel)<br/>Broad mappings: [http://www.w3.org/2000/01/rdf-schema#label](http://www.w3.org/2000/01/rdf-schema#label) | <sub>0..1</sub><br/>string |  |
| <a id="slot-prefsymbol"></a>**prefSymbol**<br/>A unique preferred symbol representation for a resource<br/>URI: [nao:prefSymbol](https://w3id.org/semanticdesktop/nao#prefSymbol)<br/>Exact mappings: [legacy_nao:prefSymbol](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#prefSymbol) | <sub>0..1</sub><br/>[Symbol](#symbol) |  |
| <a id="slot-rating"></a>**rating**<br/>Annotation for a resource in the form of an unrestricted rating<br/>URI: [nao:rating](https://w3id.org/semanticdesktop/nao#rating)<br/>Exact mappings: [legacy_nao:rating](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#rating) | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="slot-score"></a>**score**<br/>An authoritative score for an item valued between 0 and 1<br/>URI: [nao:score](https://w3id.org/semanticdesktop/nao#score)<br/>Exact mappings: [legacy_nao:score](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#score) | <sub>0..1</sub><br/>float |  |
| <a id="slot-scoreparameter"></a>**scoreParameter**<br/>A marker property to mark selected properties which are input to a mathematical algorithm to generate scores for resources. Properties are marked by being defined as subproperties of this property<br/>URI: [nao:scoreParameter](https://w3id.org/semanticdesktop/nao#scoreParameter)<br/>Exact mappings: [legacy_nao:scoreParameter](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#scoreParameter) | <sub>0..\*</sub><br/>float |  |
| <a id="slot-serializationlanguage"></a>**serializationLanguage**<br/>States the serialization language for a named graph that is represented within a document<br/>URI: [nao:serializationLanguage](https://w3id.org/semanticdesktop/nao#serializationLanguage)<br/>Exact mappings: [legacy_nao:serializationLanguage](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#serializationLanguage) | <sub>0..1</sub><br/>string |  |
| <a id="slot-status"></a>**status**<br/>Specifies the status of a graph, stable, unstable or testing<br/>URI: [nao:status](https://w3id.org/semanticdesktop/nao#status)<br/>Exact mappings: [legacy_nao:status](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#status) | <sub>0..1</sub><br/>string |  |
| <a id="slot-uservisible"></a>**userVisible**<br/>Mark a property, class, or even resource as user visible or not. Non-user-visible entities should never be presented to the user. By default everything is user-visible.<br/>URI: [nao:userVisible](https://w3id.org/semanticdesktop/nao#userVisible)<br/>Exact mappings: [legacy_nao:userVisible](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#userVisible) | <sub>0..1</sub><br/>boolean |  |
| <a id="slot-version"></a>**version**<br/>Specifies the version of a graph, in numeric format<br/>URI: [nao:version](https://w3id.org/semanticdesktop/nao#version)<br/>Exact mappings: [legacy_nao:version](http://www.semanticdesktop.org/ontologies/2007/08/15/nao#version) | <sub>0..1</sub><br/>float |  |

