# Copyright 2007, NEPOMUK Consortium
# Copyright 2007-2009, DFKI
# Copyright 2009-2010, Evgeny Egorochkin <phreedom.stdin@gmail.com>
# Copyright 2009, Leo Sauermann <leo.sauermann@dfki.de>
# Copyright 2009-2012, Sebastian Trueg <trueg@kde.org>
# Copyright 2010, Andrew Lake <jamboarder@yahoo.com>
# Licence: https://semanticdesktop.link/licence/

from __future__ import annotations

import re
import sys
from datetime import (
    date,
    datetime,
    time
)
from decimal import Decimal
from enum import Enum
from typing import (
    Any,
    ClassVar,
    Literal,
    Optional,
    Union
)

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    RootModel,
    SerializationInfo,
    SerializerFunctionWrapHandler,
    field_validator,
    model_serializer
)


metamodel_version = "1.12.0"
version = "0.1.0"


class ConfiguredBaseModel(BaseModel):
    model_config = ConfigDict(
        serialize_by_alias = True,
        validate_by_name = True,
        validate_assignment = True,
        validate_default = True,
        extra = "forbid",
        arbitrary_types_allowed = True,
        use_enum_values = True,
        strict = False,
    )





class LinkMLMeta(RootModel[dict[str, Any]]):
    root: dict[str, Any] = {}
    model_config = ConfigDict(frozen=True)

    def __getattr__(self, key:str) -> Any:
        return getattr(self.root, key)

    def __getitem__(self, key:str) -> Any:
        return self.root[key]

    def __setitem__(self, key:str, value: Any) -> None:
        self.root[key] = value

    def __contains__(self, key:str) -> bool:
        return key in self.root


linkml_meta = LinkMLMeta({'annotations': {'source_file': {'tag': 'source_file',
                                     'value': 'sources/v011_nfo.trig.in'},
                     'upstream_package': {'tag': 'upstream_package',
                                          'value': 'shared-desktop-ontologies'},
                     'upstream_version': {'tag': 'upstream_version',
                                          'value': '0.11.0-1'}},
     'classes': {'Application': {'class_uri': 'nfo:Application',
                                 'description': 'An application',
                                 'exact_mappings': ['legacy_nfo:Application'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                 'is_a': 'Software',
                                 'name': 'Application',
                                 'title': 'Application'},
                 'Archive': {'class_uri': 'nfo:Archive',
                             'description': 'A compressed file. May contain other '
                                            'files or folder inside. ',
                             'exact_mappings': ['legacy_nfo:Archive'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                             'is_a': 'DataContainer',
                             'name': 'Archive',
                             'slots': ['uncompressedSize'],
                             'title': 'Archive'},
                 'ArchiveItem': {'class_uri': 'nfo:ArchiveItem',
                                 'description': 'A file entity inside an archive.',
                                 'exact_mappings': ['legacy_nfo:ArchiveItem'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                 'is_a': 'EmbeddedFileDataObject',
                                 'name': 'ArchiveItem',
                                 'slots': ['isPasswordProtected'],
                                 'title': 'ArchiveItem'},
                 'Attachment': {'class_uri': 'nfo:Attachment',
                                'description': 'A file attached to another data '
                                               'object. Many data formats allow '
                                               'for attachments: emails, vcards, '
                                               'ical events, id3 and exif...',
                                'exact_mappings': ['legacy_nfo:Attachment'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                'is_a': 'EmbeddedFileDataObject',
                                'name': 'Attachment',
                                'title': 'Attachment'},
                 'Audio': {'class_uri': 'nfo:Audio',
                           'description': 'A file containing audio content',
                           'exact_mappings': ['legacy_nfo:Audio'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                           'is_a': 'Media',
                           'name': 'Audio',
                           'slots': ['bitsPerSample',
                                     'channels',
                                     'sampleCount',
                                     'sampleRate'],
                           'title': 'Audio'},
                 'Bookmark': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
                              'class_uri': 'nfo:Bookmark',
                              'description': 'A bookmark of a webbrowser. Use '
                                             'nie:title for the name/label, '
                                             'nie:contentCreated to represent the '
                                             'date when the user added the '
                                             'bookmark, and '
                                             'nie:contentLastModified for '
                                             'modifications. nfo:bookmarks to '
                                             'store the link.',
                              'exact_mappings': ['legacy_nfo:Bookmark'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                              'is_a': 'Resource',
                              'name': 'Bookmark',
                              'slots': ['bookmarks',
                                        'characterPosition',
                                        'pageNumber',
                                        'streamPosition'],
                              'title': 'Bookmark'},
                 'BookmarkFolder': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
                                    'class_uri': 'nfo:BookmarkFolder',
                                    'description': 'A folder with bookmarks of a '
                                                   'webbrowser. Use '
                                                   'nfo:containsBookmark to relate '
                                                   'Bookmarks. Folders can contain '
                                                   'subfolders, use '
                                                   'containsBookmarkFolder to '
                                                   'relate them.',
                                    'exact_mappings': ['legacy_nfo:BookmarkFolder'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                    'is_a': 'Resource',
                                    'name': 'BookmarkFolder',
                                    'slots': ['containsBookmark',
                                              'containsBookmarkFolder'],
                                    'title': 'Bookmark Folder'},
                 'CompressionType': {'class_uri': 'nfo:CompressionType',
                                     'description': 'Type of compression. '
                                                    'Instances of this class '
                                                    'represent the limited set of '
                                                    'values allowed for the '
                                                    'nfo:compressionType property.',
                                     'exact_mappings': ['legacy_nfo:CompressionType'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                     'is_a': 'Resource',
                                     'name': 'CompressionType',
                                     'title': 'CompressionType'},
                 'Cursor': {'class_uri': 'nfo:Cursor',
                            'description': 'A Cursor.',
                            'exact_mappings': ['legacy_nfo:Cursor'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                            'is_a': 'RasterImage',
                            'name': 'Cursor',
                            'title': 'Cursor'},
                 'DataContainer': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
                                   'class_uri': 'nfo:DataContainer',
                                   'description': 'A superclass for all entities, '
                                                  'whose primary purpose is to '
                                                  'serve as containers for other '
                                                  "data object. They usually don't "
                                                  'have any "meaning" by '
                                                  'themselves. Examples include '
                                                  'folders, archives and optical '
                                                  'disc images.',
                                   'exact_mappings': ['legacy_nfo:DataContainer'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                   'is_a': 'Resource',
                                   'name': 'DataContainer',
                                   'title': 'DataContainer'},
                 'DeletedResource': {'class_uri': 'nfo:DeletedResource',
                                     'description': 'A file entity that has been '
                                                    'deleted from the original '
                                                    'source. Usually such entities '
                                                    'are stored within various '
                                                    "kinds of 'Trash' or 'Recycle "
                                                    "Bin' folders.",
                                     'exact_mappings': ['legacy_nfo:DeletedResource'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                     'is_a': 'FileDataObject',
                                     'name': 'DeletedResource',
                                     'slots': ['deletionDate', 'originalLocation'],
                                     'title': 'DeletedResource'},
                 'Document': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
                              'class_uri': 'nfo:Document',
                              'description': 'A generic document. A common '
                                             'superclass for all documents on the '
                                             'desktop.',
                              'exact_mappings': ['legacy_nfo:Document'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                              'is_a': 'Resource',
                              'name': 'Document',
                              'title': 'Document'},
                 'EmbeddedFileDataObject': {'class_uri': 'nfo:EmbeddedFileDataObject',
                                            'description': 'A file embedded in '
                                                           'another data object. '
                                                           'There are many ways in '
                                                           'which a file may be '
                                                           'embedded in another '
                                                           'one. Use this class '
                                                           'directly only in cases '
                                                           'if none of the '
                                                           'subclasses gives a '
                                                           'better description of '
                                                           'your case.',
                                            'exact_mappings': ['legacy_nfo:EmbeddedFileDataObject'],
                                            'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                            'is_a': 'FileDataObject',
                                            'name': 'EmbeddedFileDataObject',
                                            'slots': ['encoding'],
                                            'title': 'EmbeddedFileDataObject'},
                 'EncryptionStatus': {'class_uri': 'nfo:EncryptionStatus',
                                      'description': 'The status of the encryption '
                                                     'of an InformationElement. '
                                                     'nfo:encryptedStatus means '
                                                     'that the InformationElement '
                                                     'has been encrypted and '
                                                     "couldn't be decrypted by the "
                                                     'extraction software, thus no '
                                                     'content is available. '
                                                     'nfo:decryptedStatus means '
                                                     'that decryption was '
                                                     'successfull and the content '
                                                     'is available.',
                                      'exact_mappings': ['legacy_nfo:EncryptionStatus'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                      'is_a': 'Resource',
                                      'name': 'EncryptionStatus',
                                      'title': 'EncryptionStatus'},
                 'Executable': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
                                'class_uri': 'nfo:Executable',
                                'description': 'An executable file.',
                                'exact_mappings': ['legacy_nfo:Executable'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                'is_a': 'Resource',
                                'name': 'Executable',
                                'title': 'Executable'},
                 'FileDataObject': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#DataObject'],
                                    'class_uri': 'nfo:FileDataObject',
                                    'description': 'A resource containing a finite '
                                                   'sequence of bytes with '
                                                   'arbitrary information, that is '
                                                   'available to a computer '
                                                   'program and is usually based '
                                                   'on some kind of durable '
                                                   'storage. A file is durable in '
                                                   'the sense that it remains '
                                                   'available for programs to use '
                                                   'after the current program has '
                                                   'finished.',
                                    'exact_mappings': ['legacy_nfo:FileDataObject'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                    'is_a': 'Resource',
                                    'name': 'FileDataObject',
                                    'slots': ['fileCreated',
                                              'fileLastAccessed',
                                              'fileLastModified',
                                              'fileName',
                                              'fileOwner',
                                              'fileSize',
                                              'fileUrl',
                                              'hasHash',
                                              'permissions'],
                                    'title': 'file'},
                 'FileHash': {'class_uri': 'nfo:FileHash',
                              'description': 'A fingerprint of the file, generated '
                                             'by some hashing function.',
                              'exact_mappings': ['legacy_nfo:FileHash'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                              'is_a': 'Resource',
                              'name': 'FileHash',
                              'slots': ['hashAlgorithm', 'hashValue'],
                              'title': 'FileHash'},
                 'Filesystem': {'class_uri': 'nfo:Filesystem',
                                'description': 'A filesystem. Examples of '
                                               'filesystems include hard disk '
                                               'partitions, removable media, but '
                                               'also images thereof stored in '
                                               'files such as ISO.',
                                'exact_mappings': ['legacy_nfo:Filesystem'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                'is_a': 'DataContainer',
                                'name': 'Filesystem',
                                'slots': ['filesystemType',
                                          'freeSpace',
                                          'occupiedSpace',
                                          'totalSpace',
                                          'uuid'],
                                'title': 'Filesystem'},
                 'FilesystemImage': {'class_uri': 'nfo:FilesystemImage',
                                     'deprecated': 'The source marks this term as '
                                                   'deprecated.',
                                     'description': 'An image of a filesystem. '
                                                    'Instances of this class may '
                                                    'include CD images, DVD images '
                                                    'or hard disk partition images '
                                                    'created by various pieces of '
                                                    'software (e.g. Norton Ghost). '
                                                    'Deprecated in favor of '
                                                    'nfo:Filesystem.',
                                     'exact_mappings': ['legacy_nfo:FilesystemImage'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                     'is_a': 'Filesystem',
                                     'name': 'FilesystemImage',
                                     'title': 'FilesystemImage'},
                 'Folder': {'class_uri': 'nfo:Folder',
                            'description': 'A folder/directory. Examples of '
                                           'folders include folders on a '
                                           'filesystem and message folders in a '
                                           'mailbox.',
                            'exact_mappings': ['legacy_nfo:Folder'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                            'is_a': 'DataContainer',
                            'name': 'Folder',
                            'title': 'Folder'},
                 'Font': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
                          'class_uri': 'nfo:Font',
                          'description': 'A font.',
                          'exact_mappings': ['legacy_nfo:Font'],
                          'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                          'is_a': 'Resource',
                          'name': 'Font',
                          'slots': ['fontFamily', 'foundry'],
                          'title': 'Font'},
                 'HardDiskPartition': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#DataObject'],
                                       'class_uri': 'nfo:HardDiskPartition',
                                       'description': 'A partition on a hard disk',
                                       'exact_mappings': ['legacy_nfo:HardDiskPartition'],
                                       'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                       'is_a': 'Resource',
                                       'name': 'HardDiskPartition',
                                       'title': 'HardDiskPartition'},
                 'HtmlDocument': {'class_uri': 'nfo:HtmlDocument',
                                  'description': 'A HTML document, may contain '
                                                 'links to other files.',
                                  'exact_mappings': ['legacy_nfo:HtmlDocument'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                  'is_a': 'PlainTextDocument',
                                  'name': 'HtmlDocument',
                                  'title': 'HtmlDocument'},
                 'Icon': {'class_uri': 'nfo:Icon',
                          'description': "An Icon (regardless of whether it's a "
                                         'raster or a vector icon. A resource '
                                         'representing an icon could have two '
                                         'types (Icon and Raster, or Icon and '
                                         'Vector) if required.',
                          'exact_mappings': ['legacy_nfo:Icon'],
                          'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                          'is_a': 'Image',
                          'name': 'Icon',
                          'title': 'Icon'},
                 'Image': {'class_uri': 'nfo:Image',
                           'description': 'A file containing an image.',
                           'exact_mappings': ['legacy_nfo:Image'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                           'is_a': 'Visual',
                           'name': 'Image',
                           'slots': ['depicts',
                                     'horizontalResolution',
                                     'verticalResolution'],
                           'title': 'Image'},
                 'LocalFileDataObject': {'class_uri': 'nfo:LocalFileDataObject',
                                         'description': 'A local file data object '
                                                        'which is stored on a '
                                                        'local file system. Its '
                                                        'nie:url always uses the '
                                                        'file:/ protocol. The main '
                                                        'use of this class is to '
                                                        'distinguish local and '
                                                        'non-local files.',
                                         'exact_mappings': ['legacy_nfo:LocalFileDataObject'],
                                         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                         'is_a': 'FileDataObject',
                                         'name': 'LocalFileDataObject',
                                         'title': 'local file'},
                 'Media': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
                           'class_uri': 'nfo:Media',
                           'description': 'A piece of media content. This class '
                                          'may be used to express complex media '
                                          'containers with many streams of various '
                                          'media content (both aural and visual).',
                           'exact_mappings': ['legacy_nfo:Media'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                           'is_a': 'Resource',
                           'name': 'Media',
                           'slots': ['averageBitrate',
                                     'bitDepth',
                                     'bitrateType',
                                     'codec',
                                     'compressionType',
                                     'count',
                                     'duration',
                                     'hasMediaStream',
                                     'rate'],
                           'title': 'Media'},
                 'MediaFileListEntry': {'class_uri': 'nfo:MediaFileListEntry',
                                        'description': 'A single node in the list '
                                                       'of media files contained '
                                                       'within an MediaList '
                                                       'instance. This class is '
                                                       'intended to provide a type '
                                                       'all those links have. In '
                                                       'valid NRL untyped '
                                                       'resources cannot be '
                                                       'linked. There are no '
                                                       'properties defined for '
                                                       'this class but the '
                                                       'application may expect '
                                                       'rdf:first and rdf:last '
                                                       'links. The former points '
                                                       'to the DataObject '
                                                       'instance, interpreted as '
                                                       'Media the latter points at '
                                                       'another MediaFileListEntr. '
                                                       'At the end of the list '
                                                       'there is a link to '
                                                       'rdf:nil.',
                                        'exact_mappings': ['legacy_nfo:MediaFileListEntry'],
                                        'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                        'is_a': 'Resource',
                                        'name': 'MediaFileListEntry',
                                        'title': 'MediaFileListEntry'},
                 'MediaList': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
                               'class_uri': 'nfo:MediaList',
                               'description': 'A file containing a list of media '
                                              'files.e.g. a playlist',
                               'exact_mappings': ['legacy_nfo:MediaList'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                               'is_a': 'Resource',
                               'name': 'MediaList',
                               'slots': ['hasMediaFileListEntry'],
                               'title': 'MediaList'},
                 'MediaStream': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#DataObject'],
                                 'class_uri': 'nfo:MediaStream',
                                 'description': 'A stream of multimedia content, '
                                                'usually contained within a media '
                                                'container such as a movie '
                                                '(containing both audio and video) '
                                                'or a DVD (possibly containing '
                                                'many streams of audio and video). '
                                                'Most common interpretations for '
                                                'such a DataObject include Audio '
                                                'and Video.',
                                 'exact_mappings': ['legacy_nfo:MediaStream'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                 'is_a': 'Resource',
                                 'name': 'MediaStream',
                                 'title': 'MediaStream'},
                 'MindMap': {'class_uri': 'nfo:MindMap',
                             'description': 'A MindMap, created by a mind-mapping '
                                            'utility. Examples might include '
                                            'FreeMind or mind mapper.',
                             'exact_mappings': ['legacy_nfo:MindMap'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                             'is_a': 'Document',
                             'name': 'MindMap',
                             'title': 'MindMap'},
                 'OperatingSystem': {'class_uri': 'nfo:OperatingSystem',
                                     'description': 'An OperatingSystem',
                                     'exact_mappings': ['legacy_nfo:OperatingSystem'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                     'is_a': 'Software',
                                     'name': 'OperatingSystem',
                                     'title': 'OperatingSystem'},
                 'PaginatedTextDocument': {'class_uri': 'nfo:PaginatedTextDocument',
                                           'description': 'A file containing a '
                                                          'text document, that is '
                                                          'unambiguously divided '
                                                          'into pages. Examples '
                                                          'might include PDF, DOC, '
                                                          'PS, DVI etc.',
                                           'exact_mappings': ['legacy_nfo:PaginatedTextDocument'],
                                           'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                           'is_a': 'TextDocument',
                                           'name': 'PaginatedTextDocument',
                                           'slots': ['pageCount'],
                                           'title': 'PaginatedTextDocument'},
                 'PlainTextDocument': {'class_uri': 'nfo:PlainTextDocument',
                                       'description': 'A file containing plain '
                                                      'text (ASCII, Unicode or '
                                                      'other encodings). Examples '
                                                      'may include TXT, HTML, XML, '
                                                      'program source code etc.',
                                       'exact_mappings': ['legacy_nfo:PlainTextDocument'],
                                       'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                       'is_a': 'TextDocument',
                                       'name': 'PlainTextDocument',
                                       'title': 'PlainTextDocument'},
                 'Presentation': {'class_uri': 'nfo:Presentation',
                                  'description': 'A Presentation made by some '
                                                 'presentation software (Corel '
                                                 'Presentations, OpenOffice '
                                                 'Impress, MS Powerpoint etc.)',
                                  'exact_mappings': ['legacy_nfo:Presentation'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                  'is_a': 'Document',
                                  'name': 'Presentation',
                                  'title': 'Presentation'},
                 'RasterImage': {'class_uri': 'nfo:RasterImage',
                                 'description': 'A raster image.',
                                 'exact_mappings': ['legacy_nfo:RasterImage'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                 'is_a': 'Image',
                                 'name': 'RasterImage',
                                 'slots': ['colorCount', 'paletteSize'],
                                 'title': 'RasterImage'},
                 'RemoteDataObject': {'class_uri': 'nfo:RemoteDataObject',
                                      'description': 'A file data object stored at '
                                                     "a remote location. Don't "
                                                     'confuse this class with a '
                                                     'RemotePortAddress. This one '
                                                     'applies to a particular '
                                                     'resource, RemotePortAddress '
                                                     'applies to an address, that '
                                                     'can have various '
                                                     'interpretations.',
                                      'exact_mappings': ['legacy_nfo:RemoteDataObject'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                      'is_a': 'FileDataObject',
                                      'name': 'RemoteDataObject',
                                      'title': 'RemoteDataObject'},
                 'RemotePortAddress': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#DataObject'],
                                       'class_uri': 'nfo:RemotePortAddress',
                                       'description': 'An address specifying a '
                                                      'remote host and port. Such '
                                                      'an address can be '
                                                      'interpreted in many ways '
                                                      '(examples of such '
                                                      'interpretations include '
                                                      'mailboxes, websites, remote '
                                                      'calendars or filesystems), '
                                                      'depending on an '
                                                      'interpretation, various '
                                                      'kinds of data may be '
                                                      'extracted from such an '
                                                      'address.',
                                       'exact_mappings': ['legacy_nfo:RemotePortAddress'],
                                       'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                       'is_a': 'Resource',
                                       'name': 'RemotePortAddress',
                                       'title': 'RemotePortAddress'},
                 'Software': {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#Agent',
                                                 'https://w3id.org/semanticdesktop/nie#InformationElement'],
                              'class_uri': 'nfo:Software',
                              'description': 'A piece of software. Examples may '
                                             'include applications and the '
                                             'operating system. This '
                                             'interpretation most commonly applies '
                                             'to SoftwareItems.',
                              'exact_mappings': ['legacy_nfo:Software'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                              'is_a': 'Resource',
                              'name': 'Software',
                              'slots': ['conflicts', 'supercedes'],
                              'title': 'Software'},
                 'SoftwareItem': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#DataObject'],
                                  'class_uri': 'nfo:SoftwareItem',
                                  'description': 'A DataObject representing a '
                                                 'piece of software. Examples of '
                                                 'interpretations of a '
                                                 'SoftwareItem include an '
                                                 'Application and an '
                                                 'OperatingSystem.',
                                  'exact_mappings': ['legacy_nfo:SoftwareItem'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                  'is_a': 'Resource',
                                  'name': 'SoftwareItem',
                                  'title': 'SoftwareItem'},
                 'SoftwareService': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#DataObject'],
                                     'class_uri': 'nfo:SoftwareService',
                                     'description': 'A service published by a '
                                                    'piece of software, either by '
                                                    'an operating system or an '
                                                    'application. Examples of such '
                                                    'services may include '
                                                    'calendar, addressbook and '
                                                    'mailbox managed by a PIM '
                                                    'application. This category is '
                                                    'introduced to distinguish '
                                                    'between data available '
                                                    'directly from the '
                                                    'applications (Via some '
                                                    'Interprocess Communication '
                                                    'Mechanisms) and data '
                                                    'available from files on a '
                                                    'disk. In either case both '
                                                    'DataObjects would receive a '
                                                    'similar interpretation (e.g. '
                                                    "a Mailbox) and wouldn't "
                                                    'differ on the content level.',
                                     'exact_mappings': ['legacy_nfo:SoftwareService'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                     'is_a': 'Resource',
                                     'name': 'SoftwareService',
                                     'title': 'SoftwareService'},
                 'SourceCode': {'class_uri': 'nfo:SourceCode',
                                'description': 'Code in a compilable or '
                                               'interpreted programming language.',
                                'exact_mappings': ['legacy_nfo:SourceCode'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                'is_a': 'PlainTextDocument',
                                'name': 'SourceCode',
                                'slots': ['commentCharacterCount',
                                          'definesClass',
                                          'definesFunction',
                                          'definesGlobalVariable',
                                          'programmingLanguage'],
                                'title': 'SourceCode'},
                 'Spreadsheet': {'class_uri': 'nfo:Spreadsheet',
                                 'description': 'A spreadsheet, created by a '
                                                'spreadsheet application. Examples '
                                                'might include Gnumeric, '
                                                'OpenOffice Calc or MS Excel.',
                                 'exact_mappings': ['legacy_nfo:Spreadsheet'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                 'is_a': 'Document',
                                 'name': 'Spreadsheet',
                                 'title': 'Spreadsheet'},
                 'TextDocument': {'class_uri': 'nfo:TextDocument',
                                  'description': 'A text document',
                                  'exact_mappings': ['legacy_nfo:TextDocument'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                  'is_a': 'Document',
                                  'name': 'TextDocument',
                                  'slots': ['characterCount',
                                            'lineCount',
                                            'wordCount'],
                                  'title': 'TextDocument'},
                 'Trash': {'class_uri': 'nfo:Trash',
                           'description': 'Represents a container for deleted '
                                          'files, a feature common in modern '
                                          'operating systems.',
                           'exact_mappings': ['legacy_nfo:Trash'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                           'is_a': 'DataContainer',
                           'name': 'Trash',
                           'title': 'Trash'},
                 'VectorImage': {'class_uri': 'nfo:VectorImage',
                                 'description': 'The source gives no description.',
                                 'exact_mappings': ['legacy_nfo:VectorImage'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                 'is_a': 'Image',
                                 'name': 'VectorImage',
                                 'title': 'VectorImage'},
                 'Video': {'class_uri': 'nfo:Video',
                           'description': 'A video file.',
                           'exact_mappings': ['legacy_nfo:Video'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                           'is_a': 'Visual',
                           'name': 'Video',
                           'slots': ['frameCount', 'frameRate'],
                           'title': 'Video'},
                 'Visual': {'class_uri': 'nfo:Visual',
                            'description': 'File containing visual content.',
                            'exact_mappings': ['legacy_nfo:Visual'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                            'is_a': 'Media',
                            'name': 'Visual',
                            'slots': ['aspectRatio',
                                      'colorDepth',
                                      'height',
                                      'interlaceMode',
                                      'width'],
                            'title': 'Visual'},
                 'WebDataObject': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#DataObject'],
                                   'class_uri': 'nfo:WebDataObject',
                                   'description': 'An information resources of '
                                                  'which representations (files, '
                                                  'streams) can be retrieved '
                                                  'through a web server. They may '
                                                  'be generated at retrieval time. '
                                                  'Typical examples are pages '
                                                  'served by PHP or AJAX or mp3 '
                                                  'streams.',
                                   'exact_mappings': ['legacy_nfo:WebDataObject'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                   'is_a': 'Resource',
                                   'name': 'WebDataObject',
                                   'title': 'web data object'},
                 'Website': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
                             'class_uri': 'nfo:Website',
                             'description': 'A website, usually a container for '
                                            'remote resources, that may be '
                                            'interpreted as HTMLDocuments, images '
                                            'or other types of content.',
                             'exact_mappings': ['legacy_nfo:Website'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                             'is_a': 'Resource',
                             'name': 'Website',
                             'title': 'Website'}},
     'default_prefix': 'nfo',
     'default_range': 'string',
     'description': 'The NFO vocabulary, adapted from its upstream source.',
     'enums': {'CompressionTypeEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                        'value': 'https://w3id.org/semanticdesktop/nfo#CompressionType'}},
                                       'description': 'Individuals of the class '
                                                      'CompressionType.',
                                       'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                       'name': 'CompressionTypeEnum',
                                       'permissible_values': {'losslessCompressionType': {'description': 'The '
                                                                                                         'source '
                                                                                                         'gives '
                                                                                                         'no '
                                                                                                         'description.',
                                                                                          'exact_mappings': ['legacy_nfo:losslessCompressionType'],
                                                                                          'meaning': 'nfo:losslessCompressionType',
                                                                                          'text': 'losslessCompressionType',
                                                                                          'title': 'losslessCompressionType'},
                                                              'lossyCompressionType': {'description': 'The '
                                                                                                      'source '
                                                                                                      'gives '
                                                                                                      'no '
                                                                                                      'description.',
                                                                                       'exact_mappings': ['legacy_nfo:lossyCompressionType'],
                                                                                       'meaning': 'nfo:lossyCompressionType',
                                                                                       'text': 'lossyCompressionType',
                                                                                       'title': 'lossyCompressionType'}}},
               'EncryptionStatusEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                         'value': 'https://w3id.org/semanticdesktop/nfo#EncryptionStatus'}},
                                        'description': 'Individuals of the class '
                                                       'EncryptionStatus.',
                                        'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                        'name': 'EncryptionStatusEnum',
                                        'permissible_values': {'decryptedStatus': {'description': 'The '
                                                                                                  'source '
                                                                                                  'gives '
                                                                                                  'no '
                                                                                                  'description.',
                                                                                   'exact_mappings': ['legacy_nfo:decryptedStatus'],
                                                                                   'meaning': 'nfo:decryptedStatus',
                                                                                   'text': 'decryptedStatus',
                                                                                   'title': 'DecryptedStatus'},
                                                               'encryptedStatus': {'description': 'The '
                                                                                                  'source '
                                                                                                  'gives '
                                                                                                  'no '
                                                                                                  'description.',
                                                                                   'exact_mappings': ['legacy_nfo:encryptedStatus'],
                                                                                   'meaning': 'nfo:encryptedStatus',
                                                                                   'text': 'encryptedStatus',
                                                                                   'title': 'EncryptedStatus'}}}},
     'id': 'https://w3id.org/semanticdesktop/nfo',
     'imports': ['linkml:types', 'base'],
     'license': 'BSD-style terms of the upstream LICENSE (upstream offers '
                'BSD-style or CC BY-SA 3.0): https://semanticdesktop.link/licence/',
     'metamodel_version': '1.12.0',
     'name': 'nfo',
     'prefixes': {'legacy_nfo': {'prefix_prefix': 'legacy_nfo',
                                 'prefix_reference': 'http://www.semanticdesktop.org/ontologies/2007/03/22/nfo#'},
                  'linkml': {'prefix_prefix': 'linkml',
                             'prefix_reference': 'https://w3id.org/linkml/'},
                  'nfo': {'prefix_prefix': 'nfo',
                          'prefix_reference': 'https://w3id.org/semanticdesktop/nfo#'}},
     'see_also': ['https://oscaf.sourceforge.net/nfo.html',
                  'https://semanticdesktop.link/original/oscaf/nfo.html'],
     'slots': {'aspectRatio': {'description': 'Visual content aspect ratio. (Width '
                                              'divided by Height)',
                               'domain': 'Visual',
                               'domain_of': ['Visual'],
                               'exact_mappings': ['legacy_nfo:aspectRatio'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                               'multivalued': False,
                               'name': 'aspectRatio',
                               'range': 'float',
                               'required': False,
                               'slot_uri': 'nfo:aspectRatio',
                               'title': 'aspectRatio'},
               'averageBitrate': {'description': 'The average overall bitrate of a '
                                                 'media container. (i.e. the size '
                                                 'of the piece of media in bits, '
                                                 "divided by it's duration "
                                                 'expressed in seconds).',
                                  'domain': 'Media',
                                  'domain_of': ['Media'],
                                  'exact_mappings': ['legacy_nfo:averageBitrate'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                  'is_a': 'rate',
                                  'multivalued': False,
                                  'name': 'averageBitrate',
                                  'range': 'float',
                                  'required': False,
                                  'slot_uri': 'nfo:averageBitrate',
                                  'title': 'averageBitrate'},
               'belongsToContainer': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                                      'value': 'https://w3id.org/semanticdesktop/nie#DataObject'}},
                                      'broad_mappings': ['https://w3id.org/semanticdesktop/nie#isPartOf'],
                                      'description': 'Models the containment '
                                                     'relations between Files and '
                                                     'Folders (or '
                                                     'CompressedFiles).',
                                      'exact_mappings': ['legacy_nfo:belongsToContainer'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                      'multivalued': True,
                                      'name': 'belongsToContainer',
                                      'range': 'DataContainer',
                                      'required': False,
                                      'slot_uri': 'nfo:belongsToContainer',
                                      'title': 'belongsToContainer'},
               'bitDepth': {'description': 'A common superproperty for all '
                                           'properties signifying the amount of '
                                           'bits for an atomic unit of data. '
                                           'Examples of subproperties may include '
                                           'bitsPerSample and bitsPerPixel',
                            'domain': 'Media',
                            'domain_of': ['Media'],
                            'exact_mappings': ['legacy_nfo:bitDepth'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                            'multivalued': False,
                            'name': 'bitDepth',
                            'range': 'string',
                            'required': False,
                            'slot_uri': 'nfo:bitDepth',
                            'title': 'bitDepth'},
               'bitrateType': {'description': 'The type of the bitrate. Examples '
                                              'may include CBR and VBR.',
                               'domain': 'Media',
                               'domain_of': ['Media'],
                               'exact_mappings': ['legacy_nfo:bitrateType'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                               'multivalued': False,
                               'name': 'bitrateType',
                               'range': 'string',
                               'required': False,
                               'slot_uri': 'nfo:bitrateType',
                               'title': 'bitrateType'},
               'bitsPerSample': {'description': 'Amount of bits in each audio '
                                                'sample.',
                                 'domain': 'Audio',
                                 'domain_of': ['Audio'],
                                 'exact_mappings': ['legacy_nfo:bitsPerSample'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                 'is_a': 'bitDepth',
                                 'multivalued': False,
                                 'name': 'bitsPerSample',
                                 'range': 'integer',
                                 'required': False,
                                 'slot_uri': 'nfo:bitsPerSample',
                                 'title': 'bitsPerSample'},
               'bookmarks': {'annotations': {'range_term': {'tag': 'range_term',
                                                            'value': 'https://w3id.org/semanticdesktop/nie#DataObject'}},
                             'broad_mappings': ['https://w3id.org/semanticdesktop/nie#links'],
                             'description': 'The address of the linked object. '
                                            'Usually a web URI.',
                             'domain': 'Bookmark',
                             'domain_of': ['Bookmark'],
                             'exact_mappings': ['legacy_nfo:bookmarks'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                             'multivalued': False,
                             'name': 'bookmarks',
                             'range': 'Resource',
                             'required': True,
                             'slot_uri': 'nfo:bookmarks',
                             'title': 'link'},
               'channels': {'description': 'Number of channels. This property is '
                                           'to be used directly if no detailed '
                                           'information is necessary. Otherwise '
                                           'use more detailed subproperties.',
                            'domain': 'Audio',
                            'domain_of': ['Audio'],
                            'exact_mappings': ['legacy_nfo:channels'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                            'multivalued': False,
                            'name': 'channels',
                            'range': 'integer',
                            'required': False,
                            'slot_uri': 'nfo:channels',
                            'title': 'channels'},
               'characterCount': {'description': 'The amount of characters in the '
                                                 'document.',
                                  'domain': 'TextDocument',
                                  'domain_of': ['TextDocument'],
                                  'exact_mappings': ['legacy_nfo:characterCount'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                  'multivalued': False,
                                  'name': 'characterCount',
                                  'range': 'integer',
                                  'required': False,
                                  'slot_uri': 'nfo:characterCount',
                                  'title': 'characterCount'},
               'characterPosition': {'description': 'Character position of the '
                                                    'bookmark.',
                                     'domain': 'Bookmark',
                                     'domain_of': ['Bookmark'],
                                     'exact_mappings': ['legacy_nfo:characterPosition'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                     'multivalued': False,
                                     'name': 'characterPosition',
                                     'range': 'integer',
                                     'required': False,
                                     'slot_uri': 'nfo:characterPosition',
                                     'title': 'characterPosition'},
               'codec': {'description': 'The name of the codec necessary to decode '
                                        'a piece of media.',
                         'domain': 'Media',
                         'domain_of': ['Media'],
                         'exact_mappings': ['legacy_nfo:codec'],
                         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                         'multivalued': True,
                         'name': 'codec',
                         'range': 'string',
                         'required': False,
                         'slot_uri': 'nfo:codec',
                         'title': 'codec'},
               'colorCount': {'description': 'The number of colors used/available '
                                             'in a raster image.',
                              'domain': 'RasterImage',
                              'domain_of': ['RasterImage'],
                              'exact_mappings': ['legacy_nfo:colorCount'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                              'multivalued': False,
                              'name': 'colorCount',
                              'range': 'integer',
                              'required': False,
                              'slot_uri': 'nfo:colorCount',
                              'title': 'color count'},
               'colorDepth': {'description': 'Amount of bits used to express the '
                                             'color of each pixel.',
                              'domain': 'Visual',
                              'domain_of': ['Visual'],
                              'exact_mappings': ['legacy_nfo:colorDepth'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                              'is_a': 'bitDepth',
                              'multivalued': False,
                              'name': 'colorDepth',
                              'range': 'integer',
                              'required': False,
                              'slot_uri': 'nfo:colorDepth',
                              'title': 'colorDepth'},
               'commentCharacterCount': {'description': 'The amount of character '
                                                        'in comments i.e. '
                                                        'characters ignored by the '
                                                        'compiler/interpreter.',
                                         'domain': 'SourceCode',
                                         'domain_of': ['SourceCode'],
                                         'exact_mappings': ['legacy_nfo:commentCharacterCount'],
                                         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                         'multivalued': False,
                                         'name': 'commentCharacterCount',
                                         'range': 'integer',
                                         'required': False,
                                         'slot_uri': 'nfo:commentCharacterCount',
                                         'title': 'commentCharacterCount'},
               'compressionType': {'description': 'The type of the compression. '
                                                  "Values include, 'lossy' and "
                                                  "'lossless'.",
                                   'domain': 'Media',
                                   'domain_of': ['Media'],
                                   'exact_mappings': ['legacy_nfo:compressionType'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                   'multivalued': False,
                                   'name': 'compressionType',
                                   'range': 'CompressionType',
                                   'required': False,
                                   'slot_uri': 'nfo:compressionType',
                                   'title': 'compressionType'},
               'conflicts': {'description': 'States that a piece of software is in '
                                            'conflict with another piece of '
                                            'software.',
                             'domain': 'Software',
                             'domain_of': ['Software'],
                             'exact_mappings': ['legacy_nfo:conflicts'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                             'multivalued': True,
                             'name': 'conflicts',
                             'range': 'Software',
                             'required': False,
                             'slot_uri': 'nfo:conflicts',
                             'title': 'conflicts'},
               'containsBookmark': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasLogicalPart'],
                                    'description': 'The folder contains a '
                                                   'bookmark.',
                                    'domain': 'BookmarkFolder',
                                    'domain_of': ['BookmarkFolder'],
                                    'exact_mappings': ['legacy_nfo:containsBookmark'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                    'multivalued': True,
                                    'name': 'containsBookmark',
                                    'range': 'Bookmark',
                                    'required': False,
                                    'slot_uri': 'nfo:containsBookmark',
                                    'title': 'contains bookmark'},
               'containsBookmarkFolder': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasLogicalPart'],
                                          'description': 'The folder contains a '
                                                         'bookmark folder.',
                                          'domain': 'BookmarkFolder',
                                          'domain_of': ['BookmarkFolder'],
                                          'exact_mappings': ['legacy_nfo:containsBookmarkFolder'],
                                          'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                          'multivalued': True,
                                          'name': 'containsBookmarkFolder',
                                          'range': 'BookmarkFolder',
                                          'required': False,
                                          'slot_uri': 'nfo:containsBookmarkFolder',
                                          'title': 'contains folder'},
               'count': {'description': 'A common superproperty for all properties '
                                        'signifying the amount of atomic media '
                                        'data units. Examples of subproperties may '
                                        'include sampleCount and frameCount.',
                         'domain': 'Media',
                         'domain_of': ['Media'],
                         'exact_mappings': ['legacy_nfo:count'],
                         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                         'multivalued': True,
                         'name': 'count',
                         'range': 'integer',
                         'required': False,
                         'slot_uri': 'nfo:count',
                         'title': 'count'},
               'definesClass': {'description': 'Name of a class defined in the '
                                               'source code file.',
                                'domain': 'SourceCode',
                                'domain_of': ['SourceCode'],
                                'exact_mappings': ['legacy_nfo:definesClass'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                'multivalued': True,
                                'name': 'definesClass',
                                'range': 'string',
                                'required': False,
                                'slot_uri': 'nfo:definesClass',
                                'title': 'definesClass'},
               'definesFunction': {'description': 'A name of a function/method '
                                                  'defined in the given source '
                                                  'code file.',
                                   'domain': 'SourceCode',
                                   'domain_of': ['SourceCode'],
                                   'exact_mappings': ['legacy_nfo:definesFunction'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                   'multivalued': True,
                                   'name': 'definesFunction',
                                   'range': 'string',
                                   'required': False,
                                   'slot_uri': 'nfo:definesFunction',
                                   'title': 'definesFunction'},
               'definesGlobalVariable': {'description': 'Name of a global variable '
                                                        'defined within the source '
                                                        'code file.',
                                         'domain': 'SourceCode',
                                         'domain_of': ['SourceCode'],
                                         'exact_mappings': ['legacy_nfo:definesGlobalVariable'],
                                         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                         'multivalued': True,
                                         'name': 'definesGlobalVariable',
                                         'range': 'string',
                                         'required': False,
                                         'slot_uri': 'nfo:definesGlobalVariable',
                                         'title': 'definesGlobalVariable'},
               'deletionDate': {'description': 'The date and time of the deletion.',
                                'domain': 'DeletedResource',
                                'domain_of': ['DeletedResource'],
                                'exact_mappings': ['legacy_nfo:deletionDate'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                'multivalued': False,
                                'name': 'deletionDate',
                                'range': 'datetime',
                                'required': False,
                                'slot_uri': 'nfo:deletionDate',
                                'title': 'deletionDate'},
               'depiction': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                             'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'}},
                             'description': 'Relates an information element to an '
                                            'image which depicts said element.',
                             'exact_mappings': ['legacy_nfo:depiction'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                             'inverse': 'depicts',
                             'multivalued': True,
                             'name': 'depiction',
                             'range': 'Image',
                             'required': False,
                             'slot_uri': 'nfo:depiction',
                             'title': 'depiction'},
               'depicts': {'description': 'Relates an image to the information '
                                          'elements it depicts.',
                           'domain': 'Image',
                           'domain_of': ['Image'],
                           'exact_mappings': ['legacy_nfo:depicts'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                           'inverse': 'depiction',
                           'multivalued': True,
                           'name': 'depicts',
                           'range': 'Resource',
                           'required': False,
                           'slot_uri': 'nfo:depicts',
                           'title': 'depicts'},
               'duration': {'description': 'Duration of a media piece.',
                            'domain': 'Media',
                            'domain_of': ['Media'],
                            'exact_mappings': ['legacy_nfo:duration'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                            'multivalued': False,
                            'name': 'duration',
                            'range': 'xsdDuration',
                            'required': False,
                            'slot_uri': 'nfo:duration',
                            'title': 'duration'},
               'encoding': {'description': 'The encoding used for the Embedded '
                                           'File. Examples might include BASE64 or '
                                           'UUEncode',
                            'domain': 'EmbeddedFileDataObject',
                            'domain_of': ['EmbeddedFileDataObject'],
                            'exact_mappings': ['legacy_nfo:encoding'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                            'multivalued': False,
                            'name': 'encoding',
                            'range': 'string',
                            'required': False,
                            'slot_uri': 'nfo:encoding',
                            'title': 'encoding'},
               'encryptionStatus': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                                    'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
                                    'description': 'The status of the encryption '
                                                   'of the InformationElement.',
                                    'exact_mappings': ['legacy_nfo:encryptionStatus'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                    'multivalued': False,
                                    'name': 'encryptionStatus',
                                    'range': 'EncryptionStatus',
                                    'required': False,
                                    'slot_uri': 'nfo:encryptionStatus',
                                    'title': 'encryptionStatus'},
               'fileCreated': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#created'],
                               'description': 'File creation date',
                               'domain': 'FileDataObject',
                               'domain_of': ['FileDataObject'],
                               'exact_mappings': ['legacy_nfo:fileCreated'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                               'multivalued': False,
                               'name': 'fileCreated',
                               'range': 'datetime',
                               'required': False,
                               'slot_uri': 'nfo:fileCreated',
                               'title': 'fileCreated'},
               'fileLastAccessed': {'broad_mappings': ['http://purl.org/dc/elements/1.1/date'],
                                    'description': 'Time when the file was last '
                                                   'accessed.',
                                    'domain': 'FileDataObject',
                                    'domain_of': ['FileDataObject'],
                                    'exact_mappings': ['legacy_nfo:fileLastAccessed'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                    'multivalued': False,
                                    'name': 'fileLastAccessed',
                                    'range': 'datetime',
                                    'required': False,
                                    'slot_uri': 'nfo:fileLastAccessed',
                                    'title': 'fileLastAccessed'},
               'fileLastModified': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#lastModified'],
                                    'deprecated': 'The source marks this term as '
                                                  'deprecated.',
                                    'description': 'last modification date',
                                    'domain': 'FileDataObject',
                                    'domain_of': ['FileDataObject'],
                                    'exact_mappings': ['legacy_nfo:fileLastModified'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                    'multivalued': True,
                                    'name': 'fileLastModified',
                                    'range': 'datetime',
                                    'required': False,
                                    'slot_uri': 'nfo:fileLastModified',
                                    'title': 'fileLastModified'},
               'fileName': {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#prefLabel'],
                            'description': 'Name of the file, together with the '
                                           'extension',
                            'domain': 'FileDataObject',
                            'domain_of': ['FileDataObject'],
                            'exact_mappings': ['legacy_nfo:fileName'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                            'multivalued': False,
                            'name': 'fileName',
                            'range': 'string',
                            'required': False,
                            'slot_uri': 'nfo:fileName',
                            'title': 'fileName'},
               'fileOwner': {'annotations': {'range_term': {'tag': 'range_term',
                                                            'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
                             'description': 'The owner of the file as defined by '
                                            'the file system access rights '
                                            'feature.',
                             'domain': 'FileDataObject',
                             'domain_of': ['FileDataObject'],
                             'exact_mappings': ['legacy_nfo:fileOwner'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                             'multivalued': False,
                             'name': 'fileOwner',
                             'range': 'Resource',
                             'required': False,
                             'slot_uri': 'nfo:fileOwner',
                             'title': 'fileOwner'},
               'fileSize': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#byteSize'],
                            'description': 'The size of the file in bytes. For '
                                           'compressed files it means the size of '
                                           'the packed file, not of the contents. '
                                           'For folders it means the aggregated '
                                           'size of all contained files and '
                                           'folders ',
                            'domain': 'FileDataObject',
                            'domain_of': ['FileDataObject'],
                            'exact_mappings': ['legacy_nfo:fileSize'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                            'multivalued': False,
                            'name': 'fileSize',
                            'range': 'integer',
                            'required': False,
                            'slot_uri': 'nfo:fileSize',
                            'title': 'fileSize'},
               'fileUrl': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#url'],
                           'deprecated': 'The source marks this term as '
                                         'deprecated.',
                           'description': 'URL of the file. It points at the '
                                          'location of the file. In cases where '
                                          'creating a simple file:// or http:// '
                                          'URL for a file is difficult (e.g. for '
                                          'files inside compressed archives) the '
                                          'applications are encouraged to use '
                                          'conventions defined by Apache Commons '
                                          'VFS Project at '
                                          'http://jakarta.apache.org/  commons/ '
                                          'vfs/ filesystems.html.',
                           'domain': 'FileDataObject',
                           'domain_of': ['FileDataObject'],
                           'exact_mappings': ['legacy_nfo:fileUrl'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                           'multivalued': True,
                           'name': 'fileUrl',
                           'range': 'Resource',
                           'required': False,
                           'slot_uri': 'nfo:fileUrl',
                           'title': 'fileUrl'},
               'filesystemType': {'description': 'Type of filesystem such as ext3 '
                                                 'and ntfs.',
                                  'domain': 'Filesystem',
                                  'domain_of': ['Filesystem'],
                                  'exact_mappings': ['legacy_nfo:filesystemType'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                  'multivalued': False,
                                  'name': 'filesystemType',
                                  'range': 'string',
                                  'required': False,
                                  'slot_uri': 'nfo:filesystemType',
                                  'title': 'filesystemType'},
               'fontFamily': {'description': 'The name of the font family.',
                              'domain': 'Font',
                              'domain_of': ['Font'],
                              'exact_mappings': ['legacy_nfo:fontFamily'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                              'multivalued': False,
                              'name': 'fontFamily',
                              'range': 'string',
                              'required': False,
                              'slot_uri': 'nfo:fontFamily',
                              'title': 'fontFamily'},
               'foundry': {'annotations': {'range_term': {'tag': 'range_term',
                                                          'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
                           'broad_mappings': ['https://w3id.org/semanticdesktop/nco#creator'],
                           'description': 'The foundry, the organization that '
                                          'created the font.',
                           'domain': 'Font',
                           'domain_of': ['Font'],
                           'exact_mappings': ['legacy_nfo:foundry'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                           'multivalued': False,
                           'name': 'foundry',
                           'range': 'Resource',
                           'required': False,
                           'slot_uri': 'nfo:foundry',
                           'title': 'foundry'},
               'frameCount': {'description': 'The amount of frames in a video '
                                             'sequence.',
                              'domain': 'Video',
                              'domain_of': ['Video'],
                              'exact_mappings': ['legacy_nfo:frameCount'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                              'is_a': 'count',
                              'multivalued': False,
                              'name': 'frameCount',
                              'range': 'integer',
                              'required': False,
                              'slot_uri': 'nfo:frameCount',
                              'title': 'frameCount'},
               'frameRate': {'description': 'Amount of video frames per second.',
                             'domain': 'Video',
                             'domain_of': ['Video'],
                             'exact_mappings': ['legacy_nfo:frameRate'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                             'is_a': 'rate',
                             'multivalued': False,
                             'name': 'frameRate',
                             'range': 'float',
                             'required': False,
                             'slot_uri': 'nfo:frameRate',
                             'title': 'frameRate'},
               'freeSpace': {'description': 'Unoccupied storage space of the '
                                            'filesystem.',
                             'domain': 'Filesystem',
                             'domain_of': ['Filesystem'],
                             'exact_mappings': ['legacy_nfo:freeSpace'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                             'multivalued': False,
                             'name': 'freeSpace',
                             'range': 'integer',
                             'required': False,
                             'slot_uri': 'nfo:freeSpace',
                             'title': 'freeSpace'},
               'frontChannels': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                     'value': 'false'}},
                                 'description': 'Number of front channels.',
                                 'exact_mappings': ['legacy_nfo:frontChannels'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                 'is_a': 'channels',
                                 'multivalued': False,
                                 'name': 'frontChannels',
                                 'range': 'integer',
                                 'required': False,
                                 'slot_uri': 'nfo:frontChannels',
                                 'title': 'frontChannels'},
               'hasHash': {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                                    'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'},
                                           'userVisible': {'tag': 'userVisible',
                                                           'value': 'false'}},
                           'description': "Links the file with it's hash value.",
                           'domain': 'FileDataObject',
                           'domain_of': ['FileDataObject'],
                           'exact_mappings': ['legacy_nfo:hasHash'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                           'multivalued': True,
                           'name': 'hasHash',
                           'range': 'FileHash',
                           'required': False,
                           'slot_uri': 'nfo:hasHash',
                           'title': 'hasHash'},
               'hasMediaFileListEntry': {'description': 'This property is intended '
                                                        'to point to an RDF list '
                                                        'of MediaFiles.',
                                         'domain': 'MediaList',
                                         'domain_of': ['MediaList'],
                                         'exact_mappings': ['legacy_nfo:hasMediaFileListEntry'],
                                         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                         'multivalued': True,
                                         'name': 'hasMediaFileListEntry',
                                         'range': 'MediaFileListEntry',
                                         'required': False,
                                         'slot_uri': 'nfo:hasMediaFileListEntry',
                                         'title': 'hasMediaFileListEntry'},
               'hasMediaStream': {'annotations': {'range_term': {'tag': 'range_term',
                                                                 'value': 'https://w3id.org/semanticdesktop/nie#DataObject'}},
                                  'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasPart'],
                                  'description': 'Connects a media container with '
                                                 'a single media stream contained '
                                                 'within.',
                                  'domain': 'Media',
                                  'domain_of': ['Media'],
                                  'exact_mappings': ['legacy_nfo:hasMediaStream'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                  'multivalued': True,
                                  'name': 'hasMediaStream',
                                  'range': 'Resource',
                                  'required': False,
                                  'slot_uri': 'nfo:hasMediaStream',
                                  'title': 'hasMediaStream'},
               'hashAlgorithm': {'description': 'Name of the algorithm used to '
                                                'compute the hash value. Examples '
                                                'might include CRC32, MD5, SHA, '
                                                'TTH etc.',
                                 'domain': 'FileHash',
                                 'domain_of': ['FileHash'],
                                 'exact_mappings': ['legacy_nfo:hashAlgorithm'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                 'multivalued': False,
                                 'name': 'hashAlgorithm',
                                 'range': 'string',
                                 'required': False,
                                 'slot_uri': 'nfo:hashAlgorithm',
                                 'title': 'hashAlgorithm'},
               'hashValue': {'description': 'The actual value of the hash.',
                             'domain': 'FileHash',
                             'domain_of': ['FileHash'],
                             'exact_mappings': ['legacy_nfo:hashValue'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                             'multivalued': False,
                             'name': 'hashValue',
                             'range': 'string',
                             'required': True,
                             'slot_uri': 'nfo:hashValue',
                             'title': 'hashValue'},
               'height': {'description': 'Visual content height in pixels.',
                          'domain': 'Visual',
                          'domain_of': ['Visual'],
                          'exact_mappings': ['legacy_nfo:height'],
                          'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                          'multivalued': False,
                          'name': 'height',
                          'range': 'integer',
                          'required': False,
                          'slot_uri': 'nfo:height',
                          'title': 'height'},
               'horizontalResolution': {'description': 'Horizontal resolution of '
                                                       'an image (if printed). '
                                                       'Expressed in DPI.',
                                        'domain': 'Image',
                                        'domain_of': ['Image'],
                                        'exact_mappings': ['legacy_nfo:horizontalResolution'],
                                        'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                        'multivalued': False,
                                        'name': 'horizontalResolution',
                                        'range': 'integer',
                                        'required': False,
                                        'slot_uri': 'nfo:horizontalResolution',
                                        'title': 'horizontalResolution'},
               'interlaceMode': {'description': 'True if the image is interlaced, '
                                                'false if not.',
                                 'domain': 'Visual',
                                 'domain_of': ['Visual'],
                                 'exact_mappings': ['legacy_nfo:interlaceMode'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                 'multivalued': False,
                                 'name': 'interlaceMode',
                                 'range': 'boolean',
                                 'required': False,
                                 'slot_uri': 'nfo:interlaceMode',
                                 'title': 'interlaceMode'},
               'isPasswordProtected': {'description': 'States if a given resource '
                                                      'is password-protected.',
                                       'domain': 'ArchiveItem',
                                       'domain_of': ['ArchiveItem'],
                                       'exact_mappings': ['legacy_nfo:isPasswordProtected'],
                                       'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                       'multivalued': False,
                                       'name': 'isPasswordProtected',
                                       'range': 'boolean',
                                       'required': False,
                                       'slot_uri': 'nfo:isPasswordProtected',
                                       'title': 'isPasswordProtected'},
               'lfeChannels': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                   'value': 'false'}},
                               'description': 'Number of Low Frequency Expansion '
                                              '(subwoofer) channels.',
                               'exact_mappings': ['legacy_nfo:lfeChannels'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                               'is_a': 'channels',
                               'multivalued': False,
                               'name': 'lfeChannels',
                               'range': 'integer',
                               'required': False,
                               'slot_uri': 'nfo:lfeChannels',
                               'title': 'lfeChannels'},
               'lineCount': {'description': 'The amount of lines in a text '
                                            'document',
                             'domain': 'TextDocument',
                             'domain_of': ['TextDocument'],
                             'exact_mappings': ['legacy_nfo:lineCount'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                             'multivalued': False,
                             'name': 'lineCount',
                             'range': 'integer',
                             'required': False,
                             'slot_uri': 'nfo:lineCount',
                             'title': 'lineCount'},
               'occupiedSpace': {'description': 'Occupied storage space of the '
                                                'filesystem.',
                                 'domain': 'Filesystem',
                                 'domain_of': ['Filesystem'],
                                 'exact_mappings': ['legacy_nfo:occupiedSpace'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                 'multivalued': False,
                                 'name': 'occupiedSpace',
                                 'range': 'integer',
                                 'required': False,
                                 'slot_uri': 'nfo:occupiedSpace',
                                 'title': 'occupiedSpace'},
               'originalLocation': {'description': 'The original location of the '
                                                   'deleted resource.',
                                    'domain': 'DeletedResource',
                                    'domain_of': ['DeletedResource'],
                                    'exact_mappings': ['legacy_nfo:originalLocation'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                    'multivalued': False,
                                    'name': 'originalLocation',
                                    'range': 'string',
                                    'required': False,
                                    'slot_uri': 'nfo:originalLocation',
                                    'title': 'originalLocation'},
               'pageCount': {'description': 'Number of pages.',
                             'domain': 'PaginatedTextDocument',
                             'domain_of': ['PaginatedTextDocument'],
                             'exact_mappings': ['legacy_nfo:pageCount'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                             'multivalued': False,
                             'name': 'pageCount',
                             'range': 'integer',
                             'required': False,
                             'slot_uri': 'nfo:pageCount',
                             'title': 'pageCount'},
               'pageNumber': {'description': 'Page linked by the bookmark.',
                              'domain': 'Bookmark',
                              'domain_of': ['Bookmark'],
                              'exact_mappings': ['legacy_nfo:pageNumber'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                              'multivalued': False,
                              'name': 'pageNumber',
                              'range': 'integer',
                              'required': False,
                              'slot_uri': 'nfo:pageNumber',
                              'title': 'pageNumber'},
               'paletteSize': {'description': 'The number of colors defined in '
                                              'palette of the raster image.',
                               'domain': 'RasterImage',
                               'domain_of': ['RasterImage'],
                               'exact_mappings': ['legacy_nfo:paletteSize'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                               'multivalued': False,
                               'name': 'paletteSize',
                               'range': 'integer',
                               'required': False,
                               'slot_uri': 'nfo:paletteSize',
                               'title': 'palette size'},
               'permissions': {'description': 'A string containing the permissions '
                                              'of a file. A feature common in many '
                                              'UNIX-like operating systems.',
                               'domain': 'FileDataObject',
                               'domain_of': ['FileDataObject'],
                               'exact_mappings': ['legacy_nfo:permissions'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                               'multivalued': False,
                               'name': 'permissions',
                               'range': 'string',
                               'required': False,
                               'slot_uri': 'nfo:permissions',
                               'title': 'permissions'},
               'programmingLanguage': {'description': 'Indicates the name of the '
                                                      'programming language this '
                                                      'source code file is written '
                                                      'in. Examples might include '
                                                      "'C', 'C++', 'Java' etc.",
                                       'domain': 'SourceCode',
                                       'domain_of': ['SourceCode'],
                                       'exact_mappings': ['legacy_nfo:programmingLanguage'],
                                       'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                       'multivalued': True,
                                       'name': 'programmingLanguage',
                                       'range': 'string',
                                       'required': False,
                                       'slot_uri': 'nfo:programmingLanguage',
                                       'title': 'programmingLanguage'},
               'rate': {'description': 'A common superproperty for all properties '
                                       'specifying the media rate. Examples of '
                                       'subproperties may include frameRate for '
                                       'video and sampleRate for audio. This '
                                       'property is expressed in units per second.',
                        'domain': 'Media',
                        'domain_of': ['Media'],
                        'exact_mappings': ['legacy_nfo:rate'],
                        'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                        'multivalued': True,
                        'name': 'rate',
                        'range': 'float',
                        'required': False,
                        'slot_uri': 'nfo:rate',
                        'title': 'rate'},
               'rearChannels': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                    'value': 'false'}},
                                'description': 'Number of rear channels.',
                                'exact_mappings': ['legacy_nfo:rearChannels'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                'is_a': 'channels',
                                'multivalued': False,
                                'name': 'rearChannels',
                                'range': 'integer',
                                'required': False,
                                'slot_uri': 'nfo:rearChannels',
                                'title': 'rearChannels'},
               'sampleCount': {'description': 'The amount of samples in an audio '
                                              'clip.',
                               'domain': 'Audio',
                               'domain_of': ['Audio'],
                               'exact_mappings': ['legacy_nfo:sampleCount'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                               'is_a': 'count',
                               'multivalued': False,
                               'name': 'sampleCount',
                               'range': 'integer',
                               'required': False,
                               'slot_uri': 'nfo:sampleCount',
                               'title': 'sampleCount'},
               'sampleRate': {'description': 'The amount of audio samples per '
                                             'second.',
                              'domain': 'Audio',
                              'domain_of': ['Audio'],
                              'exact_mappings': ['legacy_nfo:sampleRate'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                              'is_a': 'rate',
                              'multivalued': False,
                              'name': 'sampleRate',
                              'range': 'float',
                              'required': False,
                              'slot_uri': 'nfo:sampleRate',
                              'title': 'sampleRate'},
               'sideChannels': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                    'value': 'false'}},
                                'description': 'Number of side channels',
                                'exact_mappings': ['legacy_nfo:sideChannels'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                'is_a': 'channels',
                                'multivalued': False,
                                'name': 'sideChannels',
                                'range': 'integer',
                                'required': False,
                                'slot_uri': 'nfo:sideChannels',
                                'title': 'sideChannels'},
               'streamPosition': {'description': 'Stream position of the bookmark, '
                                                 'suitable for e.g. audio books. '
                                                 'Expressed in milliseconds',
                                  'domain': 'Bookmark',
                                  'domain_of': ['Bookmark'],
                                  'exact_mappings': ['legacy_nfo:streamPosition'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                  'multivalued': False,
                                  'name': 'streamPosition',
                                  'range': 'integer',
                                  'required': False,
                                  'slot_uri': 'nfo:streamPosition',
                                  'title': 'streamPosition'},
               'supercedes': {'description': 'States that a piece of software '
                                             'supercedes another piece of '
                                             'software.',
                              'domain': 'Software',
                              'domain_of': ['Software'],
                              'exact_mappings': ['legacy_nfo:supercedes'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                              'multivalued': True,
                              'name': 'supercedes',
                              'range': 'Software',
                              'required': False,
                              'slot_uri': 'nfo:supercedes',
                              'title': 'supercedes'},
               'totalSpace': {'description': 'Total storage space of the '
                                             'filesystem, which can be different '
                                             'from nie:contentSize because the '
                                             'latter includes filesystem format '
                                             'overhead.',
                              'domain': 'Filesystem',
                              'domain_of': ['Filesystem'],
                              'exact_mappings': ['legacy_nfo:totalSpace'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                              'multivalued': False,
                              'name': 'totalSpace',
                              'range': 'integer',
                              'required': False,
                              'slot_uri': 'nfo:totalSpace',
                              'title': 'totalSpace'},
               'uncompressedSize': {'description': 'Uncompressed size of the '
                                                   'content of a compressed file.',
                                    'domain': 'Archive',
                                    'domain_of': ['Archive'],
                                    'exact_mappings': ['legacy_nfo:uncompressedSize'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                    'multivalued': False,
                                    'name': 'uncompressedSize',
                                    'range': 'integer',
                                    'required': False,
                                    'slot_uri': 'nfo:uncompressedSize',
                                    'title': 'uncompressedSize'},
               'uuid': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#identifier'],
                        'description': 'Universally unique identifier of the '
                                       'filesystem. In the future, this property '
                                       'may have its parent changed to a more '
                                       'generic class.',
                        'domain': 'Filesystem',
                        'domain_of': ['Filesystem'],
                        'exact_mappings': ['legacy_nfo:uuid'],
                        'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                        'multivalued': True,
                        'name': 'uuid',
                        'range': 'string',
                        'required': False,
                        'slot_uri': 'nfo:uuid',
                        'title': 'uuid'},
               'verticalResolution': {'description': 'Vertical resolution of an '
                                                     'Image (if printed). '
                                                     'Expressed in DPI',
                                      'domain': 'Image',
                                      'domain_of': ['Image'],
                                      'exact_mappings': ['legacy_nfo:verticalResolution'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                                      'multivalued': False,
                                      'name': 'verticalResolution',
                                      'range': 'integer',
                                      'required': False,
                                      'slot_uri': 'nfo:verticalResolution',
                                      'title': 'verticalResolution'},
               'width': {'description': 'Visual content width in pixels.',
                         'domain': 'Visual',
                         'domain_of': ['Visual'],
                         'exact_mappings': ['legacy_nfo:width'],
                         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                         'multivalued': False,
                         'name': 'width',
                         'range': 'integer',
                         'required': False,
                         'slot_uri': 'nfo:width',
                         'title': 'width'},
               'wordCount': {'description': 'The amount of words in a text '
                                            'document.',
                             'domain': 'TextDocument',
                             'domain_of': ['TextDocument'],
                             'exact_mappings': ['legacy_nfo:wordCount'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nfo',
                             'multivalued': False,
                             'name': 'wordCount',
                             'range': 'integer',
                             'required': False,
                             'slot_uri': 'nfo:wordCount',
                             'title': 'wordCount'}},
     'source': 'https://sources.debian.org/data/main/s/shared-desktop-ontologies/0.11.0-1/nfo/nfo.trig.in',
     'source_file': 'src/semanticdesktop/schema/nfo.yaml',
     'title': 'NFO vocabulary',
     'version': '0.1.0'} )

class CompressionTypeEnum(str, Enum):
    """
    Individuals of the class CompressionType.
    """
    losslessCompressionType = "losslessCompressionType"
    """
    The source gives no description.
    """
    lossyCompressionType = "lossyCompressionType"
    """
    The source gives no description.
    """


class EncryptionStatusEnum(str, Enum):
    """
    Individuals of the class EncryptionStatus.
    """
    DecryptedStatus = "decryptedStatus"
    """
    The source gives no description.
    """
    EncryptedStatus = "encryptedStatus"
    """
    The source gives no description.
    """



class Resource(ConfiguredBaseModel):
    """
    Anything that has an identifier; the root of every module.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'rdfs:Resource',
         'description': 'Anything that has an identifier; the root of every module.',
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'name': 'Resource',
         'slots': ['id'],
         'tree_root': True})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Resource',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Bookmark(Resource):
    """
    A bookmark of a webbrowser. Use nie:title for the name/label, nie:contentCreated to represent the date when the user added the bookmark, and nie:contentLastModified for modifications. nfo:bookmarks to store the link.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
         'class_uri': 'nfo:Bookmark',
         'description': 'A bookmark of a webbrowser. Use nie:title for the name/label, '
                        'nie:contentCreated to represent the date when the user added '
                        'the bookmark, and nie:contentLastModified for modifications. '
                        'nfo:bookmarks to store the link.',
         'exact_mappings': ['legacy_nfo:Bookmark'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Resource',
         'name': 'Bookmark',
         'slots': ['bookmarks', 'characterPosition', 'pageNumber', 'streamPosition'],
         'title': 'Bookmark'})

    bookmarks: str = Field(default=..., title="link", description="""The address of the linked object. Usually a web URI.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#DataObject'}},
         'broad_mappings': ['https://w3id.org/semanticdesktop/nie#links'],
         'description': 'The address of the linked object. Usually a web URI.',
         'domain': 'Bookmark',
         'domain_of': ['Bookmark'],
         'exact_mappings': ['legacy_nfo:bookmarks'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'bookmarks',
         'owner': 'Bookmark',
         'range': 'Resource',
         'required': True,
         'slot_uri': 'nfo:bookmarks',
         'title': 'link'} })
    characterPosition: Optional[int] = Field(default=None, title="characterPosition", description="""Character position of the bookmark.""", json_schema_extra = { "linkml_meta": {'description': 'Character position of the bookmark.',
         'domain': 'Bookmark',
         'domain_of': ['Bookmark'],
         'exact_mappings': ['legacy_nfo:characterPosition'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'characterPosition',
         'owner': 'Bookmark',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:characterPosition',
         'title': 'characterPosition'} })
    pageNumber: Optional[int] = Field(default=None, title="pageNumber", description="""Page linked by the bookmark.""", json_schema_extra = { "linkml_meta": {'description': 'Page linked by the bookmark.',
         'domain': 'Bookmark',
         'domain_of': ['Bookmark'],
         'exact_mappings': ['legacy_nfo:pageNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'pageNumber',
         'owner': 'Bookmark',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:pageNumber',
         'title': 'pageNumber'} })
    streamPosition: Optional[int] = Field(default=None, title="streamPosition", description="""Stream position of the bookmark, suitable for e.g. audio books. Expressed in milliseconds""", json_schema_extra = { "linkml_meta": {'description': 'Stream position of the bookmark, suitable for e.g. audio '
                        'books. Expressed in milliseconds',
         'domain': 'Bookmark',
         'domain_of': ['Bookmark'],
         'exact_mappings': ['legacy_nfo:streamPosition'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'streamPosition',
         'owner': 'Bookmark',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:streamPosition',
         'title': 'streamPosition'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Bookmark',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class BookmarkFolder(Resource):
    """
    A folder with bookmarks of a webbrowser. Use nfo:containsBookmark to relate Bookmarks. Folders can contain subfolders, use containsBookmarkFolder to relate them.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
         'class_uri': 'nfo:BookmarkFolder',
         'description': 'A folder with bookmarks of a webbrowser. Use '
                        'nfo:containsBookmark to relate Bookmarks. Folders can contain '
                        'subfolders, use containsBookmarkFolder to relate them.',
         'exact_mappings': ['legacy_nfo:BookmarkFolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Resource',
         'name': 'BookmarkFolder',
         'slots': ['containsBookmark', 'containsBookmarkFolder'],
         'title': 'Bookmark Folder'})

    containsBookmark: Optional[list[str]] = Field(default=None, title="contains bookmark", description="""The folder contains a bookmark.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasLogicalPart'],
         'description': 'The folder contains a bookmark.',
         'domain': 'BookmarkFolder',
         'domain_of': ['BookmarkFolder'],
         'exact_mappings': ['legacy_nfo:containsBookmark'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'containsBookmark',
         'owner': 'BookmarkFolder',
         'range': 'Bookmark',
         'required': False,
         'slot_uri': 'nfo:containsBookmark',
         'title': 'contains bookmark'} })
    containsBookmarkFolder: Optional[list[str]] = Field(default=None, title="contains folder", description="""The folder contains a bookmark folder.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasLogicalPart'],
         'description': 'The folder contains a bookmark folder.',
         'domain': 'BookmarkFolder',
         'domain_of': ['BookmarkFolder'],
         'exact_mappings': ['legacy_nfo:containsBookmarkFolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'containsBookmarkFolder',
         'owner': 'BookmarkFolder',
         'range': 'BookmarkFolder',
         'required': False,
         'slot_uri': 'nfo:containsBookmarkFolder',
         'title': 'contains folder'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'BookmarkFolder',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class CompressionType(Resource):
    """
    Type of compression. Instances of this class represent the limited set of values allowed for the nfo:compressionType property.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:CompressionType',
         'description': 'Type of compression. Instances of this class represent the '
                        'limited set of values allowed for the nfo:compressionType '
                        'property.',
         'exact_mappings': ['legacy_nfo:CompressionType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Resource',
         'name': 'CompressionType',
         'title': 'CompressionType'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'CompressionType',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class DataContainer(Resource):
    """
    A superclass for all entities, whose primary purpose is to serve as containers for other data object. They usually don't have any \"meaning\" by themselves. Examples include folders, archives and optical disc images.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
         'class_uri': 'nfo:DataContainer',
         'description': 'A superclass for all entities, whose primary purpose is to '
                        "serve as containers for other data object. They usually don't "
                        'have any "meaning" by themselves. Examples include folders, '
                        'archives and optical disc images.',
         'exact_mappings': ['legacy_nfo:DataContainer'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Resource',
         'name': 'DataContainer',
         'title': 'DataContainer'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'DataContainer',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Archive(DataContainer):
    """
    A compressed file. May contain other files or folder inside. 
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:Archive',
         'description': 'A compressed file. May contain other files or folder inside. ',
         'exact_mappings': ['legacy_nfo:Archive'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'DataContainer',
         'name': 'Archive',
         'slots': ['uncompressedSize'],
         'title': 'Archive'})

    uncompressedSize: Optional[int] = Field(default=None, title="uncompressedSize", description="""Uncompressed size of the content of a compressed file.""", json_schema_extra = { "linkml_meta": {'description': 'Uncompressed size of the content of a compressed file.',
         'domain': 'Archive',
         'domain_of': ['Archive'],
         'exact_mappings': ['legacy_nfo:uncompressedSize'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'uncompressedSize',
         'owner': 'Archive',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:uncompressedSize',
         'title': 'uncompressedSize'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Archive',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Document(Resource):
    """
    A generic document. A common superclass for all documents on the desktop.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
         'class_uri': 'nfo:Document',
         'description': 'A generic document. A common superclass for all documents on '
                        'the desktop.',
         'exact_mappings': ['legacy_nfo:Document'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Resource',
         'name': 'Document',
         'title': 'Document'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Document',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class EncryptionStatus(Resource):
    """
    The status of the encryption of an InformationElement. nfo:encryptedStatus means that the InformationElement has been encrypted and couldn't be decrypted by the extraction software, thus no content is available. nfo:decryptedStatus means that decryption was successfull and the content is available.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:EncryptionStatus',
         'description': 'The status of the encryption of an InformationElement. '
                        'nfo:encryptedStatus means that the InformationElement has '
                        "been encrypted and couldn't be decrypted by the extraction "
                        'software, thus no content is available. nfo:decryptedStatus '
                        'means that decryption was successfull and the content is '
                        'available.',
         'exact_mappings': ['legacy_nfo:EncryptionStatus'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Resource',
         'name': 'EncryptionStatus',
         'title': 'EncryptionStatus'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'EncryptionStatus',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Executable(Resource):
    """
    An executable file.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
         'class_uri': 'nfo:Executable',
         'description': 'An executable file.',
         'exact_mappings': ['legacy_nfo:Executable'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Resource',
         'name': 'Executable',
         'title': 'Executable'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Executable',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class FileDataObject(Resource):
    """
    A resource containing a finite sequence of bytes with arbitrary information, that is available to a computer program and is usually based on some kind of durable storage. A file is durable in the sense that it remains available for programs to use after the current program has finished.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nie#DataObject'],
         'class_uri': 'nfo:FileDataObject',
         'description': 'A resource containing a finite sequence of bytes with '
                        'arbitrary information, that is available to a computer '
                        'program and is usually based on some kind of durable storage. '
                        'A file is durable in the sense that it remains available for '
                        'programs to use after the current program has finished.',
         'exact_mappings': ['legacy_nfo:FileDataObject'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Resource',
         'name': 'FileDataObject',
         'slots': ['fileCreated',
                   'fileLastAccessed',
                   'fileLastModified',
                   'fileName',
                   'fileOwner',
                   'fileSize',
                   'fileUrl',
                   'hasHash',
                   'permissions'],
         'title': 'file'})

    fileCreated: Optional[datetime ] = Field(default=None, title="fileCreated", description="""File creation date""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#created'],
         'description': 'File creation date',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileCreated'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileCreated',
         'owner': 'FileDataObject',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nfo:fileCreated',
         'title': 'fileCreated'} })
    fileLastAccessed: Optional[datetime ] = Field(default=None, title="fileLastAccessed", description="""Time when the file was last accessed.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/date'],
         'description': 'Time when the file was last accessed.',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileLastAccessed'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileLastAccessed',
         'owner': 'FileDataObject',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nfo:fileLastAccessed',
         'title': 'fileLastAccessed'} })
    fileLastModified: Optional[list[datetime ]] = Field(default=None, title="fileLastModified", description="""last modification date""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#lastModified'],
         'deprecated': 'The source marks this term as deprecated.',
         'description': 'last modification date',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileLastModified'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'fileLastModified',
         'owner': 'FileDataObject',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nfo:fileLastModified',
         'title': 'fileLastModified'} })
    fileName: Optional[str] = Field(default=None, title="fileName", description="""Name of the file, together with the extension""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#prefLabel'],
         'description': 'Name of the file, together with the extension',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileName'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileName',
         'owner': 'FileDataObject',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:fileName',
         'title': 'fileName'} })
    fileOwner: Optional[str] = Field(default=None, title="fileOwner", description="""The owner of the file as defined by the file system access rights feature.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'description': 'The owner of the file as defined by the file system access '
                        'rights feature.',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileOwner'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileOwner',
         'owner': 'FileDataObject',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nfo:fileOwner',
         'title': 'fileOwner'} })
    fileSize: Optional[int] = Field(default=None, title="fileSize", description="""The size of the file in bytes. For compressed files it means the size of the packed file, not of the contents. For folders it means the aggregated size of all contained files and folders """, json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#byteSize'],
         'description': 'The size of the file in bytes. For compressed files it means '
                        'the size of the packed file, not of the contents. For folders '
                        'it means the aggregated size of all contained files and '
                        'folders ',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileSize'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileSize',
         'owner': 'FileDataObject',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:fileSize',
         'title': 'fileSize'} })
    fileUrl: Optional[list[str]] = Field(default=None, title="fileUrl", description="""URL of the file. It points at the location of the file. In cases where creating a simple file:// or http:// URL for a file is difficult (e.g. for files inside compressed archives) the applications are encouraged to use conventions defined by Apache Commons VFS Project at http://jakarta.apache.org/  commons/ vfs/ filesystems.html.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#url'],
         'deprecated': 'The source marks this term as deprecated.',
         'description': 'URL of the file. It points at the location of the file. In '
                        'cases where creating a simple file:// or http:// URL for a '
                        'file is difficult (e.g. for files inside compressed archives) '
                        'the applications are encouraged to use conventions defined by '
                        'Apache Commons VFS Project at http://jakarta.apache.org/  '
                        'commons/ vfs/ filesystems.html.',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileUrl'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'fileUrl',
         'owner': 'FileDataObject',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nfo:fileUrl',
         'title': 'fileUrl'} })
    hasHash: Optional[list[str]] = Field(default=None, title="hasHash", description="""Links the file with it's hash value.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'},
                         'userVisible': {'tag': 'userVisible', 'value': 'false'}},
         'description': "Links the file with it's hash value.",
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:hasHash'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'hasHash',
         'owner': 'FileDataObject',
         'range': 'FileHash',
         'required': False,
         'slot_uri': 'nfo:hasHash',
         'title': 'hasHash'} })
    permissions: Optional[str] = Field(default=None, title="permissions", description="""A string containing the permissions of a file. A feature common in many UNIX-like operating systems.""", json_schema_extra = { "linkml_meta": {'description': 'A string containing the permissions of a file. A feature '
                        'common in many UNIX-like operating systems.',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:permissions'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'permissions',
         'owner': 'FileDataObject',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:permissions',
         'title': 'permissions'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'FileDataObject',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class DeletedResource(FileDataObject):
    """
    A file entity that has been deleted from the original source. Usually such entities are stored within various kinds of 'Trash' or 'Recycle Bin' folders.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:DeletedResource',
         'description': 'A file entity that has been deleted from the original source. '
                        'Usually such entities are stored within various kinds of '
                        "'Trash' or 'Recycle Bin' folders.",
         'exact_mappings': ['legacy_nfo:DeletedResource'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'FileDataObject',
         'name': 'DeletedResource',
         'slots': ['deletionDate', 'originalLocation'],
         'title': 'DeletedResource'})

    deletionDate: Optional[datetime ] = Field(default=None, title="deletionDate", description="""The date and time of the deletion.""", json_schema_extra = { "linkml_meta": {'description': 'The date and time of the deletion.',
         'domain': 'DeletedResource',
         'domain_of': ['DeletedResource'],
         'exact_mappings': ['legacy_nfo:deletionDate'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'deletionDate',
         'owner': 'DeletedResource',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nfo:deletionDate',
         'title': 'deletionDate'} })
    originalLocation: Optional[str] = Field(default=None, title="originalLocation", description="""The original location of the deleted resource.""", json_schema_extra = { "linkml_meta": {'description': 'The original location of the deleted resource.',
         'domain': 'DeletedResource',
         'domain_of': ['DeletedResource'],
         'exact_mappings': ['legacy_nfo:originalLocation'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'originalLocation',
         'owner': 'DeletedResource',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:originalLocation',
         'title': 'originalLocation'} })
    fileCreated: Optional[datetime ] = Field(default=None, title="fileCreated", description="""File creation date""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#created'],
         'description': 'File creation date',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileCreated'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileCreated',
         'owner': 'DeletedResource',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nfo:fileCreated',
         'title': 'fileCreated'} })
    fileLastAccessed: Optional[datetime ] = Field(default=None, title="fileLastAccessed", description="""Time when the file was last accessed.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/date'],
         'description': 'Time when the file was last accessed.',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileLastAccessed'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileLastAccessed',
         'owner': 'DeletedResource',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nfo:fileLastAccessed',
         'title': 'fileLastAccessed'} })
    fileLastModified: Optional[list[datetime ]] = Field(default=None, title="fileLastModified", description="""last modification date""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#lastModified'],
         'deprecated': 'The source marks this term as deprecated.',
         'description': 'last modification date',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileLastModified'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'fileLastModified',
         'owner': 'DeletedResource',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nfo:fileLastModified',
         'title': 'fileLastModified'} })
    fileName: Optional[str] = Field(default=None, title="fileName", description="""Name of the file, together with the extension""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#prefLabel'],
         'description': 'Name of the file, together with the extension',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileName'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileName',
         'owner': 'DeletedResource',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:fileName',
         'title': 'fileName'} })
    fileOwner: Optional[str] = Field(default=None, title="fileOwner", description="""The owner of the file as defined by the file system access rights feature.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'description': 'The owner of the file as defined by the file system access '
                        'rights feature.',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileOwner'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileOwner',
         'owner': 'DeletedResource',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nfo:fileOwner',
         'title': 'fileOwner'} })
    fileSize: Optional[int] = Field(default=None, title="fileSize", description="""The size of the file in bytes. For compressed files it means the size of the packed file, not of the contents. For folders it means the aggregated size of all contained files and folders """, json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#byteSize'],
         'description': 'The size of the file in bytes. For compressed files it means '
                        'the size of the packed file, not of the contents. For folders '
                        'it means the aggregated size of all contained files and '
                        'folders ',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileSize'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileSize',
         'owner': 'DeletedResource',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:fileSize',
         'title': 'fileSize'} })
    fileUrl: Optional[list[str]] = Field(default=None, title="fileUrl", description="""URL of the file. It points at the location of the file. In cases where creating a simple file:// or http:// URL for a file is difficult (e.g. for files inside compressed archives) the applications are encouraged to use conventions defined by Apache Commons VFS Project at http://jakarta.apache.org/  commons/ vfs/ filesystems.html.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#url'],
         'deprecated': 'The source marks this term as deprecated.',
         'description': 'URL of the file. It points at the location of the file. In '
                        'cases where creating a simple file:// or http:// URL for a '
                        'file is difficult (e.g. for files inside compressed archives) '
                        'the applications are encouraged to use conventions defined by '
                        'Apache Commons VFS Project at http://jakarta.apache.org/  '
                        'commons/ vfs/ filesystems.html.',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileUrl'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'fileUrl',
         'owner': 'DeletedResource',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nfo:fileUrl',
         'title': 'fileUrl'} })
    hasHash: Optional[list[str]] = Field(default=None, title="hasHash", description="""Links the file with it's hash value.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'},
                         'userVisible': {'tag': 'userVisible', 'value': 'false'}},
         'description': "Links the file with it's hash value.",
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:hasHash'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'hasHash',
         'owner': 'DeletedResource',
         'range': 'FileHash',
         'required': False,
         'slot_uri': 'nfo:hasHash',
         'title': 'hasHash'} })
    permissions: Optional[str] = Field(default=None, title="permissions", description="""A string containing the permissions of a file. A feature common in many UNIX-like operating systems.""", json_schema_extra = { "linkml_meta": {'description': 'A string containing the permissions of a file. A feature '
                        'common in many UNIX-like operating systems.',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:permissions'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'permissions',
         'owner': 'DeletedResource',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:permissions',
         'title': 'permissions'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'DeletedResource',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class EmbeddedFileDataObject(FileDataObject):
    """
    A file embedded in another data object. There are many ways in which a file may be embedded in another one. Use this class directly only in cases if none of the subclasses gives a better description of your case.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:EmbeddedFileDataObject',
         'description': 'A file embedded in another data object. There are many ways '
                        'in which a file may be embedded in another one. Use this '
                        'class directly only in cases if none of the subclasses gives '
                        'a better description of your case.',
         'exact_mappings': ['legacy_nfo:EmbeddedFileDataObject'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'FileDataObject',
         'name': 'EmbeddedFileDataObject',
         'slots': ['encoding'],
         'title': 'EmbeddedFileDataObject'})

    encoding: Optional[str] = Field(default=None, title="encoding", description="""The encoding used for the Embedded File. Examples might include BASE64 or UUEncode""", json_schema_extra = { "linkml_meta": {'description': 'The encoding used for the Embedded File. Examples might '
                        'include BASE64 or UUEncode',
         'domain': 'EmbeddedFileDataObject',
         'domain_of': ['EmbeddedFileDataObject'],
         'exact_mappings': ['legacy_nfo:encoding'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'encoding',
         'owner': 'EmbeddedFileDataObject',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:encoding',
         'title': 'encoding'} })
    fileCreated: Optional[datetime ] = Field(default=None, title="fileCreated", description="""File creation date""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#created'],
         'description': 'File creation date',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileCreated'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileCreated',
         'owner': 'EmbeddedFileDataObject',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nfo:fileCreated',
         'title': 'fileCreated'} })
    fileLastAccessed: Optional[datetime ] = Field(default=None, title="fileLastAccessed", description="""Time when the file was last accessed.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/date'],
         'description': 'Time when the file was last accessed.',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileLastAccessed'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileLastAccessed',
         'owner': 'EmbeddedFileDataObject',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nfo:fileLastAccessed',
         'title': 'fileLastAccessed'} })
    fileLastModified: Optional[list[datetime ]] = Field(default=None, title="fileLastModified", description="""last modification date""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#lastModified'],
         'deprecated': 'The source marks this term as deprecated.',
         'description': 'last modification date',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileLastModified'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'fileLastModified',
         'owner': 'EmbeddedFileDataObject',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nfo:fileLastModified',
         'title': 'fileLastModified'} })
    fileName: Optional[str] = Field(default=None, title="fileName", description="""Name of the file, together with the extension""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#prefLabel'],
         'description': 'Name of the file, together with the extension',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileName'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileName',
         'owner': 'EmbeddedFileDataObject',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:fileName',
         'title': 'fileName'} })
    fileOwner: Optional[str] = Field(default=None, title="fileOwner", description="""The owner of the file as defined by the file system access rights feature.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'description': 'The owner of the file as defined by the file system access '
                        'rights feature.',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileOwner'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileOwner',
         'owner': 'EmbeddedFileDataObject',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nfo:fileOwner',
         'title': 'fileOwner'} })
    fileSize: Optional[int] = Field(default=None, title="fileSize", description="""The size of the file in bytes. For compressed files it means the size of the packed file, not of the contents. For folders it means the aggregated size of all contained files and folders """, json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#byteSize'],
         'description': 'The size of the file in bytes. For compressed files it means '
                        'the size of the packed file, not of the contents. For folders '
                        'it means the aggregated size of all contained files and '
                        'folders ',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileSize'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileSize',
         'owner': 'EmbeddedFileDataObject',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:fileSize',
         'title': 'fileSize'} })
    fileUrl: Optional[list[str]] = Field(default=None, title="fileUrl", description="""URL of the file. It points at the location of the file. In cases where creating a simple file:// or http:// URL for a file is difficult (e.g. for files inside compressed archives) the applications are encouraged to use conventions defined by Apache Commons VFS Project at http://jakarta.apache.org/  commons/ vfs/ filesystems.html.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#url'],
         'deprecated': 'The source marks this term as deprecated.',
         'description': 'URL of the file. It points at the location of the file. In '
                        'cases where creating a simple file:// or http:// URL for a '
                        'file is difficult (e.g. for files inside compressed archives) '
                        'the applications are encouraged to use conventions defined by '
                        'Apache Commons VFS Project at http://jakarta.apache.org/  '
                        'commons/ vfs/ filesystems.html.',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileUrl'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'fileUrl',
         'owner': 'EmbeddedFileDataObject',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nfo:fileUrl',
         'title': 'fileUrl'} })
    hasHash: Optional[list[str]] = Field(default=None, title="hasHash", description="""Links the file with it's hash value.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'},
                         'userVisible': {'tag': 'userVisible', 'value': 'false'}},
         'description': "Links the file with it's hash value.",
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:hasHash'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'hasHash',
         'owner': 'EmbeddedFileDataObject',
         'range': 'FileHash',
         'required': False,
         'slot_uri': 'nfo:hasHash',
         'title': 'hasHash'} })
    permissions: Optional[str] = Field(default=None, title="permissions", description="""A string containing the permissions of a file. A feature common in many UNIX-like operating systems.""", json_schema_extra = { "linkml_meta": {'description': 'A string containing the permissions of a file. A feature '
                        'common in many UNIX-like operating systems.',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:permissions'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'permissions',
         'owner': 'EmbeddedFileDataObject',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:permissions',
         'title': 'permissions'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'EmbeddedFileDataObject',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class ArchiveItem(EmbeddedFileDataObject):
    """
    A file entity inside an archive.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:ArchiveItem',
         'description': 'A file entity inside an archive.',
         'exact_mappings': ['legacy_nfo:ArchiveItem'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'EmbeddedFileDataObject',
         'name': 'ArchiveItem',
         'slots': ['isPasswordProtected'],
         'title': 'ArchiveItem'})

    isPasswordProtected: Optional[bool] = Field(default=None, title="isPasswordProtected", description="""States if a given resource is password-protected.""", json_schema_extra = { "linkml_meta": {'description': 'States if a given resource is password-protected.',
         'domain': 'ArchiveItem',
         'domain_of': ['ArchiveItem'],
         'exact_mappings': ['legacy_nfo:isPasswordProtected'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'isPasswordProtected',
         'owner': 'ArchiveItem',
         'range': 'boolean',
         'required': False,
         'slot_uri': 'nfo:isPasswordProtected',
         'title': 'isPasswordProtected'} })
    encoding: Optional[str] = Field(default=None, title="encoding", description="""The encoding used for the Embedded File. Examples might include BASE64 or UUEncode""", json_schema_extra = { "linkml_meta": {'description': 'The encoding used for the Embedded File. Examples might '
                        'include BASE64 or UUEncode',
         'domain': 'EmbeddedFileDataObject',
         'domain_of': ['EmbeddedFileDataObject'],
         'exact_mappings': ['legacy_nfo:encoding'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'encoding',
         'owner': 'ArchiveItem',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:encoding',
         'title': 'encoding'} })
    fileCreated: Optional[datetime ] = Field(default=None, title="fileCreated", description="""File creation date""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#created'],
         'description': 'File creation date',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileCreated'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileCreated',
         'owner': 'ArchiveItem',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nfo:fileCreated',
         'title': 'fileCreated'} })
    fileLastAccessed: Optional[datetime ] = Field(default=None, title="fileLastAccessed", description="""Time when the file was last accessed.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/date'],
         'description': 'Time when the file was last accessed.',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileLastAccessed'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileLastAccessed',
         'owner': 'ArchiveItem',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nfo:fileLastAccessed',
         'title': 'fileLastAccessed'} })
    fileLastModified: Optional[list[datetime ]] = Field(default=None, title="fileLastModified", description="""last modification date""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#lastModified'],
         'deprecated': 'The source marks this term as deprecated.',
         'description': 'last modification date',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileLastModified'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'fileLastModified',
         'owner': 'ArchiveItem',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nfo:fileLastModified',
         'title': 'fileLastModified'} })
    fileName: Optional[str] = Field(default=None, title="fileName", description="""Name of the file, together with the extension""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#prefLabel'],
         'description': 'Name of the file, together with the extension',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileName'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileName',
         'owner': 'ArchiveItem',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:fileName',
         'title': 'fileName'} })
    fileOwner: Optional[str] = Field(default=None, title="fileOwner", description="""The owner of the file as defined by the file system access rights feature.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'description': 'The owner of the file as defined by the file system access '
                        'rights feature.',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileOwner'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileOwner',
         'owner': 'ArchiveItem',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nfo:fileOwner',
         'title': 'fileOwner'} })
    fileSize: Optional[int] = Field(default=None, title="fileSize", description="""The size of the file in bytes. For compressed files it means the size of the packed file, not of the contents. For folders it means the aggregated size of all contained files and folders """, json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#byteSize'],
         'description': 'The size of the file in bytes. For compressed files it means '
                        'the size of the packed file, not of the contents. For folders '
                        'it means the aggregated size of all contained files and '
                        'folders ',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileSize'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileSize',
         'owner': 'ArchiveItem',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:fileSize',
         'title': 'fileSize'} })
    fileUrl: Optional[list[str]] = Field(default=None, title="fileUrl", description="""URL of the file. It points at the location of the file. In cases where creating a simple file:// or http:// URL for a file is difficult (e.g. for files inside compressed archives) the applications are encouraged to use conventions defined by Apache Commons VFS Project at http://jakarta.apache.org/  commons/ vfs/ filesystems.html.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#url'],
         'deprecated': 'The source marks this term as deprecated.',
         'description': 'URL of the file. It points at the location of the file. In '
                        'cases where creating a simple file:// or http:// URL for a '
                        'file is difficult (e.g. for files inside compressed archives) '
                        'the applications are encouraged to use conventions defined by '
                        'Apache Commons VFS Project at http://jakarta.apache.org/  '
                        'commons/ vfs/ filesystems.html.',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileUrl'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'fileUrl',
         'owner': 'ArchiveItem',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nfo:fileUrl',
         'title': 'fileUrl'} })
    hasHash: Optional[list[str]] = Field(default=None, title="hasHash", description="""Links the file with it's hash value.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'},
                         'userVisible': {'tag': 'userVisible', 'value': 'false'}},
         'description': "Links the file with it's hash value.",
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:hasHash'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'hasHash',
         'owner': 'ArchiveItem',
         'range': 'FileHash',
         'required': False,
         'slot_uri': 'nfo:hasHash',
         'title': 'hasHash'} })
    permissions: Optional[str] = Field(default=None, title="permissions", description="""A string containing the permissions of a file. A feature common in many UNIX-like operating systems.""", json_schema_extra = { "linkml_meta": {'description': 'A string containing the permissions of a file. A feature '
                        'common in many UNIX-like operating systems.',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:permissions'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'permissions',
         'owner': 'ArchiveItem',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:permissions',
         'title': 'permissions'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'ArchiveItem',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Attachment(EmbeddedFileDataObject):
    """
    A file attached to another data object. Many data formats allow for attachments: emails, vcards, ical events, id3 and exif...
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:Attachment',
         'description': 'A file attached to another data object. Many data formats '
                        'allow for attachments: emails, vcards, ical events, id3 and '
                        'exif...',
         'exact_mappings': ['legacy_nfo:Attachment'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'EmbeddedFileDataObject',
         'name': 'Attachment',
         'title': 'Attachment'})

    encoding: Optional[str] = Field(default=None, title="encoding", description="""The encoding used for the Embedded File. Examples might include BASE64 or UUEncode""", json_schema_extra = { "linkml_meta": {'description': 'The encoding used for the Embedded File. Examples might '
                        'include BASE64 or UUEncode',
         'domain': 'EmbeddedFileDataObject',
         'domain_of': ['EmbeddedFileDataObject'],
         'exact_mappings': ['legacy_nfo:encoding'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'encoding',
         'owner': 'Attachment',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:encoding',
         'title': 'encoding'} })
    fileCreated: Optional[datetime ] = Field(default=None, title="fileCreated", description="""File creation date""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#created'],
         'description': 'File creation date',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileCreated'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileCreated',
         'owner': 'Attachment',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nfo:fileCreated',
         'title': 'fileCreated'} })
    fileLastAccessed: Optional[datetime ] = Field(default=None, title="fileLastAccessed", description="""Time when the file was last accessed.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/date'],
         'description': 'Time when the file was last accessed.',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileLastAccessed'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileLastAccessed',
         'owner': 'Attachment',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nfo:fileLastAccessed',
         'title': 'fileLastAccessed'} })
    fileLastModified: Optional[list[datetime ]] = Field(default=None, title="fileLastModified", description="""last modification date""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#lastModified'],
         'deprecated': 'The source marks this term as deprecated.',
         'description': 'last modification date',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileLastModified'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'fileLastModified',
         'owner': 'Attachment',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nfo:fileLastModified',
         'title': 'fileLastModified'} })
    fileName: Optional[str] = Field(default=None, title="fileName", description="""Name of the file, together with the extension""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#prefLabel'],
         'description': 'Name of the file, together with the extension',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileName'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileName',
         'owner': 'Attachment',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:fileName',
         'title': 'fileName'} })
    fileOwner: Optional[str] = Field(default=None, title="fileOwner", description="""The owner of the file as defined by the file system access rights feature.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'description': 'The owner of the file as defined by the file system access '
                        'rights feature.',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileOwner'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileOwner',
         'owner': 'Attachment',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nfo:fileOwner',
         'title': 'fileOwner'} })
    fileSize: Optional[int] = Field(default=None, title="fileSize", description="""The size of the file in bytes. For compressed files it means the size of the packed file, not of the contents. For folders it means the aggregated size of all contained files and folders """, json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#byteSize'],
         'description': 'The size of the file in bytes. For compressed files it means '
                        'the size of the packed file, not of the contents. For folders '
                        'it means the aggregated size of all contained files and '
                        'folders ',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileSize'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileSize',
         'owner': 'Attachment',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:fileSize',
         'title': 'fileSize'} })
    fileUrl: Optional[list[str]] = Field(default=None, title="fileUrl", description="""URL of the file. It points at the location of the file. In cases where creating a simple file:// or http:// URL for a file is difficult (e.g. for files inside compressed archives) the applications are encouraged to use conventions defined by Apache Commons VFS Project at http://jakarta.apache.org/  commons/ vfs/ filesystems.html.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#url'],
         'deprecated': 'The source marks this term as deprecated.',
         'description': 'URL of the file. It points at the location of the file. In '
                        'cases where creating a simple file:// or http:// URL for a '
                        'file is difficult (e.g. for files inside compressed archives) '
                        'the applications are encouraged to use conventions defined by '
                        'Apache Commons VFS Project at http://jakarta.apache.org/  '
                        'commons/ vfs/ filesystems.html.',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileUrl'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'fileUrl',
         'owner': 'Attachment',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nfo:fileUrl',
         'title': 'fileUrl'} })
    hasHash: Optional[list[str]] = Field(default=None, title="hasHash", description="""Links the file with it's hash value.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'},
                         'userVisible': {'tag': 'userVisible', 'value': 'false'}},
         'description': "Links the file with it's hash value.",
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:hasHash'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'hasHash',
         'owner': 'Attachment',
         'range': 'FileHash',
         'required': False,
         'slot_uri': 'nfo:hasHash',
         'title': 'hasHash'} })
    permissions: Optional[str] = Field(default=None, title="permissions", description="""A string containing the permissions of a file. A feature common in many UNIX-like operating systems.""", json_schema_extra = { "linkml_meta": {'description': 'A string containing the permissions of a file. A feature '
                        'common in many UNIX-like operating systems.',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:permissions'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'permissions',
         'owner': 'Attachment',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:permissions',
         'title': 'permissions'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Attachment',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class FileHash(Resource):
    """
    A fingerprint of the file, generated by some hashing function.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:FileHash',
         'description': 'A fingerprint of the file, generated by some hashing '
                        'function.',
         'exact_mappings': ['legacy_nfo:FileHash'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Resource',
         'name': 'FileHash',
         'slots': ['hashAlgorithm', 'hashValue'],
         'title': 'FileHash'})

    hashAlgorithm: Optional[str] = Field(default=None, title="hashAlgorithm", description="""Name of the algorithm used to compute the hash value. Examples might include CRC32, MD5, SHA, TTH etc.""", json_schema_extra = { "linkml_meta": {'description': 'Name of the algorithm used to compute the hash value. '
                        'Examples might include CRC32, MD5, SHA, TTH etc.',
         'domain': 'FileHash',
         'domain_of': ['FileHash'],
         'exact_mappings': ['legacy_nfo:hashAlgorithm'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'hashAlgorithm',
         'owner': 'FileHash',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:hashAlgorithm',
         'title': 'hashAlgorithm'} })
    hashValue: str = Field(default=..., title="hashValue", description="""The actual value of the hash.""", json_schema_extra = { "linkml_meta": {'description': 'The actual value of the hash.',
         'domain': 'FileHash',
         'domain_of': ['FileHash'],
         'exact_mappings': ['legacy_nfo:hashValue'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'hashValue',
         'owner': 'FileHash',
         'range': 'string',
         'required': True,
         'slot_uri': 'nfo:hashValue',
         'title': 'hashValue'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'FileHash',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Filesystem(DataContainer):
    """
    A filesystem. Examples of filesystems include hard disk partitions, removable media, but also images thereof stored in files such as ISO.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:Filesystem',
         'description': 'A filesystem. Examples of filesystems include hard disk '
                        'partitions, removable media, but also images thereof stored '
                        'in files such as ISO.',
         'exact_mappings': ['legacy_nfo:Filesystem'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'DataContainer',
         'name': 'Filesystem',
         'slots': ['filesystemType',
                   'freeSpace',
                   'occupiedSpace',
                   'totalSpace',
                   'uuid'],
         'title': 'Filesystem'})

    filesystemType: Optional[str] = Field(default=None, title="filesystemType", description="""Type of filesystem such as ext3 and ntfs.""", json_schema_extra = { "linkml_meta": {'description': 'Type of filesystem such as ext3 and ntfs.',
         'domain': 'Filesystem',
         'domain_of': ['Filesystem'],
         'exact_mappings': ['legacy_nfo:filesystemType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'filesystemType',
         'owner': 'Filesystem',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:filesystemType',
         'title': 'filesystemType'} })
    freeSpace: Optional[int] = Field(default=None, title="freeSpace", description="""Unoccupied storage space of the filesystem.""", json_schema_extra = { "linkml_meta": {'description': 'Unoccupied storage space of the filesystem.',
         'domain': 'Filesystem',
         'domain_of': ['Filesystem'],
         'exact_mappings': ['legacy_nfo:freeSpace'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'freeSpace',
         'owner': 'Filesystem',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:freeSpace',
         'title': 'freeSpace'} })
    occupiedSpace: Optional[int] = Field(default=None, title="occupiedSpace", description="""Occupied storage space of the filesystem.""", json_schema_extra = { "linkml_meta": {'description': 'Occupied storage space of the filesystem.',
         'domain': 'Filesystem',
         'domain_of': ['Filesystem'],
         'exact_mappings': ['legacy_nfo:occupiedSpace'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'occupiedSpace',
         'owner': 'Filesystem',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:occupiedSpace',
         'title': 'occupiedSpace'} })
    totalSpace: Optional[int] = Field(default=None, title="totalSpace", description="""Total storage space of the filesystem, which can be different from nie:contentSize because the latter includes filesystem format overhead.""", json_schema_extra = { "linkml_meta": {'description': 'Total storage space of the filesystem, which can be different '
                        'from nie:contentSize because the latter includes filesystem '
                        'format overhead.',
         'domain': 'Filesystem',
         'domain_of': ['Filesystem'],
         'exact_mappings': ['legacy_nfo:totalSpace'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'totalSpace',
         'owner': 'Filesystem',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:totalSpace',
         'title': 'totalSpace'} })
    uuid: Optional[list[str]] = Field(default=None, title="uuid", description="""Universally unique identifier of the filesystem. In the future, this property may have its parent changed to a more generic class.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#identifier'],
         'description': 'Universally unique identifier of the filesystem. In the '
                        'future, this property may have its parent changed to a more '
                        'generic class.',
         'domain': 'Filesystem',
         'domain_of': ['Filesystem'],
         'exact_mappings': ['legacy_nfo:uuid'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'uuid',
         'owner': 'Filesystem',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:uuid',
         'title': 'uuid'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Filesystem',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class FilesystemImage(Filesystem):
    """
    An image of a filesystem. Instances of this class may include CD images, DVD images or hard disk partition images created by various pieces of software (e.g. Norton Ghost). Deprecated in favor of nfo:Filesystem.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:FilesystemImage',
         'deprecated': 'The source marks this term as deprecated.',
         'description': 'An image of a filesystem. Instances of this class may include '
                        'CD images, DVD images or hard disk partition images created '
                        'by various pieces of software (e.g. Norton Ghost). Deprecated '
                        'in favor of nfo:Filesystem.',
         'exact_mappings': ['legacy_nfo:FilesystemImage'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Filesystem',
         'name': 'FilesystemImage',
         'title': 'FilesystemImage'})

    filesystemType: Optional[str] = Field(default=None, title="filesystemType", description="""Type of filesystem such as ext3 and ntfs.""", json_schema_extra = { "linkml_meta": {'description': 'Type of filesystem such as ext3 and ntfs.',
         'domain': 'Filesystem',
         'domain_of': ['Filesystem'],
         'exact_mappings': ['legacy_nfo:filesystemType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'filesystemType',
         'owner': 'FilesystemImage',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:filesystemType',
         'title': 'filesystemType'} })
    freeSpace: Optional[int] = Field(default=None, title="freeSpace", description="""Unoccupied storage space of the filesystem.""", json_schema_extra = { "linkml_meta": {'description': 'Unoccupied storage space of the filesystem.',
         'domain': 'Filesystem',
         'domain_of': ['Filesystem'],
         'exact_mappings': ['legacy_nfo:freeSpace'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'freeSpace',
         'owner': 'FilesystemImage',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:freeSpace',
         'title': 'freeSpace'} })
    occupiedSpace: Optional[int] = Field(default=None, title="occupiedSpace", description="""Occupied storage space of the filesystem.""", json_schema_extra = { "linkml_meta": {'description': 'Occupied storage space of the filesystem.',
         'domain': 'Filesystem',
         'domain_of': ['Filesystem'],
         'exact_mappings': ['legacy_nfo:occupiedSpace'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'occupiedSpace',
         'owner': 'FilesystemImage',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:occupiedSpace',
         'title': 'occupiedSpace'} })
    totalSpace: Optional[int] = Field(default=None, title="totalSpace", description="""Total storage space of the filesystem, which can be different from nie:contentSize because the latter includes filesystem format overhead.""", json_schema_extra = { "linkml_meta": {'description': 'Total storage space of the filesystem, which can be different '
                        'from nie:contentSize because the latter includes filesystem '
                        'format overhead.',
         'domain': 'Filesystem',
         'domain_of': ['Filesystem'],
         'exact_mappings': ['legacy_nfo:totalSpace'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'totalSpace',
         'owner': 'FilesystemImage',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:totalSpace',
         'title': 'totalSpace'} })
    uuid: Optional[list[str]] = Field(default=None, title="uuid", description="""Universally unique identifier of the filesystem. In the future, this property may have its parent changed to a more generic class.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#identifier'],
         'description': 'Universally unique identifier of the filesystem. In the '
                        'future, this property may have its parent changed to a more '
                        'generic class.',
         'domain': 'Filesystem',
         'domain_of': ['Filesystem'],
         'exact_mappings': ['legacy_nfo:uuid'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'uuid',
         'owner': 'FilesystemImage',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:uuid',
         'title': 'uuid'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'FilesystemImage',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Folder(DataContainer):
    """
    A folder/directory. Examples of folders include folders on a filesystem and message folders in a mailbox.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:Folder',
         'description': 'A folder/directory. Examples of folders include folders on a '
                        'filesystem and message folders in a mailbox.',
         'exact_mappings': ['legacy_nfo:Folder'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'DataContainer',
         'name': 'Folder',
         'title': 'Folder'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Folder',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Font(Resource):
    """
    A font.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
         'class_uri': 'nfo:Font',
         'description': 'A font.',
         'exact_mappings': ['legacy_nfo:Font'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Resource',
         'name': 'Font',
         'slots': ['fontFamily', 'foundry'],
         'title': 'Font'})

    fontFamily: Optional[str] = Field(default=None, title="fontFamily", description="""The name of the font family.""", json_schema_extra = { "linkml_meta": {'description': 'The name of the font family.',
         'domain': 'Font',
         'domain_of': ['Font'],
         'exact_mappings': ['legacy_nfo:fontFamily'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fontFamily',
         'owner': 'Font',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:fontFamily',
         'title': 'fontFamily'} })
    foundry: Optional[str] = Field(default=None, title="foundry", description="""The foundry, the organization that created the font.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'broad_mappings': ['https://w3id.org/semanticdesktop/nco#creator'],
         'description': 'The foundry, the organization that created the font.',
         'domain': 'Font',
         'domain_of': ['Font'],
         'exact_mappings': ['legacy_nfo:foundry'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'foundry',
         'owner': 'Font',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nfo:foundry',
         'title': 'foundry'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Font',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class HardDiskPartition(Resource):
    """
    A partition on a hard disk
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nie#DataObject'],
         'class_uri': 'nfo:HardDiskPartition',
         'description': 'A partition on a hard disk',
         'exact_mappings': ['legacy_nfo:HardDiskPartition'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Resource',
         'name': 'HardDiskPartition',
         'title': 'HardDiskPartition'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'HardDiskPartition',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class LocalFileDataObject(FileDataObject):
    """
    A local file data object which is stored on a local file system. Its nie:url always uses the file:/ protocol. The main use of this class is to distinguish local and non-local files.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:LocalFileDataObject',
         'description': 'A local file data object which is stored on a local file '
                        'system. Its nie:url always uses the file:/ protocol. The main '
                        'use of this class is to distinguish local and non-local '
                        'files.',
         'exact_mappings': ['legacy_nfo:LocalFileDataObject'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'FileDataObject',
         'name': 'LocalFileDataObject',
         'title': 'local file'})

    fileCreated: Optional[datetime ] = Field(default=None, title="fileCreated", description="""File creation date""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#created'],
         'description': 'File creation date',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileCreated'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileCreated',
         'owner': 'LocalFileDataObject',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nfo:fileCreated',
         'title': 'fileCreated'} })
    fileLastAccessed: Optional[datetime ] = Field(default=None, title="fileLastAccessed", description="""Time when the file was last accessed.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/date'],
         'description': 'Time when the file was last accessed.',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileLastAccessed'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileLastAccessed',
         'owner': 'LocalFileDataObject',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nfo:fileLastAccessed',
         'title': 'fileLastAccessed'} })
    fileLastModified: Optional[list[datetime ]] = Field(default=None, title="fileLastModified", description="""last modification date""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#lastModified'],
         'deprecated': 'The source marks this term as deprecated.',
         'description': 'last modification date',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileLastModified'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'fileLastModified',
         'owner': 'LocalFileDataObject',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nfo:fileLastModified',
         'title': 'fileLastModified'} })
    fileName: Optional[str] = Field(default=None, title="fileName", description="""Name of the file, together with the extension""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#prefLabel'],
         'description': 'Name of the file, together with the extension',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileName'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileName',
         'owner': 'LocalFileDataObject',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:fileName',
         'title': 'fileName'} })
    fileOwner: Optional[str] = Field(default=None, title="fileOwner", description="""The owner of the file as defined by the file system access rights feature.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'description': 'The owner of the file as defined by the file system access '
                        'rights feature.',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileOwner'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileOwner',
         'owner': 'LocalFileDataObject',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nfo:fileOwner',
         'title': 'fileOwner'} })
    fileSize: Optional[int] = Field(default=None, title="fileSize", description="""The size of the file in bytes. For compressed files it means the size of the packed file, not of the contents. For folders it means the aggregated size of all contained files and folders """, json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#byteSize'],
         'description': 'The size of the file in bytes. For compressed files it means '
                        'the size of the packed file, not of the contents. For folders '
                        'it means the aggregated size of all contained files and '
                        'folders ',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileSize'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileSize',
         'owner': 'LocalFileDataObject',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:fileSize',
         'title': 'fileSize'} })
    fileUrl: Optional[list[str]] = Field(default=None, title="fileUrl", description="""URL of the file. It points at the location of the file. In cases where creating a simple file:// or http:// URL for a file is difficult (e.g. for files inside compressed archives) the applications are encouraged to use conventions defined by Apache Commons VFS Project at http://jakarta.apache.org/  commons/ vfs/ filesystems.html.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#url'],
         'deprecated': 'The source marks this term as deprecated.',
         'description': 'URL of the file. It points at the location of the file. In '
                        'cases where creating a simple file:// or http:// URL for a '
                        'file is difficult (e.g. for files inside compressed archives) '
                        'the applications are encouraged to use conventions defined by '
                        'Apache Commons VFS Project at http://jakarta.apache.org/  '
                        'commons/ vfs/ filesystems.html.',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileUrl'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'fileUrl',
         'owner': 'LocalFileDataObject',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nfo:fileUrl',
         'title': 'fileUrl'} })
    hasHash: Optional[list[str]] = Field(default=None, title="hasHash", description="""Links the file with it's hash value.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'},
                         'userVisible': {'tag': 'userVisible', 'value': 'false'}},
         'description': "Links the file with it's hash value.",
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:hasHash'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'hasHash',
         'owner': 'LocalFileDataObject',
         'range': 'FileHash',
         'required': False,
         'slot_uri': 'nfo:hasHash',
         'title': 'hasHash'} })
    permissions: Optional[str] = Field(default=None, title="permissions", description="""A string containing the permissions of a file. A feature common in many UNIX-like operating systems.""", json_schema_extra = { "linkml_meta": {'description': 'A string containing the permissions of a file. A feature '
                        'common in many UNIX-like operating systems.',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:permissions'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'permissions',
         'owner': 'LocalFileDataObject',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:permissions',
         'title': 'permissions'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'LocalFileDataObject',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Media(Resource):
    """
    A piece of media content. This class may be used to express complex media containers with many streams of various media content (both aural and visual).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
         'class_uri': 'nfo:Media',
         'description': 'A piece of media content. This class may be used to express '
                        'complex media containers with many streams of various media '
                        'content (both aural and visual).',
         'exact_mappings': ['legacy_nfo:Media'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Resource',
         'name': 'Media',
         'slots': ['averageBitrate',
                   'bitDepth',
                   'bitrateType',
                   'codec',
                   'compressionType',
                   'count',
                   'duration',
                   'hasMediaStream',
                   'rate'],
         'title': 'Media'})

    averageBitrate: Optional[list[float]] = Field(default=None, title="averageBitrate", description="""The average overall bitrate of a media container. (i.e. the size of the piece of media in bits, divided by it's duration expressed in seconds).""", json_schema_extra = { "linkml_meta": {'description': 'The average overall bitrate of a media container. (i.e. the '
                        "size of the piece of media in bits, divided by it's duration "
                        'expressed in seconds).',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:averageBitrate'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'rate',
         'multivalued': True,
         'name': 'averageBitrate',
         'owner': 'Media',
         'range': 'float',
         'required': False,
         'slot_uri': 'nfo:averageBitrate',
         'title': 'averageBitrate'} })
    bitDepth: Optional[str] = Field(default=None, title="bitDepth", description="""A common superproperty for all properties signifying the amount of bits for an atomic unit of data. Examples of subproperties may include bitsPerSample and bitsPerPixel""", json_schema_extra = { "linkml_meta": {'description': 'A common superproperty for all properties signifying the '
                        'amount of bits for an atomic unit of data. Examples of '
                        'subproperties may include bitsPerSample and bitsPerPixel',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:bitDepth'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'bitDepth',
         'owner': 'Media',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:bitDepth',
         'title': 'bitDepth'} })
    bitrateType: Optional[str] = Field(default=None, title="bitrateType", description="""The type of the bitrate. Examples may include CBR and VBR.""", json_schema_extra = { "linkml_meta": {'description': 'The type of the bitrate. Examples may include CBR and VBR.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:bitrateType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'bitrateType',
         'owner': 'Media',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:bitrateType',
         'title': 'bitrateType'} })
    codec: Optional[list[str]] = Field(default=None, title="codec", description="""The name of the codec necessary to decode a piece of media.""", json_schema_extra = { "linkml_meta": {'description': 'The name of the codec necessary to decode a piece of media.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:codec'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'codec',
         'owner': 'Media',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:codec',
         'title': 'codec'} })
    compressionType: Optional[str] = Field(default=None, title="compressionType", description="""The type of the compression. Values include, 'lossy' and 'lossless'.""", json_schema_extra = { "linkml_meta": {'description': "The type of the compression. Values include, 'lossy' and "
                        "'lossless'.",
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:compressionType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'compressionType',
         'owner': 'Media',
         'range': 'CompressionType',
         'required': False,
         'slot_uri': 'nfo:compressionType',
         'title': 'compressionType'} })
    count: Optional[list[int]] = Field(default=None, title="count", description="""A common superproperty for all properties signifying the amount of atomic media data units. Examples of subproperties may include sampleCount and frameCount.""", json_schema_extra = { "linkml_meta": {'description': 'A common superproperty for all properties signifying the '
                        'amount of atomic media data units. Examples of subproperties '
                        'may include sampleCount and frameCount.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:count'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'count',
         'owner': 'Media',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:count',
         'title': 'count'} })
    duration: Optional[str] = Field(default=None, title="duration", description="""Duration of a media piece.""", json_schema_extra = { "linkml_meta": {'description': 'Duration of a media piece.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:duration'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'duration',
         'owner': 'Media',
         'range': 'xsdDuration',
         'required': False,
         'slot_uri': 'nfo:duration',
         'title': 'duration'} })
    hasMediaStream: Optional[list[str]] = Field(default=None, title="hasMediaStream", description="""Connects a media container with a single media stream contained within.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#DataObject'}},
         'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasPart'],
         'description': 'Connects a media container with a single media stream '
                        'contained within.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:hasMediaStream'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'hasMediaStream',
         'owner': 'Media',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nfo:hasMediaStream',
         'title': 'hasMediaStream'} })
    rate: Optional[list[float]] = Field(default=None, title="rate", description="""A common superproperty for all properties specifying the media rate. Examples of subproperties may include frameRate for video and sampleRate for audio. This property is expressed in units per second.""", json_schema_extra = { "linkml_meta": {'description': 'A common superproperty for all properties specifying the '
                        'media rate. Examples of subproperties may include frameRate '
                        'for video and sampleRate for audio. This property is '
                        'expressed in units per second.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:rate'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'rate',
         'owner': 'Media',
         'range': 'float',
         'required': False,
         'slot_uri': 'nfo:rate',
         'title': 'rate'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Media',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Audio(Media):
    """
    A file containing audio content
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:Audio',
         'description': 'A file containing audio content',
         'exact_mappings': ['legacy_nfo:Audio'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Media',
         'name': 'Audio',
         'slots': ['bitsPerSample', 'channels', 'sampleCount', 'sampleRate'],
         'title': 'Audio'})

    bitsPerSample: Optional[int] = Field(default=None, title="bitsPerSample", description="""Amount of bits in each audio sample.""", json_schema_extra = { "linkml_meta": {'description': 'Amount of bits in each audio sample.',
         'domain': 'Audio',
         'domain_of': ['Audio'],
         'exact_mappings': ['legacy_nfo:bitsPerSample'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'bitDepth',
         'multivalued': False,
         'name': 'bitsPerSample',
         'owner': 'Audio',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:bitsPerSample',
         'title': 'bitsPerSample'} })
    channels: Optional[int] = Field(default=None, title="channels", description="""Number of channels. This property is to be used directly if no detailed information is necessary. Otherwise use more detailed subproperties.""", json_schema_extra = { "linkml_meta": {'description': 'Number of channels. This property is to be used directly if '
                        'no detailed information is necessary. Otherwise use more '
                        'detailed subproperties.',
         'domain': 'Audio',
         'domain_of': ['Audio'],
         'exact_mappings': ['legacy_nfo:channels'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'channels',
         'owner': 'Audio',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:channels',
         'title': 'channels'} })
    sampleCount: Optional[list[int]] = Field(default=None, title="sampleCount", description="""The amount of samples in an audio clip.""", json_schema_extra = { "linkml_meta": {'description': 'The amount of samples in an audio clip.',
         'domain': 'Audio',
         'domain_of': ['Audio'],
         'exact_mappings': ['legacy_nfo:sampleCount'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'count',
         'multivalued': True,
         'name': 'sampleCount',
         'owner': 'Audio',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:sampleCount',
         'title': 'sampleCount'} })
    sampleRate: Optional[list[float]] = Field(default=None, title="sampleRate", description="""The amount of audio samples per second.""", json_schema_extra = { "linkml_meta": {'description': 'The amount of audio samples per second.',
         'domain': 'Audio',
         'domain_of': ['Audio'],
         'exact_mappings': ['legacy_nfo:sampleRate'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'rate',
         'multivalued': True,
         'name': 'sampleRate',
         'owner': 'Audio',
         'range': 'float',
         'required': False,
         'slot_uri': 'nfo:sampleRate',
         'title': 'sampleRate'} })
    averageBitrate: Optional[list[float]] = Field(default=None, title="averageBitrate", description="""The average overall bitrate of a media container. (i.e. the size of the piece of media in bits, divided by it's duration expressed in seconds).""", json_schema_extra = { "linkml_meta": {'description': 'The average overall bitrate of a media container. (i.e. the '
                        "size of the piece of media in bits, divided by it's duration "
                        'expressed in seconds).',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:averageBitrate'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'rate',
         'multivalued': True,
         'name': 'averageBitrate',
         'owner': 'Audio',
         'range': 'float',
         'required': False,
         'slot_uri': 'nfo:averageBitrate',
         'title': 'averageBitrate'} })
    bitDepth: Optional[str] = Field(default=None, title="bitDepth", description="""A common superproperty for all properties signifying the amount of bits for an atomic unit of data. Examples of subproperties may include bitsPerSample and bitsPerPixel""", json_schema_extra = { "linkml_meta": {'description': 'A common superproperty for all properties signifying the '
                        'amount of bits for an atomic unit of data. Examples of '
                        'subproperties may include bitsPerSample and bitsPerPixel',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:bitDepth'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'bitDepth',
         'owner': 'Audio',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:bitDepth',
         'title': 'bitDepth'} })
    bitrateType: Optional[str] = Field(default=None, title="bitrateType", description="""The type of the bitrate. Examples may include CBR and VBR.""", json_schema_extra = { "linkml_meta": {'description': 'The type of the bitrate. Examples may include CBR and VBR.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:bitrateType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'bitrateType',
         'owner': 'Audio',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:bitrateType',
         'title': 'bitrateType'} })
    codec: Optional[list[str]] = Field(default=None, title="codec", description="""The name of the codec necessary to decode a piece of media.""", json_schema_extra = { "linkml_meta": {'description': 'The name of the codec necessary to decode a piece of media.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:codec'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'codec',
         'owner': 'Audio',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:codec',
         'title': 'codec'} })
    compressionType: Optional[str] = Field(default=None, title="compressionType", description="""The type of the compression. Values include, 'lossy' and 'lossless'.""", json_schema_extra = { "linkml_meta": {'description': "The type of the compression. Values include, 'lossy' and "
                        "'lossless'.",
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:compressionType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'compressionType',
         'owner': 'Audio',
         'range': 'CompressionType',
         'required': False,
         'slot_uri': 'nfo:compressionType',
         'title': 'compressionType'} })
    count: Optional[list[int]] = Field(default=None, title="count", description="""A common superproperty for all properties signifying the amount of atomic media data units. Examples of subproperties may include sampleCount and frameCount.""", json_schema_extra = { "linkml_meta": {'description': 'A common superproperty for all properties signifying the '
                        'amount of atomic media data units. Examples of subproperties '
                        'may include sampleCount and frameCount.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:count'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'count',
         'owner': 'Audio',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:count',
         'title': 'count'} })
    duration: Optional[str] = Field(default=None, title="duration", description="""Duration of a media piece.""", json_schema_extra = { "linkml_meta": {'description': 'Duration of a media piece.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:duration'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'duration',
         'owner': 'Audio',
         'range': 'xsdDuration',
         'required': False,
         'slot_uri': 'nfo:duration',
         'title': 'duration'} })
    hasMediaStream: Optional[list[str]] = Field(default=None, title="hasMediaStream", description="""Connects a media container with a single media stream contained within.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#DataObject'}},
         'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasPart'],
         'description': 'Connects a media container with a single media stream '
                        'contained within.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:hasMediaStream'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'hasMediaStream',
         'owner': 'Audio',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nfo:hasMediaStream',
         'title': 'hasMediaStream'} })
    rate: Optional[list[float]] = Field(default=None, title="rate", description="""A common superproperty for all properties specifying the media rate. Examples of subproperties may include frameRate for video and sampleRate for audio. This property is expressed in units per second.""", json_schema_extra = { "linkml_meta": {'description': 'A common superproperty for all properties specifying the '
                        'media rate. Examples of subproperties may include frameRate '
                        'for video and sampleRate for audio. This property is '
                        'expressed in units per second.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:rate'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'rate',
         'owner': 'Audio',
         'range': 'float',
         'required': False,
         'slot_uri': 'nfo:rate',
         'title': 'rate'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Audio',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class MediaFileListEntry(Resource):
    """
    A single node in the list of media files contained within an MediaList instance. This class is intended to provide a type all those links have. In valid NRL untyped resources cannot be linked. There are no properties defined for this class but the application may expect rdf:first and rdf:last links. The former points to the DataObject instance, interpreted as Media the latter points at another MediaFileListEntr. At the end of the list there is a link to rdf:nil.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:MediaFileListEntry',
         'description': 'A single node in the list of media files contained within an '
                        'MediaList instance. This class is intended to provide a type '
                        'all those links have. In valid NRL untyped resources cannot '
                        'be linked. There are no properties defined for this class but '
                        'the application may expect rdf:first and rdf:last links. The '
                        'former points to the DataObject instance, interpreted as '
                        'Media the latter points at another MediaFileListEntr. At the '
                        'end of the list there is a link to rdf:nil.',
         'exact_mappings': ['legacy_nfo:MediaFileListEntry'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Resource',
         'name': 'MediaFileListEntry',
         'title': 'MediaFileListEntry'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'MediaFileListEntry',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class MediaList(Resource):
    """
    A file containing a list of media files.e.g. a playlist
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
         'class_uri': 'nfo:MediaList',
         'description': 'A file containing a list of media files.e.g. a playlist',
         'exact_mappings': ['legacy_nfo:MediaList'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Resource',
         'name': 'MediaList',
         'slots': ['hasMediaFileListEntry'],
         'title': 'MediaList'})

    hasMediaFileListEntry: Optional[list[str]] = Field(default=None, title="hasMediaFileListEntry", description="""This property is intended to point to an RDF list of MediaFiles.""", json_schema_extra = { "linkml_meta": {'description': 'This property is intended to point to an RDF list of '
                        'MediaFiles.',
         'domain': 'MediaList',
         'domain_of': ['MediaList'],
         'exact_mappings': ['legacy_nfo:hasMediaFileListEntry'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'hasMediaFileListEntry',
         'owner': 'MediaList',
         'range': 'MediaFileListEntry',
         'required': False,
         'slot_uri': 'nfo:hasMediaFileListEntry',
         'title': 'hasMediaFileListEntry'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'MediaList',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class MediaStream(Resource):
    """
    A stream of multimedia content, usually contained within a media container such as a movie (containing both audio and video) or a DVD (possibly containing many streams of audio and video). Most common interpretations for such a DataObject include Audio and Video.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nie#DataObject'],
         'class_uri': 'nfo:MediaStream',
         'description': 'A stream of multimedia content, usually contained within a '
                        'media container such as a movie (containing both audio and '
                        'video) or a DVD (possibly containing many streams of audio '
                        'and video). Most common interpretations for such a DataObject '
                        'include Audio and Video.',
         'exact_mappings': ['legacy_nfo:MediaStream'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Resource',
         'name': 'MediaStream',
         'title': 'MediaStream'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'MediaStream',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class MindMap(Document):
    """
    A MindMap, created by a mind-mapping utility. Examples might include FreeMind or mind mapper.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:MindMap',
         'description': 'A MindMap, created by a mind-mapping utility. Examples might '
                        'include FreeMind or mind mapper.',
         'exact_mappings': ['legacy_nfo:MindMap'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Document',
         'name': 'MindMap',
         'title': 'MindMap'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'MindMap',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Presentation(Document):
    """
    A Presentation made by some presentation software (Corel Presentations, OpenOffice Impress, MS Powerpoint etc.)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:Presentation',
         'description': 'A Presentation made by some presentation software (Corel '
                        'Presentations, OpenOffice Impress, MS Powerpoint etc.)',
         'exact_mappings': ['legacy_nfo:Presentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Document',
         'name': 'Presentation',
         'title': 'Presentation'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Presentation',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class RemoteDataObject(FileDataObject):
    """
    A file data object stored at a remote location. Don't confuse this class with a RemotePortAddress. This one applies to a particular resource, RemotePortAddress applies to an address, that can have various interpretations.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:RemoteDataObject',
         'description': "A file data object stored at a remote location. Don't confuse "
                        'this class with a RemotePortAddress. This one applies to a '
                        'particular resource, RemotePortAddress applies to an address, '
                        'that can have various interpretations.',
         'exact_mappings': ['legacy_nfo:RemoteDataObject'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'FileDataObject',
         'name': 'RemoteDataObject',
         'title': 'RemoteDataObject'})

    fileCreated: Optional[datetime ] = Field(default=None, title="fileCreated", description="""File creation date""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#created'],
         'description': 'File creation date',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileCreated'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileCreated',
         'owner': 'RemoteDataObject',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nfo:fileCreated',
         'title': 'fileCreated'} })
    fileLastAccessed: Optional[datetime ] = Field(default=None, title="fileLastAccessed", description="""Time when the file was last accessed.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/date'],
         'description': 'Time when the file was last accessed.',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileLastAccessed'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileLastAccessed',
         'owner': 'RemoteDataObject',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nfo:fileLastAccessed',
         'title': 'fileLastAccessed'} })
    fileLastModified: Optional[list[datetime ]] = Field(default=None, title="fileLastModified", description="""last modification date""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#lastModified'],
         'deprecated': 'The source marks this term as deprecated.',
         'description': 'last modification date',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileLastModified'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'fileLastModified',
         'owner': 'RemoteDataObject',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nfo:fileLastModified',
         'title': 'fileLastModified'} })
    fileName: Optional[str] = Field(default=None, title="fileName", description="""Name of the file, together with the extension""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#prefLabel'],
         'description': 'Name of the file, together with the extension',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileName'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileName',
         'owner': 'RemoteDataObject',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:fileName',
         'title': 'fileName'} })
    fileOwner: Optional[str] = Field(default=None, title="fileOwner", description="""The owner of the file as defined by the file system access rights feature.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'description': 'The owner of the file as defined by the file system access '
                        'rights feature.',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileOwner'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileOwner',
         'owner': 'RemoteDataObject',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nfo:fileOwner',
         'title': 'fileOwner'} })
    fileSize: Optional[int] = Field(default=None, title="fileSize", description="""The size of the file in bytes. For compressed files it means the size of the packed file, not of the contents. For folders it means the aggregated size of all contained files and folders """, json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#byteSize'],
         'description': 'The size of the file in bytes. For compressed files it means '
                        'the size of the packed file, not of the contents. For folders '
                        'it means the aggregated size of all contained files and '
                        'folders ',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileSize'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'fileSize',
         'owner': 'RemoteDataObject',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:fileSize',
         'title': 'fileSize'} })
    fileUrl: Optional[list[str]] = Field(default=None, title="fileUrl", description="""URL of the file. It points at the location of the file. In cases where creating a simple file:// or http:// URL for a file is difficult (e.g. for files inside compressed archives) the applications are encouraged to use conventions defined by Apache Commons VFS Project at http://jakarta.apache.org/  commons/ vfs/ filesystems.html.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#url'],
         'deprecated': 'The source marks this term as deprecated.',
         'description': 'URL of the file. It points at the location of the file. In '
                        'cases where creating a simple file:// or http:// URL for a '
                        'file is difficult (e.g. for files inside compressed archives) '
                        'the applications are encouraged to use conventions defined by '
                        'Apache Commons VFS Project at http://jakarta.apache.org/  '
                        'commons/ vfs/ filesystems.html.',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:fileUrl'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'fileUrl',
         'owner': 'RemoteDataObject',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nfo:fileUrl',
         'title': 'fileUrl'} })
    hasHash: Optional[list[str]] = Field(default=None, title="hasHash", description="""Links the file with it's hash value.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'},
                         'userVisible': {'tag': 'userVisible', 'value': 'false'}},
         'description': "Links the file with it's hash value.",
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:hasHash'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'hasHash',
         'owner': 'RemoteDataObject',
         'range': 'FileHash',
         'required': False,
         'slot_uri': 'nfo:hasHash',
         'title': 'hasHash'} })
    permissions: Optional[str] = Field(default=None, title="permissions", description="""A string containing the permissions of a file. A feature common in many UNIX-like operating systems.""", json_schema_extra = { "linkml_meta": {'description': 'A string containing the permissions of a file. A feature '
                        'common in many UNIX-like operating systems.',
         'domain': 'FileDataObject',
         'domain_of': ['FileDataObject'],
         'exact_mappings': ['legacy_nfo:permissions'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'permissions',
         'owner': 'RemoteDataObject',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:permissions',
         'title': 'permissions'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'RemoteDataObject',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class RemotePortAddress(Resource):
    """
    An address specifying a remote host and port. Such an address can be interpreted in many ways (examples of such interpretations include mailboxes, websites, remote calendars or filesystems), depending on an interpretation, various kinds of data may be extracted from such an address.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nie#DataObject'],
         'class_uri': 'nfo:RemotePortAddress',
         'description': 'An address specifying a remote host and port. Such an address '
                        'can be interpreted in many ways (examples of such '
                        'interpretations include mailboxes, websites, remote calendars '
                        'or filesystems), depending on an interpretation, various '
                        'kinds of data may be extracted from such an address.',
         'exact_mappings': ['legacy_nfo:RemotePortAddress'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Resource',
         'name': 'RemotePortAddress',
         'title': 'RemotePortAddress'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'RemotePortAddress',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Software(Resource):
    """
    A piece of software. Examples may include applications and the operating system. This interpretation most commonly applies to SoftwareItems.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nao#Agent',
                            'https://w3id.org/semanticdesktop/nie#InformationElement'],
         'class_uri': 'nfo:Software',
         'description': 'A piece of software. Examples may include applications and '
                        'the operating system. This interpretation most commonly '
                        'applies to SoftwareItems.',
         'exact_mappings': ['legacy_nfo:Software'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Resource',
         'name': 'Software',
         'slots': ['conflicts', 'supercedes'],
         'title': 'Software'})

    conflicts: Optional[list[str]] = Field(default=None, title="conflicts", description="""States that a piece of software is in conflict with another piece of software.""", json_schema_extra = { "linkml_meta": {'description': 'States that a piece of software is in conflict with another '
                        'piece of software.',
         'domain': 'Software',
         'domain_of': ['Software'],
         'exact_mappings': ['legacy_nfo:conflicts'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'conflicts',
         'owner': 'Software',
         'range': 'Software',
         'required': False,
         'slot_uri': 'nfo:conflicts',
         'title': 'conflicts'} })
    supercedes: Optional[list[str]] = Field(default=None, title="supercedes", description="""States that a piece of software supercedes another piece of software.""", json_schema_extra = { "linkml_meta": {'description': 'States that a piece of software supercedes another piece of '
                        'software.',
         'domain': 'Software',
         'domain_of': ['Software'],
         'exact_mappings': ['legacy_nfo:supercedes'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'supercedes',
         'owner': 'Software',
         'range': 'Software',
         'required': False,
         'slot_uri': 'nfo:supercedes',
         'title': 'supercedes'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Software',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Application(Software):
    """
    An application
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:Application',
         'description': 'An application',
         'exact_mappings': ['legacy_nfo:Application'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Software',
         'name': 'Application',
         'title': 'Application'})

    conflicts: Optional[list[str]] = Field(default=None, title="conflicts", description="""States that a piece of software is in conflict with another piece of software.""", json_schema_extra = { "linkml_meta": {'description': 'States that a piece of software is in conflict with another '
                        'piece of software.',
         'domain': 'Software',
         'domain_of': ['Software'],
         'exact_mappings': ['legacy_nfo:conflicts'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'conflicts',
         'owner': 'Application',
         'range': 'Software',
         'required': False,
         'slot_uri': 'nfo:conflicts',
         'title': 'conflicts'} })
    supercedes: Optional[list[str]] = Field(default=None, title="supercedes", description="""States that a piece of software supercedes another piece of software.""", json_schema_extra = { "linkml_meta": {'description': 'States that a piece of software supercedes another piece of '
                        'software.',
         'domain': 'Software',
         'domain_of': ['Software'],
         'exact_mappings': ['legacy_nfo:supercedes'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'supercedes',
         'owner': 'Application',
         'range': 'Software',
         'required': False,
         'slot_uri': 'nfo:supercedes',
         'title': 'supercedes'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Application',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class OperatingSystem(Software):
    """
    An OperatingSystem
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:OperatingSystem',
         'description': 'An OperatingSystem',
         'exact_mappings': ['legacy_nfo:OperatingSystem'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Software',
         'name': 'OperatingSystem',
         'title': 'OperatingSystem'})

    conflicts: Optional[list[str]] = Field(default=None, title="conflicts", description="""States that a piece of software is in conflict with another piece of software.""", json_schema_extra = { "linkml_meta": {'description': 'States that a piece of software is in conflict with another '
                        'piece of software.',
         'domain': 'Software',
         'domain_of': ['Software'],
         'exact_mappings': ['legacy_nfo:conflicts'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'conflicts',
         'owner': 'OperatingSystem',
         'range': 'Software',
         'required': False,
         'slot_uri': 'nfo:conflicts',
         'title': 'conflicts'} })
    supercedes: Optional[list[str]] = Field(default=None, title="supercedes", description="""States that a piece of software supercedes another piece of software.""", json_schema_extra = { "linkml_meta": {'description': 'States that a piece of software supercedes another piece of '
                        'software.',
         'domain': 'Software',
         'domain_of': ['Software'],
         'exact_mappings': ['legacy_nfo:supercedes'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'supercedes',
         'owner': 'OperatingSystem',
         'range': 'Software',
         'required': False,
         'slot_uri': 'nfo:supercedes',
         'title': 'supercedes'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'OperatingSystem',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class SoftwareItem(Resource):
    """
    A DataObject representing a piece of software. Examples of interpretations of a SoftwareItem include an Application and an OperatingSystem.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nie#DataObject'],
         'class_uri': 'nfo:SoftwareItem',
         'description': 'A DataObject representing a piece of software. Examples of '
                        'interpretations of a SoftwareItem include an Application and '
                        'an OperatingSystem.',
         'exact_mappings': ['legacy_nfo:SoftwareItem'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Resource',
         'name': 'SoftwareItem',
         'title': 'SoftwareItem'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'SoftwareItem',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class SoftwareService(Resource):
    """
    A service published by a piece of software, either by an operating system or an application. Examples of such services may include calendar, addressbook and mailbox managed by a PIM application. This category is introduced to distinguish between data available directly from the applications (Via some Interprocess Communication Mechanisms) and data available from files on a disk. In either case both DataObjects would receive a similar interpretation (e.g. a Mailbox) and wouldn't differ on the content level.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nie#DataObject'],
         'class_uri': 'nfo:SoftwareService',
         'description': 'A service published by a piece of software, either by an '
                        'operating system or an application. Examples of such services '
                        'may include calendar, addressbook and mailbox managed by a '
                        'PIM application. This category is introduced to distinguish '
                        'between data available directly from the applications (Via '
                        'some Interprocess Communication Mechanisms) and data '
                        'available from files on a disk. In either case both '
                        'DataObjects would receive a similar interpretation (e.g. a '
                        "Mailbox) and wouldn't differ on the content level.",
         'exact_mappings': ['legacy_nfo:SoftwareService'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Resource',
         'name': 'SoftwareService',
         'title': 'SoftwareService'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'SoftwareService',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Spreadsheet(Document):
    """
    A spreadsheet, created by a spreadsheet application. Examples might include Gnumeric, OpenOffice Calc or MS Excel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:Spreadsheet',
         'description': 'A spreadsheet, created by a spreadsheet application. Examples '
                        'might include Gnumeric, OpenOffice Calc or MS Excel.',
         'exact_mappings': ['legacy_nfo:Spreadsheet'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Document',
         'name': 'Spreadsheet',
         'title': 'Spreadsheet'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Spreadsheet',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class TextDocument(Document):
    """
    A text document
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:TextDocument',
         'description': 'A text document',
         'exact_mappings': ['legacy_nfo:TextDocument'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Document',
         'name': 'TextDocument',
         'slots': ['characterCount', 'lineCount', 'wordCount'],
         'title': 'TextDocument'})

    characterCount: Optional[int] = Field(default=None, title="characterCount", description="""The amount of characters in the document.""", json_schema_extra = { "linkml_meta": {'description': 'The amount of characters in the document.',
         'domain': 'TextDocument',
         'domain_of': ['TextDocument'],
         'exact_mappings': ['legacy_nfo:characterCount'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'characterCount',
         'owner': 'TextDocument',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:characterCount',
         'title': 'characterCount'} })
    lineCount: Optional[int] = Field(default=None, title="lineCount", description="""The amount of lines in a text document""", json_schema_extra = { "linkml_meta": {'description': 'The amount of lines in a text document',
         'domain': 'TextDocument',
         'domain_of': ['TextDocument'],
         'exact_mappings': ['legacy_nfo:lineCount'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'lineCount',
         'owner': 'TextDocument',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:lineCount',
         'title': 'lineCount'} })
    wordCount: Optional[int] = Field(default=None, title="wordCount", description="""The amount of words in a text document.""", json_schema_extra = { "linkml_meta": {'description': 'The amount of words in a text document.',
         'domain': 'TextDocument',
         'domain_of': ['TextDocument'],
         'exact_mappings': ['legacy_nfo:wordCount'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'wordCount',
         'owner': 'TextDocument',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:wordCount',
         'title': 'wordCount'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'TextDocument',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class PaginatedTextDocument(TextDocument):
    """
    A file containing a text document, that is unambiguously divided into pages. Examples might include PDF, DOC, PS, DVI etc.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:PaginatedTextDocument',
         'description': 'A file containing a text document, that is unambiguously '
                        'divided into pages. Examples might include PDF, DOC, PS, DVI '
                        'etc.',
         'exact_mappings': ['legacy_nfo:PaginatedTextDocument'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'TextDocument',
         'name': 'PaginatedTextDocument',
         'slots': ['pageCount'],
         'title': 'PaginatedTextDocument'})

    pageCount: Optional[int] = Field(default=None, title="pageCount", description="""Number of pages.""", json_schema_extra = { "linkml_meta": {'description': 'Number of pages.',
         'domain': 'PaginatedTextDocument',
         'domain_of': ['PaginatedTextDocument'],
         'exact_mappings': ['legacy_nfo:pageCount'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'pageCount',
         'owner': 'PaginatedTextDocument',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:pageCount',
         'title': 'pageCount'} })
    characterCount: Optional[int] = Field(default=None, title="characterCount", description="""The amount of characters in the document.""", json_schema_extra = { "linkml_meta": {'description': 'The amount of characters in the document.',
         'domain': 'TextDocument',
         'domain_of': ['TextDocument'],
         'exact_mappings': ['legacy_nfo:characterCount'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'characterCount',
         'owner': 'PaginatedTextDocument',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:characterCount',
         'title': 'characterCount'} })
    lineCount: Optional[int] = Field(default=None, title="lineCount", description="""The amount of lines in a text document""", json_schema_extra = { "linkml_meta": {'description': 'The amount of lines in a text document',
         'domain': 'TextDocument',
         'domain_of': ['TextDocument'],
         'exact_mappings': ['legacy_nfo:lineCount'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'lineCount',
         'owner': 'PaginatedTextDocument',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:lineCount',
         'title': 'lineCount'} })
    wordCount: Optional[int] = Field(default=None, title="wordCount", description="""The amount of words in a text document.""", json_schema_extra = { "linkml_meta": {'description': 'The amount of words in a text document.',
         'domain': 'TextDocument',
         'domain_of': ['TextDocument'],
         'exact_mappings': ['legacy_nfo:wordCount'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'wordCount',
         'owner': 'PaginatedTextDocument',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:wordCount',
         'title': 'wordCount'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'PaginatedTextDocument',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class PlainTextDocument(TextDocument):
    """
    A file containing plain text (ASCII, Unicode or other encodings). Examples may include TXT, HTML, XML, program source code etc.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:PlainTextDocument',
         'description': 'A file containing plain text (ASCII, Unicode or other '
                        'encodings). Examples may include TXT, HTML, XML, program '
                        'source code etc.',
         'exact_mappings': ['legacy_nfo:PlainTextDocument'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'TextDocument',
         'name': 'PlainTextDocument',
         'title': 'PlainTextDocument'})

    characterCount: Optional[int] = Field(default=None, title="characterCount", description="""The amount of characters in the document.""", json_schema_extra = { "linkml_meta": {'description': 'The amount of characters in the document.',
         'domain': 'TextDocument',
         'domain_of': ['TextDocument'],
         'exact_mappings': ['legacy_nfo:characterCount'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'characterCount',
         'owner': 'PlainTextDocument',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:characterCount',
         'title': 'characterCount'} })
    lineCount: Optional[int] = Field(default=None, title="lineCount", description="""The amount of lines in a text document""", json_schema_extra = { "linkml_meta": {'description': 'The amount of lines in a text document',
         'domain': 'TextDocument',
         'domain_of': ['TextDocument'],
         'exact_mappings': ['legacy_nfo:lineCount'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'lineCount',
         'owner': 'PlainTextDocument',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:lineCount',
         'title': 'lineCount'} })
    wordCount: Optional[int] = Field(default=None, title="wordCount", description="""The amount of words in a text document.""", json_schema_extra = { "linkml_meta": {'description': 'The amount of words in a text document.',
         'domain': 'TextDocument',
         'domain_of': ['TextDocument'],
         'exact_mappings': ['legacy_nfo:wordCount'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'wordCount',
         'owner': 'PlainTextDocument',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:wordCount',
         'title': 'wordCount'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'PlainTextDocument',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class HtmlDocument(PlainTextDocument):
    """
    A HTML document, may contain links to other files.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:HtmlDocument',
         'description': 'A HTML document, may contain links to other files.',
         'exact_mappings': ['legacy_nfo:HtmlDocument'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'PlainTextDocument',
         'name': 'HtmlDocument',
         'title': 'HtmlDocument'})

    characterCount: Optional[int] = Field(default=None, title="characterCount", description="""The amount of characters in the document.""", json_schema_extra = { "linkml_meta": {'description': 'The amount of characters in the document.',
         'domain': 'TextDocument',
         'domain_of': ['TextDocument'],
         'exact_mappings': ['legacy_nfo:characterCount'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'characterCount',
         'owner': 'HtmlDocument',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:characterCount',
         'title': 'characterCount'} })
    lineCount: Optional[int] = Field(default=None, title="lineCount", description="""The amount of lines in a text document""", json_schema_extra = { "linkml_meta": {'description': 'The amount of lines in a text document',
         'domain': 'TextDocument',
         'domain_of': ['TextDocument'],
         'exact_mappings': ['legacy_nfo:lineCount'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'lineCount',
         'owner': 'HtmlDocument',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:lineCount',
         'title': 'lineCount'} })
    wordCount: Optional[int] = Field(default=None, title="wordCount", description="""The amount of words in a text document.""", json_schema_extra = { "linkml_meta": {'description': 'The amount of words in a text document.',
         'domain': 'TextDocument',
         'domain_of': ['TextDocument'],
         'exact_mappings': ['legacy_nfo:wordCount'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'wordCount',
         'owner': 'HtmlDocument',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:wordCount',
         'title': 'wordCount'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'HtmlDocument',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class SourceCode(PlainTextDocument):
    """
    Code in a compilable or interpreted programming language.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:SourceCode',
         'description': 'Code in a compilable or interpreted programming language.',
         'exact_mappings': ['legacy_nfo:SourceCode'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'PlainTextDocument',
         'name': 'SourceCode',
         'slots': ['commentCharacterCount',
                   'definesClass',
                   'definesFunction',
                   'definesGlobalVariable',
                   'programmingLanguage'],
         'title': 'SourceCode'})

    commentCharacterCount: Optional[int] = Field(default=None, title="commentCharacterCount", description="""The amount of character in comments i.e. characters ignored by the compiler/interpreter.""", json_schema_extra = { "linkml_meta": {'description': 'The amount of character in comments i.e. characters ignored '
                        'by the compiler/interpreter.',
         'domain': 'SourceCode',
         'domain_of': ['SourceCode'],
         'exact_mappings': ['legacy_nfo:commentCharacterCount'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'commentCharacterCount',
         'owner': 'SourceCode',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:commentCharacterCount',
         'title': 'commentCharacterCount'} })
    definesClass: Optional[list[str]] = Field(default=None, title="definesClass", description="""Name of a class defined in the source code file.""", json_schema_extra = { "linkml_meta": {'description': 'Name of a class defined in the source code file.',
         'domain': 'SourceCode',
         'domain_of': ['SourceCode'],
         'exact_mappings': ['legacy_nfo:definesClass'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'definesClass',
         'owner': 'SourceCode',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:definesClass',
         'title': 'definesClass'} })
    definesFunction: Optional[list[str]] = Field(default=None, title="definesFunction", description="""A name of a function/method defined in the given source code file.""", json_schema_extra = { "linkml_meta": {'description': 'A name of a function/method defined in the given source code '
                        'file.',
         'domain': 'SourceCode',
         'domain_of': ['SourceCode'],
         'exact_mappings': ['legacy_nfo:definesFunction'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'definesFunction',
         'owner': 'SourceCode',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:definesFunction',
         'title': 'definesFunction'} })
    definesGlobalVariable: Optional[list[str]] = Field(default=None, title="definesGlobalVariable", description="""Name of a global variable defined within the source code file.""", json_schema_extra = { "linkml_meta": {'description': 'Name of a global variable defined within the source code '
                        'file.',
         'domain': 'SourceCode',
         'domain_of': ['SourceCode'],
         'exact_mappings': ['legacy_nfo:definesGlobalVariable'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'definesGlobalVariable',
         'owner': 'SourceCode',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:definesGlobalVariable',
         'title': 'definesGlobalVariable'} })
    programmingLanguage: Optional[list[str]] = Field(default=None, title="programmingLanguage", description="""Indicates the name of the programming language this source code file is written in. Examples might include 'C', 'C++', 'Java' etc.""", json_schema_extra = { "linkml_meta": {'description': 'Indicates the name of the programming language this source '
                        "code file is written in. Examples might include 'C', 'C++', "
                        "'Java' etc.",
         'domain': 'SourceCode',
         'domain_of': ['SourceCode'],
         'exact_mappings': ['legacy_nfo:programmingLanguage'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'programmingLanguage',
         'owner': 'SourceCode',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:programmingLanguage',
         'title': 'programmingLanguage'} })
    characterCount: Optional[int] = Field(default=None, title="characterCount", description="""The amount of characters in the document.""", json_schema_extra = { "linkml_meta": {'description': 'The amount of characters in the document.',
         'domain': 'TextDocument',
         'domain_of': ['TextDocument'],
         'exact_mappings': ['legacy_nfo:characterCount'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'characterCount',
         'owner': 'SourceCode',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:characterCount',
         'title': 'characterCount'} })
    lineCount: Optional[int] = Field(default=None, title="lineCount", description="""The amount of lines in a text document""", json_schema_extra = { "linkml_meta": {'description': 'The amount of lines in a text document',
         'domain': 'TextDocument',
         'domain_of': ['TextDocument'],
         'exact_mappings': ['legacy_nfo:lineCount'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'lineCount',
         'owner': 'SourceCode',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:lineCount',
         'title': 'lineCount'} })
    wordCount: Optional[int] = Field(default=None, title="wordCount", description="""The amount of words in a text document.""", json_schema_extra = { "linkml_meta": {'description': 'The amount of words in a text document.',
         'domain': 'TextDocument',
         'domain_of': ['TextDocument'],
         'exact_mappings': ['legacy_nfo:wordCount'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'wordCount',
         'owner': 'SourceCode',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:wordCount',
         'title': 'wordCount'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'SourceCode',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Trash(DataContainer):
    """
    Represents a container for deleted files, a feature common in modern operating systems.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:Trash',
         'description': 'Represents a container for deleted files, a feature common in '
                        'modern operating systems.',
         'exact_mappings': ['legacy_nfo:Trash'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'DataContainer',
         'name': 'Trash',
         'title': 'Trash'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Trash',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Visual(Media):
    """
    File containing visual content.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:Visual',
         'description': 'File containing visual content.',
         'exact_mappings': ['legacy_nfo:Visual'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Media',
         'name': 'Visual',
         'slots': ['aspectRatio', 'colorDepth', 'height', 'interlaceMode', 'width'],
         'title': 'Visual'})

    aspectRatio: Optional[float] = Field(default=None, title="aspectRatio", description="""Visual content aspect ratio. (Width divided by Height)""", json_schema_extra = { "linkml_meta": {'description': 'Visual content aspect ratio. (Width divided by Height)',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:aspectRatio'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'aspectRatio',
         'owner': 'Visual',
         'range': 'float',
         'required': False,
         'slot_uri': 'nfo:aspectRatio',
         'title': 'aspectRatio'} })
    colorDepth: Optional[int] = Field(default=None, title="colorDepth", description="""Amount of bits used to express the color of each pixel.""", json_schema_extra = { "linkml_meta": {'description': 'Amount of bits used to express the color of each pixel.',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:colorDepth'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'bitDepth',
         'multivalued': False,
         'name': 'colorDepth',
         'owner': 'Visual',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:colorDepth',
         'title': 'colorDepth'} })
    height: Optional[int] = Field(default=None, title="height", description="""Visual content height in pixels.""", json_schema_extra = { "linkml_meta": {'description': 'Visual content height in pixels.',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:height'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'height',
         'owner': 'Visual',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:height',
         'title': 'height'} })
    interlaceMode: Optional[bool] = Field(default=None, title="interlaceMode", description="""True if the image is interlaced, false if not.""", json_schema_extra = { "linkml_meta": {'description': 'True if the image is interlaced, false if not.',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:interlaceMode'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'interlaceMode',
         'owner': 'Visual',
         'range': 'boolean',
         'required': False,
         'slot_uri': 'nfo:interlaceMode',
         'title': 'interlaceMode'} })
    width: Optional[int] = Field(default=None, title="width", description="""Visual content width in pixels.""", json_schema_extra = { "linkml_meta": {'description': 'Visual content width in pixels.',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:width'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'width',
         'owner': 'Visual',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:width',
         'title': 'width'} })
    averageBitrate: Optional[list[float]] = Field(default=None, title="averageBitrate", description="""The average overall bitrate of a media container. (i.e. the size of the piece of media in bits, divided by it's duration expressed in seconds).""", json_schema_extra = { "linkml_meta": {'description': 'The average overall bitrate of a media container. (i.e. the '
                        "size of the piece of media in bits, divided by it's duration "
                        'expressed in seconds).',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:averageBitrate'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'rate',
         'multivalued': True,
         'name': 'averageBitrate',
         'owner': 'Visual',
         'range': 'float',
         'required': False,
         'slot_uri': 'nfo:averageBitrate',
         'title': 'averageBitrate'} })
    bitDepth: Optional[str] = Field(default=None, title="bitDepth", description="""A common superproperty for all properties signifying the amount of bits for an atomic unit of data. Examples of subproperties may include bitsPerSample and bitsPerPixel""", json_schema_extra = { "linkml_meta": {'description': 'A common superproperty for all properties signifying the '
                        'amount of bits for an atomic unit of data. Examples of '
                        'subproperties may include bitsPerSample and bitsPerPixel',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:bitDepth'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'bitDepth',
         'owner': 'Visual',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:bitDepth',
         'title': 'bitDepth'} })
    bitrateType: Optional[str] = Field(default=None, title="bitrateType", description="""The type of the bitrate. Examples may include CBR and VBR.""", json_schema_extra = { "linkml_meta": {'description': 'The type of the bitrate. Examples may include CBR and VBR.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:bitrateType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'bitrateType',
         'owner': 'Visual',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:bitrateType',
         'title': 'bitrateType'} })
    codec: Optional[list[str]] = Field(default=None, title="codec", description="""The name of the codec necessary to decode a piece of media.""", json_schema_extra = { "linkml_meta": {'description': 'The name of the codec necessary to decode a piece of media.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:codec'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'codec',
         'owner': 'Visual',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:codec',
         'title': 'codec'} })
    compressionType: Optional[str] = Field(default=None, title="compressionType", description="""The type of the compression. Values include, 'lossy' and 'lossless'.""", json_schema_extra = { "linkml_meta": {'description': "The type of the compression. Values include, 'lossy' and "
                        "'lossless'.",
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:compressionType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'compressionType',
         'owner': 'Visual',
         'range': 'CompressionType',
         'required': False,
         'slot_uri': 'nfo:compressionType',
         'title': 'compressionType'} })
    count: Optional[list[int]] = Field(default=None, title="count", description="""A common superproperty for all properties signifying the amount of atomic media data units. Examples of subproperties may include sampleCount and frameCount.""", json_schema_extra = { "linkml_meta": {'description': 'A common superproperty for all properties signifying the '
                        'amount of atomic media data units. Examples of subproperties '
                        'may include sampleCount and frameCount.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:count'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'count',
         'owner': 'Visual',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:count',
         'title': 'count'} })
    duration: Optional[str] = Field(default=None, title="duration", description="""Duration of a media piece.""", json_schema_extra = { "linkml_meta": {'description': 'Duration of a media piece.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:duration'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'duration',
         'owner': 'Visual',
         'range': 'xsdDuration',
         'required': False,
         'slot_uri': 'nfo:duration',
         'title': 'duration'} })
    hasMediaStream: Optional[list[str]] = Field(default=None, title="hasMediaStream", description="""Connects a media container with a single media stream contained within.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#DataObject'}},
         'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasPart'],
         'description': 'Connects a media container with a single media stream '
                        'contained within.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:hasMediaStream'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'hasMediaStream',
         'owner': 'Visual',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nfo:hasMediaStream',
         'title': 'hasMediaStream'} })
    rate: Optional[list[float]] = Field(default=None, title="rate", description="""A common superproperty for all properties specifying the media rate. Examples of subproperties may include frameRate for video and sampleRate for audio. This property is expressed in units per second.""", json_schema_extra = { "linkml_meta": {'description': 'A common superproperty for all properties specifying the '
                        'media rate. Examples of subproperties may include frameRate '
                        'for video and sampleRate for audio. This property is '
                        'expressed in units per second.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:rate'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'rate',
         'owner': 'Visual',
         'range': 'float',
         'required': False,
         'slot_uri': 'nfo:rate',
         'title': 'rate'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Visual',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Image(Visual):
    """
    A file containing an image.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:Image',
         'description': 'A file containing an image.',
         'exact_mappings': ['legacy_nfo:Image'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Visual',
         'name': 'Image',
         'slots': ['depicts', 'horizontalResolution', 'verticalResolution'],
         'title': 'Image'})

    depicts: Optional[list[str]] = Field(default=None, title="depicts", description="""Relates an image to the information elements it depicts.""", json_schema_extra = { "linkml_meta": {'description': 'Relates an image to the information elements it depicts.',
         'domain': 'Image',
         'domain_of': ['Image'],
         'exact_mappings': ['legacy_nfo:depicts'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'inverse': 'depiction',
         'multivalued': True,
         'name': 'depicts',
         'owner': 'Image',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nfo:depicts',
         'title': 'depicts'} })
    horizontalResolution: Optional[int] = Field(default=None, title="horizontalResolution", description="""Horizontal resolution of an image (if printed). Expressed in DPI.""", json_schema_extra = { "linkml_meta": {'description': 'Horizontal resolution of an image (if printed). Expressed in '
                        'DPI.',
         'domain': 'Image',
         'domain_of': ['Image'],
         'exact_mappings': ['legacy_nfo:horizontalResolution'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'horizontalResolution',
         'owner': 'Image',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:horizontalResolution',
         'title': 'horizontalResolution'} })
    verticalResolution: Optional[int] = Field(default=None, title="verticalResolution", description="""Vertical resolution of an Image (if printed). Expressed in DPI""", json_schema_extra = { "linkml_meta": {'description': 'Vertical resolution of an Image (if printed). Expressed in '
                        'DPI',
         'domain': 'Image',
         'domain_of': ['Image'],
         'exact_mappings': ['legacy_nfo:verticalResolution'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'verticalResolution',
         'owner': 'Image',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:verticalResolution',
         'title': 'verticalResolution'} })
    aspectRatio: Optional[float] = Field(default=None, title="aspectRatio", description="""Visual content aspect ratio. (Width divided by Height)""", json_schema_extra = { "linkml_meta": {'description': 'Visual content aspect ratio. (Width divided by Height)',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:aspectRatio'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'aspectRatio',
         'owner': 'Image',
         'range': 'float',
         'required': False,
         'slot_uri': 'nfo:aspectRatio',
         'title': 'aspectRatio'} })
    colorDepth: Optional[int] = Field(default=None, title="colorDepth", description="""Amount of bits used to express the color of each pixel.""", json_schema_extra = { "linkml_meta": {'description': 'Amount of bits used to express the color of each pixel.',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:colorDepth'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'bitDepth',
         'multivalued': False,
         'name': 'colorDepth',
         'owner': 'Image',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:colorDepth',
         'title': 'colorDepth'} })
    height: Optional[int] = Field(default=None, title="height", description="""Visual content height in pixels.""", json_schema_extra = { "linkml_meta": {'description': 'Visual content height in pixels.',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:height'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'height',
         'owner': 'Image',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:height',
         'title': 'height'} })
    interlaceMode: Optional[bool] = Field(default=None, title="interlaceMode", description="""True if the image is interlaced, false if not.""", json_schema_extra = { "linkml_meta": {'description': 'True if the image is interlaced, false if not.',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:interlaceMode'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'interlaceMode',
         'owner': 'Image',
         'range': 'boolean',
         'required': False,
         'slot_uri': 'nfo:interlaceMode',
         'title': 'interlaceMode'} })
    width: Optional[int] = Field(default=None, title="width", description="""Visual content width in pixels.""", json_schema_extra = { "linkml_meta": {'description': 'Visual content width in pixels.',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:width'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'width',
         'owner': 'Image',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:width',
         'title': 'width'} })
    averageBitrate: Optional[list[float]] = Field(default=None, title="averageBitrate", description="""The average overall bitrate of a media container. (i.e. the size of the piece of media in bits, divided by it's duration expressed in seconds).""", json_schema_extra = { "linkml_meta": {'description': 'The average overall bitrate of a media container. (i.e. the '
                        "size of the piece of media in bits, divided by it's duration "
                        'expressed in seconds).',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:averageBitrate'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'rate',
         'multivalued': True,
         'name': 'averageBitrate',
         'owner': 'Image',
         'range': 'float',
         'required': False,
         'slot_uri': 'nfo:averageBitrate',
         'title': 'averageBitrate'} })
    bitDepth: Optional[str] = Field(default=None, title="bitDepth", description="""A common superproperty for all properties signifying the amount of bits for an atomic unit of data. Examples of subproperties may include bitsPerSample and bitsPerPixel""", json_schema_extra = { "linkml_meta": {'description': 'A common superproperty for all properties signifying the '
                        'amount of bits for an atomic unit of data. Examples of '
                        'subproperties may include bitsPerSample and bitsPerPixel',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:bitDepth'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'bitDepth',
         'owner': 'Image',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:bitDepth',
         'title': 'bitDepth'} })
    bitrateType: Optional[str] = Field(default=None, title="bitrateType", description="""The type of the bitrate. Examples may include CBR and VBR.""", json_schema_extra = { "linkml_meta": {'description': 'The type of the bitrate. Examples may include CBR and VBR.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:bitrateType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'bitrateType',
         'owner': 'Image',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:bitrateType',
         'title': 'bitrateType'} })
    codec: Optional[list[str]] = Field(default=None, title="codec", description="""The name of the codec necessary to decode a piece of media.""", json_schema_extra = { "linkml_meta": {'description': 'The name of the codec necessary to decode a piece of media.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:codec'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'codec',
         'owner': 'Image',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:codec',
         'title': 'codec'} })
    compressionType: Optional[str] = Field(default=None, title="compressionType", description="""The type of the compression. Values include, 'lossy' and 'lossless'.""", json_schema_extra = { "linkml_meta": {'description': "The type of the compression. Values include, 'lossy' and "
                        "'lossless'.",
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:compressionType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'compressionType',
         'owner': 'Image',
         'range': 'CompressionType',
         'required': False,
         'slot_uri': 'nfo:compressionType',
         'title': 'compressionType'} })
    count: Optional[list[int]] = Field(default=None, title="count", description="""A common superproperty for all properties signifying the amount of atomic media data units. Examples of subproperties may include sampleCount and frameCount.""", json_schema_extra = { "linkml_meta": {'description': 'A common superproperty for all properties signifying the '
                        'amount of atomic media data units. Examples of subproperties '
                        'may include sampleCount and frameCount.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:count'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'count',
         'owner': 'Image',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:count',
         'title': 'count'} })
    duration: Optional[str] = Field(default=None, title="duration", description="""Duration of a media piece.""", json_schema_extra = { "linkml_meta": {'description': 'Duration of a media piece.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:duration'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'duration',
         'owner': 'Image',
         'range': 'xsdDuration',
         'required': False,
         'slot_uri': 'nfo:duration',
         'title': 'duration'} })
    hasMediaStream: Optional[list[str]] = Field(default=None, title="hasMediaStream", description="""Connects a media container with a single media stream contained within.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#DataObject'}},
         'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasPart'],
         'description': 'Connects a media container with a single media stream '
                        'contained within.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:hasMediaStream'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'hasMediaStream',
         'owner': 'Image',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nfo:hasMediaStream',
         'title': 'hasMediaStream'} })
    rate: Optional[list[float]] = Field(default=None, title="rate", description="""A common superproperty for all properties specifying the media rate. Examples of subproperties may include frameRate for video and sampleRate for audio. This property is expressed in units per second.""", json_schema_extra = { "linkml_meta": {'description': 'A common superproperty for all properties specifying the '
                        'media rate. Examples of subproperties may include frameRate '
                        'for video and sampleRate for audio. This property is '
                        'expressed in units per second.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:rate'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'rate',
         'owner': 'Image',
         'range': 'float',
         'required': False,
         'slot_uri': 'nfo:rate',
         'title': 'rate'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Image',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Icon(Image):
    """
    An Icon (regardless of whether it's a raster or a vector icon. A resource representing an icon could have two types (Icon and Raster, or Icon and Vector) if required.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:Icon',
         'description': "An Icon (regardless of whether it's a raster or a vector "
                        'icon. A resource representing an icon could have two types '
                        '(Icon and Raster, or Icon and Vector) if required.',
         'exact_mappings': ['legacy_nfo:Icon'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Image',
         'name': 'Icon',
         'title': 'Icon'})

    depicts: Optional[list[str]] = Field(default=None, title="depicts", description="""Relates an image to the information elements it depicts.""", json_schema_extra = { "linkml_meta": {'description': 'Relates an image to the information elements it depicts.',
         'domain': 'Image',
         'domain_of': ['Image'],
         'exact_mappings': ['legacy_nfo:depicts'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'inverse': 'depiction',
         'multivalued': True,
         'name': 'depicts',
         'owner': 'Icon',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nfo:depicts',
         'title': 'depicts'} })
    horizontalResolution: Optional[int] = Field(default=None, title="horizontalResolution", description="""Horizontal resolution of an image (if printed). Expressed in DPI.""", json_schema_extra = { "linkml_meta": {'description': 'Horizontal resolution of an image (if printed). Expressed in '
                        'DPI.',
         'domain': 'Image',
         'domain_of': ['Image'],
         'exact_mappings': ['legacy_nfo:horizontalResolution'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'horizontalResolution',
         'owner': 'Icon',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:horizontalResolution',
         'title': 'horizontalResolution'} })
    verticalResolution: Optional[int] = Field(default=None, title="verticalResolution", description="""Vertical resolution of an Image (if printed). Expressed in DPI""", json_schema_extra = { "linkml_meta": {'description': 'Vertical resolution of an Image (if printed). Expressed in '
                        'DPI',
         'domain': 'Image',
         'domain_of': ['Image'],
         'exact_mappings': ['legacy_nfo:verticalResolution'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'verticalResolution',
         'owner': 'Icon',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:verticalResolution',
         'title': 'verticalResolution'} })
    aspectRatio: Optional[float] = Field(default=None, title="aspectRatio", description="""Visual content aspect ratio. (Width divided by Height)""", json_schema_extra = { "linkml_meta": {'description': 'Visual content aspect ratio. (Width divided by Height)',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:aspectRatio'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'aspectRatio',
         'owner': 'Icon',
         'range': 'float',
         'required': False,
         'slot_uri': 'nfo:aspectRatio',
         'title': 'aspectRatio'} })
    colorDepth: Optional[int] = Field(default=None, title="colorDepth", description="""Amount of bits used to express the color of each pixel.""", json_schema_extra = { "linkml_meta": {'description': 'Amount of bits used to express the color of each pixel.',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:colorDepth'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'bitDepth',
         'multivalued': False,
         'name': 'colorDepth',
         'owner': 'Icon',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:colorDepth',
         'title': 'colorDepth'} })
    height: Optional[int] = Field(default=None, title="height", description="""Visual content height in pixels.""", json_schema_extra = { "linkml_meta": {'description': 'Visual content height in pixels.',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:height'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'height',
         'owner': 'Icon',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:height',
         'title': 'height'} })
    interlaceMode: Optional[bool] = Field(default=None, title="interlaceMode", description="""True if the image is interlaced, false if not.""", json_schema_extra = { "linkml_meta": {'description': 'True if the image is interlaced, false if not.',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:interlaceMode'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'interlaceMode',
         'owner': 'Icon',
         'range': 'boolean',
         'required': False,
         'slot_uri': 'nfo:interlaceMode',
         'title': 'interlaceMode'} })
    width: Optional[int] = Field(default=None, title="width", description="""Visual content width in pixels.""", json_schema_extra = { "linkml_meta": {'description': 'Visual content width in pixels.',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:width'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'width',
         'owner': 'Icon',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:width',
         'title': 'width'} })
    averageBitrate: Optional[list[float]] = Field(default=None, title="averageBitrate", description="""The average overall bitrate of a media container. (i.e. the size of the piece of media in bits, divided by it's duration expressed in seconds).""", json_schema_extra = { "linkml_meta": {'description': 'The average overall bitrate of a media container. (i.e. the '
                        "size of the piece of media in bits, divided by it's duration "
                        'expressed in seconds).',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:averageBitrate'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'rate',
         'multivalued': True,
         'name': 'averageBitrate',
         'owner': 'Icon',
         'range': 'float',
         'required': False,
         'slot_uri': 'nfo:averageBitrate',
         'title': 'averageBitrate'} })
    bitDepth: Optional[str] = Field(default=None, title="bitDepth", description="""A common superproperty for all properties signifying the amount of bits for an atomic unit of data. Examples of subproperties may include bitsPerSample and bitsPerPixel""", json_schema_extra = { "linkml_meta": {'description': 'A common superproperty for all properties signifying the '
                        'amount of bits for an atomic unit of data. Examples of '
                        'subproperties may include bitsPerSample and bitsPerPixel',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:bitDepth'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'bitDepth',
         'owner': 'Icon',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:bitDepth',
         'title': 'bitDepth'} })
    bitrateType: Optional[str] = Field(default=None, title="bitrateType", description="""The type of the bitrate. Examples may include CBR and VBR.""", json_schema_extra = { "linkml_meta": {'description': 'The type of the bitrate. Examples may include CBR and VBR.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:bitrateType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'bitrateType',
         'owner': 'Icon',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:bitrateType',
         'title': 'bitrateType'} })
    codec: Optional[list[str]] = Field(default=None, title="codec", description="""The name of the codec necessary to decode a piece of media.""", json_schema_extra = { "linkml_meta": {'description': 'The name of the codec necessary to decode a piece of media.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:codec'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'codec',
         'owner': 'Icon',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:codec',
         'title': 'codec'} })
    compressionType: Optional[str] = Field(default=None, title="compressionType", description="""The type of the compression. Values include, 'lossy' and 'lossless'.""", json_schema_extra = { "linkml_meta": {'description': "The type of the compression. Values include, 'lossy' and "
                        "'lossless'.",
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:compressionType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'compressionType',
         'owner': 'Icon',
         'range': 'CompressionType',
         'required': False,
         'slot_uri': 'nfo:compressionType',
         'title': 'compressionType'} })
    count: Optional[list[int]] = Field(default=None, title="count", description="""A common superproperty for all properties signifying the amount of atomic media data units. Examples of subproperties may include sampleCount and frameCount.""", json_schema_extra = { "linkml_meta": {'description': 'A common superproperty for all properties signifying the '
                        'amount of atomic media data units. Examples of subproperties '
                        'may include sampleCount and frameCount.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:count'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'count',
         'owner': 'Icon',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:count',
         'title': 'count'} })
    duration: Optional[str] = Field(default=None, title="duration", description="""Duration of a media piece.""", json_schema_extra = { "linkml_meta": {'description': 'Duration of a media piece.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:duration'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'duration',
         'owner': 'Icon',
         'range': 'xsdDuration',
         'required': False,
         'slot_uri': 'nfo:duration',
         'title': 'duration'} })
    hasMediaStream: Optional[list[str]] = Field(default=None, title="hasMediaStream", description="""Connects a media container with a single media stream contained within.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#DataObject'}},
         'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasPart'],
         'description': 'Connects a media container with a single media stream '
                        'contained within.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:hasMediaStream'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'hasMediaStream',
         'owner': 'Icon',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nfo:hasMediaStream',
         'title': 'hasMediaStream'} })
    rate: Optional[list[float]] = Field(default=None, title="rate", description="""A common superproperty for all properties specifying the media rate. Examples of subproperties may include frameRate for video and sampleRate for audio. This property is expressed in units per second.""", json_schema_extra = { "linkml_meta": {'description': 'A common superproperty for all properties specifying the '
                        'media rate. Examples of subproperties may include frameRate '
                        'for video and sampleRate for audio. This property is '
                        'expressed in units per second.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:rate'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'rate',
         'owner': 'Icon',
         'range': 'float',
         'required': False,
         'slot_uri': 'nfo:rate',
         'title': 'rate'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Icon',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class RasterImage(Image):
    """
    A raster image.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:RasterImage',
         'description': 'A raster image.',
         'exact_mappings': ['legacy_nfo:RasterImage'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Image',
         'name': 'RasterImage',
         'slots': ['colorCount', 'paletteSize'],
         'title': 'RasterImage'})

    colorCount: Optional[int] = Field(default=None, title="color count", description="""The number of colors used/available in a raster image.""", json_schema_extra = { "linkml_meta": {'description': 'The number of colors used/available in a raster image.',
         'domain': 'RasterImage',
         'domain_of': ['RasterImage'],
         'exact_mappings': ['legacy_nfo:colorCount'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'colorCount',
         'owner': 'RasterImage',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:colorCount',
         'title': 'color count'} })
    paletteSize: Optional[int] = Field(default=None, title="palette size", description="""The number of colors defined in palette of the raster image.""", json_schema_extra = { "linkml_meta": {'description': 'The number of colors defined in palette of the raster image.',
         'domain': 'RasterImage',
         'domain_of': ['RasterImage'],
         'exact_mappings': ['legacy_nfo:paletteSize'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'paletteSize',
         'owner': 'RasterImage',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:paletteSize',
         'title': 'palette size'} })
    depicts: Optional[list[str]] = Field(default=None, title="depicts", description="""Relates an image to the information elements it depicts.""", json_schema_extra = { "linkml_meta": {'description': 'Relates an image to the information elements it depicts.',
         'domain': 'Image',
         'domain_of': ['Image'],
         'exact_mappings': ['legacy_nfo:depicts'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'inverse': 'depiction',
         'multivalued': True,
         'name': 'depicts',
         'owner': 'RasterImage',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nfo:depicts',
         'title': 'depicts'} })
    horizontalResolution: Optional[int] = Field(default=None, title="horizontalResolution", description="""Horizontal resolution of an image (if printed). Expressed in DPI.""", json_schema_extra = { "linkml_meta": {'description': 'Horizontal resolution of an image (if printed). Expressed in '
                        'DPI.',
         'domain': 'Image',
         'domain_of': ['Image'],
         'exact_mappings': ['legacy_nfo:horizontalResolution'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'horizontalResolution',
         'owner': 'RasterImage',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:horizontalResolution',
         'title': 'horizontalResolution'} })
    verticalResolution: Optional[int] = Field(default=None, title="verticalResolution", description="""Vertical resolution of an Image (if printed). Expressed in DPI""", json_schema_extra = { "linkml_meta": {'description': 'Vertical resolution of an Image (if printed). Expressed in '
                        'DPI',
         'domain': 'Image',
         'domain_of': ['Image'],
         'exact_mappings': ['legacy_nfo:verticalResolution'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'verticalResolution',
         'owner': 'RasterImage',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:verticalResolution',
         'title': 'verticalResolution'} })
    aspectRatio: Optional[float] = Field(default=None, title="aspectRatio", description="""Visual content aspect ratio. (Width divided by Height)""", json_schema_extra = { "linkml_meta": {'description': 'Visual content aspect ratio. (Width divided by Height)',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:aspectRatio'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'aspectRatio',
         'owner': 'RasterImage',
         'range': 'float',
         'required': False,
         'slot_uri': 'nfo:aspectRatio',
         'title': 'aspectRatio'} })
    colorDepth: Optional[int] = Field(default=None, title="colorDepth", description="""Amount of bits used to express the color of each pixel.""", json_schema_extra = { "linkml_meta": {'description': 'Amount of bits used to express the color of each pixel.',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:colorDepth'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'bitDepth',
         'multivalued': False,
         'name': 'colorDepth',
         'owner': 'RasterImage',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:colorDepth',
         'title': 'colorDepth'} })
    height: Optional[int] = Field(default=None, title="height", description="""Visual content height in pixels.""", json_schema_extra = { "linkml_meta": {'description': 'Visual content height in pixels.',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:height'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'height',
         'owner': 'RasterImage',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:height',
         'title': 'height'} })
    interlaceMode: Optional[bool] = Field(default=None, title="interlaceMode", description="""True if the image is interlaced, false if not.""", json_schema_extra = { "linkml_meta": {'description': 'True if the image is interlaced, false if not.',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:interlaceMode'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'interlaceMode',
         'owner': 'RasterImage',
         'range': 'boolean',
         'required': False,
         'slot_uri': 'nfo:interlaceMode',
         'title': 'interlaceMode'} })
    width: Optional[int] = Field(default=None, title="width", description="""Visual content width in pixels.""", json_schema_extra = { "linkml_meta": {'description': 'Visual content width in pixels.',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:width'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'width',
         'owner': 'RasterImage',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:width',
         'title': 'width'} })
    averageBitrate: Optional[list[float]] = Field(default=None, title="averageBitrate", description="""The average overall bitrate of a media container. (i.e. the size of the piece of media in bits, divided by it's duration expressed in seconds).""", json_schema_extra = { "linkml_meta": {'description': 'The average overall bitrate of a media container. (i.e. the '
                        "size of the piece of media in bits, divided by it's duration "
                        'expressed in seconds).',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:averageBitrate'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'rate',
         'multivalued': True,
         'name': 'averageBitrate',
         'owner': 'RasterImage',
         'range': 'float',
         'required': False,
         'slot_uri': 'nfo:averageBitrate',
         'title': 'averageBitrate'} })
    bitDepth: Optional[str] = Field(default=None, title="bitDepth", description="""A common superproperty for all properties signifying the amount of bits for an atomic unit of data. Examples of subproperties may include bitsPerSample and bitsPerPixel""", json_schema_extra = { "linkml_meta": {'description': 'A common superproperty for all properties signifying the '
                        'amount of bits for an atomic unit of data. Examples of '
                        'subproperties may include bitsPerSample and bitsPerPixel',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:bitDepth'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'bitDepth',
         'owner': 'RasterImage',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:bitDepth',
         'title': 'bitDepth'} })
    bitrateType: Optional[str] = Field(default=None, title="bitrateType", description="""The type of the bitrate. Examples may include CBR and VBR.""", json_schema_extra = { "linkml_meta": {'description': 'The type of the bitrate. Examples may include CBR and VBR.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:bitrateType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'bitrateType',
         'owner': 'RasterImage',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:bitrateType',
         'title': 'bitrateType'} })
    codec: Optional[list[str]] = Field(default=None, title="codec", description="""The name of the codec necessary to decode a piece of media.""", json_schema_extra = { "linkml_meta": {'description': 'The name of the codec necessary to decode a piece of media.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:codec'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'codec',
         'owner': 'RasterImage',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:codec',
         'title': 'codec'} })
    compressionType: Optional[str] = Field(default=None, title="compressionType", description="""The type of the compression. Values include, 'lossy' and 'lossless'.""", json_schema_extra = { "linkml_meta": {'description': "The type of the compression. Values include, 'lossy' and "
                        "'lossless'.",
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:compressionType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'compressionType',
         'owner': 'RasterImage',
         'range': 'CompressionType',
         'required': False,
         'slot_uri': 'nfo:compressionType',
         'title': 'compressionType'} })
    count: Optional[list[int]] = Field(default=None, title="count", description="""A common superproperty for all properties signifying the amount of atomic media data units. Examples of subproperties may include sampleCount and frameCount.""", json_schema_extra = { "linkml_meta": {'description': 'A common superproperty for all properties signifying the '
                        'amount of atomic media data units. Examples of subproperties '
                        'may include sampleCount and frameCount.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:count'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'count',
         'owner': 'RasterImage',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:count',
         'title': 'count'} })
    duration: Optional[str] = Field(default=None, title="duration", description="""Duration of a media piece.""", json_schema_extra = { "linkml_meta": {'description': 'Duration of a media piece.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:duration'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'duration',
         'owner': 'RasterImage',
         'range': 'xsdDuration',
         'required': False,
         'slot_uri': 'nfo:duration',
         'title': 'duration'} })
    hasMediaStream: Optional[list[str]] = Field(default=None, title="hasMediaStream", description="""Connects a media container with a single media stream contained within.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#DataObject'}},
         'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasPart'],
         'description': 'Connects a media container with a single media stream '
                        'contained within.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:hasMediaStream'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'hasMediaStream',
         'owner': 'RasterImage',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nfo:hasMediaStream',
         'title': 'hasMediaStream'} })
    rate: Optional[list[float]] = Field(default=None, title="rate", description="""A common superproperty for all properties specifying the media rate. Examples of subproperties may include frameRate for video and sampleRate for audio. This property is expressed in units per second.""", json_schema_extra = { "linkml_meta": {'description': 'A common superproperty for all properties specifying the '
                        'media rate. Examples of subproperties may include frameRate '
                        'for video and sampleRate for audio. This property is '
                        'expressed in units per second.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:rate'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'rate',
         'owner': 'RasterImage',
         'range': 'float',
         'required': False,
         'slot_uri': 'nfo:rate',
         'title': 'rate'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'RasterImage',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Cursor(RasterImage):
    """
    A Cursor.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:Cursor',
         'description': 'A Cursor.',
         'exact_mappings': ['legacy_nfo:Cursor'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'RasterImage',
         'name': 'Cursor',
         'title': 'Cursor'})

    colorCount: Optional[int] = Field(default=None, title="color count", description="""The number of colors used/available in a raster image.""", json_schema_extra = { "linkml_meta": {'description': 'The number of colors used/available in a raster image.',
         'domain': 'RasterImage',
         'domain_of': ['RasterImage'],
         'exact_mappings': ['legacy_nfo:colorCount'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'colorCount',
         'owner': 'Cursor',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:colorCount',
         'title': 'color count'} })
    paletteSize: Optional[int] = Field(default=None, title="palette size", description="""The number of colors defined in palette of the raster image.""", json_schema_extra = { "linkml_meta": {'description': 'The number of colors defined in palette of the raster image.',
         'domain': 'RasterImage',
         'domain_of': ['RasterImage'],
         'exact_mappings': ['legacy_nfo:paletteSize'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'paletteSize',
         'owner': 'Cursor',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:paletteSize',
         'title': 'palette size'} })
    depicts: Optional[list[str]] = Field(default=None, title="depicts", description="""Relates an image to the information elements it depicts.""", json_schema_extra = { "linkml_meta": {'description': 'Relates an image to the information elements it depicts.',
         'domain': 'Image',
         'domain_of': ['Image'],
         'exact_mappings': ['legacy_nfo:depicts'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'inverse': 'depiction',
         'multivalued': True,
         'name': 'depicts',
         'owner': 'Cursor',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nfo:depicts',
         'title': 'depicts'} })
    horizontalResolution: Optional[int] = Field(default=None, title="horizontalResolution", description="""Horizontal resolution of an image (if printed). Expressed in DPI.""", json_schema_extra = { "linkml_meta": {'description': 'Horizontal resolution of an image (if printed). Expressed in '
                        'DPI.',
         'domain': 'Image',
         'domain_of': ['Image'],
         'exact_mappings': ['legacy_nfo:horizontalResolution'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'horizontalResolution',
         'owner': 'Cursor',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:horizontalResolution',
         'title': 'horizontalResolution'} })
    verticalResolution: Optional[int] = Field(default=None, title="verticalResolution", description="""Vertical resolution of an Image (if printed). Expressed in DPI""", json_schema_extra = { "linkml_meta": {'description': 'Vertical resolution of an Image (if printed). Expressed in '
                        'DPI',
         'domain': 'Image',
         'domain_of': ['Image'],
         'exact_mappings': ['legacy_nfo:verticalResolution'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'verticalResolution',
         'owner': 'Cursor',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:verticalResolution',
         'title': 'verticalResolution'} })
    aspectRatio: Optional[float] = Field(default=None, title="aspectRatio", description="""Visual content aspect ratio. (Width divided by Height)""", json_schema_extra = { "linkml_meta": {'description': 'Visual content aspect ratio. (Width divided by Height)',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:aspectRatio'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'aspectRatio',
         'owner': 'Cursor',
         'range': 'float',
         'required': False,
         'slot_uri': 'nfo:aspectRatio',
         'title': 'aspectRatio'} })
    colorDepth: Optional[int] = Field(default=None, title="colorDepth", description="""Amount of bits used to express the color of each pixel.""", json_schema_extra = { "linkml_meta": {'description': 'Amount of bits used to express the color of each pixel.',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:colorDepth'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'bitDepth',
         'multivalued': False,
         'name': 'colorDepth',
         'owner': 'Cursor',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:colorDepth',
         'title': 'colorDepth'} })
    height: Optional[int] = Field(default=None, title="height", description="""Visual content height in pixels.""", json_schema_extra = { "linkml_meta": {'description': 'Visual content height in pixels.',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:height'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'height',
         'owner': 'Cursor',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:height',
         'title': 'height'} })
    interlaceMode: Optional[bool] = Field(default=None, title="interlaceMode", description="""True if the image is interlaced, false if not.""", json_schema_extra = { "linkml_meta": {'description': 'True if the image is interlaced, false if not.',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:interlaceMode'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'interlaceMode',
         'owner': 'Cursor',
         'range': 'boolean',
         'required': False,
         'slot_uri': 'nfo:interlaceMode',
         'title': 'interlaceMode'} })
    width: Optional[int] = Field(default=None, title="width", description="""Visual content width in pixels.""", json_schema_extra = { "linkml_meta": {'description': 'Visual content width in pixels.',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:width'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'width',
         'owner': 'Cursor',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:width',
         'title': 'width'} })
    averageBitrate: Optional[list[float]] = Field(default=None, title="averageBitrate", description="""The average overall bitrate of a media container. (i.e. the size of the piece of media in bits, divided by it's duration expressed in seconds).""", json_schema_extra = { "linkml_meta": {'description': 'The average overall bitrate of a media container. (i.e. the '
                        "size of the piece of media in bits, divided by it's duration "
                        'expressed in seconds).',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:averageBitrate'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'rate',
         'multivalued': True,
         'name': 'averageBitrate',
         'owner': 'Cursor',
         'range': 'float',
         'required': False,
         'slot_uri': 'nfo:averageBitrate',
         'title': 'averageBitrate'} })
    bitDepth: Optional[str] = Field(default=None, title="bitDepth", description="""A common superproperty for all properties signifying the amount of bits for an atomic unit of data. Examples of subproperties may include bitsPerSample and bitsPerPixel""", json_schema_extra = { "linkml_meta": {'description': 'A common superproperty for all properties signifying the '
                        'amount of bits for an atomic unit of data. Examples of '
                        'subproperties may include bitsPerSample and bitsPerPixel',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:bitDepth'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'bitDepth',
         'owner': 'Cursor',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:bitDepth',
         'title': 'bitDepth'} })
    bitrateType: Optional[str] = Field(default=None, title="bitrateType", description="""The type of the bitrate. Examples may include CBR and VBR.""", json_schema_extra = { "linkml_meta": {'description': 'The type of the bitrate. Examples may include CBR and VBR.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:bitrateType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'bitrateType',
         'owner': 'Cursor',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:bitrateType',
         'title': 'bitrateType'} })
    codec: Optional[list[str]] = Field(default=None, title="codec", description="""The name of the codec necessary to decode a piece of media.""", json_schema_extra = { "linkml_meta": {'description': 'The name of the codec necessary to decode a piece of media.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:codec'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'codec',
         'owner': 'Cursor',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:codec',
         'title': 'codec'} })
    compressionType: Optional[str] = Field(default=None, title="compressionType", description="""The type of the compression. Values include, 'lossy' and 'lossless'.""", json_schema_extra = { "linkml_meta": {'description': "The type of the compression. Values include, 'lossy' and "
                        "'lossless'.",
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:compressionType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'compressionType',
         'owner': 'Cursor',
         'range': 'CompressionType',
         'required': False,
         'slot_uri': 'nfo:compressionType',
         'title': 'compressionType'} })
    count: Optional[list[int]] = Field(default=None, title="count", description="""A common superproperty for all properties signifying the amount of atomic media data units. Examples of subproperties may include sampleCount and frameCount.""", json_schema_extra = { "linkml_meta": {'description': 'A common superproperty for all properties signifying the '
                        'amount of atomic media data units. Examples of subproperties '
                        'may include sampleCount and frameCount.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:count'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'count',
         'owner': 'Cursor',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:count',
         'title': 'count'} })
    duration: Optional[str] = Field(default=None, title="duration", description="""Duration of a media piece.""", json_schema_extra = { "linkml_meta": {'description': 'Duration of a media piece.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:duration'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'duration',
         'owner': 'Cursor',
         'range': 'xsdDuration',
         'required': False,
         'slot_uri': 'nfo:duration',
         'title': 'duration'} })
    hasMediaStream: Optional[list[str]] = Field(default=None, title="hasMediaStream", description="""Connects a media container with a single media stream contained within.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#DataObject'}},
         'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasPart'],
         'description': 'Connects a media container with a single media stream '
                        'contained within.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:hasMediaStream'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'hasMediaStream',
         'owner': 'Cursor',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nfo:hasMediaStream',
         'title': 'hasMediaStream'} })
    rate: Optional[list[float]] = Field(default=None, title="rate", description="""A common superproperty for all properties specifying the media rate. Examples of subproperties may include frameRate for video and sampleRate for audio. This property is expressed in units per second.""", json_schema_extra = { "linkml_meta": {'description': 'A common superproperty for all properties specifying the '
                        'media rate. Examples of subproperties may include frameRate '
                        'for video and sampleRate for audio. This property is '
                        'expressed in units per second.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:rate'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'rate',
         'owner': 'Cursor',
         'range': 'float',
         'required': False,
         'slot_uri': 'nfo:rate',
         'title': 'rate'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Cursor',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class VectorImage(Image):
    """
    The source gives no description.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:VectorImage',
         'description': 'The source gives no description.',
         'exact_mappings': ['legacy_nfo:VectorImage'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Image',
         'name': 'VectorImage',
         'title': 'VectorImage'})

    depicts: Optional[list[str]] = Field(default=None, title="depicts", description="""Relates an image to the information elements it depicts.""", json_schema_extra = { "linkml_meta": {'description': 'Relates an image to the information elements it depicts.',
         'domain': 'Image',
         'domain_of': ['Image'],
         'exact_mappings': ['legacy_nfo:depicts'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'inverse': 'depiction',
         'multivalued': True,
         'name': 'depicts',
         'owner': 'VectorImage',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nfo:depicts',
         'title': 'depicts'} })
    horizontalResolution: Optional[int] = Field(default=None, title="horizontalResolution", description="""Horizontal resolution of an image (if printed). Expressed in DPI.""", json_schema_extra = { "linkml_meta": {'description': 'Horizontal resolution of an image (if printed). Expressed in '
                        'DPI.',
         'domain': 'Image',
         'domain_of': ['Image'],
         'exact_mappings': ['legacy_nfo:horizontalResolution'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'horizontalResolution',
         'owner': 'VectorImage',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:horizontalResolution',
         'title': 'horizontalResolution'} })
    verticalResolution: Optional[int] = Field(default=None, title="verticalResolution", description="""Vertical resolution of an Image (if printed). Expressed in DPI""", json_schema_extra = { "linkml_meta": {'description': 'Vertical resolution of an Image (if printed). Expressed in '
                        'DPI',
         'domain': 'Image',
         'domain_of': ['Image'],
         'exact_mappings': ['legacy_nfo:verticalResolution'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'verticalResolution',
         'owner': 'VectorImage',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:verticalResolution',
         'title': 'verticalResolution'} })
    aspectRatio: Optional[float] = Field(default=None, title="aspectRatio", description="""Visual content aspect ratio. (Width divided by Height)""", json_schema_extra = { "linkml_meta": {'description': 'Visual content aspect ratio. (Width divided by Height)',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:aspectRatio'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'aspectRatio',
         'owner': 'VectorImage',
         'range': 'float',
         'required': False,
         'slot_uri': 'nfo:aspectRatio',
         'title': 'aspectRatio'} })
    colorDepth: Optional[int] = Field(default=None, title="colorDepth", description="""Amount of bits used to express the color of each pixel.""", json_schema_extra = { "linkml_meta": {'description': 'Amount of bits used to express the color of each pixel.',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:colorDepth'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'bitDepth',
         'multivalued': False,
         'name': 'colorDepth',
         'owner': 'VectorImage',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:colorDepth',
         'title': 'colorDepth'} })
    height: Optional[int] = Field(default=None, title="height", description="""Visual content height in pixels.""", json_schema_extra = { "linkml_meta": {'description': 'Visual content height in pixels.',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:height'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'height',
         'owner': 'VectorImage',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:height',
         'title': 'height'} })
    interlaceMode: Optional[bool] = Field(default=None, title="interlaceMode", description="""True if the image is interlaced, false if not.""", json_schema_extra = { "linkml_meta": {'description': 'True if the image is interlaced, false if not.',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:interlaceMode'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'interlaceMode',
         'owner': 'VectorImage',
         'range': 'boolean',
         'required': False,
         'slot_uri': 'nfo:interlaceMode',
         'title': 'interlaceMode'} })
    width: Optional[int] = Field(default=None, title="width", description="""Visual content width in pixels.""", json_schema_extra = { "linkml_meta": {'description': 'Visual content width in pixels.',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:width'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'width',
         'owner': 'VectorImage',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:width',
         'title': 'width'} })
    averageBitrate: Optional[list[float]] = Field(default=None, title="averageBitrate", description="""The average overall bitrate of a media container. (i.e. the size of the piece of media in bits, divided by it's duration expressed in seconds).""", json_schema_extra = { "linkml_meta": {'description': 'The average overall bitrate of a media container. (i.e. the '
                        "size of the piece of media in bits, divided by it's duration "
                        'expressed in seconds).',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:averageBitrate'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'rate',
         'multivalued': True,
         'name': 'averageBitrate',
         'owner': 'VectorImage',
         'range': 'float',
         'required': False,
         'slot_uri': 'nfo:averageBitrate',
         'title': 'averageBitrate'} })
    bitDepth: Optional[str] = Field(default=None, title="bitDepth", description="""A common superproperty for all properties signifying the amount of bits for an atomic unit of data. Examples of subproperties may include bitsPerSample and bitsPerPixel""", json_schema_extra = { "linkml_meta": {'description': 'A common superproperty for all properties signifying the '
                        'amount of bits for an atomic unit of data. Examples of '
                        'subproperties may include bitsPerSample and bitsPerPixel',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:bitDepth'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'bitDepth',
         'owner': 'VectorImage',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:bitDepth',
         'title': 'bitDepth'} })
    bitrateType: Optional[str] = Field(default=None, title="bitrateType", description="""The type of the bitrate. Examples may include CBR and VBR.""", json_schema_extra = { "linkml_meta": {'description': 'The type of the bitrate. Examples may include CBR and VBR.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:bitrateType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'bitrateType',
         'owner': 'VectorImage',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:bitrateType',
         'title': 'bitrateType'} })
    codec: Optional[list[str]] = Field(default=None, title="codec", description="""The name of the codec necessary to decode a piece of media.""", json_schema_extra = { "linkml_meta": {'description': 'The name of the codec necessary to decode a piece of media.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:codec'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'codec',
         'owner': 'VectorImage',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:codec',
         'title': 'codec'} })
    compressionType: Optional[str] = Field(default=None, title="compressionType", description="""The type of the compression. Values include, 'lossy' and 'lossless'.""", json_schema_extra = { "linkml_meta": {'description': "The type of the compression. Values include, 'lossy' and "
                        "'lossless'.",
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:compressionType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'compressionType',
         'owner': 'VectorImage',
         'range': 'CompressionType',
         'required': False,
         'slot_uri': 'nfo:compressionType',
         'title': 'compressionType'} })
    count: Optional[list[int]] = Field(default=None, title="count", description="""A common superproperty for all properties signifying the amount of atomic media data units. Examples of subproperties may include sampleCount and frameCount.""", json_schema_extra = { "linkml_meta": {'description': 'A common superproperty for all properties signifying the '
                        'amount of atomic media data units. Examples of subproperties '
                        'may include sampleCount and frameCount.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:count'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'count',
         'owner': 'VectorImage',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:count',
         'title': 'count'} })
    duration: Optional[str] = Field(default=None, title="duration", description="""Duration of a media piece.""", json_schema_extra = { "linkml_meta": {'description': 'Duration of a media piece.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:duration'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'duration',
         'owner': 'VectorImage',
         'range': 'xsdDuration',
         'required': False,
         'slot_uri': 'nfo:duration',
         'title': 'duration'} })
    hasMediaStream: Optional[list[str]] = Field(default=None, title="hasMediaStream", description="""Connects a media container with a single media stream contained within.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#DataObject'}},
         'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasPart'],
         'description': 'Connects a media container with a single media stream '
                        'contained within.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:hasMediaStream'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'hasMediaStream',
         'owner': 'VectorImage',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nfo:hasMediaStream',
         'title': 'hasMediaStream'} })
    rate: Optional[list[float]] = Field(default=None, title="rate", description="""A common superproperty for all properties specifying the media rate. Examples of subproperties may include frameRate for video and sampleRate for audio. This property is expressed in units per second.""", json_schema_extra = { "linkml_meta": {'description': 'A common superproperty for all properties specifying the '
                        'media rate. Examples of subproperties may include frameRate '
                        'for video and sampleRate for audio. This property is '
                        'expressed in units per second.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:rate'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'rate',
         'owner': 'VectorImage',
         'range': 'float',
         'required': False,
         'slot_uri': 'nfo:rate',
         'title': 'rate'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'VectorImage',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Video(Visual):
    """
    A video file.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nfo:Video',
         'description': 'A video file.',
         'exact_mappings': ['legacy_nfo:Video'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Visual',
         'name': 'Video',
         'slots': ['frameCount', 'frameRate'],
         'title': 'Video'})

    frameCount: Optional[list[int]] = Field(default=None, title="frameCount", description="""The amount of frames in a video sequence.""", json_schema_extra = { "linkml_meta": {'description': 'The amount of frames in a video sequence.',
         'domain': 'Video',
         'domain_of': ['Video'],
         'exact_mappings': ['legacy_nfo:frameCount'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'count',
         'multivalued': True,
         'name': 'frameCount',
         'owner': 'Video',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:frameCount',
         'title': 'frameCount'} })
    frameRate: Optional[list[float]] = Field(default=None, title="frameRate", description="""Amount of video frames per second.""", json_schema_extra = { "linkml_meta": {'description': 'Amount of video frames per second.',
         'domain': 'Video',
         'domain_of': ['Video'],
         'exact_mappings': ['legacy_nfo:frameRate'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'rate',
         'multivalued': True,
         'name': 'frameRate',
         'owner': 'Video',
         'range': 'float',
         'required': False,
         'slot_uri': 'nfo:frameRate',
         'title': 'frameRate'} })
    aspectRatio: Optional[float] = Field(default=None, title="aspectRatio", description="""Visual content aspect ratio. (Width divided by Height)""", json_schema_extra = { "linkml_meta": {'description': 'Visual content aspect ratio. (Width divided by Height)',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:aspectRatio'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'aspectRatio',
         'owner': 'Video',
         'range': 'float',
         'required': False,
         'slot_uri': 'nfo:aspectRatio',
         'title': 'aspectRatio'} })
    colorDepth: Optional[int] = Field(default=None, title="colorDepth", description="""Amount of bits used to express the color of each pixel.""", json_schema_extra = { "linkml_meta": {'description': 'Amount of bits used to express the color of each pixel.',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:colorDepth'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'bitDepth',
         'multivalued': False,
         'name': 'colorDepth',
         'owner': 'Video',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:colorDepth',
         'title': 'colorDepth'} })
    height: Optional[int] = Field(default=None, title="height", description="""Visual content height in pixels.""", json_schema_extra = { "linkml_meta": {'description': 'Visual content height in pixels.',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:height'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'height',
         'owner': 'Video',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:height',
         'title': 'height'} })
    interlaceMode: Optional[bool] = Field(default=None, title="interlaceMode", description="""True if the image is interlaced, false if not.""", json_schema_extra = { "linkml_meta": {'description': 'True if the image is interlaced, false if not.',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:interlaceMode'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'interlaceMode',
         'owner': 'Video',
         'range': 'boolean',
         'required': False,
         'slot_uri': 'nfo:interlaceMode',
         'title': 'interlaceMode'} })
    width: Optional[int] = Field(default=None, title="width", description="""Visual content width in pixels.""", json_schema_extra = { "linkml_meta": {'description': 'Visual content width in pixels.',
         'domain': 'Visual',
         'domain_of': ['Visual'],
         'exact_mappings': ['legacy_nfo:width'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'width',
         'owner': 'Video',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:width',
         'title': 'width'} })
    averageBitrate: Optional[list[float]] = Field(default=None, title="averageBitrate", description="""The average overall bitrate of a media container. (i.e. the size of the piece of media in bits, divided by it's duration expressed in seconds).""", json_schema_extra = { "linkml_meta": {'description': 'The average overall bitrate of a media container. (i.e. the '
                        "size of the piece of media in bits, divided by it's duration "
                        'expressed in seconds).',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:averageBitrate'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'rate',
         'multivalued': True,
         'name': 'averageBitrate',
         'owner': 'Video',
         'range': 'float',
         'required': False,
         'slot_uri': 'nfo:averageBitrate',
         'title': 'averageBitrate'} })
    bitDepth: Optional[str] = Field(default=None, title="bitDepth", description="""A common superproperty for all properties signifying the amount of bits for an atomic unit of data. Examples of subproperties may include bitsPerSample and bitsPerPixel""", json_schema_extra = { "linkml_meta": {'description': 'A common superproperty for all properties signifying the '
                        'amount of bits for an atomic unit of data. Examples of '
                        'subproperties may include bitsPerSample and bitsPerPixel',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:bitDepth'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'bitDepth',
         'owner': 'Video',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:bitDepth',
         'title': 'bitDepth'} })
    bitrateType: Optional[str] = Field(default=None, title="bitrateType", description="""The type of the bitrate. Examples may include CBR and VBR.""", json_schema_extra = { "linkml_meta": {'description': 'The type of the bitrate. Examples may include CBR and VBR.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:bitrateType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'bitrateType',
         'owner': 'Video',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:bitrateType',
         'title': 'bitrateType'} })
    codec: Optional[list[str]] = Field(default=None, title="codec", description="""The name of the codec necessary to decode a piece of media.""", json_schema_extra = { "linkml_meta": {'description': 'The name of the codec necessary to decode a piece of media.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:codec'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'codec',
         'owner': 'Video',
         'range': 'string',
         'required': False,
         'slot_uri': 'nfo:codec',
         'title': 'codec'} })
    compressionType: Optional[str] = Field(default=None, title="compressionType", description="""The type of the compression. Values include, 'lossy' and 'lossless'.""", json_schema_extra = { "linkml_meta": {'description': "The type of the compression. Values include, 'lossy' and "
                        "'lossless'.",
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:compressionType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'compressionType',
         'owner': 'Video',
         'range': 'CompressionType',
         'required': False,
         'slot_uri': 'nfo:compressionType',
         'title': 'compressionType'} })
    count: Optional[list[int]] = Field(default=None, title="count", description="""A common superproperty for all properties signifying the amount of atomic media data units. Examples of subproperties may include sampleCount and frameCount.""", json_schema_extra = { "linkml_meta": {'description': 'A common superproperty for all properties signifying the '
                        'amount of atomic media data units. Examples of subproperties '
                        'may include sampleCount and frameCount.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:count'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'count',
         'owner': 'Video',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nfo:count',
         'title': 'count'} })
    duration: Optional[str] = Field(default=None, title="duration", description="""Duration of a media piece.""", json_schema_extra = { "linkml_meta": {'description': 'Duration of a media piece.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:duration'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': False,
         'name': 'duration',
         'owner': 'Video',
         'range': 'xsdDuration',
         'required': False,
         'slot_uri': 'nfo:duration',
         'title': 'duration'} })
    hasMediaStream: Optional[list[str]] = Field(default=None, title="hasMediaStream", description="""Connects a media container with a single media stream contained within.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#DataObject'}},
         'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasPart'],
         'description': 'Connects a media container with a single media stream '
                        'contained within.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:hasMediaStream'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'hasMediaStream',
         'owner': 'Video',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nfo:hasMediaStream',
         'title': 'hasMediaStream'} })
    rate: Optional[list[float]] = Field(default=None, title="rate", description="""A common superproperty for all properties specifying the media rate. Examples of subproperties may include frameRate for video and sampleRate for audio. This property is expressed in units per second.""", json_schema_extra = { "linkml_meta": {'description': 'A common superproperty for all properties specifying the '
                        'media rate. Examples of subproperties may include frameRate '
                        'for video and sampleRate for audio. This property is '
                        'expressed in units per second.',
         'domain': 'Media',
         'domain_of': ['Media'],
         'exact_mappings': ['legacy_nfo:rate'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'multivalued': True,
         'name': 'rate',
         'owner': 'Video',
         'range': 'float',
         'required': False,
         'slot_uri': 'nfo:rate',
         'title': 'rate'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Video',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class WebDataObject(Resource):
    """
    An information resources of which representations (files, streams) can be retrieved through a web server. They may be generated at retrieval time. Typical examples are pages served by PHP or AJAX or mp3 streams.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nie#DataObject'],
         'class_uri': 'nfo:WebDataObject',
         'description': 'An information resources of which representations (files, '
                        'streams) can be retrieved through a web server. They may be '
                        'generated at retrieval time. Typical examples are pages '
                        'served by PHP or AJAX or mp3 streams.',
         'exact_mappings': ['legacy_nfo:WebDataObject'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Resource',
         'name': 'WebDataObject',
         'title': 'web data object'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'WebDataObject',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Website(Resource):
    """
    A website, usually a container for remote resources, that may be interpreted as HTMLDocuments, images or other types of content.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
         'class_uri': 'nfo:Website',
         'description': 'A website, usually a container for remote resources, that may '
                        'be interpreted as HTMLDocuments, images or other types of '
                        'content.',
         'exact_mappings': ['legacy_nfo:Website'],
         'from_schema': 'https://w3id.org/semanticdesktop/nfo',
         'is_a': 'Resource',
         'name': 'Website',
         'title': 'Website'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Website',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
Resource.model_rebuild()
Bookmark.model_rebuild()
BookmarkFolder.model_rebuild()
CompressionType.model_rebuild()
DataContainer.model_rebuild()
Archive.model_rebuild()
Document.model_rebuild()
EncryptionStatus.model_rebuild()
Executable.model_rebuild()
FileDataObject.model_rebuild()
DeletedResource.model_rebuild()
EmbeddedFileDataObject.model_rebuild()
ArchiveItem.model_rebuild()
Attachment.model_rebuild()
FileHash.model_rebuild()
Filesystem.model_rebuild()
FilesystemImage.model_rebuild()
Folder.model_rebuild()
Font.model_rebuild()
HardDiskPartition.model_rebuild()
LocalFileDataObject.model_rebuild()
Media.model_rebuild()
Audio.model_rebuild()
MediaFileListEntry.model_rebuild()
MediaList.model_rebuild()
MediaStream.model_rebuild()
MindMap.model_rebuild()
Presentation.model_rebuild()
RemoteDataObject.model_rebuild()
RemotePortAddress.model_rebuild()
Software.model_rebuild()
Application.model_rebuild()
OperatingSystem.model_rebuild()
SoftwareItem.model_rebuild()
SoftwareService.model_rebuild()
Spreadsheet.model_rebuild()
TextDocument.model_rebuild()
PaginatedTextDocument.model_rebuild()
PlainTextDocument.model_rebuild()
HtmlDocument.model_rebuild()
SourceCode.model_rebuild()
Trash.model_rebuild()
Visual.model_rebuild()
Image.model_rebuild()
Icon.model_rebuild()
RasterImage.model_rebuild()
Cursor.model_rebuild()
VectorImage.model_rebuild()
Video.model_rebuild()
WebDataObject.model_rebuild()
Website.model_rebuild()
