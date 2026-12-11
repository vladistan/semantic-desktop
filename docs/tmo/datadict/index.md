
# TMO


**metamodel version:** 1.12.0

**version:** 0.1.0


The TMO vocabulary, adapted from its upstream source.


## Class Diagram

![class_diagram](images/class_diagram.svg)

## ERD Diagram

![erd_diagram](images/erd_diagram.svg)

## Classes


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

![class_abilitycarrier_erd](images/class_abilitycarrier_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Children

 * [AgentAbilityCarrier](#agentabilitycarrier) - The source gives no description.
 * [Role](#role) - examples: Architect, Developer, ...
 * [Skill](#skill) - examples are e.g. technologies like Java, XML,  ...

#### Referenced by:

 *  **[AbilityCarrierInvolvement](#abilitycarrierinvolvement)** : abilityCarrier  <sub>1..1</sub> 




### AbilityCarrierInvolvement

The class AbilityCarrier_Involvement ties together an AbilityCarrier with an AbilityCarrier_Role. This is a role based modelling approach. An n-ary relation is realized.

![class_abilitycarrierinvolvement_erd](images/class_abilitycarrierinvolvement_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[abilityCarrier](#abilitycarrier)** | <sub>1..1</sub> | [AbilityCarrier](#abilitycarrier) | The source gives no description. |
| **[abilityCarrierRole](#abilitycarrierrole)** | <sub>1..1</sub> | [AbilityCarrierRole](#abilitycarrierrole) | The source gives no description. |
| **[abilityCarrierTask](#abilitycarriertask)** | <sub>0..1</sub> | [Task](#task) | The source gives no description. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[Task](#task)** : abilityCarrierInvolvement  <sub>0..\*</sub> 




### AbilityCarrierRole

Examples instances  of AbilityCarrirRoles are e.g. "requested", "required" and "used" which further specify the type a person was involved in.

![class_abilitycarrierrole_erd](images/class_abilitycarrierrole_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [StateTypeRole](#statetyperole) - StateTypeRole is an abstract class which subsumes various other classes which represent "states" or roles e.g. in role based modelling conpetualisations.

#### Referenced by:

 *  **[AbilityCarrierInvolvement](#abilitycarrierinvolvement)** : abilityCarrierRole  <sub>1..1</sub> 




### AgentAbilityCarrier

The source gives no description.


#### Local class diagram

![class_agentabilitycarrier_local](images/class_agentabilitycarrier_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [AbilityCarrier](#abilitycarrier) - AbilityCarrier is an abstract class which circumferences all entities which can take action or which are somehow involved in tasks.




### AssociationDependency

The source gives no description.

![class_associationdependency_erd](images/class_associationdependency_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[dependencyDescription](#dependencydescription)** | <sub>0..1</sub> | [Resource](#resource) | Endusers can clarify why they created a depedency. |
| **[dependencyMemberA](#dependencymembera)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyMemberB](#dependencymemberb)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyOrderNumber](#dependencyordernumber)** | <sub>1..1</sub> | integer | The source gives no description. |

#### Parents

 * [UndirectedDependency](#undirecteddependency) - A symmetric relations between task.




### Attachment

By means of attachments, references to other resources can be established. Resources are information objects. Every Thing, which can be referenced, on the SSD is an information object. In contrast to the usual SSD references/associations, here additionally information can be specified. Further metadata about the role an attachment plays can be stated by means of instances of AttachmentRole. It can be expressed what the Role of attachment is e.g., regarding "desired/requested" or "required" or "potentially useful / somehow related" or "used/produced/achieved". The reference property models the actual link to the attached piece of information.

![class_attachment_erd](images/class_attachment_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[attachmentReference](#attachmentreference)** | <sub>1..1</sub> | [Resource](#resource) | The source gives no description. |
| **[attachmentRole](#attachmentrole)** | <sub>0..1</sub> | [AttachmentRole](#attachmentrole) | The source gives no description. |
| **[attachmentTask](#attachmenttask)** | <sub>0..1</sub> | [Task](#task) | Inverse of attachment, connects an Attachment Association to the associated Task. Is required for every instance of Attachment. |
| **[createdBy](#createdby)** | <sub>0..1</sub> | [Resource](#resource) | The source gives no description. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[Task](#task)** : attachment  <sub>0..\*</sub> 




### AttachmentRole

AttachmentRoles further specify the type of how an attachment relates to a task. Example instances  of AttachmentRoles are e.g. "desired_request", "required" and "used".

![class_attachmentrole_erd](images/class_attachmentrole_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [StateTypeRole](#statetyperole) - StateTypeRole is an abstract class which subsumes various other classes which represent "states" or roles e.g. in role based modelling conpetualisations.

#### Referenced by:

 *  **[Attachment](#attachment)** : attachmentRole  <sub>0..1</sub> 




### Delegability

The source gives no description.

![class_delegability_erd](images/class_delegability_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [StateTypeRole](#statetyperole) - StateTypeRole is an abstract class which subsumes various other classes which represent "states" or roles e.g. in role based modelling conpetualisations.

#### Referenced by:

 *  **[Task](#task)** : delegability  <sub>0..1</sub> 




### Importance

The source gives no description.

![class_importance_erd](images/class_importance_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [StateTypeRole](#statetyperole) - StateTypeRole is an abstract class which subsumes various other classes which represent "states" or roles e.g. in role based modelling conpetualisations.

#### Referenced by:

 *  **[Task](#task)** : importance  <sub>0..1</sub> 




### Interdependence

The source gives no description.

![class_interdependence_erd](images/class_interdependence_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[dependencyDescription](#dependencydescription)** | <sub>0..1</sub> | [Resource](#resource) | Endusers can clarify why they created a depedency. |
| **[dependencyMemberA](#dependencymembera)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyMemberB](#dependencymemberb)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyOrderNumber](#dependencyordernumber)** | <sub>1..1</sub> | integer | The source gives no description. |

#### Parents

 * [UndirectedDependency](#undirecteddependency) - A symmetric relations between task.




### PersonInvolvement

PersonInvolvement  realizes n-ary associations to Persons which are realtedd to an task. The involvement is further characterized by an PersonTaskRole.

![class_personinvolvement_erd](images/class_personinvolvement_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[involvedPerson](#involvedperson)** | <sub>1..1</sub> | [Resource](#resource) | The source gives no description. |
| **[involvedPersonRole](#involvedpersonrole)** | <sub>1..1</sub> | [PersonInvolvementRole](#personinvolvementrole) | The source gives no description. |
| **[involvedPersonTask](#involvedpersontask)** | <sub>0..1</sub> | [Task](#task) | The source gives no description. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[Task](#task)** : involvedPersons  <sub>0..\*</sub> 




### PersonInvolvementRole

They further specify the type a person was related to an task.
Examples instances  of AttachmentRoles are e.g.

![class_personinvolvementrole_erd](images/class_personinvolvementrole_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [StateTypeRole](#statetyperole) - StateTypeRole is an abstract class which subsumes various other classes which represent "states" or roles e.g. in role based modelling conpetualisations.

#### Referenced by:

 *  **[PersonInvolvement](#personinvolvement)** : involvedPersonRole  <sub>1..1</sub> 




### PredecessorDependency

In a  PredecessorDependency the dependencyMemberA is the task which is to be executed before dependencyMemberB.

![class_predecessordependency_erd](images/class_predecessordependency_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[dependencyDescription](#dependencydescription)** | <sub>0..1</sub> | [Resource](#resource) | Endusers can clarify why they created a depedency. |
| **[dependencyMemberA](#dependencymembera)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyMemberB](#dependencymemberb)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyOrderNumber](#dependencyordernumber)** | <sub>1..1</sub> | integer | The source gives no description. |

#### Parents

 * [PredecessorSuccessorDependency](#predecessorsuccessordependency) - The PredecessorSuccessorDependency enables a directed relation between task. By means of the concrete sublcasses one can further distinguish from which point of view this relation is created.




### PredecessorSuccessorDependency

The PredecessorSuccessorDependency enables a directed relation between task. By means of the concrete sublcasses one can further distinguish from which point of view this relation is created.

![class_predecessorsuccessordependency_erd](images/class_predecessorsuccessordependency_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[dependencyDescription](#dependencydescription)** | <sub>0..1</sub> | [Resource](#resource) | Endusers can clarify why they created a depedency. |
| **[dependencyMemberA](#dependencymembera)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyMemberB](#dependencymemberb)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyOrderNumber](#dependencyordernumber)** | <sub>1..1</sub> | integer | The source gives no description. |

#### Parents

 * [TaskDependency](#taskdependency) - Between the tasks, further dependencies may exist. These dependencies allow for a graph network structure. For ease of use, dependencies should not be too frequent, otherwise the primarily character of a hierarchy would be diminished and a consequent graph representation would become considerable. However, such a graph representation has other drawbacks, the user is likely to loose oversight, tree structures are more helpful in structuring the work.

#### Children

 * [PredecessorDependency](#predecessordependency) - In a  PredecessorDependency the dependencyMemberA is the task which is to be executed before dependencyMemberB.
 * [SuccessorDependency](#successordependency) - In a SuccessorrDependency the dependencyMemberA is the task which is to be executed after dependencyMemberB.




### Priority

The source gives no description.

![class_priority_erd](images/class_priority_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [StateTypeRole](#statetyperole) - StateTypeRole is an abstract class which subsumes various other classes which represent "states" or roles e.g. in role based modelling conpetualisations.

#### Referenced by:

 *  **[Task](#task)** : priority  <sub>0..1</sub> 




### Resource

Anything that has an identifier; the root of every module.

![class_resource_erd](images/class_resource_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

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




### Role

examples: Architect, Developer, ...


#### Local class diagram

![class_role_local](images/class_role_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [AbilityCarrier](#abilitycarrier) - AbilityCarrier is an abstract class which circumferences all entities which can take action or which are somehow involved in tasks.




### SimilarityDependence

The source gives no description.

![class_similaritydependence_erd](images/class_similaritydependence_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[dependencyDescription](#dependencydescription)** | <sub>0..1</sub> | [Resource](#resource) | Endusers can clarify why they created a depedency. |
| **[dependencyMemberA](#dependencymembera)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyMemberB](#dependencymemberb)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyOrderNumber](#dependencyordernumber)** | <sub>1..1</sub> | integer | The source gives no description. |

#### Parents

 * [UndirectedDependency](#undirecteddependency) - A symmetric relations between task.




### Skill

examples are e.g. technologies like Java, XML,  ...


#### Local class diagram

![class_skill_local](images/class_skill_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [AbilityCarrier](#abilitycarrier) - AbilityCarrier is an abstract class which circumferences all entities which can take action or which are somehow involved in tasks.




### StateTypeRole

StateTypeRole is an abstract class which subsumes various other classes which represent "states" or roles e.g. in role based modelling conpetualisations.


#### Local class diagram

![class_statetyperole_local](images/class_statetyperole_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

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

![class_successordependency_erd](images/class_successordependency_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[dependencyDescription](#dependencydescription)** | <sub>0..1</sub> | [Resource](#resource) | Endusers can clarify why they created a depedency. |
| **[dependencyMemberA](#dependencymembera)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyMemberB](#dependencymemberb)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyOrderNumber](#dependencyordernumber)** | <sub>1..1</sub> | integer | The source gives no description. |

#### Parents

 * [PredecessorSuccessorDependency](#predecessorsuccessordependency) - The PredecessorSuccessorDependency enables a directed relation between task. By means of the concrete sublcasses one can further distinguish from which point of view this relation is created.




### SuperSubTaskDependency

By means of the SuperSubTaskDependency one can further describe the subtask-supertask relation .e.g by an descriptin. This enables an n-ary relation between subtask and supertask.

![class_supersubtaskdependency_erd](images/class_supersubtaskdependency_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[dependencyDescription](#dependencydescription)** | <sub>0..1</sub> | [Resource](#resource) | Endusers can clarify why they created a depedency. |
| **[dependencyMemberA](#dependencymembera)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyMemberB](#dependencymemberb)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyOrderNumber](#dependencyordernumber)** | <sub>1..1</sub> | integer | The source gives no description. |

#### Parents

 * [TaskDependency](#taskdependency) - Between the tasks, further dependencies may exist. These dependencies allow for a graph network structure. For ease of use, dependencies should not be too frequent, otherwise the primarily character of a hierarchy would be diminished and a consequent graph representation would become considerable. However, such a graph representation has other drawbacks, the user is likely to loose oversight, tree structures are more helpful in structuring the work.




### Task

The tmo:task is the central entitiey of the tmo. Task can range from vague things to be possibly done in e distant future to concrete things to be done in a precise forseeable manner. It is not unrealisitc to assume that knowledge worker have hundred or more tasks a day.

![class_task_erd](images/class_task_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[abilityCarrierInvolvement](#abilitycarrierinvolvement)** | <sub>0..\*</sub> | [AbilityCarrierInvolvement](#abilitycarrierinvolvement) | The source gives no description. |
| **[actualCompletion](#actualcompletion)** | <sub>0..1</sub> | string | The source gives no description. |
| **[actualEndTime](#actualendtime)** | <sub>0..1</sub> | datetime | The source gives no description. |
| **[actualStartTime](#actualstarttime)** | <sub>0..1</sub> | datetime | The source gives no description. |
| **[attachment](#attachment)** | <sub>0..\*</sub> | [Attachment](#attachment) | connects a Task with an Attachment object. Attachments are associations of Things. |
| **[contextThread](#contextthread)** | <sub>0..1</sub> | [Resource](#resource) | The source gives no description. |
| **[delegability](#delegability)** | <sub>0..1</sub> | [Delegability](#delegability) | The source gives no description. |
| **[dependency](#dependency)** | <sub>0..\*</sub> | [TaskDependency](#taskdependency) | The source gives no description. |
| **[dueDate](#duedate)** | <sub>0..1</sub> | datetime | The source gives no description. |
| **[importance](#importance)** | <sub>0..1</sub> | [Importance](#importance) | The source gives no description. |
| **[indexPosition](#indexposition)** | <sub>0..1</sub> | string | The source gives no description. |
| **[involvedPersons](#involvedpersons)** | <sub>0..\*</sub> | [PersonInvolvement](#personinvolvement) | The source gives no description. |
| **[lastReviewDate](#lastreviewdate)** | <sub>0..1</sub> | datetime | The source gives no description. |
| **[logEntry](#logentry)** | <sub>0..\*</sub> | [Resource](#resource) | The source gives no description. |
| **[nextReviewIntervall](#nextreviewintervall)** | <sub>0..1</sub> | integer | The source gives no description. |
| **[priority](#priority)** | <sub>0..1</sub> | [Priority](#priority) | The source gives no description. |
| **[subTask](#subtask)** | <sub>0..\*</sub> | [Task](#task) | The source gives no description. |
| **[subTaskOrdering](#subtaskordering)** | <sub>0..1</sub> | [Resource](#resource) | Ordering of the subtasks listed in the tmo:subTasks property of this Task. This is only for ordering/sorting in GUIs, the semantic relation is defined in subTasks, and if this and subTasks differ, subTasks is the correct list. |
| **[superTask](#supertask)** | <sub>0..1</sub> | [Task](#task) | The source gives no description. |
| **[targetCompletion](#targetcompletion)** | <sub>0..1</sub> | string | The source gives no description. |
| **[targetEndTime](#targetendtime)** | <sub>0..1</sub> | datetime | The source gives no description. |
| **[targetStartTime](#targetstarttime)** | <sub>0..1</sub> | datetime | The source gives no description. |
| **[taskDescription](#taskdescription)** | <sub>0..1</sub> | [Resource](#resource) | The task description helps users to understand the goal and the proceeding of a task. It can also describe the context of a task. The task description is composed at minimum of a summary of what is done to reach the goal. The task description is the main source for identifying related information, e.g., suitable patterns. A Task Description can be either an informal, described textual content (?TextualDescription) or it can be a more formally structured representation (àFormalDescription). Technology considerations: Informal descriptions allow for text similarity processing, a formal description allows for applying case based similarity measures. |
| **[taskGoal](#taskgoal)** | <sub>0..\*</sub> | [Resource](#resource) | The source gives no description. |
| **[taskId](#taskid)** | <sub>1..1</sub> | string | The Task Identifier allows a unique identification of a task object within the range of all Nepomuk objects. The Task Identifier is automatically generated during the creation of a task. The generation of identifiers (IDs) is a Nepomuk architecture issue (Wp2000/WP6000). |
| **[taskName](#taskname)** | <sub>0..1</sub> | string | The Task Name helps the user to identify a task in a list. It should be expressive enough to give a meaningful recognition. Details should be written in the description attribute instead. A name attribute is not allowed to contain line breaks. |
| **[taskPrivacyState](#taskprivacystate)** | <sub>0..1</sub> | [TaskPrivacyState](#taskprivacystate) | For the separation between professional and private purpose of a task, this attribute provides with the values "professional/private" a high level separation of privacy in terms of setting distribution rights to other users for the task. This separation may arise as a general Nepomuk issue and may therefore be handled in conjunction with a privacy preserving SSD architecture. |
| **[taskReference](#taskreference)** | <sub>0..1</sub> | [Task](#task) | The source gives no description. |
| **[taskSource](#tasksource)** | <sub>0..1</sub> | [Resource](#resource) | here can be stated from which sources a task was derived. e.g from another task or from an task pattern |
| **[taskState](#taskstate)** | <sub>1..1</sub> | [TaskState](#taskstate) | The task state describes the current state of the task as described in Section 5.2.7. |
| **[taskTransmission](#tasktransmission)** | <sub>0..\*</sub> | [TaskTransmission](#tasktransmission) | The source gives no description. |
| **[urgency](#urgency)** | <sub>0..1</sub> | [Urgency](#urgency) | The source gives no description. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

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

![class_taskcontainer_erd](images/class_taskcontainer_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[containsTask](#containstask)** | <sub>0..\*</sub> | [Task](#task) | The source gives no description. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.




### TaskDependency

Between the tasks, further dependencies may exist. These dependencies allow for a graph network structure. For ease of use, dependencies should not be too frequent, otherwise the primarily character of a hierarchy would be diminished and a consequent graph representation would become considerable. However, such a graph representation has other drawbacks, the user is likely to loose oversight, tree structures are more helpful in structuring the work.

A dependency relation is characterized by the type of the relation and by an additional description. There are different possibilities for dependency relations between tasks.

![class_taskdependency_erd](images/class_taskdependency_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[dependencyDescription](#dependencydescription)** | <sub>0..1</sub> | [Resource](#resource) | Endusers can clarify why they created a depedency. |
| **[dependencyMemberA](#dependencymembera)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyMemberB](#dependencymemberb)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyOrderNumber](#dependencyordernumber)** | <sub>1..1</sub> | integer | The source gives no description. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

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

![class_taskprivacystate_erd](images/class_taskprivacystate_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [StateTypeRole](#statetyperole) - StateTypeRole is an abstract class which subsumes various other classes which represent "states" or roles e.g. in role based modelling conpetualisations.

#### Referenced by:

 *  **[Task](#task)** : taskPrivacyState  <sub>0..1</sub> 




### TaskState

The task state property allows tracking a task during its lifecycle. Initially the state is just "created". 
The TaskState class was modeled so that for each state can be set which the typical prior and posterior states are. This has the advantage that e.g. a UI can retrieve the allowed states at runtime from the ontology; rather can having this potentially changing knowledge hard coded. But the prior and posterior states are only defaults; the human user is always free to change the state.

![class_taskstate_erd](images/class_taskstate_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[taskStateChangesFrom](#taskstatechangesfrom)** | <sub>0..1</sub> | [TaskState](#taskstate) | The source gives no description. |
| **[taskStateChangesTo](#taskstatechangesto)** | <sub>0..1</sub> | [TaskState](#taskstate) | The source gives no description. |

#### Parents

 * [StateTypeRole](#statetyperole) - StateTypeRole is an abstract class which subsumes various other classes which represent "states" or roles e.g. in role based modelling conpetualisations.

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

![class_tasktransmission_erd](images/class_tasktransmission_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[receiveDateTime](#receivedatetime)** | <sub>0..1</sub> | datetime | The source gives no description. |
| **[sendDateTime](#senddatetime)** | <sub>0..1</sub> | datetime | The source gives no description. |
| **[transmissionFrom](#transmissionfrom)** | <sub>1..1</sub> | [Resource](#resource) | The source gives no description. |
| **[transmissionState](#transmissionstate)** | <sub>1..1</sub> | [TransmissionState](#transmissionstate) | The source gives no description. |
| **[transmissionTask](#transmissiontask)** | <sub>1..1</sub> | [Task](#task) | The source gives no description. |
| **[transmissionTo](#transmissionto)** | <sub>1..1</sub> | [Resource](#resource) | The source gives no description. |
| **[transmissionType](#transmissiontype)** | <sub>1..1</sub> | [TransmissionType](#transmissiontype) | The source gives no description. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[Task](#task)** : taskTransmission  <sub>0..\*</sub> 




### TransmissionState

States a task can go through during transmission of an task.

![class_transmissionstate_erd](images/class_transmissionstate_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[transmissionStateChangesFrom](#transmissionstatechangesfrom)** | <sub>0..1</sub> | [TransmissionState](#transmissionstate) | The source gives no description. |
| **[transmissionStateChangesTo](#transmissionstatechangesto)** | <sub>0..1</sub> | [TransmissionState](#transmissionstate) | The source gives no description. |

#### Parents

 * [StateTypeRole](#statetyperole) - StateTypeRole is an abstract class which subsumes various other classes which represent "states" or roles e.g. in role based modelling conpetualisations.

#### Referenced by:

 *  **[TaskTransmission](#tasktransmission)** : transmissionState  <sub>1..1</sub> 
 *  **[TransmissionState](#transmissionstate)** : transmissionStateChangesFrom  <sub>0..1</sub> 
 *  **[TransmissionState](#transmissionstate)** : transmissionStateChangesTo  <sub>0..1</sub> 




### TransmissionType

By means of the TransmissionType one can distinguish several different types which might imply a different business logic. e.g. delegation can mean that the results of the task fulfillment care to be reported back to the sender of the task.

![class_transmissiontype_erd](images/class_transmissiontype_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [StateTypeRole](#statetyperole) - StateTypeRole is an abstract class which subsumes various other classes which represent "states" or roles e.g. in role based modelling conpetualisations.

#### Referenced by:

 *  **[TaskTransmission](#tasktransmission)** : transmissionType  <sub>1..1</sub> 




### UndirectedDependency

A symmetric relations between task.

![class_undirecteddependency_erd](images/class_undirecteddependency_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[dependencyDescription](#dependencydescription)** | <sub>0..1</sub> | [Resource](#resource) | Endusers can clarify why they created a depedency. |
| **[dependencyMemberA](#dependencymembera)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyMemberB](#dependencymemberb)** | <sub>1..1</sub> | [Task](#task) | The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) |
| **[dependencyOrderNumber](#dependencyordernumber)** | <sub>1..1</sub> | integer | The source gives no description. |

#### Parents

 * [TaskDependency](#taskdependency) - Between the tasks, further dependencies may exist. These dependencies allow for a graph network structure. For ease of use, dependencies should not be too frequent, otherwise the primarily character of a hierarchy would be diminished and a consequent graph representation would become considerable. However, such a graph representation has other drawbacks, the user is likely to loose oversight, tree structures are more helpful in structuring the work.

#### Children

 * [AssociationDependency](#associationdependency) - The source gives no description.
 * [Interdependence](#interdependence) - The source gives no description.
 * [SimilarityDependence](#similaritydependence) - The source gives no description.




### Urgency

The source gives no description.

![class_urgency_erd](images/class_urgency_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [StateTypeRole](#statetyperole) - StateTypeRole is an abstract class which subsumes various other classes which represent "states" or roles e.g. in role based modelling conpetualisations.

#### Referenced by:

 *  **[Task](#task)** : urgency  <sub>0..1</sub> 




## Slots

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="id"></a>**id**<br/>Identifier of a resource. | <sub>1..1</sub><br/>uriorcurie | [AbilityCarrier](#abilitycarrier), [AbilityCarrierInvolvement](#abilitycarrierinvolvement), [AbilityCarrierRole](#abilitycarrierrole), [AgentAbilityCarrier](#agentabilitycarrier), [AssociationDependency](#associationdependency), [Attachment](#attachment), [AttachmentRole](#attachmentrole), [Delegability](#delegability), [Importance](#importance), [Interdependence](#interdependence), [PersonInvolvement](#personinvolvement), [PersonInvolvementRole](#personinvolvementrole), [PredecessorDependency](#predecessordependency), [PredecessorSuccessorDependency](#predecessorsuccessordependency), [Priority](#priority), [Resource](#resource), [Role](#role), [SimilarityDependence](#similaritydependence), [Skill](#skill), [StateTypeRole](#statetyperole), [SuccessorDependency](#successordependency), [SuperSubTaskDependency](#supersubtaskdependency), [Task](#task), [TaskContainer](#taskcontainer), [TaskDependency](#taskdependency), [TaskPrivacyState](#taskprivacystate), [TaskState](#taskstate), [TaskTransmission](#tasktransmission), [TransmissionState](#transmissionstate), [TransmissionType](#transmissiontype), [UndirectedDependency](#undirecteddependency), [Urgency](#urgency) |
| <a id="abilitycarrier"></a>**abilityCarrier**<br/>The source gives no description. | <sub>1..1</sub><br/>[AbilityCarrier](#abilitycarrier) | [AbilityCarrierInvolvement](#abilitycarrierinvolvement) |
| <a id="abilitycarrierinvolvement"></a>**abilityCarrierInvolvement**<br/>The source gives no description. | <sub>0..\*</sub><br/>[AbilityCarrierInvolvement](#abilitycarrierinvolvement) | [Task](#task) |
| <a id="abilitycarrierrole"></a>**abilityCarrierRole**<br/>The source gives no description. | <sub>1..1</sub><br/>[AbilityCarrierRole](#abilitycarrierrole) | [AbilityCarrierInvolvement](#abilitycarrierinvolvement) |
| <a id="abilitycarriertask"></a>**abilityCarrierTask**<br/>The source gives no description. | <sub>0..1</sub><br/>[Task](#task) | [AbilityCarrierInvolvement](#abilitycarrierinvolvement) |
| <a id="actualcompletion"></a>**actualCompletion**<br/>The source gives no description. | <sub>0..1</sub><br/>string | [Task](#task) |
| <a id="actualendtime"></a>**actualEndTime**<br/>The source gives no description. | <sub>0..1</sub><br/>datetime | [Task](#task) |
| <a id="actualstarttime"></a>**actualStartTime**<br/>The source gives no description. | <sub>0..1</sub><br/>datetime | [Task](#task) |
| <a id="actualtime"></a>**actualTime**<br/>The source gives no description. | <sub>0..1</sub><br/>datetime |  |
| <a id="attachment"></a>**attachment**<br/>connects a Task with an Attachment object. Attachments are associations of Things. | <sub>0..\*</sub><br/>[Attachment](#attachment) | [Task](#task) |
| <a id="attachmentreference"></a>**attachmentReference**<br/>The source gives no description. | <sub>1..1</sub><br/>[Resource](#resource) | [Attachment](#attachment) |
| <a id="attachmentrole"></a>**attachmentRole**<br/>The source gives no description. | <sub>0..1</sub><br/>[AttachmentRole](#attachmentrole) | [Attachment](#attachment) |
| <a id="attachmenttask"></a>**attachmentTask**<br/>Inverse of attachment, connects an Attachment Association to the associated Task. Is required for every instance of Attachment. | <sub>0..1</sub><br/>[Task](#task) | [Attachment](#attachment) |
| <a id="containstask"></a>**containsTask**<br/>The source gives no description. | <sub>0..\*</sub><br/>[Task](#task) | [TaskContainer](#taskcontainer) |
| <a id="contexttask"></a>**contextTask**<br/>The source gives no description. | <sub>0..1</sub><br/>[Task](#task) |  |
| <a id="contextthread"></a>**contextThread**<br/>The source gives no description. | <sub>0..1</sub><br/>[Resource](#resource) | [Task](#task) |
| <a id="createdby"></a>**createdBy**<br/>The source gives no description. | <sub>0..1</sub><br/>[Resource](#resource) | [Attachment](#attachment) |
| <a id="datetime"></a>**dateTime**<br/>dateTime subsumes various properties with Range XMLSchema:dateTime. If possible they are further grouped by "abstract" properties. | <sub>0..1</sub><br/>datetime |  |
| <a id="delegability"></a>**delegability**<br/>The source gives no description. | <sub>0..1</sub><br/>[Delegability](#delegability) | [Task](#task) |
| <a id="dependency"></a>**dependency**<br/>The source gives no description. | <sub>0..\*</sub><br/>[TaskDependency](#taskdependency) | [Task](#task) |
| <a id="dependencydescription"></a>**dependencyDescription**<br/>Endusers can clarify why they created a depedency. | <sub>0..1</sub><br/>[Resource](#resource) | [AssociationDependency](#associationdependency), [Interdependence](#interdependence), [PredecessorDependency](#predecessordependency), [PredecessorSuccessorDependency](#predecessorsuccessordependency), [SimilarityDependence](#similaritydependence), [SuccessorDependency](#successordependency), [SuperSubTaskDependency](#supersubtaskdependency), [TaskDependency](#taskdependency), [UndirectedDependency](#undirecteddependency) |
| <a id="dependencymembera"></a>**dependencyMemberA**<br/>The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) | <sub>1..1</sub><br/>[Task](#task) | [AssociationDependency](#associationdependency), [Interdependence](#interdependence), [PredecessorDependency](#predecessordependency), [PredecessorSuccessorDependency](#predecessorsuccessordependency), [SimilarityDependence](#similaritydependence), [SuccessorDependency](#successordependency), [SuperSubTaskDependency](#supersubtaskdependency), [TaskDependency](#taskdependency), [UndirectedDependency](#undirecteddependency) |
| <a id="dependencymemberb"></a>**dependencyMemberB**<br/>The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed) | <sub>1..1</sub><br/>[Task](#task) | [AssociationDependency](#associationdependency), [Interdependence](#interdependence), [PredecessorDependency](#predecessordependency), [PredecessorSuccessorDependency](#predecessorsuccessordependency), [SimilarityDependence](#similaritydependence), [SuccessorDependency](#successordependency), [SuperSubTaskDependency](#supersubtaskdependency), [TaskDependency](#taskdependency), [UndirectedDependency](#undirecteddependency) |
| <a id="dependencyordernumber"></a>**dependencyOrderNumber**<br/>The source gives no description. | <sub>1..1</sub><br/>integer | [AssociationDependency](#associationdependency), [Interdependence](#interdependence), [PredecessorDependency](#predecessordependency), [PredecessorSuccessorDependency](#predecessorsuccessordependency), [SimilarityDependence](#similaritydependence), [SuccessorDependency](#successordependency), [SuperSubTaskDependency](#supersubtaskdependency), [TaskDependency](#taskdependency), [UndirectedDependency](#undirecteddependency) |
| <a id="dependencytype"></a>**dependencyType**<br/>The source gives no description. | <sub>1..1</sub><br/>[Resource](#resource) |  |
| <a id="duedate"></a>**dueDate**<br/>The source gives no description. | <sub>0..1</sub><br/>datetime | [Task](#task) |
| <a id="endtime"></a>**endTime**<br/>The source gives no description. | <sub>0..1</sub><br/>datetime |  |
| <a id="importance"></a>**importance**<br/>The source gives no description. | <sub>0..1</sub><br/>[Importance](#importance) | [Task](#task) |
| <a id="indexposition"></a>**indexPosition**<br/>The source gives no description. | <sub>0..1</sub><br/>string | [Task](#task) |
| <a id="involvedperson"></a>**involvedPerson**<br/>The source gives no description. | <sub>1..1</sub><br/>[Resource](#resource) | [PersonInvolvement](#personinvolvement) |
| <a id="involvedpersonrole"></a>**involvedPersonRole**<br/>The source gives no description. | <sub>1..1</sub><br/>[PersonInvolvementRole](#personinvolvementrole) | [PersonInvolvement](#personinvolvement) |
| <a id="involvedpersontask"></a>**involvedPersonTask**<br/>The source gives no description. | <sub>0..1</sub><br/>[Task](#task) | [PersonInvolvement](#personinvolvement) |
| <a id="involvedpersons"></a>**involvedPersons**<br/>The source gives no description. | <sub>0..\*</sub><br/>[PersonInvolvement](#personinvolvement) | [Task](#task) |
| <a id="lastreviewdate"></a>**lastReviewDate**<br/>The source gives no description. | <sub>0..1</sub><br/>datetime | [Task](#task) |
| <a id="logentry"></a>**logEntry**<br/>The source gives no description. | <sub>0..\*</sub><br/>[Resource](#resource) | [Task](#task) |
| <a id="nextreviewintervall"></a>**nextReviewIntervall**<br/>The source gives no description. | <sub>0..1</sub><br/>integer | [Task](#task) |
| <a id="priority"></a>**priority**<br/>The source gives no description. | <sub>0..1</sub><br/>[Priority](#priority) | [Task](#task) |
| <a id="progress"></a>**progress**<br/>The source gives no description. | <sub>0..1</sub><br/>string |  |
| <a id="receivedatetime"></a>**receiveDateTime**<br/>The source gives no description. | <sub>0..1</sub><br/>datetime | [TaskTransmission](#tasktransmission) |
| <a id="senddatetime"></a>**sendDateTime**<br/>The source gives no description. | <sub>0..1</sub><br/>datetime | [TaskTransmission](#tasktransmission) |
| <a id="starttime"></a>**startTime**<br/>The source gives no description. | <sub>0..1</sub><br/>datetime |  |
| <a id="statetyperole"></a>**stateTypeRole**<br/>The source gives no description. | <sub>0..1</sub><br/>[Resource](#resource) |  |
| <a id="subtask"></a>**subTask**<br/>The source gives no description. | <sub>0..\*</sub><br/>[Task](#task) | [Task](#task) |
| <a id="subtaskordering"></a>**subTaskOrdering**<br/>Ordering of the subtasks listed in the tmo:subTasks property of this Task. This is only for ordering/sorting in GUIs, the semantic relation is defined in subTasks, and if this and subTasks differ, subTasks is the correct list. | <sub>0..1</sub><br/>[Resource](#resource) | [Task](#task) |
| <a id="supertask"></a>**superTask**<br/>The source gives no description. | <sub>0..1</sub><br/>[Task](#task) | [Task](#task) |
| <a id="targetcompletion"></a>**targetCompletion**<br/>The source gives no description. | <sub>0..1</sub><br/>string | [Task](#task) |
| <a id="targetendtime"></a>**targetEndTime**<br/>The source gives no description. | <sub>0..1</sub><br/>datetime | [Task](#task) |
| <a id="targetstarttime"></a>**targetStartTime**<br/>The source gives no description. | <sub>0..1</sub><br/>datetime | [Task](#task) |
| <a id="targettime"></a>**targetTime**<br/>The source gives no description. | <sub>0..1</sub><br/>datetime |  |
| <a id="taskdescription"></a>**taskDescription**<br/>The task description helps users to understand the goal and the proceeding of a task. It can also describe the context of a task. The task description is composed at minimum of a summary of what is done to reach the goal. The task description is the main source for identifying related information, e.g., suitable patterns. A Task Description can be either an informal, described textual content (?TextualDescription) or it can be a more formally structured representation (àFormalDescription). Technology considerations: Informal descriptions allow for text similarity processing, a formal description allows for applying case based similarity measures. | <sub>0..1</sub><br/>[Resource](#resource) | [Task](#task) |
| <a id="taskgoal"></a>**taskGoal**<br/>The source gives no description. | <sub>0..\*</sub><br/>[Resource](#resource) | [Task](#task) |
| <a id="taskid"></a>**taskId**<br/>The Task Identifier allows a unique identification of a task object within the range of all Nepomuk objects. The Task Identifier is automatically generated during the creation of a task. The generation of identifiers (IDs) is a Nepomuk architecture issue (Wp2000/WP6000). | <sub>1..1</sub><br/>string | [Task](#task) |
| <a id="taskname"></a>**taskName**<br/>The Task Name helps the user to identify a task in a list. It should be expressive enough to give a meaningful recognition. Details should be written in the description attribute instead. A name attribute is not allowed to contain line breaks. | <sub>0..1</sub><br/>string | [Task](#task) |
| <a id="taskprivacystate"></a>**taskPrivacyState**<br/>For the separation between professional and private purpose of a task, this attribute provides with the values "professional/private" a high level separation of privacy in terms of setting distribution rights to other users for the task. This separation may arise as a general Nepomuk issue and may therefore be handled in conjunction with a privacy preserving SSD architecture. | <sub>0..1</sub><br/>[TaskPrivacyState](#taskprivacystate) | [Task](#task) |
| <a id="taskreference"></a>**taskReference**<br/>The source gives no description. | <sub>0..1</sub><br/>[Task](#task) | [Task](#task) |
| <a id="tasksource"></a>**taskSource**<br/>here can be stated from which sources a task was derived. e.g from another task or from an task pattern | <sub>0..1</sub><br/>[Resource](#resource) | [Task](#task) |
| <a id="taskstate"></a>**taskState**<br/>The task state describes the current state of the task as described in Section 5.2.7. | <sub>1..1</sub><br/>[TaskState](#taskstate) | [Task](#task) |
| <a id="taskstatechangesfrom"></a>**taskStateChangesFrom**<br/>The source gives no description. | <sub>0..1</sub><br/>[TaskState](#taskstate) | [TaskState](#taskstate) |
| <a id="taskstatechangesto"></a>**taskStateChangesTo**<br/>The source gives no description. | <sub>0..1</sub><br/>[TaskState](#taskstate) | [TaskState](#taskstate) |
| <a id="tasktransmission"></a>**taskTransmission**<br/>The source gives no description. | <sub>0..\*</sub><br/>[TaskTransmission](#tasktransmission) | [Task](#task) |
| <a id="timemanagement"></a>**timemanagement**<br/>The source gives no description. | <sub>0..1</sub><br/>string |  |
| <a id="transmissionfrom"></a>**transmissionFrom**<br/>The source gives no description. | <sub>1..1</sub><br/>[Resource](#resource) | [TaskTransmission](#tasktransmission) |
| <a id="transmissionstate"></a>**transmissionState**<br/>The source gives no description. | <sub>1..1</sub><br/>[TransmissionState](#transmissionstate) | [TaskTransmission](#tasktransmission) |
| <a id="transmissionstatechangesfrom"></a>**transmissionStateChangesFrom**<br/>The source gives no description. | <sub>0..1</sub><br/>[TransmissionState](#transmissionstate) | [TransmissionState](#transmissionstate) |
| <a id="transmissionstatechangesto"></a>**transmissionStateChangesTo**<br/>The source gives no description. | <sub>0..1</sub><br/>[TransmissionState](#transmissionstate) | [TransmissionState](#transmissionstate) |
| <a id="transmissiontask"></a>**transmissionTask**<br/>The source gives no description. | <sub>1..1</sub><br/>[Task](#task) | [TaskTransmission](#tasktransmission) |
| <a id="transmissionto"></a>**transmissionTo**<br/>The source gives no description. | <sub>1..1</sub><br/>[Resource](#resource) | [TaskTransmission](#tasktransmission) |
| <a id="transmissiontype"></a>**transmissionType**<br/>The source gives no description. | <sub>1..1</sub><br/>[TransmissionType](#transmissiontype) | [TaskTransmission](#tasktransmission) |
| <a id="urgency"></a>**urgency**<br/>The source gives no description. | <sub>0..1</sub><br/>[Urgency](#urgency) | [Task](#task) |

## Enums


### AbilityCarrierRoleEnum

Individuals of the class AbilityCarrierRole.

| Text | Meaning: | Description |
| --- | --- | --- |
| TMO_Instance_AbilityCarrierRole_Requested | tmo:TMO_Instance_AbilityCarrierRole_Requested | The source gives no description. |
| TMO_Instance_AbilityCarrierRole_Required | tmo:TMO_Instance_AbilityCarrierRole_Required | The source gives no description. |
| TMO_Instance_AbilityCarrierRole_Used | tmo:TMO_Instance_AbilityCarrierRole_Used | The source gives no description. |

### AttachmentRoleEnum

Individuals of the class AttachmentRole.

| Text | Meaning: | Description |
| --- | --- | --- |
| TMO_Instance_AttachmentRole_Desired_Requested | tmo:TMO_Instance_AttachmentRole_Desired_Requested | The source gives no description. |
| TMO_Instance_AttachmentRole_Related | tmo:TMO_Instance_AttachmentRole_Related | The source gives no description. |
| TMO_Instance_AttachmentRole_Required | tmo:TMO_Instance_AttachmentRole_Required | The source gives no description. |
| TMO_Instance_AttachmentRole_Used | tmo:TMO_Instance_AttachmentRole_Used | The source gives no description. |

### DelegabilityEnum

Individuals of the class Delegability.

| Text | Meaning: | Description |
| --- | --- | --- |
| TMO_Instance_Delegability_High | tmo:TMO_Instance_Delegability_High | The source gives no description. |
| TMO_Instance_Delegability_Low | tmo:TMO_Instance_Delegability_Low | The source gives no description. |
| TMO_Instance_Delegability_Medium | tmo:TMO_Instance_Delegability_Medium | The source gives no description. |
| TMO_Instance_Delegability_Never | tmo:TMO_Instance_Delegability_Never | The source gives no description. |
| TMO_Instance_Delegability_Unrestricted | tmo:TMO_Instance_Delegability_Unrestricted | The source gives no description. |

### ImportanceEnum

Individuals of the class Importance.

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

| Text | Meaning: | Description |
| --- | --- | --- |
| TMO_Instance_Priority_High | tmo:TMO_Instance_Priority_High | The source gives no description. |
| TMO_Instance_Priority_Low | tmo:TMO_Instance_Priority_Low | The source gives no description. |
| TMO_Instance_Priority_Medium | tmo:TMO_Instance_Priority_Medium | The source gives no description. |

### TaskContainerEnum

Individuals of the class TaskContainer.

| Text | Meaning: | Description |
| --- | --- | --- |
| TMO_Instance_TaskContainer_activetasks | tmo:TMO_Instance_TaskContainer_activetasks | The source gives no description. |
| TMO_Instance_TaskContainer_archive | tmo:TMO_Instance_TaskContainer_archive | The source gives no description. |
| TMO_Instance_TaskContainer_inbox | tmo:TMO_Instance_TaskContainer_inbox | The source gives no description. |
| TMO_Instance_TaskContainer_outbox | tmo:TMO_Instance_TaskContainer_outbox | The source gives no description. |
| TMO_Instance_TaskContainer_trashtasks | tmo:TMO_Instance_TaskContainer_trashtasks | The source gives no description. |

### TaskPrivacyStateEnum

Individuals of the class TaskPrivacyState.

| Text | Meaning: | Description |
| --- | --- | --- |
| TMO_Instance_TaskPrivacy_Private | tmo:TMO_Instance_TaskPrivacy_Private | The source gives no description. |
| TMO_Instance_TaskPrivacy_Professional | tmo:TMO_Instance_TaskPrivacy_Professional | The source gives no description. |

### TaskStateEnum

Individuals of the class TaskState.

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

| Text | Meaning: | Description |
| --- | --- | --- |
| TMO_Instance_TransmissionType_Delegation | tmo:TMO_Instance_TransmissionType_Delegation | The source gives no description. |
| TMO_Instance_TransmissionType_Join | tmo:TMO_Instance_TransmissionType_Join | The source gives no description. |
| TMO_Instance_TransmissionType_Transfer | tmo:TMO_Instance_TransmissionType_Transfer | The source gives no description. |

### UrgencyEnum

Individuals of the class Urgency.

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

