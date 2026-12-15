# Copyright 2007, NEPOMUK Consortium
# Copyright 2007-2009, DFKI
# Copyright 2009-2010, Evgeny Egorochkin <phreedom.stdin@gmail.com>
# Copyright 2009, Leo Sauermann <leo.sauermann@dfki.de>
# Copyright 2009-2012, Sebastian Trueg <trueg@kde.org>
# Copyright 2010, Andrew Lake <jamboarder@yahoo.com>
# Licence: https://semanticdesktop.link/licence/

# id: https://w3id.org/semanticdesktop/nfo
# description: The NFO vocabulary, adapted from its upstream source.
# license: BSD-style terms of the upstream LICENSE (upstream offers BSD-style or CC BY-SA 3.0): https://semanticdesktop.link/licence/

import dataclasses
import re
from dataclasses import dataclass
from datetime import (
    date,
    datetime,
    time
)
from typing import (
    Any,
    ClassVar,
    Dict,
    List,
    Optional,
    Union
)

from jsonasobj2 import (
    JsonObj,
    as_dict
)
from linkml_runtime.linkml_model.meta import (
    EnumDefinition,
    PermissibleValue,
    PvFormulaOptions
)
from linkml_runtime.utils.curienamespace import CurieNamespace
from linkml_runtime.utils.enumerations import EnumDefinitionImpl
from linkml_runtime.utils.formatutils import (
    camelcase,
    sfx,
    underscore
)
from linkml_runtime.utils.metamodelcore import (
    bnode,
    empty_dict,
    empty_list
)
from linkml_runtime.utils.slot import Slot
from linkml_runtime.utils.yamlutils import (
    YAMLRoot,
    extended_float,
    extended_int,
    extended_str
)
from rdflib import (
    Namespace,
    URIRef
)

from linkml_runtime.linkml_model.types import Boolean, Datetime, Float, Integer, String, Uriorcurie
from linkml_runtime.utils.metamodelcore import Bool, URIorCURIE, XSDDateTime

metamodel_version = "1.12.0"
version = "0.2.0"

# Namespaces
BASE = CurieNamespace('base', 'https://w3id.org/semanticdesktop/base#')
LEGACY_NFO = CurieNamespace('legacy_nfo', 'http://www.semanticdesktop.org/ontologies/2007/03/22/nfo#')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
NFO = CurieNamespace('nfo', 'https://w3id.org/semanticdesktop/nfo#')
RDFS = CurieNamespace('rdfs', 'http://www.w3.org/2000/01/rdf-schema#')
XSD = CurieNamespace('xsd', 'http://www.w3.org/2001/XMLSchema#')
DEFAULT_ = NFO


# Types
class XsdDuration(String):
    """ A length of time in the XML Schema duration form. """
    type_class_uri = XSD["duration"]
    type_class_curie = "xsd:duration"
    type_name = "xsdDuration"
    type_model_uri = NFO.XsdDuration


# Class references
class ResourceId(URIorCURIE):
    pass


class BookmarkId(ResourceId):
    pass


class BookmarkFolderId(ResourceId):
    pass


class CompressionTypeId(ResourceId):
    pass


class DataContainerId(ResourceId):
    pass


class ArchiveId(DataContainerId):
    pass


class DocumentId(ResourceId):
    pass


class EncryptionStatusId(ResourceId):
    pass


class ExecutableId(ResourceId):
    pass


class FileDataObjectId(ResourceId):
    pass


class DeletedResourceId(FileDataObjectId):
    pass


class EmbeddedFileDataObjectId(FileDataObjectId):
    pass


class ArchiveItemId(EmbeddedFileDataObjectId):
    pass


class AttachmentId(EmbeddedFileDataObjectId):
    pass


class FileHashId(ResourceId):
    pass


class FilesystemId(DataContainerId):
    pass


class FilesystemImageId(FilesystemId):
    pass


class FolderId(DataContainerId):
    pass


class FontId(ResourceId):
    pass


class HardDiskPartitionId(ResourceId):
    pass


class LocalFileDataObjectId(FileDataObjectId):
    pass


class MediaId(ResourceId):
    pass


class AudioId(MediaId):
    pass


class MediaFileListEntryId(ResourceId):
    pass


class MediaListId(ResourceId):
    pass


class MediaStreamId(ResourceId):
    pass


class MindMapId(DocumentId):
    pass


class PresentationId(DocumentId):
    pass


class RemoteDataObjectId(FileDataObjectId):
    pass


class RemotePortAddressId(ResourceId):
    pass


class SoftwareId(ResourceId):
    pass


class ApplicationId(SoftwareId):
    pass


class OperatingSystemId(SoftwareId):
    pass


class SoftwareItemId(ResourceId):
    pass


class SoftwareServiceId(ResourceId):
    pass


class SpreadsheetId(DocumentId):
    pass


class TextDocumentId(DocumentId):
    pass


class PaginatedTextDocumentId(TextDocumentId):
    pass


class PlainTextDocumentId(TextDocumentId):
    pass


class HtmlDocumentId(PlainTextDocumentId):
    pass


class SourceCodeId(PlainTextDocumentId):
    pass


class TrashId(DataContainerId):
    pass


class VisualId(MediaId):
    pass


class ImageId(VisualId):
    pass


class IconId(ImageId):
    pass


class RasterImageId(ImageId):
    pass


class CursorId(RasterImageId):
    pass


class VectorImageId(ImageId):
    pass


class VideoId(VisualId):
    pass


class WebDataObjectId(ResourceId):
    pass


class WebsiteId(ResourceId):
    pass


@dataclass(repr=False)
class Resource(YAMLRoot):
    """
    Anything that has an identifier; the root of every module.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = RDFS["Resource"]
    class_class_curie: ClassVar[str] = "rdfs:Resource"
    class_name: ClassVar[str] = "Resource"
    class_model_uri: ClassVar[URIRef] = NFO.Resource

    id: Union[str, ResourceId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ResourceId):
            self.id = ResourceId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Bookmark(Resource):
    """
    A bookmark of a webbrowser. Use nie:title for the name/label, nie:contentCreated to represent the date when the
    user added the bookmark, and nie:contentLastModified for modifications. nfo:bookmarks to store the link.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["Bookmark"]
    class_class_curie: ClassVar[str] = "nfo:Bookmark"
    class_name: ClassVar[str] = "Bookmark"
    class_model_uri: ClassVar[URIRef] = NFO.Bookmark

    id: Union[str, BookmarkId] = None
    bookmarks: Union[str, ResourceId] = None
    characterPosition: Optional[int] = None
    pageNumber: Optional[int] = None
    streamPosition: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, BookmarkId):
            self.id = BookmarkId(self.id)

        if self._is_empty(self.bookmarks):
            self.MissingRequiredField("bookmarks")
        if not isinstance(self.bookmarks, ResourceId):
            self.bookmarks = ResourceId(self.bookmarks)

        if self.characterPosition is not None and not isinstance(self.characterPosition, int):
            self.characterPosition = int(self.characterPosition)

        if self.pageNumber is not None and not isinstance(self.pageNumber, int):
            self.pageNumber = int(self.pageNumber)

        if self.streamPosition is not None and not isinstance(self.streamPosition, int):
            self.streamPosition = int(self.streamPosition)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class BookmarkFolder(Resource):
    """
    A folder with bookmarks of a webbrowser. Use nfo:containsBookmark to relate Bookmarks. Folders can contain
    subfolders, use containsBookmarkFolder to relate them.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["BookmarkFolder"]
    class_class_curie: ClassVar[str] = "nfo:BookmarkFolder"
    class_name: ClassVar[str] = "BookmarkFolder"
    class_model_uri: ClassVar[URIRef] = NFO.BookmarkFolder

    id: Union[str, BookmarkFolderId] = None
    containsBookmark: Optional[Union[Union[str, BookmarkId], list[Union[str, BookmarkId]]]] = empty_list()
    containsBookmarkFolder: Optional[Union[Union[str, BookmarkFolderId], list[Union[str, BookmarkFolderId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, BookmarkFolderId):
            self.id = BookmarkFolderId(self.id)

        if not isinstance(self.containsBookmark, list):
            self.containsBookmark = [self.containsBookmark] if self.containsBookmark is not None else []
        self.containsBookmark = [v if isinstance(v, BookmarkId) else BookmarkId(v) for v in self.containsBookmark]

        if not isinstance(self.containsBookmarkFolder, list):
            self.containsBookmarkFolder = [self.containsBookmarkFolder] if self.containsBookmarkFolder is not None else []
        self.containsBookmarkFolder = [v if isinstance(v, BookmarkFolderId) else BookmarkFolderId(v) for v in self.containsBookmarkFolder]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CompressionType(Resource):
    """
    Type of compression. Instances of this class represent the limited set of values allowed for the
    nfo:compressionType property.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["CompressionType"]
    class_class_curie: ClassVar[str] = "nfo:CompressionType"
    class_name: ClassVar[str] = "CompressionType"
    class_model_uri: ClassVar[URIRef] = NFO.CompressionType

    id: Union[str, CompressionTypeId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, CompressionTypeId):
            self.id = CompressionTypeId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DataContainer(Resource):
    """
    A superclass for all entities, whose primary purpose is to serve as containers for other data object. They usually
    don't have any "meaning" by themselves. Examples include folders, archives and optical disc images.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["DataContainer"]
    class_class_curie: ClassVar[str] = "nfo:DataContainer"
    class_name: ClassVar[str] = "DataContainer"
    class_model_uri: ClassVar[URIRef] = NFO.DataContainer

    id: Union[str, DataContainerId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DataContainerId):
            self.id = DataContainerId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Archive(DataContainer):
    """
    A compressed file. May contain other files or folder inside.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["Archive"]
    class_class_curie: ClassVar[str] = "nfo:Archive"
    class_name: ClassVar[str] = "Archive"
    class_model_uri: ClassVar[URIRef] = NFO.Archive

    id: Union[str, ArchiveId] = None
    uncompressedSize: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ArchiveId):
            self.id = ArchiveId(self.id)

        if self.uncompressedSize is not None and not isinstance(self.uncompressedSize, int):
            self.uncompressedSize = int(self.uncompressedSize)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Document(Resource):
    """
    A generic document. A common superclass for all documents on the desktop.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["Document"]
    class_class_curie: ClassVar[str] = "nfo:Document"
    class_name: ClassVar[str] = "Document"
    class_model_uri: ClassVar[URIRef] = NFO.Document

    id: Union[str, DocumentId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DocumentId):
            self.id = DocumentId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class EncryptionStatus(Resource):
    """
    The status of the encryption of an InformationElement. nfo:encryptedStatus means that the InformationElement has
    been encrypted and couldn't be decrypted by the extraction software, thus no content is available.
    nfo:decryptedStatus means that decryption was successfull and the content is available.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["EncryptionStatus"]
    class_class_curie: ClassVar[str] = "nfo:EncryptionStatus"
    class_name: ClassVar[str] = "EncryptionStatus"
    class_model_uri: ClassVar[URIRef] = NFO.EncryptionStatus

    id: Union[str, EncryptionStatusId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, EncryptionStatusId):
            self.id = EncryptionStatusId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Executable(Resource):
    """
    An executable file.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["Executable"]
    class_class_curie: ClassVar[str] = "nfo:Executable"
    class_name: ClassVar[str] = "Executable"
    class_model_uri: ClassVar[URIRef] = NFO.Executable

    id: Union[str, ExecutableId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ExecutableId):
            self.id = ExecutableId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class FileDataObject(Resource):
    """
    A resource containing a finite sequence of bytes with arbitrary information, that is available to a computer
    program and is usually based on some kind of durable storage. A file is durable in the sense that it remains
    available for programs to use after the current program has finished.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["FileDataObject"]
    class_class_curie: ClassVar[str] = "nfo:FileDataObject"
    class_name: ClassVar[str] = "FileDataObject"
    class_model_uri: ClassVar[URIRef] = NFO.FileDataObject

    id: Union[str, FileDataObjectId] = None
    fileCreated: Optional[Union[str, XSDDateTime]] = None
    fileLastAccessed: Optional[Union[str, XSDDateTime]] = None
    fileLastModified: Optional[Union[Union[str, XSDDateTime], list[Union[str, XSDDateTime]]]] = empty_list()
    fileName: Optional[str] = None
    fileOwner: Optional[Union[str, ResourceId]] = None
    fileSize: Optional[int] = None
    fileUrl: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    hasHash: Optional[Union[Union[str, FileHashId], list[Union[str, FileHashId]]]] = empty_list()
    permissions: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, FileDataObjectId):
            self.id = FileDataObjectId(self.id)

        if self.fileCreated is not None and not isinstance(self.fileCreated, XSDDateTime):
            self.fileCreated = XSDDateTime(self.fileCreated)

        if self.fileLastAccessed is not None and not isinstance(self.fileLastAccessed, XSDDateTime):
            self.fileLastAccessed = XSDDateTime(self.fileLastAccessed)

        if not isinstance(self.fileLastModified, list):
            self.fileLastModified = [self.fileLastModified] if self.fileLastModified is not None else []
        self.fileLastModified = [v if isinstance(v, XSDDateTime) else XSDDateTime(v) for v in self.fileLastModified]

        if self.fileName is not None and not isinstance(self.fileName, str):
            self.fileName = str(self.fileName)

        if self.fileOwner is not None and not isinstance(self.fileOwner, ResourceId):
            self.fileOwner = ResourceId(self.fileOwner)

        if self.fileSize is not None and not isinstance(self.fileSize, int):
            self.fileSize = int(self.fileSize)

        if not isinstance(self.fileUrl, list):
            self.fileUrl = [self.fileUrl] if self.fileUrl is not None else []
        self.fileUrl = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.fileUrl]

        if not isinstance(self.hasHash, list):
            self.hasHash = [self.hasHash] if self.hasHash is not None else []
        self.hasHash = [v if isinstance(v, FileHashId) else FileHashId(v) for v in self.hasHash]

        if self.permissions is not None and not isinstance(self.permissions, str):
            self.permissions = str(self.permissions)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DeletedResource(FileDataObject):
    """
    A file entity that has been deleted from the original source. Usually such entities are stored within various
    kinds of 'Trash' or 'Recycle Bin' folders.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["DeletedResource"]
    class_class_curie: ClassVar[str] = "nfo:DeletedResource"
    class_name: ClassVar[str] = "DeletedResource"
    class_model_uri: ClassVar[URIRef] = NFO.DeletedResource

    id: Union[str, DeletedResourceId] = None
    deletionDate: Optional[Union[str, XSDDateTime]] = None
    originalLocation: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DeletedResourceId):
            self.id = DeletedResourceId(self.id)

        if self.deletionDate is not None and not isinstance(self.deletionDate, XSDDateTime):
            self.deletionDate = XSDDateTime(self.deletionDate)

        if self.originalLocation is not None and not isinstance(self.originalLocation, str):
            self.originalLocation = str(self.originalLocation)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class EmbeddedFileDataObject(FileDataObject):
    """
    A file embedded in another data object. There are many ways in which a file may be embedded in another one. Use
    this class directly only in cases if none of the subclasses gives a better description of your case.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["EmbeddedFileDataObject"]
    class_class_curie: ClassVar[str] = "nfo:EmbeddedFileDataObject"
    class_name: ClassVar[str] = "EmbeddedFileDataObject"
    class_model_uri: ClassVar[URIRef] = NFO.EmbeddedFileDataObject

    id: Union[str, EmbeddedFileDataObjectId] = None
    encoding: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, EmbeddedFileDataObjectId):
            self.id = EmbeddedFileDataObjectId(self.id)

        if self.encoding is not None and not isinstance(self.encoding, str):
            self.encoding = str(self.encoding)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ArchiveItem(EmbeddedFileDataObject):
    """
    A file entity inside an archive.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["ArchiveItem"]
    class_class_curie: ClassVar[str] = "nfo:ArchiveItem"
    class_name: ClassVar[str] = "ArchiveItem"
    class_model_uri: ClassVar[URIRef] = NFO.ArchiveItem

    id: Union[str, ArchiveItemId] = None
    isPasswordProtected: Optional[Union[bool, Bool]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ArchiveItemId):
            self.id = ArchiveItemId(self.id)

        if self.isPasswordProtected is not None and not isinstance(self.isPasswordProtected, Bool):
            self.isPasswordProtected = Bool(self.isPasswordProtected)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Attachment(EmbeddedFileDataObject):
    """
    A file attached to another data object. Many data formats allow for attachments: emails, vcards, ical events, id3
    and exif...
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["Attachment"]
    class_class_curie: ClassVar[str] = "nfo:Attachment"
    class_name: ClassVar[str] = "Attachment"
    class_model_uri: ClassVar[URIRef] = NFO.Attachment

    id: Union[str, AttachmentId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, AttachmentId):
            self.id = AttachmentId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class FileHash(Resource):
    """
    A fingerprint of the file, generated by some hashing function.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["FileHash"]
    class_class_curie: ClassVar[str] = "nfo:FileHash"
    class_name: ClassVar[str] = "FileHash"
    class_model_uri: ClassVar[URIRef] = NFO.FileHash

    id: Union[str, FileHashId] = None
    hashValue: str = None
    hashAlgorithm: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, FileHashId):
            self.id = FileHashId(self.id)

        if self._is_empty(self.hashValue):
            self.MissingRequiredField("hashValue")
        if not isinstance(self.hashValue, str):
            self.hashValue = str(self.hashValue)

        if self.hashAlgorithm is not None and not isinstance(self.hashAlgorithm, str):
            self.hashAlgorithm = str(self.hashAlgorithm)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Filesystem(DataContainer):
    """
    A filesystem. Examples of filesystems include hard disk partitions, removable media, but also images thereof
    stored in files such as ISO.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["Filesystem"]
    class_class_curie: ClassVar[str] = "nfo:Filesystem"
    class_name: ClassVar[str] = "Filesystem"
    class_model_uri: ClassVar[URIRef] = NFO.Filesystem

    id: Union[str, FilesystemId] = None
    filesystemType: Optional[str] = None
    freeSpace: Optional[int] = None
    occupiedSpace: Optional[int] = None
    totalSpace: Optional[int] = None
    uuid: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, FilesystemId):
            self.id = FilesystemId(self.id)

        if self.filesystemType is not None and not isinstance(self.filesystemType, str):
            self.filesystemType = str(self.filesystemType)

        if self.freeSpace is not None and not isinstance(self.freeSpace, int):
            self.freeSpace = int(self.freeSpace)

        if self.occupiedSpace is not None and not isinstance(self.occupiedSpace, int):
            self.occupiedSpace = int(self.occupiedSpace)

        if self.totalSpace is not None and not isinstance(self.totalSpace, int):
            self.totalSpace = int(self.totalSpace)

        if not isinstance(self.uuid, list):
            self.uuid = [self.uuid] if self.uuid is not None else []
        self.uuid = [v if isinstance(v, str) else str(v) for v in self.uuid]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class FilesystemImage(Filesystem):
    """
    An image of a filesystem. Instances of this class may include CD images, DVD images or hard disk partition images
    created by various pieces of software (e.g. Norton Ghost). Deprecated in favor of nfo:Filesystem.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["FilesystemImage"]
    class_class_curie: ClassVar[str] = "nfo:FilesystemImage"
    class_name: ClassVar[str] = "FilesystemImage"
    class_model_uri: ClassVar[URIRef] = NFO.FilesystemImage

    id: Union[str, FilesystemImageId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, FilesystemImageId):
            self.id = FilesystemImageId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Folder(DataContainer):
    """
    A folder/directory. Examples of folders include folders on a filesystem and message folders in a mailbox.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["Folder"]
    class_class_curie: ClassVar[str] = "nfo:Folder"
    class_name: ClassVar[str] = "Folder"
    class_model_uri: ClassVar[URIRef] = NFO.Folder

    id: Union[str, FolderId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, FolderId):
            self.id = FolderId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Font(Resource):
    """
    A font.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["Font"]
    class_class_curie: ClassVar[str] = "nfo:Font"
    class_name: ClassVar[str] = "Font"
    class_model_uri: ClassVar[URIRef] = NFO.Font

    id: Union[str, FontId] = None
    fontFamily: Optional[str] = None
    foundry: Optional[Union[str, ResourceId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, FontId):
            self.id = FontId(self.id)

        if self.fontFamily is not None and not isinstance(self.fontFamily, str):
            self.fontFamily = str(self.fontFamily)

        if self.foundry is not None and not isinstance(self.foundry, ResourceId):
            self.foundry = ResourceId(self.foundry)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class HardDiskPartition(Resource):
    """
    A partition on a hard disk
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["HardDiskPartition"]
    class_class_curie: ClassVar[str] = "nfo:HardDiskPartition"
    class_name: ClassVar[str] = "HardDiskPartition"
    class_model_uri: ClassVar[URIRef] = NFO.HardDiskPartition

    id: Union[str, HardDiskPartitionId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, HardDiskPartitionId):
            self.id = HardDiskPartitionId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class LocalFileDataObject(FileDataObject):
    """
    A local file data object which is stored on a local file system. Its nie:url always uses the file:/ protocol. The
    main use of this class is to distinguish local and non-local files.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["LocalFileDataObject"]
    class_class_curie: ClassVar[str] = "nfo:LocalFileDataObject"
    class_name: ClassVar[str] = "LocalFileDataObject"
    class_model_uri: ClassVar[URIRef] = NFO.LocalFileDataObject

    id: Union[str, LocalFileDataObjectId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, LocalFileDataObjectId):
            self.id = LocalFileDataObjectId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Media(Resource):
    """
    A piece of media content. This class may be used to express complex media containers with many streams of various
    media content (both aural and visual).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["Media"]
    class_class_curie: ClassVar[str] = "nfo:Media"
    class_name: ClassVar[str] = "Media"
    class_model_uri: ClassVar[URIRef] = NFO.Media

    id: Union[str, MediaId] = None
    averageBitrate: Optional[float] = None
    bitDepth: Optional[str] = None
    bitrateType: Optional[str] = None
    codec: Optional[Union[str, list[str]]] = empty_list()
    compressionType: Optional[Union[str, CompressionTypeId]] = None
    count: Optional[Union[int, list[int]]] = empty_list()
    duration: Optional[Union[str, XsdDuration]] = None
    hasMediaStream: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    rate: Optional[Union[float, list[float]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MediaId):
            self.id = MediaId(self.id)

        if self.averageBitrate is not None and not isinstance(self.averageBitrate, float):
            self.averageBitrate = float(self.averageBitrate)

        if self.bitDepth is not None and not isinstance(self.bitDepth, str):
            self.bitDepth = str(self.bitDepth)

        if self.bitrateType is not None and not isinstance(self.bitrateType, str):
            self.bitrateType = str(self.bitrateType)

        if not isinstance(self.codec, list):
            self.codec = [self.codec] if self.codec is not None else []
        self.codec = [v if isinstance(v, str) else str(v) for v in self.codec]

        if self.compressionType is not None and not isinstance(self.compressionType, CompressionTypeId):
            self.compressionType = CompressionTypeId(self.compressionType)

        if not isinstance(self.count, list):
            self.count = [self.count] if self.count is not None else []
        self.count = [v if isinstance(v, int) else int(v) for v in self.count]

        if self.duration is not None and not isinstance(self.duration, XsdDuration):
            self.duration = XsdDuration(self.duration)

        if not isinstance(self.hasMediaStream, list):
            self.hasMediaStream = [self.hasMediaStream] if self.hasMediaStream is not None else []
        self.hasMediaStream = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.hasMediaStream]

        if not isinstance(self.rate, list):
            self.rate = [self.rate] if self.rate is not None else []
        self.rate = [v if isinstance(v, float) else float(v) for v in self.rate]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Audio(Media):
    """
    A file containing audio content
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["Audio"]
    class_class_curie: ClassVar[str] = "nfo:Audio"
    class_name: ClassVar[str] = "Audio"
    class_model_uri: ClassVar[URIRef] = NFO.Audio

    id: Union[str, AudioId] = None
    bitsPerSample: Optional[int] = None
    channels: Optional[int] = None
    sampleCount: Optional[int] = None
    sampleRate: Optional[float] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, AudioId):
            self.id = AudioId(self.id)

        if self.bitsPerSample is not None and not isinstance(self.bitsPerSample, int):
            self.bitsPerSample = int(self.bitsPerSample)

        if self.channels is not None and not isinstance(self.channels, int):
            self.channels = int(self.channels)

        if self.sampleCount is not None and not isinstance(self.sampleCount, int):
            self.sampleCount = int(self.sampleCount)

        if self.sampleRate is not None and not isinstance(self.sampleRate, float):
            self.sampleRate = float(self.sampleRate)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MediaFileListEntry(Resource):
    """
    A single node in the list of media files contained within an MediaList instance. This class is intended to provide
    a type all those links have. In valid NRL untyped resources cannot be linked. There are no properties defined for
    this class but the application may expect rdf:first and rdf:last links. The former points to the DataObject
    instance, interpreted as Media the latter points at another MediaFileListEntr. At the end of the list there is a
    link to rdf:nil.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["MediaFileListEntry"]
    class_class_curie: ClassVar[str] = "nfo:MediaFileListEntry"
    class_name: ClassVar[str] = "MediaFileListEntry"
    class_model_uri: ClassVar[URIRef] = NFO.MediaFileListEntry

    id: Union[str, MediaFileListEntryId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MediaFileListEntryId):
            self.id = MediaFileListEntryId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MediaList(Resource):
    """
    A file containing a list of media files.e.g. a playlist
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["MediaList"]
    class_class_curie: ClassVar[str] = "nfo:MediaList"
    class_name: ClassVar[str] = "MediaList"
    class_model_uri: ClassVar[URIRef] = NFO.MediaList

    id: Union[str, MediaListId] = None
    hasMediaFileListEntry: Optional[Union[Union[str, MediaFileListEntryId], list[Union[str, MediaFileListEntryId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MediaListId):
            self.id = MediaListId(self.id)

        if not isinstance(self.hasMediaFileListEntry, list):
            self.hasMediaFileListEntry = [self.hasMediaFileListEntry] if self.hasMediaFileListEntry is not None else []
        self.hasMediaFileListEntry = [v if isinstance(v, MediaFileListEntryId) else MediaFileListEntryId(v) for v in self.hasMediaFileListEntry]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MediaStream(Resource):
    """
    A stream of multimedia content, usually contained within a media container such as a movie (containing both audio
    and video) or a DVD (possibly containing many streams of audio and video). Most common interpretations for such a
    DataObject include Audio and Video.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["MediaStream"]
    class_class_curie: ClassVar[str] = "nfo:MediaStream"
    class_name: ClassVar[str] = "MediaStream"
    class_model_uri: ClassVar[URIRef] = NFO.MediaStream

    id: Union[str, MediaStreamId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MediaStreamId):
            self.id = MediaStreamId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MindMap(Document):
    """
    A MindMap, created by a mind-mapping utility. Examples might include FreeMind or mind mapper.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["MindMap"]
    class_class_curie: ClassVar[str] = "nfo:MindMap"
    class_name: ClassVar[str] = "MindMap"
    class_model_uri: ClassVar[URIRef] = NFO.MindMap

    id: Union[str, MindMapId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MindMapId):
            self.id = MindMapId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Presentation(Document):
    """
    A Presentation made by some presentation software (Corel Presentations, OpenOffice Impress, MS Powerpoint etc.)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["Presentation"]
    class_class_curie: ClassVar[str] = "nfo:Presentation"
    class_name: ClassVar[str] = "Presentation"
    class_model_uri: ClassVar[URIRef] = NFO.Presentation

    id: Union[str, PresentationId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, PresentationId):
            self.id = PresentationId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class RemoteDataObject(FileDataObject):
    """
    A file data object stored at a remote location. Don't confuse this class with a RemotePortAddress. This one
    applies to a particular resource, RemotePortAddress applies to an address, that can have various interpretations.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["RemoteDataObject"]
    class_class_curie: ClassVar[str] = "nfo:RemoteDataObject"
    class_name: ClassVar[str] = "RemoteDataObject"
    class_model_uri: ClassVar[URIRef] = NFO.RemoteDataObject

    id: Union[str, RemoteDataObjectId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, RemoteDataObjectId):
            self.id = RemoteDataObjectId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class RemotePortAddress(Resource):
    """
    An address specifying a remote host and port. Such an address can be interpreted in many ways (examples of such
    interpretations include mailboxes, websites, remote calendars or filesystems), depending on an interpretation,
    various kinds of data may be extracted from such an address.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["RemotePortAddress"]
    class_class_curie: ClassVar[str] = "nfo:RemotePortAddress"
    class_name: ClassVar[str] = "RemotePortAddress"
    class_model_uri: ClassVar[URIRef] = NFO.RemotePortAddress

    id: Union[str, RemotePortAddressId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, RemotePortAddressId):
            self.id = RemotePortAddressId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Software(Resource):
    """
    A piece of software. Examples may include applications and the operating system. This interpretation most commonly
    applies to SoftwareItems.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["Software"]
    class_class_curie: ClassVar[str] = "nfo:Software"
    class_name: ClassVar[str] = "Software"
    class_model_uri: ClassVar[URIRef] = NFO.Software

    id: Union[str, SoftwareId] = None
    conflicts: Optional[Union[Union[str, SoftwareId], list[Union[str, SoftwareId]]]] = empty_list()
    supercedes: Optional[Union[Union[str, SoftwareId], list[Union[str, SoftwareId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SoftwareId):
            self.id = SoftwareId(self.id)

        if not isinstance(self.conflicts, list):
            self.conflicts = [self.conflicts] if self.conflicts is not None else []
        self.conflicts = [v if isinstance(v, SoftwareId) else SoftwareId(v) for v in self.conflicts]

        if not isinstance(self.supercedes, list):
            self.supercedes = [self.supercedes] if self.supercedes is not None else []
        self.supercedes = [v if isinstance(v, SoftwareId) else SoftwareId(v) for v in self.supercedes]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Application(Software):
    """
    An application
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["Application"]
    class_class_curie: ClassVar[str] = "nfo:Application"
    class_name: ClassVar[str] = "Application"
    class_model_uri: ClassVar[URIRef] = NFO.Application

    id: Union[str, ApplicationId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ApplicationId):
            self.id = ApplicationId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class OperatingSystem(Software):
    """
    An OperatingSystem
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["OperatingSystem"]
    class_class_curie: ClassVar[str] = "nfo:OperatingSystem"
    class_name: ClassVar[str] = "OperatingSystem"
    class_model_uri: ClassVar[URIRef] = NFO.OperatingSystem

    id: Union[str, OperatingSystemId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, OperatingSystemId):
            self.id = OperatingSystemId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SoftwareItem(Resource):
    """
    A DataObject representing a piece of software. Examples of interpretations of a SoftwareItem include an
    Application and an OperatingSystem.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["SoftwareItem"]
    class_class_curie: ClassVar[str] = "nfo:SoftwareItem"
    class_name: ClassVar[str] = "SoftwareItem"
    class_model_uri: ClassVar[URIRef] = NFO.SoftwareItem

    id: Union[str, SoftwareItemId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SoftwareItemId):
            self.id = SoftwareItemId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SoftwareService(Resource):
    """
    A service published by a piece of software, either by an operating system or an application. Examples of such
    services may include calendar, addressbook and mailbox managed by a PIM application. This category is introduced
    to distinguish between data available directly from the applications (Via some Interprocess Communication
    Mechanisms) and data available from files on a disk. In either case both DataObjects would receive a similar
    interpretation (e.g. a Mailbox) and wouldn't differ on the content level.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["SoftwareService"]
    class_class_curie: ClassVar[str] = "nfo:SoftwareService"
    class_name: ClassVar[str] = "SoftwareService"
    class_model_uri: ClassVar[URIRef] = NFO.SoftwareService

    id: Union[str, SoftwareServiceId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SoftwareServiceId):
            self.id = SoftwareServiceId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Spreadsheet(Document):
    """
    A spreadsheet, created by a spreadsheet application. Examples might include Gnumeric, OpenOffice Calc or MS Excel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["Spreadsheet"]
    class_class_curie: ClassVar[str] = "nfo:Spreadsheet"
    class_name: ClassVar[str] = "Spreadsheet"
    class_model_uri: ClassVar[URIRef] = NFO.Spreadsheet

    id: Union[str, SpreadsheetId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SpreadsheetId):
            self.id = SpreadsheetId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TextDocument(Document):
    """
    A text document
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["TextDocument"]
    class_class_curie: ClassVar[str] = "nfo:TextDocument"
    class_name: ClassVar[str] = "TextDocument"
    class_model_uri: ClassVar[URIRef] = NFO.TextDocument

    id: Union[str, TextDocumentId] = None
    characterCount: Optional[int] = None
    lineCount: Optional[int] = None
    wordCount: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TextDocumentId):
            self.id = TextDocumentId(self.id)

        if self.characterCount is not None and not isinstance(self.characterCount, int):
            self.characterCount = int(self.characterCount)

        if self.lineCount is not None and not isinstance(self.lineCount, int):
            self.lineCount = int(self.lineCount)

        if self.wordCount is not None and not isinstance(self.wordCount, int):
            self.wordCount = int(self.wordCount)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PaginatedTextDocument(TextDocument):
    """
    A file containing a text document, that is unambiguously divided into pages. Examples might include PDF, DOC, PS,
    DVI etc.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["PaginatedTextDocument"]
    class_class_curie: ClassVar[str] = "nfo:PaginatedTextDocument"
    class_name: ClassVar[str] = "PaginatedTextDocument"
    class_model_uri: ClassVar[URIRef] = NFO.PaginatedTextDocument

    id: Union[str, PaginatedTextDocumentId] = None
    pageCount: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, PaginatedTextDocumentId):
            self.id = PaginatedTextDocumentId(self.id)

        if self.pageCount is not None and not isinstance(self.pageCount, int):
            self.pageCount = int(self.pageCount)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PlainTextDocument(TextDocument):
    """
    A file containing plain text (ASCII, Unicode or other encodings). Examples may include TXT, HTML, XML, program
    source code etc.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["PlainTextDocument"]
    class_class_curie: ClassVar[str] = "nfo:PlainTextDocument"
    class_name: ClassVar[str] = "PlainTextDocument"
    class_model_uri: ClassVar[URIRef] = NFO.PlainTextDocument

    id: Union[str, PlainTextDocumentId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, PlainTextDocumentId):
            self.id = PlainTextDocumentId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class HtmlDocument(PlainTextDocument):
    """
    A HTML document, may contain links to other files.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["HtmlDocument"]
    class_class_curie: ClassVar[str] = "nfo:HtmlDocument"
    class_name: ClassVar[str] = "HtmlDocument"
    class_model_uri: ClassVar[URIRef] = NFO.HtmlDocument

    id: Union[str, HtmlDocumentId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, HtmlDocumentId):
            self.id = HtmlDocumentId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SourceCode(PlainTextDocument):
    """
    Code in a compilable or interpreted programming language.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["SourceCode"]
    class_class_curie: ClassVar[str] = "nfo:SourceCode"
    class_name: ClassVar[str] = "SourceCode"
    class_model_uri: ClassVar[URIRef] = NFO.SourceCode

    id: Union[str, SourceCodeId] = None
    commentCharacterCount: Optional[int] = None
    definesClass: Optional[Union[str, list[str]]] = empty_list()
    definesFunction: Optional[Union[str, list[str]]] = empty_list()
    definesGlobalVariable: Optional[Union[str, list[str]]] = empty_list()
    programmingLanguage: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SourceCodeId):
            self.id = SourceCodeId(self.id)

        if self.commentCharacterCount is not None and not isinstance(self.commentCharacterCount, int):
            self.commentCharacterCount = int(self.commentCharacterCount)

        if not isinstance(self.definesClass, list):
            self.definesClass = [self.definesClass] if self.definesClass is not None else []
        self.definesClass = [v if isinstance(v, str) else str(v) for v in self.definesClass]

        if not isinstance(self.definesFunction, list):
            self.definesFunction = [self.definesFunction] if self.definesFunction is not None else []
        self.definesFunction = [v if isinstance(v, str) else str(v) for v in self.definesFunction]

        if not isinstance(self.definesGlobalVariable, list):
            self.definesGlobalVariable = [self.definesGlobalVariable] if self.definesGlobalVariable is not None else []
        self.definesGlobalVariable = [v if isinstance(v, str) else str(v) for v in self.definesGlobalVariable]

        if not isinstance(self.programmingLanguage, list):
            self.programmingLanguage = [self.programmingLanguage] if self.programmingLanguage is not None else []
        self.programmingLanguage = [v if isinstance(v, str) else str(v) for v in self.programmingLanguage]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Trash(DataContainer):
    """
    Represents a container for deleted files, a feature common in modern operating systems.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["Trash"]
    class_class_curie: ClassVar[str] = "nfo:Trash"
    class_name: ClassVar[str] = "Trash"
    class_model_uri: ClassVar[URIRef] = NFO.Trash

    id: Union[str, TrashId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TrashId):
            self.id = TrashId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Visual(Media):
    """
    File containing visual content.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["Visual"]
    class_class_curie: ClassVar[str] = "nfo:Visual"
    class_name: ClassVar[str] = "Visual"
    class_model_uri: ClassVar[URIRef] = NFO.Visual

    id: Union[str, VisualId] = None
    aspectRatio: Optional[float] = None
    colorDepth: Optional[int] = None
    height: Optional[int] = None
    interlaceMode: Optional[Union[bool, Bool]] = None
    width: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, VisualId):
            self.id = VisualId(self.id)

        if self.aspectRatio is not None and not isinstance(self.aspectRatio, float):
            self.aspectRatio = float(self.aspectRatio)

        if self.colorDepth is not None and not isinstance(self.colorDepth, int):
            self.colorDepth = int(self.colorDepth)

        if self.height is not None and not isinstance(self.height, int):
            self.height = int(self.height)

        if self.interlaceMode is not None and not isinstance(self.interlaceMode, Bool):
            self.interlaceMode = Bool(self.interlaceMode)

        if self.width is not None and not isinstance(self.width, int):
            self.width = int(self.width)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Image(Visual):
    """
    A file containing an image.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["Image"]
    class_class_curie: ClassVar[str] = "nfo:Image"
    class_name: ClassVar[str] = "Image"
    class_model_uri: ClassVar[URIRef] = NFO.Image

    id: Union[str, ImageId] = None
    depicts: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    horizontalResolution: Optional[int] = None
    verticalResolution: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ImageId):
            self.id = ImageId(self.id)

        if not isinstance(self.depicts, list):
            self.depicts = [self.depicts] if self.depicts is not None else []
        self.depicts = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.depicts]

        if self.horizontalResolution is not None and not isinstance(self.horizontalResolution, int):
            self.horizontalResolution = int(self.horizontalResolution)

        if self.verticalResolution is not None and not isinstance(self.verticalResolution, int):
            self.verticalResolution = int(self.verticalResolution)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Icon(Image):
    """
    An Icon (regardless of whether it's a raster or a vector icon. A resource representing an icon could have two
    types (Icon and Raster, or Icon and Vector) if required.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["Icon"]
    class_class_curie: ClassVar[str] = "nfo:Icon"
    class_name: ClassVar[str] = "Icon"
    class_model_uri: ClassVar[URIRef] = NFO.Icon

    id: Union[str, IconId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, IconId):
            self.id = IconId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class RasterImage(Image):
    """
    A raster image.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["RasterImage"]
    class_class_curie: ClassVar[str] = "nfo:RasterImage"
    class_name: ClassVar[str] = "RasterImage"
    class_model_uri: ClassVar[URIRef] = NFO.RasterImage

    id: Union[str, RasterImageId] = None
    colorCount: Optional[int] = None
    paletteSize: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, RasterImageId):
            self.id = RasterImageId(self.id)

        if self.colorCount is not None and not isinstance(self.colorCount, int):
            self.colorCount = int(self.colorCount)

        if self.paletteSize is not None and not isinstance(self.paletteSize, int):
            self.paletteSize = int(self.paletteSize)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Cursor(RasterImage):
    """
    A Cursor.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["Cursor"]
    class_class_curie: ClassVar[str] = "nfo:Cursor"
    class_name: ClassVar[str] = "Cursor"
    class_model_uri: ClassVar[URIRef] = NFO.Cursor

    id: Union[str, CursorId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, CursorId):
            self.id = CursorId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class VectorImage(Image):
    """
    The source gives no description.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["VectorImage"]
    class_class_curie: ClassVar[str] = "nfo:VectorImage"
    class_name: ClassVar[str] = "VectorImage"
    class_model_uri: ClassVar[URIRef] = NFO.VectorImage

    id: Union[str, VectorImageId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, VectorImageId):
            self.id = VectorImageId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Video(Visual):
    """
    A video file.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["Video"]
    class_class_curie: ClassVar[str] = "nfo:Video"
    class_name: ClassVar[str] = "Video"
    class_model_uri: ClassVar[URIRef] = NFO.Video

    id: Union[str, VideoId] = None
    frameCount: Optional[int] = None
    frameRate: Optional[float] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, VideoId):
            self.id = VideoId(self.id)

        if self.frameCount is not None and not isinstance(self.frameCount, int):
            self.frameCount = int(self.frameCount)

        if self.frameRate is not None and not isinstance(self.frameRate, float):
            self.frameRate = float(self.frameRate)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class WebDataObject(Resource):
    """
    An information resources of which representations (files, streams) can be retrieved through a web server. They may
    be generated at retrieval time. Typical examples are pages served by PHP or AJAX or mp3 streams.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["WebDataObject"]
    class_class_curie: ClassVar[str] = "nfo:WebDataObject"
    class_name: ClassVar[str] = "WebDataObject"
    class_model_uri: ClassVar[URIRef] = NFO.WebDataObject

    id: Union[str, WebDataObjectId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, WebDataObjectId):
            self.id = WebDataObjectId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Website(Resource):
    """
    A website, usually a container for remote resources, that may be interpreted as HTMLDocuments, images or other
    types of content.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NFO["Website"]
    class_class_curie: ClassVar[str] = "nfo:Website"
    class_name: ClassVar[str] = "Website"
    class_model_uri: ClassVar[URIRef] = NFO.Website

    id: Union[str, WebsiteId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, WebsiteId):
            self.id = WebsiteId(self.id)

        super().__post_init__(**kwargs)


# Enumerations
class CompressionTypeEnum(EnumDefinitionImpl):
    """
    Individuals of the class CompressionType.
    """
    losslessCompressionType = PermissibleValue(
        text="losslessCompressionType",
        title="losslessCompressionType",
        description="The source gives no description.",
        meaning=NFO["losslessCompressionType"])
    lossyCompressionType = PermissibleValue(
        text="lossyCompressionType",
        title="lossyCompressionType",
        description="The source gives no description.",
        meaning=NFO["lossyCompressionType"])

    _defn = EnumDefinition(
        name="CompressionTypeEnum",
        description="Individuals of the class CompressionType.",
    )

class EncryptionStatusEnum(EnumDefinitionImpl):
    """
    Individuals of the class EncryptionStatus.
    """
    decryptedStatus = PermissibleValue(
        text="decryptedStatus",
        title="DecryptedStatus",
        description="The source gives no description.",
        meaning=NFO["decryptedStatus"])
    encryptedStatus = PermissibleValue(
        text="encryptedStatus",
        title="EncryptedStatus",
        description="The source gives no description.",
        meaning=NFO["encryptedStatus"])

    _defn = EnumDefinition(
        name="EncryptionStatusEnum",
        description="Individuals of the class EncryptionStatus.",
    )

# Slots
class slots:
    pass

slots.aspectRatio = Slot(uri=NFO.aspectRatio, name="aspectRatio", curie=NFO.curie('aspectRatio'),
                   model_uri=NFO.aspectRatio, domain=Visual, range=Optional[float])

slots.averageBitrate = Slot(uri=NFO.averageBitrate, name="averageBitrate", curie=NFO.curie('averageBitrate'),
                   model_uri=NFO.averageBitrate, domain=Media, range=Optional[float])

slots.belongsToContainer = Slot(uri=NFO.belongsToContainer, name="belongsToContainer", curie=NFO.curie('belongsToContainer'),
                   model_uri=NFO.belongsToContainer, domain=None, range=Optional[Union[Union[str, DataContainerId], list[Union[str, DataContainerId]]]])

slots.bitDepth = Slot(uri=NFO.bitDepth, name="bitDepth", curie=NFO.curie('bitDepth'),
                   model_uri=NFO.bitDepth, domain=Media, range=Optional[str])

slots.bitrateType = Slot(uri=NFO.bitrateType, name="bitrateType", curie=NFO.curie('bitrateType'),
                   model_uri=NFO.bitrateType, domain=Media, range=Optional[str])

slots.bitsPerSample = Slot(uri=NFO.bitsPerSample, name="bitsPerSample", curie=NFO.curie('bitsPerSample'),
                   model_uri=NFO.bitsPerSample, domain=Audio, range=Optional[int])

slots.bookmarks = Slot(uri=NFO.bookmarks, name="bookmarks", curie=NFO.curie('bookmarks'),
                   model_uri=NFO.bookmarks, domain=Bookmark, range=Union[str, ResourceId])

slots.channels = Slot(uri=NFO.channels, name="channels", curie=NFO.curie('channels'),
                   model_uri=NFO.channels, domain=Audio, range=Optional[int])

slots.characterCount = Slot(uri=NFO.characterCount, name="characterCount", curie=NFO.curie('characterCount'),
                   model_uri=NFO.characterCount, domain=TextDocument, range=Optional[int])

slots.characterPosition = Slot(uri=NFO.characterPosition, name="characterPosition", curie=NFO.curie('characterPosition'),
                   model_uri=NFO.characterPosition, domain=Bookmark, range=Optional[int])

slots.codec = Slot(uri=NFO.codec, name="codec", curie=NFO.curie('codec'),
                   model_uri=NFO.codec, domain=Media, range=Optional[Union[str, list[str]]])

slots.colorCount = Slot(uri=NFO.colorCount, name="colorCount", curie=NFO.curie('colorCount'),
                   model_uri=NFO.colorCount, domain=RasterImage, range=Optional[int])

slots.colorDepth = Slot(uri=NFO.colorDepth, name="colorDepth", curie=NFO.curie('colorDepth'),
                   model_uri=NFO.colorDepth, domain=Visual, range=Optional[int])

slots.commentCharacterCount = Slot(uri=NFO.commentCharacterCount, name="commentCharacterCount", curie=NFO.curie('commentCharacterCount'),
                   model_uri=NFO.commentCharacterCount, domain=SourceCode, range=Optional[int])

slots.compressionType = Slot(uri=NFO.compressionType, name="compressionType", curie=NFO.curie('compressionType'),
                   model_uri=NFO.compressionType, domain=Media, range=Optional[Union[str, CompressionTypeId]])

slots.conflicts = Slot(uri=NFO.conflicts, name="conflicts", curie=NFO.curie('conflicts'),
                   model_uri=NFO.conflicts, domain=Software, range=Optional[Union[Union[str, SoftwareId], list[Union[str, SoftwareId]]]])

slots.containsBookmark = Slot(uri=NFO.containsBookmark, name="containsBookmark", curie=NFO.curie('containsBookmark'),
                   model_uri=NFO.containsBookmark, domain=BookmarkFolder, range=Optional[Union[Union[str, BookmarkId], list[Union[str, BookmarkId]]]])

slots.containsBookmarkFolder = Slot(uri=NFO.containsBookmarkFolder, name="containsBookmarkFolder", curie=NFO.curie('containsBookmarkFolder'),
                   model_uri=NFO.containsBookmarkFolder, domain=BookmarkFolder, range=Optional[Union[Union[str, BookmarkFolderId], list[Union[str, BookmarkFolderId]]]])

slots.count = Slot(uri=NFO.count, name="count", curie=NFO.curie('count'),
                   model_uri=NFO.count, domain=Media, range=Optional[Union[int, list[int]]])

slots.definesClass = Slot(uri=NFO.definesClass, name="definesClass", curie=NFO.curie('definesClass'),
                   model_uri=NFO.definesClass, domain=SourceCode, range=Optional[Union[str, list[str]]])

slots.definesFunction = Slot(uri=NFO.definesFunction, name="definesFunction", curie=NFO.curie('definesFunction'),
                   model_uri=NFO.definesFunction, domain=SourceCode, range=Optional[Union[str, list[str]]])

slots.definesGlobalVariable = Slot(uri=NFO.definesGlobalVariable, name="definesGlobalVariable", curie=NFO.curie('definesGlobalVariable'),
                   model_uri=NFO.definesGlobalVariable, domain=SourceCode, range=Optional[Union[str, list[str]]])

slots.deletionDate = Slot(uri=NFO.deletionDate, name="deletionDate", curie=NFO.curie('deletionDate'),
                   model_uri=NFO.deletionDate, domain=DeletedResource, range=Optional[Union[str, XSDDateTime]])

slots.depiction = Slot(uri=NFO.depiction, name="depiction", curie=NFO.curie('depiction'),
                   model_uri=NFO.depiction, domain=Resource, range=Optional[Union[Union[str, ImageId], list[Union[str, ImageId]]]])

slots.depicts = Slot(uri=NFO.depicts, name="depicts", curie=NFO.curie('depicts'),
                   model_uri=NFO.depicts, domain=Image, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.duration = Slot(uri=NFO.duration, name="duration", curie=NFO.curie('duration'),
                   model_uri=NFO.duration, domain=Media, range=Optional[Union[str, XsdDuration]])

slots.encoding = Slot(uri=NFO.encoding, name="encoding", curie=NFO.curie('encoding'),
                   model_uri=NFO.encoding, domain=EmbeddedFileDataObject, range=Optional[str])

slots.encryptionStatus = Slot(uri=NFO.encryptionStatus, name="encryptionStatus", curie=NFO.curie('encryptionStatus'),
                   model_uri=NFO.encryptionStatus, domain=None, range=Optional[Union[str, EncryptionStatusId]])

slots.fileCreated = Slot(uri=NFO.fileCreated, name="fileCreated", curie=NFO.curie('fileCreated'),
                   model_uri=NFO.fileCreated, domain=FileDataObject, range=Optional[Union[str, XSDDateTime]])

slots.fileLastAccessed = Slot(uri=NFO.fileLastAccessed, name="fileLastAccessed", curie=NFO.curie('fileLastAccessed'),
                   model_uri=NFO.fileLastAccessed, domain=FileDataObject, range=Optional[Union[str, XSDDateTime]])

slots.fileLastModified = Slot(uri=NFO.fileLastModified, name="fileLastModified", curie=NFO.curie('fileLastModified'),
                   model_uri=NFO.fileLastModified, domain=FileDataObject, range=Optional[Union[Union[str, XSDDateTime], list[Union[str, XSDDateTime]]]])

slots.fileName = Slot(uri=NFO.fileName, name="fileName", curie=NFO.curie('fileName'),
                   model_uri=NFO.fileName, domain=FileDataObject, range=Optional[str])

slots.fileOwner = Slot(uri=NFO.fileOwner, name="fileOwner", curie=NFO.curie('fileOwner'),
                   model_uri=NFO.fileOwner, domain=FileDataObject, range=Optional[Union[str, ResourceId]])

slots.fileSize = Slot(uri=NFO.fileSize, name="fileSize", curie=NFO.curie('fileSize'),
                   model_uri=NFO.fileSize, domain=FileDataObject, range=Optional[int])

slots.fileUrl = Slot(uri=NFO.fileUrl, name="fileUrl", curie=NFO.curie('fileUrl'),
                   model_uri=NFO.fileUrl, domain=FileDataObject, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.filesystemType = Slot(uri=NFO.filesystemType, name="filesystemType", curie=NFO.curie('filesystemType'),
                   model_uri=NFO.filesystemType, domain=Filesystem, range=Optional[str])

slots.fontFamily = Slot(uri=NFO.fontFamily, name="fontFamily", curie=NFO.curie('fontFamily'),
                   model_uri=NFO.fontFamily, domain=Font, range=Optional[str])

slots.foundry = Slot(uri=NFO.foundry, name="foundry", curie=NFO.curie('foundry'),
                   model_uri=NFO.foundry, domain=Font, range=Optional[Union[str, ResourceId]])

slots.frameCount = Slot(uri=NFO.frameCount, name="frameCount", curie=NFO.curie('frameCount'),
                   model_uri=NFO.frameCount, domain=Video, range=Optional[int])

slots.frameRate = Slot(uri=NFO.frameRate, name="frameRate", curie=NFO.curie('frameRate'),
                   model_uri=NFO.frameRate, domain=Video, range=Optional[float])

slots.freeSpace = Slot(uri=NFO.freeSpace, name="freeSpace", curie=NFO.curie('freeSpace'),
                   model_uri=NFO.freeSpace, domain=Filesystem, range=Optional[int])

slots.frontChannels = Slot(uri=NFO.frontChannels, name="frontChannels", curie=NFO.curie('frontChannels'),
                   model_uri=NFO.frontChannels, domain=Audio, range=Optional[int])

slots.hasHash = Slot(uri=NFO.hasHash, name="hasHash", curie=NFO.curie('hasHash'),
                   model_uri=NFO.hasHash, domain=FileDataObject, range=Optional[Union[Union[str, FileHashId], list[Union[str, FileHashId]]]])

slots.hasMediaFileListEntry = Slot(uri=NFO.hasMediaFileListEntry, name="hasMediaFileListEntry", curie=NFO.curie('hasMediaFileListEntry'),
                   model_uri=NFO.hasMediaFileListEntry, domain=MediaList, range=Optional[Union[Union[str, MediaFileListEntryId], list[Union[str, MediaFileListEntryId]]]])

slots.hasMediaStream = Slot(uri=NFO.hasMediaStream, name="hasMediaStream", curie=NFO.curie('hasMediaStream'),
                   model_uri=NFO.hasMediaStream, domain=Media, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.hashAlgorithm = Slot(uri=NFO.hashAlgorithm, name="hashAlgorithm", curie=NFO.curie('hashAlgorithm'),
                   model_uri=NFO.hashAlgorithm, domain=FileHash, range=Optional[str])

slots.hashValue = Slot(uri=NFO.hashValue, name="hashValue", curie=NFO.curie('hashValue'),
                   model_uri=NFO.hashValue, domain=FileHash, range=str)

slots.height = Slot(uri=NFO.height, name="height", curie=NFO.curie('height'),
                   model_uri=NFO.height, domain=Visual, range=Optional[int])

slots.horizontalResolution = Slot(uri=NFO.horizontalResolution, name="horizontalResolution", curie=NFO.curie('horizontalResolution'),
                   model_uri=NFO.horizontalResolution, domain=Image, range=Optional[int])

slots.interlaceMode = Slot(uri=NFO.interlaceMode, name="interlaceMode", curie=NFO.curie('interlaceMode'),
                   model_uri=NFO.interlaceMode, domain=Visual, range=Optional[Union[bool, Bool]])

slots.isPasswordProtected = Slot(uri=NFO.isPasswordProtected, name="isPasswordProtected", curie=NFO.curie('isPasswordProtected'),
                   model_uri=NFO.isPasswordProtected, domain=ArchiveItem, range=Optional[Union[bool, Bool]])

slots.lfeChannels = Slot(uri=NFO.lfeChannels, name="lfeChannels", curie=NFO.curie('lfeChannels'),
                   model_uri=NFO.lfeChannels, domain=Audio, range=Optional[int])

slots.lineCount = Slot(uri=NFO.lineCount, name="lineCount", curie=NFO.curie('lineCount'),
                   model_uri=NFO.lineCount, domain=TextDocument, range=Optional[int])

slots.occupiedSpace = Slot(uri=NFO.occupiedSpace, name="occupiedSpace", curie=NFO.curie('occupiedSpace'),
                   model_uri=NFO.occupiedSpace, domain=Filesystem, range=Optional[int])

slots.originalLocation = Slot(uri=NFO.originalLocation, name="originalLocation", curie=NFO.curie('originalLocation'),
                   model_uri=NFO.originalLocation, domain=DeletedResource, range=Optional[str])

slots.pageCount = Slot(uri=NFO.pageCount, name="pageCount", curie=NFO.curie('pageCount'),
                   model_uri=NFO.pageCount, domain=PaginatedTextDocument, range=Optional[int])

slots.pageNumber = Slot(uri=NFO.pageNumber, name="pageNumber", curie=NFO.curie('pageNumber'),
                   model_uri=NFO.pageNumber, domain=Bookmark, range=Optional[int])

slots.paletteSize = Slot(uri=NFO.paletteSize, name="paletteSize", curie=NFO.curie('paletteSize'),
                   model_uri=NFO.paletteSize, domain=RasterImage, range=Optional[int])

slots.permissions = Slot(uri=NFO.permissions, name="permissions", curie=NFO.curie('permissions'),
                   model_uri=NFO.permissions, domain=FileDataObject, range=Optional[str])

slots.programmingLanguage = Slot(uri=NFO.programmingLanguage, name="programmingLanguage", curie=NFO.curie('programmingLanguage'),
                   model_uri=NFO.programmingLanguage, domain=SourceCode, range=Optional[Union[str, list[str]]])

slots.rate = Slot(uri=NFO.rate, name="rate", curie=NFO.curie('rate'),
                   model_uri=NFO.rate, domain=Media, range=Optional[Union[float, list[float]]])

slots.rearChannels = Slot(uri=NFO.rearChannels, name="rearChannels", curie=NFO.curie('rearChannels'),
                   model_uri=NFO.rearChannels, domain=Audio, range=Optional[int])

slots.sampleCount = Slot(uri=NFO.sampleCount, name="sampleCount", curie=NFO.curie('sampleCount'),
                   model_uri=NFO.sampleCount, domain=Audio, range=Optional[int])

slots.sampleRate = Slot(uri=NFO.sampleRate, name="sampleRate", curie=NFO.curie('sampleRate'),
                   model_uri=NFO.sampleRate, domain=Audio, range=Optional[float])

slots.sideChannels = Slot(uri=NFO.sideChannels, name="sideChannels", curie=NFO.curie('sideChannels'),
                   model_uri=NFO.sideChannels, domain=Audio, range=Optional[int])

slots.streamPosition = Slot(uri=NFO.streamPosition, name="streamPosition", curie=NFO.curie('streamPosition'),
                   model_uri=NFO.streamPosition, domain=Bookmark, range=Optional[int])

slots.supercedes = Slot(uri=NFO.supercedes, name="supercedes", curie=NFO.curie('supercedes'),
                   model_uri=NFO.supercedes, domain=Software, range=Optional[Union[Union[str, SoftwareId], list[Union[str, SoftwareId]]]])

slots.totalSpace = Slot(uri=NFO.totalSpace, name="totalSpace", curie=NFO.curie('totalSpace'),
                   model_uri=NFO.totalSpace, domain=Filesystem, range=Optional[int])

slots.uncompressedSize = Slot(uri=NFO.uncompressedSize, name="uncompressedSize", curie=NFO.curie('uncompressedSize'),
                   model_uri=NFO.uncompressedSize, domain=Archive, range=Optional[int])

slots.uuid = Slot(uri=NFO.uuid, name="uuid", curie=NFO.curie('uuid'),
                   model_uri=NFO.uuid, domain=Filesystem, range=Optional[Union[str, list[str]]])

slots.verticalResolution = Slot(uri=NFO.verticalResolution, name="verticalResolution", curie=NFO.curie('verticalResolution'),
                   model_uri=NFO.verticalResolution, domain=Image, range=Optional[int])

slots.width = Slot(uri=NFO.width, name="width", curie=NFO.curie('width'),
                   model_uri=NFO.width, domain=Visual, range=Optional[int])

slots.wordCount = Slot(uri=NFO.wordCount, name="wordCount", curie=NFO.curie('wordCount'),
                   model_uri=NFO.wordCount, domain=TextDocument, range=Optional[int])

slots.id = Slot(uri=BASE.id, name="id", curie=BASE.curie('id'),
                   model_uri=NFO.id, domain=None, range=URIRef)

