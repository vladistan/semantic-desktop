
# NDO


**metamodel version:** 1.12.0

**version:** 0.1.0


The NDO vocabulary, adapted from its upstream source.


## Class Diagram

![class_diagram](images/class_diagram.svg)

## ERD Diagram

![erd_diagram](images/erd_diagram.svg)

## Classes


### DownloadEvent

A single event (from the point of view of the user) of downloading of a file or a set of files. Use nuao:involves to indicate the files involved. The event is assigned to downloaded copies of files. Can be assigned to multiple files.

![class_downloadevent_erd](images/class_downloadevent_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[referrer](#referrer)** | <sub>0..\*</sub> | [Resource](#resource) | Points to the Information Element that contained the link to the download source which was used in the download event. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.




### P2PFile

A file available via a peer-to-peer network


#### Local class diagram

![class_p2pfile_local](images/class_p2pfile_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Children

 * [TorrentedFile](#torrentedfile) - A file available via a BitTorrent peer-to-peer network




### Resource

Anything that has an identifier; the root of every module.

![class_resource_erd](images/class_resource_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Children

 * [DownloadEvent](#downloadevent) - A single event (from the point of view of the user) of downloading of a file or a set of files. Use nuao:involves to indicate the files involved. The event is assigned to downloaded copies of files. Can be assigned to multiple files.
 * [P2PFile](#p2pfile) - A file available via a peer-to-peer network
 * [Torrent](#torrent) - A .torrent file which contains references(ndo:TorrentedFile) to files available via BitTorrent. The references are pointed to via nie:hasLogicalPart

#### Referenced by:

 *  **[DownloadEvent](#downloadevent)** : referrer  <sub>0..\*</sub> 




### Torrent

A .torrent file which contains references(ndo:TorrentedFile) to files available via BitTorrent. The references are pointed to via nie:hasLogicalPart


#### Local class diagram

![class_torrent_local](images/class_torrent_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.




### TorrentedFile

A file available via a BitTorrent peer-to-peer network


#### Local class diagram

![class_torrentedfile_local](images/class_torrentedfile_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [P2PFile](#p2pfile) - A file available via a peer-to-peer network




## Slots

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="id"></a>**id**<br/>Identifier of a resource. | <sub>1..1</sub><br/>uriorcurie | [DownloadEvent](#downloadevent), [P2PFile](#p2pfile), [Resource](#resource), [Torrent](#torrent), [TorrentedFile](#torrentedfile) |
| <a id="copiedfrom"></a>**copiedFrom**<br/>Links a DataObject with its copy. This relation means that originally the Data Objects were copies but might have changed subsequentially. | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="referrer"></a>**referrer**<br/>Points to the Information Element that contained the link to the download source which was used in the download event. | <sub>0..\*</sub><br/>[Resource](#resource) | [DownloadEvent](#downloadevent) |

