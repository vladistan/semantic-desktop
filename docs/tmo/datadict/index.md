
# TMO


**metamodel version:** 1.12.0

**version:** 0.1.0


The TMO vocabulary, adapted from its upstream source.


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
| [TMO vocabulary](#tmo-vocabulary) | `https://w3id.org/semanticdesktop/tmo` | 31 | 12 |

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

 * [AbilityCarrier](#abilitycarrier) - AbilityCarrier is an abstract class which circumferences all entities which can take action or which are somehow involved in tasks.
 * [AbilityCarrierInvolvement](#abilitycarrierinvolvement) - The class AbilityCarrier_Involvement ties together an AbilityCarrier with an AbilityCarrier_Role. This is a role based modelling approach. An n-ary relation is realized.
 * [Attachment](#attachment) - By means of attachments, references to other resources can be established. Resources are information objects. Every Thing, which can be referenced, on the SSD is an information object. In contrast to the usual SSD references/associations, here additionally information can be specified. Further metadata about the role an attachment plays can be stated by means of instances of AttachmentRole. It can be expressed what the Role of attachment is e.g., regarding "desired/requested" or "required" or "potentially useful / somehow related" or "used/produced/achieved". The reference property models the actual link to the attached piece of information.
 * [PersonInvolvement](#personinvolvement) - PersonInvolvement  realizes n-ary associations to Persons which are realtedd to an task. The involvement is further characterized by an PersonTaskRole.
 * [StateTypeRole](#statetyperole) - StateTypeRole is an abstract class which subsumes various other classes which represent "states" or roles e.g. in role based modelling conpetualisations.
 * [Task](#task) - The tmo:task is the central entitiey of the tmo. Task can range from vague things to be possibly done in e distant future to concrete things to be done in a precise forseeable manner. It is not unrealisitc to assume that knowledge worker have hundred or more tasks a day.
 * [TaskContainer](#taskcontainer) - The source gives no description.
 * [TaskDependency](#taskdependency) - Between the tasks, further dependencies may exist. These dependencies allow for a graph network structure. For ease of use, dependencies should not be too frequent, otherwise the primarily character of a hierarchy would be diminished and a consequent graph representation would become considerable. However, such a graph representation has other drawbacks, the user is likely to loose oversight, tree structures are more helpful in structuring the work.
 * [TaskTransmission](#tasktransmission) - On the SSD, tasks are not restricted to one person and may cross from

#### Referenced by:

 *  **[Attachment](#attachment)** : attachmentReference  <sub>1..1</sub> 
 *  **[Task](#task)** : contextThread  <sub>0..1</sub> 
 *  **[Attachment](#attachment)** : createdBy  <sub>0..1</sub> 
 *  **[TaskDependency](#taskdependency)** : dependencyDescription  <sub>0..1</sub> 
 *  **[PersonInvolvement](#personinvolvement)** : involvedPerson  <sub>1..1</sub> 
 *  **[Task](#task)** : logEntry  <sub>0..\*</sub> 
 *  **[Task](#task)** : subTaskOrdering  <sub>0..1</sub> 
 *  **[Task](#task)** : taskDescription  <sub>0..1</sub> 
 *  **[Task](#task)** : taskGoal  <sub>0..\*</sub> 
 *  **[Task](#task)** : taskSource  <sub>0..1</sub> 
 *  **[TaskTransmission](#tasktransmission)** : transmissionFrom  <sub>1..1</sub> 
 *  **[TaskTransmission](#tasktransmission)** : transmissionTo  <sub>1..1</sub> 




## TMO vocabulary

Schema `https://w3id.org/semanticdesktop/tmo`

The TMO vocabulary, adapted from its upstream source.

| Name | Kind | Description |
| --- | --- | --- |
| [AbilityCarrier](#abilitycarrier) | Class | AbilityCarrier is an abstract class which circumferences all entities which can take action or which are somehow involved in tasks. This is in other task conceptualizations rather named "actor". But here it is named AbilityCarrier because it is not neccessarily "active". The execution of a task relies on certain abilities. The abstract concept of Abilitiy_Carriers circumference all those more concrete concepts of which one can think of while working on tasks. Using this abstract class enables to substitute such Ability Carrier's in the process of generating patterns from task instances and vice versa in the process of instantiating task instances from patterns without violating the schema. With this attribute, a series of ability carrying entities (Person, Role, Skill, OrganizationalUnit, InformalDescribedAbility) and the role of involvement (required, request, used) is enabled. The role hereby allows specifying how the ability carrying entity is or was involved. |
| [AbilityCarrierInvolvement](#abilitycarrierinvolvement) | Class | The class AbilityCarrier_Involvement ties together an AbilityCarrier with an AbilityCarrier_Role. This is a role based modelling approach. An n-ary relation is realized. |
| [AbilityCarrierRole](#abilitycarrierrole) | Class | Examples instances of AbilityCarrirRoles are e.g. "requested", "required" and "used" which further specify the type a person was involved in. |
| [AgentAbilityCarrier](#agentabilitycarrier) | Class | The source gives no description. |
| [AssociationDependency](#associationdependency) | Class | The source gives no description. |
| [Attachment](#attachment) | Class | By means of attachments, references to other resources can be established. Resources are information objects. Every Thing, which can be referenced, on the SSD is an information object. In contrast to the usual SSD references/associations, here additionally information can be specified. Further metadata about the role an attachment plays can be stated by means of instances of AttachmentRole. It can be expressed what the Role of attachment is e.g., regarding "desired/requested" or "required" or "potentially useful / somehow related" or "used/produced/achieved". The reference property models the actual link to the attached piece of information. |
| [AttachmentRole](#attachmentrole) | Class | AttachmentRoles further specify the type of how an attachment relates to a task. Example instances of AttachmentRoles are e.g. "desired_request", "required" and "used". |
| [Delegability](#delegability) | Class | The source gives no description. |
| [Importance](#importance) | Class | The source gives no description. |
| [Interdependence](#interdependence) | Class | The source gives no description. |
| [PersonInvolvement](#personinvolvement) | Class | PersonInvolvement realizes n-ary associations to Persons which are realtedd to an task. The involvement is further characterized by an PersonTaskRole. |
| [PersonInvolvementRole](#personinvolvementrole) | Class | They further specify the type a person was related to an task. Examples instances of AttachmentRoles are e.g. |
| [PredecessorDependency](#predecessordependency) | Class | In a PredecessorDependency the dependencyMemberA is the task which is to be executed before dependencyMemberB. |
| [PredecessorSuccessorDependency](#predecessorsuccessordependency) | Class | The PredecessorSuccessorDependency enables a directed relation between task. By means of the concrete sublcasses one can further distinguish from which point of view this relation is created. |
| [Priority](#priority) | Class | The source gives no description. |
| [Role](#role) | Class | examples: Architect, Developer, ... |
| [SimilarityDependence](#similaritydependence) | Class | The source gives no description. |
| [Skill](#skill) | Class | examples are e.g. technologies like Java, XML, ... |
| [StateTypeRole](#statetyperole) | Class | StateTypeRole is an abstract class which subsumes various other classes which represent "states" or roles e.g. in role based modelling conpetualisations. |
| [SuccessorDependency](#successordependency) | Class | In a SuccessorrDependency the dependencyMemberA is the task which is to be executed after dependencyMemberB. |
| [SuperSubTaskDependency](#supersubtaskdependency) | Class | By means of the SuperSubTaskDependency one can further describe the subtask-supertask relation .e.g by an descriptin. This enables an n-ary relation between subtask and supertask. |
| [Task](#task) | Class | The tmo:task is the central entitiey of the tmo. Task can range from vague things to be possibly done in e distant future to concrete things to be done in a precise forseeable manner. It is not unrealisitc to assume that knowledge worker have hundred or more tasks a day. |
| [TaskContainer](#taskcontainer) | Class | The source gives no description. |
| [TaskDependency](#taskdependency) | Class | Between the tasks, further dependencies may exist. These dependencies allow for a graph network structure. For ease of use, dependencies should not be too frequent, otherwise the primarily character of a hierarchy would be diminished and a consequent graph representation would become considerable. However, such a graph representation has other drawbacks, the user is likely to loose oversight, tree structures are more helpful in structuring the work. A dependency relation is characterized by the type of the relation and by an additional description. There are different possibilities for dependency relations between tasks. |
| [TaskPrivacyState](#taskprivacystate) | Class | Privacy Status serves for the separation between a professional and a private purpose of a task. This attribute provides with the values "professional/private" a high-level separation of privacy in terms of setting distribution and access rights to other users for the task. This separation may arise as a general Nepomuk issue and may therefore be handled in conjunction with a privacy preserving SSD architecture. |
| [TaskState](#taskstate) | Class | The task state property allows tracking a task during its lifecycle. Initially the state is just "created". The TaskState class was modeled so that for each state can be set which the typical prior and posterior states are. This has the advantage that e.g. a UI can retrieve the allowed states at runtime from the ontology; rather can having this potentially changing knowledge hard coded. But the prior and posterior states are only defaults; the human user is always free to change the state. |
| [TaskTransmission](#tasktransmission) | Class | On the SSD, tasks are not restricted to one person and may cross from the PTM of one person to the PTM of another. With transmission, we refer to the process of sending a task – from one person (sender) to one or more other persons (receiver(s)) (see Section 5.2.1.3 Task Transmission). Task delegation and task transfer are two special kinds of task transmission which are described at the end of this section. In addition, the collaborative task is realized by task transmission. For the process of sending a task, some information is required. This information is also modelled in the task ontology. This information is still useful after the process of sending a task was completed. Task Delegation is a process where the sender of the task restricts the access rights of the receiver. This includes the right to distribute further this task and additionally the obligation to give feedback to the sender. The person that receives a task by delegation usually has not the full control about the task. The attributes described in the following section have the purpose to enable such "access rights". The receiver will also probably have obligations regarding what to report to whom at which time. In contrast, the simplest case is that all rights are granted to the receiver and there is no feedback desired by the sender. What to do with the task may be apparent by the organization context, or it may be left to the receiver. This is like sending an email – but with the advantage that the information is transferred in the "task space" of the participating persons. |
| [TransmissionState](#transmissionstate) | Class | States a task can go through during transmission of an task. |
| [TransmissionType](#transmissiontype) | Class | By means of the TransmissionType one can distinguish several different types which might imply a different business logic. e.g. delegation can mean that the results of the task fulfillment care to be reported back to the sender of the task. |
| [UndirectedDependency](#undirecteddependency) | Class | A symmetric relations between task. |
| [Urgency](#urgency) | Class | The source gives no description. |
| [AbilityCarrierRoleEnum](#abilitycarrierroleenum) | Enum | Individuals of the class AbilityCarrierRole. |
| [AttachmentRoleEnum](#attachmentroleenum) | Enum | Individuals of the class AttachmentRole. |
| [DelegabilityEnum](#delegabilityenum) | Enum | Individuals of the class Delegability. |
| [ImportanceEnum](#importanceenum) | Enum | Individuals of the class Importance. |
| [PersonInvolvementRoleEnum](#personinvolvementroleenum) | Enum | Individuals of the class PersonInvolvementRole. |
| [PriorityEnum](#priorityenum) | Enum | Individuals of the class Priority. |
| [TaskContainerEnum](#taskcontainerenum) | Enum | Individuals of the class TaskContainer. |
| [TaskPrivacyStateEnum](#taskprivacystateenum) | Enum | Individuals of the class TaskPrivacyState. |
| [TaskStateEnum](#taskstateenum) | Enum | Individuals of the class TaskState. |
| [TransmissionStateEnum](#transmissionstateenum) | Enum | Individuals of the class TransmissionState. |
| [TransmissionTypeEnum](#transmissiontypeenum) | Enum | Individuals of the class TransmissionType. |
| [UrgencyEnum](#urgencyenum) | Enum | Individuals of the class Urgency. |
![section_tmo_vocabulary_erd](images/section_tmo_vocabulary_erd.svg#only-light)![section_tmo_vocabulary_erd_dark](images/section_tmo_vocabulary_erd_dark.svg#only-dark)

### AbilityCarrier

AbilityCarrier is an abstract class which circumferences all entities which can take action or which are somehow involved in tasks.
This is in other task conceptualizations rather named "actor". But here it is named AbilityCarrier because it is not neccessarily "active".

The execution of a task relies on certain abilities. The abstract concept of
Abilitiy_Carriers circumference all those more concrete concepts
of which one can think of while working on tasks. Using this abstract
class enables to substitute such Ability Carrier's in the process of
generating patterns from task instances and vice versa in the process of
instantiating task instances from patterns without violating the schema.
With this attribute, a series of ability carrying entities (Person, Role,
Skill, OrganizationalUnit, InformalDescribedAbility)
and the role of involvement (required, request, used) is enabled. The role
hereby allows specifying how the ability carrying entity is or was
involved.

URI: [tmo:AbilityCarrier](https://w3id.org/semanticdesktop/tmo#AbilityCarrier)

Exact mappings: [legacy_tmo:AbilityCarrier](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#AbilityCarrier)

![class_abilitycarrier_erd](images/class_abilitycarrier_erd.svg#only-light)![class_abilitycarrier_erd_dark](images/class_abilitycarrier_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [AgentAbilityCarrier](#agentabilitycarrier) - The source gives no description.
 * [Role](#role) - examples: Architect, Developer, ...
 * [Skill](#skill) - examples are e.g. technologies like Java, XML,  ...

#### Referenced by:

 *  **[AbilityCarrierInvolvement](#abilitycarrierinvolvement)** : abilityCarrier  <sub>1..1</sub> 




### AbilityCarrierInvolvement

The class AbilityCarrier_Involvement ties together an AbilityCarrier with an AbilityCarrier_Role. This is a role based modelling approach. An n-ary relation is realized.

URI: [tmo:AbilityCarrierInvolvement](https://w3id.org/semanticdesktop/tmo#AbilityCarrierInvolvement)

Exact mappings: [legacy_tmo:AbilityCarrierInvolvement](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#AbilityCarrierInvolvement)

Broad mappings: [https://w3id.org/semanticdesktop/pimo#Association](https://w3id.org/semanticdesktop/pimo#Association)

![class_abilitycarrierinvolvement_erd](images/class_abilitycarrierinvolvement_erd.svg#only-light)![class_abilitycarrierinvolvement_erd_dark](images/class_abilitycarrierinvolvement_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[abilityCarrier](#slot-abilitycarrier)** | <sub>1..1</sub> | [AbilityCarrier](#abilitycarrier) | The source gives no description. |
| **[abilityCarrierRole](#slot-abilitycarrierrole)** | <sub>1..1</sub> | [AbilityCarrierRole](#abilitycarrierrole) | The source gives no description. |
| **[abilityCarrierTask](#slot-abilitycarriertask)** | <sub>0..1</sub> | [Task](#task) | The source gives no description. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[Task](#task)** : abilityCarrierInvolvement  <sub>0..\*</sub> 




### AbilityCarrierRole

Examples instances  of AbilityCarrirRoles are e.g. "requested", "required" and "used" which further specify the type a person was involved in.

URI: [tmo:AbilityCarrierRole](https://w3id.org/semanticdesktop/tmo#AbilityCarrierRole)

Exact mappings: [legacy_tmo:AbilityCarrierRole](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#AbilityCarrierRole)

![class_abilitycarrierrole_erd](images/class_abilitycarrierrole_erd.svg#only-light)![class_abilitycarrierrole_erd_dark](images/class_abilitycarrierrole_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [StateTypeRole](#statetyperole) - StateTypeRole is an abstract class which subsumes various other classes which represent "states" or roles e.g. in role based modelling conpetualisations. ([tmo:StateTypeRole](https://w3id.org/semanticdesktop/tmo#StateTypeRole))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[AbilityCarrierInvolvement](#abilitycarrierinvolvement)** : abilityCarrierRole  <sub>1..1</sub> 




### AgentAbilityCarrier

The source gives no description.

URI: [tmo:AgentAbilityCarrier](https://w3id.org/semanticdesktop/tmo#AgentAbilityCarrier)

Exact mappings: [legacy_tmo:AgentAbilityCarrier](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#AgentAbilityCarrier)


#### Local class diagram

![class_agentabilitycarrier_local](images/class_agentabilitycarrier_local.svg#only-light)![class_agentabilitycarrier_local_dark](images/class_agentabilitycarrier_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [AbilityCarrier](#abilitycarrier) - AbilityCarrier is an abstract class which circumferences all entities which can take action or which are somehow involved in tasks. ([tmo:AbilityCarrier](https://w3id.org/semanticdesktop/tmo#AbilityCarrier))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### AssociationDependency

The source gives no description.

URI: [tmo:AssociationDependency](https://w3id.org/semanticdesktop/tmo#AssociationDependency)

Exact mappings: [legacy_tmo:AssociationDependency](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#AssociationDependency)

![class_associationdependency_erd](images/class_associationdependency_erd.svg#only-light)![class_associationdependency_erd_dark](images/class_associationdependency_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[TaskDependency](#taskdependency)** |  |  |  |
| **[dependencyDescription](#slot-dependencydescription)** | <sub>0..1</sub> | [Resource](#resource) | Endusers can clarify why they created a depedency. |
| **[dependencyMemberA](#slot-dependencymembera)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyMemberB](#slot-dependencymemberb)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyOrderNumber](#slot-dependencyordernumber)** | <sub>1..1</sub> | integer | The source gives no description. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [UndirectedDependency](#undirecteddependency) - A symmetric relations between task. ([tmo:UndirectedDependency](https://w3id.org/semanticdesktop/tmo#UndirectedDependency))
     * [TaskDependency](#taskdependency) - Between the tasks, further dependencies may exist. These dependencies allow for a graph network structure. For ease of use, dependencies should not be too frequent, otherwise the primarily character of a hierarchy would be diminished and a consequent graph representation would become considerable. However, such a graph representation has other drawbacks, the user is likely to loose oversight, tree structures are more helpful in structuring the work. ([tmo:TaskDependency](https://w3id.org/semanticdesktop/tmo#TaskDependency))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### Attachment

By means of attachments, references to other resources can be established. Resources are information objects. Every Thing, which can be referenced, on the SSD is an information object. In contrast to the usual SSD references/associations, here additionally information can be specified. Further metadata about the role an attachment plays can be stated by means of instances of AttachmentRole. It can be expressed what the Role of attachment is e.g., regarding "desired/requested" or "required" or "potentially useful / somehow related" or "used/produced/achieved". The reference property models the actual link to the attached piece of information.

URI: [tmo:Attachment](https://w3id.org/semanticdesktop/tmo#Attachment)

Exact mappings: [legacy_tmo:Attachment](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#Attachment)

Broad mappings: [https://w3id.org/semanticdesktop/pimo#Association](https://w3id.org/semanticdesktop/pimo#Association)

![class_attachment_erd](images/class_attachment_erd.svg#only-light)![class_attachment_erd_dark](images/class_attachment_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[attachmentReference](#slot-attachmentreference)** | <sub>1..1</sub> | [Resource](#resource) | The source gives no description. |
| **[attachmentRole](#slot-attachmentrole)** | <sub>0..1</sub> | [AttachmentRole](#attachmentrole) | The source gives no description. |
| **[attachmentTask](#slot-attachmenttask)** | <sub>0..1</sub> | [Task](#task) | Inverse of attachment, connects an Attachment Association to the associated Task. Is required for every instance of Attachment. |
| **[createdBy](#slot-createdby)** | <sub>0..1</sub> | [Resource](#resource) | The source gives no description. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[Task](#task)** : attachment  <sub>0..\*</sub> 




### AttachmentRole

AttachmentRoles further specify the type of how an attachment relates to a task. Example instances  of AttachmentRoles are e.g. "desired_request", "required" and "used".

URI: [tmo:AttachmentRole](https://w3id.org/semanticdesktop/tmo#AttachmentRole)

Exact mappings: [legacy_tmo:AttachmentRole](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#AttachmentRole)

![class_attachmentrole_erd](images/class_attachmentrole_erd.svg#only-light)![class_attachmentrole_erd_dark](images/class_attachmentrole_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [StateTypeRole](#statetyperole) - StateTypeRole is an abstract class which subsumes various other classes which represent "states" or roles e.g. in role based modelling conpetualisations. ([tmo:StateTypeRole](https://w3id.org/semanticdesktop/tmo#StateTypeRole))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[Attachment](#attachment)** : attachmentRole  <sub>0..1</sub> 




### Delegability

The source gives no description.

URI: [tmo:Delegability](https://w3id.org/semanticdesktop/tmo#Delegability)

Exact mappings: [legacy_tmo:Delegability](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#Delegability)

![class_delegability_erd](images/class_delegability_erd.svg#only-light)![class_delegability_erd_dark](images/class_delegability_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [StateTypeRole](#statetyperole) - StateTypeRole is an abstract class which subsumes various other classes which represent "states" or roles e.g. in role based modelling conpetualisations. ([tmo:StateTypeRole](https://w3id.org/semanticdesktop/tmo#StateTypeRole))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[Task](#task)** : delegability  <sub>0..1</sub> 




### Importance

The source gives no description.

URI: [tmo:Importance](https://w3id.org/semanticdesktop/tmo#Importance)

Exact mappings: [legacy_tmo:Importance](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#Importance)

![class_importance_erd](images/class_importance_erd.svg#only-light)![class_importance_erd_dark](images/class_importance_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [StateTypeRole](#statetyperole) - StateTypeRole is an abstract class which subsumes various other classes which represent "states" or roles e.g. in role based modelling conpetualisations. ([tmo:StateTypeRole](https://w3id.org/semanticdesktop/tmo#StateTypeRole))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[Task](#task)** : importance  <sub>0..1</sub> 




### Interdependence

The source gives no description.

URI: [tmo:Interdependence](https://w3id.org/semanticdesktop/tmo#Interdependence)

Exact mappings: [legacy_tmo:Interdependence](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#Interdependence)

![class_interdependence_erd](images/class_interdependence_erd.svg#only-light)![class_interdependence_erd_dark](images/class_interdependence_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[TaskDependency](#taskdependency)** |  |  |  |
| **[dependencyDescription](#slot-dependencydescription)** | <sub>0..1</sub> | [Resource](#resource) | Endusers can clarify why they created a depedency. |
| **[dependencyMemberA](#slot-dependencymembera)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyMemberB](#slot-dependencymemberb)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyOrderNumber](#slot-dependencyordernumber)** | <sub>1..1</sub> | integer | The source gives no description. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [UndirectedDependency](#undirecteddependency) - A symmetric relations between task. ([tmo:UndirectedDependency](https://w3id.org/semanticdesktop/tmo#UndirectedDependency))
     * [TaskDependency](#taskdependency) - Between the tasks, further dependencies may exist. These dependencies allow for a graph network structure. For ease of use, dependencies should not be too frequent, otherwise the primarily character of a hierarchy would be diminished and a consequent graph representation would become considerable. However, such a graph representation has other drawbacks, the user is likely to loose oversight, tree structures are more helpful in structuring the work. ([tmo:TaskDependency](https://w3id.org/semanticdesktop/tmo#TaskDependency))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### PersonInvolvement

PersonInvolvement  realizes n-ary associations to Persons which are realtedd to an task. The involvement is further characterized by an PersonTaskRole.

URI: [tmo:PersonInvolvement](https://w3id.org/semanticdesktop/tmo#PersonInvolvement)

Exact mappings: [legacy_tmo:PersonInvolvement](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#PersonInvolvement)

Broad mappings: [https://w3id.org/semanticdesktop/pimo#Association](https://w3id.org/semanticdesktop/pimo#Association)

![class_personinvolvement_erd](images/class_personinvolvement_erd.svg#only-light)![class_personinvolvement_erd_dark](images/class_personinvolvement_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[involvedPerson](#slot-involvedperson)** | <sub>1..1</sub> | [Resource](#resource) | The source gives no description. |
| **[involvedPersonRole](#slot-involvedpersonrole)** | <sub>1..1</sub> | [PersonInvolvementRole](#personinvolvementrole) | The source gives no description. |
| **[involvedPersonTask](#slot-involvedpersontask)** | <sub>0..1</sub> | [Task](#task) | The source gives no description. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[Task](#task)** : involvedPersons  <sub>0..\*</sub> 




### PersonInvolvementRole

They further specify the type a person was related to an task.
Examples instances  of AttachmentRoles are e.g.

URI: [tmo:PersonInvolvementRole](https://w3id.org/semanticdesktop/tmo#PersonInvolvementRole)

Exact mappings: [legacy_tmo:PersonInvolvementRole](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#PersonInvolvementRole)

![class_personinvolvementrole_erd](images/class_personinvolvementrole_erd.svg#only-light)![class_personinvolvementrole_erd_dark](images/class_personinvolvementrole_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [StateTypeRole](#statetyperole) - StateTypeRole is an abstract class which subsumes various other classes which represent "states" or roles e.g. in role based modelling conpetualisations. ([tmo:StateTypeRole](https://w3id.org/semanticdesktop/tmo#StateTypeRole))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[PersonInvolvement](#personinvolvement)** : involvedPersonRole  <sub>1..1</sub> 




### PredecessorDependency

In a  PredecessorDependency the dependencyMemberA is the task which is to be executed before dependencyMemberB.

URI: [tmo:PredecessorDependency](https://w3id.org/semanticdesktop/tmo#PredecessorDependency)

Exact mappings: [legacy_tmo:PredecessorDependency](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#PredecessorDependency)

![class_predecessordependency_erd](images/class_predecessordependency_erd.svg#only-light)![class_predecessordependency_erd_dark](images/class_predecessordependency_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[TaskDependency](#taskdependency)** |  |  |  |
| **[dependencyDescription](#slot-dependencydescription)** | <sub>0..1</sub> | [Resource](#resource) | Endusers can clarify why they created a depedency. |
| **[dependencyMemberA](#slot-dependencymembera)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyMemberB](#slot-dependencymemberb)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyOrderNumber](#slot-dependencyordernumber)** | <sub>1..1</sub> | integer | The source gives no description. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [PredecessorSuccessorDependency](#predecessorsuccessordependency) - The PredecessorSuccessorDependency enables a directed relation between task. By means of the concrete sublcasses one can further distinguish from which point of view this relation is created. ([tmo:PredecessorSuccessorDependency](https://w3id.org/semanticdesktop/tmo#PredecessorSuccessorDependency))
     * [TaskDependency](#taskdependency) - Between the tasks, further dependencies may exist. These dependencies allow for a graph network structure. For ease of use, dependencies should not be too frequent, otherwise the primarily character of a hierarchy would be diminished and a consequent graph representation would become considerable. However, such a graph representation has other drawbacks, the user is likely to loose oversight, tree structures are more helpful in structuring the work. ([tmo:TaskDependency](https://w3id.org/semanticdesktop/tmo#TaskDependency))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### PredecessorSuccessorDependency

The PredecessorSuccessorDependency enables a directed relation between task. By means of the concrete sublcasses one can further distinguish from which point of view this relation is created.

URI: [tmo:PredecessorSuccessorDependency](https://w3id.org/semanticdesktop/tmo#PredecessorSuccessorDependency)

Exact mappings: [legacy_tmo:PredecessorSuccessorDependency](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#PredecessorSuccessorDependency)

![class_predecessorsuccessordependency_erd](images/class_predecessorsuccessordependency_erd.svg#only-light)![class_predecessorsuccessordependency_erd_dark](images/class_predecessorsuccessordependency_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[TaskDependency](#taskdependency)** |  |  |  |
| **[dependencyDescription](#slot-dependencydescription)** | <sub>0..1</sub> | [Resource](#resource) | Endusers can clarify why they created a depedency. |
| **[dependencyMemberA](#slot-dependencymembera)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyMemberB](#slot-dependencymemberb)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyOrderNumber](#slot-dependencyordernumber)** | <sub>1..1</sub> | integer | The source gives no description. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [TaskDependency](#taskdependency) - Between the tasks, further dependencies may exist. These dependencies allow for a graph network structure. For ease of use, dependencies should not be too frequent, otherwise the primarily character of a hierarchy would be diminished and a consequent graph representation would become considerable. However, such a graph representation has other drawbacks, the user is likely to loose oversight, tree structures are more helpful in structuring the work. ([tmo:TaskDependency](https://w3id.org/semanticdesktop/tmo#TaskDependency))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [PredecessorDependency](#predecessordependency) - In a  PredecessorDependency the dependencyMemberA is the task which is to be executed before dependencyMemberB.
 * [SuccessorDependency](#successordependency) - In a SuccessorrDependency the dependencyMemberA is the task which is to be executed after dependencyMemberB.




### Priority

The source gives no description.

URI: [tmo:Priority](https://w3id.org/semanticdesktop/tmo#Priority)

Exact mappings: [legacy_tmo:Priority](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#Priority)

![class_priority_erd](images/class_priority_erd.svg#only-light)![class_priority_erd_dark](images/class_priority_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [StateTypeRole](#statetyperole) - StateTypeRole is an abstract class which subsumes various other classes which represent "states" or roles e.g. in role based modelling conpetualisations. ([tmo:StateTypeRole](https://w3id.org/semanticdesktop/tmo#StateTypeRole))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[Task](#task)** : priority  <sub>0..1</sub> 




### Role

examples: Architect, Developer, ...

URI: [tmo:Role](https://w3id.org/semanticdesktop/tmo#Role)

Exact mappings: [legacy_tmo:Role](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#Role)


#### Local class diagram

![class_role_local](images/class_role_local.svg#only-light)![class_role_local_dark](images/class_role_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [AbilityCarrier](#abilitycarrier) - AbilityCarrier is an abstract class which circumferences all entities which can take action or which are somehow involved in tasks. ([tmo:AbilityCarrier](https://w3id.org/semanticdesktop/tmo#AbilityCarrier))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### SimilarityDependence

The source gives no description.

URI: [tmo:SimilarityDependence](https://w3id.org/semanticdesktop/tmo#SimilarityDependence)

Exact mappings: [legacy_tmo:SimilarityDependence](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#SimilarityDependence)

![class_similaritydependence_erd](images/class_similaritydependence_erd.svg#only-light)![class_similaritydependence_erd_dark](images/class_similaritydependence_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[TaskDependency](#taskdependency)** |  |  |  |
| **[dependencyDescription](#slot-dependencydescription)** | <sub>0..1</sub> | [Resource](#resource) | Endusers can clarify why they created a depedency. |
| **[dependencyMemberA](#slot-dependencymembera)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyMemberB](#slot-dependencymemberb)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyOrderNumber](#slot-dependencyordernumber)** | <sub>1..1</sub> | integer | The source gives no description. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [UndirectedDependency](#undirecteddependency) - A symmetric relations between task. ([tmo:UndirectedDependency](https://w3id.org/semanticdesktop/tmo#UndirectedDependency))
     * [TaskDependency](#taskdependency) - Between the tasks, further dependencies may exist. These dependencies allow for a graph network structure. For ease of use, dependencies should not be too frequent, otherwise the primarily character of a hierarchy would be diminished and a consequent graph representation would become considerable. However, such a graph representation has other drawbacks, the user is likely to loose oversight, tree structures are more helpful in structuring the work. ([tmo:TaskDependency](https://w3id.org/semanticdesktop/tmo#TaskDependency))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### Skill

examples are e.g. technologies like Java, XML,  ...

URI: [tmo:Skill](https://w3id.org/semanticdesktop/tmo#Skill)

Exact mappings: [legacy_tmo:Skill](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#Skill)


#### Local class diagram

![class_skill_local](images/class_skill_local.svg#only-light)![class_skill_local_dark](images/class_skill_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [AbilityCarrier](#abilitycarrier) - AbilityCarrier is an abstract class which circumferences all entities which can take action or which are somehow involved in tasks. ([tmo:AbilityCarrier](https://w3id.org/semanticdesktop/tmo#AbilityCarrier))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### StateTypeRole

StateTypeRole is an abstract class which subsumes various other classes which represent "states" or roles e.g. in role based modelling conpetualisations.

URI: [tmo:StateTypeRole](https://w3id.org/semanticdesktop/tmo#StateTypeRole)

Exact mappings: [legacy_tmo:StateTypeRole](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#StateTypeRole)


#### Local class diagram

![class_statetyperole_local](images/class_statetyperole_local.svg#only-light)![class_statetyperole_local_dark](images/class_statetyperole_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [AbilityCarrierRole](#abilitycarrierrole) - Examples instances  of AbilityCarrirRoles are e.g. "requested", "required" and "used" which further specify the type a person was involved in.
 * [AttachmentRole](#attachmentrole) - AttachmentRoles further specify the type of how an attachment relates to a task. Example instances  of AttachmentRoles are e.g. "desired_request", "required" and "used".
 * [Delegability](#delegability) - The source gives no description.
 * [Importance](#importance) - The source gives no description.
 * [PersonInvolvementRole](#personinvolvementrole) - They further specify the type a person was related to an task.
 * [Priority](#priority) - The source gives no description.
 * [TaskPrivacyState](#taskprivacystate) - Privacy Status serves for the separation between a professional and a private purpose of a task. This attribute provides with the values "professional/private" a high-level separation of privacy in terms of setting distribution and access
 * [TaskState](#taskstate) - The task state property allows tracking a task during its lifecycle. Initially the state is just "created". 
 * [TransmissionState](#transmissionstate) - States a task can go through during transmission of an task.
 * [TransmissionType](#transmissiontype) - By means of the TransmissionType one can distinguish several different types which might imply a different business logic. e.g. delegation can mean that the results of the task fulfillment care to be reported back to the sender of the task.
 * [Urgency](#urgency) - The source gives no description.




### SuccessorDependency

In a SuccessorrDependency the dependencyMemberA is the task which is to be executed after dependencyMemberB.

URI: [tmo:SuccessorDependency](https://w3id.org/semanticdesktop/tmo#SuccessorDependency)

Exact mappings: [legacy_tmo:SuccessorDependency](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#SuccessorDependency)

![class_successordependency_erd](images/class_successordependency_erd.svg#only-light)![class_successordependency_erd_dark](images/class_successordependency_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[TaskDependency](#taskdependency)** |  |  |  |
| **[dependencyDescription](#slot-dependencydescription)** | <sub>0..1</sub> | [Resource](#resource) | Endusers can clarify why they created a depedency. |
| **[dependencyMemberA](#slot-dependencymembera)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyMemberB](#slot-dependencymemberb)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyOrderNumber](#slot-dependencyordernumber)** | <sub>1..1</sub> | integer | The source gives no description. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [PredecessorSuccessorDependency](#predecessorsuccessordependency) - The PredecessorSuccessorDependency enables a directed relation between task. By means of the concrete sublcasses one can further distinguish from which point of view this relation is created. ([tmo:PredecessorSuccessorDependency](https://w3id.org/semanticdesktop/tmo#PredecessorSuccessorDependency))
     * [TaskDependency](#taskdependency) - Between the tasks, further dependencies may exist. These dependencies allow for a graph network structure. For ease of use, dependencies should not be too frequent, otherwise the primarily character of a hierarchy would be diminished and a consequent graph representation would become considerable. However, such a graph representation has other drawbacks, the user is likely to loose oversight, tree structures are more helpful in structuring the work. ([tmo:TaskDependency](https://w3id.org/semanticdesktop/tmo#TaskDependency))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### SuperSubTaskDependency

By means of the SuperSubTaskDependency one can further describe the subtask-supertask relation .e.g by an descriptin. This enables an n-ary relation between subtask and supertask.

URI: [tmo:SuperSubTaskDependency](https://w3id.org/semanticdesktop/tmo#SuperSubTaskDependency)

Exact mappings: [legacy_tmo:SuperSubTaskDependency](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#SuperSubTaskDependency)

![class_supersubtaskdependency_erd](images/class_supersubtaskdependency_erd.svg#only-light)![class_supersubtaskdependency_erd_dark](images/class_supersubtaskdependency_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[TaskDependency](#taskdependency)** |  |  |  |
| **[dependencyDescription](#slot-dependencydescription)** | <sub>0..1</sub> | [Resource](#resource) | Endusers can clarify why they created a depedency. |
| **[dependencyMemberA](#slot-dependencymembera)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyMemberB](#slot-dependencymemberb)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyOrderNumber](#slot-dependencyordernumber)** | <sub>1..1</sub> | integer | The source gives no description. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [TaskDependency](#taskdependency) - Between the tasks, further dependencies may exist. These dependencies allow for a graph network structure. For ease of use, dependencies should not be too frequent, otherwise the primarily character of a hierarchy would be diminished and a consequent graph representation would become considerable. However, such a graph representation has other drawbacks, the user is likely to loose oversight, tree structures are more helpful in structuring the work. ([tmo:TaskDependency](https://w3id.org/semanticdesktop/tmo#TaskDependency))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### Task

The tmo:task is the central entitiey of the tmo. Task can range from vague things to be possibly done in e distant future to concrete things to be done in a precise forseeable manner. It is not unrealisitc to assume that knowledge worker have hundred or more tasks a day.

URI: [tmo:Task](https://w3id.org/semanticdesktop/tmo#Task)

Exact mappings: [legacy_tmo:Task](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#Task)

Broad mappings: [https://w3id.org/semanticdesktop/pimo#Task](https://w3id.org/semanticdesktop/pimo#Task)

![class_task_erd](images/class_task_erd.svg#only-light)![class_task_erd_dark](images/class_task_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[abilityCarrierInvolvement](#slot-abilitycarrierinvolvement)** | <sub>0..\*</sub> | [AbilityCarrierInvolvement](#abilitycarrierinvolvement) | The source gives no description. |
| **[actualCompletion](#slot-actualcompletion)** | <sub>0..1</sub> | string | The source gives no description. |
| **[actualEndTime](#slot-actualendtime)** | <sub>0..1</sub> | datetime | The source gives no description. |
| **[actualStartTime](#slot-actualstarttime)** | <sub>0..1</sub> | datetime | The source gives no description. |
| **[attachment](#slot-attachment)** | <sub>0..\*</sub> | [Attachment](#attachment) | connects a Task with an Attachment object. Attachments are associations of Things. |
| **[contextThread](#slot-contextthread)** | <sub>0..1</sub> | [Resource](#resource) | The source gives no description. |
| **[delegability](#slot-delegability)** | <sub>0..1</sub> | [Delegability](#delegability) | The source gives no description. |
| **[dependency](#slot-dependency)** | <sub>0..\*</sub> | [TaskDependency](#taskdependency) | The source gives no description. |
| **[dueDate](#slot-duedate)** | <sub>0..1</sub> | datetime | The source gives no description. |
| **[importance](#slot-importance)** | <sub>0..1</sub> | [Importance](#importance) | The source gives no description. |
| **[indexPosition](#slot-indexposition)** | <sub>0..1</sub> | string | The source gives no description. |
| **[involvedPersons](#slot-involvedpersons)** | <sub>0..\*</sub> | [PersonInvolvement](#personinvolvement) | The source gives no description. |
| **[lastReviewDate](#slot-lastreviewdate)** | <sub>0..1</sub> | datetime | The source gives no description. |
| **[logEntry](#slot-logentry)** | <sub>0..\*</sub> | [Resource](#resource) | The source gives no description. |
| **[nextReviewIntervall](#slot-nextreviewintervall)** | <sub>0..1</sub> | integer | The source gives no description. |
| **[priority](#slot-priority)** | <sub>0..1</sub> | [Priority](#priority) | The source gives no description. |
| **[subTask](#slot-subtask)** | <sub>0..\*</sub> | [Task](#task) | The source gives no description. |
| **[subTaskOrdering](#slot-subtaskordering)** | <sub>0..1</sub> | [Resource](#resource) | Ordering of the subtasks listed in the tmo:subTasks property of this Task. This is only for ordering/sorting in GUIs, the semantic relation is defined in subTasks, and if this and subTasks differ, subTasks is the correct list. |
| **[superTask](#slot-supertask)** | <sub>0..1</sub> | [Task](#task) | The source gives no description. |
| **[targetCompletion](#slot-targetcompletion)** | <sub>0..1</sub> | string | The source gives no description. |
| **[targetEndTime](#slot-targetendtime)** | <sub>0..1</sub> | datetime | The source gives no description. |
| **[targetStartTime](#slot-targetstarttime)** | <sub>0..1</sub> | datetime | The source gives no description. |
| **[taskDescription](#slot-taskdescription)** | <sub>0..1</sub> | [Resource](#resource) | The task description helps users to understand the goal and the proceeding of a task. It can also describe the context of a task. The task description is composed at minimum of a summary of what is done to reach the goal. The task description is the main source for identifying related information, e.g., suitable patterns. A Task Description can be either an informal, described textual content (?TextualDescription) or it can be a more formally structured representation (àFormalDescription). Technology considerations: Informal descriptions allow for text similarity processing, a formal description allows for applying case based similarity measures. |
| **[taskGoal](#slot-taskgoal)** | <sub>0..\*</sub> | [Resource](#resource) | The source gives no description. |
| **[taskId](#slot-taskid)** | <sub>1..1</sub> | string | The Task Identifier allows a unique identification of a task object within the range of all Nepomuk objects. The Task Identifier is automatically generated during the creation of a task. The generation of identifiers (IDs) is a Nepomuk architecture issue (Wp2000/WP6000). |
| **[taskName](#slot-taskname)** | <sub>0..1</sub> | string | The Task Name helps the user to identify a task in a list. It should be expressive enough to give a meaningful recognition. Details should be written in the description attribute instead. A name attribute is not allowed to contain line breaks. |
| **[taskPrivacyState](#slot-taskprivacystate)** | <sub>0..1</sub> | [TaskPrivacyState](#taskprivacystate) | For the separation between professional and private purpose of a task, this attribute provides with the values "professional/private" a high level separation of privacy in terms of setting distribution rights to other users for the task. This separation may arise as a general Nepomuk issue and may therefore be handled in conjunction with a privacy preserving SSD architecture. |
| **[taskReference](#slot-taskreference)** | <sub>0..1</sub> | [Task](#task) | The source gives no description. |
| **[taskSource](#slot-tasksource)** | <sub>0..1</sub> | [Resource](#resource) | here can be stated from which sources a task was derived. e.g from another task or from an task pattern |
| **[taskState](#slot-taskstate)** | <sub>1..1</sub> | [TaskState](#taskstate) | The task state describes the current state of the task as described in Section 5.2.7. |
| **[taskTransmission](#slot-tasktransmission)** | <sub>0..\*</sub> | [TaskTransmission](#tasktransmission) | The source gives no description. |
| **[urgency](#slot-urgency)** | <sub>0..1</sub> | [Urgency](#urgency) | The source gives no description. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[AbilityCarrierInvolvement](#abilitycarrierinvolvement)** : abilityCarrierTask  <sub>0..1</sub> 
 *  **[Attachment](#attachment)** : attachmentTask  <sub>0..1</sub> 
 *  **[TaskContainer](#taskcontainer)** : containsTask  <sub>0..\*</sub> 
 *  **[TaskDependency](#taskdependency)** : dependencyMemberA  <sub>1..1</sub> 
 *  **[TaskDependency](#taskdependency)** : dependencyMemberB  <sub>1..1</sub> 
 *  **[PersonInvolvement](#personinvolvement)** : involvedPersonTask  <sub>0..1</sub> 
 *  **[Task](#task)** : subTask  <sub>0..\*</sub> 
 *  **[Task](#task)** : superTask  <sub>0..1</sub> 
 *  **[Task](#task)** : taskReference  <sub>0..1</sub> 
 *  **[TaskTransmission](#tasktransmission)** : transmissionTask  <sub>1..1</sub> 




### TaskContainer

The source gives no description.

URI: [tmo:TaskContainer](https://w3id.org/semanticdesktop/tmo#TaskContainer)

Exact mappings: [legacy_tmo:TaskContainer](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#TaskContainer)

Broad mappings: [https://w3id.org/semanticdesktop/pimo#Collection](https://w3id.org/semanticdesktop/pimo#Collection)

![class_taskcontainer_erd](images/class_taskcontainer_erd.svg#only-light)![class_taskcontainer_erd_dark](images/class_taskcontainer_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[containsTask](#slot-containstask)** | <sub>0..\*</sub> | [Task](#task) | The source gives no description. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### TaskDependency

Between the tasks, further dependencies may exist. These dependencies allow for a graph network structure. For ease of use, dependencies should not be too frequent, otherwise the primarily character of a hierarchy would be diminished and a consequent graph representation would become considerable. However, such a graph representation has other drawbacks, the user is likely to loose oversight, tree structures are more helpful in structuring the work.

A dependency relation is characterized by the type of the relation and by an additional description. There are different possibilities for dependency relations between tasks.

URI: [tmo:TaskDependency](https://w3id.org/semanticdesktop/tmo#TaskDependency)

Exact mappings: [legacy_tmo:TaskDependency](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#TaskDependency)

Broad mappings: [https://w3id.org/semanticdesktop/pimo#Association](https://w3id.org/semanticdesktop/pimo#Association)

![class_taskdependency_erd](images/class_taskdependency_erd.svg#only-light)![class_taskdependency_erd_dark](images/class_taskdependency_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[dependencyDescription](#slot-dependencydescription)** | <sub>0..1</sub> | [Resource](#resource) | Endusers can clarify why they created a depedency. |
| **[dependencyMemberA](#slot-dependencymembera)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyMemberB](#slot-dependencymemberb)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyOrderNumber](#slot-dependencyordernumber)** | <sub>1..1</sub> | integer | The source gives no description. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [PredecessorSuccessorDependency](#predecessorsuccessordependency) - The PredecessorSuccessorDependency enables a directed relation between task. By means of the concrete sublcasses one can further distinguish from which point of view this relation is created.
 * [SuperSubTaskDependency](#supersubtaskdependency) - By means of the SuperSubTaskDependency one can further describe the subtask-supertask relation .e.g by an descriptin. This enables an n-ary relation between subtask and supertask.
 * [UndirectedDependency](#undirecteddependency) - A symmetric relations between task.

#### Referenced by:

 *  **[Task](#task)** : dependency  <sub>0..\*</sub> 




### TaskPrivacyState

Privacy Status serves for the separation between a professional and a private purpose of a task. This attribute provides with the values "professional/private" a high-level separation of privacy in terms of setting distribution and access
rights to other users for the task.
This separation may arise as a general Nepomuk issue and may therefore be handled in conjunction with a privacy preserving SSD architecture.

URI: [tmo:TaskPrivacyState](https://w3id.org/semanticdesktop/tmo#TaskPrivacyState)

Exact mappings: [legacy_tmo:TaskPrivacyState](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#TaskPrivacyState)

![class_taskprivacystate_erd](images/class_taskprivacystate_erd.svg#only-light)![class_taskprivacystate_erd_dark](images/class_taskprivacystate_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [StateTypeRole](#statetyperole) - StateTypeRole is an abstract class which subsumes various other classes which represent "states" or roles e.g. in role based modelling conpetualisations. ([tmo:StateTypeRole](https://w3id.org/semanticdesktop/tmo#StateTypeRole))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[Task](#task)** : taskPrivacyState  <sub>0..1</sub> 




### TaskState

The task state property allows tracking a task during its lifecycle. Initially the state is just "created". 
The TaskState class was modeled so that for each state can be set which the typical prior and posterior states are. This has the advantage that e.g. a UI can retrieve the allowed states at runtime from the ontology; rather can having this potentially changing knowledge hard coded. But the prior and posterior states are only defaults; the human user is always free to change the state.

URI: [tmo:TaskState](https://w3id.org/semanticdesktop/tmo#TaskState)

Exact mappings: [legacy_tmo:TaskState](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#TaskState)

![class_taskstate_erd](images/class_taskstate_erd.svg#only-light)![class_taskstate_erd_dark](images/class_taskstate_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[taskStateChangesFrom](#slot-taskstatechangesfrom)** | <sub>0..1</sub> | [TaskState](#taskstate) | The source gives no description. |
| **[taskStateChangesTo](#slot-taskstatechangesto)** | <sub>0..1</sub> | [TaskState](#taskstate) | The source gives no description. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [StateTypeRole](#statetyperole) - StateTypeRole is an abstract class which subsumes various other classes which represent "states" or roles e.g. in role based modelling conpetualisations. ([tmo:StateTypeRole](https://w3id.org/semanticdesktop/tmo#StateTypeRole))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[Task](#task)** : taskState  <sub>1..1</sub> 
 *  **[TaskState](#taskstate)** : taskStateChangesFrom  <sub>0..1</sub> 
 *  **[TaskState](#taskstate)** : taskStateChangesTo  <sub>0..1</sub> 




### TaskTransmission

On the SSD, tasks are not restricted to one person and may cross from
the PTM of one person to the PTM of another. With transmission, we
refer to the process of sending a task – from one person (sender) to one
or more other persons (receiver(s)) (see Section 5.2.1.3 Task
Transmission). Task delegation and task transfer are two special kinds of
task transmission which are described at the end of this section. In
addition, the collaborative task is realized by task transmission.
For the process of sending a task, some information is required. This
information is also modelled in the task ontology. This information is still
useful after the process of sending a task was completed. Task Delegation is a process where the sender of the task restricts the
access rights of the receiver. This includes the right to distribute further
this task and additionally the obligation to give feedback to the sender.
The person that receives a task by delegation usually has not the full
control about the task. The attributes described in the following section
have the purpose to enable such "access rights". The receiver will also
probably have obligations regarding what to report to whom at which
time.
In contrast, the simplest case is that all rights are granted to the receiver
and there is no feedback desired by the sender. What to do with the task
may be apparent by the organization context, or it may be left to the
receiver. This is like sending an email – but with the advantage that the
information is transferred in the "task space" of the participating persons.

URI: [tmo:TaskTransmission](https://w3id.org/semanticdesktop/tmo#TaskTransmission)

Exact mappings: [legacy_tmo:TaskTransmission](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#TaskTransmission)

![class_tasktransmission_erd](images/class_tasktransmission_erd.svg#only-light)![class_tasktransmission_erd_dark](images/class_tasktransmission_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[receiveDateTime](#slot-receivedatetime)** | <sub>0..1</sub> | datetime | The source gives no description. |
| **[sendDateTime](#slot-senddatetime)** | <sub>0..1</sub> | datetime | The source gives no description. |
| **[transmissionFrom](#slot-transmissionfrom)** | <sub>1..1</sub> | [Resource](#resource) | The source gives no description. |
| **[transmissionState](#slot-transmissionstate)** | <sub>1..1</sub> | [TransmissionState](#transmissionstate) | The source gives no description. |
| **[transmissionTask](#slot-transmissiontask)** | <sub>1..1</sub> | [Task](#task) | The source gives no description. |
| **[transmissionTo](#slot-transmissionto)** | <sub>1..1</sub> | [Resource](#resource) | The source gives no description. |
| **[transmissionType](#slot-transmissiontype)** | <sub>1..1</sub> | [TransmissionType](#transmissiontype) | The source gives no description. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[Task](#task)** : taskTransmission  <sub>0..\*</sub> 




### TransmissionState

States a task can go through during transmission of an task.

URI: [tmo:TransmissionState](https://w3id.org/semanticdesktop/tmo#TransmissionState)

Exact mappings: [legacy_tmo:TransmissionState](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#TransmissionState)

![class_transmissionstate_erd](images/class_transmissionstate_erd.svg#only-light)![class_transmissionstate_erd_dark](images/class_transmissionstate_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[transmissionStateChangesFrom](#slot-transmissionstatechangesfrom)** | <sub>0..1</sub> | [TransmissionState](#transmissionstate) | The source gives no description. |
| **[transmissionStateChangesTo](#slot-transmissionstatechangesto)** | <sub>0..1</sub> | [TransmissionState](#transmissionstate) | The source gives no description. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [StateTypeRole](#statetyperole) - StateTypeRole is an abstract class which subsumes various other classes which represent "states" or roles e.g. in role based modelling conpetualisations. ([tmo:StateTypeRole](https://w3id.org/semanticdesktop/tmo#StateTypeRole))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[TaskTransmission](#tasktransmission)** : transmissionState  <sub>1..1</sub> 
 *  **[TransmissionState](#transmissionstate)** : transmissionStateChangesFrom  <sub>0..1</sub> 
 *  **[TransmissionState](#transmissionstate)** : transmissionStateChangesTo  <sub>0..1</sub> 




### TransmissionType

By means of the TransmissionType one can distinguish several different types which might imply a different business logic. e.g. delegation can mean that the results of the task fulfillment care to be reported back to the sender of the task.

URI: [tmo:TransmissionType](https://w3id.org/semanticdesktop/tmo#TransmissionType)

Exact mappings: [legacy_tmo:TransmissionType](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#TransmissionType)

![class_transmissiontype_erd](images/class_transmissiontype_erd.svg#only-light)![class_transmissiontype_erd_dark](images/class_transmissiontype_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [StateTypeRole](#statetyperole) - StateTypeRole is an abstract class which subsumes various other classes which represent "states" or roles e.g. in role based modelling conpetualisations. ([tmo:StateTypeRole](https://w3id.org/semanticdesktop/tmo#StateTypeRole))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[TaskTransmission](#tasktransmission)** : transmissionType  <sub>1..1</sub> 




### UndirectedDependency

A symmetric relations between task.

URI: [tmo:UndirectedDependency](https://w3id.org/semanticdesktop/tmo#UndirectedDependency)

Exact mappings: [legacy_tmo:UndirectedDependency](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#UndirectedDependency)

![class_undirecteddependency_erd](images/class_undirecteddependency_erd.svg#only-light)![class_undirecteddependency_erd_dark](images/class_undirecteddependency_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[TaskDependency](#taskdependency)** |  |  |  |
| **[dependencyDescription](#slot-dependencydescription)** | <sub>0..1</sub> | [Resource](#resource) | Endusers can clarify why they created a depedency. |
| **[dependencyMemberA](#slot-dependencymembera)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyMemberB](#slot-dependencymemberb)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyOrderNumber](#slot-dependencyordernumber)** | <sub>1..1</sub> | integer | The source gives no description. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [TaskDependency](#taskdependency) - Between the tasks, further dependencies may exist. These dependencies allow for a graph network structure. For ease of use, dependencies should not be too frequent, otherwise the primarily character of a hierarchy would be diminished and a consequent graph representation would become considerable. However, such a graph representation has other drawbacks, the user is likely to loose oversight, tree structures are more helpful in structuring the work. ([tmo:TaskDependency](https://w3id.org/semanticdesktop/tmo#TaskDependency))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [AssociationDependency](#associationdependency) - The source gives no description.
 * [Interdependence](#interdependence) - The source gives no description.
 * [SimilarityDependence](#similaritydependence) - The source gives no description.




### Urgency

The source gives no description.

URI: [tmo:Urgency](https://w3id.org/semanticdesktop/tmo#Urgency)

Exact mappings: [legacy_tmo:Urgency](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#Urgency)

![class_urgency_erd](images/class_urgency_erd.svg#only-light)![class_urgency_erd_dark](images/class_urgency_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [StateTypeRole](#statetyperole) - StateTypeRole is an abstract class which subsumes various other classes which represent "states" or roles e.g. in role based modelling conpetualisations. ([tmo:StateTypeRole](https://w3id.org/semanticdesktop/tmo#StateTypeRole))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[Task](#task)** : urgency  <sub>0..1</sub> 




### AbilityCarrierRoleEnum

Individuals of the class AbilityCarrierRole.

URI: [tmo:AbilityCarrierRoleEnum](https://w3id.org/semanticdesktop/tmo#AbilityCarrierRoleEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| TMO_Instance_AbilityCarrierRole_Requested | tmo:TMO_Instance_AbilityCarrierRole_Requested | The source gives no description. |
| TMO_Instance_AbilityCarrierRole_Required | tmo:TMO_Instance_AbilityCarrierRole_Required | The source gives no description. |
| TMO_Instance_AbilityCarrierRole_Used | tmo:TMO_Instance_AbilityCarrierRole_Used | The source gives no description. |

### AttachmentRoleEnum

Individuals of the class AttachmentRole.

URI: [tmo:AttachmentRoleEnum](https://w3id.org/semanticdesktop/tmo#AttachmentRoleEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| TMO_Instance_AttachmentRole_Desired_Requested | tmo:TMO_Instance_AttachmentRole_Desired_Requested | The source gives no description. |
| TMO_Instance_AttachmentRole_Related | tmo:TMO_Instance_AttachmentRole_Related | The source gives no description. |
| TMO_Instance_AttachmentRole_Required | tmo:TMO_Instance_AttachmentRole_Required | The source gives no description. |
| TMO_Instance_AttachmentRole_Used | tmo:TMO_Instance_AttachmentRole_Used | The source gives no description. |

### DelegabilityEnum

Individuals of the class Delegability.

URI: [tmo:DelegabilityEnum](https://w3id.org/semanticdesktop/tmo#DelegabilityEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| TMO_Instance_Delegability_High | tmo:TMO_Instance_Delegability_High | The source gives no description. |
| TMO_Instance_Delegability_Low | tmo:TMO_Instance_Delegability_Low | The source gives no description. |
| TMO_Instance_Delegability_Medium | tmo:TMO_Instance_Delegability_Medium | The source gives no description. |
| TMO_Instance_Delegability_Never | tmo:TMO_Instance_Delegability_Never | The source gives no description. |
| TMO_Instance_Delegability_Unrestricted | tmo:TMO_Instance_Delegability_Unrestricted | The source gives no description. |

### ImportanceEnum

Individuals of the class Importance.

URI: [tmo:ImportanceEnum](https://w3id.org/semanticdesktop/tmo#ImportanceEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| TMO_Instance_Importance_01 | tmo:TMO_Instance_Importance_01 | The source gives no description. |
| TMO_Instance_Importance_02 | tmo:TMO_Instance_Importance_02 | The source gives no description. |
| TMO_Instance_Importance_03 | tmo:TMO_Instance_Importance_03 | The source gives no description. |
| TMO_Instance_Importance_04 | tmo:TMO_Instance_Importance_04 | The source gives no description. |
| TMO_Instance_Importance_05 | tmo:TMO_Instance_Importance_05 | The source gives no description. |
| TMO_Instance_Importance_06 | tmo:TMO_Instance_Importance_06 | The source gives no description. |
| TMO_Instance_Importance_07 | tmo:TMO_Instance_Importance_07 | The source gives no description. |
| TMO_Instance_Importance_08 | tmo:TMO_Instance_Importance_08 | The source gives no description. |
| TMO_Instance_Importance_09 | tmo:TMO_Instance_Importance_09 | The source gives no description. |
| TMO_Instance_Importance_10 | tmo:TMO_Instance_Importance_10 | The source gives no description. |

### PersonInvolvementRoleEnum

Individuals of the class PersonInvolvementRole.

URI: [tmo:PersonInvolvementRoleEnum](https://w3id.org/semanticdesktop/tmo#PersonInvolvementRoleEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| TMO_Instance_PersonInvolvementRole_Analyst | tmo:TMO_Instance_PersonInvolvementRole_Analyst | The source gives no description. |
| TMO_Instance_PersonInvolvementRole_Co-worker | tmo:TMO_Instance_PersonInvolvementRole_Co-worker | The source gives no description. |
| TMO_Instance_PersonInvolvementRole_Collaborator | tmo:TMO_Instance_PersonInvolvementRole_Collaborator | The source gives no description. |
| TMO_Instance_PersonInvolvementRole_Controller | tmo:TMO_Instance_PersonInvolvementRole_Controller | The source gives no description. |
| TMO_Instance_PersonInvolvementRole_Creator | tmo:TMO_Instance_PersonInvolvementRole_Creator | The source gives no description. |
| TMO_Instance_PersonInvolvementRole_Delegate | tmo:TMO_Instance_PersonInvolvementRole_Delegate | The source gives no description. |
| TMO_Instance_PersonInvolvementRole_Executor | tmo:TMO_Instance_PersonInvolvementRole_Executor | The source gives no description. |
| TMO_Instance_PersonInvolvementRole_ExternalObserver | tmo:TMO_Instance_PersonInvolvementRole_ExternalObserver | The source gives no description. |
| TMO_Instance_PersonInvolvementRole_Initiator | tmo:TMO_Instance_PersonInvolvementRole_Initiator | The source gives no description. |
| TMO_Instance_PersonInvolvementRole_InternalObserver | tmo:TMO_Instance_PersonInvolvementRole_InternalObserver | The source gives no description. |
| TMO_Instance_PersonInvolvementRole_Involved | tmo:TMO_Instance_PersonInvolvementRole_Involved | The source gives no description. |
| TMO_Instance_PersonInvolvementRole_Observer | tmo:TMO_Instance_PersonInvolvementRole_Observer | The source gives no description. |
| TMO_Instance_PersonInvolvementRole_Owner | tmo:TMO_Instance_PersonInvolvementRole_Owner | The source gives no description. |
| TMO_Instance_PersonInvolvementRole_Receiver | tmo:TMO_Instance_PersonInvolvementRole_Receiver | The source gives no description. |
| TMO_Instance_PersonInvolvementRole_Related | tmo:TMO_Instance_PersonInvolvementRole_Related | The source gives no description. |
| TMO_Instance_PersonInvolvementRole_Reviewer | tmo:TMO_Instance_PersonInvolvementRole_Reviewer | The source gives no description. |
| TMO_Instance_PersonInvolvementRole_Suggested | tmo:TMO_Instance_PersonInvolvementRole_Suggested | The source gives no description. |

### PriorityEnum

Individuals of the class Priority.

URI: [tmo:PriorityEnum](https://w3id.org/semanticdesktop/tmo#PriorityEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| TMO_Instance_Priority_High | tmo:TMO_Instance_Priority_High | The source gives no description. |
| TMO_Instance_Priority_Low | tmo:TMO_Instance_Priority_Low | The source gives no description. |
| TMO_Instance_Priority_Medium | tmo:TMO_Instance_Priority_Medium | The source gives no description. |

### TaskContainerEnum

Individuals of the class TaskContainer.

URI: [tmo:TaskContainerEnum](https://w3id.org/semanticdesktop/tmo#TaskContainerEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| TMO_Instance_TaskContainer_activetasks | tmo:TMO_Instance_TaskContainer_activetasks | The source gives no description. |
| TMO_Instance_TaskContainer_archive | tmo:TMO_Instance_TaskContainer_archive | The source gives no description. |
| TMO_Instance_TaskContainer_inbox | tmo:TMO_Instance_TaskContainer_inbox | The source gives no description. |
| TMO_Instance_TaskContainer_outbox | tmo:TMO_Instance_TaskContainer_outbox | The source gives no description. |
| TMO_Instance_TaskContainer_trashtasks | tmo:TMO_Instance_TaskContainer_trashtasks | The source gives no description. |

### TaskPrivacyStateEnum

Individuals of the class TaskPrivacyState.

URI: [tmo:TaskPrivacyStateEnum](https://w3id.org/semanticdesktop/tmo#TaskPrivacyStateEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| TMO_Instance_TaskPrivacy_Private | tmo:TMO_Instance_TaskPrivacy_Private | The source gives no description. |
| TMO_Instance_TaskPrivacy_Professional | tmo:TMO_Instance_TaskPrivacy_Professional | The source gives no description. |

### TaskStateEnum

Individuals of the class TaskState.

URI: [tmo:TaskStateEnum](https://w3id.org/semanticdesktop/tmo#TaskStateEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| TMO_Instance_TaskState_Archived | tmo:TMO_Instance_TaskState_Archived | The source gives no description. |
| TMO_Instance_TaskState_Completed | tmo:TMO_Instance_TaskState_Completed | The source gives no description. |
| TMO_Instance_TaskState_Deleted | tmo:TMO_Instance_TaskState_Deleted | The source gives no description. |
| TMO_Instance_TaskState_Finalized | tmo:TMO_Instance_TaskState_Finalized | The source gives no description. |
| TMO_Instance_TaskState_New | tmo:TMO_Instance_TaskState_New | The source gives no description. |
| TMO_Instance_TaskState_Running | tmo:TMO_Instance_TaskState_Running | The source gives no description. |
| TMO_Instance_TaskState_Suspended | tmo:TMO_Instance_TaskState_Suspended | The source gives no description. |
| TMO_Instance_TaskState_Terminated | tmo:TMO_Instance_TaskState_Terminated | The source gives no description. |

### TransmissionStateEnum

Individuals of the class TransmissionState.

URI: [tmo:TransmissionStateEnum](https://w3id.org/semanticdesktop/tmo#TransmissionStateEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| TMO_Instance_TransmissionState_Accepted_NotTransmitted | tmo:TMO_Instance_TransmissionState_Accepted_NotTransmitted | The source gives no description. |
| TMO_Instance_TransmissionState_Accepted_Transmitted | tmo:TMO_Instance_TransmissionState_Accepted_Transmitted | The source gives no description. |
| TMO_Instance_TransmissionState_NotTransmitted | tmo:TMO_Instance_TransmissionState_NotTransmitted | The source gives no description. |
| TMO_Instance_TransmissionState_Rejected_NotTransmitted | tmo:TMO_Instance_TransmissionState_Rejected_NotTransmitted | The source gives no description. |
| TMO_Instance_TransmissionState_Rejected_Transmitted | tmo:TMO_Instance_TransmissionState_Rejected_Transmitted | The source gives no description. |
| TMO_Instance_TransmissionState_Transmitted | tmo:TMO_Instance_TransmissionState_Transmitted | The source gives no description. |

### TransmissionTypeEnum

Individuals of the class TransmissionType.

URI: [tmo:TransmissionTypeEnum](https://w3id.org/semanticdesktop/tmo#TransmissionTypeEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| TMO_Instance_TransmissionType_Delegation | tmo:TMO_Instance_TransmissionType_Delegation | The source gives no description. |
| TMO_Instance_TransmissionType_Join | tmo:TMO_Instance_TransmissionType_Join | The source gives no description. |
| TMO_Instance_TransmissionType_Transfer | tmo:TMO_Instance_TransmissionType_Transfer | The source gives no description. |

### UrgencyEnum

Individuals of the class Urgency.

URI: [tmo:UrgencyEnum](https://w3id.org/semanticdesktop/tmo#UrgencyEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| TMO_Instance_Urgency_01 | tmo:TMO_Instance_Urgency_01 | The source gives no description. |
| TMO_Instance_Urgency_02 | tmo:TMO_Instance_Urgency_02 | The source gives no description. |
| TMO_Instance_Urgency_03 | tmo:TMO_Instance_Urgency_03 | The source gives no description. |
| TMO_Instance_Urgency_04 | tmo:TMO_Instance_Urgency_04 | The source gives no description. |
| TMO_Instance_Urgency_05 | tmo:TMO_Instance_Urgency_05 | The source gives no description. |
| TMO_Instance_Urgency_06 | tmo:TMO_Instance_Urgency_06 | The source gives no description. |
| TMO_Instance_Urgency_07 | tmo:TMO_Instance_Urgency_07 | The source gives no description. |
| TMO_Instance_Urgency_08 | tmo:TMO_Instance_Urgency_08 | The source gives no description. |
| TMO_Instance_Urgency_09 | tmo:TMO_Instance_Urgency_09 | The source gives no description. |
| TMO_Instance_Urgency_10 | tmo:TMO_Instance_Urgency_10 | The source gives no description. |

## Slots


### Semantic Desktop base

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="slot-id"></a>**id**<br/>Identifier of a resource.<br/>URI: [base:id](https://w3id.org/semanticdesktop/base#id) | <sub>1..1</sub><br/>uriorcurie | [AbilityCarrier](#abilitycarrier), [AbilityCarrierInvolvement](#abilitycarrierinvolvement), [AbilityCarrierRole](#abilitycarrierrole), [AgentAbilityCarrier](#agentabilitycarrier), [AssociationDependency](#associationdependency), [Attachment](#attachment), [AttachmentRole](#attachmentrole), [Delegability](#delegability), [Importance](#importance), [Interdependence](#interdependence), [PersonInvolvement](#personinvolvement), [PersonInvolvementRole](#personinvolvementrole), [PredecessorDependency](#predecessordependency), [PredecessorSuccessorDependency](#predecessorsuccessordependency), [Priority](#priority), [Resource](#resource), [Role](#role), [SimilarityDependence](#similaritydependence), [Skill](#skill), [StateTypeRole](#statetyperole), [SuccessorDependency](#successordependency), [SuperSubTaskDependency](#supersubtaskdependency), [Task](#task), [TaskContainer](#taskcontainer), [TaskDependency](#taskdependency), [TaskPrivacyState](#taskprivacystate), [TaskState](#taskstate), [TaskTransmission](#tasktransmission), [TransmissionState](#transmissionstate), [TransmissionType](#transmissiontype), [UndirectedDependency](#undirecteddependency), [Urgency](#urgency) |

### TMO vocabulary

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="slot-abilitycarrier"></a>**abilityCarrier**<br/>The source gives no description.<br/>URI: [tmo:abilityCarrier](https://w3id.org/semanticdesktop/tmo#abilityCarrier)<br/>Exact mappings: [legacy_tmo:abilityCarrier](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#abilityCarrier)<br/>Broad mappings: [https://w3id.org/semanticdesktop/pimo#associationMember](https://w3id.org/semanticdesktop/pimo#associationMember) | <sub>1..1</sub><br/>[AbilityCarrier](#abilitycarrier) | [AbilityCarrierInvolvement](#abilitycarrierinvolvement) |
| <a id="slot-abilitycarrierinvolvement"></a>**abilityCarrierInvolvement**<br/>The source gives no description.<br/>URI: [tmo:abilityCarrierInvolvement](https://w3id.org/semanticdesktop/tmo#abilityCarrierInvolvement)<br/>Exact mappings: [legacy_tmo:abilityCarrierInvolvement](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#abilityCarrierInvolvement) | <sub>0..\*</sub><br/>[AbilityCarrierInvolvement](#abilitycarrierinvolvement) | [Task](#task) |
| <a id="slot-abilitycarrierrole"></a>**abilityCarrierRole**<br/>The source gives no description.<br/>URI: [tmo:abilityCarrierRole](https://w3id.org/semanticdesktop/tmo#abilityCarrierRole)<br/>Exact mappings: [legacy_tmo:abilityCarrierRole](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#abilityCarrierRole) | <sub>1..1</sub><br/>[AbilityCarrierRole](#abilitycarrierrole) | [AbilityCarrierInvolvement](#abilitycarrierinvolvement) |
| <a id="slot-abilitycarriertask"></a>**abilityCarrierTask**<br/>The source gives no description.<br/>URI: [tmo:abilityCarrierTask](https://w3id.org/semanticdesktop/tmo#abilityCarrierTask)<br/>Exact mappings: [legacy_tmo:abilityCarrierTask](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#abilityCarrierTask)<br/>Broad mappings: [https://w3id.org/semanticdesktop/pimo#associationMember](https://w3id.org/semanticdesktop/pimo#associationMember) | <sub>0..1</sub><br/>[Task](#task) | [AbilityCarrierInvolvement](#abilitycarrierinvolvement) |
| <a id="slot-actualcompletion"></a>**actualCompletion**<br/>The source gives no description.<br/>URI: [tmo:actualCompletion](https://w3id.org/semanticdesktop/tmo#actualCompletion)<br/>Exact mappings: [legacy_tmo:actualCompletion](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#actualCompletion) | <sub>0..1</sub><br/>string | [Task](#task) |
| <a id="slot-actualendtime"></a>**actualEndTime**<br/>The source gives no description.<br/>URI: [tmo:actualEndTime](https://w3id.org/semanticdesktop/tmo#actualEndTime)<br/>Exact mappings: [legacy_tmo:actualEndTime](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#actualEndTime) | <sub>0..1</sub><br/>datetime | [Task](#task) |
| <a id="slot-actualstarttime"></a>**actualStartTime**<br/>The source gives no description.<br/>URI: [tmo:actualStartTime](https://w3id.org/semanticdesktop/tmo#actualStartTime)<br/>Exact mappings: [legacy_tmo:actualStartTime](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#actualStartTime) | <sub>0..1</sub><br/>datetime | [Task](#task) |
| <a id="slot-actualtime"></a>**actualTime**<br/>The source gives no description.<br/>URI: [tmo:actualTime](https://w3id.org/semanticdesktop/tmo#actualTime)<br/>Exact mappings: [legacy_tmo:actualTime](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#actualTime) | <sub>0..1</sub><br/>datetime |  |
| <a id="slot-attachment"></a>**attachment**<br/>connects a Task with an Attachment object. Attachments are associations of Things.<br/>URI: [tmo:attachment](https://w3id.org/semanticdesktop/tmo#attachment)<br/>Exact mappings: [legacy_tmo:attachment](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#attachment) | <sub>0..\*</sub><br/>[Attachment](#attachment) | [Task](#task) |
| <a id="slot-attachmentreference"></a>**attachmentReference**<br/>The source gives no description.<br/>URI: [tmo:attachmentReference](https://w3id.org/semanticdesktop/tmo#attachmentReference)<br/>Exact mappings: [legacy_tmo:attachmentReference](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#attachmentReference)<br/>Broad mappings: [https://w3id.org/semanticdesktop/pimo#associationMember](https://w3id.org/semanticdesktop/pimo#associationMember) | <sub>1..1</sub><br/>[Resource](#resource) | [Attachment](#attachment) |
| <a id="slot-attachmentrole"></a>**attachmentRole**<br/>The source gives no description.<br/>URI: [tmo:attachmentRole](https://w3id.org/semanticdesktop/tmo#attachmentRole)<br/>Exact mappings: [legacy_tmo:attachmentRole](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#attachmentRole) | <sub>0..1</sub><br/>[AttachmentRole](#attachmentrole) | [Attachment](#attachment) |
| <a id="slot-attachmenttask"></a>**attachmentTask**<br/>Inverse of attachment, connects an Attachment Association to the associated Task. Is required for every instance of Attachment.<br/>URI: [tmo:attachmentTask](https://w3id.org/semanticdesktop/tmo#attachmentTask)<br/>Exact mappings: [legacy_tmo:attachmentTask](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#attachmentTask)<br/>Broad mappings: [https://w3id.org/semanticdesktop/pimo#associationMember](https://w3id.org/semanticdesktop/pimo#associationMember) | <sub>0..1</sub><br/>[Task](#task) | [Attachment](#attachment) |
| <a id="slot-containstask"></a>**containsTask**<br/>The source gives no description.<br/>URI: [tmo:containsTask](https://w3id.org/semanticdesktop/tmo#containsTask)<br/>Exact mappings: [legacy_tmo:containsTask](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#containsTask)<br/>Broad mappings: [https://w3id.org/semanticdesktop/pimo#hasPart](https://w3id.org/semanticdesktop/pimo#hasPart) | <sub>0..\*</sub><br/>[Task](#task) | [TaskContainer](#taskcontainer) |
| <a id="slot-contexttask"></a>**contextTask**<br/>The source gives no description.<br/>URI: [tmo:contextTask](https://w3id.org/semanticdesktop/tmo#contextTask)<br/>Exact mappings: [legacy_tmo:contextTask](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#contextTask) | <sub>0..1</sub><br/>[Task](#task) |  |
| <a id="slot-contextthread"></a>**contextThread**<br/>The source gives no description.<br/>URI: [tmo:contextThread](https://w3id.org/semanticdesktop/tmo#contextThread)<br/>Exact mappings: [legacy_tmo:contextThread](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#contextThread) | <sub>0..1</sub><br/>[Resource](#resource) | [Task](#task) |
| <a id="slot-createdby"></a>**createdBy**<br/>The source gives no description.<br/>URI: [tmo:createdBy](https://w3id.org/semanticdesktop/tmo#createdBy)<br/>Exact mappings: [legacy_tmo:createdBy](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#createdBy) | <sub>0..1</sub><br/>[Resource](#resource) | [Attachment](#attachment) |
| <a id="slot-datetime"></a>**dateTime**<br/>dateTime subsumes various properties with Range XMLSchema:dateTime. If possible they are further grouped by "abstract" properties.<br/>URI: [tmo:dateTime](https://w3id.org/semanticdesktop/tmo#dateTime)<br/>Exact mappings: [legacy_tmo:dateTime](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#dateTime) | <sub>0..1</sub><br/>datetime |  |
| <a id="slot-delegability"></a>**delegability**<br/>The source gives no description.<br/>URI: [tmo:delegability](https://w3id.org/semanticdesktop/tmo#delegability)<br/>Exact mappings: [legacy_tmo:delegability](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#delegability) | <sub>0..1</sub><br/>[Delegability](#delegability) | [Task](#task) |
| <a id="slot-dependency"></a>**dependency**<br/>The source gives no description.<br/>URI: [tmo:dependency](https://w3id.org/semanticdesktop/tmo#dependency)<br/>Exact mappings: [legacy_tmo:dependency](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#dependency) | <sub>0..\*</sub><br/>[TaskDependency](#taskdependency) | [Task](#task) |
| <a id="slot-dependencydescription"></a>**dependencyDescription**<br/>Endusers can clarify why they created a depedency.<br/>URI: [tmo:dependencyDescription](https://w3id.org/semanticdesktop/tmo#dependencyDescription)<br/>Exact mappings: [legacy_tmo:dependencyDescription](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#dependencyDescription)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nao#description](https://w3id.org/semanticdesktop/nao#description) | <sub>0..1</sub><br/>[Resource](#resource) | [AssociationDependency](#associationdependency), [Interdependence](#interdependence), [PredecessorDependency](#predecessordependency), [PredecessorSuccessorDependency](#predecessorsuccessordependency), [SimilarityDependence](#similaritydependence), [SuccessorDependency](#successordependency), [SuperSubTaskDependency](#supersubtaskdependency), [TaskDependency](#taskdependency), [UndirectedDependency](#undirecteddependency) |
| <a id="slot-dependencymembera"></a>**dependencyMemberA**<br/>The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed)<br/>URI: [tmo:dependencyMemberA](https://w3id.org/semanticdesktop/tmo#dependencyMemberA)<br/>Exact mappings: [legacy_tmo:dependencyMemberA](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#dependencyMemberA)<br/>Broad mappings: [https://w3id.org/semanticdesktop/pimo#associationMember](https://w3id.org/semanticdesktop/pimo#associationMember) | <sub>1..1</sub><br/>[Task](#task) | [AssociationDependency](#associationdependency), [Interdependence](#interdependence), [PredecessorDependency](#predecessordependency), [PredecessorSuccessorDependency](#predecessorsuccessordependency), [SimilarityDependence](#similaritydependence), [SuccessorDependency](#successordependency), [SuperSubTaskDependency](#supersubtaskdependency), [TaskDependency](#taskdependency), [UndirectedDependency](#undirecteddependency) |
| <a id="slot-dependencymemberb"></a>**dependencyMemberB**<br/>The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed)<br/>URI: [tmo:dependencyMemberB](https://w3id.org/semanticdesktop/tmo#dependencyMemberB)<br/>Exact mappings: [legacy_tmo:dependencyMemberB](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#dependencyMemberB)<br/>Broad mappings: [https://w3id.org/semanticdesktop/pimo#associationMember](https://w3id.org/semanticdesktop/pimo#associationMember) | <sub>1..1</sub><br/>[Task](#task) | [AssociationDependency](#associationdependency), [Interdependence](#interdependence), [PredecessorDependency](#predecessordependency), [PredecessorSuccessorDependency](#predecessorsuccessordependency), [SimilarityDependence](#similaritydependence), [SuccessorDependency](#successordependency), [SuperSubTaskDependency](#supersubtaskdependency), [TaskDependency](#taskdependency), [UndirectedDependency](#undirecteddependency) |
| <a id="slot-dependencyordernumber"></a>**dependencyOrderNumber**<br/>The source gives no description.<br/>URI: [tmo:dependencyOrderNumber](https://w3id.org/semanticdesktop/tmo#dependencyOrderNumber)<br/>Exact mappings: [legacy_tmo:dependencyOrderNumber](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#dependencyOrderNumber) | <sub>1..1</sub><br/>integer | [AssociationDependency](#associationdependency), [Interdependence](#interdependence), [PredecessorDependency](#predecessordependency), [PredecessorSuccessorDependency](#predecessorsuccessordependency), [SimilarityDependence](#similaritydependence), [SuccessorDependency](#successordependency), [SuperSubTaskDependency](#supersubtaskdependency), [TaskDependency](#taskdependency), [UndirectedDependency](#undirecteddependency) |
| <a id="slot-dependencytype"></a>**dependencyType**<br/>The source gives no description.<br/>URI: [tmo:dependencyType](https://w3id.org/semanticdesktop/tmo#dependencyType)<br/>Exact mappings: [legacy_tmo:dependencyType](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#dependencyType) | <sub>1..1</sub><br/>[Resource](#resource) |  |
| <a id="slot-duedate"></a>**dueDate**<br/>The source gives no description.<br/>URI: [tmo:dueDate](https://w3id.org/semanticdesktop/tmo#dueDate)<br/>Exact mappings: [legacy_tmo:dueDate](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#dueDate)<br/>Broad mappings: [https://w3id.org/semanticdesktop/pimo#taskDueTime](https://w3id.org/semanticdesktop/pimo#taskDueTime) | <sub>0..1</sub><br/>datetime | [Task](#task) |
| <a id="slot-endtime"></a>**endTime**<br/>The source gives no description.<br/>URI: [tmo:endTime](https://w3id.org/semanticdesktop/tmo#endTime)<br/>Exact mappings: [legacy_tmo:endTime](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#endTime) | <sub>0..1</sub><br/>datetime |  |
| <a id="slot-importance"></a>**importance**<br/>The source gives no description.<br/>URI: [tmo:importance](https://w3id.org/semanticdesktop/tmo#importance)<br/>Exact mappings: [legacy_tmo:importance](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#importance) | <sub>0..1</sub><br/>[Importance](#importance) | [Task](#task) |
| <a id="slot-indexposition"></a>**indexPosition**<br/>The source gives no description.<br/>URI: [tmo:indexPosition](https://w3id.org/semanticdesktop/tmo#indexPosition)<br/>Exact mappings: [legacy_tmo:indexPosition](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#indexPosition) | <sub>0..1</sub><br/>string | [Task](#task) |
| <a id="slot-involvedperson"></a>**involvedPerson**<br/>The source gives no description.<br/>URI: [tmo:involvedPerson](https://w3id.org/semanticdesktop/tmo#involvedPerson)<br/>Exact mappings: [legacy_tmo:involvedPerson](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#involvedPerson)<br/>Broad mappings: [https://w3id.org/semanticdesktop/pimo#associationMember](https://w3id.org/semanticdesktop/pimo#associationMember) | <sub>1..1</sub><br/>[Resource](#resource) | [PersonInvolvement](#personinvolvement) |
| <a id="slot-involvedpersonrole"></a>**involvedPersonRole**<br/>The source gives no description.<br/>URI: [tmo:involvedPersonRole](https://w3id.org/semanticdesktop/tmo#involvedPersonRole)<br/>Exact mappings: [legacy_tmo:involvedPersonRole](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#involvedPersonRole) | <sub>1..1</sub><br/>[PersonInvolvementRole](#personinvolvementrole) | [PersonInvolvement](#personinvolvement) |
| <a id="slot-involvedpersontask"></a>**involvedPersonTask**<br/>The source gives no description.<br/>URI: [tmo:involvedPersonTask](https://w3id.org/semanticdesktop/tmo#involvedPersonTask)<br/>Exact mappings: [legacy_tmo:involvedPersonTask](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#involvedPersonTask)<br/>Broad mappings: [https://w3id.org/semanticdesktop/pimo#associationMember](https://w3id.org/semanticdesktop/pimo#associationMember) | <sub>0..1</sub><br/>[Task](#task) | [PersonInvolvement](#personinvolvement) |
| <a id="slot-involvedpersons"></a>**involvedPersons**<br/>The source gives no description.<br/>URI: [tmo:involvedPersons](https://w3id.org/semanticdesktop/tmo#involvedPersons)<br/>Exact mappings: [legacy_tmo:involvedPersons](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#involvedPersons) | <sub>0..\*</sub><br/>[PersonInvolvement](#personinvolvement) | [Task](#task) |
| <a id="slot-lastreviewdate"></a>**lastReviewDate**<br/>The source gives no description.<br/>URI: [tmo:lastReviewDate](https://w3id.org/semanticdesktop/tmo#lastReviewDate)<br/>Exact mappings: [legacy_tmo:lastReviewDate](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#lastReviewDate) | <sub>0..1</sub><br/>datetime | [Task](#task) |
| <a id="slot-logentry"></a>**logEntry**<br/>The source gives no description.<br/>URI: [tmo:logEntry](https://w3id.org/semanticdesktop/tmo#logEntry)<br/>Exact mappings: [legacy_tmo:logEntry](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#logEntry) | <sub>0..\*</sub><br/>[Resource](#resource) | [Task](#task) |
| <a id="slot-nextreviewintervall"></a>**nextReviewIntervall**<br/>The source gives no description.<br/>URI: [tmo:nextReviewIntervall](https://w3id.org/semanticdesktop/tmo#nextReviewIntervall)<br/>Exact mappings: [legacy_tmo:nextReviewIntervall](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#nextReviewIntervall) | <sub>0..1</sub><br/>integer | [Task](#task) |
| <a id="slot-priority"></a>**priority**<br/>The source gives no description.<br/>URI: [tmo:priority](https://w3id.org/semanticdesktop/tmo#priority)<br/>Exact mappings: [legacy_tmo:priority](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#priority) | <sub>0..1</sub><br/>[Priority](#priority) | [Task](#task) |
| <a id="slot-progress"></a>**progress**<br/>The source gives no description.<br/>URI: [tmo:progress](https://w3id.org/semanticdesktop/tmo#progress)<br/>Exact mappings: [legacy_tmo:progress](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#progress) | <sub>0..1</sub><br/>string |  |
| <a id="slot-receivedatetime"></a>**receiveDateTime**<br/>The source gives no description.<br/>URI: [tmo:receiveDateTime](https://w3id.org/semanticdesktop/tmo#receiveDateTime)<br/>Exact mappings: [legacy_tmo:receiveDateTime](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#receiveDateTime) | <sub>0..1</sub><br/>datetime | [TaskTransmission](#tasktransmission) |
| <a id="slot-senddatetime"></a>**sendDateTime**<br/>The source gives no description.<br/>URI: [tmo:sendDateTime](https://w3id.org/semanticdesktop/tmo#sendDateTime)<br/>Exact mappings: [legacy_tmo:sendDateTime](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#sendDateTime) | <sub>0..1</sub><br/>datetime | [TaskTransmission](#tasktransmission) |
| <a id="slot-starttime"></a>**startTime**<br/>The source gives no description.<br/>URI: [tmo:startTime](https://w3id.org/semanticdesktop/tmo#startTime)<br/>Exact mappings: [legacy_tmo:startTime](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#startTime) | <sub>0..1</sub><br/>datetime |  |
| <a id="slot-statetyperole"></a>**stateTypeRole**<br/>The source gives no description.<br/>URI: [tmo:stateTypeRole](https://w3id.org/semanticdesktop/tmo#stateTypeRole)<br/>Exact mappings: [legacy_tmo:stateTypeRole](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#stateTypeRole) | <sub>0..1</sub><br/>[Resource](#resource) |  |
| <a id="slot-subtask"></a>**subTask**<br/>The source gives no description.<br/>URI: [tmo:subTask](https://w3id.org/semanticdesktop/tmo#subTask)<br/>Exact mappings: [legacy_tmo:subTask](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#subTask)<br/>Broad mappings: [https://w3id.org/semanticdesktop/pimo#hasPart](https://w3id.org/semanticdesktop/pimo#hasPart) | <sub>0..\*</sub><br/>[Task](#task) | [Task](#task) |
| <a id="slot-subtaskordering"></a>**subTaskOrdering**<br/>Ordering of the subtasks listed in the tmo:subTasks property of this Task. This is only for ordering/sorting in GUIs, the semantic relation is defined in subTasks, and if this and subTasks differ, subTasks is the correct list.<br/>URI: [tmo:subTaskOrdering](https://w3id.org/semanticdesktop/tmo#subTaskOrdering)<br/>Exact mappings: [legacy_tmo:subTaskOrdering](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#subTaskOrdering) | <sub>0..1</sub><br/>[Resource](#resource) | [Task](#task) |
| <a id="slot-supertask"></a>**superTask**<br/>The source gives no description.<br/>URI: [tmo:superTask](https://w3id.org/semanticdesktop/tmo#superTask)<br/>Exact mappings: [legacy_tmo:superTask](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#superTask)<br/>Broad mappings: [https://w3id.org/semanticdesktop/pimo#partOf](https://w3id.org/semanticdesktop/pimo#partOf) | <sub>0..1</sub><br/>[Task](#task) | [Task](#task) |
| <a id="slot-targetcompletion"></a>**targetCompletion**<br/>The source gives no description.<br/>URI: [tmo:targetCompletion](https://w3id.org/semanticdesktop/tmo#targetCompletion)<br/>Exact mappings: [legacy_tmo:targetCompletion](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#targetCompletion) | <sub>0..1</sub><br/>string | [Task](#task) |
| <a id="slot-targetendtime"></a>**targetEndTime**<br/>The source gives no description.<br/>URI: [tmo:targetEndTime](https://w3id.org/semanticdesktop/tmo#targetEndTime)<br/>Exact mappings: [legacy_tmo:targetEndTime](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#targetEndTime) | <sub>0..1</sub><br/>datetime | [Task](#task) |
| <a id="slot-targetstarttime"></a>**targetStartTime**<br/>The source gives no description.<br/>URI: [tmo:targetStartTime](https://w3id.org/semanticdesktop/tmo#targetStartTime)<br/>Exact mappings: [legacy_tmo:targetStartTime](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#targetStartTime) | <sub>0..1</sub><br/>datetime | [Task](#task) |
| <a id="slot-targettime"></a>**targetTime**<br/>The source gives no description.<br/>URI: [tmo:targetTime](https://w3id.org/semanticdesktop/tmo#targetTime)<br/>Exact mappings: [legacy_tmo:targetTime](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#targetTime) | <sub>0..1</sub><br/>datetime |  |
| <a id="slot-taskdescription"></a>**taskDescription**<br/>The task description helps users to understand the goal and the proceeding of a task. It can also describe the context of a task. The task description is composed at minimum of a summary of what is done to reach the goal. The task description is the main source for identifying related information, e.g., suitable patterns. A Task Description can be either an informal, described textual content (?TextualDescription) or it can be a more formally structured representation (àFormalDescription). Technology considerations: Informal descriptions allow for text similarity processing, a formal description allows for applying case based similarity measures.<br/>URI: [tmo:taskDescription](https://w3id.org/semanticdesktop/tmo#taskDescription)<br/>Exact mappings: [legacy_tmo:taskDescription](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#taskDescription)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nao#description](https://w3id.org/semanticdesktop/nao#description) | <sub>0..1</sub><br/>[Resource](#resource) | [Task](#task) |
| <a id="slot-taskgoal"></a>**taskGoal**<br/>The source gives no description.<br/>URI: [tmo:taskGoal](https://w3id.org/semanticdesktop/tmo#taskGoal)<br/>Exact mappings: [legacy_tmo:taskGoal](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#taskGoal) | <sub>0..\*</sub><br/>[Resource](#resource) | [Task](#task) |
| <a id="slot-taskid"></a>**taskId**<br/>The Task Identifier allows a unique identification of a task object within the range of all Nepomuk objects. The Task Identifier is automatically generated during the creation of a task. The generation of identifiers (IDs) is a Nepomuk architecture issue (Wp2000/WP6000).<br/>URI: [tmo:taskId](https://w3id.org/semanticdesktop/tmo#taskId)<br/>Exact mappings: [legacy_tmo:taskId](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#taskId) | <sub>1..1</sub><br/>string | [Task](#task) |
| <a id="slot-taskname"></a>**taskName**<br/>The Task Name helps the user to identify a task in a list. It should be expressive enough to give a meaningful recognition. Details should be written in the description attribute instead. A name attribute is not allowed to contain line breaks.<br/>URI: [tmo:taskName](https://w3id.org/semanticdesktop/tmo#taskName)<br/>Exact mappings: [legacy_tmo:taskName](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#taskName)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nao#prefLabel](https://w3id.org/semanticdesktop/nao#prefLabel) | <sub>0..1</sub><br/>string | [Task](#task) |
| <a id="slot-taskprivacystate"></a>**taskPrivacyState**<br/>For the separation between professional and private purpose of a task, this attribute provides with the values "professional/private" a high level separation of privacy in terms of setting distribution rights to other users for the task. This separation may arise as a general Nepomuk issue and may therefore be handled in conjunction with a privacy preserving SSD architecture.<br/>URI: [tmo:taskPrivacyState](https://w3id.org/semanticdesktop/tmo#taskPrivacyState)<br/>Exact mappings: [legacy_tmo:taskPrivacyState](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#taskPrivacyState) | <sub>0..1</sub><br/>[TaskPrivacyState](#taskprivacystate) | [Task](#task) |
| <a id="slot-taskreference"></a>**taskReference**<br/>The source gives no description.<br/>URI: [tmo:taskReference](https://w3id.org/semanticdesktop/tmo#taskReference)<br/>Exact mappings: [legacy_tmo:taskReference](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#taskReference) | <sub>0..1</sub><br/>[Task](#task) | [Task](#task) |
| <a id="slot-tasksource"></a>**taskSource**<br/>here can be stated from which sources a task was derived. e.g from another task or from an task pattern<br/>URI: [tmo:taskSource](https://w3id.org/semanticdesktop/tmo#taskSource)<br/>Exact mappings: [legacy_tmo:taskSource](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#taskSource) | <sub>0..1</sub><br/>[Resource](#resource) | [Task](#task) |
| <a id="slot-taskstate"></a>**taskState**<br/>The task state describes the current state of the task as described in Section 5.2.7.<br/>URI: [tmo:taskState](https://w3id.org/semanticdesktop/tmo#taskState)<br/>Exact mappings: [legacy_tmo:taskState](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#taskState) | <sub>1..1</sub><br/>[TaskState](#taskstate) | [Task](#task) |
| <a id="slot-taskstatechangesfrom"></a>**taskStateChangesFrom**<br/>The source gives no description.<br/>URI: [tmo:taskStateChangesFrom](https://w3id.org/semanticdesktop/tmo#taskStateChangesFrom)<br/>Exact mappings: [legacy_tmo:taskStateChangesFrom](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#taskStateChangesFrom) | <sub>0..1</sub><br/>[TaskState](#taskstate) | [TaskState](#taskstate) |
| <a id="slot-taskstatechangesto"></a>**taskStateChangesTo**<br/>The source gives no description.<br/>URI: [tmo:taskStateChangesTo](https://w3id.org/semanticdesktop/tmo#taskStateChangesTo)<br/>Exact mappings: [legacy_tmo:taskStateChangesTo](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#taskStateChangesTo) | <sub>0..1</sub><br/>[TaskState](#taskstate) | [TaskState](#taskstate) |
| <a id="slot-tasktransmission"></a>**taskTransmission**<br/>The source gives no description.<br/>URI: [tmo:taskTransmission](https://w3id.org/semanticdesktop/tmo#taskTransmission)<br/>Exact mappings: [legacy_tmo:taskTransmission](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#taskTransmission) | <sub>0..\*</sub><br/>[TaskTransmission](#tasktransmission) | [Task](#task) |
| <a id="slot-timemanagement"></a>**timemanagement**<br/>The source gives no description.<br/>URI: [tmo:timemanagement](https://w3id.org/semanticdesktop/tmo#timemanagement)<br/>Exact mappings: [legacy_tmo:timemanagement](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#timemanagement) | <sub>0..1</sub><br/>string |  |
| <a id="slot-transmissionfrom"></a>**transmissionFrom**<br/>The source gives no description.<br/>URI: [tmo:transmissionFrom](https://w3id.org/semanticdesktop/tmo#transmissionFrom)<br/>Exact mappings: [legacy_tmo:transmissionFrom](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#transmissionFrom) | <sub>1..1</sub><br/>[Resource](#resource) | [TaskTransmission](#tasktransmission) |
| <a id="slot-transmissionstate"></a>**transmissionState**<br/>The source gives no description.<br/>URI: [tmo:transmissionState](https://w3id.org/semanticdesktop/tmo#transmissionState)<br/>Exact mappings: [legacy_tmo:transmissionState](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#transmissionState) | <sub>1..1</sub><br/>[TransmissionState](#transmissionstate) | [TaskTransmission](#tasktransmission) |
| <a id="slot-transmissionstatechangesfrom"></a>**transmissionStateChangesFrom**<br/>The source gives no description.<br/>URI: [tmo:transmissionStateChangesFrom](https://w3id.org/semanticdesktop/tmo#transmissionStateChangesFrom)<br/>Exact mappings: [legacy_tmo:transmissionStateChangesFrom](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#transmissionStateChangesFrom) | <sub>0..1</sub><br/>[TransmissionState](#transmissionstate) | [TransmissionState](#transmissionstate) |
| <a id="slot-transmissionstatechangesto"></a>**transmissionStateChangesTo**<br/>The source gives no description.<br/>URI: [tmo:transmissionStateChangesTo](https://w3id.org/semanticdesktop/tmo#transmissionStateChangesTo)<br/>Exact mappings: [legacy_tmo:transmissionStateChangesTo](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#transmissionStateChangesTo) | <sub>0..1</sub><br/>[TransmissionState](#transmissionstate) | [TransmissionState](#transmissionstate) |
| <a id="slot-transmissiontask"></a>**transmissionTask**<br/>The source gives no description.<br/>URI: [tmo:transmissionTask](https://w3id.org/semanticdesktop/tmo#transmissionTask)<br/>Exact mappings: [legacy_tmo:transmissionTask](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#transmissionTask) | <sub>1..1</sub><br/>[Task](#task) | [TaskTransmission](#tasktransmission) |
| <a id="slot-transmissionto"></a>**transmissionTo**<br/>The source gives no description.<br/>URI: [tmo:transmissionTo](https://w3id.org/semanticdesktop/tmo#transmissionTo)<br/>Exact mappings: [legacy_tmo:transmissionTo](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#transmissionTo) | <sub>1..1</sub><br/>[Resource](#resource) | [TaskTransmission](#tasktransmission) |
| <a id="slot-transmissiontype"></a>**transmissionType**<br/>The source gives no description.<br/>URI: [tmo:transmissionType](https://w3id.org/semanticdesktop/tmo#transmissionType)<br/>Exact mappings: [legacy_tmo:transmissionType](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#transmissionType) | <sub>1..1</sub><br/>[TransmissionType](#transmissiontype) | [TaskTransmission](#tasktransmission) |
| <a id="slot-urgency"></a>**urgency**<br/>The source gives no description.<br/>URI: [tmo:urgency](https://w3id.org/semanticdesktop/tmo#urgency)<br/>Exact mappings: [legacy_tmo:urgency](http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#urgency) | <sub>0..1</sub><br/>[Urgency](#urgency) | [Task](#task) |

