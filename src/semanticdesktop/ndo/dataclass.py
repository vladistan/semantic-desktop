# Copyright 2007, NEPOMUK Consortium
# Copyright 2007-2009, DFKI
# Copyright 2009-2010, Evgeny Egorochkin <phreedom.stdin@gmail.com>
# Copyright 2009, Leo Sauermann <leo.sauermann@dfki.de>
# Copyright 2009-2012, Sebastian Trueg <trueg@kde.org>
# Copyright 2010, Andrew Lake <jamboarder@yahoo.com>
# Licence: https://semanticdesktop.link/licence/

# id: https://w3id.org/semanticdesktop/ndo
# description: The NDO vocabulary, adapted from its upstream source.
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

from linkml_runtime.linkml_model.types import String, Uriorcurie
from linkml_runtime.utils.metamodelcore import URIorCURIE

metamodel_version = "1.12.0"
version = "0.1.0"

# Namespaces
BASE = CurieNamespace('base', 'https://w3id.org/semanticdesktop/base#')
LEGACY_NDO = CurieNamespace('legacy_ndo', 'http://www.semanticdesktop.org/ontologies/2010/04/30/ndo#')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
NDO = CurieNamespace('ndo', 'https://w3id.org/semanticdesktop/ndo#')
RDFS = CurieNamespace('rdfs', 'http://www.w3.org/2000/01/rdf-schema#')
XSD = CurieNamespace('xsd', 'http://www.w3.org/2001/XMLSchema#')
DEFAULT_ = NDO


# Types
class XsdDuration(String):
    """ A length of time in the XML Schema duration form. """
    type_class_uri = XSD["duration"]
    type_class_curie = "xsd:duration"
    type_name = "xsdDuration"
    type_model_uri = NDO.XsdDuration


# Class references
class ResourceId(URIorCURIE):
    pass


class DownloadEventId(ResourceId):
    pass


class P2PFileId(ResourceId):
    pass


class TorrentId(ResourceId):
    pass


class TorrentedFileId(P2PFileId):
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
    class_model_uri: ClassVar[URIRef] = NDO.Resource

    id: Union[str, ResourceId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ResourceId):
            self.id = ResourceId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DownloadEvent(Resource):
    """
    A single event (from the point of view of the user) of downloading of a file or a set of files. Use nuao:involves
    to indicate the files involved. The event is assigned to downloaded copies of files. Can be assigned to multiple
    files.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NDO["DownloadEvent"]
    class_class_curie: ClassVar[str] = "ndo:DownloadEvent"
    class_name: ClassVar[str] = "DownloadEvent"
    class_model_uri: ClassVar[URIRef] = NDO.DownloadEvent

    id: Union[str, DownloadEventId] = None
    referrer: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DownloadEventId):
            self.id = DownloadEventId(self.id)

        if not isinstance(self.referrer, list):
            self.referrer = [self.referrer] if self.referrer is not None else []
        self.referrer = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.referrer]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class P2PFile(Resource):
    """
    A file available via a peer-to-peer network
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NDO["P2PFile"]
    class_class_curie: ClassVar[str] = "ndo:P2PFile"
    class_name: ClassVar[str] = "P2PFile"
    class_model_uri: ClassVar[URIRef] = NDO.P2PFile

    id: Union[str, P2PFileId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, P2PFileId):
            self.id = P2PFileId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Torrent(Resource):
    """
    A .torrent file which contains references(ndo:TorrentedFile) to files available via BitTorrent. The references are
    pointed to via nie:hasLogicalPart
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NDO["Torrent"]
    class_class_curie: ClassVar[str] = "ndo:Torrent"
    class_name: ClassVar[str] = "Torrent"
    class_model_uri: ClassVar[URIRef] = NDO.Torrent

    id: Union[str, TorrentId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TorrentId):
            self.id = TorrentId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TorrentedFile(P2PFile):
    """
    A file available via a BitTorrent peer-to-peer network
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NDO["TorrentedFile"]
    class_class_curie: ClassVar[str] = "ndo:TorrentedFile"
    class_name: ClassVar[str] = "TorrentedFile"
    class_model_uri: ClassVar[URIRef] = NDO.TorrentedFile

    id: Union[str, TorrentedFileId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TorrentedFileId):
            self.id = TorrentedFileId(self.id)

        super().__post_init__(**kwargs)


# Enumerations


# Slots
class slots:
    pass

slots.copiedFrom = Slot(uri=NDO.copiedFrom, name="copiedFrom", curie=NDO.curie('copiedFrom'),
                   model_uri=NDO.copiedFrom, domain=None, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.referrer = Slot(uri=NDO.referrer, name="referrer", curie=NDO.curie('referrer'),
                   model_uri=NDO.referrer, domain=DownloadEvent, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.id = Slot(uri=BASE.id, name="id", curie=BASE.curie('id'),
                   model_uri=NDO.id, domain=None, range=URIRef)

