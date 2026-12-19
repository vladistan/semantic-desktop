
# NRL


**metamodel version:** 1.12.0

**version:** 0.2.1


The NRL vocabulary, adapted from its upstream source.


## Diagram Legend


An ERD line runs from the class that owns a slot to the class that is the range of the slot. The label is the slot name. The owner end is always exactly one. The shape at the range end shows the cardinality of the slot.

| Cardinality | Shape at the range end | Meaning | Slot |
| --- | --- | --- | --- |
| 1..1 | ![two bars](images/erd_legend_exactly_one.svg#only-light)![two bars](images/erd_legend_exactly_one_dark.svg#only-dark) | Exactly one | Required |
| 0..1 | ![circle and bar](images/erd_legend_zero_or_one.svg#only-light)![circle and bar](images/erd_legend_zero_or_one_dark.svg#only-dark) | Zero or one | Optional |
| 1..\* | ![crow's foot and bar](images/erd_legend_one_or_more.svg#only-light)![crow's foot and bar](images/erd_legend_one_or_more_dark.svg#only-dark) | One or more | Required, multivalued |
| 0..\* | ![crow's foot and circle](images/erd_legend_zero_or_more.svg#only-light)![crow's foot and circle](images/erd_legend_zero_or_more_dark.svg#only-dark) | Zero or more | Optional, multivalued |


A many-to-many link appears as two one-to-many lines that meet at an association class. In the class diagram, a solid line with a hollow triangle joins a parent class to a class that inherits from it (`is_a`). A dashed arrow joins a class to a mixin that it uses. In the diagram of a class section, the class itself is highlighted.

![class_diagram_legend](images/class_diagram_legend.svg#only-light)![class_diagram_legend_dark](images/class_diagram_legend_dark.svg#only-dark)

## Class Diagram

![class_diagram](images/class_diagram.svg#only-light)![class_diagram_dark](images/class_diagram_dark.svg#only-dark)

## ERD Diagram

![erd_diagram](images/erd_diagram.svg#only-light)![erd_diagram_dark](images/erd_diagram_dark.svg#only-dark)

## Sources

| Section | Schema | Classes | Enums |
| --- | --- | --- | --- |
| [Semantic Desktop base](#semantic-desktop-base) | `https://w3id.org/semanticdesktop/base` | 1 | 0 |
| [NRL vocabulary](#nrl-vocabulary) | `https://w3id.org/semanticdesktop/nrl` | 23 | 1 |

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

 * [AsymmetricProperty](#asymmetricproperty) - A marker class to identify asymmetric properties. It names an RDF property characteristic and does not constrain slots in this model.
 * [DefiningProperty](#definingproperty) - A defining property's value is part of what defines a resource, changing it means
 * [FunctionalProperty](#functionalproperty) - A marker class to identify functional properties. It names an RDF property characteristic and does not constrain slots in this model.
 * [Graph](#graph) - Represents a named graph
 * [InverseFunctionalProperty](#inversefunctionalproperty) - A marker class to identify inverse functional properties. It names an RDF property characteristic and does not constrain slots in this model.
 * [NonDefiningProperty](#nondefiningproperty) - A non-defining property's value is not part of what defines a resource, it rather
 * [ReflexiveProperty](#reflexiveproperty) - A marker class to identify reflexive properties. It names an RDF property characteristic and does not constrain slots in this model.
 * [Semantics](#semantics) - Represents some declarative semantics
 * [SymmetricProperty](#symmetricproperty) - A marker class to identify symmetric properties. It names an RDF property characteristic and does not constrain slots in this model.
 * [TransitiveProperty](#transitiveproperty) - A marker class to identify transitive properties. It names an RDF property characteristic and does not constrain slots in this model.
 * [ViewSpecification](#viewspecification) - Represents a specification of the means to achieve a transformation of an input graph into the required graph view

#### Referenced by:

 *  **[Semantics](#semantics)** : semanticsDefinedBy  <sub>0..\*</sub> 




## NRL vocabulary

Schema `https://w3id.org/semanticdesktop/nrl`

The NRL vocabulary, adapted from its upstream source.

| Name | Kind | Description |
| --- | --- | --- |
| [AsymmetricProperty](#asymmetricproperty) | Class | A marker class to identify asymmetric properties. It names an RDF property characteristic and does not constrain slots in this model. |
| [Configuration](#configuration) | Class | Represents a named graph containing configuration data |
| [Data](#data) | Class | An abstract class representing all named graph roles |
| [DefiningProperty](#definingproperty) | Class | A defining property's value is part of what defines a resource, changing it means means chaning the identity of the resource. The set of values of all defining properties of a resource make up its identify. Whenever comparing resources or sharing them the value of this property should be taken into account. By default all properties with a literal range are to be treated as defining properties unless they are marked as nrl:NonDefiningProperty. It names an RDF property characteristic and does not constrain slots in this model. |
| [DiscardableInstanceBase](#discardableinstancebase) | Class | A named graph containing instance data that can be recreated by analyzing the original resources. Intended to be used by metadata extractors. |
| [DocumentGraph](#documentgraph) | Class | A marker class to identify named graphs that exist within a physical document |
| [ExternalViewSpecification](#externalviewspecification) | Class | Represents an external view specification, this usually being a program which automatically generates the required view for an input graph |
| [FunctionalProperty](#functionalproperty) | Class | A marker class to identify functional properties. It names an RDF property characteristic and does not constrain slots in this model. |
| [Graph](#graph) | Class | Represents a named graph |
| [GraphMetadata](#graphmetadata) | Class | Represents a special named graph that contains metadata for another graph |
| [GraphView](#graphview) | Class | Identifies a graph which is itself a view of another named graph |
| [InstanceBase](#instancebase) | Class | Represents a named graph containing instance data |
| [InverseFunctionalProperty](#inversefunctionalproperty) | Class | A marker class to identify inverse functional properties. It names an RDF property characteristic and does not constrain slots in this model. |
| [KnowledgeBase](#knowledgebase) | Class | Represents a named graph containing both schematic and instance data |
| [NonDefiningProperty](#nondefiningproperty) | Class | A non-defining property's value is not part of what defines a resource, it rather is part of the resource's state or expresses an opinion about the resource. Whenever comparing resources or sharing them the value of this property should not be taken into account. By default all properties with a resource range are to be treated as non-defining properties unless they are marked as nrl:DefiningProperty. It names an RDF property characteristic and does not constrain slots in this model. |
| [Ontology](#ontology) | Class | Represents a named graph having the role of an Ontology |
| [ReflexiveProperty](#reflexiveproperty) | Class | A marker class to identify reflexive properties. It names an RDF property characteristic and does not constrain slots in this model. |
| [RuleViewSpecification](#ruleviewspecification) | Class | Represents a view specification that is composed of a set of rules which generate the required view from the input graph upon firing |
| [Schema](#schema) | Class | Represents a named graph containing schematic data |
| [Semantics](#semantics) | Class | Represents some declarative semantics |
| [SymmetricProperty](#symmetricproperty) | Class | A marker class to identify symmetric properties. It names an RDF property characteristic and does not constrain slots in this model. |
| [TransitiveProperty](#transitiveproperty) | Class | A marker class to identify transitive properties. It names an RDF property characteristic and does not constrain slots in this model. |
| [ViewSpecification](#viewspecification) | Class | Represents a specification of the means to achieve a transformation of an input graph into the required graph view |
| [GraphEnum](#graphenum) | Enum | Individuals of the class Graph. |
![section_nrl_vocabulary_erd](images/section_nrl_vocabulary_erd.svg#only-light)![section_nrl_vocabulary_erd_dark](images/section_nrl_vocabulary_erd_dark.svg#only-dark)

### AsymmetricProperty

A marker class to identify asymmetric properties. It names an RDF property characteristic and does not constrain slots in this model.

URI: [nrl:AsymmetricProperty](https://w3id.org/semanticdesktop/nrl#AsymmetricProperty)

Exact mappings: [legacy_nrl:AsymmetricProperty](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#AsymmetricProperty)


#### Local class diagram

![class_asymmetricproperty_local](images/class_asymmetricproperty_local.svg#only-light)![class_asymmetricproperty_local_dark](images/class_asymmetricproperty_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### Configuration

Represents a named graph containing configuration data

URI: [nrl:Configuration](https://w3id.org/semanticdesktop/nrl#Configuration)

Exact mappings: [legacy_nrl:Configuration](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#Configuration)

![class_configuration_erd](images/class_configuration_erd.svg#only-light)![class_configuration_erd_dark](images/class_configuration_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Data](#data)** |  |  |  |
| **[hasSemantics](#slot-hassemantics)** | <sub>0..\*</sub> | [Semantics](#semantics) | Points to a representation of the declarative semantics for a graph role |
| **[imports](#slot-imports)** | <sub>0..\*</sub> | [Data](#data) | Models a subsumption relationship between two graphs, stating that the object graph is imported and included in the subject graph |
| **Inherited from:&nbsp;[Graph](#graph)** |  |  |  |
| **[equivalentGraph](#slot-equivalentgraph)** | <sub>0..\*</sub> | [Graph](#graph) | Links two equivalent named graphs. A symmetric property |
| **[subGraphOf](#slot-subgraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph |
| **[superGraphOf](#slot-supergraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph |
| **[updatable](#slot-updatable)** | <sub>0..1</sub> | boolean | A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0' |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Data](#data) - An abstract class representing all named graph roles ([nrl:Data](https://w3id.org/semanticdesktop/nrl#Data))
     * [Graph](#graph) - Represents a named graph ([nrl:Graph](https://w3id.org/semanticdesktop/nrl#Graph))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### Data

An abstract class representing all named graph roles

URI: [nrl:Data](https://w3id.org/semanticdesktop/nrl#Data)

Exact mappings: [legacy_nrl:Data](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#Data)

![class_data_erd](images/class_data_erd.svg#only-light)![class_data_erd_dark](images/class_data_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[hasSemantics](#slot-hassemantics)** | <sub>0..\*</sub> | [Semantics](#semantics) | Points to a representation of the declarative semantics for a graph role |
| **[imports](#slot-imports)** | <sub>0..\*</sub> | [Data](#data) | Models a subsumption relationship between two graphs, stating that the object graph is imported and included in the subject graph |
| **Inherited from:&nbsp;[Graph](#graph)** |  |  |  |
| **[equivalentGraph](#slot-equivalentgraph)** | <sub>0..\*</sub> | [Graph](#graph) | Links two equivalent named graphs. A symmetric property |
| **[subGraphOf](#slot-subgraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph |
| **[superGraphOf](#slot-supergraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph |
| **[updatable](#slot-updatable)** | <sub>0..1</sub> | boolean | A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0' |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Graph](#graph) - Represents a named graph ([nrl:Graph](https://w3id.org/semanticdesktop/nrl#Graph))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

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

It names an RDF property characteristic and does not constrain slots in this model.

URI: [nrl:DefiningProperty](https://w3id.org/semanticdesktop/nrl#DefiningProperty)

Exact mappings: [legacy_nrl:DefiningProperty](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty)

Broad mappings: [http://www.w3.org/1999/02/22-rdf-syntax-ns#Property](http://www.w3.org/1999/02/22-rdf-syntax-ns#Property)


#### Local class diagram

![class_definingproperty_local](images/class_definingproperty_local.svg#only-light)![class_definingproperty_local_dark](images/class_definingproperty_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### DiscardableInstanceBase

A named graph containing instance data that can be recreated by analyzing the original resources. Intended to be used by metadata extractors.

URI: [nrl:DiscardableInstanceBase](https://w3id.org/semanticdesktop/nrl#DiscardableInstanceBase)

Exact mappings: [legacy_nrl:DiscardableInstanceBase](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DiscardableInstanceBase)

![class_discardableinstancebase_erd](images/class_discardableinstancebase_erd.svg#only-light)![class_discardableinstancebase_erd_dark](images/class_discardableinstancebase_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Data](#data)** |  |  |  |
| **[hasSemantics](#slot-hassemantics)** | <sub>0..\*</sub> | [Semantics](#semantics) | Points to a representation of the declarative semantics for a graph role |
| **[imports](#slot-imports)** | <sub>0..\*</sub> | [Data](#data) | Models a subsumption relationship between two graphs, stating that the object graph is imported and included in the subject graph |
| **Inherited from:&nbsp;[Graph](#graph)** |  |  |  |
| **[equivalentGraph](#slot-equivalentgraph)** | <sub>0..\*</sub> | [Graph](#graph) | Links two equivalent named graphs. A symmetric property |
| **[subGraphOf](#slot-subgraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph |
| **[superGraphOf](#slot-supergraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph |
| **[updatable](#slot-updatable)** | <sub>0..1</sub> | boolean | A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0' |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [InstanceBase](#instancebase) - Represents a named graph containing instance data ([nrl:InstanceBase](https://w3id.org/semanticdesktop/nrl#InstanceBase))
     * [Data](#data) - An abstract class representing all named graph roles ([nrl:Data](https://w3id.org/semanticdesktop/nrl#Data))
         * [Graph](#graph) - Represents a named graph ([nrl:Graph](https://w3id.org/semanticdesktop/nrl#Graph))
             * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### DocumentGraph

A marker class to identify named graphs that exist within a physical document

URI: [nrl:DocumentGraph](https://w3id.org/semanticdesktop/nrl#DocumentGraph)

Exact mappings: [legacy_nrl:DocumentGraph](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DocumentGraph)

![class_documentgraph_erd](images/class_documentgraph_erd.svg#only-light)![class_documentgraph_erd_dark](images/class_documentgraph_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Graph](#graph)** |  |  |  |
| **[equivalentGraph](#slot-equivalentgraph)** | <sub>0..\*</sub> | [Graph](#graph) | Links two equivalent named graphs. A symmetric property |
| **[subGraphOf](#slot-subgraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph |
| **[superGraphOf](#slot-supergraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph |
| **[updatable](#slot-updatable)** | <sub>0..1</sub> | boolean | A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0' |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Graph](#graph) - Represents a named graph ([nrl:Graph](https://w3id.org/semanticdesktop/nrl#Graph))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### ExternalViewSpecification

Represents an external view specification, this usually being a program which automatically generates the required view for an input graph

URI: [nrl:ExternalViewSpecification](https://w3id.org/semanticdesktop/nrl#ExternalViewSpecification)

Exact mappings: [legacy_nrl:ExternalViewSpecification](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#ExternalViewSpecification)

![class_externalviewspecification_erd](images/class_externalviewspecification_erd.svg#only-light)![class_externalviewspecification_erd_dark](images/class_externalviewspecification_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[externalRealizer](#slot-externalrealizer)** | <sub>0..\*</sub> | string | Points to the location of the realizer for the external view specification |
| **Inherited from:&nbsp;[ViewSpecification](#viewspecification)** |  |  |  |
| **[realizes](#slot-realizes)** | <sub>0..\*</sub> | [Semantics](#semantics) | Points to a representation of the declarative semantics that the view specification realizes |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [ViewSpecification](#viewspecification) - Represents a specification of the means to achieve a transformation of an input graph into the required graph view ([nrl:ViewSpecification](https://w3id.org/semanticdesktop/nrl#ViewSpecification))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### FunctionalProperty

A marker class to identify functional properties. It names an RDF property characteristic and does not constrain slots in this model.

URI: [nrl:FunctionalProperty](https://w3id.org/semanticdesktop/nrl#FunctionalProperty)

Exact mappings: [legacy_nrl:FunctionalProperty](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#FunctionalProperty)


#### Local class diagram

![class_functionalproperty_local](images/class_functionalproperty_local.svg#only-light)![class_functionalproperty_local_dark](images/class_functionalproperty_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### Graph

Represents a named graph

URI: [nrl:Graph](https://w3id.org/semanticdesktop/nrl#Graph)

Exact mappings: [legacy_nrl:Graph](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#Graph)

![class_graph_erd](images/class_graph_erd.svg#only-light)![class_graph_erd_dark](images/class_graph_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[equivalentGraph](#slot-equivalentgraph)** | <sub>0..\*</sub> | [Graph](#graph) | Links two equivalent named graphs. A symmetric property |
| **[subGraphOf](#slot-subgraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph |
| **[superGraphOf](#slot-supergraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph |
| **[updatable](#slot-updatable)** | <sub>0..1</sub> | boolean | A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0' |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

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

URI: [nrl:GraphMetadata](https://w3id.org/semanticdesktop/nrl#GraphMetadata)

Exact mappings: [legacy_nrl:GraphMetadata](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#GraphMetadata)

![class_graphmetadata_erd](images/class_graphmetadata_erd.svg#only-light)![class_graphmetadata_erd_dark](images/class_graphmetadata_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[coreGraphMetadataFor](#slot-coregraphmetadatafor)** | <sub>1..\*</sub> | [Graph](#graph) | Links a metadata graph to the graph for which it specifies the core graph properties including the semantics and the graph namespace. A graph can have only one unique core metadata graph |
| **[graphMetadataFor](#slot-graphmetadatafor)** | <sub>1..\*</sub> | [Graph](#graph) | Links a metadata graph to the graph that is being described. A unique value is compulsory |
| **Inherited from:&nbsp;[Data](#data)** |  |  |  |
| **[hasSemantics](#slot-hassemantics)** | <sub>0..\*</sub> | [Semantics](#semantics) | Points to a representation of the declarative semantics for a graph role |
| **[imports](#slot-imports)** | <sub>0..\*</sub> | [Data](#data) | Models a subsumption relationship between two graphs, stating that the object graph is imported and included in the subject graph |
| **Inherited from:&nbsp;[Graph](#graph)** |  |  |  |
| **[equivalentGraph](#slot-equivalentgraph)** | <sub>0..\*</sub> | [Graph](#graph) | Links two equivalent named graphs. A symmetric property |
| **[subGraphOf](#slot-subgraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph |
| **[superGraphOf](#slot-supergraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph |
| **[updatable](#slot-updatable)** | <sub>0..1</sub> | boolean | A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0' |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Data](#data) - An abstract class representing all named graph roles ([nrl:Data](https://w3id.org/semanticdesktop/nrl#Data))
     * [Graph](#graph) - Represents a named graph ([nrl:Graph](https://w3id.org/semanticdesktop/nrl#Graph))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### GraphView

Identifies a graph which is itself a view of another named graph

URI: [nrl:GraphView](https://w3id.org/semanticdesktop/nrl#GraphView)

Exact mappings: [legacy_nrl:GraphView](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#GraphView)

![class_graphview_erd](images/class_graphview_erd.svg#only-light)![class_graphview_erd_dark](images/class_graphview_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[hasSpecification](#slot-hasspecification)** | <sub>0..\*</sub> | [ViewSpecification](#viewspecification) | Points to the representation of the view specification required to generate the graph view in question |
| **[viewOn](#slot-viewon)** | <sub>0..\*</sub> | [Graph](#graph) | Points to a graph view over the subject named graph |
| **Inherited from:&nbsp;[Graph](#graph)** |  |  |  |
| **[equivalentGraph](#slot-equivalentgraph)** | <sub>0..\*</sub> | [Graph](#graph) | Links two equivalent named graphs. A symmetric property |
| **[subGraphOf](#slot-subgraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph |
| **[superGraphOf](#slot-supergraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph |
| **[updatable](#slot-updatable)** | <sub>0..1</sub> | boolean | A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0' |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Graph](#graph) - Represents a named graph ([nrl:Graph](https://w3id.org/semanticdesktop/nrl#Graph))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### InstanceBase

Represents a named graph containing instance data

URI: [nrl:InstanceBase](https://w3id.org/semanticdesktop/nrl#InstanceBase)

Exact mappings: [legacy_nrl:InstanceBase](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InstanceBase)

![class_instancebase_erd](images/class_instancebase_erd.svg#only-light)![class_instancebase_erd_dark](images/class_instancebase_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Data](#data)** |  |  |  |
| **[hasSemantics](#slot-hassemantics)** | <sub>0..\*</sub> | [Semantics](#semantics) | Points to a representation of the declarative semantics for a graph role |
| **[imports](#slot-imports)** | <sub>0..\*</sub> | [Data](#data) | Models a subsumption relationship between two graphs, stating that the object graph is imported and included in the subject graph |
| **Inherited from:&nbsp;[Graph](#graph)** |  |  |  |
| **[equivalentGraph](#slot-equivalentgraph)** | <sub>0..\*</sub> | [Graph](#graph) | Links two equivalent named graphs. A symmetric property |
| **[subGraphOf](#slot-subgraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph |
| **[superGraphOf](#slot-supergraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph |
| **[updatable](#slot-updatable)** | <sub>0..1</sub> | boolean | A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0' |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Data](#data) - An abstract class representing all named graph roles ([nrl:Data](https://w3id.org/semanticdesktop/nrl#Data))
     * [Graph](#graph) - Represents a named graph ([nrl:Graph](https://w3id.org/semanticdesktop/nrl#Graph))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [DiscardableInstanceBase](#discardableinstancebase) - A named graph containing instance data that can be recreated by analyzing the original resources. Intended to be used by metadata extractors.
 * [KnowledgeBase](#knowledgebase) - Represents a named graph containing both schematic and instance data




### InverseFunctionalProperty

A marker class to identify inverse functional properties. It names an RDF property characteristic and does not constrain slots in this model.

URI: [nrl:InverseFunctionalProperty](https://w3id.org/semanticdesktop/nrl#InverseFunctionalProperty)

Exact mappings: [legacy_nrl:InverseFunctionalProperty](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty)


#### Local class diagram

![class_inversefunctionalproperty_local](images/class_inversefunctionalproperty_local.svg#only-light)![class_inversefunctionalproperty_local_dark](images/class_inversefunctionalproperty_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### KnowledgeBase

Represents a named graph containing both schematic and instance data

URI: [nrl:KnowledgeBase](https://w3id.org/semanticdesktop/nrl#KnowledgeBase)

Exact mappings: [legacy_nrl:KnowledgeBase](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#KnowledgeBase)

![class_knowledgebase_erd](images/class_knowledgebase_erd.svg#only-light)![class_knowledgebase_erd_dark](images/class_knowledgebase_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Data](#data)** |  |  |  |
| **[hasSemantics](#slot-hassemantics)** | <sub>0..\*</sub> | [Semantics](#semantics) | Points to a representation of the declarative semantics for a graph role |
| **[imports](#slot-imports)** | <sub>0..\*</sub> | [Data](#data) | Models a subsumption relationship between two graphs, stating that the object graph is imported and included in the subject graph |
| **Inherited from:&nbsp;[Graph](#graph)** |  |  |  |
| **[equivalentGraph](#slot-equivalentgraph)** | <sub>0..\*</sub> | [Graph](#graph) | Links two equivalent named graphs. A symmetric property |
| **[subGraphOf](#slot-subgraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph |
| **[superGraphOf](#slot-supergraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph |
| **[updatable](#slot-updatable)** | <sub>0..1</sub> | boolean | A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0' |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [InstanceBase](#instancebase) - Represents a named graph containing instance data ([nrl:InstanceBase](https://w3id.org/semanticdesktop/nrl#InstanceBase))
     * [Data](#data) - An abstract class representing all named graph roles ([nrl:Data](https://w3id.org/semanticdesktop/nrl#Data))
         * [Graph](#graph) - Represents a named graph ([nrl:Graph](https://w3id.org/semanticdesktop/nrl#Graph))
             * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Uses

 *  mixin: [Ontology](#ontology) - Represents a named graph having the role of an Ontology




### NonDefiningProperty

A non-defining property's value is not part of what defines a resource, it rather
                          is part of the resource's state or expresses an opinion about the resource. Whenever
                          comparing resources or sharing them the value of this property should not be taken into
                          account. By default all properties with a resource range are to be treated as
                          non-defining properties unless they are marked as nrl:DefiningProperty.

It names an RDF property characteristic and does not constrain slots in this model.

URI: [nrl:NonDefiningProperty](https://w3id.org/semanticdesktop/nrl#NonDefiningProperty)

Exact mappings: [legacy_nrl:NonDefiningProperty](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#NonDefiningProperty)

Broad mappings: [http://www.w3.org/1999/02/22-rdf-syntax-ns#Property](http://www.w3.org/1999/02/22-rdf-syntax-ns#Property)


#### Local class diagram

![class_nondefiningproperty_local](images/class_nondefiningproperty_local.svg#only-light)![class_nondefiningproperty_local_dark](images/class_nondefiningproperty_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### Ontology

Represents a named graph having the role of an Ontology

URI: [nrl:Ontology](https://w3id.org/semanticdesktop/nrl#Ontology)

Exact mappings: [legacy_nrl:Ontology](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#Ontology)

![class_ontology_erd](images/class_ontology_erd.svg#only-light)![class_ontology_erd_dark](images/class_ontology_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Data](#data)** |  |  |  |
| **[hasSemantics](#slot-hassemantics)** | <sub>0..\*</sub> | [Semantics](#semantics) | Points to a representation of the declarative semantics for a graph role |
| **[imports](#slot-imports)** | <sub>0..\*</sub> | [Data](#data) | Models a subsumption relationship between two graphs, stating that the object graph is imported and included in the subject graph |
| **Inherited from:&nbsp;[Graph](#graph)** |  |  |  |
| **[equivalentGraph](#slot-equivalentgraph)** | <sub>0..\*</sub> | [Graph](#graph) | Links two equivalent named graphs. A symmetric property |
| **[subGraphOf](#slot-subgraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph |
| **[superGraphOf](#slot-supergraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph |
| **[updatable](#slot-updatable)** | <sub>0..1</sub> | boolean | A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0' |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Schema](#schema) - Represents a named graph containing schematic data ([nrl:Schema](https://w3id.org/semanticdesktop/nrl#Schema))
     * [Data](#data) - An abstract class representing all named graph roles ([nrl:Data](https://w3id.org/semanticdesktop/nrl#Data))
         * [Graph](#graph) - Represents a named graph ([nrl:Graph](https://w3id.org/semanticdesktop/nrl#Graph))
             * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Used as mixin by

 * [KnowledgeBase](#knowledgebase) - Represents a named graph containing both schematic and instance data




### ReflexiveProperty

A marker class to identify reflexive properties. It names an RDF property characteristic and does not constrain slots in this model.

URI: [nrl:ReflexiveProperty](https://w3id.org/semanticdesktop/nrl#ReflexiveProperty)

Exact mappings: [legacy_nrl:ReflexiveProperty](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#ReflexiveProperty)


#### Local class diagram

![class_reflexiveproperty_local](images/class_reflexiveproperty_local.svg#only-light)![class_reflexiveproperty_local_dark](images/class_reflexiveproperty_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### RuleViewSpecification

Represents a view specification that is composed of a set of rules which generate the required view from the input graph upon firing

URI: [nrl:RuleViewSpecification](https://w3id.org/semanticdesktop/nrl#RuleViewSpecification)

Exact mappings: [legacy_nrl:RuleViewSpecification](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#RuleViewSpecification)

![class_ruleviewspecification_erd](images/class_ruleviewspecification_erd.svg#only-light)![class_ruleviewspecification_erd_dark](images/class_ruleviewspecification_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[rule](#slot-rule)** | <sub>0..\*</sub> | string | Specifies rules for a view specification that is driven by rules |
| **[ruleLanguage](#slot-rulelanguage)** | <sub>0..\*</sub> | string | Specifies the rule language for a view specification that is driven by rules |
| **Inherited from:&nbsp;[ViewSpecification](#viewspecification)** |  |  |  |
| **[realizes](#slot-realizes)** | <sub>0..\*</sub> | [Semantics](#semantics) | Points to a representation of the declarative semantics that the view specification realizes |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [ViewSpecification](#viewspecification) - Represents a specification of the means to achieve a transformation of an input graph into the required graph view ([nrl:ViewSpecification](https://w3id.org/semanticdesktop/nrl#ViewSpecification))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### Schema

Represents a named graph containing schematic data

URI: [nrl:Schema](https://w3id.org/semanticdesktop/nrl#Schema)

Exact mappings: [legacy_nrl:Schema](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#Schema)

![class_schema_erd](images/class_schema_erd.svg#only-light)![class_schema_erd_dark](images/class_schema_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Data](#data)** |  |  |  |
| **[hasSemantics](#slot-hassemantics)** | <sub>0..\*</sub> | [Semantics](#semantics) | Points to a representation of the declarative semantics for a graph role |
| **[imports](#slot-imports)** | <sub>0..\*</sub> | [Data](#data) | Models a subsumption relationship between two graphs, stating that the object graph is imported and included in the subject graph |
| **Inherited from:&nbsp;[Graph](#graph)** |  |  |  |
| **[equivalentGraph](#slot-equivalentgraph)** | <sub>0..\*</sub> | [Graph](#graph) | Links two equivalent named graphs. A symmetric property |
| **[subGraphOf](#slot-subgraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph |
| **[superGraphOf](#slot-supergraphof)** | <sub>0..\*</sub> | [Graph](#graph) | Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph |
| **[updatable](#slot-updatable)** | <sub>0..1</sub> | boolean | A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0' |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Data](#data) - An abstract class representing all named graph roles ([nrl:Data](https://w3id.org/semanticdesktop/nrl#Data))
     * [Graph](#graph) - Represents a named graph ([nrl:Graph](https://w3id.org/semanticdesktop/nrl#Graph))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [Ontology](#ontology) - Represents a named graph having the role of an Ontology




### Semantics

Represents some declarative semantics

URI: [nrl:Semantics](https://w3id.org/semanticdesktop/nrl#Semantics)

Exact mappings: [legacy_nrl:Semantics](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#Semantics)

![class_semantics_erd](images/class_semantics_erd.svg#only-light)![class_semantics_erd_dark](images/class_semantics_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[semanticsDefinedBy](#slot-semanticsdefinedby)** | <sub>0..\*</sub> | [Resource](#resource) | Points to the human readable specifications for a representation of some declarative semantics |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[Data](#data)** : hasSemantics  <sub>0..\*</sub> 
 *  **[ViewSpecification](#viewspecification)** : realizes  <sub>0..\*</sub> 




### SymmetricProperty

A marker class to identify symmetric properties. It names an RDF property characteristic and does not constrain slots in this model.

URI: [nrl:SymmetricProperty](https://w3id.org/semanticdesktop/nrl#SymmetricProperty)

Exact mappings: [legacy_nrl:SymmetricProperty](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#SymmetricProperty)


#### Local class diagram

![class_symmetricproperty_local](images/class_symmetricproperty_local.svg#only-light)![class_symmetricproperty_local_dark](images/class_symmetricproperty_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### TransitiveProperty

A marker class to identify transitive properties. It names an RDF property characteristic and does not constrain slots in this model.

URI: [nrl:TransitiveProperty](https://w3id.org/semanticdesktop/nrl#TransitiveProperty)

Exact mappings: [legacy_nrl:TransitiveProperty](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#TransitiveProperty)


#### Local class diagram

![class_transitiveproperty_local](images/class_transitiveproperty_local.svg#only-light)![class_transitiveproperty_local_dark](images/class_transitiveproperty_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### ViewSpecification

Represents a specification of the means to achieve a transformation of an input graph into the required graph view

URI: [nrl:ViewSpecification](https://w3id.org/semanticdesktop/nrl#ViewSpecification)

Exact mappings: [legacy_nrl:ViewSpecification](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#ViewSpecification)

![class_viewspecification_erd](images/class_viewspecification_erd.svg#only-light)![class_viewspecification_erd_dark](images/class_viewspecification_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[realizes](#slot-realizes)** | <sub>0..\*</sub> | [Semantics](#semantics) | Points to a representation of the declarative semantics that the view specification realizes |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [ExternalViewSpecification](#externalviewspecification) - Represents an external view specification, this usually being a program which automatically generates the required view for an input graph
 * [RuleViewSpecification](#ruleviewspecification) - Represents a view specification that is composed of a set of rules which generate the required view from the input graph upon firing

#### Referenced by:

 *  **[GraphView](#graphview)** : hasSpecification  <sub>0..\*</sub> 




### GraphEnum

Individuals of the class Graph.

URI: [nrl:GraphEnum](https://w3id.org/semanticdesktop/nrl#GraphEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| DefaultGraph | nrl:DefaultGraph | Represents the default graph, the graph which contains any triple that does not belong to any other named graph |

## Slots


### Semantic Desktop base

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="slot-id"></a>**id**<br/>Identifier of a resource.<br/>URI: [base:id](https://w3id.org/semanticdesktop/base#id) | <sub>1..1</sub><br/>uriorcurie | [AsymmetricProperty](#asymmetricproperty), [Configuration](#configuration), [Data](#data), [DefiningProperty](#definingproperty), [DiscardableInstanceBase](#discardableinstancebase), [DocumentGraph](#documentgraph), [ExternalViewSpecification](#externalviewspecification), [FunctionalProperty](#functionalproperty), [Graph](#graph), [GraphMetadata](#graphmetadata), [GraphView](#graphview), [InstanceBase](#instancebase), [InverseFunctionalProperty](#inversefunctionalproperty), [KnowledgeBase](#knowledgebase), [NonDefiningProperty](#nondefiningproperty), [Ontology](#ontology), [ReflexiveProperty](#reflexiveproperty), [Resource](#resource), [RuleViewSpecification](#ruleviewspecification), [Schema](#schema), [Semantics](#semantics), [SymmetricProperty](#symmetricproperty), [TransitiveProperty](#transitiveproperty), [ViewSpecification](#viewspecification) |

### NRL vocabulary

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="slot-cardinality"></a>**cardinality**<br/>Specifies the precise value cardinality for a specific property<br/>URI: [nrl:cardinality](https://w3id.org/semanticdesktop/nrl#cardinality)<br/>Exact mappings: [legacy_nrl:cardinality](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#cardinality) | <sub>0..\*</sub><br/>string |  |
| <a id="slot-coregraphmetadatafor"></a>**coreGraphMetadataFor**<br/>Links a metadata graph to the graph for which it specifies the core graph properties including the semantics and the graph namespace. A graph can have only one unique core metadata graph<br/>URI: [nrl:coreGraphMetadataFor](https://w3id.org/semanticdesktop/nrl#coreGraphMetadataFor)<br/>Exact mappings: [legacy_nrl:coreGraphMetadataFor](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#coreGraphMetadataFor) | <sub>1..\*</sub><br/>[Graph](#graph) | [GraphMetadata](#graphmetadata) |
| <a id="slot-equivalentgraph"></a>**equivalentGraph**<br/>Links two equivalent named graphs. A symmetric property<br/>URI: [nrl:equivalentGraph](https://w3id.org/semanticdesktop/nrl#equivalentGraph)<br/>Exact mappings: [legacy_nrl:equivalentGraph](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#equivalentGraph) | <sub>0..\*</sub><br/>[Graph](#graph) | [Configuration](#configuration), [Data](#data), [DiscardableInstanceBase](#discardableinstancebase), [DocumentGraph](#documentgraph), [Graph](#graph), [GraphMetadata](#graphmetadata), [GraphView](#graphview), [InstanceBase](#instancebase), [KnowledgeBase](#knowledgebase), [Ontology](#ontology), [Schema](#schema) |
| <a id="slot-externalrealizer"></a>**externalRealizer**<br/>Points to the location of the realizer for the external view specification<br/>URI: [nrl:externalRealizer](https://w3id.org/semanticdesktop/nrl#externalRealizer)<br/>Exact mappings: [legacy_nrl:externalRealizer](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#externalRealizer) | <sub>0..\*</sub><br/>string | [ExternalViewSpecification](#externalviewspecification) |
| <a id="slot-graphmetadatafor"></a>**graphMetadataFor**<br/>Links a metadata graph to the graph that is being described. A unique value is compulsory<br/>URI: [nrl:graphMetadataFor](https://w3id.org/semanticdesktop/nrl#graphMetadataFor)<br/>Exact mappings: [legacy_nrl:graphMetadataFor](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#graphMetadataFor) | <sub>1..\*</sub><br/>[Graph](#graph) | [GraphMetadata](#graphmetadata) |
| <a id="slot-hassemantics"></a>**hasSemantics**<br/>Points to a representation of the declarative semantics for a graph role<br/>URI: [nrl:hasSemantics](https://w3id.org/semanticdesktop/nrl#hasSemantics)<br/>Exact mappings: [legacy_nrl:hasSemantics](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#hasSemantics) | <sub>0..\*</sub><br/>[Semantics](#semantics) | [Configuration](#configuration), [Data](#data), [DiscardableInstanceBase](#discardableinstancebase), [GraphMetadata](#graphmetadata), [InstanceBase](#instancebase), [KnowledgeBase](#knowledgebase), [Ontology](#ontology), [Schema](#schema) |
| <a id="slot-hasspecification"></a>**hasSpecification**<br/>Points to the representation of the view specification required to generate the graph view in question<br/>URI: [nrl:hasSpecification](https://w3id.org/semanticdesktop/nrl#hasSpecification)<br/>Exact mappings: [legacy_nrl:hasSpecification](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#hasSpecification) | <sub>0..\*</sub><br/>[ViewSpecification](#viewspecification) | [GraphView](#graphview) |
| <a id="slot-imports"></a>**imports**<br/>Models a subsumption relationship between two graphs, stating that the object graph is imported and included in the subject graph<br/>URI: [nrl:imports](https://w3id.org/semanticdesktop/nrl#imports)<br/>Exact mappings: [legacy_nrl:imports](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#imports) | <sub>0..\*</sub><br/>[Data](#data) | [Configuration](#configuration), [Data](#data), [DiscardableInstanceBase](#discardableinstancebase), [GraphMetadata](#graphmetadata), [InstanceBase](#instancebase), [KnowledgeBase](#knowledgebase), [Ontology](#ontology), [Schema](#schema) |
| <a id="slot-inverseproperty"></a>**inverseProperty**<br/>Links two properties and specifies their inverse behaviour<br/>URI: [nrl:inverseProperty](https://w3id.org/semanticdesktop/nrl#inverseProperty)<br/>Exact mappings: [legacy_nrl:inverseProperty](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#inverseProperty) | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="slot-maxcardinality"></a>**maxCardinality**<br/>Specifies a maximum value cardinality for a specific property<br/>URI: [nrl:maxCardinality](https://w3id.org/semanticdesktop/nrl#maxCardinality)<br/>Exact mappings: [legacy_nrl:maxCardinality](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#maxCardinality) | <sub>0..\*</sub><br/>string |  |
| <a id="slot-mincardinality"></a>**minCardinality**<br/>Specifies a minimum value cardinality for a specific property<br/>URI: [nrl:minCardinality](https://w3id.org/semanticdesktop/nrl#minCardinality)<br/>Exact mappings: [legacy_nrl:minCardinality](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#minCardinality) | <sub>0..\*</sub><br/>string |  |
| <a id="slot-realizes"></a>**realizes**<br/>Points to a representation of the declarative semantics that the view specification realizes<br/>URI: [nrl:realizes](https://w3id.org/semanticdesktop/nrl#realizes)<br/>Exact mappings: [legacy_nrl:realizes](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#realizes) | <sub>0..\*</sub><br/>[Semantics](#semantics) | [ExternalViewSpecification](#externalviewspecification), [RuleViewSpecification](#ruleviewspecification), [ViewSpecification](#viewspecification) |
| <a id="slot-rule"></a>**rule**<br/>Specifies rules for a view specification that is driven by rules<br/>URI: [nrl:rule](https://w3id.org/semanticdesktop/nrl#rule)<br/>Exact mappings: [legacy_nrl:rule](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#rule) | <sub>0..\*</sub><br/>string | [RuleViewSpecification](#ruleviewspecification) |
| <a id="slot-rulelanguage"></a>**ruleLanguage**<br/>Specifies the rule language for a view specification that is driven by rules<br/>URI: [nrl:ruleLanguage](https://w3id.org/semanticdesktop/nrl#ruleLanguage)<br/>Exact mappings: [legacy_nrl:ruleLanguage](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#ruleLanguage) | <sub>0..\*</sub><br/>string | [RuleViewSpecification](#ruleviewspecification) |
| <a id="slot-semanticsdefinedby"></a>**semanticsDefinedBy**<br/>Points to the human readable specifications for a representation of some declarative semantics<br/>URI: [nrl:semanticsDefinedBy](https://w3id.org/semanticdesktop/nrl#semanticsDefinedBy)<br/>Exact mappings: [legacy_nrl:semanticsDefinedBy](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#semanticsDefinedBy) | <sub>0..\*</sub><br/>[Resource](#resource) | [Semantics](#semantics) |
| <a id="slot-subgraphof"></a>**subGraphOf**<br/>Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph<br/>URI: [nrl:subGraphOf](https://w3id.org/semanticdesktop/nrl#subGraphOf)<br/>Exact mappings: [legacy_nrl:subGraphOf](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#subGraphOf) | <sub>0..\*</sub><br/>[Graph](#graph) | [Configuration](#configuration), [Data](#data), [DiscardableInstanceBase](#discardableinstancebase), [DocumentGraph](#documentgraph), [Graph](#graph), [GraphMetadata](#graphmetadata), [GraphView](#graphview), [InstanceBase](#instancebase), [KnowledgeBase](#knowledgebase), [Ontology](#ontology), [Schema](#schema) |
| <a id="slot-supergraphof"></a>**superGraphOf**<br/>Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph<br/>URI: [nrl:superGraphOf](https://w3id.org/semanticdesktop/nrl#superGraphOf)<br/>Exact mappings: [legacy_nrl:superGraphOf](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#superGraphOf) | <sub>0..\*</sub><br/>[Graph](#graph) | [Configuration](#configuration), [Data](#data), [DiscardableInstanceBase](#discardableinstancebase), [DocumentGraph](#documentgraph), [Graph](#graph), [GraphMetadata](#graphmetadata), [GraphView](#graphview), [InstanceBase](#instancebase), [KnowledgeBase](#knowledgebase), [Ontology](#ontology), [Schema](#schema) |
| <a id="slot-updatable"></a>**updatable**<br/>A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0'<br/>URI: [nrl:updatable](https://w3id.org/semanticdesktop/nrl#updatable)<br/>Exact mappings: [legacy_nrl:updatable](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#updatable) | <sub>0..1</sub><br/>boolean | [Configuration](#configuration), [Data](#data), [DiscardableInstanceBase](#discardableinstancebase), [DocumentGraph](#documentgraph), [Graph](#graph), [GraphMetadata](#graphmetadata), [GraphView](#graphview), [InstanceBase](#instancebase), [KnowledgeBase](#knowledgebase), [Ontology](#ontology), [Schema](#schema) |
| <a id="slot-viewon"></a>**viewOn**<br/>Points to a graph view over the subject named graph<br/>URI: [nrl:viewOn](https://w3id.org/semanticdesktop/nrl#viewOn)<br/>Exact mappings: [legacy_nrl:viewOn](http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#viewOn) | <sub>0..\*</sub><br/>[Graph](#graph) | [GraphView](#graphview) |

