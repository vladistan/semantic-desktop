
# NFO


**metamodel version:** 1.12.0

**version:** 0.1.0


The NFO vocabulary, adapted from its upstream source.


## Class Diagram

![class_diagram](images/class_diagram.svg)

## ERD Diagram

![erd_diagram](images/erd_diagram.svg)

## Classes


### Application

An application

![class_application_erd](images/class_application_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[conflicts](#conflicts)** | <sub>0..\*</sub> | [Software](#software) | States that a piece of software is in conflict with another piece of software. |
| **[supercedes](#supercedes)** | <sub>0..\*</sub> | [Software](#software) | States that a piece of software supercedes another piece of software. |

#### Parents

 * [Software](#software) - A piece of software. Examples may include applications and the operating system. This interpretation most commonly applies to SoftwareItems.




### Archive

A compressed file. May contain other files or folder inside.


#### Local class diagram

![class_archive_local](images/class_archive_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[uncompressedSize](#uncompressedsize)** | <sub>0..1</sub> | integer | Uncompressed size of the content of a compressed file. |

#### Parents

 * [DataContainer](#datacontainer) - A superclass for all entities, whose primary purpose is to serve as containers for other data object. They usually don't have any "meaning" by themselves. Examples include folders, archives and optical disc images.




### ArchiveItem

A file entity inside an archive.

![class_archiveitem_erd](images/class_archiveitem_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[encoding](#encoding)** | <sub>0..1</sub> | string | The encoding used for the Embedded File. Examples might include BASE64 or UUEncode |
| **[fileCreated](#filecreated)** | <sub>0..1</sub> | datetime | File creation date |
| **[fileLastAccessed](#filelastaccessed)** | <sub>0..1</sub> | datetime | Time when the file was last accessed. |
| **[fileLastModified](#filelastmodified)** | <sub>0..\*</sub> | datetime | last modification date |
| **[fileName](#filename)** | <sub>0..1</sub> | string | Name of the file, together with the extension |
| **[fileOwner](#fileowner)** | <sub>0..1</sub> | [Resource](#resource) | The owner of the file as defined by the file system access rights feature. |
| **[fileSize](#filesize)** | <sub>0..1</sub> | integer | The size of the file in bytes. For compressed files it means the size of the packed file, not of the contents. For folders it means the aggregated size of all contained files and folders |
| **[fileUrl](#fileurl)** | <sub>0..\*</sub> | [Resource](#resource) | URL of the file. It points at the location of the file. In cases where creating a simple file:// or http:// URL for a file is difficult (e.g. for files inside compressed archives) the applications are encouraged to use conventions defined by Apache Commons VFS Project at http://jakarta.apache.org/ commons/ vfs/ filesystems.html. |
| **[hasHash](#hashash)** | <sub>0..\*</sub> | [FileHash](#filehash) | Links the file with it's hash value. |
| **[permissions](#permissions)** | <sub>0..1</sub> | string | A string containing the permissions of a file. A feature common in many UNIX-like operating systems. |
| **[isPasswordProtected](#ispasswordprotected)** | <sub>0..1</sub> | boolean | States if a given resource is password-protected. |

#### Parents

 * [EmbeddedFileDataObject](#embeddedfiledataobject) - A file embedded in another data object. There are many ways in which a file may be embedded in another one. Use this class directly only in cases if none of the subclasses gives a better description of your case.




### Attachment

A file attached to another data object. Many data formats allow for attachments: emails, vcards, ical events, id3 and exif...

![class_attachment_erd](images/class_attachment_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[encoding](#encoding)** | <sub>0..1</sub> | string | The encoding used for the Embedded File. Examples might include BASE64 or UUEncode |
| **[fileCreated](#filecreated)** | <sub>0..1</sub> | datetime | File creation date |
| **[fileLastAccessed](#filelastaccessed)** | <sub>0..1</sub> | datetime | Time when the file was last accessed. |
| **[fileLastModified](#filelastmodified)** | <sub>0..\*</sub> | datetime | last modification date |
| **[fileName](#filename)** | <sub>0..1</sub> | string | Name of the file, together with the extension |
| **[fileOwner](#fileowner)** | <sub>0..1</sub> | [Resource](#resource) | The owner of the file as defined by the file system access rights feature. |
| **[fileSize](#filesize)** | <sub>0..1</sub> | integer | The size of the file in bytes. For compressed files it means the size of the packed file, not of the contents. For folders it means the aggregated size of all contained files and folders |
| **[fileUrl](#fileurl)** | <sub>0..\*</sub> | [Resource](#resource) | URL of the file. It points at the location of the file. In cases where creating a simple file:// or http:// URL for a file is difficult (e.g. for files inside compressed archives) the applications are encouraged to use conventions defined by Apache Commons VFS Project at http://jakarta.apache.org/ commons/ vfs/ filesystems.html. |
| **[hasHash](#hashash)** | <sub>0..\*</sub> | [FileHash](#filehash) | Links the file with it's hash value. |
| **[permissions](#permissions)** | <sub>0..1</sub> | string | A string containing the permissions of a file. A feature common in many UNIX-like operating systems. |

#### Parents

 * [EmbeddedFileDataObject](#embeddedfiledataobject) - A file embedded in another data object. There are many ways in which a file may be embedded in another one. Use this class directly only in cases if none of the subclasses gives a better description of your case.




### Audio

A file containing audio content

![class_audio_erd](images/class_audio_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[averageBitrate](#averagebitrate)** | <sub>0..\*</sub> | float | The average overall bitrate of a media container. (i.e. the size of the piece of media in bits, divided by it's duration expressed in seconds). |
| **[bitDepth](#bitdepth)** | <sub>0..1</sub> | string | A common superproperty for all properties signifying the amount of bits for an atomic unit of data. Examples of subproperties may include bitsPerSample and bitsPerPixel |
| **[bitrateType](#bitratetype)** | <sub>0..1</sub> | string | The type of the bitrate. Examples may include CBR and VBR. |
| **[codec](#codec)** | <sub>0..\*</sub> | string | The name of the codec necessary to decode a piece of media. |
| **[compressionType](#compressiontype)** | <sub>0..1</sub> | [CompressionType](#compressiontype) | The type of the compression. Values include, 'lossy' and 'lossless'. |
| **[count](#count)** | <sub>0..\*</sub> | integer | A common superproperty for all properties signifying the amount of atomic media data units. Examples of subproperties may include sampleCount and frameCount. |
| **[duration](#duration)** | <sub>0..1</sub> | xsdDuration | Duration of a media piece. |
| **[hasMediaStream](#hasmediastream)** | <sub>0..\*</sub> | [Resource](#resource) | Connects a media container with a single media stream contained within. |
| **[rate](#rate)** | <sub>0..\*</sub> | float | A common superproperty for all properties specifying the media rate. Examples of subproperties may include frameRate for video and sampleRate for audio. This property is expressed in units per second. |
| **[bitsPerSample](#bitspersample)** | <sub>0..1</sub> | integer | Amount of bits in each audio sample. |
| **[channels](#channels)** | <sub>0..1</sub> | integer | Number of channels. This property is to be used directly if no detailed information is necessary. Otherwise use more detailed subproperties. |
| **[sampleCount](#samplecount)** | <sub>0..\*</sub> | integer | The amount of samples in an audio clip. |
| **[sampleRate](#samplerate)** | <sub>0..\*</sub> | float | The amount of audio samples per second. |

#### Parents

 * [Media](#media) - A piece of media content. This class may be used to express complex media containers with many streams of various media content (both aural and visual).




### Bookmark

A bookmark of a webbrowser. Use nie:title for the name/label, nie:contentCreated to represent the date when the user added the bookmark, and nie:contentLastModified for modifications. nfo:bookmarks to store the link.

![class_bookmark_erd](images/class_bookmark_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[bookmarks](#bookmarks)** | <sub>1..1</sub> | [Resource](#resource) | The address of the linked object. Usually a web URI. |
| **[characterPosition](#characterposition)** | <sub>0..1</sub> | integer | Character position of the bookmark. |
| **[pageNumber](#pagenumber)** | <sub>0..1</sub> | integer | Page linked by the bookmark. |
| **[streamPosition](#streamposition)** | <sub>0..1</sub> | integer | Stream position of the bookmark, suitable for e.g. audio books. Expressed in milliseconds |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[BookmarkFolder](#bookmarkfolder)** : containsBookmark  <sub>0..\*</sub> 




### BookmarkFolder

A folder with bookmarks of a webbrowser. Use nfo:containsBookmark to relate Bookmarks. Folders can contain subfolders, use containsBookmarkFolder to relate them.

![class_bookmarkfolder_erd](images/class_bookmarkfolder_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[containsBookmark](#containsbookmark)** | <sub>0..\*</sub> | [Bookmark](#bookmark) | The folder contains a bookmark. |
| **[containsBookmarkFolder](#containsbookmarkfolder)** | <sub>0..\*</sub> | [BookmarkFolder](#bookmarkfolder) | The folder contains a bookmark folder. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[BookmarkFolder](#bookmarkfolder)** : containsBookmarkFolder  <sub>0..\*</sub> 




### CompressionType

Type of compression. Instances of this class represent the limited set of values allowed for the nfo:compressionType property.

![class_compressiontype_erd](images/class_compressiontype_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[Media](#media)** : compressionType  <sub>0..1</sub> 




### Cursor

A Cursor.

![class_cursor_erd](images/class_cursor_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[aspectRatio](#aspectratio)** | <sub>0..1</sub> | float | Visual content aspect ratio. (Width divided by Height) |
| **[averageBitrate](#averagebitrate)** | <sub>0..\*</sub> | float | The average overall bitrate of a media container. (i.e. the size of the piece of media in bits, divided by it's duration expressed in seconds). |
| **[bitDepth](#bitdepth)** | <sub>0..1</sub> | string | A common superproperty for all properties signifying the amount of bits for an atomic unit of data. Examples of subproperties may include bitsPerSample and bitsPerPixel |
| **[bitrateType](#bitratetype)** | <sub>0..1</sub> | string | The type of the bitrate. Examples may include CBR and VBR. |
| **[codec](#codec)** | <sub>0..\*</sub> | string | The name of the codec necessary to decode a piece of media. |
| **[colorCount](#colorcount)** | <sub>0..1</sub> | integer | The number of colors used/available in a raster image. |
| **[colorDepth](#colordepth)** | <sub>0..1</sub> | integer | Amount of bits used to express the color of each pixel. |
| **[compressionType](#compressiontype)** | <sub>0..1</sub> | [CompressionType](#compressiontype) | The type of the compression. Values include, 'lossy' and 'lossless'. |
| **[count](#count)** | <sub>0..\*</sub> | integer | A common superproperty for all properties signifying the amount of atomic media data units. Examples of subproperties may include sampleCount and frameCount. |
| **[depicts](#depicts)** | <sub>0..\*</sub> | [Resource](#resource) | Relates an image to the information elements it depicts. |
| **[duration](#duration)** | <sub>0..1</sub> | xsdDuration | Duration of a media piece. |
| **[hasMediaStream](#hasmediastream)** | <sub>0..\*</sub> | [Resource](#resource) | Connects a media container with a single media stream contained within. |
| **[height](#height)** | <sub>0..1</sub> | integer | Visual content height in pixels. |
| **[horizontalResolution](#horizontalresolution)** | <sub>0..1</sub> | integer | Horizontal resolution of an image (if printed). Expressed in DPI. |
| **[interlaceMode](#interlacemode)** | <sub>0..1</sub> | boolean | True if the image is interlaced, false if not. |
| **[paletteSize](#palettesize)** | <sub>0..1</sub> | integer | The number of colors defined in palette of the raster image. |
| **[rate](#rate)** | <sub>0..\*</sub> | float | A common superproperty for all properties specifying the media rate. Examples of subproperties may include frameRate for video and sampleRate for audio. This property is expressed in units per second. |
| **[verticalResolution](#verticalresolution)** | <sub>0..1</sub> | integer | Vertical resolution of an Image (if printed). Expressed in DPI |
| **[width](#width)** | <sub>0..1</sub> | integer | Visual content width in pixels. |

#### Parents

 * [RasterImage](#rasterimage) - A raster image.




### DataContainer

A superclass for all entities, whose primary purpose is to serve as containers for other data object. They usually don't have any "meaning" by themselves. Examples include folders, archives and optical disc images.


#### Local class diagram

![class_datacontainer_local](images/class_datacontainer_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Children

 * [Archive](#archive) - A compressed file. May contain other files or folder inside. 
 * [Filesystem](#filesystem) - A filesystem. Examples of filesystems include hard disk partitions, removable media, but also images thereof stored in files such as ISO.
 * [Folder](#folder) - A folder/directory. Examples of folders include folders on a filesystem and message folders in a mailbox.
 * [Trash](#trash) - Represents a container for deleted files, a feature common in modern operating systems.

#### Referenced by:





### DeletedResource

A file entity that has been deleted from the original source. Usually such entities are stored within various kinds of 'Trash' or 'Recycle Bin' folders.

![class_deletedresource_erd](images/class_deletedresource_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[fileCreated](#filecreated)** | <sub>0..1</sub> | datetime | File creation date |
| **[fileLastAccessed](#filelastaccessed)** | <sub>0..1</sub> | datetime | Time when the file was last accessed. |
| **[fileLastModified](#filelastmodified)** | <sub>0..\*</sub> | datetime | last modification date |
| **[fileName](#filename)** | <sub>0..1</sub> | string | Name of the file, together with the extension |
| **[fileOwner](#fileowner)** | <sub>0..1</sub> | [Resource](#resource) | The owner of the file as defined by the file system access rights feature. |
| **[fileSize](#filesize)** | <sub>0..1</sub> | integer | The size of the file in bytes. For compressed files it means the size of the packed file, not of the contents. For folders it means the aggregated size of all contained files and folders |
| **[fileUrl](#fileurl)** | <sub>0..\*</sub> | [Resource](#resource) | URL of the file. It points at the location of the file. In cases where creating a simple file:// or http:// URL for a file is difficult (e.g. for files inside compressed archives) the applications are encouraged to use conventions defined by Apache Commons VFS Project at http://jakarta.apache.org/ commons/ vfs/ filesystems.html. |
| **[hasHash](#hashash)** | <sub>0..\*</sub> | [FileHash](#filehash) | Links the file with it's hash value. |
| **[permissions](#permissions)** | <sub>0..1</sub> | string | A string containing the permissions of a file. A feature common in many UNIX-like operating systems. |
| **[deletionDate](#deletiondate)** | <sub>0..1</sub> | datetime | The date and time of the deletion. |
| **[originalLocation](#originallocation)** | <sub>0..1</sub> | string | The original location of the deleted resource. |

#### Parents

 * [FileDataObject](#filedataobject) - A resource containing a finite sequence of bytes with arbitrary information, that is available to a computer program and is usually based on some kind of durable storage. A file is durable in the sense that it remains available for programs to use after the current program has finished.




### Document

A generic document. A common superclass for all documents on the desktop.


#### Local class diagram

![class_document_local](images/class_document_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Children

 * [MindMap](#mindmap) - A MindMap, created by a mind-mapping utility. Examples might include FreeMind or mind mapper.
 * [Presentation](#presentation) - A Presentation made by some presentation software (Corel Presentations, OpenOffice Impress, MS Powerpoint etc.)
 * [Spreadsheet](#spreadsheet) - A spreadsheet, created by a spreadsheet application. Examples might include Gnumeric, OpenOffice Calc or MS Excel.
 * [TextDocument](#textdocument) - A text document




### EmbeddedFileDataObject

A file embedded in another data object. There are many ways in which a file may be embedded in another one. Use this class directly only in cases if none of the subclasses gives a better description of your case.

![class_embeddedfiledataobject_erd](images/class_embeddedfiledataobject_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[fileCreated](#filecreated)** | <sub>0..1</sub> | datetime | File creation date |
| **[fileLastAccessed](#filelastaccessed)** | <sub>0..1</sub> | datetime | Time when the file was last accessed. |
| **[fileLastModified](#filelastmodified)** | <sub>0..\*</sub> | datetime | last modification date |
| **[fileName](#filename)** | <sub>0..1</sub> | string | Name of the file, together with the extension |
| **[fileOwner](#fileowner)** | <sub>0..1</sub> | [Resource](#resource) | The owner of the file as defined by the file system access rights feature. |
| **[fileSize](#filesize)** | <sub>0..1</sub> | integer | The size of the file in bytes. For compressed files it means the size of the packed file, not of the contents. For folders it means the aggregated size of all contained files and folders |
| **[fileUrl](#fileurl)** | <sub>0..\*</sub> | [Resource](#resource) | URL of the file. It points at the location of the file. In cases where creating a simple file:// or http:// URL for a file is difficult (e.g. for files inside compressed archives) the applications are encouraged to use conventions defined by Apache Commons VFS Project at http://jakarta.apache.org/ commons/ vfs/ filesystems.html. |
| **[hasHash](#hashash)** | <sub>0..\*</sub> | [FileHash](#filehash) | Links the file with it's hash value. |
| **[permissions](#permissions)** | <sub>0..1</sub> | string | A string containing the permissions of a file. A feature common in many UNIX-like operating systems. |
| **[encoding](#encoding)** | <sub>0..1</sub> | string | The encoding used for the Embedded File. Examples might include BASE64 or UUEncode |

#### Parents

 * [FileDataObject](#filedataobject) - A resource containing a finite sequence of bytes with arbitrary information, that is available to a computer program and is usually based on some kind of durable storage. A file is durable in the sense that it remains available for programs to use after the current program has finished.

#### Children

 * [ArchiveItem](#archiveitem) - A file entity inside an archive.
 * [Attachment](#attachment) - A file attached to another data object. Many data formats allow for attachments: emails, vcards, ical events, id3 and exif...




### EncryptionStatus

The status of the encryption of an InformationElement. nfo:encryptedStatus means that the InformationElement has been encrypted and couldn't be decrypted by the extraction software, thus no content is available. nfo:decryptedStatus means that decryption was successfull and the content is available.


#### Local class diagram

![class_encryptionstatus_local](images/class_encryptionstatus_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:





### Executable

An executable file.


#### Local class diagram

![class_executable_local](images/class_executable_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.




### FileDataObject

A resource containing a finite sequence of bytes with arbitrary information, that is available to a computer program and is usually based on some kind of durable storage. A file is durable in the sense that it remains available for programs to use after the current program has finished.

![class_filedataobject_erd](images/class_filedataobject_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[fileCreated](#filecreated)** | <sub>0..1</sub> | datetime | File creation date |
| **[fileLastAccessed](#filelastaccessed)** | <sub>0..1</sub> | datetime | Time when the file was last accessed. |
| **[fileLastModified](#filelastmodified)** | <sub>0..\*</sub> | datetime | last modification date |
| **[fileName](#filename)** | <sub>0..1</sub> | string | Name of the file, together with the extension |
| **[fileOwner](#fileowner)** | <sub>0..1</sub> | [Resource](#resource) | The owner of the file as defined by the file system access rights feature. |
| **[fileSize](#filesize)** | <sub>0..1</sub> | integer | The size of the file in bytes. For compressed files it means the size of the packed file, not of the contents. For folders it means the aggregated size of all contained files and folders |
| **[fileUrl](#fileurl)** | <sub>0..\*</sub> | [Resource](#resource) | URL of the file. It points at the location of the file. In cases where creating a simple file:// or http:// URL for a file is difficult (e.g. for files inside compressed archives) the applications are encouraged to use conventions defined by Apache Commons VFS Project at http://jakarta.apache.org/ commons/ vfs/ filesystems.html. |
| **[hasHash](#hashash)** | <sub>0..\*</sub> | [FileHash](#filehash) | Links the file with it's hash value. |
| **[permissions](#permissions)** | <sub>0..1</sub> | string | A string containing the permissions of a file. A feature common in many UNIX-like operating systems. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Children

 * [DeletedResource](#deletedresource) - A file entity that has been deleted from the original source. Usually such entities are stored within various kinds of 'Trash' or 'Recycle Bin' folders.
 * [EmbeddedFileDataObject](#embeddedfiledataobject) - A file embedded in another data object. There are many ways in which a file may be embedded in another one. Use this class directly only in cases if none of the subclasses gives a better description of your case.
 * [LocalFileDataObject](#localfiledataobject) - A local file data object which is stored on a local file system. Its nie:url always uses the file:/ protocol. The main use of this class is to distinguish local and non-local files.
 * [RemoteDataObject](#remotedataobject) - A file data object stored at a remote location. Don't confuse this class with a RemotePortAddress. This one applies to a particular resource, RemotePortAddress applies to an address, that can have various interpretations.




### FileHash

A fingerprint of the file, generated by some hashing function.

![class_filehash_erd](images/class_filehash_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[hashAlgorithm](#hashalgorithm)** | <sub>0..1</sub> | string | Name of the algorithm used to compute the hash value. Examples might include CRC32, MD5, SHA, TTH etc. |
| **[hashValue](#hashvalue)** | <sub>1..1</sub> | string | The actual value of the hash. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[FileDataObject](#filedataobject)** : hasHash  <sub>0..\*</sub> 




### Filesystem

A filesystem. Examples of filesystems include hard disk partitions, removable media, but also images thereof stored in files such as ISO.


#### Local class diagram

![class_filesystem_local](images/class_filesystem_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[filesystemType](#filesystemtype)** | <sub>0..1</sub> | string | Type of filesystem such as ext3 and ntfs. |
| **[freeSpace](#freespace)** | <sub>0..1</sub> | integer | Unoccupied storage space of the filesystem. |
| **[occupiedSpace](#occupiedspace)** | <sub>0..1</sub> | integer | Occupied storage space of the filesystem. |
| **[totalSpace](#totalspace)** | <sub>0..1</sub> | integer | Total storage space of the filesystem, which can be different from nie:contentSize because the latter includes filesystem format overhead. |
| **[uuid](#uuid)** | <sub>0..\*</sub> | string | Universally unique identifier of the filesystem. In the future, this property may have its parent changed to a more generic class. |

#### Parents

 * [DataContainer](#datacontainer) - A superclass for all entities, whose primary purpose is to serve as containers for other data object. They usually don't have any "meaning" by themselves. Examples include folders, archives and optical disc images.

#### Children

 * [FilesystemImage](#filesystemimage) - An image of a filesystem. Instances of this class may include CD images, DVD images or hard disk partition images created by various pieces of software (e.g. Norton Ghost). Deprecated in favor of nfo:Filesystem.




### ~~FilesystemImage~~ _(deprecated)_ { #filesystemimage }

An image of a filesystem. Instances of this class may include CD images, DVD images or hard disk partition images created by various pieces of software (e.g. Norton Ghost). Deprecated in favor of nfo:Filesystem.


#### Local class diagram

![class_filesystemimage_local](images/class_filesystemimage_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[filesystemType](#filesystemtype)** | <sub>0..1</sub> | string | Type of filesystem such as ext3 and ntfs. |
| **[freeSpace](#freespace)** | <sub>0..1</sub> | integer | Unoccupied storage space of the filesystem. |
| **[occupiedSpace](#occupiedspace)** | <sub>0..1</sub> | integer | Occupied storage space of the filesystem. |
| **[totalSpace](#totalspace)** | <sub>0..1</sub> | integer | Total storage space of the filesystem, which can be different from nie:contentSize because the latter includes filesystem format overhead. |
| **[uuid](#uuid)** | <sub>0..\*</sub> | string | Universally unique identifier of the filesystem. In the future, this property may have its parent changed to a more generic class. |

#### Parents

 * [Filesystem](#filesystem) - A filesystem. Examples of filesystems include hard disk partitions, removable media, but also images thereof stored in files such as ISO.




### Folder

A folder/directory. Examples of folders include folders on a filesystem and message folders in a mailbox.


#### Local class diagram

![class_folder_local](images/class_folder_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [DataContainer](#datacontainer) - A superclass for all entities, whose primary purpose is to serve as containers for other data object. They usually don't have any "meaning" by themselves. Examples include folders, archives and optical disc images.




### Font

A font.

![class_font_erd](images/class_font_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[fontFamily](#fontfamily)** | <sub>0..1</sub> | string | The name of the font family. |
| **[foundry](#foundry)** | <sub>0..1</sub> | [Resource](#resource) | The foundry, the organization that created the font. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.




### HardDiskPartition

A partition on a hard disk


#### Local class diagram

![class_harddiskpartition_local](images/class_harddiskpartition_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.




### HtmlDocument

A HTML document, may contain links to other files.


#### Local class diagram

![class_htmldocument_local](images/class_htmldocument_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[characterCount](#charactercount)** | <sub>0..1</sub> | integer | The amount of characters in the document. |
| **[lineCount](#linecount)** | <sub>0..1</sub> | integer | The amount of lines in a text document |
| **[wordCount](#wordcount)** | <sub>0..1</sub> | integer | The amount of words in a text document. |

#### Parents

 * [PlainTextDocument](#plaintextdocument) - A file containing plain text (ASCII, Unicode or other encodings). Examples may include TXT, HTML, XML, program source code etc.




### Icon

An Icon (regardless of whether it's a raster or a vector icon. A resource representing an icon could have two types (Icon and Raster, or Icon and Vector) if required.

![class_icon_erd](images/class_icon_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[aspectRatio](#aspectratio)** | <sub>0..1</sub> | float | Visual content aspect ratio. (Width divided by Height) |
| **[averageBitrate](#averagebitrate)** | <sub>0..\*</sub> | float | The average overall bitrate of a media container. (i.e. the size of the piece of media in bits, divided by it's duration expressed in seconds). |
| **[bitDepth](#bitdepth)** | <sub>0..1</sub> | string | A common superproperty for all properties signifying the amount of bits for an atomic unit of data. Examples of subproperties may include bitsPerSample and bitsPerPixel |
| **[bitrateType](#bitratetype)** | <sub>0..1</sub> | string | The type of the bitrate. Examples may include CBR and VBR. |
| **[codec](#codec)** | <sub>0..\*</sub> | string | The name of the codec necessary to decode a piece of media. |
| **[colorDepth](#colordepth)** | <sub>0..1</sub> | integer | Amount of bits used to express the color of each pixel. |
| **[compressionType](#compressiontype)** | <sub>0..1</sub> | [CompressionType](#compressiontype) | The type of the compression. Values include, 'lossy' and 'lossless'. |
| **[count](#count)** | <sub>0..\*</sub> | integer | A common superproperty for all properties signifying the amount of atomic media data units. Examples of subproperties may include sampleCount and frameCount. |
| **[depicts](#depicts)** | <sub>0..\*</sub> | [Resource](#resource) | Relates an image to the information elements it depicts. |
| **[duration](#duration)** | <sub>0..1</sub> | xsdDuration | Duration of a media piece. |
| **[hasMediaStream](#hasmediastream)** | <sub>0..\*</sub> | [Resource](#resource) | Connects a media container with a single media stream contained within. |
| **[height](#height)** | <sub>0..1</sub> | integer | Visual content height in pixels. |
| **[horizontalResolution](#horizontalresolution)** | <sub>0..1</sub> | integer | Horizontal resolution of an image (if printed). Expressed in DPI. |
| **[interlaceMode](#interlacemode)** | <sub>0..1</sub> | boolean | True if the image is interlaced, false if not. |
| **[rate](#rate)** | <sub>0..\*</sub> | float | A common superproperty for all properties specifying the media rate. Examples of subproperties may include frameRate for video and sampleRate for audio. This property is expressed in units per second. |
| **[verticalResolution](#verticalresolution)** | <sub>0..1</sub> | integer | Vertical resolution of an Image (if printed). Expressed in DPI |
| **[width](#width)** | <sub>0..1</sub> | integer | Visual content width in pixels. |

#### Parents

 * [Image](#image) - A file containing an image.




### Image

A file containing an image.

![class_image_erd](images/class_image_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[aspectRatio](#aspectratio)** | <sub>0..1</sub> | float | Visual content aspect ratio. (Width divided by Height) |
| **[averageBitrate](#averagebitrate)** | <sub>0..\*</sub> | float | The average overall bitrate of a media container. (i.e. the size of the piece of media in bits, divided by it's duration expressed in seconds). |
| **[bitDepth](#bitdepth)** | <sub>0..1</sub> | string | A common superproperty for all properties signifying the amount of bits for an atomic unit of data. Examples of subproperties may include bitsPerSample and bitsPerPixel |
| **[bitrateType](#bitratetype)** | <sub>0..1</sub> | string | The type of the bitrate. Examples may include CBR and VBR. |
| **[codec](#codec)** | <sub>0..\*</sub> | string | The name of the codec necessary to decode a piece of media. |
| **[colorDepth](#colordepth)** | <sub>0..1</sub> | integer | Amount of bits used to express the color of each pixel. |
| **[compressionType](#compressiontype)** | <sub>0..1</sub> | [CompressionType](#compressiontype) | The type of the compression. Values include, 'lossy' and 'lossless'. |
| **[count](#count)** | <sub>0..\*</sub> | integer | A common superproperty for all properties signifying the amount of atomic media data units. Examples of subproperties may include sampleCount and frameCount. |
| **[duration](#duration)** | <sub>0..1</sub> | xsdDuration | Duration of a media piece. |
| **[hasMediaStream](#hasmediastream)** | <sub>0..\*</sub> | [Resource](#resource) | Connects a media container with a single media stream contained within. |
| **[height](#height)** | <sub>0..1</sub> | integer | Visual content height in pixels. |
| **[interlaceMode](#interlacemode)** | <sub>0..1</sub> | boolean | True if the image is interlaced, false if not. |
| **[rate](#rate)** | <sub>0..\*</sub> | float | A common superproperty for all properties specifying the media rate. Examples of subproperties may include frameRate for video and sampleRate for audio. This property is expressed in units per second. |
| **[width](#width)** | <sub>0..1</sub> | integer | Visual content width in pixels. |
| **[depicts](#depicts)** | <sub>0..\*</sub> | [Resource](#resource) | Relates an image to the information elements it depicts. |
| **[horizontalResolution](#horizontalresolution)** | <sub>0..1</sub> | integer | Horizontal resolution of an image (if printed). Expressed in DPI. |
| **[verticalResolution](#verticalresolution)** | <sub>0..1</sub> | integer | Vertical resolution of an Image (if printed). Expressed in DPI |

#### Parents

 * [Visual](#visual) - File containing visual content.

#### Children

 * [Icon](#icon) - An Icon (regardless of whether it's a raster or a vector icon. A resource representing an icon could have two types (Icon and Raster, or Icon and Vector) if required.
 * [RasterImage](#rasterimage) - A raster image.
 * [VectorImage](#vectorimage) - The source gives no description.

#### Referenced by:





### LocalFileDataObject

A local file data object which is stored on a local file system. Its nie:url always uses the file:/ protocol. The main use of this class is to distinguish local and non-local files.

![class_localfiledataobject_erd](images/class_localfiledataobject_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[fileCreated](#filecreated)** | <sub>0..1</sub> | datetime | File creation date |
| **[fileLastAccessed](#filelastaccessed)** | <sub>0..1</sub> | datetime | Time when the file was last accessed. |
| **[fileLastModified](#filelastmodified)** | <sub>0..\*</sub> | datetime | last modification date |
| **[fileName](#filename)** | <sub>0..1</sub> | string | Name of the file, together with the extension |
| **[fileOwner](#fileowner)** | <sub>0..1</sub> | [Resource](#resource) | The owner of the file as defined by the file system access rights feature. |
| **[fileSize](#filesize)** | <sub>0..1</sub> | integer | The size of the file in bytes. For compressed files it means the size of the packed file, not of the contents. For folders it means the aggregated size of all contained files and folders |
| **[fileUrl](#fileurl)** | <sub>0..\*</sub> | [Resource](#resource) | URL of the file. It points at the location of the file. In cases where creating a simple file:// or http:// URL for a file is difficult (e.g. for files inside compressed archives) the applications are encouraged to use conventions defined by Apache Commons VFS Project at http://jakarta.apache.org/ commons/ vfs/ filesystems.html. |
| **[hasHash](#hashash)** | <sub>0..\*</sub> | [FileHash](#filehash) | Links the file with it's hash value. |
| **[permissions](#permissions)** | <sub>0..1</sub> | string | A string containing the permissions of a file. A feature common in many UNIX-like operating systems. |

#### Parents

 * [FileDataObject](#filedataobject) - A resource containing a finite sequence of bytes with arbitrary information, that is available to a computer program and is usually based on some kind of durable storage. A file is durable in the sense that it remains available for programs to use after the current program has finished.




### Media

A piece of media content. This class may be used to express complex media containers with many streams of various media content (both aural and visual).

![class_media_erd](images/class_media_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[averageBitrate](#averagebitrate)** | <sub>0..\*</sub> | float | The average overall bitrate of a media container. (i.e. the size of the piece of media in bits, divided by it's duration expressed in seconds). |
| **[bitDepth](#bitdepth)** | <sub>0..1</sub> | string | A common superproperty for all properties signifying the amount of bits for an atomic unit of data. Examples of subproperties may include bitsPerSample and bitsPerPixel |
| **[bitrateType](#bitratetype)** | <sub>0..1</sub> | string | The type of the bitrate. Examples may include CBR and VBR. |
| **[codec](#codec)** | <sub>0..\*</sub> | string | The name of the codec necessary to decode a piece of media. |
| **[compressionType](#compressiontype)** | <sub>0..1</sub> | [CompressionType](#compressiontype) | The type of the compression. Values include, 'lossy' and 'lossless'. |
| **[count](#count)** | <sub>0..\*</sub> | integer | A common superproperty for all properties signifying the amount of atomic media data units. Examples of subproperties may include sampleCount and frameCount. |
| **[duration](#duration)** | <sub>0..1</sub> | xsdDuration | Duration of a media piece. |
| **[hasMediaStream](#hasmediastream)** | <sub>0..\*</sub> | [Resource](#resource) | Connects a media container with a single media stream contained within. |
| **[rate](#rate)** | <sub>0..\*</sub> | float | A common superproperty for all properties specifying the media rate. Examples of subproperties may include frameRate for video and sampleRate for audio. This property is expressed in units per second. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Children

 * [Audio](#audio) - A file containing audio content
 * [Visual](#visual) - File containing visual content.




### MediaFileListEntry

A single node in the list of media files contained within an MediaList instance. This class is intended to provide a type all those links have. In valid NRL untyped resources cannot be linked. There are no properties defined for this class but the application may expect rdf:first and rdf:last links. The former points to the DataObject instance, interpreted as Media the latter points at another MediaFileListEntr. At the end of the list there is a link to rdf:nil.

![class_mediafilelistentry_erd](images/class_mediafilelistentry_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[MediaList](#medialist)** : hasMediaFileListEntry  <sub>0..\*</sub> 




### MediaList

A file containing a list of media files.e.g. a playlist

![class_medialist_erd](images/class_medialist_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[hasMediaFileListEntry](#hasmediafilelistentry)** | <sub>0..\*</sub> | [MediaFileListEntry](#mediafilelistentry) | This property is intended to point to an RDF list of MediaFiles. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.




### MediaStream

A stream of multimedia content, usually contained within a media container such as a movie (containing both audio and video) or a DVD (possibly containing many streams of audio and video). Most common interpretations for such a DataObject include Audio and Video.


#### Local class diagram

![class_mediastream_local](images/class_mediastream_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.




### MindMap

A MindMap, created by a mind-mapping utility. Examples might include FreeMind or mind mapper.


#### Local class diagram

![class_mindmap_local](images/class_mindmap_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Document](#document) - A generic document. A common superclass for all documents on the desktop.




### OperatingSystem

An OperatingSystem

![class_operatingsystem_erd](images/class_operatingsystem_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[conflicts](#conflicts)** | <sub>0..\*</sub> | [Software](#software) | States that a piece of software is in conflict with another piece of software. |
| **[supercedes](#supercedes)** | <sub>0..\*</sub> | [Software](#software) | States that a piece of software supercedes another piece of software. |

#### Parents

 * [Software](#software) - A piece of software. Examples may include applications and the operating system. This interpretation most commonly applies to SoftwareItems.




### PaginatedTextDocument

A file containing a text document, that is unambiguously divided into pages. Examples might include PDF, DOC, PS, DVI etc.


#### Local class diagram

![class_paginatedtextdocument_local](images/class_paginatedtextdocument_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[characterCount](#charactercount)** | <sub>0..1</sub> | integer | The amount of characters in the document. |
| **[lineCount](#linecount)** | <sub>0..1</sub> | integer | The amount of lines in a text document |
| **[wordCount](#wordcount)** | <sub>0..1</sub> | integer | The amount of words in a text document. |
| **[pageCount](#pagecount)** | <sub>0..1</sub> | integer | Number of pages. |

#### Parents

 * [TextDocument](#textdocument) - A text document




### PlainTextDocument

A file containing plain text (ASCII, Unicode or other encodings). Examples may include TXT, HTML, XML, program source code etc.


#### Local class diagram

![class_plaintextdocument_local](images/class_plaintextdocument_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[characterCount](#charactercount)** | <sub>0..1</sub> | integer | The amount of characters in the document. |
| **[lineCount](#linecount)** | <sub>0..1</sub> | integer | The amount of lines in a text document |
| **[wordCount](#wordcount)** | <sub>0..1</sub> | integer | The amount of words in a text document. |

#### Parents

 * [TextDocument](#textdocument) - A text document

#### Children

 * [HtmlDocument](#htmldocument) - A HTML document, may contain links to other files.
 * [SourceCode](#sourcecode) - Code in a compilable or interpreted programming language.




### Presentation

A Presentation made by some presentation software (Corel Presentations, OpenOffice Impress, MS Powerpoint etc.)


#### Local class diagram

![class_presentation_local](images/class_presentation_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Document](#document) - A generic document. A common superclass for all documents on the desktop.




### RasterImage

A raster image.

![class_rasterimage_erd](images/class_rasterimage_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[aspectRatio](#aspectratio)** | <sub>0..1</sub> | float | Visual content aspect ratio. (Width divided by Height) |
| **[averageBitrate](#averagebitrate)** | <sub>0..\*</sub> | float | The average overall bitrate of a media container. (i.e. the size of the piece of media in bits, divided by it's duration expressed in seconds). |
| **[bitDepth](#bitdepth)** | <sub>0..1</sub> | string | A common superproperty for all properties signifying the amount of bits for an atomic unit of data. Examples of subproperties may include bitsPerSample and bitsPerPixel |
| **[bitrateType](#bitratetype)** | <sub>0..1</sub> | string | The type of the bitrate. Examples may include CBR and VBR. |
| **[codec](#codec)** | <sub>0..\*</sub> | string | The name of the codec necessary to decode a piece of media. |
| **[colorDepth](#colordepth)** | <sub>0..1</sub> | integer | Amount of bits used to express the color of each pixel. |
| **[compressionType](#compressiontype)** | <sub>0..1</sub> | [CompressionType](#compressiontype) | The type of the compression. Values include, 'lossy' and 'lossless'. |
| **[count](#count)** | <sub>0..\*</sub> | integer | A common superproperty for all properties signifying the amount of atomic media data units. Examples of subproperties may include sampleCount and frameCount. |
| **[depicts](#depicts)** | <sub>0..\*</sub> | [Resource](#resource) | Relates an image to the information elements it depicts. |
| **[duration](#duration)** | <sub>0..1</sub> | xsdDuration | Duration of a media piece. |
| **[hasMediaStream](#hasmediastream)** | <sub>0..\*</sub> | [Resource](#resource) | Connects a media container with a single media stream contained within. |
| **[height](#height)** | <sub>0..1</sub> | integer | Visual content height in pixels. |
| **[horizontalResolution](#horizontalresolution)** | <sub>0..1</sub> | integer | Horizontal resolution of an image (if printed). Expressed in DPI. |
| **[interlaceMode](#interlacemode)** | <sub>0..1</sub> | boolean | True if the image is interlaced, false if not. |
| **[rate](#rate)** | <sub>0..\*</sub> | float | A common superproperty for all properties specifying the media rate. Examples of subproperties may include frameRate for video and sampleRate for audio. This property is expressed in units per second. |
| **[verticalResolution](#verticalresolution)** | <sub>0..1</sub> | integer | Vertical resolution of an Image (if printed). Expressed in DPI |
| **[width](#width)** | <sub>0..1</sub> | integer | Visual content width in pixels. |
| **[colorCount](#colorcount)** | <sub>0..1</sub> | integer | The number of colors used/available in a raster image. |
| **[paletteSize](#palettesize)** | <sub>0..1</sub> | integer | The number of colors defined in palette of the raster image. |

#### Parents

 * [Image](#image) - A file containing an image.

#### Children

 * [Cursor](#cursor) - A Cursor.




### RemoteDataObject

A file data object stored at a remote location. Don't confuse this class with a RemotePortAddress. This one applies to a particular resource, RemotePortAddress applies to an address, that can have various interpretations.

![class_remotedataobject_erd](images/class_remotedataobject_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[fileCreated](#filecreated)** | <sub>0..1</sub> | datetime | File creation date |
| **[fileLastAccessed](#filelastaccessed)** | <sub>0..1</sub> | datetime | Time when the file was last accessed. |
| **[fileLastModified](#filelastmodified)** | <sub>0..\*</sub> | datetime | last modification date |
| **[fileName](#filename)** | <sub>0..1</sub> | string | Name of the file, together with the extension |
| **[fileOwner](#fileowner)** | <sub>0..1</sub> | [Resource](#resource) | The owner of the file as defined by the file system access rights feature. |
| **[fileSize](#filesize)** | <sub>0..1</sub> | integer | The size of the file in bytes. For compressed files it means the size of the packed file, not of the contents. For folders it means the aggregated size of all contained files and folders |
| **[fileUrl](#fileurl)** | <sub>0..\*</sub> | [Resource](#resource) | URL of the file. It points at the location of the file. In cases where creating a simple file:// or http:// URL for a file is difficult (e.g. for files inside compressed archives) the applications are encouraged to use conventions defined by Apache Commons VFS Project at http://jakarta.apache.org/ commons/ vfs/ filesystems.html. |
| **[hasHash](#hashash)** | <sub>0..\*</sub> | [FileHash](#filehash) | Links the file with it's hash value. |
| **[permissions](#permissions)** | <sub>0..1</sub> | string | A string containing the permissions of a file. A feature common in many UNIX-like operating systems. |

#### Parents

 * [FileDataObject](#filedataobject) - A resource containing a finite sequence of bytes with arbitrary information, that is available to a computer program and is usually based on some kind of durable storage. A file is durable in the sense that it remains available for programs to use after the current program has finished.




### RemotePortAddress

An address specifying a remote host and port. Such an address can be interpreted in many ways (examples of such interpretations include mailboxes, websites, remote calendars or filesystems), depending on an interpretation, various kinds of data may be extracted from such an address.


#### Local class diagram

![class_remoteportaddress_local](images/class_remoteportaddress_local.svg)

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

 * [Bookmark](#bookmark) - A bookmark of a webbrowser. Use nie:title for the name/label, nie:contentCreated to represent the date when the user added the bookmark, and nie:contentLastModified for modifications. nfo:bookmarks to store the link.
 * [BookmarkFolder](#bookmarkfolder) - A folder with bookmarks of a webbrowser. Use nfo:containsBookmark to relate Bookmarks. Folders can contain subfolders, use containsBookmarkFolder to relate them.
 * [CompressionType](#compressiontype) - Type of compression. Instances of this class represent the limited set of values allowed for the nfo:compressionType property.
 * [DataContainer](#datacontainer) - A superclass for all entities, whose primary purpose is to serve as containers for other data object. They usually don't have any "meaning" by themselves. Examples include folders, archives and optical disc images.
 * [Document](#document) - A generic document. A common superclass for all documents on the desktop.
 * [EncryptionStatus](#encryptionstatus) - The status of the encryption of an InformationElement. nfo:encryptedStatus means that the InformationElement has been encrypted and couldn't be decrypted by the extraction software, thus no content is available. nfo:decryptedStatus means that decryption was successfull and the content is available.
 * [Executable](#executable) - An executable file.
 * [FileDataObject](#filedataobject) - A resource containing a finite sequence of bytes with arbitrary information, that is available to a computer program and is usually based on some kind of durable storage. A file is durable in the sense that it remains available for programs to use after the current program has finished.
 * [FileHash](#filehash) - A fingerprint of the file, generated by some hashing function.
 * [Font](#font) - A font.
 * [HardDiskPartition](#harddiskpartition) - A partition on a hard disk
 * [Media](#media) - A piece of media content. This class may be used to express complex media containers with many streams of various media content (both aural and visual).
 * [MediaFileListEntry](#mediafilelistentry) - A single node in the list of media files contained within an MediaList instance. This class is intended to provide a type all those links have. In valid NRL untyped resources cannot be linked. There are no properties defined for this class but the application may expect rdf:first and rdf:last links. The former points to the DataObject instance, interpreted as Media the latter points at another MediaFileListEntr. At the end of the list there is a link to rdf:nil.
 * [MediaList](#medialist) - A file containing a list of media files.e.g. a playlist
 * [MediaStream](#mediastream) - A stream of multimedia content, usually contained within a media container such as a movie (containing both audio and video) or a DVD (possibly containing many streams of audio and video). Most common interpretations for such a DataObject include Audio and Video.
 * [RemotePortAddress](#remoteportaddress) - An address specifying a remote host and port. Such an address can be interpreted in many ways (examples of such interpretations include mailboxes, websites, remote calendars or filesystems), depending on an interpretation, various kinds of data may be extracted from such an address.
 * [Software](#software) - A piece of software. Examples may include applications and the operating system. This interpretation most commonly applies to SoftwareItems.
 * [SoftwareItem](#softwareitem) - A DataObject representing a piece of software. Examples of interpretations of a SoftwareItem include an Application and an OperatingSystem.
 * [SoftwareService](#softwareservice) - A service published by a piece of software, either by an operating system or an application. Examples of such services may include calendar, addressbook and mailbox managed by a PIM application. This category is introduced to distinguish between data available directly from the applications (Via some Interprocess Communication Mechanisms) and data available from files on a disk. In either case both DataObjects would receive a similar interpretation (e.g. a Mailbox) and wouldn't differ on the content level.
 * [WebDataObject](#webdataobject) - An information resources of which representations (files, streams) can be retrieved through a web server. They may be generated at retrieval time. Typical examples are pages served by PHP or AJAX or mp3 streams.
 * [Website](#website) - A website, usually a container for remote resources, that may be interpreted as HTMLDocuments, images or other types of content.

#### Referenced by:

 *  **[Bookmark](#bookmark)** : bookmarks  <sub>1..1</sub> 
 *  **[Image](#image)** : depicts  <sub>0..\*</sub> 
 *  **[FileDataObject](#filedataobject)** : fileOwner  <sub>0..1</sub> 
 *  **[FileDataObject](#filedataobject)** : fileUrl  <sub>0..\*</sub> 
 *  **[Font](#font)** : foundry  <sub>0..1</sub> 
 *  **[Media](#media)** : hasMediaStream  <sub>0..\*</sub> 




### Software

A piece of software. Examples may include applications and the operating system. This interpretation most commonly applies to SoftwareItems.

![class_software_erd](images/class_software_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[conflicts](#conflicts)** | <sub>0..\*</sub> | [Software](#software) | States that a piece of software is in conflict with another piece of software. |
| **[supercedes](#supercedes)** | <sub>0..\*</sub> | [Software](#software) | States that a piece of software supercedes another piece of software. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Children

 * [Application](#application) - An application
 * [OperatingSystem](#operatingsystem) - An OperatingSystem

#### Referenced by:

 *  **[Software](#software)** : conflicts  <sub>0..\*</sub> 
 *  **[Software](#software)** : supercedes  <sub>0..\*</sub> 




### SoftwareItem

A DataObject representing a piece of software. Examples of interpretations of a SoftwareItem include an Application and an OperatingSystem.


#### Local class diagram

![class_softwareitem_local](images/class_softwareitem_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.




### SoftwareService

A service published by a piece of software, either by an operating system or an application. Examples of such services may include calendar, addressbook and mailbox managed by a PIM application. This category is introduced to distinguish between data available directly from the applications (Via some Interprocess Communication Mechanisms) and data available from files on a disk. In either case both DataObjects would receive a similar interpretation (e.g. a Mailbox) and wouldn't differ on the content level.


#### Local class diagram

![class_softwareservice_local](images/class_softwareservice_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.




### SourceCode

Code in a compilable or interpreted programming language.


#### Local class diagram

![class_sourcecode_local](images/class_sourcecode_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[characterCount](#charactercount)** | <sub>0..1</sub> | integer | The amount of characters in the document. |
| **[lineCount](#linecount)** | <sub>0..1</sub> | integer | The amount of lines in a text document |
| **[wordCount](#wordcount)** | <sub>0..1</sub> | integer | The amount of words in a text document. |
| **[commentCharacterCount](#commentcharactercount)** | <sub>0..1</sub> | integer | The amount of character in comments i.e. characters ignored by the compiler/interpreter. |
| **[definesClass](#definesclass)** | <sub>0..\*</sub> | string | Name of a class defined in the source code file. |
| **[definesFunction](#definesfunction)** | <sub>0..\*</sub> | string | A name of a function/method defined in the given source code file. |
| **[definesGlobalVariable](#definesglobalvariable)** | <sub>0..\*</sub> | string | Name of a global variable defined within the source code file. |
| **[programmingLanguage](#programminglanguage)** | <sub>0..\*</sub> | string | Indicates the name of the programming language this source code file is written in. Examples might include 'C', 'C++', 'Java' etc. |

#### Parents

 * [PlainTextDocument](#plaintextdocument) - A file containing plain text (ASCII, Unicode or other encodings). Examples may include TXT, HTML, XML, program source code etc.




### Spreadsheet

A spreadsheet, created by a spreadsheet application. Examples might include Gnumeric, OpenOffice Calc or MS Excel.


#### Local class diagram

![class_spreadsheet_local](images/class_spreadsheet_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Document](#document) - A generic document. A common superclass for all documents on the desktop.




### TextDocument

A text document


#### Local class diagram

![class_textdocument_local](images/class_textdocument_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[characterCount](#charactercount)** | <sub>0..1</sub> | integer | The amount of characters in the document. |
| **[lineCount](#linecount)** | <sub>0..1</sub> | integer | The amount of lines in a text document |
| **[wordCount](#wordcount)** | <sub>0..1</sub> | integer | The amount of words in a text document. |

#### Parents

 * [Document](#document) - A generic document. A common superclass for all documents on the desktop.

#### Children

 * [PaginatedTextDocument](#paginatedtextdocument) - A file containing a text document, that is unambiguously divided into pages. Examples might include PDF, DOC, PS, DVI etc.
 * [PlainTextDocument](#plaintextdocument) - A file containing plain text (ASCII, Unicode or other encodings). Examples may include TXT, HTML, XML, program source code etc.




### Trash

Represents a container for deleted files, a feature common in modern operating systems.


#### Local class diagram

![class_trash_local](images/class_trash_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [DataContainer](#datacontainer) - A superclass for all entities, whose primary purpose is to serve as containers for other data object. They usually don't have any "meaning" by themselves. Examples include folders, archives and optical disc images.




### VectorImage

The source gives no description.

![class_vectorimage_erd](images/class_vectorimage_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[aspectRatio](#aspectratio)** | <sub>0..1</sub> | float | Visual content aspect ratio. (Width divided by Height) |
| **[averageBitrate](#averagebitrate)** | <sub>0..\*</sub> | float | The average overall bitrate of a media container. (i.e. the size of the piece of media in bits, divided by it's duration expressed in seconds). |
| **[bitDepth](#bitdepth)** | <sub>0..1</sub> | string | A common superproperty for all properties signifying the amount of bits for an atomic unit of data. Examples of subproperties may include bitsPerSample and bitsPerPixel |
| **[bitrateType](#bitratetype)** | <sub>0..1</sub> | string | The type of the bitrate. Examples may include CBR and VBR. |
| **[codec](#codec)** | <sub>0..\*</sub> | string | The name of the codec necessary to decode a piece of media. |
| **[colorDepth](#colordepth)** | <sub>0..1</sub> | integer | Amount of bits used to express the color of each pixel. |
| **[compressionType](#compressiontype)** | <sub>0..1</sub> | [CompressionType](#compressiontype) | The type of the compression. Values include, 'lossy' and 'lossless'. |
| **[count](#count)** | <sub>0..\*</sub> | integer | A common superproperty for all properties signifying the amount of atomic media data units. Examples of subproperties may include sampleCount and frameCount. |
| **[depicts](#depicts)** | <sub>0..\*</sub> | [Resource](#resource) | Relates an image to the information elements it depicts. |
| **[duration](#duration)** | <sub>0..1</sub> | xsdDuration | Duration of a media piece. |
| **[hasMediaStream](#hasmediastream)** | <sub>0..\*</sub> | [Resource](#resource) | Connects a media container with a single media stream contained within. |
| **[height](#height)** | <sub>0..1</sub> | integer | Visual content height in pixels. |
| **[horizontalResolution](#horizontalresolution)** | <sub>0..1</sub> | integer | Horizontal resolution of an image (if printed). Expressed in DPI. |
| **[interlaceMode](#interlacemode)** | <sub>0..1</sub> | boolean | True if the image is interlaced, false if not. |
| **[rate](#rate)** | <sub>0..\*</sub> | float | A common superproperty for all properties specifying the media rate. Examples of subproperties may include frameRate for video and sampleRate for audio. This property is expressed in units per second. |
| **[verticalResolution](#verticalresolution)** | <sub>0..1</sub> | integer | Vertical resolution of an Image (if printed). Expressed in DPI |
| **[width](#width)** | <sub>0..1</sub> | integer | Visual content width in pixels. |

#### Parents

 * [Image](#image) - A file containing an image.




### Video

A video file.

![class_video_erd](images/class_video_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[aspectRatio](#aspectratio)** | <sub>0..1</sub> | float | Visual content aspect ratio. (Width divided by Height) |
| **[averageBitrate](#averagebitrate)** | <sub>0..\*</sub> | float | The average overall bitrate of a media container. (i.e. the size of the piece of media in bits, divided by it's duration expressed in seconds). |
| **[bitDepth](#bitdepth)** | <sub>0..1</sub> | string | A common superproperty for all properties signifying the amount of bits for an atomic unit of data. Examples of subproperties may include bitsPerSample and bitsPerPixel |
| **[bitrateType](#bitratetype)** | <sub>0..1</sub> | string | The type of the bitrate. Examples may include CBR and VBR. |
| **[codec](#codec)** | <sub>0..\*</sub> | string | The name of the codec necessary to decode a piece of media. |
| **[colorDepth](#colordepth)** | <sub>0..1</sub> | integer | Amount of bits used to express the color of each pixel. |
| **[compressionType](#compressiontype)** | <sub>0..1</sub> | [CompressionType](#compressiontype) | The type of the compression. Values include, 'lossy' and 'lossless'. |
| **[count](#count)** | <sub>0..\*</sub> | integer | A common superproperty for all properties signifying the amount of atomic media data units. Examples of subproperties may include sampleCount and frameCount. |
| **[duration](#duration)** | <sub>0..1</sub> | xsdDuration | Duration of a media piece. |
| **[hasMediaStream](#hasmediastream)** | <sub>0..\*</sub> | [Resource](#resource) | Connects a media container with a single media stream contained within. |
| **[height](#height)** | <sub>0..1</sub> | integer | Visual content height in pixels. |
| **[interlaceMode](#interlacemode)** | <sub>0..1</sub> | boolean | True if the image is interlaced, false if not. |
| **[rate](#rate)** | <sub>0..\*</sub> | float | A common superproperty for all properties specifying the media rate. Examples of subproperties may include frameRate for video and sampleRate for audio. This property is expressed in units per second. |
| **[width](#width)** | <sub>0..1</sub> | integer | Visual content width in pixels. |
| **[frameCount](#framecount)** | <sub>0..\*</sub> | integer | The amount of frames in a video sequence. |
| **[frameRate](#framerate)** | <sub>0..\*</sub> | float | Amount of video frames per second. |

#### Parents

 * [Visual](#visual) - File containing visual content.




### Visual

File containing visual content.

![class_visual_erd](images/class_visual_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[averageBitrate](#averagebitrate)** | <sub>0..\*</sub> | float | The average overall bitrate of a media container. (i.e. the size of the piece of media in bits, divided by it's duration expressed in seconds). |
| **[bitDepth](#bitdepth)** | <sub>0..1</sub> | string | A common superproperty for all properties signifying the amount of bits for an atomic unit of data. Examples of subproperties may include bitsPerSample and bitsPerPixel |
| **[bitrateType](#bitratetype)** | <sub>0..1</sub> | string | The type of the bitrate. Examples may include CBR and VBR. |
| **[codec](#codec)** | <sub>0..\*</sub> | string | The name of the codec necessary to decode a piece of media. |
| **[compressionType](#compressiontype)** | <sub>0..1</sub> | [CompressionType](#compressiontype) | The type of the compression. Values include, 'lossy' and 'lossless'. |
| **[count](#count)** | <sub>0..\*</sub> | integer | A common superproperty for all properties signifying the amount of atomic media data units. Examples of subproperties may include sampleCount and frameCount. |
| **[duration](#duration)** | <sub>0..1</sub> | xsdDuration | Duration of a media piece. |
| **[hasMediaStream](#hasmediastream)** | <sub>0..\*</sub> | [Resource](#resource) | Connects a media container with a single media stream contained within. |
| **[rate](#rate)** | <sub>0..\*</sub> | float | A common superproperty for all properties specifying the media rate. Examples of subproperties may include frameRate for video and sampleRate for audio. This property is expressed in units per second. |
| **[aspectRatio](#aspectratio)** | <sub>0..1</sub> | float | Visual content aspect ratio. (Width divided by Height) |
| **[colorDepth](#colordepth)** | <sub>0..1</sub> | integer | Amount of bits used to express the color of each pixel. |
| **[height](#height)** | <sub>0..1</sub> | integer | Visual content height in pixels. |
| **[interlaceMode](#interlacemode)** | <sub>0..1</sub> | boolean | True if the image is interlaced, false if not. |
| **[width](#width)** | <sub>0..1</sub> | integer | Visual content width in pixels. |

#### Parents

 * [Media](#media) - A piece of media content. This class may be used to express complex media containers with many streams of various media content (both aural and visual).

#### Children

 * [Image](#image) - A file containing an image.
 * [Video](#video) - A video file.




### WebDataObject

An information resources of which representations (files, streams) can be retrieved through a web server. They may be generated at retrieval time. Typical examples are pages served by PHP or AJAX or mp3 streams.


#### Local class diagram

![class_webdataobject_local](images/class_webdataobject_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.




### Website

A website, usually a container for remote resources, that may be interpreted as HTMLDocuments, images or other types of content.


#### Local class diagram

![class_website_local](images/class_website_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.




## Slots

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="id"></a>**id**<br/>Identifier of a resource. | <sub>1..1</sub><br/>uriorcurie | [Application](#application), [Archive](#archive), [ArchiveItem](#archiveitem), [Attachment](#attachment), [Audio](#audio), [Bookmark](#bookmark), [BookmarkFolder](#bookmarkfolder), [CompressionType](#compressiontype), [Cursor](#cursor), [DataContainer](#datacontainer), [DeletedResource](#deletedresource), [Document](#document), [EmbeddedFileDataObject](#embeddedfiledataobject), [EncryptionStatus](#encryptionstatus), [Executable](#executable), [FileDataObject](#filedataobject), [FileHash](#filehash), [Filesystem](#filesystem), [FilesystemImage](#filesystemimage), [Folder](#folder), [Font](#font), [HardDiskPartition](#harddiskpartition), [HtmlDocument](#htmldocument), [Icon](#icon), [Image](#image), [LocalFileDataObject](#localfiledataobject), [Media](#media), [MediaFileListEntry](#mediafilelistentry), [MediaList](#medialist), [MediaStream](#mediastream), [MindMap](#mindmap), [OperatingSystem](#operatingsystem), [PaginatedTextDocument](#paginatedtextdocument), [PlainTextDocument](#plaintextdocument), [Presentation](#presentation), [RasterImage](#rasterimage), [RemoteDataObject](#remotedataobject), [RemotePortAddress](#remoteportaddress), [Resource](#resource), [Software](#software), [SoftwareItem](#softwareitem), [SoftwareService](#softwareservice), [SourceCode](#sourcecode), [Spreadsheet](#spreadsheet), [TextDocument](#textdocument), [Trash](#trash), [VectorImage](#vectorimage), [Video](#video), [Visual](#visual), [WebDataObject](#webdataobject), [Website](#website) |
| <a id="aspectratio"></a>**aspectRatio**<br/>Visual content aspect ratio. (Width divided by Height) | <sub>0..1</sub><br/>float | [Cursor](#cursor), [Icon](#icon), [Image](#image), [RasterImage](#rasterimage), [VectorImage](#vectorimage), [Video](#video), [Visual](#visual) |
| <a id="averagebitrate"></a>**averageBitrate**<br/>The average overall bitrate of a media container. (i.e. the size of the piece of media in bits, divided by it's duration expressed in seconds). | <sub>0..1</sub><br/>float | [Audio](#audio), [Cursor](#cursor), [Icon](#icon), [Image](#image), [Media](#media), [RasterImage](#rasterimage), [VectorImage](#vectorimage), [Video](#video), [Visual](#visual) |
| <a id="belongstocontainer"></a>**belongsToContainer**<br/>Models the containment relations between Files and Folders (or CompressedFiles). | <sub>0..\*</sub><br/>[DataContainer](#datacontainer) |  |
| <a id="bitdepth"></a>**bitDepth**<br/>A common superproperty for all properties signifying the amount of bits for an atomic unit of data. Examples of subproperties may include bitsPerSample and bitsPerPixel | <sub>0..1</sub><br/>string | [Audio](#audio), [Cursor](#cursor), [Icon](#icon), [Image](#image), [Media](#media), [RasterImage](#rasterimage), [VectorImage](#vectorimage), [Video](#video), [Visual](#visual) |
| <a id="bitratetype"></a>**bitrateType**<br/>The type of the bitrate. Examples may include CBR and VBR. | <sub>0..1</sub><br/>string | [Audio](#audio), [Cursor](#cursor), [Icon](#icon), [Image](#image), [Media](#media), [RasterImage](#rasterimage), [VectorImage](#vectorimage), [Video](#video), [Visual](#visual) |
| <a id="bitspersample"></a>**bitsPerSample**<br/>Amount of bits in each audio sample. | <sub>0..1</sub><br/>integer | [Audio](#audio) |
| <a id="bookmarks"></a>**bookmarks**<br/>The address of the linked object. Usually a web URI. | <sub>1..1</sub><br/>[Resource](#resource) | [Bookmark](#bookmark) |
| <a id="channels"></a>**channels**<br/>Number of channels. This property is to be used directly if no detailed information is necessary. Otherwise use more detailed subproperties. | <sub>0..1</sub><br/>integer | [Audio](#audio) |
| <a id="charactercount"></a>**characterCount**<br/>The amount of characters in the document. | <sub>0..1</sub><br/>integer | [HtmlDocument](#htmldocument), [PaginatedTextDocument](#paginatedtextdocument), [PlainTextDocument](#plaintextdocument), [SourceCode](#sourcecode), [TextDocument](#textdocument) |
| <a id="characterposition"></a>**characterPosition**<br/>Character position of the bookmark. | <sub>0..1</sub><br/>integer | [Bookmark](#bookmark) |
| <a id="codec"></a>**codec**<br/>The name of the codec necessary to decode a piece of media. | <sub>0..\*</sub><br/>string | [Audio](#audio), [Cursor](#cursor), [Icon](#icon), [Image](#image), [Media](#media), [RasterImage](#rasterimage), [VectorImage](#vectorimage), [Video](#video), [Visual](#visual) |
| <a id="colorcount"></a>**colorCount**<br/>The number of colors used/available in a raster image. | <sub>0..1</sub><br/>integer | [Cursor](#cursor), [RasterImage](#rasterimage) |
| <a id="colordepth"></a>**colorDepth**<br/>Amount of bits used to express the color of each pixel. | <sub>0..1</sub><br/>integer | [Cursor](#cursor), [Icon](#icon), [Image](#image), [RasterImage](#rasterimage), [VectorImage](#vectorimage), [Video](#video), [Visual](#visual) |
| <a id="commentcharactercount"></a>**commentCharacterCount**<br/>The amount of character in comments i.e. characters ignored by the compiler/interpreter. | <sub>0..1</sub><br/>integer | [SourceCode](#sourcecode) |
| <a id="compressiontype"></a>**compressionType**<br/>The type of the compression. Values include, 'lossy' and 'lossless'. | <sub>0..1</sub><br/>[CompressionType](#compressiontype) | [Audio](#audio), [Cursor](#cursor), [Icon](#icon), [Image](#image), [Media](#media), [RasterImage](#rasterimage), [VectorImage](#vectorimage), [Video](#video), [Visual](#visual) |
| <a id="conflicts"></a>**conflicts**<br/>States that a piece of software is in conflict with another piece of software. | <sub>0..\*</sub><br/>[Software](#software) | [Application](#application), [OperatingSystem](#operatingsystem), [Software](#software) |
| <a id="containsbookmark"></a>**containsBookmark**<br/>The folder contains a bookmark. | <sub>0..\*</sub><br/>[Bookmark](#bookmark) | [BookmarkFolder](#bookmarkfolder) |
| <a id="containsbookmarkfolder"></a>**containsBookmarkFolder**<br/>The folder contains a bookmark folder. | <sub>0..\*</sub><br/>[BookmarkFolder](#bookmarkfolder) | [BookmarkFolder](#bookmarkfolder) |
| <a id="count"></a>**count**<br/>A common superproperty for all properties signifying the amount of atomic media data units. Examples of subproperties may include sampleCount and frameCount. | <sub>0..\*</sub><br/>integer | [Audio](#audio), [Cursor](#cursor), [Icon](#icon), [Image](#image), [Media](#media), [RasterImage](#rasterimage), [VectorImage](#vectorimage), [Video](#video), [Visual](#visual) |
| <a id="definesclass"></a>**definesClass**<br/>Name of a class defined in the source code file. | <sub>0..\*</sub><br/>string | [SourceCode](#sourcecode) |
| <a id="definesfunction"></a>**definesFunction**<br/>A name of a function/method defined in the given source code file. | <sub>0..\*</sub><br/>string | [SourceCode](#sourcecode) |
| <a id="definesglobalvariable"></a>**definesGlobalVariable**<br/>Name of a global variable defined within the source code file. | <sub>0..\*</sub><br/>string | [SourceCode](#sourcecode) |
| <a id="deletiondate"></a>**deletionDate**<br/>The date and time of the deletion. | <sub>0..1</sub><br/>datetime | [DeletedResource](#deletedresource) |
| <a id="depiction"></a>**depiction**<br/>Relates an information element to an image which depicts said element. | <sub>0..\*</sub><br/>[Image](#image) |  |
| <a id="depicts"></a>**depicts**<br/>Relates an image to the information elements it depicts. | <sub>0..\*</sub><br/>[Resource](#resource) | [Cursor](#cursor), [Icon](#icon), [Image](#image), [RasterImage](#rasterimage), [VectorImage](#vectorimage) |
| <a id="duration"></a>**duration**<br/>Duration of a media piece. | <sub>0..1</sub><br/>xsdDuration | [Audio](#audio), [Cursor](#cursor), [Icon](#icon), [Image](#image), [Media](#media), [RasterImage](#rasterimage), [VectorImage](#vectorimage), [Video](#video), [Visual](#visual) |
| <a id="encoding"></a>**encoding**<br/>The encoding used for the Embedded File. Examples might include BASE64 or UUEncode | <sub>0..1</sub><br/>string | [ArchiveItem](#archiveitem), [Attachment](#attachment), [EmbeddedFileDataObject](#embeddedfiledataobject) |
| <a id="encryptionstatus"></a>**encryptionStatus**<br/>The status of the encryption of the InformationElement. | <sub>0..1</sub><br/>[EncryptionStatus](#encryptionstatus) |  |
| <a id="filecreated"></a>**fileCreated**<br/>File creation date | <sub>0..1</sub><br/>datetime | [ArchiveItem](#archiveitem), [Attachment](#attachment), [DeletedResource](#deletedresource), [EmbeddedFileDataObject](#embeddedfiledataobject), [FileDataObject](#filedataobject), [LocalFileDataObject](#localfiledataobject), [RemoteDataObject](#remotedataobject) |
| <a id="filelastaccessed"></a>**fileLastAccessed**<br/>Time when the file was last accessed. | <sub>0..1</sub><br/>datetime | [ArchiveItem](#archiveitem), [Attachment](#attachment), [DeletedResource](#deletedresource), [EmbeddedFileDataObject](#embeddedfiledataobject), [FileDataObject](#filedataobject), [LocalFileDataObject](#localfiledataobject), [RemoteDataObject](#remotedataobject) |
| <a id="filelastmodified"></a>**fileLastModified**<br/>last modification date | <sub>0..\*</sub><br/>datetime | [ArchiveItem](#archiveitem), [Attachment](#attachment), [DeletedResource](#deletedresource), [EmbeddedFileDataObject](#embeddedfiledataobject), [FileDataObject](#filedataobject), [LocalFileDataObject](#localfiledataobject), [RemoteDataObject](#remotedataobject) |
| <a id="filename"></a>**fileName**<br/>Name of the file, together with the extension | <sub>0..1</sub><br/>string | [ArchiveItem](#archiveitem), [Attachment](#attachment), [DeletedResource](#deletedresource), [EmbeddedFileDataObject](#embeddedfiledataobject), [FileDataObject](#filedataobject), [LocalFileDataObject](#localfiledataobject), [RemoteDataObject](#remotedataobject) |
| <a id="fileowner"></a>**fileOwner**<br/>The owner of the file as defined by the file system access rights feature. | <sub>0..1</sub><br/>[Resource](#resource) | [ArchiveItem](#archiveitem), [Attachment](#attachment), [DeletedResource](#deletedresource), [EmbeddedFileDataObject](#embeddedfiledataobject), [FileDataObject](#filedataobject), [LocalFileDataObject](#localfiledataobject), [RemoteDataObject](#remotedataobject) |
| <a id="filesize"></a>**fileSize**<br/>The size of the file in bytes. For compressed files it means the size of the packed file, not of the contents. For folders it means the aggregated size of all contained files and folders | <sub>0..1</sub><br/>integer | [ArchiveItem](#archiveitem), [Attachment](#attachment), [DeletedResource](#deletedresource), [EmbeddedFileDataObject](#embeddedfiledataobject), [FileDataObject](#filedataobject), [LocalFileDataObject](#localfiledataobject), [RemoteDataObject](#remotedataobject) |
| <a id="fileurl"></a>**fileUrl**<br/>URL of the file. It points at the location of the file. In cases where creating a simple file:// or http:// URL for a file is difficult (e.g. for files inside compressed archives) the applications are encouraged to use conventions defined by Apache Commons VFS Project at http://jakarta.apache.org/ commons/ vfs/ filesystems.html. | <sub>0..\*</sub><br/>[Resource](#resource) | [ArchiveItem](#archiveitem), [Attachment](#attachment), [DeletedResource](#deletedresource), [EmbeddedFileDataObject](#embeddedfiledataobject), [FileDataObject](#filedataobject), [LocalFileDataObject](#localfiledataobject), [RemoteDataObject](#remotedataobject) |
| <a id="filesystemtype"></a>**filesystemType**<br/>Type of filesystem such as ext3 and ntfs. | <sub>0..1</sub><br/>string | [Filesystem](#filesystem), [FilesystemImage](#filesystemimage) |
| <a id="fontfamily"></a>**fontFamily**<br/>The name of the font family. | <sub>0..1</sub><br/>string | [Font](#font) |
| <a id="foundry"></a>**foundry**<br/>The foundry, the organization that created the font. | <sub>0..1</sub><br/>[Resource](#resource) | [Font](#font) |
| <a id="framecount"></a>**frameCount**<br/>The amount of frames in a video sequence. | <sub>0..1</sub><br/>integer | [Video](#video) |
| <a id="framerate"></a>**frameRate**<br/>Amount of video frames per second. | <sub>0..1</sub><br/>float | [Video](#video) |
| <a id="freespace"></a>**freeSpace**<br/>Unoccupied storage space of the filesystem. | <sub>0..1</sub><br/>integer | [Filesystem](#filesystem), [FilesystemImage](#filesystemimage) |
| <a id="frontchannels"></a>**frontChannels**<br/>Number of front channels. | <sub>0..1</sub><br/>integer |  |
| <a id="hashash"></a>**hasHash**<br/>Links the file with it's hash value. | <sub>0..\*</sub><br/>[FileHash](#filehash) | [ArchiveItem](#archiveitem), [Attachment](#attachment), [DeletedResource](#deletedresource), [EmbeddedFileDataObject](#embeddedfiledataobject), [FileDataObject](#filedataobject), [LocalFileDataObject](#localfiledataobject), [RemoteDataObject](#remotedataobject) |
| <a id="hasmediafilelistentry"></a>**hasMediaFileListEntry**<br/>This property is intended to point to an RDF list of MediaFiles. | <sub>0..\*</sub><br/>[MediaFileListEntry](#mediafilelistentry) | [MediaList](#medialist) |
| <a id="hasmediastream"></a>**hasMediaStream**<br/>Connects a media container with a single media stream contained within. | <sub>0..\*</sub><br/>[Resource](#resource) | [Audio](#audio), [Cursor](#cursor), [Icon](#icon), [Image](#image), [Media](#media), [RasterImage](#rasterimage), [VectorImage](#vectorimage), [Video](#video), [Visual](#visual) |
| <a id="hashalgorithm"></a>**hashAlgorithm**<br/>Name of the algorithm used to compute the hash value. Examples might include CRC32, MD5, SHA, TTH etc. | <sub>0..1</sub><br/>string | [FileHash](#filehash) |
| <a id="hashvalue"></a>**hashValue**<br/>The actual value of the hash. | <sub>1..1</sub><br/>string | [FileHash](#filehash) |
| <a id="height"></a>**height**<br/>Visual content height in pixels. | <sub>0..1</sub><br/>integer | [Cursor](#cursor), [Icon](#icon), [Image](#image), [RasterImage](#rasterimage), [VectorImage](#vectorimage), [Video](#video), [Visual](#visual) |
| <a id="horizontalresolution"></a>**horizontalResolution**<br/>Horizontal resolution of an image (if printed). Expressed in DPI. | <sub>0..1</sub><br/>integer | [Cursor](#cursor), [Icon](#icon), [Image](#image), [RasterImage](#rasterimage), [VectorImage](#vectorimage) |
| <a id="interlacemode"></a>**interlaceMode**<br/>True if the image is interlaced, false if not. | <sub>0..1</sub><br/>boolean | [Cursor](#cursor), [Icon](#icon), [Image](#image), [RasterImage](#rasterimage), [VectorImage](#vectorimage), [Video](#video), [Visual](#visual) |
| <a id="ispasswordprotected"></a>**isPasswordProtected**<br/>States if a given resource is password-protected. | <sub>0..1</sub><br/>boolean | [ArchiveItem](#archiveitem) |
| <a id="lfechannels"></a>**lfeChannels**<br/>Number of Low Frequency Expansion (subwoofer) channels. | <sub>0..1</sub><br/>integer |  |
| <a id="linecount"></a>**lineCount**<br/>The amount of lines in a text document | <sub>0..1</sub><br/>integer | [HtmlDocument](#htmldocument), [PaginatedTextDocument](#paginatedtextdocument), [PlainTextDocument](#plaintextdocument), [SourceCode](#sourcecode), [TextDocument](#textdocument) |
| <a id="occupiedspace"></a>**occupiedSpace**<br/>Occupied storage space of the filesystem. | <sub>0..1</sub><br/>integer | [Filesystem](#filesystem), [FilesystemImage](#filesystemimage) |
| <a id="originallocation"></a>**originalLocation**<br/>The original location of the deleted resource. | <sub>0..1</sub><br/>string | [DeletedResource](#deletedresource) |
| <a id="pagecount"></a>**pageCount**<br/>Number of pages. | <sub>0..1</sub><br/>integer | [PaginatedTextDocument](#paginatedtextdocument) |
| <a id="pagenumber"></a>**pageNumber**<br/>Page linked by the bookmark. | <sub>0..1</sub><br/>integer | [Bookmark](#bookmark) |
| <a id="palettesize"></a>**paletteSize**<br/>The number of colors defined in palette of the raster image. | <sub>0..1</sub><br/>integer | [Cursor](#cursor), [RasterImage](#rasterimage) |
| <a id="permissions"></a>**permissions**<br/>A string containing the permissions of a file. A feature common in many UNIX-like operating systems. | <sub>0..1</sub><br/>string | [ArchiveItem](#archiveitem), [Attachment](#attachment), [DeletedResource](#deletedresource), [EmbeddedFileDataObject](#embeddedfiledataobject), [FileDataObject](#filedataobject), [LocalFileDataObject](#localfiledataobject), [RemoteDataObject](#remotedataobject) |
| <a id="programminglanguage"></a>**programmingLanguage**<br/>Indicates the name of the programming language this source code file is written in. Examples might include 'C', 'C++', 'Java' etc. | <sub>0..\*</sub><br/>string | [SourceCode](#sourcecode) |
| <a id="rate"></a>**rate**<br/>A common superproperty for all properties specifying the media rate. Examples of subproperties may include frameRate for video and sampleRate for audio. This property is expressed in units per second. | <sub>0..\*</sub><br/>float | [Audio](#audio), [Cursor](#cursor), [Icon](#icon), [Image](#image), [Media](#media), [RasterImage](#rasterimage), [VectorImage](#vectorimage), [Video](#video), [Visual](#visual) |
| <a id="rearchannels"></a>**rearChannels**<br/>Number of rear channels. | <sub>0..1</sub><br/>integer |  |
| <a id="samplecount"></a>**sampleCount**<br/>The amount of samples in an audio clip. | <sub>0..1</sub><br/>integer | [Audio](#audio) |
| <a id="samplerate"></a>**sampleRate**<br/>The amount of audio samples per second. | <sub>0..1</sub><br/>float | [Audio](#audio) |
| <a id="sidechannels"></a>**sideChannels**<br/>Number of side channels | <sub>0..1</sub><br/>integer |  |
| <a id="streamposition"></a>**streamPosition**<br/>Stream position of the bookmark, suitable for e.g. audio books. Expressed in milliseconds | <sub>0..1</sub><br/>integer | [Bookmark](#bookmark) |
| <a id="supercedes"></a>**supercedes**<br/>States that a piece of software supercedes another piece of software. | <sub>0..\*</sub><br/>[Software](#software) | [Application](#application), [OperatingSystem](#operatingsystem), [Software](#software) |
| <a id="totalspace"></a>**totalSpace**<br/>Total storage space of the filesystem, which can be different from nie:contentSize because the latter includes filesystem format overhead. | <sub>0..1</sub><br/>integer | [Filesystem](#filesystem), [FilesystemImage](#filesystemimage) |
| <a id="uncompressedsize"></a>**uncompressedSize**<br/>Uncompressed size of the content of a compressed file. | <sub>0..1</sub><br/>integer | [Archive](#archive) |
| <a id="uuid"></a>**uuid**<br/>Universally unique identifier of the filesystem. In the future, this property may have its parent changed to a more generic class. | <sub>0..\*</sub><br/>string | [Filesystem](#filesystem), [FilesystemImage](#filesystemimage) |
| <a id="verticalresolution"></a>**verticalResolution**<br/>Vertical resolution of an Image (if printed). Expressed in DPI | <sub>0..1</sub><br/>integer | [Cursor](#cursor), [Icon](#icon), [Image](#image), [RasterImage](#rasterimage), [VectorImage](#vectorimage) |
| <a id="width"></a>**width**<br/>Visual content width in pixels. | <sub>0..1</sub><br/>integer | [Cursor](#cursor), [Icon](#icon), [Image](#image), [RasterImage](#rasterimage), [VectorImage](#vectorimage), [Video](#video), [Visual](#visual) |
| <a id="wordcount"></a>**wordCount**<br/>The amount of words in a text document. | <sub>0..1</sub><br/>integer | [HtmlDocument](#htmldocument), [PaginatedTextDocument](#paginatedtextdocument), [PlainTextDocument](#plaintextdocument), [SourceCode](#sourcecode), [TextDocument](#textdocument) |

## Enums


### CompressionTypeEnum

Individuals of the class CompressionType.

| Text | Meaning: | Description |
| --- | --- | --- |
| losslessCompressionType | nfo:losslessCompressionType | The source gives no description. |
| lossyCompressionType | nfo:lossyCompressionType | The source gives no description. |

### EncryptionStatusEnum

Individuals of the class EncryptionStatus.

| Text | Meaning: | Description |
| --- | --- | --- |
| decryptedStatus | nfo:decryptedStatus | The source gives no description. |
| encryptedStatus | nfo:encryptedStatus | The source gives no description. |

