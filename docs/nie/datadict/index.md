
# NIE


**metamodel version:** 1.12.0

**version:** 0.1.0


The NIE vocabulary, adapted from its upstream source.


## Class Diagram

![class_diagram](images/class_diagram.svg)

## ERD Diagram

![erd_diagram](images/erd_diagram.svg)

## Classes


### DataObject

A unit of data that is created, annotated and processed on the user desktop. It represents a native structure the user works with. The usage of the term 'native' is important. It means that a DataObject can be directly mapped to a data structure maintained by a native application. This may be a file, a set of files or a part of a file. The granularity depends on the user. This class is not intended to be instantiated by itself. Use more specific subclasses.

![class_dataobject_erd](images/class_dataobject_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[byteSize](#bytesize)** | <sub>0..1</sub> | integer | The overall size of the data object in bytes. That means the space taken by the DataObject in its container, and not the size of the content that is of interest to the user. For cases where the content size is different (e.g. in compressed files the content is larger, in messages the content excludes headings and is smaller) use more specific properties, not necessarily subproperties of this one. |
| **[coreGraph](#coregraph)** | <sub>0..\*</sub> | [Resource](#resource) | Connects the data object with the graph that contains information about it. Deprecated in favor of a more generic nao:isDataGraphFor. |
| **[created](#created)** | <sub>0..\*</sub> | datetime | Date of creation of the DataObject. Note that this date refers to the creation of the DataObject itself (i.e. the physical representation). Compare with nie:contentCreated. |
| **[dataSource](#datasource)** | <sub>1..\*</sub> | [DataSource](#datasource) | Marks the provenance of a DataObject, what source does a data object come from. |
| **[interpretedAs](#interpretedas)** | <sub>0..\*</sub> | [InformationElement](#informationelement) | Links the DataObject with the InformationElement it is interpreted as. |
| **[isPartOf](#ispartof)** | <sub>0..\*</sub> | [InformationElement](#informationelement) | Generic property used to express containment relationships between DataObjects. NIE extensions are encouraged to provide more specific subproperties of this one. It is advisable for actual instances of DataObjects to use those specific subproperties. Note to the developers: Please be aware of the distinction between containment relation and provenance. The isPartOf relation models physical containment, a nie:DataObject (e.g. an nfo:Attachment) is a 'physical' part of an nie:InformationElement (a nmo:Message). Also, please note the difference between physical containment (isPartOf) and logical containment (isLogicalPartOf) the former has more strict meaning. They may occur independently of each other. |
| **[lastModified](#lastmodified)** | <sub>0..\*</sub> | datetime | Last modification date of the DataObject. Note that this date refers to the modification of the DataObject itself (i.e. the physical representation). Compare with nie:contentLastModified. |
| **[lastRefreshed](#lastrefreshed)** | <sub>0..1</sub> | datetime | Date when information about this data object was retrieved (for the first time) or last refreshed from the data source. This property is important for metadata extraction applications that don't receive any notifications of changes in the data source and have to poll it regularly. This may lead to information becoming out of date. In these cases this property may be used to determine the age of data, which is an important element of it's dependability. |
| **[modified](#modified)** | <sub>0..\*</sub> | datetime | Date the DataObject was changed in any way. Note that this date refers to the modification of the DataObject itself (i.e. the physical representation). Compare with nie:contentModified. |
| **[url](#url)** | <sub>0..1</sub> | [Resource](#resource) | URL of a DataObject. It points to the location of the object. A typial usage is FileDataObject. In cases where creating a simple file:// or http:// URL for a file is difficult (e.g. for files inside compressed archives) the applications are encouraged to use conventions defined by Apache Commons VFS Project at http://jakarta.apache.org/ commons/ vfs/ filesystems.html. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[InformationElement](#informationelement)** : hasPart  <sub>0..\*</sub> 
 *  **[InformationElement](#informationelement)** : isStoredAs  <sub>0..\*</sub> 
 *  **[InformationElement](#informationelement)** : links  <sub>0..\*</sub> 
 *  **[InformationElement](#informationelement)** : relatedTo  <sub>0..\*</sub> 




### DataSource

A superclass for all entities from which DataObjects can be extracted. Each entity represents a native application or some other system that manages information that may be of interest to the user of the Semantic Desktop. Subclasses may include FileSystems, Mailboxes, Calendars, websites etc. The exact choice of subclasses and their properties is considered application-specific. Each data extraction application is supposed to provide it's own DataSource ontology. Such an ontology should contain supported data source types coupled with properties necessary for the application to gain access to the data sources.  (paths, urls, passwords  etc...)

![class_datasource_erd](images/class_datasource_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[DataObject](#dataobject)** : dataSource  <sub>1..\*</sub> 
 *  **[InformationElement](#informationelement)** : rootElementOf  <sub>0..\*</sub> 




### InformationElement

A unit of content the user works with. This is a superclass for all interpretations of a DataObject.

![class_informationelement_erd](images/class_informationelement_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[description](#description)** | <sub>0..\*</sub> | string | A textual description of the resource. This property may be used for any metadata fields that provide some meta-information or comment about a resource in the form of a passage of text. This property is not to be confused with nie:plainTextContent. Use more specific subproperties wherever possible. |
| **[characterSet](#characterset)** | <sub>0..1</sub> | string | Characterset in which the content of the InformationElement was created. Example: ISO-8859-1, UTF-8. One of the registered character sets at http://www.iana.org/assignments/character-sets. This characterSet is used to interpret any textual parts of the content. If more than one characterSet is used within one data object, use more specific properties. |
| **[comment](#comment)** | <sub>0..\*</sub> | string | A user comment about an InformationElement. |
| **[contentCreated](#contentcreated)** | <sub>0..\*</sub> | datetime | The date of the content creation. This may not necessarily be equal to the date when the DataObject (i.e. the physical representation) itself was created. Compare with nie:created property. |
| **[contentLastModified](#contentlastmodified)** | <sub>0..\*</sub> | datetime | The date of the last modification of the original content (not its corresponding DataObject or local copy). Compare with nie:lastModified. |
| **[contentModified](#contentmodified)** | <sub>0..\*</sub> | datetime | The date of a modification of the original content (not its corresponding DataObject or local copy). Compare with nie:modified. |
| **[contentSize](#contentsize)** | <sub>0..1</sub> | integer | The size of the content. This property can be used whenever the size of the content of an InformationElement differs from the size of the DataObject. (e.g. because of compression, encoding, encryption or any other representation issues). The contentSize in expressed in bytes. |
| **[generator](#generator)** | <sub>0..\*</sub> | string | Software used to "generate" the contents. E.g. a word processor name. |
| **[generatorOption](#generatoroption)** | <sub>0..\*</sub> | [Resource](#resource) | A common superproperty for all settings used by the generating software. This may include compression settings, algorithms, autosave, interlaced/non-interlaced etc. Note that this property has no range specified and therefore should not be used directly. Always use more specific properties. |
| **[hasLogicalPart](#haslogicalpart)** | <sub>0..\*</sub> | [InformationElement](#informationelement) | Generic property used to express 'logical' containment relationships between InformationElements. NIE extensions are encouraged to provide more specific subproperties of this one. It is advisable for actual instances of InformationElement to use those specific subproperties. Note the difference between 'physical' containment (hasPart) and logical containment (hasLogicalPart) |
| **[hasPart](#haspart)** | <sub>0..\*</sub> | [DataObject](#dataobject) | Generic property used to express 'physical' containment relationships between DataObjects. NIE extensions are encouraged to provide more specific subproperties of this one. It is advisable for actual instances of DataObjects to use those specific subproperties. Note to the developers: Please be aware of the distinction between containment relation and provenance. The hasPart relation models physical containment, an InformationElement (a nmo:Message) can have a 'physical' part (an nfo:Attachment). Also, please note the difference between physical containment (hasPart) and logical containment (hasLogicalPart) the former has more strict meaning. They may occur independently of each other. |
| **[htmlContent](#htmlcontent)** | <sub>0..1</sub> | string | The HTML content of an information element. This property can be used to store text including formatting in a generic fashion. |
| **[identifier](#identifier)** | <sub>0..\*</sub> | string | An unambiguous reference to the InformationElement within a given context. Recommended best practice is to identify the resource by means of a string conforming to a formal identification system. |
| **[informationElementDate](#informationelementdate)** | <sub>0..\*</sub> | datetime | A point or period of time associated with an event in the lifecycle of an Information Element. A common superproperty for all date-related properties of InformationElements in the NIE Framework. |
| **[isLogicalPartOf](#islogicalpartof)** | <sub>0..\*</sub> | [InformationElement](#informationelement) | Generic property used to express 'logical' containment relationships between DataObjects. NIE extensions are encouraged to provide more specific subproperties of this one. It is advisable for actual instances of InformationElement to use those specific subproperties. Note the difference between 'physical' containment (isPartOf) and logical containment (isLogicalPartOf) |
| **[isStoredAs](#isstoredas)** | <sub>0..\*</sub> | [DataObject](#dataobject) | Links the information element with the DataObject it is stored in. |
| **[keyword](#keyword)** | <sub>0..\*</sub> | string | Adapted DublinCore: The topic of the content of the resource, as keyword. No sentences here. Recommended best practice is to select a value from a controlled vocabulary or formal classification scheme. |
| **[language](#language)** | <sub>0..1</sub> | string | Language the InformationElement is expressed in. This property applies to the data object in its entirety. If the data object is divisible into parts expressed in multiple languages - more specific properties should be used. Users are encouraged to use the two-letter code specified in the RFC 3066 |
| **[legal](#legal)** | <sub>0..\*</sub> | string | A common superproperty for all properties that point at legal information about an Information Element |
| **[links](#links)** | <sub>0..\*</sub> | [DataObject](#dataobject) | A linking relation. A piece of content links/mentions a piece of data |
| **[mimeType](#mimetype)** | <sub>0..1</sub> | string | The mime type of the resource, if available. Example: "text/plain". See http://www.iana.org/assignments/media-types/. This property applies to data objects that can be described with one mime type. In cases where the object as a whole has one mime type, while it's parts have other mime types, or there is no mime type that can be applied to the object as a whole, but some parts of the content have mime types - use more specific properties. |
| **[plainTextContent](#plaintextcontent)** | <sub>0..1</sub> | string | Plain-text representation of the content of a InformationElement with all markup removed. The main purpose of this property is full-text indexing and search. Its exact content is considered application-specific. The user can make no assumptions about what is and what is not contained within. Applications should use more specific properties wherever possible. |
| **[relatedTo](#relatedto)** | <sub>0..\*</sub> | [DataObject](#dataobject) | A common superproperty for all relations between a piece of content and other pieces of data (which may be interpreted as other pieces of content). |
| **[rootElementOf](#rootelementof)** | <sub>0..\*</sub> | [DataSource](#datasource) | DataObjects extracted from a single data source are organized into a containment tree. This property links the root of that tree with the datasource it has been extracted from |
| **[subject](#subject)** | <sub>0..\*</sub> | string | An overall topic of the content of a InformationElement |
| **[title](#title)** | <sub>0..1</sub> | string | Name given to an InformationElement |
| **[version](#version)** | <sub>0..\*</sub> | string | The current version of the given data object. Exact semantics is unspecified at this level. Use more specific subproperties if needed. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[InformationElement](#informationelement)** : hasLogicalPart  <sub>0..\*</sub> 
 *  **[DataObject](#dataobject)** : interpretedAs  <sub>0..\*</sub> 
 *  **[InformationElement](#informationelement)** : isLogicalPartOf  <sub>0..\*</sub> 
 *  **[DataObject](#dataobject)** : isPartOf  <sub>0..\*</sub> 




### Resource

Anything that has an identifier; the root of every module.

![class_resource_erd](images/class_resource_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Children

 * [DataObject](#dataobject) - A unit of data that is created, annotated and processed on the user desktop. It represents a native structure the user works with. The usage of the term 'native' is important. It means that a DataObject can be directly mapped to a data structure maintained by a native application. This may be a file, a set of files or a part of a file. The granularity depends on the user. This class is not intended to be instantiated by itself. Use more specific subclasses.
 * [DataSource](#datasource) - A superclass for all entities from which DataObjects can be extracted. Each entity represents a native application or some other system that manages information that may be of interest to the user of the Semantic Desktop. Subclasses may include FileSystems, Mailboxes, Calendars, websites etc. The exact choice of subclasses and their properties is considered application-specific. Each data extraction application is supposed to provide it's own DataSource ontology. Such an ontology should contain supported data source types coupled with properties necessary for the application to gain access to the data sources.  (paths, urls, passwords  etc...)
 * [InformationElement](#informationelement) - A unit of content the user works with. This is a superclass for all interpretations of a DataObject.

#### Referenced by:

 *  **[DataObject](#dataobject)** : coreGraph  <sub>0..\*</sub> 
 *  **[InformationElement](#informationelement)** : generatorOption  <sub>0..\*</sub> 
 *  **[DataObject](#dataobject)** : url  <sub>0..1</sub> 




## Slots

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="id"></a>**id**<br/>Identifier of a resource. | <sub>1..1</sub><br/>uriorcurie | [DataObject](#dataobject), [DataSource](#datasource), [InformationElement](#informationelement), [Resource](#resource) |
| <a id="description"></a>**description**<br/>A textual description of the resource. This property may be used for any metadata fields that provide some meta-information or comment about a resource in the form of a passage of text. This property is not to be confused with nie:plainTextContent. Use more specific subproperties wherever possible. | <sub>0..\*</sub><br/>string | [InformationElement](#informationelement) |
| <a id="bytesize"></a>**byteSize**<br/>The overall size of the data object in bytes. That means the space taken by the DataObject in its container, and not the size of the content that is of interest to the user. For cases where the content size is different (e.g. in compressed files the content is larger, in messages the content excludes headings and is smaller) use more specific properties, not necessarily subproperties of this one. | <sub>0..1</sub><br/>integer | [DataObject](#dataobject) |
| <a id="characterset"></a>**characterSet**<br/>Characterset in which the content of the InformationElement was created. Example: ISO-8859-1, UTF-8. One of the registered character sets at http://www.iana.org/assignments/character-sets. This characterSet is used to interpret any textual parts of the content. If more than one characterSet is used within one data object, use more specific properties. | <sub>0..1</sub><br/>string | [InformationElement](#informationelement) |
| <a id="comment"></a>**comment**<br/>A user comment about an InformationElement. | <sub>0..\*</sub><br/>string | [InformationElement](#informationelement) |
| <a id="contentcreated"></a>**contentCreated**<br/>The date of the content creation. This may not necessarily be equal to the date when the DataObject (i.e. the physical representation) itself was created. Compare with nie:created property. | <sub>0..1</sub><br/>datetime | [InformationElement](#informationelement) |
| <a id="contentlastmodified"></a>**contentLastModified**<br/>The date of the last modification of the original content (not its corresponding DataObject or local copy). Compare with nie:lastModified. | <sub>0..1</sub><br/>datetime | [InformationElement](#informationelement) |
| <a id="contentmodified"></a>**contentModified**<br/>The date of a modification of the original content (not its corresponding DataObject or local copy). Compare with nie:modified. | <sub>0..\*</sub><br/>datetime | [InformationElement](#informationelement) |
| <a id="contentsize"></a>**contentSize**<br/>The size of the content. This property can be used whenever the size of the content of an InformationElement differs from the size of the DataObject. (e.g. because of compression, encoding, encryption or any other representation issues). The contentSize in expressed in bytes. | <sub>0..1</sub><br/>integer | [InformationElement](#informationelement) |
| <a id="copyright"></a>**copyright**<br/>Content copyright | <sub>0..\*</sub><br/>string |  |
| <a id="coregraph"></a>**coreGraph**<br/>Connects the data object with the graph that contains information about it. Deprecated in favor of a more generic nao:isDataGraphFor. | <sub>0..\*</sub><br/>[Resource](#resource) | [DataObject](#dataobject) |
| <a id="created"></a>**created**<br/>Date of creation of the DataObject. Note that this date refers to the creation of the DataObject itself (i.e. the physical representation). Compare with nie:contentCreated. | <sub>0..1</sub><br/>datetime | [DataObject](#dataobject) |
| <a id="datasource"></a>**dataSource**<br/>Marks the provenance of a DataObject, what source does a data object come from. | <sub>1..\*</sub><br/>[DataSource](#datasource) | [DataObject](#dataobject) |
| <a id="depends"></a>**depends**<br/>Dependency relation. A piece of content depends on another piece of data in order to be properly understood/used/interpreted. | <sub>0..\*</sub><br/>[DataObject](#dataobject) |  |
| <a id="disclaimer"></a>**disclaimer**<br/>A disclaimer | <sub>0..\*</sub><br/>string |  |
| <a id="generator"></a>**generator**<br/>Software used to "generate" the contents. E.g. a word processor name. | <sub>0..\*</sub><br/>string | [InformationElement](#informationelement) |
| <a id="generatoroption"></a>**generatorOption**<br/>A common superproperty for all settings used by the generating software. This may include compression settings, algorithms, autosave, interlaced/non-interlaced etc. Note that this property has no range specified and therefore should not be used directly. Always use more specific properties. | <sub>0..\*</sub><br/>[Resource](#resource) | [InformationElement](#informationelement) |
| <a id="haslogicalpart"></a>**hasLogicalPart**<br/>Generic property used to express 'logical' containment relationships between InformationElements. NIE extensions are encouraged to provide more specific subproperties of this one. It is advisable for actual instances of InformationElement to use those specific subproperties. Note the difference between 'physical' containment (hasPart) and logical containment (hasLogicalPart) | <sub>0..\*</sub><br/>[InformationElement](#informationelement) | [InformationElement](#informationelement) |
| <a id="haspart"></a>**hasPart**<br/>Generic property used to express 'physical' containment relationships between DataObjects. NIE extensions are encouraged to provide more specific subproperties of this one. It is advisable for actual instances of DataObjects to use those specific subproperties. Note to the developers: Please be aware of the distinction between containment relation and provenance. The hasPart relation models physical containment, an InformationElement (a nmo:Message) can have a 'physical' part (an nfo:Attachment). Also, please note the difference between physical containment (hasPart) and logical containment (hasLogicalPart) the former has more strict meaning. They may occur independently of each other. | <sub>0..\*</sub><br/>[DataObject](#dataobject) | [InformationElement](#informationelement) |
| <a id="htmlcontent"></a>**htmlContent**<br/>The HTML content of an information element. This property can be used to store text including formatting in a generic fashion. | <sub>0..1</sub><br/>string | [InformationElement](#informationelement) |
| <a id="identifier"></a>**identifier**<br/>An unambiguous reference to the InformationElement within a given context. Recommended best practice is to identify the resource by means of a string conforming to a formal identification system. | <sub>0..\*</sub><br/>string | [InformationElement](#informationelement) |
| <a id="informationelementdate"></a>**informationElementDate**<br/>A point or period of time associated with an event in the lifecycle of an Information Element. A common superproperty for all date-related properties of InformationElements in the NIE Framework. | <sub>0..\*</sub><br/>datetime | [InformationElement](#informationelement) |
| <a id="interpretedas"></a>**interpretedAs**<br/>Links the DataObject with the InformationElement it is interpreted as. | <sub>0..\*</sub><br/>[InformationElement](#informationelement) | [DataObject](#dataobject) |
| <a id="islogicalpartof"></a>**isLogicalPartOf**<br/>Generic property used to express 'logical' containment relationships between DataObjects. NIE extensions are encouraged to provide more specific subproperties of this one. It is advisable for actual instances of InformationElement to use those specific subproperties. Note the difference between 'physical' containment (isPartOf) and logical containment (isLogicalPartOf) | <sub>0..\*</sub><br/>[InformationElement](#informationelement) | [InformationElement](#informationelement) |
| <a id="ispartof"></a>**isPartOf**<br/>Generic property used to express containment relationships between DataObjects. NIE extensions are encouraged to provide more specific subproperties of this one. It is advisable for actual instances of DataObjects to use those specific subproperties. Note to the developers: Please be aware of the distinction between containment relation and provenance. The isPartOf relation models physical containment, a nie:DataObject (e.g. an nfo:Attachment) is a 'physical' part of an nie:InformationElement (a nmo:Message). Also, please note the difference between physical containment (isPartOf) and logical containment (isLogicalPartOf) the former has more strict meaning. They may occur independently of each other. | <sub>0..\*</sub><br/>[InformationElement](#informationelement) | [DataObject](#dataobject) |
| <a id="isstoredas"></a>**isStoredAs**<br/>Links the information element with the DataObject it is stored in. | <sub>0..\*</sub><br/>[DataObject](#dataobject) | [InformationElement](#informationelement) |
| <a id="keyword"></a>**keyword**<br/>Adapted DublinCore: The topic of the content of the resource, as keyword. No sentences here. Recommended best practice is to select a value from a controlled vocabulary or formal classification scheme. | <sub>0..\*</sub><br/>string | [InformationElement](#informationelement) |
| <a id="language"></a>**language**<br/>Language the InformationElement is expressed in. This property applies to the data object in its entirety. If the data object is divisible into parts expressed in multiple languages - more specific properties should be used. Users are encouraged to use the two-letter code specified in the RFC 3066 | <sub>0..1</sub><br/>string | [InformationElement](#informationelement) |
| <a id="lastmodified"></a>**lastModified**<br/>Last modification date of the DataObject. Note that this date refers to the modification of the DataObject itself (i.e. the physical representation). Compare with nie:contentLastModified. | <sub>0..1</sub><br/>datetime | [DataObject](#dataobject) |
| <a id="lastrefreshed"></a>**lastRefreshed**<br/>Date when information about this data object was retrieved (for the first time) or last refreshed from the data source. This property is important for metadata extraction applications that don't receive any notifications of changes in the data source and have to poll it regularly. This may lead to information becoming out of date. In these cases this property may be used to determine the age of data, which is an important element of it's dependability. | <sub>0..1</sub><br/>datetime | [DataObject](#dataobject) |
| <a id="legal"></a>**legal**<br/>A common superproperty for all properties that point at legal information about an Information Element | <sub>0..\*</sub><br/>string | [InformationElement](#informationelement) |
| <a id="license"></a>**license**<br/>Terms and intellectual property rights licensing conditions. | <sub>0..\*</sub><br/>string |  |
| <a id="licensetype"></a>**licenseType**<br/>The type of the license. Possible values for this field may include "GPL", "BSD", "Creative Commons" etc. | <sub>0..\*</sub><br/>string |  |
| <a id="links"></a>**links**<br/>A linking relation. A piece of content links/mentions a piece of data | <sub>0..\*</sub><br/>[DataObject](#dataobject) | [InformationElement](#informationelement) |
| <a id="mimetype"></a>**mimeType**<br/>The mime type of the resource, if available. Example: "text/plain". See http://www.iana.org/assignments/media-types/. This property applies to data objects that can be described with one mime type. In cases where the object as a whole has one mime type, while it's parts have other mime types, or there is no mime type that can be applied to the object as a whole, but some parts of the content have mime types - use more specific properties. | <sub>0..1</sub><br/>string | [InformationElement](#informationelement) |
| <a id="modified"></a>**modified**<br/>Date the DataObject was changed in any way. Note that this date refers to the modification of the DataObject itself (i.e. the physical representation). Compare with nie:contentModified. | <sub>0..\*</sub><br/>datetime | [DataObject](#dataobject) |
| <a id="plaintextcontent"></a>**plainTextContent**<br/>Plain-text representation of the content of a InformationElement with all markup removed. The main purpose of this property is full-text indexing and search. Its exact content is considered application-specific. The user can make no assumptions about what is and what is not contained within. Applications should use more specific properties wherever possible. | <sub>0..1</sub><br/>string | [InformationElement](#informationelement) |
| <a id="relatedto"></a>**relatedTo**<br/>A common superproperty for all relations between a piece of content and other pieces of data (which may be interpreted as other pieces of content). | <sub>0..\*</sub><br/>[DataObject](#dataobject) | [InformationElement](#informationelement) |
| <a id="rootelementof"></a>**rootElementOf**<br/>DataObjects extracted from a single data source are organized into a containment tree. This property links the root of that tree with the datasource it has been extracted from | <sub>0..\*</sub><br/>[DataSource](#datasource) | [InformationElement](#informationelement) |
| <a id="subject"></a>**subject**<br/>An overall topic of the content of a InformationElement | <sub>0..\*</sub><br/>string | [InformationElement](#informationelement) |
| <a id="title"></a>**title**<br/>Name given to an InformationElement | <sub>0..1</sub><br/>string | [InformationElement](#informationelement) |
| <a id="url"></a>**url**<br/>URL of a DataObject. It points to the location of the object. A typial usage is FileDataObject. In cases where creating a simple file:// or http:// URL for a file is difficult (e.g. for files inside compressed archives) the applications are encouraged to use conventions defined by Apache Commons VFS Project at http://jakarta.apache.org/ commons/ vfs/ filesystems.html. | <sub>0..1</sub><br/>[Resource](#resource) | [DataObject](#dataobject) |
| <a id="version"></a>**version**<br/>The current version of the given data object. Exact semantics is unspecified at this level. Use more specific subproperties if needed. | <sub>0..\*</sub><br/>string | [InformationElement](#informationelement) |

