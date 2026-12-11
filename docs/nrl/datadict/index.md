
# NRL


**metamodel version:** 1.12.0

**version:** 0.1.0


The NRL vocabulary, adapted from its upstream source.


## Class Diagram

![class_diagram](images/class_diagram.svg)

## ERD Diagram

![erd_diagram](images/erd_diagram.svg)

## Classes


### AsymmetricProperty

A marker class to identify asymmetric properties


#### Local class diagram

![class_asymmetricproperty_local](images/class_asymmetricproperty_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.




### Configuration

Represents a named graph containing configuration data

![class_configuration_erd](images/class_configuration_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[equivalentGraph](#equivalentgraph)** | <sub>0..\*</sub> | [Graph](#graph) | Links two equivalent named graphs. A symmetric property |
| **[hasSemantics](#hassemantics)** | <sub>0..\*</sub> | [Semantics](#semantics) | Points to a representation of the declarative semantics for a graph role |
| **[imports](#imports)** | <sub>0..\*</sub> | [Data](#data) | Models a subsumption relationship between two graphs, stating that the object graph is imported and included in the subject graph |
| **[subGraphOf](#subgraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph |
| **[superGraphOf](#supergraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph |
| **[updatable](#updatable)** | <sub>0..1</sub> | boolean | A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0' |

#### Parents

 * [Data](#data) - An abstract class representing all named graph roles




### Data

An abstract class representing all named graph roles

![class_data_erd](images/class_data_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[equivalentGraph](#equivalentgraph)** | <sub>0..\*</sub> | [Graph](#graph) | Links two equivalent named graphs. A symmetric property |
| **[subGraphOf](#subgraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph |
| **[superGraphOf](#supergraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph |
| **[updatable](#updatable)** | <sub>0..1</sub> | boolean | A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0' |
| **[hasSemantics](#hassemantics)** | <sub>0..\*</sub> | [Semantics](#semantics) | Points to a representation of the declarative semantics for a graph role |
| **[imports](#imports)** | <sub>0..\*</sub> | [Data](#data) | Models a subsumption relationship between two graphs, stating that the object graph is imported and included in the subject graph |

#### Parents

 * [Graph](#graph) - Represents a named graph

#### Children

 * [Configuration](#configuration) - Represents a named graph containing configuration data
 * [GraphMetadata](#graphmetadata) - Represents a special named graph that contains metadata for another graph
 * [InstanceBase](#instancebase) - Represents a named graph containing instance data
 * [Schema](#schema) - Represents a named graph containing schematic data

#### Referenced by:

 *  **[Data](#data)** : imports  <sub>0..\*</sub> 




### DefiningProperty

A defining property's value is part of what defines a resource, changing it means
                          means chaning the identity of the resource. The set of values of all defining
                          properties of a resource make up its identify.
                          Whenever comparing resources or sharing them the value of this property should
                          be taken into account. By default all properties with a literal range are to be
                          treated as defining properties unless they are marked as nrl:NonDefiningProperty.


#### Local class diagram

![class_definingproperty_local](images/class_definingproperty_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.




### DiscardableInstanceBase

A named graph containing instance data that can be recreated by analyzing the original resources. Intended to be used by metadata extractors.

![class_discardableinstancebase_erd](images/class_discardableinstancebase_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[equivalentGraph](#equivalentgraph)** | <sub>0..\*</sub> | [Graph](#graph) | Links two equivalent named graphs. A symmetric property |
| **[hasSemantics](#hassemantics)** | <sub>0..\*</sub> | [Semantics](#semantics) | Points to a representation of the declarative semantics for a graph role |
| **[imports](#imports)** | <sub>0..\*</sub> | [Data](#data) | Models a subsumption relationship between two graphs, stating that the object graph is imported and included in the subject graph |
| **[subGraphOf](#subgraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph |
| **[superGraphOf](#supergraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph |
| **[updatable](#updatable)** | <sub>0..1</sub> | boolean | A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0' |

#### Parents

 * [InstanceBase](#instancebase) - Represents a named graph containing instance data




### DocumentGraph

A marker class to identify named graphs that exist within a physical document

![class_documentgraph_erd](images/class_documentgraph_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[equivalentGraph](#equivalentgraph)** | <sub>0..\*</sub> | [Graph](#graph) | Links two equivalent named graphs. A symmetric property |
| **[subGraphOf](#subgraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph |
| **[superGraphOf](#supergraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph |
| **[updatable](#updatable)** | <sub>0..1</sub> | boolean | A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0' |

#### Parents

 * [Graph](#graph) - Represents a named graph




### ExternalViewSpecification

Represents an external view specification, this usually being a program which automatically generates the required view for an input graph

![class_externalviewspecification_erd](images/class_externalviewspecification_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[realizes](#realizes)** | <sub>0..\*</sub> | [Semantics](#semantics) | Points to a representation of the declarative semantics that the view specification realizes |
| **[externalRealizer](#externalrealizer)** | <sub>0..\*</sub> | string | Points to the location of the realizer for the external view specification |

#### Parents

 * [ViewSpecification](#viewspecification) - Represents a specification of the means to achieve a transformation of an input graph into the required graph view




### FunctionalProperty

A marker class to identify functional properties


#### Local class diagram

![class_functionalproperty_local](images/class_functionalproperty_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.




### Graph

Represents a named graph

![class_graph_erd](images/class_graph_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[equivalentGraph](#equivalentgraph)** | <sub>0..\*</sub> | [Graph](#graph) | Links two equivalent named graphs. A symmetric property |
| **[subGraphOf](#subgraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph |
| **[superGraphOf](#supergraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph |
| **[updatable](#updatable)** | <sub>0..1</sub> | boolean | A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0' |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Children

 * [Data](#data) - An abstract class representing all named graph roles
 * [DocumentGraph](#documentgraph) - A marker class to identify named graphs that exist within a physical document
 * [GraphView](#graphview) - Identifies a graph which is itself a view of another named graph

#### Referenced by:

 *  **[GraphMetadata](#graphmetadata)** : coreGraphMetadataFor  <sub>0..\*</sub> 
 *  **[Graph](#graph)** : equivalentGraph  <sub>0..\*</sub> 
 *  **[GraphMetadata](#graphmetadata)** : graphMetadataFor  <sub>1..\*</sub> 
 *  **[Graph](#graph)** : subGraphOf  <sub>0..\*</sub> 
 *  **[Graph](#graph)** : superGraphOf  <sub>0..\*</sub> 
 *  **[GraphView](#graphview)** : viewOn  <sub>0..\*</sub> 




### GraphMetadata

Represents a special named graph that contains metadata for another graph

![class_graphmetadata_erd](images/class_graphmetadata_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[equivalentGraph](#equivalentgraph)** | <sub>0..\*</sub> | [Graph](#graph) | Links two equivalent named graphs. A symmetric property |
| **[hasSemantics](#hassemantics)** | <sub>0..\*</sub> | [Semantics](#semantics) | Points to a representation of the declarative semantics for a graph role |
| **[imports](#imports)** | <sub>0..\*</sub> | [Data](#data) | Models a subsumption relationship between two graphs, stating that the object graph is imported and included in the subject graph |
| **[subGraphOf](#subgraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph |
| **[superGraphOf](#supergraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph |
| **[updatable](#updatable)** | <sub>0..1</sub> | boolean | A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0' |
| **[coreGraphMetadataFor](#coregraphmetadatafor)** | <sub>1..\*</sub> | [Graph](#graph) | Links a metadata graph to the graph for which it specifies the core graph properties including the semantics and the graph namespace. A graph can have only one unique core metadata graph |
| **[graphMetadataFor](#graphmetadatafor)** | <sub>1..\*</sub> | [Graph](#graph) | Links a metadata graph to the graph that is being described. A unique value is compulsory |

#### Parents

 * [Data](#data) - An abstract class representing all named graph roles




### GraphView

Identifies a graph which is itself a view of another named graph

![class_graphview_erd](images/class_graphview_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[equivalentGraph](#equivalentgraph)** | <sub>0..\*</sub> | [Graph](#graph) | Links two equivalent named graphs. A symmetric property |
| **[subGraphOf](#subgraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph |
| **[superGraphOf](#supergraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph |
| **[updatable](#updatable)** | <sub>0..1</sub> | boolean | A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0' |
| **[hasSpecification](#hasspecification)** | <sub>0..\*</sub> | [ViewSpecification](#viewspecification) | Points to the representation of the view specification required to generate the graph view in question |
| **[viewOn](#viewon)** | <sub>0..\*</sub> | [Graph](#graph) | Points to a graph view over the subject named graph |

#### Parents

 * [Graph](#graph) - Represents a named graph




### InstanceBase

Represents a named graph containing instance data

![class_instancebase_erd](images/class_instancebase_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[equivalentGraph](#equivalentgraph)** | <sub>0..\*</sub> | [Graph](#graph) | Links two equivalent named graphs. A symmetric property |
| **[hasSemantics](#hassemantics)** | <sub>0..\*</sub> | [Semantics](#semantics) | Points to a representation of the declarative semantics for a graph role |
| **[imports](#imports)** | <sub>0..\*</sub> | [Data](#data) | Models a subsumption relationship between two graphs, stating that the object graph is imported and included in the subject graph |
| **[subGraphOf](#subgraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph |
| **[superGraphOf](#supergraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph |
| **[updatable](#updatable)** | <sub>0..1</sub> | boolean | A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0' |

#### Parents

 * [Data](#data) - An abstract class representing all named graph roles

#### Children

 * [DiscardableInstanceBase](#discardableinstancebase) - A named graph containing instance data that can be recreated by analyzing the original resources. Intended to be used by metadata extractors.
 * [KnowledgeBase](#knowledgebase) - Represents a named graph containing both schematic and instance data




### InverseFunctionalProperty

A marker class to identify inverse functional properties


#### Local class diagram

![class_inversefunctionalproperty_local](images/class_inversefunctionalproperty_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.




### KnowledgeBase

Represents a named graph containing both schematic and instance data

![class_knowledgebase_erd](images/class_knowledgebase_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[equivalentGraph](#equivalentgraph)** | <sub>0..\*</sub> | [Graph](#graph) | Links two equivalent named graphs. A symmetric property |
| **[hasSemantics](#hassemantics)** | <sub>0..\*</sub> | [Semantics](#semantics) | Points to a representation of the declarative semantics for a graph role |
| **[imports](#imports)** | <sub>0..\*</sub> | [Data](#data) | Models a subsumption relationship between two graphs, stating that the object graph is imported and included in the subject graph |
| **[subGraphOf](#subgraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph |
| **[superGraphOf](#supergraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph |
| **[updatable](#updatable)** | <sub>0..1</sub> | boolean | A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0' |

#### Parents

 * [InstanceBase](#instancebase) - Represents a named graph containing instance data

#### Uses

 *  mixin: [Ontology](#ontology) - Represents a named graph having the role of an Ontology




### NonDefiningProperty

A non-defining property's value is not part of what defines a resource, it rather
                          is part of the resource's state or expresses an opinion about the resource. Whenever
                          comparing resources or sharing them the value of this property should not be taken into
                          account. By default all properties with a resource range are to be treated as
                          non-defining properties unless they are marked as nrl:DefiningProperty.


#### Local class diagram

![class_nondefiningproperty_local](images/class_nondefiningproperty_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.




### Ontology

Represents a named graph having the role of an Ontology

![class_ontology_erd](images/class_ontology_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[equivalentGraph](#equivalentgraph)** | <sub>0..\*</sub> | [Graph](#graph) | Links two equivalent named graphs. A symmetric property |
| **[hasSemantics](#hassemantics)** | <sub>0..\*</sub> | [Semantics](#semantics) | Points to a representation of the declarative semantics for a graph role |
| **[imports](#imports)** | <sub>0..\*</sub> | [Data](#data) | Models a subsumption relationship between two graphs, stating that the object graph is imported and included in the subject graph |
| **[subGraphOf](#subgraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph |
| **[superGraphOf](#supergraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph |
| **[updatable](#updatable)** | <sub>0..1</sub> | boolean | A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0' |

#### Parents

 * [Schema](#schema) - Represents a named graph containing schematic data

#### Used as mixin by

 * [KnowledgeBase](#knowledgebase) - Represents a named graph containing both schematic and instance data




### ReflexiveProperty

A marker class to identify reflexive properties


#### Local class diagram

![class_reflexiveproperty_local](images/class_reflexiveproperty_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.




### Resource

Anything that has an identifier; the root of every module.

![class_resource_erd](images/class_resource_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Children

 * [AsymmetricProperty](#asymmetricproperty) - A marker class to identify asymmetric properties
 * [DefiningProperty](#definingproperty) - A defining property's value is part of what defines a resource, changing it means
 * [FunctionalProperty](#functionalproperty) - A marker class to identify functional properties
 * [Graph](#graph) - Represents a named graph
 * [InverseFunctionalProperty](#inversefunctionalproperty) - A marker class to identify inverse functional properties
 * [NonDefiningProperty](#nondefiningproperty) - A non-defining property's value is not part of what defines a resource, it rather
 * [ReflexiveProperty](#reflexiveproperty) - A marker class to identify reflexive properties
 * [Semantics](#semantics) - Represents some declarative semantics
 * [SymmetricProperty](#symmetricproperty) - A marker class to identify symmetric properties
 * [TransitiveProperty](#transitiveproperty) - A marker class to identify transitive properties
 * [ViewSpecification](#viewspecification) - Represents a specification of the means to achieve a transformation of an input graph into the required graph view

#### Referenced by:

 *  **[Semantics](#semantics)** : semanticsDefinedBy  <sub>0..\*</sub> 




### RuleViewSpecification

Represents a view specification that is composed of a set of rules which generate the required view from the input graph upon firing

![class_ruleviewspecification_erd](images/class_ruleviewspecification_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[realizes](#realizes)** | <sub>0..\*</sub> | [Semantics](#semantics) | Points to a representation of the declarative semantics that the view specification realizes |
| **[rule](#rule)** | <sub>0..\*</sub> | string | Specifies rules for a view specification that is driven by rules |
| **[ruleLanguage](#rulelanguage)** | <sub>0..\*</sub> | string | Specifies the rule language for a view specification that is driven by rules |

#### Parents

 * [ViewSpecification](#viewspecification) - Represents a specification of the means to achieve a transformation of an input graph into the required graph view




### Schema

Represents a named graph containing schematic data

![class_schema_erd](images/class_schema_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[equivalentGraph](#equivalentgraph)** | <sub>0..\*</sub> | [Graph](#graph) | Links two equivalent named graphs. A symmetric property |
| **[hasSemantics](#hassemantics)** | <sub>0..\*</sub> | [Semantics](#semantics) | Points to a representation of the declarative semantics for a graph role |
| **[imports](#imports)** | <sub>0..\*</sub> | [Data](#data) | Models a subsumption relationship between two graphs, stating that the object graph is imported and included in the subject graph |
| **[subGraphOf](#subgraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph |
| **[superGraphOf](#supergraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph |
| **[updatable](#updatable)** | <sub>0..1</sub> | boolean | A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0' |

#### Parents

 * [Data](#data) - An abstract class representing all named graph roles

#### Children

 * [Ontology](#ontology) - Represents a named graph having the role of an Ontology




### Semantics

Represents some declarative semantics

![class_semantics_erd](images/class_semantics_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[semanticsDefinedBy](#semanticsdefinedby)** | <sub>0..\*</sub> | [Resource](#resource) | Points to the human readable specifications for a representation of some declarative semantics |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[Data](#data)** : hasSemantics  <sub>0..\*</sub> 
 *  **[ViewSpecification](#viewspecification)** : realizes  <sub>0..\*</sub> 




### SymmetricProperty

A marker class to identify symmetric properties


#### Local class diagram

![class_symmetricproperty_local](images/class_symmetricproperty_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.




### TransitiveProperty

A marker class to identify transitive properties


#### Local class diagram

![class_transitiveproperty_local](images/class_transitiveproperty_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.




### ViewSpecification

Represents a specification of the means to achieve a transformation of an input graph into the required graph view

![class_viewspecification_erd](images/class_viewspecification_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[realizes](#realizes)** | <sub>0..\*</sub> | [Semantics](#semantics) | Points to a representation of the declarative semantics that the view specification realizes |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Children

 * [ExternalViewSpecification](#externalviewspecification) - Represents an external view specification, this usually being a program which automatically generates the required view for an input graph
 * [RuleViewSpecification](#ruleviewspecification) - Represents a view specification that is composed of a set of rules which generate the required view from the input graph upon firing

#### Referenced by:

 *  **[GraphView](#graphview)** : hasSpecification  <sub>0..\*</sub> 




## Slots

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="id"></a>**id**<br/>Identifier of a resource. | <sub>1..1</sub><br/>uriorcurie | [AsymmetricProperty](#asymmetricproperty), [Configuration](#configuration), [Data](#data), [DefiningProperty](#definingproperty), [DiscardableInstanceBase](#discardableinstancebase), [DocumentGraph](#documentgraph), [ExternalViewSpecification](#externalviewspecification), [FunctionalProperty](#functionalproperty), [Graph](#graph), [GraphMetadata](#graphmetadata), [GraphView](#graphview), [InstanceBase](#instancebase), [InverseFunctionalProperty](#inversefunctionalproperty), [KnowledgeBase](#knowledgebase), [NonDefiningProperty](#nondefiningproperty), [Ontology](#ontology), [ReflexiveProperty](#reflexiveproperty), [Resource](#resource), [RuleViewSpecification](#ruleviewspecification), [Schema](#schema), [Semantics](#semantics), [SymmetricProperty](#symmetricproperty), [TransitiveProperty](#transitiveproperty), [ViewSpecification](#viewspecification) |
| <a id="cardinality"></a>**cardinality**<br/>Specifies the precise value cardinality for a specific property | <sub>0..\*</sub><br/>string |  |
| <a id="coregraphmetadatafor"></a>**coreGraphMetadataFor**<br/>Links a metadata graph to the graph for which it specifies the core graph properties including the semantics and the graph namespace. A graph can have only one unique core metadata graph | <sub>0..\*</sub><br/>[Graph](#graph) | [GraphMetadata](#graphmetadata) |
| <a id="equivalentgraph"></a>**equivalentGraph**<br/>Links two equivalent named graphs. A symmetric property | <sub>0..\*</sub><br/>[Graph](#graph) | [Configuration](#configuration), [Data](#data), [DiscardableInstanceBase](#discardableinstancebase), [DocumentGraph](#documentgraph), [Graph](#graph), [GraphMetadata](#graphmetadata), [GraphView](#graphview), [InstanceBase](#instancebase), [KnowledgeBase](#knowledgebase), [Ontology](#ontology), [Schema](#schema) |
| <a id="externalrealizer"></a>**externalRealizer**<br/>Points to the location of the realizer for the external view specification | <sub>0..\*</sub><br/>string | [ExternalViewSpecification](#externalviewspecification) |
| <a id="graphmetadatafor"></a>**graphMetadataFor**<br/>Links a metadata graph to the graph that is being described. A unique value is compulsory | <sub>1..\*</sub><br/>[Graph](#graph) | [GraphMetadata](#graphmetadata) |
| <a id="hassemantics"></a>**hasSemantics**<br/>Points to a representation of the declarative semantics for a graph role | <sub>0..\*</sub><br/>[Semantics](#semantics) | [Configuration](#configuration), [Data](#data), [DiscardableInstanceBase](#discardableinstancebase), [GraphMetadata](#graphmetadata), [InstanceBase](#instancebase), [KnowledgeBase](#knowledgebase), [Ontology](#ontology), [Schema](#schema) |
| <a id="hasspecification"></a>**hasSpecification**<br/>Points to the representation of the view specification required to generate the graph view in question | <sub>0..\*</sub><br/>[ViewSpecification](#viewspecification) | [GraphView](#graphview) |
| <a id="imports"></a>**imports**<br/>Models a subsumption relationship between two graphs, stating that the object graph is imported and included in the subject graph | <sub>0..\*</sub><br/>[Data](#data) | [Configuration](#configuration), [Data](#data), [DiscardableInstanceBase](#discardableinstancebase), [GraphMetadata](#graphmetadata), [InstanceBase](#instancebase), [KnowledgeBase](#knowledgebase), [Ontology](#ontology), [Schema](#schema) |
| <a id="inverseproperty"></a>**inverseProperty**<br/>Links two properties and specifies their inverse behaviour | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="maxcardinality"></a>**maxCardinality**<br/>Specifies a maximum value cardinality for a specific property | <sub>0..\*</sub><br/>string |  |
| <a id="mincardinality"></a>**minCardinality**<br/>Specifies a minimum value cardinality for a specific property | <sub>0..\*</sub><br/>string |  |
| <a id="realizes"></a>**realizes**<br/>Points to a representation of the declarative semantics that the view specification realizes | <sub>0..\*</sub><br/>[Semantics](#semantics) | [ExternalViewSpecification](#externalviewspecification), [RuleViewSpecification](#ruleviewspecification), [ViewSpecification](#viewspecification) |
| <a id="rule"></a>**rule**<br/>Specifies rules for a view specification that is driven by rules | <sub>0..\*</sub><br/>string | [RuleViewSpecification](#ruleviewspecification) |
| <a id="rulelanguage"></a>**ruleLanguage**<br/>Specifies the rule language for a view specification that is driven by rules | <sub>0..\*</sub><br/>string | [RuleViewSpecification](#ruleviewspecification) |
| <a id="semanticsdefinedby"></a>**semanticsDefinedBy**<br/>Points to the human readable specifications for a representation of some declarative semantics | <sub>0..\*</sub><br/>[Resource](#resource) | [Semantics](#semantics) |
| <a id="subgraphof"></a>**subGraphOf**<br/>Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph | <sub>0..\*</sub><br/>[Graph](#graph) | [Configuration](#configuration), [Data](#data), [DiscardableInstanceBase](#discardableinstancebase), [DocumentGraph](#documentgraph), [Graph](#graph), [GraphMetadata](#graphmetadata), [GraphView](#graphview), [InstanceBase](#instancebase), [KnowledgeBase](#knowledgebase), [Ontology](#ontology), [Schema](#schema) |
| <a id="supergraphof"></a>**superGraphOf**<br/>Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph | <sub>0..\*</sub><br/>[Graph](#graph) | [Configuration](#configuration), [Data](#data), [DiscardableInstanceBase](#discardableinstancebase), [DocumentGraph](#documentgraph), [Graph](#graph), [GraphMetadata](#graphmetadata), [GraphView](#graphview), [InstanceBase](#instancebase), [KnowledgeBase](#knowledgebase), [Ontology](#ontology), [Schema](#schema) |
| <a id="updatable"></a>**updatable**<br/>A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0' | <sub>0..1</sub><br/>boolean | [Configuration](#configuration), [Data](#data), [DiscardableInstanceBase](#discardableinstancebase), [DocumentGraph](#documentgraph), [Graph](#graph), [GraphMetadata](#graphmetadata), [GraphView](#graphview), [InstanceBase](#instancebase), [KnowledgeBase](#knowledgebase), [Ontology](#ontology), [Schema](#schema) |
| <a id="viewon"></a>**viewOn**<br/>Points to a graph view over the subject named graph | <sub>0..\*</sub><br/>[Graph](#graph) | [GraphView](#graphview) |

## Enums


### GraphEnum

Individuals of the class Graph.

| Text | Meaning: | Description |
| --- | --- | --- |
| DefaultGraph | nrl:DefaultGraph | Represents the default graph, the graph which contains any triple that does not belong to any other named graph |

