
# NIE


**metamodel version:** 1.12.0

**version:** 0.1.0


The NIE vocabulary, adapted from its upstream source.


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
| [NIE vocabulary](#nie-vocabulary) | `https://w3id.org/semanticdesktop/nie` | 3 | 0 |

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

 * [DataObject](#dataobject) - A unit of data that is created, annotated and processed on the user desktop. It represents a native structure the user works with. The usage of the term 'native' is important. It means that a DataObject can be directly mapped to a data structure maintained by a native application. This may be a file, a set of files or a part of a file. The granularity depends on the user. This class is not intended to be instantiated by itself. Use more specific subclasses.
 * [DataSource](#datasource) - A superclass for all entities from which DataObjects can be extracted. Each entity represents a native application or some other system that manages information that may be of interest to the user of the Semantic Desktop. Subclasses may include FileSystems, Mailboxes, Calendars, websites etc. The exact choice of subclasses and their properties is considered application-specific. Each data extraction application is supposed to provide it's own DataSource ontology. Such an ontology should contain supported data source types coupled with properties necessary for the application to gain access to the data sources.  (paths, urls, passwords  etc...)
 * [InformationElement](#informationelement) - A unit of content the user works with. This is a superclass for all interpretations of a DataObject.

#### Referenced by:

 *  **[DataObject](#dataobject)** : coreGraph  <sub>0..\*</sub> 
 *  **[InformationElement](#informationelement)** : generatorOption  <sub>0..\*</sub> 
 *  **[DataObject](#dataobject)** : url  <sub>0..1</sub> 




## NIE vocabulary

Schema `https://w3id.org/semanticdesktop/nie`

The NIE vocabulary, adapted from its upstream source.

| Name | Kind | Description |
| --- | --- | --- |
| [DataObject](#dataobject) | Class | A unit of data that is created, annotated and processed on the user desktop. It represents a native structure the user works with. The usage of the term 'native' is important. It means that a DataObject can be directly mapped to a data structure maintained by a native application. This may be a file, a set of files or a part of a file. The granularity depends on the user. This class is not intended to be instantiated by itself. Use more specific subclasses. |
| [DataSource](#datasource) | Class | A superclass for all entities from which DataObjects can be extracted. Each entity represents a native application or some other system that manages information that may be of interest to the user of the Semantic Desktop. Subclasses may include FileSystems, Mailboxes, Calendars, websites etc. The exact choice of subclasses and their properties is considered application-specific. Each data extraction application is supposed to provide it's own DataSource ontology. Such an ontology should contain supported data source types coupled with properties necessary for the application to gain access to the data sources. (paths, urls, passwords etc...) |
| [InformationElement](#informationelement) | Class | A unit of content the user works with. This is a superclass for all interpretations of a DataObject. |
![section_nie_vocabulary_erd](images/section_nie_vocabulary_erd.svg#only-light)![section_nie_vocabulary_erd_dark](images/section_nie_vocabulary_erd_dark.svg#only-dark)

### DataObject

A unit of data that is created, annotated and processed on the user desktop. It represents a native structure the user works with. The usage of the term 'native' is important. It means that a DataObject can be directly mapped to a data structure maintained by a native application. This may be a file, a set of files or a part of a file. The granularity depends on the user. This class is not intended to be instantiated by itself. Use more specific subclasses.

URI: [nie:DataObject](https://w3id.org/semanticdesktop/nie#DataObject)

Exact mappings: [legacy_nie:DataObject](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#DataObject)

![class_dataobject_erd](images/class_dataobject_erd.svg#only-light)![class_dataobject_erd_dark](images/class_dataobject_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[byteSize](#slot-bytesize)** | <sub>0..1</sub> | integer | The overall size of the data object in bytes. That means the space taken by the DataObject in its container, and not the size of the content that is of interest to the user. For cases where the content size is different (e.g. in compressed files the content is larger, in messages the content excludes headings and is smaller) use more specific properties, not necessarily subproperties of this one. |
| **[coreGraph](#slot-coregraph)** | <sub>0..\*</sub> | [Resource](#resource) | Connects the data object with the graph that contains information about it. Deprecated in favor of a more generic nao:isDataGraphFor. |
| **[created](#slot-created)** | <sub>0..\*</sub> | datetime | Date of creation of the DataObject. Note that this date refers to the creation of the DataObject itself (i.e. the physical representation). Compare with nie:contentCreated. |
| **[dataSource](#slot-datasource)** | <sub>1..\*</sub> | [DataSource](#datasource) | Marks the provenance of a DataObject, what source does a data object come from. |
| **[interpretedAs](#slot-interpretedas)** | <sub>0..\*</sub> | [InformationElement](#informationelement) | Links the DataObject with the InformationElement it is interpreted as. |
| **[isPartOf](#slot-ispartof)** | <sub>0..\*</sub> | [InformationElement](#informationelement) | Generic property used to express containment relationships between DataObjects. NIE extensions are encouraged to provide more specific subproperties of this one. It is advisable for actual instances of DataObjects to use those specific subproperties. Note to the developers: Please be aware of the distinction between containment relation and provenance. The isPartOf relation models physical containment, a nie:DataObject (e.g. an nfo:Attachment) is a 'physical' part of an nie:InformationElement (a nmo:Message). Also, please note the difference between physical containment (isPartOf) and logical containment (isLogicalPartOf) the former has more strict meaning. They may occur independently of each other. |
| **[lastModified](#slot-lastmodified)** | <sub>0..\*</sub> | datetime | Last modification date of the DataObject. Note that this date refers to the modification of the DataObject itself (i.e. the physical representation). Compare with nie:contentLastModified. |
| **[lastRefreshed](#slot-lastrefreshed)** | <sub>0..1</sub> | datetime | Date when information about this data object was retrieved (for the first time) or last refreshed from the data source. This property is important for metadata extraction applications that don't receive any notifications of changes in the data source and have to poll it regularly. This may lead to information becoming out of date. In these cases this property may be used to determine the age of data, which is an important element of it's dependability. |
| **[modified](#slot-modified)** | <sub>0..\*</sub> | datetime | Date the DataObject was changed in any way. Note that this date refers to the modification of the DataObject itself (i.e. the physical representation). Compare with nie:contentModified. |
| **[url](#slot-url)** | <sub>0..1</sub> | [Resource](#resource) | URL of a DataObject. It points to the location of the object. A typial usage is FileDataObject. In cases where creating a simple file:// or http:// URL for a file is difficult (e.g. for files inside compressed archives) the applications are encouraged to use conventions defined by Apache Commons VFS Project at http://jakarta.apache.org/ commons/ vfs/ filesystems.html. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[InformationElement](#informationelement)** : hasPart  <sub>0..\*</sub> 
 *  **[InformationElement](#informationelement)** : isStoredAs  <sub>0..\*</sub> 
 *  **[InformationElement](#informationelement)** : links  <sub>0..\*</sub> 
 *  **[InformationElement](#informationelement)** : relatedTo  <sub>0..\*</sub> 




### DataSource

A superclass for all entities from which DataObjects can be extracted. Each entity represents a native application or some other system that manages information that may be of interest to the user of the Semantic Desktop. Subclasses may include FileSystems, Mailboxes, Calendars, websites etc. The exact choice of subclasses and their properties is considered application-specific. Each data extraction application is supposed to provide it's own DataSource ontology. Such an ontology should contain supported data source types coupled with properties necessary for the application to gain access to the data sources.  (paths, urls, passwords  etc...)

URI: [nie:DataSource](https://w3id.org/semanticdesktop/nie#DataSource)

Exact mappings: [legacy_nie:DataSource](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#DataSource)

![class_datasource_erd](images/class_datasource_erd.svg#only-light)![class_datasource_erd_dark](images/class_datasource_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[DataObject](#dataobject)** : dataSource  <sub>1..\*</sub> 
 *  **[InformationElement](#informationelement)** : rootElementOf  <sub>0..\*</sub> 




### InformationElement

A unit of content the user works with. This is a superclass for all interpretations of a DataObject.

URI: [nie:InformationElement](https://w3id.org/semanticdesktop/nie#InformationElement)

Exact mappings: [legacy_nie:InformationElement](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#InformationElement)

![class_informationelement_erd](images/class_informationelement_erd.svg#only-light)![class_informationelement_erd_dark](images/class_informationelement_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[description](#slot-description)** | <sub>0..\*</sub> | string | A textual description of the resource. This property may be used for any metadata fields that provide some meta-information or comment about a resource in the form of a passage of text. This property is not to be confused with nie:plainTextContent. Use more specific subproperties wherever possible. |
| **[characterSet](#slot-characterset)** | <sub>0..1</sub> | string | Characterset in which the content of the InformationElement was created. Example: ISO-8859-1, UTF-8. One of the registered character sets at http://www.iana.org/assignments/character-sets. This characterSet is used to interpret any textual parts of the content. If more than one characterSet is used within one data object, use more specific properties. |
| **[comment](#slot-comment)** | <sub>0..\*</sub> | string | A user comment about an InformationElement. |
| **[contentCreated](#slot-contentcreated)** | <sub>0..\*</sub> | datetime | The date of the content creation. This may not necessarily be equal to the date when the DataObject (i.e. the physical representation) itself was created. Compare with nie:created property. |
| **[contentLastModified](#slot-contentlastmodified)** | <sub>0..\*</sub> | datetime | The date of the last modification of the original content (not its corresponding DataObject or local copy). Compare with nie:lastModified. |
| **[contentModified](#slot-contentmodified)** | <sub>0..\*</sub> | datetime | The date of a modification of the original content (not its corresponding DataObject or local copy). Compare with nie:modified. |
| **[contentSize](#slot-contentsize)** | <sub>0..1</sub> | integer | The size of the content. This property can be used whenever the size of the content of an InformationElement differs from the size of the DataObject. (e.g. because of compression, encoding, encryption or any other representation issues). The contentSize in expressed in bytes. |
| **[generator](#slot-generator)** | <sub>0..\*</sub> | string | Software used to "generate" the contents. E.g. a word processor name. |
| **[generatorOption](#slot-generatoroption)** | <sub>0..\*</sub> | [Resource](#resource) | A common superproperty for all settings used by the generating software. This may include compression settings, algorithms, autosave, interlaced/non-interlaced etc. Note that this property has no range specified and therefore should not be used directly. Always use more specific properties. |
| **[hasLogicalPart](#slot-haslogicalpart)** | <sub>0..\*</sub> | [InformationElement](#informationelement) | Generic property used to express 'logical' containment relationships between InformationElements. NIE extensions are encouraged to provide more specific subproperties of this one. It is advisable for actual instances of InformationElement to use those specific subproperties. Note the difference between 'physical' containment (hasPart) and logical containment (hasLogicalPart) |
| **[hasPart](#slot-haspart)** | <sub>0..\*</sub> | [DataObject](#dataobject) | Generic property used to express 'physical' containment relationships between DataObjects. NIE extensions are encouraged to provide more specific subproperties of this one. It is advisable for actual instances of DataObjects to use those specific subproperties. Note to the developers: Please be aware of the distinction between containment relation and provenance. The hasPart relation models physical containment, an InformationElement (a nmo:Message) can have a 'physical' part (an nfo:Attachment). Also, please note the difference between physical containment (hasPart) and logical containment (hasLogicalPart) the former has more strict meaning. They may occur independently of each other. |
| **[htmlContent](#slot-htmlcontent)** | <sub>0..1</sub> | string | The HTML content of an information element. This property can be used to store text including formatting in a generic fashion. |
| **[identifier](#slot-identifier)** | <sub>0..\*</sub> | string | An unambiguous reference to the InformationElement within a given context. Recommended best practice is to identify the resource by means of a string conforming to a formal identification system. |
| **[informationElementDate](#slot-informationelementdate)** | <sub>0..\*</sub> | datetime | A point or period of time associated with an event in the lifecycle of an Information Element. A common superproperty for all date-related properties of InformationElements in the NIE Framework. |
| **[isLogicalPartOf](#slot-islogicalpartof)** | <sub>0..\*</sub> | [InformationElement](#informationelement) | Generic property used to express 'logical' containment relationships between DataObjects. NIE extensions are encouraged to provide more specific subproperties of this one. It is advisable for actual instances of InformationElement to use those specific subproperties. Note the difference between 'physical' containment (isPartOf) and logical containment (isLogicalPartOf) |
| **[isStoredAs](#slot-isstoredas)** | <sub>0..\*</sub> | [DataObject](#dataobject) | Links the information element with the DataObject it is stored in. |
| **[keyword](#slot-keyword)** | <sub>0..\*</sub> | string | Adapted DublinCore: The topic of the content of the resource, as keyword. No sentences here. Recommended best practice is to select a value from a controlled vocabulary or formal classification scheme. |
| **[language](#slot-language)** | <sub>0..1</sub> | string | Language the InformationElement is expressed in. This property applies to the data object in its entirety. If the data object is divisible into parts expressed in multiple languages - more specific properties should be used. Users are encouraged to use the two-letter code specified in the RFC 3066 |
| **[legal](#slot-legal)** | <sub>0..\*</sub> | string | A common superproperty for all properties that point at legal information about an Information Element |
| **[links](#slot-links)** | <sub>0..\*</sub> | [DataObject](#dataobject) | A linking relation. A piece of content links/mentions a piece of data |
| **[mimeType](#slot-mimetype)** | <sub>0..1</sub> | string | The mime type of the resource, if available. Example: "text/plain". See http://www.iana.org/assignments/media-types/. This property applies to data objects that can be described with one mime type. In cases where the object as a whole has one mime type, while it's parts have other mime types, or there is no mime type that can be applied to the object as a whole, but some parts of the content have mime types - use more specific properties. |
| **[plainTextContent](#slot-plaintextcontent)** | <sub>0..1</sub> | string | Plain-text representation of the content of a InformationElement with all markup removed. The main purpose of this property is full-text indexing and search. Its exact content is considered application-specific. The user can make no assumptions about what is and what is not contained within. Applications should use more specific properties wherever possible. |
| **[relatedTo](#slot-relatedto)** | <sub>0..\*</sub> | [DataObject](#dataobject) | A common superproperty for all relations between a piece of content and other pieces of data (which may be interpreted as other pieces of content). |
| **[rootElementOf](#slot-rootelementof)** | <sub>0..\*</sub> | [DataSource](#datasource) | DataObjects extracted from a single data source are organized into a containment tree. This property links the root of that tree with the datasource it has been extracted from |
| **[subject](#slot-subject)** | <sub>0..\*</sub> | string | An overall topic of the content of a InformationElement |
| **[title](#slot-title)** | <sub>0..1</sub> | string | Name given to an InformationElement |
| **[version](#slot-version)** | <sub>0..\*</sub> | string | The current version of the given data object. Exact semantics is unspecified at this level. Use more specific subproperties if needed. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[InformationElement](#informationelement)** : hasLogicalPart  <sub>0..\*</sub> 
 *  **[DataObject](#dataobject)** : interpretedAs  <sub>0..\*</sub> 
 *  **[InformationElement](#informationelement)** : isLogicalPartOf  <sub>0..\*</sub> 
 *  **[DataObject](#dataobject)** : isPartOf  <sub>0..\*</sub> 




## Slots


### Semantic Desktop base

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="slot-id"></a>**id**<br/>Identifier of a resource.<br/>URI: [base:id](https://w3id.org/semanticdesktop/base#id) | <sub>1..1</sub><br/>uriorcurie | [DataObject](#dataobject), [DataSource](#datasource), [InformationElement](#informationelement), [Resource](#resource) |

### NIE vocabulary

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="slot-description"></a>**description**<br/>A textual description of the resource. This property may be used for any metadata fields that provide some meta-information or comment about a resource in the form of a passage of text. This property is not to be confused with nie:plainTextContent. Use more specific subproperties wherever possible.<br/>URI: [nie:description](https://w3id.org/semanticdesktop/nie#description)<br/>Exact mappings: [legacy_nie:description](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#description)<br/>Broad mappings: [http://purl.org/dc/elements/1.1/description](http://purl.org/dc/elements/1.1/description), [https://w3id.org/semanticdesktop/nao#description](https://w3id.org/semanticdesktop/nao#description) | <sub>0..\*</sub><br/>string | [InformationElement](#informationelement) |
| <a id="slot-bytesize"></a>**byteSize**<br/>The overall size of the data object in bytes. That means the space taken by the DataObject in its container, and not the size of the content that is of interest to the user. For cases where the content size is different (e.g. in compressed files the content is larger, in messages the content excludes headings and is smaller) use more specific properties, not necessarily subproperties of this one.<br/>URI: [nie:byteSize](https://w3id.org/semanticdesktop/nie#byteSize)<br/>Exact mappings: [legacy_nie:byteSize](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#byteSize) | <sub>0..1</sub><br/>integer | [DataObject](#dataobject) |
| <a id="slot-characterset"></a>**characterSet**<br/>Characterset in which the content of the InformationElement was created. Example: ISO-8859-1, UTF-8. One of the registered character sets at http://www.iana.org/assignments/character-sets. This characterSet is used to interpret any textual parts of the content. If more than one characterSet is used within one data object, use more specific properties.<br/>URI: [nie:characterSet](https://w3id.org/semanticdesktop/nie#characterSet)<br/>Exact mappings: [legacy_nie:characterSet](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#characterSet) | <sub>0..1</sub><br/>string | [InformationElement](#informationelement) |
| <a id="slot-comment"></a>**comment**<br/>A user comment about an InformationElement.<br/>URI: [nie:comment](https://w3id.org/semanticdesktop/nie#comment)<br/>Exact mappings: [legacy_nie:comment](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#comment) | <sub>0..\*</sub><br/>string | [InformationElement](#informationelement) |
| <a id="slot-contentcreated"></a>**contentCreated**<br/>The date of the content creation. This may not necessarily be equal to the date when the DataObject (i.e. the physical representation) itself was created. Compare with nie:created property.<br/>URI: [nie:contentCreated](https://w3id.org/semanticdesktop/nie#contentCreated)<br/>Exact mappings: [legacy_nie:contentCreated](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#contentCreated)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nao#created](https://w3id.org/semanticdesktop/nao#created) | <sub>0..\*</sub><br/>datetime | [InformationElement](#informationelement) |
| <a id="slot-contentlastmodified"></a>**contentLastModified**<br/>The date of the last modification of the original content (not its corresponding DataObject or local copy). Compare with nie:lastModified.<br/>URI: [nie:contentLastModified](https://w3id.org/semanticdesktop/nie#contentLastModified)<br/>Exact mappings: [legacy_nie:contentLastModified](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#contentLastModified)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nao#lastModified](https://w3id.org/semanticdesktop/nao#lastModified) | <sub>0..\*</sub><br/>datetime | [InformationElement](#informationelement) |
| <a id="slot-contentmodified"></a>**contentModified**<br/>The date of a modification of the original content (not its corresponding DataObject or local copy). Compare with nie:modified.<br/>URI: [nie:contentModified](https://w3id.org/semanticdesktop/nie#contentModified)<br/>Exact mappings: [legacy_nie:contentModified](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#contentModified) | <sub>0..\*</sub><br/>datetime | [InformationElement](#informationelement) |
| <a id="slot-contentsize"></a>**contentSize**<br/>The size of the content. This property can be used whenever the size of the content of an InformationElement differs from the size of the DataObject. (e.g. because of compression, encoding, encryption or any other representation issues). The contentSize in expressed in bytes.<br/>URI: [nie:contentSize](https://w3id.org/semanticdesktop/nie#contentSize)<br/>Exact mappings: [legacy_nie:contentSize](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#contentSize) | <sub>0..1</sub><br/>integer | [InformationElement](#informationelement) |
| <a id="slot-copyright"></a>**copyright**<br/>Content copyright<br/>URI: [nie:copyright](https://w3id.org/semanticdesktop/nie#copyright)<br/>Exact mappings: [legacy_nie:copyright](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#copyright)<br/>Broad mappings: [http://purl.org/dc/terms/accessRights](http://purl.org/dc/terms/accessRights) | <sub>0..\*</sub><br/>string |  |
| <a id="slot-coregraph"></a>**coreGraph**<br/>Connects the data object with the graph that contains information about it. Deprecated in favor of a more generic nao:isDataGraphFor.<br/>URI: [nie:coreGraph](https://w3id.org/semanticdesktop/nie#coreGraph)<br/>Exact mappings: [legacy_nie:coreGraph](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#coreGraph) | <sub>0..\*</sub><br/>[Resource](#resource) | [DataObject](#dataobject) |
| <a id="slot-created"></a>**created**<br/>Date of creation of the DataObject. Note that this date refers to the creation of the DataObject itself (i.e. the physical representation). Compare with nie:contentCreated.<br/>URI: [nie:created](https://w3id.org/semanticdesktop/nie#created)<br/>Exact mappings: [legacy_nie:created](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#created)<br/>Broad mappings: [http://purl.org/dc/terms/created](http://purl.org/dc/terms/created), [https://w3id.org/semanticdesktop/nao#created](https://w3id.org/semanticdesktop/nao#created) | <sub>0..\*</sub><br/>datetime | [DataObject](#dataobject) |
| <a id="slot-datasource"></a>**dataSource**<br/>Marks the provenance of a DataObject, what source does a data object come from.<br/>URI: [nie:dataSource](https://w3id.org/semanticdesktop/nie#dataSource)<br/>Exact mappings: [legacy_nie:dataSource](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#dataSource)<br/>Broad mappings: [http://purl.org/dc/elements/1.1/source](http://purl.org/dc/elements/1.1/source) | <sub>1..\*</sub><br/>[DataSource](#datasource) | [DataObject](#dataobject) |
| <a id="slot-depends"></a>**depends**<br/>Dependency relation. A piece of content depends on another piece of data in order to be properly understood/used/interpreted.<br/>URI: [nie:depends](https://w3id.org/semanticdesktop/nie#depends)<br/>Exact mappings: [legacy_nie:depends](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#depends) | <sub>0..\*</sub><br/>[DataObject](#dataobject) |  |
| <a id="slot-disclaimer"></a>**disclaimer**<br/>A disclaimer<br/>URI: [nie:disclaimer](https://w3id.org/semanticdesktop/nie#disclaimer)<br/>Exact mappings: [legacy_nie:disclaimer](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#disclaimer) | <sub>0..\*</sub><br/>string |  |
| <a id="slot-generator"></a>**generator**<br/>Software used to "generate" the contents. E.g. a word processor name.<br/>URI: [nie:generator](https://w3id.org/semanticdesktop/nie#generator)<br/>Exact mappings: [legacy_nie:generator](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#generator) | <sub>0..\*</sub><br/>string | [InformationElement](#informationelement) |
| <a id="slot-generatoroption"></a>**generatorOption**<br/>A common superproperty for all settings used by the generating software. This may include compression settings, algorithms, autosave, interlaced/non-interlaced etc. Note that this property has no range specified and therefore should not be used directly. Always use more specific properties.<br/>URI: [nie:generatorOption](https://w3id.org/semanticdesktop/nie#generatorOption)<br/>Exact mappings: [legacy_nie:generatorOption](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#generatorOption) | <sub>0..\*</sub><br/>[Resource](#resource) | [InformationElement](#informationelement) |
| <a id="slot-haslogicalpart"></a>**hasLogicalPart**<br/>Generic property used to express 'logical' containment relationships between InformationElements. NIE extensions are encouraged to provide more specific subproperties of this one. It is advisable for actual instances of InformationElement to use those specific subproperties. Note the difference between 'physical' containment (hasPart) and logical containment (hasLogicalPart)<br/>URI: [nie:hasLogicalPart](https://w3id.org/semanticdesktop/nie#hasLogicalPart)<br/>Exact mappings: [legacy_nie:hasLogicalPart](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#hasLogicalPart)<br/>Broad mappings: [http://purl.org/dc/terms/hasPart](http://purl.org/dc/terms/hasPart) | <sub>0..\*</sub><br/>[InformationElement](#informationelement) | [InformationElement](#informationelement) |
| <a id="slot-haspart"></a>**hasPart**<br/>Generic property used to express 'physical' containment relationships between DataObjects. NIE extensions are encouraged to provide more specific subproperties of this one. It is advisable for actual instances of DataObjects to use those specific subproperties. Note to the developers: Please be aware of the distinction between containment relation and provenance. The hasPart relation models physical containment, an InformationElement (a nmo:Message) can have a 'physical' part (an nfo:Attachment). Also, please note the difference between physical containment (hasPart) and logical containment (hasLogicalPart) the former has more strict meaning. They may occur independently of each other.<br/>URI: [nie:hasPart](https://w3id.org/semanticdesktop/nie#hasPart)<br/>Exact mappings: [legacy_nie:hasPart](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#hasPart)<br/>Broad mappings: [http://purl.org/dc/terms/hasPart](http://purl.org/dc/terms/hasPart) | <sub>0..\*</sub><br/>[DataObject](#dataobject) | [InformationElement](#informationelement) |
| <a id="slot-htmlcontent"></a>**htmlContent**<br/>The HTML content of an information element. This property can be used to store text including formatting in a generic fashion.<br/>URI: [nie:htmlContent](https://w3id.org/semanticdesktop/nie#htmlContent)<br/>Exact mappings: [legacy_nie:htmlContent](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#htmlContent) | <sub>0..1</sub><br/>string | [InformationElement](#informationelement) |
| <a id="slot-identifier"></a>**identifier**<br/>An unambiguous reference to the InformationElement within a given context. Recommended best practice is to identify the resource by means of a string conforming to a formal identification system.<br/>URI: [nie:identifier](https://w3id.org/semanticdesktop/nie#identifier)<br/>Exact mappings: [legacy_nie:identifier](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#identifier)<br/>Broad mappings: [http://purl.org/dc/elements/1.1/identifier](http://purl.org/dc/elements/1.1/identifier), [https://w3id.org/semanticdesktop/nao#identifier](https://w3id.org/semanticdesktop/nao#identifier) | <sub>0..\*</sub><br/>string | [InformationElement](#informationelement) |
| <a id="slot-informationelementdate"></a>**informationElementDate**<br/>A point or period of time associated with an event in the lifecycle of an Information Element. A common superproperty for all date-related properties of InformationElements in the NIE Framework.<br/>URI: [nie:informationElementDate](https://w3id.org/semanticdesktop/nie#informationElementDate)<br/>Exact mappings: [legacy_nie:informationElementDate](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#informationElementDate)<br/>Broad mappings: [http://purl.org/dc/elements/1.1/date](http://purl.org/dc/elements/1.1/date) | <sub>0..\*</sub><br/>datetime | [InformationElement](#informationelement) |
| <a id="slot-interpretedas"></a>**interpretedAs**<br/>Links the DataObject with the InformationElement it is interpreted as.<br/>URI: [nie:interpretedAs](https://w3id.org/semanticdesktop/nie#interpretedAs)<br/>Exact mappings: [legacy_nie:interpretedAs](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#interpretedAs) | <sub>0..\*</sub><br/>[InformationElement](#informationelement) | [DataObject](#dataobject) |
| <a id="slot-islogicalpartof"></a>**isLogicalPartOf**<br/>Generic property used to express 'logical' containment relationships between DataObjects. NIE extensions are encouraged to provide more specific subproperties of this one. It is advisable for actual instances of InformationElement to use those specific subproperties. Note the difference between 'physical' containment (isPartOf) and logical containment (isLogicalPartOf)<br/>URI: [nie:isLogicalPartOf](https://w3id.org/semanticdesktop/nie#isLogicalPartOf)<br/>Exact mappings: [legacy_nie:isLogicalPartOf](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#isLogicalPartOf)<br/>Broad mappings: [http://purl.org/dc/terms/isPartOf](http://purl.org/dc/terms/isPartOf) | <sub>0..\*</sub><br/>[InformationElement](#informationelement) | [InformationElement](#informationelement) |
| <a id="slot-ispartof"></a>**isPartOf**<br/>Generic property used to express containment relationships between DataObjects. NIE extensions are encouraged to provide more specific subproperties of this one. It is advisable for actual instances of DataObjects to use those specific subproperties. Note to the developers: Please be aware of the distinction between containment relation and provenance. The isPartOf relation models physical containment, a nie:DataObject (e.g. an nfo:Attachment) is a 'physical' part of an nie:InformationElement (a nmo:Message). Also, please note the difference between physical containment (isPartOf) and logical containment (isLogicalPartOf) the former has more strict meaning. They may occur independently of each other.<br/>URI: [nie:isPartOf](https://w3id.org/semanticdesktop/nie#isPartOf)<br/>Exact mappings: [legacy_nie:isPartOf](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#isPartOf)<br/>Broad mappings: [http://purl.org/dc/terms/isPartOf](http://purl.org/dc/terms/isPartOf) | <sub>0..\*</sub><br/>[InformationElement](#informationelement) | [DataObject](#dataobject) |
| <a id="slot-isstoredas"></a>**isStoredAs**<br/>Links the information element with the DataObject it is stored in.<br/>URI: [nie:isStoredAs](https://w3id.org/semanticdesktop/nie#isStoredAs)<br/>Exact mappings: [legacy_nie:isStoredAs](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#isStoredAs) | <sub>0..\*</sub><br/>[DataObject](#dataobject) | [InformationElement](#informationelement) |
| <a id="slot-keyword"></a>**keyword**<br/>Adapted DublinCore: The topic of the content of the resource, as keyword. No sentences here. Recommended best practice is to select a value from a controlled vocabulary or formal classification scheme.<br/>URI: [nie:keyword](https://w3id.org/semanticdesktop/nie#keyword)<br/>Exact mappings: [legacy_nie:keyword](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#keyword) | <sub>0..\*</sub><br/>string | [InformationElement](#informationelement) |
| <a id="slot-language"></a>**language**<br/>Language the InformationElement is expressed in. This property applies to the data object in its entirety. If the data object is divisible into parts expressed in multiple languages - more specific properties should be used. Users are encouraged to use the two-letter code specified in the RFC 3066<br/>URI: [nie:language](https://w3id.org/semanticdesktop/nie#language)<br/>Exact mappings: [legacy_nie:language](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#language)<br/>Broad mappings: [http://purl.org/dc/elements/1.1/language](http://purl.org/dc/elements/1.1/language) | <sub>0..1</sub><br/>string | [InformationElement](#informationelement) |
| <a id="slot-lastmodified"></a>**lastModified**<br/>Last modification date of the DataObject. Note that this date refers to the modification of the DataObject itself (i.e. the physical representation). Compare with nie:contentLastModified.<br/>URI: [nie:lastModified](https://w3id.org/semanticdesktop/nie#lastModified)<br/>Exact mappings: [legacy_nie:lastModified](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#lastModified)<br/>Broad mappings: [http://purl.org/dc/elements/1.1/date](http://purl.org/dc/elements/1.1/date), [https://w3id.org/semanticdesktop/nao#lastModified](https://w3id.org/semanticdesktop/nao#lastModified) | <sub>0..\*</sub><br/>datetime | [DataObject](#dataobject) |
| <a id="slot-lastrefreshed"></a>**lastRefreshed**<br/>Date when information about this data object was retrieved (for the first time) or last refreshed from the data source. This property is important for metadata extraction applications that don't receive any notifications of changes in the data source and have to poll it regularly. This may lead to information becoming out of date. In these cases this property may be used to determine the age of data, which is an important element of it's dependability.<br/>URI: [nie:lastRefreshed](https://w3id.org/semanticdesktop/nie#lastRefreshed)<br/>Exact mappings: [legacy_nie:lastRefreshed](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#lastRefreshed)<br/>Broad mappings: [http://purl.org/dc/elements/1.1/date](http://purl.org/dc/elements/1.1/date) | <sub>0..1</sub><br/>datetime | [DataObject](#dataobject) |
| <a id="slot-legal"></a>**legal**<br/>A common superproperty for all properties that point at legal information about an Information Element<br/>URI: [nie:legal](https://w3id.org/semanticdesktop/nie#legal)<br/>Exact mappings: [legacy_nie:legal](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#legal)<br/>Broad mappings: [http://purl.org/dc/elements/1.1/rights](http://purl.org/dc/elements/1.1/rights) | <sub>0..\*</sub><br/>string | [InformationElement](#informationelement) |
| <a id="slot-license"></a>**license**<br/>Terms and intellectual property rights licensing conditions.<br/>URI: [nie:license](https://w3id.org/semanticdesktop/nie#license)<br/>Exact mappings: [legacy_nie:license](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#license)<br/>Broad mappings: [http://purl.org/dc/terms/license](http://purl.org/dc/terms/license) | <sub>0..\*</sub><br/>string |  |
| <a id="slot-licensetype"></a>**licenseType**<br/>The type of the license. Possible values for this field may include "GPL", "BSD", "Creative Commons" etc.<br/>URI: [nie:licenseType](https://w3id.org/semanticdesktop/nie#licenseType)<br/>Exact mappings: [legacy_nie:licenseType](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#licenseType) | <sub>0..\*</sub><br/>string |  |
| <a id="slot-links"></a>**links**<br/>A linking relation. A piece of content links/mentions a piece of data<br/>URI: [nie:links](https://w3id.org/semanticdesktop/nie#links)<br/>Exact mappings: [legacy_nie:links](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#links) | <sub>0..\*</sub><br/>[DataObject](#dataobject) | [InformationElement](#informationelement) |
| <a id="slot-mimetype"></a>**mimeType**<br/>The mime type of the resource, if available. Example: "text/plain". See http://www.iana.org/assignments/media-types/. This property applies to data objects that can be described with one mime type. In cases where the object as a whole has one mime type, while it's parts have other mime types, or there is no mime type that can be applied to the object as a whole, but some parts of the content have mime types - use more specific properties.<br/>URI: [nie:mimeType](https://w3id.org/semanticdesktop/nie#mimeType)<br/>Exact mappings: [legacy_nie:mimeType](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#mimeType) | <sub>0..1</sub><br/>string | [InformationElement](#informationelement) |
| <a id="slot-modified"></a>**modified**<br/>Date the DataObject was changed in any way. Note that this date refers to the modification of the DataObject itself (i.e. the physical representation). Compare with nie:contentModified.<br/>URI: [nie:modified](https://w3id.org/semanticdesktop/nie#modified)<br/>Exact mappings: [legacy_nie:modified](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#modified) | <sub>0..\*</sub><br/>datetime | [DataObject](#dataobject) |
| <a id="slot-plaintextcontent"></a>**plainTextContent**<br/>Plain-text representation of the content of a InformationElement with all markup removed. The main purpose of this property is full-text indexing and search. Its exact content is considered application-specific. The user can make no assumptions about what is and what is not contained within. Applications should use more specific properties wherever possible.<br/>URI: [nie:plainTextContent](https://w3id.org/semanticdesktop/nie#plainTextContent)<br/>Exact mappings: [legacy_nie:plainTextContent](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#plainTextContent) | <sub>0..1</sub><br/>string | [InformationElement](#informationelement) |
| <a id="slot-relatedto"></a>**relatedTo**<br/>A common superproperty for all relations between a piece of content and other pieces of data (which may be interpreted as other pieces of content).<br/>URI: [nie:relatedTo](https://w3id.org/semanticdesktop/nie#relatedTo)<br/>Exact mappings: [legacy_nie:relatedTo](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#relatedTo)<br/>Broad mappings: [http://purl.org/dc/elements/1.1/relation](http://purl.org/dc/elements/1.1/relation) | <sub>0..\*</sub><br/>[DataObject](#dataobject) | [InformationElement](#informationelement) |
| <a id="slot-rootelementof"></a>**rootElementOf**<br/>DataObjects extracted from a single data source are organized into a containment tree. This property links the root of that tree with the datasource it has been extracted from<br/>URI: [nie:rootElementOf](https://w3id.org/semanticdesktop/nie#rootElementOf)<br/>Exact mappings: [legacy_nie:rootElementOf](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#rootElementOf) | <sub>0..\*</sub><br/>[DataSource](#datasource) | [InformationElement](#informationelement) |
| <a id="slot-subject"></a>**subject**<br/>An overall topic of the content of a InformationElement<br/>URI: [nie:subject](https://w3id.org/semanticdesktop/nie#subject)<br/>Exact mappings: [legacy_nie:subject](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#subject)<br/>Broad mappings: [http://purl.org/dc/elements/1.1/subject](http://purl.org/dc/elements/1.1/subject) | <sub>0..\*</sub><br/>string | [InformationElement](#informationelement) |
| <a id="slot-title"></a>**title**<br/>Name given to an InformationElement<br/>URI: [nie:title](https://w3id.org/semanticdesktop/nie#title)<br/>Exact mappings: [legacy_nie:title](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#title)<br/>Broad mappings: [http://purl.org/dc/elements/1.1/title](http://purl.org/dc/elements/1.1/title), [https://w3id.org/semanticdesktop/nao#prefLabel](https://w3id.org/semanticdesktop/nao#prefLabel) | <sub>0..1</sub><br/>string | [InformationElement](#informationelement) |
| <a id="slot-url"></a>**url**<br/>URL of a DataObject. It points to the location of the object. A typial usage is FileDataObject. In cases where creating a simple file:// or http:// URL for a file is difficult (e.g. for files inside compressed archives) the applications are encouraged to use conventions defined by Apache Commons VFS Project at http://jakarta.apache.org/ commons/ vfs/ filesystems.html.<br/>URI: [nie:url](https://w3id.org/semanticdesktop/nie#url)<br/>Exact mappings: [legacy_nie:url](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#url) | <sub>0..1</sub><br/>[Resource](#resource) | [DataObject](#dataobject) |
| <a id="slot-version"></a>**version**<br/>The current version of the given data object. Exact semantics is unspecified at this level. Use more specific subproperties if needed.<br/>URI: [nie:version](https://w3id.org/semanticdesktop/nie#version)<br/>Exact mappings: [legacy_nie:version](http://www.semanticdesktop.org/ontologies/2007/01/19/nie#version)<br/>Broad mappings: [http://purl.org/dc/terms/hasVersion](http://purl.org/dc/terms/hasVersion) | <sub>0..\*</sub><br/>string | [InformationElement](#informationelement) |

