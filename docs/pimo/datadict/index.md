
# PIMO


**metamodel version:** 1.12.0

**version:** 0.1.0


The PIMO vocabulary, adapted from its upstream source.


## Class Diagram

![class_diagram](images/class_diagram.svg)

## ERD Diagram

![erd_diagram](images/erd_diagram.svg)

## Classes


### Agent

An agent (eg. person, group, software or physical artifact). The Agent class is the class of agents; things that do stuff. A well known sub-class is Person, representing people. Other kinds of agents include Organization and Group.
(inspired by FOAF).
Agent is not a subclass of NAO:Party.

![class_agent_erd](images/class_agent_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[datatypeProperty](#datatypeproperty)** | <sub>0..\*</sub> | [Resource](#resource) | The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[groundingOccurrence](#groundingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing, one InformationElement can be the groundingOccurrence of only one Thing. |
| **[hasDeprecatedRepresentation](#hasdeprecatedrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type. |
| **[hasFolder](#hasfolder)** | <sub>0..\*</sub> | [Resource](#resource) | Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or suggest the folder for new documents related to the Thing or Class. |
| **[hasOtherRepresentation](#hasotherrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations). This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object). hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive). For example, the URI of a foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world. TODO: rename this to subjectIndicatorRef to resemble topic maps ideas? |
| **[hasPart](#haspart)** | <sub>0..\*</sub> | [Thing](#thing) | The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive |
| **[hasTag](#hastag)** | <sub>0..\*</sub> | [Tag](#tag) | The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object. Similar semantics as skos:subject. |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[isRelated](#isrelated)** | <sub>0..\*</sub> | [Thing](#thing) | The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive. |
| **[objectProperty](#objectproperty)** | <sub>0..\*</sub> | [Thing](#thing) | The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[occurrence](#occurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations. |
| **[partOf](#partof)** | <sub>0..\*</sub> | [Thing](#thing) | This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. |
| **[referencingOccurrence](#referencingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity. The more formal hasOtherRepresentation property can be used when an ontology about the subject exists. |
| **[wikiText](#wikitext)** | <sub>0..1</sub> | string | A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format). |
| **[createdPimo](#createdpimo)** | <sub>0..\*</sub> | [PersonalInformationModel](#personalinformationmodel) | The creator of the Personal Information Model. The human being whose mental models are represented in the PIMO. |
| **[isOrganizationMemberOf](#isorganizationmemberof)** | <sub>0..\*</sub> | [Organization](#organization) | The subject person or organozation (Agent) is member of the object organization. |

#### Parents

 * [Thing](#thing) - Entities that are in the direct attention of the user when doing knowledge work.

#### Children

 * [Organization](#organization) - An administrative and functional structure (as a business or a political party). (Definition from Merriam-Webster)
 * [Person](#person) - Represents a person. Either living, dead, real or imaginary. (Definition from foaf:Person)
 * [PersonGroup](#persongroup) - A group of Persons. They are connected to each other by sharing a common attribute, for example they all belong to the same organization or have a common interest. Refer to pimo:Collection for more information about defining collections.

#### Referenced by:

 *  **[PersonalInformationModel](#personalinformationmodel)** : creator  <sub>1..1</sub> 
 *  **[Organization](#organization)** : hasOrganizationMember  <sub>0..\*</sub> 




### Association

An association between two or more pimo-things. This is used to model n-ary relations and metadata about relations. For example, the asociation of a person being organizational member is only effectual within a period of time (after the person joined the organization and before the person left the organization). There can be multiple periods of time when associations are valid.

![class_association_erd](images/class_association_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[associationEffectual](#associationeffectual)** | <sub>0..\*</sub> | [Resource](#resource) | During which time is this association effective? If omitted, the association is always effective. Start time and end-time may be left open, an open start time indicates that the fact is unknown, an open end-time indicates that the end-date is either unknown or the association has not ended. There can be multiple effectual periods. |
| **[associationMember](#associationmember)** | <sub>0..\*</sub> | [Thing](#thing) | An super-property of all roles that an entity can have in an association. Member is the generic role of a thing in an association. Association subclasses should define sub-properties of this property. Associations can have Things as |

#### Parents

 * [ClassOrThingOrPropertyOrAssociation](#classorthingorpropertyorassociation) - Superclass of resources that can be generated by the user.

#### Children

 * [PersonRole](#personrole) - A person takes a certain role in a given context. The role can be that of "a mentor or another person" or "giving a talk at a meeting", etc.




### Attendee

The role of someone attending a social event.

![class_attendee_erd](images/class_attendee_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[associationEffectual](#associationeffectual)** | <sub>0..\*</sub> | [Resource](#resource) | During which time is this association effective? If omitted, the association is always effective. Start time and end-time may be left open, an open start time indicates that the fact is unknown, an open end-time indicates that the end-date is either unknown or the association has not ended. There can be multiple effectual periods. |
| **[associationMember](#associationmember)** | <sub>0..\*</sub> | [Thing](#thing) | An super-property of all roles that an entity can have in an association. Member is the generic role of a thing in an association. Association subclasses should define sub-properties of this property. Associations can have Things as |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[roleContext](#rolecontext)** | <sub>0..\*</sub> | [Thing](#thing) | The context where the role-holder impersonates this role. For example, the company where a person is employed. |
| **[roleHolder](#roleholder)** | <sub>0..\*</sub> | [Person](#person) | the person taking the role |
| **[attendingMeeting](#attendingmeeting)** | <sub>0..\*</sub> | [SocialEvent](#socialevent) | the attended meeting |

#### Parents

 * [PersonRole](#personrole) - A person takes a certain role in a given context. The role can be that of "a mentor or another person" or "giving a talk at a meeting", etc.




### BlogPost

A blog note. You just want to write something down right now and need a place to do that. Add a blog-note! This is an example class for a document type, there are more detailled ontologies to model Blog-Posts (like SIOC).

![class_blogpost_erd](images/class_blogpost_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[datatypeProperty](#datatypeproperty)** | <sub>0..\*</sub> | [Resource](#resource) | The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[groundingOccurrence](#groundingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing, one InformationElement can be the groundingOccurrence of only one Thing. |
| **[hasDeprecatedRepresentation](#hasdeprecatedrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type. |
| **[hasFolder](#hasfolder)** | <sub>0..\*</sub> | [Resource](#resource) | Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or suggest the folder for new documents related to the Thing or Class. |
| **[hasOtherRepresentation](#hasotherrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations). This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object). hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive). For example, the URI of a foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world. TODO: rename this to subjectIndicatorRef to resemble topic maps ideas? |
| **[hasPart](#haspart)** | <sub>0..\*</sub> | [Thing](#thing) | The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive |
| **[hasTag](#hastag)** | <sub>0..\*</sub> | [Tag](#tag) | The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object. Similar semantics as skos:subject. |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[isRelated](#isrelated)** | <sub>0..\*</sub> | [Thing](#thing) | The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive. |
| **[objectProperty](#objectproperty)** | <sub>0..\*</sub> | [Thing](#thing) | The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[occurrence](#occurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations. |
| **[partOf](#partof)** | <sub>0..\*</sub> | [Thing](#thing) | This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. |
| **[referencingOccurrence](#referencingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity. The more formal hasOtherRepresentation property can be used when an ontology about the subject exists. |
| **[wikiText](#wikitext)** | <sub>0..1</sub> | string | A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format). |

#### Parents

 * [Document](#document) - A generic document. This is a placeholder class for document-management domain ontologies to subclass. Create more and specified subclasses of pimo:Document for the document types in your domain. Documents are typically instances of both NFO:Document (modeling the information element used to store the document) and a LogicalMediaType subclass. Two examples are given for what to model here: a contract for a business domain, a BlogPost for an informal domain.




### Building

A structure that has a roof and walls and stands more or less permanently in one place; "there was a three-story building on the corner"; "it was an imposing edifice". (Definition from SUMO).

![class_building_erd](images/class_building_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[containsLocation](#containslocation)** | <sub>0..\*</sub> | [Location](#location) | The subject location contains the object location. For example, a building contains a room or a country contains a city. |
| **[datatypeProperty](#datatypeproperty)** | <sub>0..\*</sub> | [Resource](#resource) | The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[groundingOccurrence](#groundingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing, one InformationElement can be the groundingOccurrence of only one Thing. |
| **[hasDeprecatedRepresentation](#hasdeprecatedrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type. |
| **[hasFolder](#hasfolder)** | <sub>0..\*</sub> | [Resource](#resource) | Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or suggest the folder for new documents related to the Thing or Class. |
| **[hasOtherRepresentation](#hasotherrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations). This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object). hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive). For example, the URI of a foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world. TODO: rename this to subjectIndicatorRef to resemble topic maps ideas? |
| **[hasPart](#haspart)** | <sub>0..\*</sub> | [Thing](#thing) | The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive |
| **[hasTag](#hastag)** | <sub>0..\*</sub> | [Tag](#tag) | The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object. Similar semantics as skos:subject. |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[isLocationOf](#islocationof)** | <sub>0..\*</sub> | [Thing](#thing) | The subject location is the current location of the object. |
| **[isRelated](#isrelated)** | <sub>0..\*</sub> | [Thing](#thing) | The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive. |
| **[locatedWithin](#locatedwithin)** | <sub>0..\*</sub> | [Location](#location) | The subject location is contained within the object location. For example, a room is located within a building or a city is located within a country. |
| **[objectProperty](#objectproperty)** | <sub>0..\*</sub> | [Thing](#thing) | The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[occurrence](#occurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations. |
| **[partOf](#partof)** | <sub>0..\*</sub> | [Thing](#thing) | This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. |
| **[referencingOccurrence](#referencingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity. The more formal hasOtherRepresentation property can be used when an ontology about the subject exists. |
| **[wikiText](#wikitext)** | <sub>0..1</sub> | string | A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format). |

#### Parents

 * [Location](#location) - A physical location. Subclasses are modeled for the most common locations humans work in: Building, City, Country, Room, State. This selection is intended to be applicable cross-cultural and cross-domain. City is a prototype that can be further refined for villages, etc. Subclass of a WGS84:SpatialThing, can have geo-coordinates.




### City

A large and densely populated urban area; may include several independent administrative districts; "Ancient Troy was a great city". (Definition from SUMO)

![class_city_erd](images/class_city_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[containsLocation](#containslocation)** | <sub>0..\*</sub> | [Location](#location) | The subject location contains the object location. For example, a building contains a room or a country contains a city. |
| **[datatypeProperty](#datatypeproperty)** | <sub>0..\*</sub> | [Resource](#resource) | The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[groundingOccurrence](#groundingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing, one InformationElement can be the groundingOccurrence of only one Thing. |
| **[hasDeprecatedRepresentation](#hasdeprecatedrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type. |
| **[hasFolder](#hasfolder)** | <sub>0..\*</sub> | [Resource](#resource) | Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or suggest the folder for new documents related to the Thing or Class. |
| **[hasOtherRepresentation](#hasotherrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations). This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object). hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive). For example, the URI of a foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world. TODO: rename this to subjectIndicatorRef to resemble topic maps ideas? |
| **[hasPart](#haspart)** | <sub>0..\*</sub> | [Thing](#thing) | The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive |
| **[hasTag](#hastag)** | <sub>0..\*</sub> | [Tag](#tag) | The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object. Similar semantics as skos:subject. |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[isLocationOf](#islocationof)** | <sub>0..\*</sub> | [Thing](#thing) | The subject location is the current location of the object. |
| **[isRelated](#isrelated)** | <sub>0..\*</sub> | [Thing](#thing) | The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive. |
| **[locatedWithin](#locatedwithin)** | <sub>0..\*</sub> | [Location](#location) | The subject location is contained within the object location. For example, a room is located within a building or a city is located within a country. |
| **[objectProperty](#objectproperty)** | <sub>0..\*</sub> | [Thing](#thing) | The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[occurrence](#occurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations. |
| **[partOf](#partof)** | <sub>0..\*</sub> | [Thing](#thing) | This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. |
| **[referencingOccurrence](#referencingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity. The more formal hasOtherRepresentation property can be used when an ontology about the subject exists. |
| **[wikiText](#wikitext)** | <sub>0..1</sub> | string | A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format). |

#### Parents

 * [Location](#location) - A physical location. Subclasses are modeled for the most common locations humans work in: Building, City, Country, Room, State. This selection is intended to be applicable cross-cultural and cross-domain. City is a prototype that can be further refined for villages, etc. Subclass of a WGS84:SpatialThing, can have geo-coordinates.




### ClassOrThing

Superclass of class and thing. To add properties to both class and thing.

![class_classorthing_erd](images/class_classorthing_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[hasFolder](#hasfolder)** | <sub>0..\*</sub> | [Resource](#resource) | Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or suggest the folder for new documents related to the Thing or Class. |
| **[wikiText](#wikitext)** | <sub>0..1</sub> | string | A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format). |

#### Parents

 * [ClassOrThingOrPropertyOrAssociation](#classorthingorpropertyorassociation) - Superclass of resources that can be generated by the user.

#### Children

 * [Thing](#thing) - Entities that are in the direct attention of the user when doing knowledge work.




### ClassOrThingOrPropertyOrAssociation

Superclass of resources that can be generated by the user.

![class_classorthingorpropertyorassociation_erd](images/class_classorthingorpropertyorassociation_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Children

 * [Association](#association) - An association between two or more pimo-things. This is used to model n-ary relations and metadata about relations. For example, the asociation of a person being organizational member is only effectual within a period of time (after the person joined the organization and before the person left the organization). There can be multiple periods of time when associations are valid.
 * [ClassOrThing](#classorthing) - Superclass of class and thing. To add properties to both class and thing.




### ClassRole

Roles of classes in PIMO: concrete instances are Abstract and Concrete.


#### Local class diagram

![class_classrole_local](images/class_classrole_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:





### Collection

A collection of Things, independent of their class. The items in the collection share a common property. Which property may be modelled explicitly or mentioned in the description of the Collection. The requirement of explicit modelling the semantic meaning of the collection is not mandatory, as collections can be created ad-hoc. Implizit modelling can be applied by the system by learning the properties. For example, a Collection of "Coworkers" could be defined as that all elements must be of class "Person" and have an attribute "work for the same Organization as the user". Further standards can be used to model these attributes.

![class_collection_erd](images/class_collection_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[datatypeProperty](#datatypeproperty)** | <sub>0..\*</sub> | [Resource](#resource) | The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[groundingOccurrence](#groundingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing, one InformationElement can be the groundingOccurrence of only one Thing. |
| **[hasDeprecatedRepresentation](#hasdeprecatedrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type. |
| **[hasFolder](#hasfolder)** | <sub>0..\*</sub> | [Resource](#resource) | Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or suggest the folder for new documents related to the Thing or Class. |
| **[hasOtherRepresentation](#hasotherrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations). This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object). hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive). For example, the URI of a foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world. TODO: rename this to subjectIndicatorRef to resemble topic maps ideas? |
| **[hasPart](#haspart)** | <sub>0..\*</sub> | [Thing](#thing) | The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive |
| **[hasTag](#hastag)** | <sub>0..\*</sub> | [Tag](#tag) | The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object. Similar semantics as skos:subject. |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[isRelated](#isrelated)** | <sub>0..\*</sub> | [Thing](#thing) | The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive. |
| **[objectProperty](#objectproperty)** | <sub>0..\*</sub> | [Thing](#thing) | The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[occurrence](#occurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations. |
| **[partOf](#partof)** | <sub>0..\*</sub> | [Thing](#thing) | This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. |
| **[referencingOccurrence](#referencingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity. The more formal hasOtherRepresentation property can be used when an ontology about the subject exists. |
| **[wikiText](#wikitext)** | <sub>0..1</sub> | string | A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format). |

#### Parents

 * [Thing](#thing) - Entities that are in the direct attention of the user when doing knowledge work.

#### Used as mixin by

 * [PersonGroup](#persongroup) - A group of Persons. They are connected to each other by sharing a common attribute, for example they all belong to the same organization or have a common interest. Refer to pimo:Collection for more information about defining collections.




### Contract

A binding agreement between two or more persons that is enforceable by law. (Definition from SUMO). This is an example class for a document type, there are more detailled ontologies to model Contracts.

![class_contract_erd](images/class_contract_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[datatypeProperty](#datatypeproperty)** | <sub>0..\*</sub> | [Resource](#resource) | The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[groundingOccurrence](#groundingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing, one InformationElement can be the groundingOccurrence of only one Thing. |
| **[hasDeprecatedRepresentation](#hasdeprecatedrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type. |
| **[hasFolder](#hasfolder)** | <sub>0..\*</sub> | [Resource](#resource) | Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or suggest the folder for new documents related to the Thing or Class. |
| **[hasOtherRepresentation](#hasotherrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations). This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object). hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive). For example, the URI of a foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world. TODO: rename this to subjectIndicatorRef to resemble topic maps ideas? |
| **[hasPart](#haspart)** | <sub>0..\*</sub> | [Thing](#thing) | The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive |
| **[hasTag](#hastag)** | <sub>0..\*</sub> | [Tag](#tag) | The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object. Similar semantics as skos:subject. |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[isRelated](#isrelated)** | <sub>0..\*</sub> | [Thing](#thing) | The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive. |
| **[objectProperty](#objectproperty)** | <sub>0..\*</sub> | [Thing](#thing) | The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[occurrence](#occurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations. |
| **[partOf](#partof)** | <sub>0..\*</sub> | [Thing](#thing) | This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. |
| **[referencingOccurrence](#referencingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity. The more formal hasOtherRepresentation property can be used when an ontology about the subject exists. |
| **[wikiText](#wikitext)** | <sub>0..1</sub> | string | A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format). |

#### Parents

 * [Document](#document) - A generic document. This is a placeholder class for document-management domain ontologies to subclass. Create more and specified subclasses of pimo:Document for the document types in your domain. Documents are typically instances of both NFO:Document (modeling the information element used to store the document) and a LogicalMediaType subclass. Two examples are given for what to model here: a contract for a business domain, a BlogPost for an informal domain.




### Country

The territory occupied by a nation; "he returned to the land of his birth"; "he visited several European countries". (Definition from SUMO)

![class_country_erd](images/class_country_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[containsLocation](#containslocation)** | <sub>0..\*</sub> | [Location](#location) | The subject location contains the object location. For example, a building contains a room or a country contains a city. |
| **[datatypeProperty](#datatypeproperty)** | <sub>0..\*</sub> | [Resource](#resource) | The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[groundingOccurrence](#groundingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing, one InformationElement can be the groundingOccurrence of only one Thing. |
| **[hasDeprecatedRepresentation](#hasdeprecatedrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type. |
| **[hasFolder](#hasfolder)** | <sub>0..\*</sub> | [Resource](#resource) | Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or suggest the folder for new documents related to the Thing or Class. |
| **[hasOtherRepresentation](#hasotherrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations). This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object). hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive). For example, the URI of a foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world. TODO: rename this to subjectIndicatorRef to resemble topic maps ideas? |
| **[hasPart](#haspart)** | <sub>0..\*</sub> | [Thing](#thing) | The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive |
| **[hasTag](#hastag)** | <sub>0..\*</sub> | [Tag](#tag) | The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object. Similar semantics as skos:subject. |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[isLocationOf](#islocationof)** | <sub>0..\*</sub> | [Thing](#thing) | The subject location is the current location of the object. |
| **[isRelated](#isrelated)** | <sub>0..\*</sub> | [Thing](#thing) | The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive. |
| **[locatedWithin](#locatedwithin)** | <sub>0..\*</sub> | [Location](#location) | The subject location is contained within the object location. For example, a room is located within a building or a city is located within a country. |
| **[objectProperty](#objectproperty)** | <sub>0..\*</sub> | [Thing](#thing) | The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[occurrence](#occurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations. |
| **[partOf](#partof)** | <sub>0..\*</sub> | [Thing](#thing) | This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. |
| **[referencingOccurrence](#referencingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity. The more formal hasOtherRepresentation property can be used when an ontology about the subject exists. |
| **[wikiText](#wikitext)** | <sub>0..1</sub> | string | A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format). |

#### Parents

 * [Location](#location) - A physical location. Subclasses are modeled for the most common locations humans work in: Building, City, Country, Room, State. This selection is intended to be applicable cross-cultural and cross-domain. City is a prototype that can be further refined for villages, etc. Subclass of a WGS84:SpatialThing, can have geo-coordinates.




### Document

A generic document. This is a placeholder class for document-management domain ontologies to subclass. Create more and specified subclasses of pimo:Document for the document types in your domain. Documents are typically instances of both NFO:Document (modeling the information element used to store the document) and a LogicalMediaType subclass. Two examples are given for what to model here: a contract for a business domain, a BlogPost for an informal domain.

![class_document_erd](images/class_document_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[datatypeProperty](#datatypeproperty)** | <sub>0..\*</sub> | [Resource](#resource) | The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[groundingOccurrence](#groundingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing, one InformationElement can be the groundingOccurrence of only one Thing. |
| **[hasDeprecatedRepresentation](#hasdeprecatedrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type. |
| **[hasFolder](#hasfolder)** | <sub>0..\*</sub> | [Resource](#resource) | Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or suggest the folder for new documents related to the Thing or Class. |
| **[hasOtherRepresentation](#hasotherrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations). This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object). hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive). For example, the URI of a foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world. TODO: rename this to subjectIndicatorRef to resemble topic maps ideas? |
| **[hasPart](#haspart)** | <sub>0..\*</sub> | [Thing](#thing) | The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive |
| **[hasTag](#hastag)** | <sub>0..\*</sub> | [Tag](#tag) | The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object. Similar semantics as skos:subject. |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[isRelated](#isrelated)** | <sub>0..\*</sub> | [Thing](#thing) | The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive. |
| **[objectProperty](#objectproperty)** | <sub>0..\*</sub> | [Thing](#thing) | The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[occurrence](#occurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations. |
| **[partOf](#partof)** | <sub>0..\*</sub> | [Thing](#thing) | This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. |
| **[referencingOccurrence](#referencingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity. The more formal hasOtherRepresentation property can be used when an ontology about the subject exists. |
| **[wikiText](#wikitext)** | <sub>0..1</sub> | string | A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format). |

#### Parents

 * [LogicalMediaType](#logicalmediatype) - Logical media types represent the content aspect of information elements e.g. a flyer, a contract, a promotional video, a todo list.  The user can create new logical media types dependend on their domain: a salesman will need MarketingFlyer, Offer, Invoice while a student might create Report, Thesis and Homework. This is independent from the information element and data object (NIE/NFO) in which the media type will be stored. The same contract can be stored in a PDF file, a text file, or an HTML website.

#### Children

 * [BlogPost](#blogpost) - A blog note. You just want to write something down right now and need a place to do that. Add a blog-note! This is an example class for a document type, there are more detailled ontologies to model Blog-Posts (like SIOC).
 * [Contract](#contract) - A binding agreement between two or more persons that is enforceable by law. (Definition from SUMO). This is an example class for a document type, there are more detailled ontologies to model Contracts.
 * [Note](#note) - A note. The textual contents of the note should be expressed in the nao:description value of the note.




### Event

Something that happens
An Event is conceived as compact in time. (Definition from Merriam-Webster)

![class_event_erd](images/class_event_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[datatypeProperty](#datatypeproperty)** | <sub>0..\*</sub> | [Resource](#resource) | The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[dtend](#dtend)** | <sub>0..\*</sub> | datetime | This property specifies the date and time when a process ends. Inspired by NCAL:dtend. |
| **[dtstart](#dtstart)** | <sub>0..\*</sub> | datetime | This property specifies when the process begins. Inspired by NCAL:dtstart. |
| **[duration](#duration)** | <sub>0..\*</sub> | xsdDuration | The duration of the process (meeting, event, etc). Difference between start and end time. |
| **[groundingOccurrence](#groundingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing, one InformationElement can be the groundingOccurrence of only one Thing. |
| **[hasDeprecatedRepresentation](#hasdeprecatedrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type. |
| **[hasFolder](#hasfolder)** | <sub>0..\*</sub> | [Resource](#resource) | Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or suggest the folder for new documents related to the Thing or Class. |
| **[hasOtherRepresentation](#hasotherrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations). This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object). hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive). For example, the URI of a foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world. TODO: rename this to subjectIndicatorRef to resemble topic maps ideas? |
| **[hasPart](#haspart)** | <sub>0..\*</sub> | [Thing](#thing) | The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive |
| **[hasTag](#hastag)** | <sub>0..\*</sub> | [Tag](#tag) | The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object. Similar semantics as skos:subject. |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[isRelated](#isrelated)** | <sub>0..\*</sub> | [Thing](#thing) | The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive. |
| **[objectProperty](#objectproperty)** | <sub>0..\*</sub> | [Thing](#thing) | The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[occurrence](#occurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations. |
| **[partOf](#partof)** | <sub>0..\*</sub> | [Thing](#thing) | This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. |
| **[referencingOccurrence](#referencingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity. The more formal hasOtherRepresentation property can be used when an ontology about the subject exists. |
| **[wikiText](#wikitext)** | <sub>0..1</sub> | string | A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format). |

#### Parents

 * [ProcessConcept](#processconcept) - Concepts that relate to a series of actions or operations conducing to an end. Abstract class. Defines optional start and endtime properties, names taken from NCAL.

#### Children

 * [SocialEvent](#socialevent) - A social occasion or activity. (Definition from Merriam-Webster)




### Locatable

Things that can be at a location. Abstract class, use it as a superclass of things that can be placed in physical space.

![class_locatable_erd](images/class_locatable_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[datatypeProperty](#datatypeproperty)** | <sub>0..\*</sub> | [Resource](#resource) | The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[groundingOccurrence](#groundingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing, one InformationElement can be the groundingOccurrence of only one Thing. |
| **[hasDeprecatedRepresentation](#hasdeprecatedrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type. |
| **[hasFolder](#hasfolder)** | <sub>0..\*</sub> | [Resource](#resource) | Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or suggest the folder for new documents related to the Thing or Class. |
| **[hasOtherRepresentation](#hasotherrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations). This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object). hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive). For example, the URI of a foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world. TODO: rename this to subjectIndicatorRef to resemble topic maps ideas? |
| **[hasPart](#haspart)** | <sub>0..\*</sub> | [Thing](#thing) | The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive |
| **[hasTag](#hastag)** | <sub>0..\*</sub> | [Tag](#tag) | The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object. Similar semantics as skos:subject. |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[isRelated](#isrelated)** | <sub>0..\*</sub> | [Thing](#thing) | The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive. |
| **[objectProperty](#objectproperty)** | <sub>0..\*</sub> | [Thing](#thing) | The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[occurrence](#occurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations. |
| **[partOf](#partof)** | <sub>0..\*</sub> | [Thing](#thing) | This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. |
| **[referencingOccurrence](#referencingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity. The more formal hasOtherRepresentation property can be used when an ontology about the subject exists. |
| **[wikiText](#wikitext)** | <sub>0..1</sub> | string | A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format). |
| **[hasLocation](#haslocation)** | <sub>0..\*</sub> | [Location](#location) | The subject thing is currently located at the object location. |

#### Parents

 * [Thing](#thing) - Entities that are in the direct attention of the user when doing knowledge work.

#### Used as mixin by

 * [Organization](#organization) - An administrative and functional structure (as a business or a political party). (Definition from Merriam-Webster)
 * [Person](#person) - Represents a person. Either living, dead, real or imaginary. (Definition from foaf:Person)
 * [SocialEvent](#socialevent) - A social occasion or activity. (Definition from Merriam-Webster)




### Location

A physical location. Subclasses are modeled for the most common locations humans work in: Building, City, Country, Room, State. This selection is intended to be applicable cross-cultural and cross-domain. City is a prototype that can be further refined for villages, etc. Subclass of a WGS84:SpatialThing, can have geo-coordinates.

![class_location_erd](images/class_location_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[datatypeProperty](#datatypeproperty)** | <sub>0..\*</sub> | [Resource](#resource) | The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[groundingOccurrence](#groundingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing, one InformationElement can be the groundingOccurrence of only one Thing. |
| **[hasDeprecatedRepresentation](#hasdeprecatedrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type. |
| **[hasFolder](#hasfolder)** | <sub>0..\*</sub> | [Resource](#resource) | Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or suggest the folder for new documents related to the Thing or Class. |
| **[hasOtherRepresentation](#hasotherrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations). This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object). hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive). For example, the URI of a foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world. TODO: rename this to subjectIndicatorRef to resemble topic maps ideas? |
| **[hasPart](#haspart)** | <sub>0..\*</sub> | [Thing](#thing) | The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive |
| **[hasTag](#hastag)** | <sub>0..\*</sub> | [Tag](#tag) | The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object. Similar semantics as skos:subject. |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[isRelated](#isrelated)** | <sub>0..\*</sub> | [Thing](#thing) | The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive. |
| **[objectProperty](#objectproperty)** | <sub>0..\*</sub> | [Thing](#thing) | The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[occurrence](#occurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations. |
| **[partOf](#partof)** | <sub>0..\*</sub> | [Thing](#thing) | This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. |
| **[referencingOccurrence](#referencingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity. The more formal hasOtherRepresentation property can be used when an ontology about the subject exists. |
| **[wikiText](#wikitext)** | <sub>0..1</sub> | string | A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format). |
| **[containsLocation](#containslocation)** | <sub>0..\*</sub> | [Location](#location) | The subject location contains the object location. For example, a building contains a room or a country contains a city. |
| **[isLocationOf](#islocationof)** | <sub>0..\*</sub> | [Thing](#thing) | The subject location is the current location of the object. |
| **[locatedWithin](#locatedwithin)** | <sub>0..\*</sub> | [Location](#location) | The subject location is contained within the object location. For example, a room is located within a building or a city is located within a country. |

#### Parents

 * [Thing](#thing) - Entities that are in the direct attention of the user when doing knowledge work.

#### Children

 * [Building](#building) - A structure that has a roof and walls and stands more or less permanently in one place; "there was a three-story building on the corner"; "it was an imposing edifice". (Definition from SUMO).
 * [City](#city) - A large and densely populated urban area; may include several independent administrative districts; "Ancient Troy was a great city". (Definition from SUMO)
 * [Country](#country) - The territory occupied by a nation; "he returned to the land of his birth"; "he visited several European countries". (Definition from SUMO)
 * [Room](#room) - A properPart of a Building which is separated from the exterior of the Building and/or other Rooms of the Building by walls. Some Rooms may have a specific purpose, e.g. sleeping, bathing, cooking, entertainment, etc. (Definition from SUMO).
 * [State](#state) - Administrative subdivisions of a Nation that are broader than any other political subdivisions that may exist. This Class includes the states of the United States, as well as the provinces of Canada and European countries. (Definition from SUMO).

#### Referenced by:

 *  **[Location](#location)** : containsLocation  <sub>0..\*</sub> 
 *  **[Locatable](#locatable)** : hasLocation  <sub>0..1</sub> 
 *  **[Location](#location)** : locatedWithin  <sub>0..\*</sub> 




### LogicalMediaType

Logical media types represent the content aspect of information elements e.g. a flyer, a contract, a promotional video, a todo list.  The user can create new logical media types dependend on their domain: a salesman will need MarketingFlyer, Offer, Invoice while a student might create Report, Thesis and Homework. This is independent from the information element and data object (NIE/NFO) in which the media type will be stored. The same contract can be stored in a PDF file, a text file, or an HTML website.
The groundingOccurrence of a LogicalMediaType is the Document that stores the content.

![class_logicalmediatype_erd](images/class_logicalmediatype_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[datatypeProperty](#datatypeproperty)** | <sub>0..\*</sub> | [Resource](#resource) | The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[groundingOccurrence](#groundingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing, one InformationElement can be the groundingOccurrence of only one Thing. |
| **[hasDeprecatedRepresentation](#hasdeprecatedrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type. |
| **[hasFolder](#hasfolder)** | <sub>0..\*</sub> | [Resource](#resource) | Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or suggest the folder for new documents related to the Thing or Class. |
| **[hasOtherRepresentation](#hasotherrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations). This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object). hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive). For example, the URI of a foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world. TODO: rename this to subjectIndicatorRef to resemble topic maps ideas? |
| **[hasPart](#haspart)** | <sub>0..\*</sub> | [Thing](#thing) | The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive |
| **[hasTag](#hastag)** | <sub>0..\*</sub> | [Tag](#tag) | The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object. Similar semantics as skos:subject. |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[isRelated](#isrelated)** | <sub>0..\*</sub> | [Thing](#thing) | The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive. |
| **[objectProperty](#objectproperty)** | <sub>0..\*</sub> | [Thing](#thing) | The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[occurrence](#occurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations. |
| **[partOf](#partof)** | <sub>0..\*</sub> | [Thing](#thing) | This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. |
| **[referencingOccurrence](#referencingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity. The more formal hasOtherRepresentation property can be used when an ontology about the subject exists. |
| **[wikiText](#wikitext)** | <sub>0..1</sub> | string | A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format). |

#### Parents

 * [Thing](#thing) - Entities that are in the direct attention of the user when doing knowledge work.

#### Children

 * [Document](#document) - A generic document. This is a placeholder class for document-management domain ontologies to subclass. Create more and specified subclasses of pimo:Document for the document types in your domain. Documents are typically instances of both NFO:Document (modeling the information element used to store the document) and a LogicalMediaType subclass. Two examples are given for what to model here: a contract for a business domain, a BlogPost for an informal domain.




### Meeting

The social act of assembling for some common purpose; "his meeting with the salesman was the high point of his day". (Definition from SUMO)

![class_meeting_erd](images/class_meeting_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[attendee](#attendee)** | <sub>0..\*</sub> | [Person](#person) | A social event is attended by a person. |
| **[datatypeProperty](#datatypeproperty)** | <sub>0..\*</sub> | [Resource](#resource) | The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[dtend](#dtend)** | <sub>0..\*</sub> | datetime | This property specifies the date and time when a process ends. Inspired by NCAL:dtend. |
| **[dtstart](#dtstart)** | <sub>0..\*</sub> | datetime | This property specifies when the process begins. Inspired by NCAL:dtstart. |
| **[duration](#duration)** | <sub>0..\*</sub> | xsdDuration | The duration of the process (meeting, event, etc). Difference between start and end time. |
| **[groundingOccurrence](#groundingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing, one InformationElement can be the groundingOccurrence of only one Thing. |
| **[hasDeprecatedRepresentation](#hasdeprecatedrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type. |
| **[hasFolder](#hasfolder)** | <sub>0..\*</sub> | [Resource](#resource) | Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or suggest the folder for new documents related to the Thing or Class. |
| **[hasOtherRepresentation](#hasotherrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations). This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object). hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive). For example, the URI of a foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world. TODO: rename this to subjectIndicatorRef to resemble topic maps ideas? |
| **[hasPart](#haspart)** | <sub>0..\*</sub> | [Thing](#thing) | The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive |
| **[hasTag](#hastag)** | <sub>0..\*</sub> | [Tag](#tag) | The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object. Similar semantics as skos:subject. |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[isRelated](#isrelated)** | <sub>0..\*</sub> | [Thing](#thing) | The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive. |
| **[objectProperty](#objectproperty)** | <sub>0..\*</sub> | [Thing](#thing) | The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[occurrence](#occurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations. |
| **[partOf](#partof)** | <sub>0..\*</sub> | [Thing](#thing) | This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. |
| **[referencingOccurrence](#referencingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity. The more formal hasOtherRepresentation property can be used when an ontology about the subject exists. |
| **[wikiText](#wikitext)** | <sub>0..1</sub> | string | A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format). |
| **[hasLocation](#haslocation)** | <sub>0..\*</sub> | [Location](#location) | The subject thing is currently located at the object location. |

#### Parents

 * [SocialEvent](#socialevent) - A social occasion or activity. (Definition from Merriam-Webster)




### Note

A note. The textual contents of the note should be expressed in the nao:description value of the note.

![class_note_erd](images/class_note_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[datatypeProperty](#datatypeproperty)** | <sub>0..\*</sub> | [Resource](#resource) | The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[groundingOccurrence](#groundingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing, one InformationElement can be the groundingOccurrence of only one Thing. |
| **[hasDeprecatedRepresentation](#hasdeprecatedrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type. |
| **[hasFolder](#hasfolder)** | <sub>0..\*</sub> | [Resource](#resource) | Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or suggest the folder for new documents related to the Thing or Class. |
| **[hasOtherRepresentation](#hasotherrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations). This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object). hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive). For example, the URI of a foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world. TODO: rename this to subjectIndicatorRef to resemble topic maps ideas? |
| **[hasPart](#haspart)** | <sub>0..\*</sub> | [Thing](#thing) | The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive |
| **[hasTag](#hastag)** | <sub>0..\*</sub> | [Tag](#tag) | The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object. Similar semantics as skos:subject. |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[isRelated](#isrelated)** | <sub>0..\*</sub> | [Thing](#thing) | The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive. |
| **[objectProperty](#objectproperty)** | <sub>0..\*</sub> | [Thing](#thing) | The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[occurrence](#occurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations. |
| **[partOf](#partof)** | <sub>0..\*</sub> | [Thing](#thing) | This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. |
| **[referencingOccurrence](#referencingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity. The more formal hasOtherRepresentation property can be used when an ontology about the subject exists. |
| **[wikiText](#wikitext)** | <sub>0..1</sub> | string | A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format). |

#### Parents

 * [Document](#document) - A generic document. This is a placeholder class for document-management domain ontologies to subclass. Create more and specified subclasses of pimo:Document for the document types in your domain. Documents are typically instances of both NFO:Document (modeling the information element used to store the document) and a LogicalMediaType subclass. Two examples are given for what to model here: a contract for a business domain, a BlogPost for an informal domain.




### Organization

An administrative and functional structure (as a business or a political party). (Definition from Merriam-Webster)

![class_organization_erd](images/class_organization_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[createdPimo](#createdpimo)** | <sub>0..\*</sub> | [PersonalInformationModel](#personalinformationmodel) | The creator of the Personal Information Model. The human being whose mental models are represented in the PIMO. |
| **[datatypeProperty](#datatypeproperty)** | <sub>0..\*</sub> | [Resource](#resource) | The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[groundingOccurrence](#groundingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing, one InformationElement can be the groundingOccurrence of only one Thing. |
| **[hasDeprecatedRepresentation](#hasdeprecatedrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type. |
| **[hasFolder](#hasfolder)** | <sub>0..\*</sub> | [Resource](#resource) | Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or suggest the folder for new documents related to the Thing or Class. |
| **[hasOtherRepresentation](#hasotherrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations). This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object). hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive). For example, the URI of a foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world. TODO: rename this to subjectIndicatorRef to resemble topic maps ideas? |
| **[hasPart](#haspart)** | <sub>0..\*</sub> | [Thing](#thing) | The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive |
| **[hasTag](#hastag)** | <sub>0..\*</sub> | [Tag](#tag) | The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object. Similar semantics as skos:subject. |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[isOrganizationMemberOf](#isorganizationmemberof)** | <sub>0..\*</sub> | [Organization](#organization) | The subject person or organozation (Agent) is member of the object organization. |
| **[isRelated](#isrelated)** | <sub>0..\*</sub> | [Thing](#thing) | The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive. |
| **[objectProperty](#objectproperty)** | <sub>0..\*</sub> | [Thing](#thing) | The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[occurrence](#occurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations. |
| **[partOf](#partof)** | <sub>0..\*</sub> | [Thing](#thing) | This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. |
| **[referencingOccurrence](#referencingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity. The more formal hasOtherRepresentation property can be used when an ontology about the subject exists. |
| **[wikiText](#wikitext)** | <sub>0..1</sub> | string | A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format). |
| **[hasLocation](#haslocation)** | <sub>0..\*</sub> | [Location](#location) | The subject thing is currently located at the object location. |
| **[hasOrganizationMember](#hasorganizationmember)** | <sub>0..\*</sub> | [Agent](#agent) | The subject organization has the object person or organization (Agent) as a member. |

#### Parents

 * [Agent](#agent) - An agent (eg. person, group, software or physical artifact). The Agent class is the class of agents; things that do stuff. A well known sub-class is Person, representing people. Other kinds of agents include Organization and Group.

#### Uses

 *  mixin: [Locatable](#locatable) - Things that can be at a location. Abstract class, use it as a superclass of things that can be placed in physical space.

#### Referenced by:

 *  **[Agent](#agent)** : isOrganizationMemberOf  <sub>0..\*</sub> 
 *  **[OrganizationMember](#organizationmember)** : organization  <sub>0..\*</sub> 




### OrganizationMember

The role of one or multiple persons being a member in one or multiple organizations. Use pimo:organization and pimo:roleHolder to link to the organizations and persons.

![class_organizationmember_erd](images/class_organizationmember_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[associationEffectual](#associationeffectual)** | <sub>0..\*</sub> | [Resource](#resource) | During which time is this association effective? If omitted, the association is always effective. Start time and end-time may be left open, an open start time indicates that the fact is unknown, an open end-time indicates that the end-date is either unknown or the association has not ended. There can be multiple effectual periods. |
| **[associationMember](#associationmember)** | <sub>0..\*</sub> | [Thing](#thing) | An super-property of all roles that an entity can have in an association. Member is the generic role of a thing in an association. Association subclasses should define sub-properties of this property. Associations can have Things as |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[roleContext](#rolecontext)** | <sub>0..\*</sub> | [Thing](#thing) | The context where the role-holder impersonates this role. For example, the company where a person is employed. |
| **[roleHolder](#roleholder)** | <sub>0..\*</sub> | [Person](#person) | the person taking the role |
| **[organization](#organization)** | <sub>0..\*</sub> | [Organization](#organization) | relation to the organization in an OrganizationMember association. |

#### Parents

 * [PersonRole](#personrole) - A person takes a certain role in a given context. The role can be that of "a mentor or another person" or "giving a talk at a meeting", etc.




### Person

Represents a person. Either living, dead, real or imaginary. (Definition from foaf:Person)

![class_person_erd](images/class_person_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[createdPimo](#createdpimo)** | <sub>0..\*</sub> | [PersonalInformationModel](#personalinformationmodel) | The creator of the Personal Information Model. The human being whose mental models are represented in the PIMO. |
| **[datatypeProperty](#datatypeproperty)** | <sub>0..\*</sub> | [Resource](#resource) | The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[groundingOccurrence](#groundingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing, one InformationElement can be the groundingOccurrence of only one Thing. |
| **[hasDeprecatedRepresentation](#hasdeprecatedrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type. |
| **[hasFolder](#hasfolder)** | <sub>0..\*</sub> | [Resource](#resource) | Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or suggest the folder for new documents related to the Thing or Class. |
| **[hasOtherRepresentation](#hasotherrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations). This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object). hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive). For example, the URI of a foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world. TODO: rename this to subjectIndicatorRef to resemble topic maps ideas? |
| **[hasPart](#haspart)** | <sub>0..\*</sub> | [Thing](#thing) | The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive |
| **[hasTag](#hastag)** | <sub>0..\*</sub> | [Tag](#tag) | The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object. Similar semantics as skos:subject. |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[isOrganizationMemberOf](#isorganizationmemberof)** | <sub>0..\*</sub> | [Organization](#organization) | The subject person or organozation (Agent) is member of the object organization. |
| **[isRelated](#isrelated)** | <sub>0..\*</sub> | [Thing](#thing) | The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive. |
| **[objectProperty](#objectproperty)** | <sub>0..\*</sub> | [Thing](#thing) | The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[occurrence](#occurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations. |
| **[partOf](#partof)** | <sub>0..\*</sub> | [Thing](#thing) | This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. |
| **[referencingOccurrence](#referencingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity. The more formal hasOtherRepresentation property can be used when an ontology about the subject exists. |
| **[wikiText](#wikitext)** | <sub>0..1</sub> | string | A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format). |
| **[hasLocation](#haslocation)** | <sub>0..\*</sub> | [Location](#location) | The subject thing is currently located at the object location. |
| **[attends](#attends)** | <sub>0..\*</sub> | [SocialEvent](#socialevent) | A person attends a social event. |
| **[jabberId](#jabberid)** | <sub>0..1</sub> | string | Jabber-ID of the user. Used to communicate amongst peers in the social scenario of the semantic desktop. Use the xmpp node identifier as specified by RFC3920, see http://www.xmpp.org/specs/rfc3920.html#addressing-node. The format is the same as e-mail addresses: username@hostname. |

#### Parents

 * [Agent](#agent) - An agent (eg. person, group, software or physical artifact). The Agent class is the class of agents; things that do stuff. A well known sub-class is Person, representing people. Other kinds of agents include Organization and Group.

#### Uses

 *  mixin: [Locatable](#locatable) - Things that can be at a location. Abstract class, use it as a superclass of things that can be placed in physical space.

#### Referenced by:

 *  **[SocialEvent](#socialevent)** : attendee  <sub>0..\*</sub> 
 *  **[PersonRole](#personrole)** : roleHolder  <sub>0..\*</sub> 




### PersonGroup

A group of Persons. They are connected to each other by sharing a common attribute, for example they all belong to the same organization or have a common interest. Refer to pimo:Collection for more information about defining collections.

![class_persongroup_erd](images/class_persongroup_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[createdPimo](#createdpimo)** | <sub>0..\*</sub> | [PersonalInformationModel](#personalinformationmodel) | The creator of the Personal Information Model. The human being whose mental models are represented in the PIMO. |
| **[datatypeProperty](#datatypeproperty)** | <sub>0..\*</sub> | [Resource](#resource) | The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[groundingOccurrence](#groundingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing, one InformationElement can be the groundingOccurrence of only one Thing. |
| **[hasDeprecatedRepresentation](#hasdeprecatedrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type. |
| **[hasFolder](#hasfolder)** | <sub>0..\*</sub> | [Resource](#resource) | Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or suggest the folder for new documents related to the Thing or Class. |
| **[hasOtherRepresentation](#hasotherrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations). This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object). hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive). For example, the URI of a foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world. TODO: rename this to subjectIndicatorRef to resemble topic maps ideas? |
| **[hasPart](#haspart)** | <sub>0..\*</sub> | [Thing](#thing) | The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive |
| **[hasTag](#hastag)** | <sub>0..\*</sub> | [Tag](#tag) | The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object. Similar semantics as skos:subject. |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[isOrganizationMemberOf](#isorganizationmemberof)** | <sub>0..\*</sub> | [Organization](#organization) | The subject person or organozation (Agent) is member of the object organization. |
| **[isRelated](#isrelated)** | <sub>0..\*</sub> | [Thing](#thing) | The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive. |
| **[objectProperty](#objectproperty)** | <sub>0..\*</sub> | [Thing](#thing) | The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[occurrence](#occurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations. |
| **[partOf](#partof)** | <sub>0..\*</sub> | [Thing](#thing) | This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. |
| **[referencingOccurrence](#referencingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity. The more formal hasOtherRepresentation property can be used when an ontology about the subject exists. |
| **[wikiText](#wikitext)** | <sub>0..1</sub> | string | A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format). |

#### Parents

 * [Agent](#agent) - An agent (eg. person, group, software or physical artifact). The Agent class is the class of agents; things that do stuff. A well known sub-class is Person, representing people. Other kinds of agents include Organization and Group.

#### Uses

 *  mixin: [Collection](#collection) - A collection of Things, independent of their class. The items in the collection share a common property. Which property may be modelled explicitly or mentioned in the description of the Collection. The requirement of explicit modelling the semantic meaning of the collection is not mandatory, as collections can be created ad-hoc. Implizit modelling can be applied by the system by learning the properties. For example, a Collection of "Coworkers" could be defined as that all elements must be of class "Person" and have an attribute "work for the same Organization as the user". Further standards can be used to model these attributes.




### PersonRole

A person takes a certain role in a given context. The role can be that of "a mentor or another person" or "giving a talk at a meeting", etc.

![class_personrole_erd](images/class_personrole_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[associationEffectual](#associationeffectual)** | <sub>0..\*</sub> | [Resource](#resource) | During which time is this association effective? If omitted, the association is always effective. Start time and end-time may be left open, an open start time indicates that the fact is unknown, an open end-time indicates that the end-date is either unknown or the association has not ended. There can be multiple effectual periods. |
| **[associationMember](#associationmember)** | <sub>0..\*</sub> | [Thing](#thing) | An super-property of all roles that an entity can have in an association. Member is the generic role of a thing in an association. Association subclasses should define sub-properties of this property. Associations can have Things as |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[roleContext](#rolecontext)** | <sub>0..\*</sub> | [Thing](#thing) | The context where the role-holder impersonates this role. For example, the company where a person is employed. |
| **[roleHolder](#roleholder)** | <sub>0..\*</sub> | [Person](#person) | the person taking the role |

#### Parents

 * [Association](#association) - An association between two or more pimo-things. This is used to model n-ary relations and metadata about relations. For example, the asociation of a person being organizational member is only effectual within a period of time (after the person joined the organization and before the person left the organization). There can be multiple periods of time when associations are valid.

#### Children

 * [Attendee](#attendee) - The role of someone attending a social event.
 * [OrganizationMember](#organizationmember) - The role of one or multiple persons being a member in one or multiple organizations. Use pimo:organization and pimo:roleHolder to link to the organizations and persons.




### PersonalInformationModel

A Personal Information Model (PIMO) of a user. Represents the sum of all information from the personal knowledge workspace (in literature also referred to as Personal Space of Information (PSI)) which a user needs for Personal Information Management (PIM).

![class_personalinformationmodel_erd](images/class_personalinformationmodel_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[creator](#creator)** | <sub>1..1</sub> | [Agent](#agent) | The creator of the Personal Information Model. A subproperty of NAO:creator. The human being whose mental models are represented in the PIMO. Range is an Agent. |
| **[hasGlobalNamespace](#hasglobalnamespace)** | <sub>0..\*</sub> | string | The global namespace of this user using the semdesk uri scheme, based on the Global Identifier of the user. Example semdesk://bob@example.com/things/. See http://dev.nepomuk.semanticdesktop.org/repos/trunk/doc/2008_09_semdeskurischeme/index.html |
| **[hasLocalNamespace](#haslocalnamespace)** | <sub>0..\*</sub> | string | The local namespace of this user using the semdesk uri scheme, based on the Local Identifier of the user. Example semdesk://bob@/things/. See http://dev.nepomuk.semanticdesktop.org/repos/trunk/doc/2008_09_semdeskurischeme/index.html |
| **[hasRootTopic](#hasroottopic)** | <sub>0..\*</sub> | [Topic](#topic) | The root topics of this PersonalInformationModel's topic hierarchy. Every topic that has no pimo:superTopic is a root topic. Semantically equivalent to skos:hasTopConcept. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[Agent](#agent)** : createdPimo  <sub>0..\*</sub> 
 *  **[ClassOrThingOrPropertyOrAssociation](#classorthingorpropertyorassociation)** : isDefinedBy  <sub>1..1</sub> 




### ProcessConcept

Concepts that relate to a series of actions or operations conducing to an end. Abstract class. Defines optional start and endtime properties, names taken from NCAL.

![class_processconcept_erd](images/class_processconcept_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[datatypeProperty](#datatypeproperty)** | <sub>0..\*</sub> | [Resource](#resource) | The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[groundingOccurrence](#groundingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing, one InformationElement can be the groundingOccurrence of only one Thing. |
| **[hasDeprecatedRepresentation](#hasdeprecatedrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type. |
| **[hasFolder](#hasfolder)** | <sub>0..\*</sub> | [Resource](#resource) | Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or suggest the folder for new documents related to the Thing or Class. |
| **[hasOtherRepresentation](#hasotherrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations). This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object). hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive). For example, the URI of a foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world. TODO: rename this to subjectIndicatorRef to resemble topic maps ideas? |
| **[hasPart](#haspart)** | <sub>0..\*</sub> | [Thing](#thing) | The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive |
| **[hasTag](#hastag)** | <sub>0..\*</sub> | [Tag](#tag) | The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object. Similar semantics as skos:subject. |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[isRelated](#isrelated)** | <sub>0..\*</sub> | [Thing](#thing) | The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive. |
| **[objectProperty](#objectproperty)** | <sub>0..\*</sub> | [Thing](#thing) | The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[occurrence](#occurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations. |
| **[partOf](#partof)** | <sub>0..\*</sub> | [Thing](#thing) | This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. |
| **[referencingOccurrence](#referencingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity. The more formal hasOtherRepresentation property can be used when an ontology about the subject exists. |
| **[wikiText](#wikitext)** | <sub>0..1</sub> | string | A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format). |
| **[dtend](#dtend)** | <sub>0..\*</sub> | datetime | This property specifies the date and time when a process ends. Inspired by NCAL:dtend. |
| **[dtstart](#dtstart)** | <sub>0..\*</sub> | datetime | This property specifies when the process begins. Inspired by NCAL:dtstart. |
| **[duration](#duration)** | <sub>0..\*</sub> | xsdDuration | The duration of the process (meeting, event, etc). Difference between start and end time. |

#### Parents

 * [Thing](#thing) - Entities that are in the direct attention of the user when doing knowledge work.

#### Children

 * [Event](#event) - Something that happens
 * [Project](#project) - Any piece of work that is undertaken or attempted (Wordnet). An enterprise carefully planned to achieve a particular aim (Oxford Dictionary).
 * [Task](#task) - A (usually assigned) piece of work (often to be finished within a certain time). (Definition from Merriam-Webster)




### Project

Any piece of work that is undertaken or attempted (Wordnet). An enterprise carefully planned to achieve a particular aim (Oxford Dictionary).

![class_project_erd](images/class_project_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[datatypeProperty](#datatypeproperty)** | <sub>0..\*</sub> | [Resource](#resource) | The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[dtend](#dtend)** | <sub>0..\*</sub> | datetime | This property specifies the date and time when a process ends. Inspired by NCAL:dtend. |
| **[dtstart](#dtstart)** | <sub>0..\*</sub> | datetime | This property specifies when the process begins. Inspired by NCAL:dtstart. |
| **[duration](#duration)** | <sub>0..\*</sub> | xsdDuration | The duration of the process (meeting, event, etc). Difference between start and end time. |
| **[groundingOccurrence](#groundingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing, one InformationElement can be the groundingOccurrence of only one Thing. |
| **[hasDeprecatedRepresentation](#hasdeprecatedrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type. |
| **[hasFolder](#hasfolder)** | <sub>0..\*</sub> | [Resource](#resource) | Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or suggest the folder for new documents related to the Thing or Class. |
| **[hasOtherRepresentation](#hasotherrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations). This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object). hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive). For example, the URI of a foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world. TODO: rename this to subjectIndicatorRef to resemble topic maps ideas? |
| **[hasPart](#haspart)** | <sub>0..\*</sub> | [Thing](#thing) | The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive |
| **[hasTag](#hastag)** | <sub>0..\*</sub> | [Tag](#tag) | The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object. Similar semantics as skos:subject. |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[isRelated](#isrelated)** | <sub>0..\*</sub> | [Thing](#thing) | The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive. |
| **[objectProperty](#objectproperty)** | <sub>0..\*</sub> | [Thing](#thing) | The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[occurrence](#occurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations. |
| **[partOf](#partof)** | <sub>0..\*</sub> | [Thing](#thing) | This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. |
| **[referencingOccurrence](#referencingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity. The more formal hasOtherRepresentation property can be used when an ontology about the subject exists. |
| **[wikiText](#wikitext)** | <sub>0..1</sub> | string | A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format). |

#### Parents

 * [ProcessConcept](#processconcept) - Concepts that relate to a series of actions or operations conducing to an end. Abstract class. Defines optional start and endtime properties, names taken from NCAL.




### Resource

Anything that has an identifier; the root of every module.

![class_resource_erd](images/class_resource_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Children

 * [ClassOrThingOrPropertyOrAssociation](#classorthingorpropertyorassociation) - Superclass of resources that can be generated by the user.
 * [ClassRole](#classrole) - Roles of classes in PIMO: concrete instances are Abstract and Concrete.
 * [PersonalInformationModel](#personalinformationmodel) - A Personal Information Model (PIMO) of a user. Represents the sum of all information from the personal knowledge workspace (in literature also referred to as Personal Space of Information (PSI)) which a user needs for Personal Information Management (PIM).

#### Referenced by:

 *  **[Association](#association)** : associationEffectual  <sub>0..\*</sub> 
 *  **[Thing](#thing)** : datatypeProperty  <sub>0..\*</sub> 
 *  **[Thing](#thing)** : groundingOccurrence  <sub>0..\*</sub> 
 *  **[Thing](#thing)** : hasDeprecatedRepresentation  <sub>0..\*</sub> 
 *  **[ClassOrThing](#classorthing)** : hasFolder  <sub>0..\*</sub> 
 *  **[Thing](#thing)** : hasOtherRepresentation  <sub>0..\*</sub> 
 *  **[Thing](#thing)** : occurrence  <sub>0..\*</sub> 
 *  **[Thing](#thing)** : referencingOccurrence  <sub>0..\*</sub> 




### Room

A properPart of a Building which is separated from the exterior of the Building and/or other Rooms of the Building by walls. Some Rooms may have a specific purpose, e.g. sleeping, bathing, cooking, entertainment, etc. (Definition from SUMO).

![class_room_erd](images/class_room_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[containsLocation](#containslocation)** | <sub>0..\*</sub> | [Location](#location) | The subject location contains the object location. For example, a building contains a room or a country contains a city. |
| **[datatypeProperty](#datatypeproperty)** | <sub>0..\*</sub> | [Resource](#resource) | The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[groundingOccurrence](#groundingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing, one InformationElement can be the groundingOccurrence of only one Thing. |
| **[hasDeprecatedRepresentation](#hasdeprecatedrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type. |
| **[hasFolder](#hasfolder)** | <sub>0..\*</sub> | [Resource](#resource) | Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or suggest the folder for new documents related to the Thing or Class. |
| **[hasOtherRepresentation](#hasotherrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations). This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object). hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive). For example, the URI of a foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world. TODO: rename this to subjectIndicatorRef to resemble topic maps ideas? |
| **[hasPart](#haspart)** | <sub>0..\*</sub> | [Thing](#thing) | The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive |
| **[hasTag](#hastag)** | <sub>0..\*</sub> | [Tag](#tag) | The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object. Similar semantics as skos:subject. |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[isLocationOf](#islocationof)** | <sub>0..\*</sub> | [Thing](#thing) | The subject location is the current location of the object. |
| **[isRelated](#isrelated)** | <sub>0..\*</sub> | [Thing](#thing) | The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive. |
| **[locatedWithin](#locatedwithin)** | <sub>0..\*</sub> | [Location](#location) | The subject location is contained within the object location. For example, a room is located within a building or a city is located within a country. |
| **[objectProperty](#objectproperty)** | <sub>0..\*</sub> | [Thing](#thing) | The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[occurrence](#occurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations. |
| **[partOf](#partof)** | <sub>0..\*</sub> | [Thing](#thing) | This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. |
| **[referencingOccurrence](#referencingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity. The more formal hasOtherRepresentation property can be used when an ontology about the subject exists. |
| **[wikiText](#wikitext)** | <sub>0..1</sub> | string | A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format). |

#### Parents

 * [Location](#location) - A physical location. Subclasses are modeled for the most common locations humans work in: Building, City, Country, Room, State. This selection is intended to be applicable cross-cultural and cross-domain. City is a prototype that can be further refined for villages, etc. Subclass of a WGS84:SpatialThing, can have geo-coordinates.




### SocialEvent

A social occasion or activity. (Definition from Merriam-Webster)

![class_socialevent_erd](images/class_socialevent_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[datatypeProperty](#datatypeproperty)** | <sub>0..\*</sub> | [Resource](#resource) | The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[dtend](#dtend)** | <sub>0..\*</sub> | datetime | This property specifies the date and time when a process ends. Inspired by NCAL:dtend. |
| **[dtstart](#dtstart)** | <sub>0..\*</sub> | datetime | This property specifies when the process begins. Inspired by NCAL:dtstart. |
| **[duration](#duration)** | <sub>0..\*</sub> | xsdDuration | The duration of the process (meeting, event, etc). Difference between start and end time. |
| **[groundingOccurrence](#groundingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing, one InformationElement can be the groundingOccurrence of only one Thing. |
| **[hasDeprecatedRepresentation](#hasdeprecatedrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type. |
| **[hasFolder](#hasfolder)** | <sub>0..\*</sub> | [Resource](#resource) | Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or suggest the folder for new documents related to the Thing or Class. |
| **[hasOtherRepresentation](#hasotherrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations). This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object). hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive). For example, the URI of a foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world. TODO: rename this to subjectIndicatorRef to resemble topic maps ideas? |
| **[hasPart](#haspart)** | <sub>0..\*</sub> | [Thing](#thing) | The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive |
| **[hasTag](#hastag)** | <sub>0..\*</sub> | [Tag](#tag) | The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object. Similar semantics as skos:subject. |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[isRelated](#isrelated)** | <sub>0..\*</sub> | [Thing](#thing) | The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive. |
| **[objectProperty](#objectproperty)** | <sub>0..\*</sub> | [Thing](#thing) | The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[occurrence](#occurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations. |
| **[partOf](#partof)** | <sub>0..\*</sub> | [Thing](#thing) | This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. |
| **[referencingOccurrence](#referencingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity. The more formal hasOtherRepresentation property can be used when an ontology about the subject exists. |
| **[wikiText](#wikitext)** | <sub>0..1</sub> | string | A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format). |
| **[hasLocation](#haslocation)** | <sub>0..\*</sub> | [Location](#location) | The subject thing is currently located at the object location. |
| **[attendee](#attendee)** | <sub>0..\*</sub> | [Person](#person) | A social event is attended by a person. |

#### Parents

 * [Event](#event) - Something that happens

#### Children

 * [Meeting](#meeting) - The social act of assembling for some common purpose; "his meeting with the salesman was the high point of his day". (Definition from SUMO)

#### Uses

 *  mixin: [Locatable](#locatable) - Things that can be at a location. Abstract class, use it as a superclass of things that can be placed in physical space.

#### Referenced by:

 *  **[Attendee](#attendee)** : attendingMeeting  <sub>0..\*</sub> 
 *  **[Person](#person)** : attends  <sub>0..\*</sub> 




### State

Administrative subdivisions of a Nation that are broader than any other political subdivisions that may exist. This Class includes the states of the United States, as well as the provinces of Canada and European countries. (Definition from SUMO).

![class_state_erd](images/class_state_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[containsLocation](#containslocation)** | <sub>0..\*</sub> | [Location](#location) | The subject location contains the object location. For example, a building contains a room or a country contains a city. |
| **[datatypeProperty](#datatypeproperty)** | <sub>0..\*</sub> | [Resource](#resource) | The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[groundingOccurrence](#groundingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing, one InformationElement can be the groundingOccurrence of only one Thing. |
| **[hasDeprecatedRepresentation](#hasdeprecatedrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type. |
| **[hasFolder](#hasfolder)** | <sub>0..\*</sub> | [Resource](#resource) | Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or suggest the folder for new documents related to the Thing or Class. |
| **[hasOtherRepresentation](#hasotherrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations). This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object). hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive). For example, the URI of a foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world. TODO: rename this to subjectIndicatorRef to resemble topic maps ideas? |
| **[hasPart](#haspart)** | <sub>0..\*</sub> | [Thing](#thing) | The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive |
| **[hasTag](#hastag)** | <sub>0..\*</sub> | [Tag](#tag) | The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object. Similar semantics as skos:subject. |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[isLocationOf](#islocationof)** | <sub>0..\*</sub> | [Thing](#thing) | The subject location is the current location of the object. |
| **[isRelated](#isrelated)** | <sub>0..\*</sub> | [Thing](#thing) | The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive. |
| **[locatedWithin](#locatedwithin)** | <sub>0..\*</sub> | [Location](#location) | The subject location is contained within the object location. For example, a room is located within a building or a city is located within a country. |
| **[objectProperty](#objectproperty)** | <sub>0..\*</sub> | [Thing](#thing) | The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[occurrence](#occurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations. |
| **[partOf](#partof)** | <sub>0..\*</sub> | [Thing](#thing) | This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. |
| **[referencingOccurrence](#referencingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity. The more formal hasOtherRepresentation property can be used when an ontology about the subject exists. |
| **[wikiText](#wikitext)** | <sub>0..1</sub> | string | A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format). |

#### Parents

 * [Location](#location) - A physical location. Subclasses are modeled for the most common locations humans work in: Building, City, Country, Room, State. This selection is intended to be applicable cross-cultural and cross-domain. City is a prototype that can be further refined for villages, etc. Subclass of a WGS84:SpatialThing, can have geo-coordinates.




### Tag

Tags in the context of PIMO. A marker class for Things that are used to categorize documents (or other things). Tags must be a kind of Thing and must have a unique label. Documents should not be Tags by default.

![class_tag_erd](images/class_tag_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[datatypeProperty](#datatypeproperty)** | <sub>0..\*</sub> | [Resource](#resource) | The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[groundingOccurrence](#groundingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing, one InformationElement can be the groundingOccurrence of only one Thing. |
| **[hasDeprecatedRepresentation](#hasdeprecatedrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type. |
| **[hasFolder](#hasfolder)** | <sub>0..\*</sub> | [Resource](#resource) | Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or suggest the folder for new documents related to the Thing or Class. |
| **[hasOtherRepresentation](#hasotherrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations). This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object). hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive). For example, the URI of a foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world. TODO: rename this to subjectIndicatorRef to resemble topic maps ideas? |
| **[hasPart](#haspart)** | <sub>0..\*</sub> | [Thing](#thing) | The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive |
| **[hasTag](#hastag)** | <sub>0..\*</sub> | [Tag](#tag) | The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object. Similar semantics as skos:subject. |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[isRelated](#isrelated)** | <sub>0..\*</sub> | [Thing](#thing) | The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive. |
| **[objectProperty](#objectproperty)** | <sub>0..\*</sub> | [Thing](#thing) | The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[occurrence](#occurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations. |
| **[partOf](#partof)** | <sub>0..\*</sub> | [Thing](#thing) | This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. |
| **[referencingOccurrence](#referencingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity. The more formal hasOtherRepresentation property can be used when an ontology about the subject exists. |
| **[wikiText](#wikitext)** | <sub>0..1</sub> | string | A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format). |
| **[isTagFor](#istagfor)** | <sub>0..\*</sub> | [Thing](#thing) | This thing is described further in the object thing. Similar semantics as skos:isSubjectOf. |
| **[tagLabel](#taglabel)** | <sub>1..1</sub> | string | The unique label of the tag. The label must be unique within the scope of one PersonalInformationModel. It is required and a subproperty of nao:prefLabel. It clarifies the use of nao:personalIdentifier by restricting the scope to tags. Semantically equivalent to skos:prefLabel, where uniqueness of labels is also recommended. |

#### Parents

 * [Thing](#thing) - Entities that are in the direct attention of the user when doing knowledge work.

#### Children

 * [Topic](#topic) - A topic is the subject of a discussion or document. Topics are distinguished from Things in their taxonomic nature, examples are scientific areas such as "Information Science", "Biology", or categories used in content syndication such as "Sports", "Politics". They are specific to the user's domain.

#### Referenced by:

 *  **[Thing](#thing)** : hasTag  <sub>0..\*</sub> 




### Task

A (usually assigned) piece of work (often to be finished within a certain time). (Definition from Merriam-Webster)

![class_task_erd](images/class_task_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[datatypeProperty](#datatypeproperty)** | <sub>0..\*</sub> | [Resource](#resource) | The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[dtend](#dtend)** | <sub>0..\*</sub> | datetime | This property specifies the date and time when a process ends. Inspired by NCAL:dtend. |
| **[dtstart](#dtstart)** | <sub>0..\*</sub> | datetime | This property specifies when the process begins. Inspired by NCAL:dtstart. |
| **[duration](#duration)** | <sub>0..\*</sub> | xsdDuration | The duration of the process (meeting, event, etc). Difference between start and end time. |
| **[groundingOccurrence](#groundingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing, one InformationElement can be the groundingOccurrence of only one Thing. |
| **[hasDeprecatedRepresentation](#hasdeprecatedrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type. |
| **[hasFolder](#hasfolder)** | <sub>0..\*</sub> | [Resource](#resource) | Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or suggest the folder for new documents related to the Thing or Class. |
| **[hasOtherRepresentation](#hasotherrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations). This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object). hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive). For example, the URI of a foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world. TODO: rename this to subjectIndicatorRef to resemble topic maps ideas? |
| **[hasPart](#haspart)** | <sub>0..\*</sub> | [Thing](#thing) | The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive |
| **[hasTag](#hastag)** | <sub>0..\*</sub> | [Tag](#tag) | The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object. Similar semantics as skos:subject. |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[isRelated](#isrelated)** | <sub>0..\*</sub> | [Thing](#thing) | The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive. |
| **[objectProperty](#objectproperty)** | <sub>0..\*</sub> | [Thing](#thing) | The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[occurrence](#occurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations. |
| **[partOf](#partof)** | <sub>0..\*</sub> | [Thing](#thing) | This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. |
| **[referencingOccurrence](#referencingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity. The more formal hasOtherRepresentation property can be used when an ontology about the subject exists. |
| **[wikiText](#wikitext)** | <sub>0..1</sub> | string | A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format). |
| **[taskDueTime](#taskduetime)** | <sub>0..\*</sub> | datetime | when is this task due? Represented in ISO 8601, example: 2003-11-22T17:00:00 |

#### Parents

 * [ProcessConcept](#processconcept) - Concepts that relate to a series of actions or operations conducing to an end. Abstract class. Defines optional start and endtime properties, names taken from NCAL.




### Thing

Entities that are in the direct attention of the user when doing knowledge work.

![class_thing_erd](images/class_thing_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[hasFolder](#hasfolder)** | <sub>0..\*</sub> | [Resource](#resource) | Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or suggest the folder for new documents related to the Thing or Class. |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[wikiText](#wikitext)** | <sub>0..1</sub> | string | A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format). |
| **[datatypeProperty](#datatypeproperty)** | <sub>0..\*</sub> | [Resource](#resource) | The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[groundingOccurrence](#groundingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing, one InformationElement can be the groundingOccurrence of only one Thing. |
| **[hasDeprecatedRepresentation](#hasdeprecatedrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type. |
| **[hasOtherRepresentation](#hasotherrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations). This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object). hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive). For example, the URI of a foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world. TODO: rename this to subjectIndicatorRef to resemble topic maps ideas? |
| **[hasPart](#haspart)** | <sub>0..\*</sub> | [Thing](#thing) | The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive |
| **[hasTag](#hastag)** | <sub>0..\*</sub> | [Tag](#tag) | The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object. Similar semantics as skos:subject. |
| **[isRelated](#isrelated)** | <sub>0..\*</sub> | [Thing](#thing) | The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive. |
| **[objectProperty](#objectproperty)** | <sub>0..\*</sub> | [Thing](#thing) | The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[occurrence](#occurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations. |
| **[partOf](#partof)** | <sub>0..\*</sub> | [Thing](#thing) | This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. |
| **[referencingOccurrence](#referencingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity. The more formal hasOtherRepresentation property can be used when an ontology about the subject exists. |

#### Parents

 * [ClassOrThing](#classorthing) - Superclass of class and thing. To add properties to both class and thing.

#### Children

 * [Agent](#agent) - An agent (eg. person, group, software or physical artifact). The Agent class is the class of agents; things that do stuff. A well known sub-class is Person, representing people. Other kinds of agents include Organization and Group.
 * [Collection](#collection) - A collection of Things, independent of their class. The items in the collection share a common property. Which property may be modelled explicitly or mentioned in the description of the Collection. The requirement of explicit modelling the semantic meaning of the collection is not mandatory, as collections can be created ad-hoc. Implizit modelling can be applied by the system by learning the properties. For example, a Collection of "Coworkers" could be defined as that all elements must be of class "Person" and have an attribute "work for the same Organization as the user". Further standards can be used to model these attributes.
 * [Locatable](#locatable) - Things that can be at a location. Abstract class, use it as a superclass of things that can be placed in physical space.
 * [Location](#location) - A physical location. Subclasses are modeled for the most common locations humans work in: Building, City, Country, Room, State. This selection is intended to be applicable cross-cultural and cross-domain. City is a prototype that can be further refined for villages, etc. Subclass of a WGS84:SpatialThing, can have geo-coordinates.
 * [LogicalMediaType](#logicalmediatype) - Logical media types represent the content aspect of information elements e.g. a flyer, a contract, a promotional video, a todo list.  The user can create new logical media types dependend on their domain: a salesman will need MarketingFlyer, Offer, Invoice while a student might create Report, Thesis and Homework. This is independent from the information element and data object (NIE/NFO) in which the media type will be stored. The same contract can be stored in a PDF file, a text file, or an HTML website.
 * [ProcessConcept](#processconcept) - Concepts that relate to a series of actions or operations conducing to an end. Abstract class. Defines optional start and endtime properties, names taken from NCAL.
 * [Tag](#tag) - Tags in the context of PIMO. A marker class for Things that are used to categorize documents (or other things). Tags must be a kind of Thing and must have a unique label. Documents should not be Tags by default.

#### Used as mixin by

 * [Topic](#topic) - A topic is the subject of a discussion or document. Topics are distinguished from Things in their taxonomic nature, examples are scientific areas such as "Information Science", "Biology", or categories used in content syndication such as "Sports", "Politics". They are specific to the user's domain.

#### Referenced by:

 *  **[Association](#association)** : associationMember  <sub>0..\*</sub> 
 *  **[Thing](#thing)** : hasPart  <sub>0..\*</sub> 
 *  **[Location](#location)** : isLocationOf  <sub>0..\*</sub> 
 *  **[Thing](#thing)** : isRelated  <sub>0..\*</sub> 
 *  **[Tag](#tag)** : isTagFor  <sub>0..\*</sub> 
 *  **[Thing](#thing)** : objectProperty  <sub>0..\*</sub> 
 *  **[Thing](#thing)** : partOf  <sub>0..\*</sub> 
 *  **[PersonRole](#personrole)** : roleContext  <sub>0..\*</sub> 




### Topic

A topic is the subject of a discussion or document. Topics are distinguished from Things in their taxonomic nature, examples are scientific areas such as "Information Science", "Biology", or categories used in content syndication such as "Sports", "Politics". They are specific to the user's domain.

![class_topic_erd](images/class_topic_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[hasFolder](#hasfolder)** | <sub>0..\*</sub> | [Resource](#resource) | Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or suggest the folder for new documents related to the Thing or Class. |
| **[isDefinedBy](#isdefinedby)** | <sub>1..1</sub> | [PersonalInformationModel](#personalinformationmodel) | Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. |
| **[isTagFor](#istagfor)** | <sub>0..\*</sub> | [Thing](#thing) | This thing is described further in the object thing. Similar semantics as skos:isSubjectOf. |
| **[tagLabel](#taglabel)** | <sub>1..1</sub> | string | The unique label of the tag. The label must be unique within the scope of one PersonalInformationModel. It is required and a subproperty of nao:prefLabel. It clarifies the use of nao:personalIdentifier by restricting the scope to tags. Semantically equivalent to skos:prefLabel, where uniqueness of labels is also recommended. |
| **[wikiText](#wikitext)** | <sub>0..1</sub> | string | A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format). |
| **[datatypeProperty](#datatypeproperty)** | <sub>0..\*</sub> | [Resource](#resource) | The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[groundingOccurrence](#groundingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing, one InformationElement can be the groundingOccurrence of only one Thing. |
| **[hasDeprecatedRepresentation](#hasdeprecatedrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type. |
| **[hasOtherRepresentation](#hasotherrepresentation)** | <sub>0..\*</sub> | [Resource](#resource) | hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations). This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object). hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive). For example, the URI of a foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world. TODO: rename this to subjectIndicatorRef to resemble topic maps ideas? |
| **[hasPart](#haspart)** | <sub>0..\*</sub> | [Thing](#thing) | The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive |
| **[hasTag](#hastag)** | <sub>0..\*</sub> | [Tag](#tag) | The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object. Similar semantics as skos:subject. |
| **[isRelated](#isrelated)** | <sub>0..\*</sub> | [Thing](#thing) | The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive. |
| **[objectProperty](#objectproperty)** | <sub>0..\*</sub> | [Thing](#thing) | The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property. |
| **[occurrence](#occurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations. |
| **[partOf](#partof)** | <sub>0..\*</sub> | [Thing](#thing) | This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. |
| **[referencingOccurrence](#referencingoccurrence)** | <sub>0..\*</sub> | [Resource](#resource) | The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity. The more formal hasOtherRepresentation property can be used when an ontology about the subject exists. |
| **[subTopic](#subtopic)** | <sub>0..\*</sub> | [Topic](#topic) | The object topic is more specific in meaning than the subject topic. Transitive. Similar in meaning to skos:narrower |
| **[superTopic](#supertopic)** | <sub>0..\*</sub> | [Topic](#topic) | The object topic is more general in meaning than the subject topic. Transitive. Similar to skos:broader. |

#### Parents

 * [Tag](#tag) - Tags in the context of PIMO. A marker class for Things that are used to categorize documents (or other things). Tags must be a kind of Thing and must have a unique label. Documents should not be Tags by default.

#### Uses

 *  mixin: [Thing](#thing) - Entities that are in the direct attention of the user when doing knowledge work.

#### Referenced by:

 *  **[PersonalInformationModel](#personalinformationmodel)** : hasRootTopic  <sub>0..\*</sub> 
 *  **[Topic](#topic)** : subTopic  <sub>0..\*</sub> 
 *  **[Topic](#topic)** : superTopic  <sub>0..\*</sub> 




## Slots

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="id"></a>**id**<br/>Identifier of a resource. | <sub>1..1</sub><br/>uriorcurie | [Agent](#agent), [Association](#association), [Attendee](#attendee), [BlogPost](#blogpost), [Building](#building), [City](#city), [ClassOrThing](#classorthing), [ClassOrThingOrPropertyOrAssociation](#classorthingorpropertyorassociation), [ClassRole](#classrole), [Collection](#collection), [Contract](#contract), [Country](#country), [Document](#document), [Event](#event), [Locatable](#locatable), [Location](#location), [LogicalMediaType](#logicalmediatype), [Meeting](#meeting), [Note](#note), [Organization](#organization), [OrganizationMember](#organizationmember), [Person](#person), [PersonGroup](#persongroup), [PersonRole](#personrole), [PersonalInformationModel](#personalinformationmodel), [ProcessConcept](#processconcept), [Project](#project), [Resource](#resource), [Room](#room), [SocialEvent](#socialevent), [State](#state), [Tag](#tag), [Task](#task), [Thing](#thing), [Topic](#topic) |
| <a id="associationeffectual"></a>**associationEffectual**<br/>During which time is this association effective? If omitted, the association is always effective. Start time and end-time may be left open, an open start time indicates that the fact is unknown, an open end-time indicates that the end-date is either unknown or the association has not ended. There can be multiple effectual periods. | <sub>0..\*</sub><br/>[Resource](#resource) | [Association](#association), [Attendee](#attendee), [OrganizationMember](#organizationmember), [PersonRole](#personrole) |
| <a id="associationmember"></a>**associationMember**<br/>An super-property of all roles that an entity can have in an association. Member is the generic role of a thing in an association. Association subclasses should define sub-properties of this property. Associations can have Things as | <sub>0..\*</sub><br/>[Thing](#thing) | [Association](#association), [Attendee](#attendee), [OrganizationMember](#organizationmember), [PersonRole](#personrole) |
| <a id="attendee"></a>**attendee**<br/>A social event is attended by a person. | <sub>0..\*</sub><br/>[Person](#person) | [Meeting](#meeting), [SocialEvent](#socialevent) |
| <a id="attendingmeeting"></a>**attendingMeeting**<br/>the attended meeting | <sub>0..\*</sub><br/>[SocialEvent](#socialevent) | [Attendee](#attendee) |
| <a id="attends"></a>**attends**<br/>A person attends a social event. | <sub>0..\*</sub><br/>[SocialEvent](#socialevent) | [Person](#person) |
| <a id="classrole"></a>**classRole**<br/>Annotating abstract and concrete classes. Implementations may offer the feature to hide abstract classes. By default, classes are concrete. Classes can be declared abstract by setting their classRole to abstract. Instances should not have an abstract class as type (if not inferred). | <sub>0..1</sub><br/>[ClassRole](#classrole) |  |
| <a id="containslocation"></a>**containsLocation**<br/>The subject location contains the object location. For example, a building contains a room or a country contains a city. | <sub>0..\*</sub><br/>[Location](#location) | [Building](#building), [City](#city), [Country](#country), [Location](#location), [Room](#room), [State](#state) |
| <a id="createdpimo"></a>**createdPimo**<br/>The creator of the Personal Information Model. The human being whose mental models are represented in the PIMO. | <sub>0..\*</sub><br/>[PersonalInformationModel](#personalinformationmodel) | [Agent](#agent), [Organization](#organization), [Person](#person), [PersonGroup](#persongroup) |
| <a id="creator"></a>**creator**<br/>The creator of the Personal Information Model. A subproperty of NAO:creator. The human being whose mental models are represented in the PIMO. Range is an Agent. | <sub>1..1</sub><br/>[Agent](#agent) | [PersonalInformationModel](#personalinformationmodel) |
| <a id="datatypeproperty"></a>**datatypeProperty**<br/>The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property. | <sub>0..\*</sub><br/>[Resource](#resource) | [Agent](#agent), [BlogPost](#blogpost), [Building](#building), [City](#city), [Collection](#collection), [Contract](#contract), [Country](#country), [Document](#document), [Event](#event), [Locatable](#locatable), [Location](#location), [LogicalMediaType](#logicalmediatype), [Meeting](#meeting), [Note](#note), [Organization](#organization), [Person](#person), [PersonGroup](#persongroup), [ProcessConcept](#processconcept), [Project](#project), [Room](#room), [SocialEvent](#socialevent), [State](#state), [Tag](#tag), [Task](#task), [Thing](#thing), [Topic](#topic) |
| <a id="dtend"></a>**dtend**<br/>This property specifies the date and time when a process ends. Inspired by NCAL:dtend. | <sub>0..1</sub><br/>datetime | [Event](#event), [Meeting](#meeting), [ProcessConcept](#processconcept), [Project](#project), [SocialEvent](#socialevent), [Task](#task) |
| <a id="dtstart"></a>**dtstart**<br/>This property specifies when the process begins. Inspired by NCAL:dtstart. | <sub>0..1</sub><br/>datetime | [Event](#event), [Meeting](#meeting), [ProcessConcept](#processconcept), [Project](#project), [SocialEvent](#socialevent), [Task](#task) |
| <a id="duration"></a>**duration**<br/>The duration of the process (meeting, event, etc). Difference between start and end time. | <sub>0..1</sub><br/>xsdDuration | [Event](#event), [Meeting](#meeting), [ProcessConcept](#processconcept), [Project](#project), [SocialEvent](#socialevent), [Task](#task) |
| <a id="groundingfordeletedthing"></a>**groundingForDeletedThing**<br/>This NIE Information Element was used as a grounding occurrence for the object Thing. The Thing was then deleted by the user manually, indicating that this Information Element should not cause an automatic creation of another Thing in the future. The object resource has no range to indicate that it was completely removed from the user's PIMO, including the rdf:type statement. Relevant for data alignment and enrichment algorithms. | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="groundingoccurrence"></a>**groundingOccurrence**<br/>The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing, one InformationElement can be the groundingOccurrence of only one Thing. | <sub>0..\*</sub><br/>[Resource](#resource) | [Agent](#agent), [BlogPost](#blogpost), [Building](#building), [City](#city), [Collection](#collection), [Contract](#contract), [Country](#country), [Document](#document), [Event](#event), [Locatable](#locatable), [Location](#location), [LogicalMediaType](#logicalmediatype), [Meeting](#meeting), [Note](#note), [Organization](#organization), [Person](#person), [PersonGroup](#persongroup), [ProcessConcept](#processconcept), [Project](#project), [Room](#room), [SocialEvent](#socialevent), [State](#state), [Tag](#tag), [Task](#task), [Thing](#thing), [Topic](#topic) |
| <a id="hasdeprecatedrepresentation"></a>**hasDeprecatedRepresentation**<br/>The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type. | <sub>0..\*</sub><br/>[Resource](#resource) | [Agent](#agent), [BlogPost](#blogpost), [Building](#building), [City](#city), [Collection](#collection), [Contract](#contract), [Country](#country), [Document](#document), [Event](#event), [Locatable](#locatable), [Location](#location), [LogicalMediaType](#logicalmediatype), [Meeting](#meeting), [Note](#note), [Organization](#organization), [Person](#person), [PersonGroup](#persongroup), [ProcessConcept](#processconcept), [Project](#project), [Room](#room), [SocialEvent](#socialevent), [State](#state), [Tag](#tag), [Task](#task), [Thing](#thing), [Topic](#topic) |
| <a id="hasfolder"></a>**hasFolder**<br/>Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or suggest the folder for new documents related to the Thing or Class. | <sub>0..\*</sub><br/>[Resource](#resource) | [Agent](#agent), [BlogPost](#blogpost), [Building](#building), [City](#city), [ClassOrThing](#classorthing), [Collection](#collection), [Contract](#contract), [Country](#country), [Document](#document), [Event](#event), [Locatable](#locatable), [Location](#location), [LogicalMediaType](#logicalmediatype), [Meeting](#meeting), [Note](#note), [Organization](#organization), [Person](#person), [PersonGroup](#persongroup), [ProcessConcept](#processconcept), [Project](#project), [Room](#room), [SocialEvent](#socialevent), [State](#state), [Tag](#tag), [Task](#task), [Thing](#thing), [Topic](#topic) |
| <a id="hasglobalnamespace"></a>**hasGlobalNamespace**<br/>The global namespace of this user using the semdesk uri scheme, based on the Global Identifier of the user. Example semdesk://bob@example.com/things/. See http://dev.nepomuk.semanticdesktop.org/repos/trunk/doc/2008_09_semdeskurischeme/index.html | <sub>0..\*</sub><br/>string | [PersonalInformationModel](#personalinformationmodel) |
| <a id="haslocalnamespace"></a>**hasLocalNamespace**<br/>The local namespace of this user using the semdesk uri scheme, based on the Local Identifier of the user. Example semdesk://bob@/things/. See http://dev.nepomuk.semanticdesktop.org/repos/trunk/doc/2008_09_semdeskurischeme/index.html | <sub>0..\*</sub><br/>string | [PersonalInformationModel](#personalinformationmodel) |
| <a id="haslocation"></a>**hasLocation**<br/>The subject thing is currently located at the object location. | <sub>0..1</sub><br/>[Location](#location) | [Locatable](#locatable), [Meeting](#meeting), [Organization](#organization), [Person](#person), [SocialEvent](#socialevent) |
| <a id="hasorganizationmember"></a>**hasOrganizationMember**<br/>The subject organization has the object person or organization (Agent) as a member. | <sub>0..\*</sub><br/>[Agent](#agent) | [Organization](#organization) |
| <a id="hasotherconceptualization"></a>**hasOtherConceptualization**<br/>Short: hasOtherRepresentation points from a Class in your PIMO to a class in a domain ontology that represents the same class. Longer: hasOtherConceptualization means that a class of real world objects O represented by a concept C1 in the ontology has additional conceptualizations (as classes C2-Cn in different domain ontologies). This means: IF (O_i is conceptialized by C_j in Ontology_k) AND (O_l is conceptialized by C_m in Ontology_n) THEN (O_i and O_l is the same set of objects). hasOtherConceptualization is an transitive relation, but not equivalent (not symmetric nor reflexive). | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="hasotherrepresentation"></a>**hasOtherRepresentation**<br/>hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations). This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object). hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive). For example, the URI of a foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world. TODO: rename this to subjectIndicatorRef to resemble topic maps ideas? | <sub>0..\*</sub><br/>[Resource](#resource) | [Agent](#agent), [BlogPost](#blogpost), [Building](#building), [City](#city), [Collection](#collection), [Contract](#contract), [Country](#country), [Document](#document), [Event](#event), [Locatable](#locatable), [Location](#location), [LogicalMediaType](#logicalmediatype), [Meeting](#meeting), [Note](#note), [Organization](#organization), [Person](#person), [PersonGroup](#persongroup), [ProcessConcept](#processconcept), [Project](#project), [Room](#room), [SocialEvent](#socialevent), [State](#state), [Tag](#tag), [Task](#task), [Thing](#thing), [Topic](#topic) |
| <a id="hasotherslot"></a>**hasOtherSlot**<br/>hasOtherSlot points from a clot in your PIMO to a slot in a domain ontology that represents the same connection idea. | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="haspart"></a>**hasPart**<br/>The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive | <sub>0..\*</sub><br/>[Thing](#thing) | [Agent](#agent), [BlogPost](#blogpost), [Building](#building), [City](#city), [Collection](#collection), [Contract](#contract), [Country](#country), [Document](#document), [Event](#event), [Locatable](#locatable), [Location](#location), [LogicalMediaType](#logicalmediatype), [Meeting](#meeting), [Note](#note), [Organization](#organization), [Person](#person), [PersonGroup](#persongroup), [ProcessConcept](#processconcept), [Project](#project), [Room](#room), [SocialEvent](#socialevent), [State](#state), [Tag](#tag), [Task](#task), [Thing](#thing), [Topic](#topic) |
| <a id="hasroottopic"></a>**hasRootTopic**<br/>The root topics of this PersonalInformationModel's topic hierarchy. Every topic that has no pimo:superTopic is a root topic. Semantically equivalent to skos:hasTopConcept. | <sub>0..\*</sub><br/>[Topic](#topic) | [PersonalInformationModel](#personalinformationmodel) |
| <a id="hastag"></a>**hasTag**<br/>The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object. Similar semantics as skos:subject. | <sub>0..\*</sub><br/>[Tag](#tag) | [Agent](#agent), [BlogPost](#blogpost), [Building](#building), [City](#city), [Collection](#collection), [Contract](#contract), [Country](#country), [Document](#document), [Event](#event), [Locatable](#locatable), [Location](#location), [LogicalMediaType](#logicalmediatype), [Meeting](#meeting), [Note](#note), [Organization](#organization), [Person](#person), [PersonGroup](#persongroup), [ProcessConcept](#processconcept), [Project](#project), [Room](#room), [SocialEvent](#socialevent), [State](#state), [Tag](#tag), [Task](#task), [Thing](#thing), [Topic](#topic) |
| <a id="isdefinedby"></a>**isDefinedBy**<br/>Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to. | <sub>1..1</sub><br/>[PersonalInformationModel](#personalinformationmodel) | [Agent](#agent), [Association](#association), [Attendee](#attendee), [BlogPost](#blogpost), [Building](#building), [City](#city), [ClassOrThing](#classorthing), [ClassOrThingOrPropertyOrAssociation](#classorthingorpropertyorassociation), [Collection](#collection), [Contract](#contract), [Country](#country), [Document](#document), [Event](#event), [Locatable](#locatable), [Location](#location), [LogicalMediaType](#logicalmediatype), [Meeting](#meeting), [Note](#note), [Organization](#organization), [OrganizationMember](#organizationmember), [Person](#person), [PersonGroup](#persongroup), [PersonRole](#personrole), [ProcessConcept](#processconcept), [Project](#project), [Room](#room), [SocialEvent](#socialevent), [State](#state), [Tag](#tag), [Task](#task), [Thing](#thing), [Topic](#topic) |
| <a id="islocationof"></a>**isLocationOf**<br/>The subject location is the current location of the object. | <sub>0..\*</sub><br/>[Thing](#thing) | [Building](#building), [City](#city), [Country](#country), [Location](#location), [Room](#room), [State](#state) |
| <a id="isorganizationmemberof"></a>**isOrganizationMemberOf**<br/>The subject person or organozation (Agent) is member of the object organization. | <sub>0..\*</sub><br/>[Organization](#organization) | [Agent](#agent), [Organization](#organization), [Person](#person), [PersonGroup](#persongroup) |
| <a id="isrelated"></a>**isRelated**<br/>The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive. | <sub>0..\*</sub><br/>[Thing](#thing) | [Agent](#agent), [BlogPost](#blogpost), [Building](#building), [City](#city), [Collection](#collection), [Contract](#contract), [Country](#country), [Document](#document), [Event](#event), [Locatable](#locatable), [Location](#location), [LogicalMediaType](#logicalmediatype), [Meeting](#meeting), [Note](#note), [Organization](#organization), [Person](#person), [PersonGroup](#persongroup), [ProcessConcept](#processconcept), [Project](#project), [Room](#room), [SocialEvent](#socialevent), [State](#state), [Tag](#tag), [Task](#task), [Thing](#thing), [Topic](#topic) |
| <a id="istagfor"></a>**isTagFor**<br/>This thing is described further in the object thing. Similar semantics as skos:isSubjectOf. | <sub>0..\*</sub><br/>[Thing](#thing) | [Tag](#tag), [Topic](#topic) |
| <a id="iswriteable"></a>**isWriteable**<br/>Defines if this information model can be modified by the user of the system. This is usually false for imported ontologies and true for the user's own PersonalInformationModel. | <sub>0..\*</sub><br/>string |  |
| <a id="jabberid"></a>**jabberId**<br/>Jabber-ID of the user. Used to communicate amongst peers in the social scenario of the semantic desktop. Use the xmpp node identifier as specified by RFC3920, see http://www.xmpp.org/specs/rfc3920.html#addressing-node. The format is the same as e-mail addresses: username@hostname. | <sub>0..1</sub><br/>string | [Person](#person) |
| <a id="locatedwithin"></a>**locatedWithin**<br/>The subject location is contained within the object location. For example, a room is located within a building or a city is located within a country. | <sub>0..\*</sub><br/>[Location](#location) | [Building](#building), [City](#city), [Country](#country), [Location](#location), [Room](#room), [State](#state) |
| <a id="objectproperty"></a>**objectProperty**<br/>The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property. | <sub>0..\*</sub><br/>[Thing](#thing) | [Agent](#agent), [BlogPost](#blogpost), [Building](#building), [City](#city), [Collection](#collection), [Contract](#contract), [Country](#country), [Document](#document), [Event](#event), [Locatable](#locatable), [Location](#location), [LogicalMediaType](#logicalmediatype), [Meeting](#meeting), [Note](#note), [Organization](#organization), [Person](#person), [PersonGroup](#persongroup), [ProcessConcept](#processconcept), [Project](#project), [Room](#room), [SocialEvent](#socialevent), [State](#state), [Tag](#tag), [Task](#task), [Thing](#thing), [Topic](#topic) |
| <a id="occurrence"></a>**occurrence**<br/>The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations. | <sub>0..\*</sub><br/>[Resource](#resource) | [Agent](#agent), [BlogPost](#blogpost), [Building](#building), [City](#city), [Collection](#collection), [Contract](#contract), [Country](#country), [Document](#document), [Event](#event), [Locatable](#locatable), [Location](#location), [LogicalMediaType](#logicalmediatype), [Meeting](#meeting), [Note](#note), [Organization](#organization), [Person](#person), [PersonGroup](#persongroup), [ProcessConcept](#processconcept), [Project](#project), [Room](#room), [SocialEvent](#socialevent), [State](#state), [Tag](#tag), [Task](#task), [Thing](#thing), [Topic](#topic) |
| <a id="organization"></a>**organization**<br/>relation to the organization in an OrganizationMember association. | <sub>0..\*</sub><br/>[Organization](#organization) | [OrganizationMember](#organizationmember) |
| <a id="partof"></a>**partOf**<br/>This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. | <sub>0..\*</sub><br/>[Thing](#thing) | [Agent](#agent), [BlogPost](#blogpost), [Building](#building), [City](#city), [Collection](#collection), [Contract](#contract), [Country](#country), [Document](#document), [Event](#event), [Locatable](#locatable), [Location](#location), [LogicalMediaType](#logicalmediatype), [Meeting](#meeting), [Note](#note), [Organization](#organization), [Person](#person), [PersonGroup](#persongroup), [ProcessConcept](#processconcept), [Project](#project), [Room](#room), [SocialEvent](#socialevent), [State](#state), [Tag](#tag), [Task](#task), [Thing](#thing), [Topic](#topic) |
| <a id="referencingoccurrence"></a>**referencingOccurrence**<br/>The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity. The more formal hasOtherRepresentation property can be used when an ontology about the subject exists. | <sub>0..\*</sub><br/>[Resource](#resource) | [Agent](#agent), [BlogPost](#blogpost), [Building](#building), [City](#city), [Collection](#collection), [Contract](#contract), [Country](#country), [Document](#document), [Event](#event), [Locatable](#locatable), [Location](#location), [LogicalMediaType](#logicalmediatype), [Meeting](#meeting), [Note](#note), [Organization](#organization), [Person](#person), [PersonGroup](#persongroup), [ProcessConcept](#processconcept), [Project](#project), [Room](#room), [SocialEvent](#socialevent), [State](#state), [Tag](#tag), [Task](#task), [Thing](#thing), [Topic](#topic) |
| <a id="rolecontext"></a>**roleContext**<br/>The context where the role-holder impersonates this role. For example, the company where a person is employed. | <sub>0..\*</sub><br/>[Thing](#thing) | [Attendee](#attendee), [OrganizationMember](#organizationmember), [PersonRole](#personrole) |
| <a id="roleholder"></a>**roleHolder**<br/>the person taking the role | <sub>0..\*</sub><br/>[Person](#person) | [Attendee](#attendee), [OrganizationMember](#organizationmember), [PersonRole](#personrole) |
| <a id="subtopic"></a>**subTopic**<br/>The object topic is more specific in meaning than the subject topic. Transitive. Similar in meaning to skos:narrower | <sub>0..\*</sub><br/>[Topic](#topic) | [Topic](#topic) |
| <a id="supertopic"></a>**superTopic**<br/>The object topic is more general in meaning than the subject topic. Transitive. Similar to skos:broader. | <sub>0..\*</sub><br/>[Topic](#topic) | [Topic](#topic) |
| <a id="taglabel"></a>**tagLabel**<br/>The unique label of the tag. The label must be unique within the scope of one PersonalInformationModel. It is required and a subproperty of nao:prefLabel. It clarifies the use of nao:personalIdentifier by restricting the scope to tags. Semantically equivalent to skos:prefLabel, where uniqueness of labels is also recommended. | <sub>1..1</sub><br/>string | [Tag](#tag), [Topic](#topic) |
| <a id="taskduetime"></a>**taskDueTime**<br/>when is this task due? Represented in ISO 8601, example: 2003-11-22T17:00:00 | <sub>0..1</sub><br/>datetime | [Task](#task) |
| <a id="wikitext"></a>**wikiText**<br/>A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format). | <sub>0..1</sub><br/>string | [Agent](#agent), [BlogPost](#blogpost), [Building](#building), [City](#city), [ClassOrThing](#classorthing), [Collection](#collection), [Contract](#contract), [Country](#country), [Document](#document), [Event](#event), [Locatable](#locatable), [Location](#location), [LogicalMediaType](#logicalmediatype), [Meeting](#meeting), [Note](#note), [Organization](#organization), [Person](#person), [PersonGroup](#persongroup), [ProcessConcept](#processconcept), [Project](#project), [Room](#room), [SocialEvent](#socialevent), [State](#state), [Tag](#tag), [Task](#task), [Thing](#thing), [Topic](#topic) |

## Enums


### ClassRoleEnum

Individuals of the class ClassRole.

| Text | Meaning: | Description |
| --- | --- | --- |
| AbstractClass | pimo:AbstractClass | The source gives no description. |
| ConcreteClass | pimo:ConcreteClass | The source gives no description. |

### GraphViewEnum

Individuals of the class GraphView.

| Text | Meaning: | Description |
| --- | --- | --- |
| FullPimoView | pimo:FullPimoView | The source gives no description. |
| GroundingClosure | pimo:GroundingClosure | The source gives no description. |
| InferOccurrences | pimo:InferOccurrences | The source gives no description. |
| OccurrenceClosure | pimo:OccurrenceClosure | The source gives no description. |

### RuleViewSpecificationEnum

Individuals of the class RuleViewSpecification.

| Text | Meaning: | Description |
| --- | --- | --- |
| RuleViewSpecificationGroundingClosure | pimo:RuleViewSpecificationGroundingClosure | The source gives no description. |
| RuleViewSpecificationInferOccurrences | pimo:RuleViewSpecificationInferOccurrences | The source gives no description. |
| RuleViewSpecificationOccurrenceClosure | pimo:RuleViewSpecificationOccurrenceClosure | The source gives no description. |

