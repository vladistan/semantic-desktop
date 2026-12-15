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
                                     'value': 'sources/v011_ndo.trig.in'},
                     'upstream_package': {'tag': 'upstream_package',
                                          'value': 'shared-desktop-ontologies'},
                     'upstream_version': {'tag': 'upstream_version',
                                          'value': '0.11.0-1'}},
     'classes': {'DownloadEvent': {'broad_mappings': ['https://w3id.org/semanticdesktop/nuao#DesktopEvent'],
                                   'class_uri': 'ndo:DownloadEvent',
                                   'description': 'A single event (from the point '
                                                  'of view of the user) of '
                                                  'downloading of a file or a set '
                                                  'of files. Use nuao:involves to '
                                                  'indicate the files involved. '
                                                  'The event is assigned to '
                                                  'downloaded copies of files. Can '
                                                  'be assigned to multiple files.',
                                   'exact_mappings': ['legacy_ndo:DownloadEvent'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/ndo',
                                   'is_a': 'Resource',
                                   'name': 'DownloadEvent',
                                   'slots': ['referrer'],
                                   'title': 'download event'},
                 'P2PFile': {'broad_mappings': ['https://w3id.org/semanticdesktop/nfo#RemoteDataObject'],
                             'class_uri': 'ndo:P2PFile',
                             'description': 'A file available via a peer-to-peer '
                                            'network',
                             'exact_mappings': ['legacy_ndo:P2PFile'],
                             'from_schema': 'https://w3id.org/semanticdesktop/ndo',
                             'is_a': 'Resource',
                             'name': 'P2PFile',
                             'title': 'P2P file'},
                 'Torrent': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
                             'class_uri': 'ndo:Torrent',
                             'description': 'A .torrent file which contains '
                                            'references(ndo:TorrentedFile) to '
                                            'files available via BitTorrent. The '
                                            'references are pointed to via '
                                            'nie:hasLogicalPart',
                             'exact_mappings': ['legacy_ndo:Torrent'],
                             'from_schema': 'https://w3id.org/semanticdesktop/ndo',
                             'is_a': 'Resource',
                             'name': 'Torrent',
                             'title': 'torrent'},
                 'TorrentedFile': {'class_uri': 'ndo:TorrentedFile',
                                   'description': 'A file available via a '
                                                  'BitTorrent peer-to-peer network',
                                   'exact_mappings': ['legacy_ndo:TorrentedFile'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/ndo',
                                   'is_a': 'P2PFile',
                                   'name': 'TorrentedFile',
                                   'title': 'torrented file'}},
     'default_prefix': 'ndo',
     'default_range': 'string',
     'description': 'The NDO vocabulary, adapted from its upstream source.',
     'id': 'https://w3id.org/semanticdesktop/ndo',
     'imports': ['linkml:types', 'base'],
     'license': 'BSD-style terms of the upstream LICENSE (upstream offers '
                'BSD-style or CC BY-SA 3.0): https://semanticdesktop.link/licence/',
     'metamodel_version': '1.12.0',
     'name': 'ndo',
     'prefixes': {'legacy_ndo': {'prefix_prefix': 'legacy_ndo',
                                 'prefix_reference': 'http://www.semanticdesktop.org/ontologies/2010/04/30/ndo#'},
                  'linkml': {'prefix_prefix': 'linkml',
                             'prefix_reference': 'https://w3id.org/linkml/'},
                  'ndo': {'prefix_prefix': 'ndo',
                          'prefix_reference': 'https://w3id.org/semanticdesktop/ndo#'}},
     'see_also': ['https://oscaf.sourceforge.net/ndo.html',
                  'https://semanticdesktop.link/original/oscaf/ndo.html'],
     'slots': {'copiedFrom': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                              'value': 'https://w3id.org/semanticdesktop/nie#DataObject'},
                                              'range_term': {'tag': 'range_term',
                                                             'value': 'https://w3id.org/semanticdesktop/nie#DataObject'}},
                              'description': 'Links a DataObject with its copy. '
                                             'This relation means that originally '
                                             'the Data Objects were copies but '
                                             'might have changed subsequentially.',
                              'exact_mappings': ['legacy_ndo:copiedFrom'],
                              'from_schema': 'https://w3id.org/semanticdesktop/ndo',
                              'multivalued': True,
                              'name': 'copiedFrom',
                              'range': 'Resource',
                              'required': False,
                              'slot_uri': 'ndo:copiedFrom',
                              'title': 'copied from'},
               'referrer': {'annotations': {'range_term': {'tag': 'range_term',
                                                           'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
                            'description': 'Points to the Information Element that '
                                           'contained the link to the download '
                                           'source which was used in the download '
                                           'event.',
                            'domain': 'DownloadEvent',
                            'domain_of': ['DownloadEvent'],
                            'exact_mappings': ['legacy_ndo:referrer'],
                            'from_schema': 'https://w3id.org/semanticdesktop/ndo',
                            'multivalued': True,
                            'name': 'referrer',
                            'range': 'Resource',
                            'required': False,
                            'slot_uri': 'ndo:referrer',
                            'title': 'referrer'}},
     'source': 'https://sources.debian.org/data/main/s/shared-desktop-ontologies/0.11.0-1/ndo/ndo.trig.in',
     'source_file': 'src/semanticdesktop/schema/ndo.yaml',
     'title': 'NDO vocabulary',
     'version': '0.1.0'} )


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


class DownloadEvent(Resource):
    """
    A single event (from the point of view of the user) of downloading of a file or a set of files. Use nuao:involves to indicate the files involved. The event is assigned to downloaded copies of files. Can be assigned to multiple files.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nuao#DesktopEvent'],
         'class_uri': 'ndo:DownloadEvent',
         'description': 'A single event (from the point of view of the user) of '
                        'downloading of a file or a set of files. Use nuao:involves to '
                        'indicate the files involved. The event is assigned to '
                        'downloaded copies of files. Can be assigned to multiple '
                        'files.',
         'exact_mappings': ['legacy_ndo:DownloadEvent'],
         'from_schema': 'https://w3id.org/semanticdesktop/ndo',
         'is_a': 'Resource',
         'name': 'DownloadEvent',
         'slots': ['referrer'],
         'title': 'download event'})

    referrer: Optional[list[str]] = Field(default=None, title="referrer", description="""Points to the Information Element that contained the link to the download source which was used in the download event.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'Points to the Information Element that contained the link to '
                        'the download source which was used in the download event.',
         'domain': 'DownloadEvent',
         'domain_of': ['DownloadEvent'],
         'exact_mappings': ['legacy_ndo:referrer'],
         'from_schema': 'https://w3id.org/semanticdesktop/ndo',
         'multivalued': True,
         'name': 'referrer',
         'owner': 'DownloadEvent',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'ndo:referrer',
         'title': 'referrer'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'DownloadEvent',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class P2PFile(Resource):
    """
    A file available via a peer-to-peer network
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nfo#RemoteDataObject'],
         'class_uri': 'ndo:P2PFile',
         'description': 'A file available via a peer-to-peer network',
         'exact_mappings': ['legacy_ndo:P2PFile'],
         'from_schema': 'https://w3id.org/semanticdesktop/ndo',
         'is_a': 'Resource',
         'name': 'P2PFile',
         'title': 'P2P file'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'P2PFile',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Torrent(Resource):
    """
    A .torrent file which contains references(ndo:TorrentedFile) to files available via BitTorrent. The references are pointed to via nie:hasLogicalPart
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nie#InformationElement'],
         'class_uri': 'ndo:Torrent',
         'description': 'A .torrent file which contains references(ndo:TorrentedFile) '
                        'to files available via BitTorrent. The references are pointed '
                        'to via nie:hasLogicalPart',
         'exact_mappings': ['legacy_ndo:Torrent'],
         'from_schema': 'https://w3id.org/semanticdesktop/ndo',
         'is_a': 'Resource',
         'name': 'Torrent',
         'title': 'torrent'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Torrent',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class TorrentedFile(P2PFile):
    """
    A file available via a BitTorrent peer-to-peer network
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'ndo:TorrentedFile',
         'description': 'A file available via a BitTorrent peer-to-peer network',
         'exact_mappings': ['legacy_ndo:TorrentedFile'],
         'from_schema': 'https://w3id.org/semanticdesktop/ndo',
         'is_a': 'P2PFile',
         'name': 'TorrentedFile',
         'title': 'torrented file'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'TorrentedFile',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
Resource.model_rebuild()
DownloadEvent.model_rebuild()
P2PFile.model_rebuild()
Torrent.model_rebuild()
TorrentedFile.model_rebuild()
