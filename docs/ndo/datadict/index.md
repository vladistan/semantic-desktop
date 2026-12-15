
# NDO


**metamodel version:** 1.12.0

**version:** 0.1.0


The NDO vocabulary, adapted from its upstream source.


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
| [NDO vocabulary](#ndo-vocabulary) | `https://w3id.org/semanticdesktop/ndo` | 4 | 0 |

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

 * [DownloadEvent](#downloadevent) - A single event (from the point of view of the user) of downloading of a file or a set of files. Use nuao:involves to indicate the files involved. The event is assigned to downloaded copies of files. Can be assigned to multiple files.
 * [P2PFile](#p2pfile) - A file available via a peer-to-peer network
 * [Torrent](#torrent) - A .torrent file which contains references(ndo:TorrentedFile) to files available via BitTorrent. The references are pointed to via nie:hasLogicalPart

#### Referenced by:

 *  **[DownloadEvent](#downloadevent)** : referrer  <sub>0..\*</sub> 




## NDO vocabulary

Schema `https://w3id.org/semanticdesktop/ndo`

The NDO vocabulary, adapted from its upstream source.

| Name | Kind | Description |
| --- | --- | --- |
| [DownloadEvent](#downloadevent) | Class | A single event (from the point of view of the user) of downloading of a file or a set of files. Use nuao:involves to indicate the files involved. The event is assigned to downloaded copies of files. Can be assigned to multiple files. |
| [P2PFile](#p2pfile) | Class | A file available via a peer-to-peer network |
| [Torrent](#torrent) | Class | A .torrent file which contains references(ndo:TorrentedFile) to files available via BitTorrent. The references are pointed to via nie:hasLogicalPart |
| [TorrentedFile](#torrentedfile) | Class | A file available via a BitTorrent peer-to-peer network |
![section_ndo_vocabulary_erd](images/section_ndo_vocabulary_erd.svg#only-light)![section_ndo_vocabulary_erd_dark](images/section_ndo_vocabulary_erd_dark.svg#only-dark)

### DownloadEvent

A single event (from the point of view of the user) of downloading of a file or a set of files. Use nuao:involves to indicate the files involved. The event is assigned to downloaded copies of files. Can be assigned to multiple files.

URI: [ndo:DownloadEvent](https://w3id.org/semanticdesktop/ndo#DownloadEvent)

Exact mappings: [legacy_ndo:DownloadEvent](http://www.semanticdesktop.org/ontologies/2010/04/30/ndo#DownloadEvent)

Broad mappings: [https://w3id.org/semanticdesktop/nuao#DesktopEvent](https://w3id.org/semanticdesktop/nuao#DesktopEvent)

![class_downloadevent_erd](images/class_downloadevent_erd.svg#only-light)![class_downloadevent_erd_dark](images/class_downloadevent_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[referrer](#slot-referrer)** | <sub>0..\*</sub> | [Resource](#resource) | Points to the Information Element that contained the link to the download source which was used in the download event. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### P2PFile

A file available via a peer-to-peer network

URI: [ndo:P2PFile](https://w3id.org/semanticdesktop/ndo#P2PFile)

Exact mappings: [legacy_ndo:P2PFile](http://www.semanticdesktop.org/ontologies/2010/04/30/ndo#P2PFile)

Broad mappings: [https://w3id.org/semanticdesktop/nfo#RemoteDataObject](https://w3id.org/semanticdesktop/nfo#RemoteDataObject)


#### Local class diagram

![class_p2pfile_local](images/class_p2pfile_local.svg#only-light)![class_p2pfile_local_dark](images/class_p2pfile_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [TorrentedFile](#torrentedfile) - A file available via a BitTorrent peer-to-peer network




### Torrent

A .torrent file which contains references(ndo:TorrentedFile) to files available via BitTorrent. The references are pointed to via nie:hasLogicalPart

URI: [ndo:Torrent](https://w3id.org/semanticdesktop/ndo#Torrent)

Exact mappings: [legacy_ndo:Torrent](http://www.semanticdesktop.org/ontologies/2010/04/30/ndo#Torrent)

Broad mappings: [https://w3id.org/semanticdesktop/nie#InformationElement](https://w3id.org/semanticdesktop/nie#InformationElement)


#### Local class diagram

![class_torrent_local](images/class_torrent_local.svg#only-light)![class_torrent_local_dark](images/class_torrent_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### TorrentedFile

A file available via a BitTorrent peer-to-peer network

URI: [ndo:TorrentedFile](https://w3id.org/semanticdesktop/ndo#TorrentedFile)

Exact mappings: [legacy_ndo:TorrentedFile](http://www.semanticdesktop.org/ontologies/2010/04/30/ndo#TorrentedFile)


#### Local class diagram

![class_torrentedfile_local](images/class_torrentedfile_local.svg#only-light)![class_torrentedfile_local_dark](images/class_torrentedfile_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [P2PFile](#p2pfile) - A file available via a peer-to-peer network ([ndo:P2PFile](https://w3id.org/semanticdesktop/ndo#P2PFile))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




## Slots


### Semantic Desktop base

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="slot-id"></a>**id**<br/>Identifier of a resource.<br/>URI: [base:id](https://w3id.org/semanticdesktop/base#id) | <sub>1..1</sub><br/>uriorcurie | [DownloadEvent](#downloadevent), [P2PFile](#p2pfile), [Resource](#resource), [Torrent](#torrent), [TorrentedFile](#torrentedfile) |

### NDO vocabulary

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="slot-copiedfrom"></a>**copiedFrom**<br/>Links a DataObject with its copy. This relation means that originally the Data Objects were copies but might have changed subsequentially.<br/>URI: [ndo:copiedFrom](https://w3id.org/semanticdesktop/ndo#copiedFrom)<br/>Exact mappings: [legacy_ndo:copiedFrom](http://www.semanticdesktop.org/ontologies/2010/04/30/ndo#copiedFrom) | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="slot-referrer"></a>**referrer**<br/>Points to the Information Element that contained the link to the download source which was used in the download event.<br/>URI: [ndo:referrer](https://w3id.org/semanticdesktop/ndo#referrer)<br/>Exact mappings: [legacy_ndo:referrer](http://www.semanticdesktop.org/ontologies/2010/04/30/ndo#referrer) | <sub>0..\*</sub><br/>[Resource](#resource) | [DownloadEvent](#downloadevent) |

