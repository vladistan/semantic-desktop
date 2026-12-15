# Copyright 2007, NEPOMUK Consortium
# Copyright 2007-2009, DFKI
# Copyright 2009-2010, Evgeny Egorochkin <phreedom.stdin@gmail.com>
# Copyright 2009, Leo Sauermann <leo.sauermann@dfki.de>
# Copyright 2009-2012, Sebastian Trueg <trueg@kde.org>
# Copyright 2010, Andrew Lake <jamboarder@yahoo.com>
# Licence: https://semanticdesktop.link/licence/

# id: https://w3id.org/semanticdesktop/nid3
# description: The NID3 vocabulary, adapted from its upstream source.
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

from linkml_runtime.linkml_model.types import Datetime, Integer, String, Uriorcurie
from linkml_runtime.utils.metamodelcore import URIorCURIE, XSDDateTime

metamodel_version = "1.12.0"
version = "0.1.0"

# Namespaces
BASE = CurieNamespace('base', 'https://w3id.org/semanticdesktop/base#')
LEGACY_NID3 = CurieNamespace('legacy_nid3', 'http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
NID3 = CurieNamespace('nid3', 'https://w3id.org/semanticdesktop/nid3#')
RDFS = CurieNamespace('rdfs', 'http://www.w3.org/2000/01/rdf-schema#')
XSD = CurieNamespace('xsd', 'http://www.w3.org/2001/XMLSchema#')
DEFAULT_ = NID3


# Types
class XsdDuration(String):
    """ A length of time in the XML Schema duration form. """
    type_class_uri = XSD["duration"]
    type_class_curie = "xsd:duration"
    type_name = "xsdDuration"
    type_model_uri = NID3.XsdDuration


# Class references
class ResourceId(URIorCURIE):
    pass


class ID3AudioId(ResourceId):
    pass


class InvolvedPersonId(ResourceId):
    pass


class SynchronizedTextId(ResourceId):
    pass


class SynchronizedTextElementId(ResourceId):
    pass


class UserDefinedFrameId(ResourceId):
    pass


class UserDefinedURLFrameId(UserDefinedFrameId):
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
    class_model_uri: ClassVar[URIRef] = NID3.Resource

    id: Union[str, ResourceId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ResourceId):
            self.id = ResourceId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ID3Audio(Resource):
    """
    A File annotated with ID3 tags. Implementation notes: use nie:title for the actual name of the piece (TIT2, the
    'Title/Songname/Content description' frame); use nie:language for the languages of the text or lyrics spoken or
    sung in the audio (TLAN, the 'Language(s)' frame); use nie:comment for any kind of full text information that does
    not fit in any other frame (COMM frame).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NID3["ID3Audio"]
    class_class_curie: ClassVar[str] = "nid3:ID3Audio"
    class_name: ClassVar[str] = "ID3Audio"
    class_model_uri: ClassVar[URIRef] = NID3.ID3Audio

    id: Union[str, ID3AudioId] = None
    albumTitle: Optional[Union[str, list[str]]] = empty_list()
    attachedPicture: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    audiofileSize: Optional[Union[int, list[int]]] = empty_list()
    backgroundArtist: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    beatsPerMinute: Optional[Union[int, list[int]]] = empty_list()
    comments: Optional[Union[str, list[str]]] = empty_list()
    commercialInformationURL: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    composer: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    conductor: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    contentGroupDescription: Optional[Union[str, list[str]]] = empty_list()
    contentType: Optional[Union[str, list[str]]] = empty_list()
    copyrightInformationURL: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    copyrightMessage: Optional[Union[str, list[str]]] = empty_list()
    date: Optional[Union[Union[str, XSDDateTime], list[Union[str, XSDDateTime]]]] = empty_list()
    encodedBy: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    encodingSettings: Optional[Union[str, list[str]]] = empty_list()
    fileType: Optional[Union[str, list[str]]] = empty_list()
    generalEncapsulatedObject: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    hasSynchronizedText: Optional[Union[Union[str, SynchronizedTextId], list[Union[str, SynchronizedTextId]]]] = empty_list()
    initialKey: Optional[Union[str, list[str]]] = empty_list()
    internationalStandardRecordingCode: Optional[Union[str, list[str]]] = empty_list()
    internetRadioStationName: Optional[Union[str, list[str]]] = empty_list()
    internetRadioStationOwner: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    interpretedBy: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    involvedPerson: Optional[Union[Union[str, InvolvedPersonId], list[Union[str, InvolvedPersonId]]]] = empty_list()
    language: Optional[Union[str, list[str]]] = empty_list()
    leadArtist: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    length: Optional[Union[str, list[str]]] = empty_list()
    licensee: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    mediaType: Optional[Union[str, list[str]]] = empty_list()
    musicCDIdentifier: Optional[Union[str, list[str]]] = empty_list()
    officialArtistWebpage: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    officialAudioSourceWebpage: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    officialFileWebpage: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    officialInternetRadioStationHomepage: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    originalAlbumTitle: Optional[Union[str, list[str]]] = empty_list()
    originalArtist: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    originalFilename: Optional[Union[str, list[str]]] = empty_list()
    originalReleaseYear: Optional[Union[int, list[int]]] = empty_list()
    originalTextWriter: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    partOfSet: Optional[Union[str, list[str]]] = empty_list()
    paymentURL: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    playlistDelay: Optional[Union[int, list[int]]] = empty_list()
    publisher: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    publishersWebpage: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    recordingDate: Optional[Union[str, list[str]]] = empty_list()
    recordingYear: Optional[Union[int, list[int]]] = empty_list()
    subtitle: Optional[Union[str, list[str]]] = empty_list()
    textWriter: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    time: Optional[Union[str, list[str]]] = empty_list()
    title: Optional[Union[str, list[str]]] = empty_list()
    trackNumber: Optional[Union[str, list[str]]] = empty_list()
    uniqueFileIdentifier: Optional[Union[str, list[str]]] = empty_list()
    unsynchronizedTextContent: Optional[Union[str, list[str]]] = empty_list()
    unsynchronizedTextContentDescriptor: Optional[Union[str, list[str]]] = empty_list()
    userDefinedFrame: Optional[Union[Union[str, UserDefinedFrameId], list[Union[str, UserDefinedFrameId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ID3AudioId):
            self.id = ID3AudioId(self.id)

        if not isinstance(self.albumTitle, list):
            self.albumTitle = [self.albumTitle] if self.albumTitle is not None else []
        self.albumTitle = [v if isinstance(v, str) else str(v) for v in self.albumTitle]

        if not isinstance(self.attachedPicture, list):
            self.attachedPicture = [self.attachedPicture] if self.attachedPicture is not None else []
        self.attachedPicture = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.attachedPicture]

        if not isinstance(self.audiofileSize, list):
            self.audiofileSize = [self.audiofileSize] if self.audiofileSize is not None else []
        self.audiofileSize = [v if isinstance(v, int) else int(v) for v in self.audiofileSize]

        if not isinstance(self.backgroundArtist, list):
            self.backgroundArtist = [self.backgroundArtist] if self.backgroundArtist is not None else []
        self.backgroundArtist = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.backgroundArtist]

        if not isinstance(self.beatsPerMinute, list):
            self.beatsPerMinute = [self.beatsPerMinute] if self.beatsPerMinute is not None else []
        self.beatsPerMinute = [v if isinstance(v, int) else int(v) for v in self.beatsPerMinute]

        if not isinstance(self.comments, list):
            self.comments = [self.comments] if self.comments is not None else []
        self.comments = [v if isinstance(v, str) else str(v) for v in self.comments]

        if not isinstance(self.commercialInformationURL, list):
            self.commercialInformationURL = [self.commercialInformationURL] if self.commercialInformationURL is not None else []
        self.commercialInformationURL = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.commercialInformationURL]

        if not isinstance(self.composer, list):
            self.composer = [self.composer] if self.composer is not None else []
        self.composer = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.composer]

        if not isinstance(self.conductor, list):
            self.conductor = [self.conductor] if self.conductor is not None else []
        self.conductor = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.conductor]

        if not isinstance(self.contentGroupDescription, list):
            self.contentGroupDescription = [self.contentGroupDescription] if self.contentGroupDescription is not None else []
        self.contentGroupDescription = [v if isinstance(v, str) else str(v) for v in self.contentGroupDescription]

        if not isinstance(self.contentType, list):
            self.contentType = [self.contentType] if self.contentType is not None else []
        self.contentType = [v if isinstance(v, str) else str(v) for v in self.contentType]

        if not isinstance(self.copyrightInformationURL, list):
            self.copyrightInformationURL = [self.copyrightInformationURL] if self.copyrightInformationURL is not None else []
        self.copyrightInformationURL = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.copyrightInformationURL]

        if not isinstance(self.copyrightMessage, list):
            self.copyrightMessage = [self.copyrightMessage] if self.copyrightMessage is not None else []
        self.copyrightMessage = [v if isinstance(v, str) else str(v) for v in self.copyrightMessage]

        if not isinstance(self.date, list):
            self.date = [self.date] if self.date is not None else []
        self.date = [v if isinstance(v, XSDDateTime) else XSDDateTime(v) for v in self.date]

        if not isinstance(self.encodedBy, list):
            self.encodedBy = [self.encodedBy] if self.encodedBy is not None else []
        self.encodedBy = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.encodedBy]

        if not isinstance(self.encodingSettings, list):
            self.encodingSettings = [self.encodingSettings] if self.encodingSettings is not None else []
        self.encodingSettings = [v if isinstance(v, str) else str(v) for v in self.encodingSettings]

        if not isinstance(self.fileType, list):
            self.fileType = [self.fileType] if self.fileType is not None else []
        self.fileType = [v if isinstance(v, str) else str(v) for v in self.fileType]

        if not isinstance(self.generalEncapsulatedObject, list):
            self.generalEncapsulatedObject = [self.generalEncapsulatedObject] if self.generalEncapsulatedObject is not None else []
        self.generalEncapsulatedObject = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.generalEncapsulatedObject]

        if not isinstance(self.hasSynchronizedText, list):
            self.hasSynchronizedText = [self.hasSynchronizedText] if self.hasSynchronizedText is not None else []
        self.hasSynchronizedText = [v if isinstance(v, SynchronizedTextId) else SynchronizedTextId(v) for v in self.hasSynchronizedText]

        if not isinstance(self.initialKey, list):
            self.initialKey = [self.initialKey] if self.initialKey is not None else []
        self.initialKey = [v if isinstance(v, str) else str(v) for v in self.initialKey]

        if not isinstance(self.internationalStandardRecordingCode, list):
            self.internationalStandardRecordingCode = [self.internationalStandardRecordingCode] if self.internationalStandardRecordingCode is not None else []
        self.internationalStandardRecordingCode = [v if isinstance(v, str) else str(v) for v in self.internationalStandardRecordingCode]

        if not isinstance(self.internetRadioStationName, list):
            self.internetRadioStationName = [self.internetRadioStationName] if self.internetRadioStationName is not None else []
        self.internetRadioStationName = [v if isinstance(v, str) else str(v) for v in self.internetRadioStationName]

        if not isinstance(self.internetRadioStationOwner, list):
            self.internetRadioStationOwner = [self.internetRadioStationOwner] if self.internetRadioStationOwner is not None else []
        self.internetRadioStationOwner = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.internetRadioStationOwner]

        if not isinstance(self.interpretedBy, list):
            self.interpretedBy = [self.interpretedBy] if self.interpretedBy is not None else []
        self.interpretedBy = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.interpretedBy]

        if not isinstance(self.involvedPerson, list):
            self.involvedPerson = [self.involvedPerson] if self.involvedPerson is not None else []
        self.involvedPerson = [v if isinstance(v, InvolvedPersonId) else InvolvedPersonId(v) for v in self.involvedPerson]

        if not isinstance(self.language, list):
            self.language = [self.language] if self.language is not None else []
        self.language = [v if isinstance(v, str) else str(v) for v in self.language]

        if not isinstance(self.leadArtist, list):
            self.leadArtist = [self.leadArtist] if self.leadArtist is not None else []
        self.leadArtist = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.leadArtist]

        if not isinstance(self.length, list):
            self.length = [self.length] if self.length is not None else []
        self.length = [v if isinstance(v, str) else str(v) for v in self.length]

        if not isinstance(self.licensee, list):
            self.licensee = [self.licensee] if self.licensee is not None else []
        self.licensee = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.licensee]

        if not isinstance(self.mediaType, list):
            self.mediaType = [self.mediaType] if self.mediaType is not None else []
        self.mediaType = [v if isinstance(v, str) else str(v) for v in self.mediaType]

        if not isinstance(self.musicCDIdentifier, list):
            self.musicCDIdentifier = [self.musicCDIdentifier] if self.musicCDIdentifier is not None else []
        self.musicCDIdentifier = [v if isinstance(v, str) else str(v) for v in self.musicCDIdentifier]

        if not isinstance(self.officialArtistWebpage, list):
            self.officialArtistWebpage = [self.officialArtistWebpage] if self.officialArtistWebpage is not None else []
        self.officialArtistWebpage = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.officialArtistWebpage]

        if not isinstance(self.officialAudioSourceWebpage, list):
            self.officialAudioSourceWebpage = [self.officialAudioSourceWebpage] if self.officialAudioSourceWebpage is not None else []
        self.officialAudioSourceWebpage = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.officialAudioSourceWebpage]

        if not isinstance(self.officialFileWebpage, list):
            self.officialFileWebpage = [self.officialFileWebpage] if self.officialFileWebpage is not None else []
        self.officialFileWebpage = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.officialFileWebpage]

        if not isinstance(self.officialInternetRadioStationHomepage, list):
            self.officialInternetRadioStationHomepage = [self.officialInternetRadioStationHomepage] if self.officialInternetRadioStationHomepage is not None else []
        self.officialInternetRadioStationHomepage = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.officialInternetRadioStationHomepage]

        if not isinstance(self.originalAlbumTitle, list):
            self.originalAlbumTitle = [self.originalAlbumTitle] if self.originalAlbumTitle is not None else []
        self.originalAlbumTitle = [v if isinstance(v, str) else str(v) for v in self.originalAlbumTitle]

        if not isinstance(self.originalArtist, list):
            self.originalArtist = [self.originalArtist] if self.originalArtist is not None else []
        self.originalArtist = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.originalArtist]

        if not isinstance(self.originalFilename, list):
            self.originalFilename = [self.originalFilename] if self.originalFilename is not None else []
        self.originalFilename = [v if isinstance(v, str) else str(v) for v in self.originalFilename]

        if not isinstance(self.originalReleaseYear, list):
            self.originalReleaseYear = [self.originalReleaseYear] if self.originalReleaseYear is not None else []
        self.originalReleaseYear = [v if isinstance(v, int) else int(v) for v in self.originalReleaseYear]

        if not isinstance(self.originalTextWriter, list):
            self.originalTextWriter = [self.originalTextWriter] if self.originalTextWriter is not None else []
        self.originalTextWriter = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.originalTextWriter]

        if not isinstance(self.partOfSet, list):
            self.partOfSet = [self.partOfSet] if self.partOfSet is not None else []
        self.partOfSet = [v if isinstance(v, str) else str(v) for v in self.partOfSet]

        if not isinstance(self.paymentURL, list):
            self.paymentURL = [self.paymentURL] if self.paymentURL is not None else []
        self.paymentURL = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.paymentURL]

        if not isinstance(self.playlistDelay, list):
            self.playlistDelay = [self.playlistDelay] if self.playlistDelay is not None else []
        self.playlistDelay = [v if isinstance(v, int) else int(v) for v in self.playlistDelay]

        if not isinstance(self.publisher, list):
            self.publisher = [self.publisher] if self.publisher is not None else []
        self.publisher = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.publisher]

        if not isinstance(self.publishersWebpage, list):
            self.publishersWebpage = [self.publishersWebpage] if self.publishersWebpage is not None else []
        self.publishersWebpage = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.publishersWebpage]

        if not isinstance(self.recordingDate, list):
            self.recordingDate = [self.recordingDate] if self.recordingDate is not None else []
        self.recordingDate = [v if isinstance(v, str) else str(v) for v in self.recordingDate]

        if not isinstance(self.recordingYear, list):
            self.recordingYear = [self.recordingYear] if self.recordingYear is not None else []
        self.recordingYear = [v if isinstance(v, int) else int(v) for v in self.recordingYear]

        if not isinstance(self.subtitle, list):
            self.subtitle = [self.subtitle] if self.subtitle is not None else []
        self.subtitle = [v if isinstance(v, str) else str(v) for v in self.subtitle]

        if not isinstance(self.textWriter, list):
            self.textWriter = [self.textWriter] if self.textWriter is not None else []
        self.textWriter = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.textWriter]

        if not isinstance(self.time, list):
            self.time = [self.time] if self.time is not None else []
        self.time = [v if isinstance(v, str) else str(v) for v in self.time]

        if not isinstance(self.title, list):
            self.title = [self.title] if self.title is not None else []
        self.title = [v if isinstance(v, str) else str(v) for v in self.title]

        if not isinstance(self.trackNumber, list):
            self.trackNumber = [self.trackNumber] if self.trackNumber is not None else []
        self.trackNumber = [v if isinstance(v, str) else str(v) for v in self.trackNumber]

        if not isinstance(self.uniqueFileIdentifier, list):
            self.uniqueFileIdentifier = [self.uniqueFileIdentifier] if self.uniqueFileIdentifier is not None else []
        self.uniqueFileIdentifier = [v if isinstance(v, str) else str(v) for v in self.uniqueFileIdentifier]

        if not isinstance(self.unsynchronizedTextContent, list):
            self.unsynchronizedTextContent = [self.unsynchronizedTextContent] if self.unsynchronizedTextContent is not None else []
        self.unsynchronizedTextContent = [v if isinstance(v, str) else str(v) for v in self.unsynchronizedTextContent]

        if not isinstance(self.unsynchronizedTextContentDescriptor, list):
            self.unsynchronizedTextContentDescriptor = [self.unsynchronizedTextContentDescriptor] if self.unsynchronizedTextContentDescriptor is not None else []
        self.unsynchronizedTextContentDescriptor = [v if isinstance(v, str) else str(v) for v in self.unsynchronizedTextContentDescriptor]

        if not isinstance(self.userDefinedFrame, list):
            self.userDefinedFrame = [self.userDefinedFrame] if self.userDefinedFrame is not None else []
        self.userDefinedFrame = [v if isinstance(v, UserDefinedFrameId) else UserDefinedFrameId(v) for v in self.userDefinedFrame]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class InvolvedPerson(Resource):
    """
    Since there might be a lot of people contributing to an audio file in various ways, such as musicians and
    technicians, the 'Text information frames' are often insufficient to list everyone involved in a project. The
    'Involved people list' is a frame containing the names of those involved, and how they were involved. The body
    simply contains a terminated string with the involvement directly followed by a terminated string with the
    involvee followed by a new involvement and so on. There may only be one "IPLS" frame in each tag.
    Note that in this RDF representation each InvolvedPerson is represented with a separate instance of the
    InvolvedPerson class and with a separate involvedPerson triple.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NID3["InvolvedPerson"]
    class_class_curie: ClassVar[str] = "nid3:InvolvedPerson"
    class_name: ClassVar[str] = "InvolvedPerson"
    class_model_uri: ClassVar[URIRef] = NID3.InvolvedPerson

    id: Union[str, InvolvedPersonId] = None
    involvedPersonContact: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    involvment: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, InvolvedPersonId):
            self.id = InvolvedPersonId(self.id)

        if not isinstance(self.involvedPersonContact, list):
            self.involvedPersonContact = [self.involvedPersonContact] if self.involvedPersonContact is not None else []
        self.involvedPersonContact = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.involvedPersonContact]

        if not isinstance(self.involvment, list):
            self.involvment = [self.involvment] if self.involvment is not None else []
        self.involvment = [v if isinstance(v, str) else str(v) for v in self.involvment]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SynchronizedText(Resource):
    """
    SYLT This is another way of incorporating the words, said or sung lyrics, in the audio file as text, this time,
    however, in sync with the audio. It might also be used to describing events e.g. occurring on a stage or on the
    screen in sync with the audio. The header includes a content descriptor, represented with as terminated
    textstring. If no descriptor is entered, 'Content descriptor' is $00 (00) only.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NID3["SynchronizedText"]
    class_class_curie: ClassVar[str] = "nid3:SynchronizedText"
    class_name: ClassVar[str] = "SynchronizedText"
    class_model_uri: ClassVar[URIRef] = NID3.SynchronizedText

    id: Union[str, SynchronizedTextId] = None
    hasSynchronizedTextElement: Optional[Union[Union[str, SynchronizedTextElementId], list[Union[str, SynchronizedTextElementId]]]] = empty_list()
    synchronizedTextContentDescriptor: Optional[Union[str, list[str]]] = empty_list()
    textContentType: Optional[Union[str, list[str]]] = empty_list()
    timestampFormat: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SynchronizedTextId):
            self.id = SynchronizedTextId(self.id)

        if not isinstance(self.hasSynchronizedTextElement, list):
            self.hasSynchronizedTextElement = [self.hasSynchronizedTextElement] if self.hasSynchronizedTextElement is not None else []
        self.hasSynchronizedTextElement = [v if isinstance(v, SynchronizedTextElementId) else SynchronizedTextElementId(v) for v in self.hasSynchronizedTextElement]

        if not isinstance(self.synchronizedTextContentDescriptor, list):
            self.synchronizedTextContentDescriptor = [self.synchronizedTextContentDescriptor] if self.synchronizedTextContentDescriptor is not None else []
        self.synchronizedTextContentDescriptor = [v if isinstance(v, str) else str(v) for v in self.synchronizedTextContentDescriptor]

        if not isinstance(self.textContentType, list):
            self.textContentType = [self.textContentType] if self.textContentType is not None else []
        self.textContentType = [v if isinstance(v, str) else str(v) for v in self.textContentType]

        if not isinstance(self.timestampFormat, list):
            self.timestampFormat = [self.timestampFormat] if self.timestampFormat is not None else []
        self.timestampFormat = [v if isinstance(v, str) else str(v) for v in self.timestampFormat]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SynchronizedTextElement(Resource):
    """
    An element of the synchronized text. It aggregates the actual text content, with the timestamp.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NID3["SynchronizedTextElement"]
    class_class_curie: ClassVar[str] = "nid3:SynchronizedTextElement"
    class_name: ClassVar[str] = "SynchronizedTextElement"
    class_model_uri: ClassVar[URIRef] = NID3.SynchronizedTextElement

    id: Union[str, SynchronizedTextElementId] = None
    textElementContent: Optional[Union[str, list[str]]] = empty_list()
    textElementTimestamp: Optional[Union[int, list[int]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SynchronizedTextElementId):
            self.id = SynchronizedTextElementId(self.id)

        if not isinstance(self.textElementContent, list):
            self.textElementContent = [self.textElementContent] if self.textElementContent is not None else []
        self.textElementContent = [v if isinstance(v, str) else str(v) for v in self.textElementContent]

        if not isinstance(self.textElementTimestamp, list):
            self.textElementTimestamp = [self.textElementTimestamp] if self.textElementTimestamp is not None else []
        self.textElementTimestamp = [v if isinstance(v, int) else int(v) for v in self.textElementTimestamp]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UserDefinedFrame(Resource):
    """
    This frame is intended for one-string text information concerning the audiofile in a similar way to the other
    "T"-frames. The frame body consists of a description of the string, represented as a terminated string, followed
    by the actual string. There may be more than one "TXXX" frame in each tag, but only one with the same description.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NID3["UserDefinedFrame"]
    class_class_curie: ClassVar[str] = "nid3:UserDefinedFrame"
    class_name: ClassVar[str] = "UserDefinedFrame"
    class_model_uri: ClassVar[URIRef] = NID3.UserDefinedFrame

    id: Union[str, UserDefinedFrameId] = None
    userDefinedFrameDescription: Optional[Union[str, list[str]]] = empty_list()
    userDefinedFrameValue: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, UserDefinedFrameId):
            self.id = UserDefinedFrameId(self.id)

        if not isinstance(self.userDefinedFrameDescription, list):
            self.userDefinedFrameDescription = [self.userDefinedFrameDescription] if self.userDefinedFrameDescription is not None else []
        self.userDefinedFrameDescription = [v if isinstance(v, str) else str(v) for v in self.userDefinedFrameDescription]

        if not isinstance(self.userDefinedFrameValue, list):
            self.userDefinedFrameValue = [self.userDefinedFrameValue] if self.userDefinedFrameValue is not None else []
        self.userDefinedFrameValue = [v if isinstance(v, str) else str(v) for v in self.userDefinedFrameValue]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UserDefinedURLFrame(UserDefinedFrame):
    """
    This frame is intended for URL links concerning the audiofile in a similar way to the other "W"-frames. The frame
    body consists of a description of the string, represented as a terminated string, followed by the actual URL. The
    URL is always encoded with ISO-8859-1. There may be more than one "WXXX" frame in each tag, but only one with the
    same description.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NID3["UserDefinedURLFrame"]
    class_class_curie: ClassVar[str] = "nid3:UserDefinedURLFrame"
    class_name: ClassVar[str] = "UserDefinedURLFrame"
    class_model_uri: ClassVar[URIRef] = NID3.UserDefinedURLFrame

    id: Union[str, UserDefinedURLFrameId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, UserDefinedURLFrameId):
            self.id = UserDefinedURLFrameId(self.id)

        super().__post_init__(**kwargs)


# Enumerations


# Slots
class slots:
    pass

slots.albumTitle = Slot(uri=NID3.albumTitle, name="albumTitle", curie=NID3.curie('albumTitle'),
                   model_uri=NID3.albumTitle, domain=ID3Audio, range=Optional[Union[str, list[str]]])

slots.attachedPicture = Slot(uri=NID3.attachedPicture, name="attachedPicture", curie=NID3.curie('attachedPicture'),
                   model_uri=NID3.attachedPicture, domain=ID3Audio, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.audiofileSize = Slot(uri=NID3.audiofileSize, name="audiofileSize", curie=NID3.curie('audiofileSize'),
                   model_uri=NID3.audiofileSize, domain=ID3Audio, range=Optional[Union[int, list[int]]])

slots.backgroundArtist = Slot(uri=NID3.backgroundArtist, name="backgroundArtist", curie=NID3.curie('backgroundArtist'),
                   model_uri=NID3.backgroundArtist, domain=ID3Audio, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.beatsPerMinute = Slot(uri=NID3.beatsPerMinute, name="beatsPerMinute", curie=NID3.curie('beatsPerMinute'),
                   model_uri=NID3.beatsPerMinute, domain=ID3Audio, range=Optional[Union[int, list[int]]])

slots.comments = Slot(uri=NID3.comments, name="comments", curie=NID3.curie('comments'),
                   model_uri=NID3.comments, domain=ID3Audio, range=Optional[Union[str, list[str]]])

slots.commercialInformationURL = Slot(uri=NID3.commercialInformationURL, name="commercialInformationURL", curie=NID3.curie('commercialInformationURL'),
                   model_uri=NID3.commercialInformationURL, domain=ID3Audio, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.composer = Slot(uri=NID3.composer, name="composer", curie=NID3.curie('composer'),
                   model_uri=NID3.composer, domain=ID3Audio, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.conductor = Slot(uri=NID3.conductor, name="conductor", curie=NID3.curie('conductor'),
                   model_uri=NID3.conductor, domain=ID3Audio, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.contentGroupDescription = Slot(uri=NID3.contentGroupDescription, name="contentGroupDescription", curie=NID3.curie('contentGroupDescription'),
                   model_uri=NID3.contentGroupDescription, domain=ID3Audio, range=Optional[Union[str, list[str]]])

slots.contentType = Slot(uri=NID3.contentType, name="contentType", curie=NID3.curie('contentType'),
                   model_uri=NID3.contentType, domain=ID3Audio, range=Optional[Union[str, list[str]]])

slots.copyrightInformationURL = Slot(uri=NID3.copyrightInformationURL, name="copyrightInformationURL", curie=NID3.curie('copyrightInformationURL'),
                   model_uri=NID3.copyrightInformationURL, domain=ID3Audio, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.copyrightMessage = Slot(uri=NID3.copyrightMessage, name="copyrightMessage", curie=NID3.curie('copyrightMessage'),
                   model_uri=NID3.copyrightMessage, domain=ID3Audio, range=Optional[Union[str, list[str]]])

slots.date = Slot(uri=NID3.date, name="date", curie=NID3.curie('date'),
                   model_uri=NID3.date, domain=ID3Audio, range=Optional[Union[Union[str, XSDDateTime], list[Union[str, XSDDateTime]]]])

slots.encodedBy = Slot(uri=NID3.encodedBy, name="encodedBy", curie=NID3.curie('encodedBy'),
                   model_uri=NID3.encodedBy, domain=ID3Audio, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.encodingSettings = Slot(uri=NID3.encodingSettings, name="encodingSettings", curie=NID3.curie('encodingSettings'),
                   model_uri=NID3.encodingSettings, domain=ID3Audio, range=Optional[Union[str, list[str]]])

slots.fileOwner = Slot(uri=NID3.fileOwner, name="fileOwner", curie=NID3.curie('fileOwner'),
                   model_uri=NID3.fileOwner, domain=None, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.fileType = Slot(uri=NID3.fileType, name="fileType", curie=NID3.curie('fileType'),
                   model_uri=NID3.fileType, domain=ID3Audio, range=Optional[Union[str, list[str]]])

slots.generalEncapsulatedObject = Slot(uri=NID3.generalEncapsulatedObject, name="generalEncapsulatedObject", curie=NID3.curie('generalEncapsulatedObject'),
                   model_uri=NID3.generalEncapsulatedObject, domain=ID3Audio, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.hasSynchronizedText = Slot(uri=NID3.hasSynchronizedText, name="hasSynchronizedText", curie=NID3.curie('hasSynchronizedText'),
                   model_uri=NID3.hasSynchronizedText, domain=ID3Audio, range=Optional[Union[Union[str, SynchronizedTextId], list[Union[str, SynchronizedTextId]]]])

slots.hasSynchronizedTextElement = Slot(uri=NID3.hasSynchronizedTextElement, name="hasSynchronizedTextElement", curie=NID3.curie('hasSynchronizedTextElement'),
                   model_uri=NID3.hasSynchronizedTextElement, domain=SynchronizedText, range=Optional[Union[Union[str, SynchronizedTextElementId], list[Union[str, SynchronizedTextElementId]]]])

slots.initialKey = Slot(uri=NID3.initialKey, name="initialKey", curie=NID3.curie('initialKey'),
                   model_uri=NID3.initialKey, domain=ID3Audio, range=Optional[Union[str, list[str]]])

slots.internationalStandardRecordingCode = Slot(uri=NID3.internationalStandardRecordingCode, name="internationalStandardRecordingCode", curie=NID3.curie('internationalStandardRecordingCode'),
                   model_uri=NID3.internationalStandardRecordingCode, domain=ID3Audio, range=Optional[Union[str, list[str]]])

slots.internetRadioStationName = Slot(uri=NID3.internetRadioStationName, name="internetRadioStationName", curie=NID3.curie('internetRadioStationName'),
                   model_uri=NID3.internetRadioStationName, domain=ID3Audio, range=Optional[Union[str, list[str]]])

slots.internetRadioStationOwner = Slot(uri=NID3.internetRadioStationOwner, name="internetRadioStationOwner", curie=NID3.curie('internetRadioStationOwner'),
                   model_uri=NID3.internetRadioStationOwner, domain=ID3Audio, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.interpretedBy = Slot(uri=NID3.interpretedBy, name="interpretedBy", curie=NID3.curie('interpretedBy'),
                   model_uri=NID3.interpretedBy, domain=ID3Audio, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.involvedPerson = Slot(uri=NID3.involvedPerson, name="involvedPerson", curie=NID3.curie('involvedPerson'),
                   model_uri=NID3.involvedPerson, domain=ID3Audio, range=Optional[Union[Union[str, InvolvedPersonId], list[Union[str, InvolvedPersonId]]]])

slots.involvedPersonContact = Slot(uri=NID3.involvedPersonContact, name="involvedPersonContact", curie=NID3.curie('involvedPersonContact'),
                   model_uri=NID3.involvedPersonContact, domain=InvolvedPerson, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.involvment = Slot(uri=NID3.involvment, name="involvment", curie=NID3.curie('involvment'),
                   model_uri=NID3.involvment, domain=InvolvedPerson, range=Optional[Union[str, list[str]]])

slots.language = Slot(uri=NID3.language, name="language", curie=NID3.curie('language'),
                   model_uri=NID3.language, domain=ID3Audio, range=Optional[Union[str, list[str]]])

slots.leadArtist = Slot(uri=NID3.leadArtist, name="leadArtist", curie=NID3.curie('leadArtist'),
                   model_uri=NID3.leadArtist, domain=ID3Audio, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.length = Slot(uri=NID3.length, name="length", curie=NID3.curie('length'),
                   model_uri=NID3.length, domain=ID3Audio, range=Optional[Union[str, list[str]]])

slots.licensee = Slot(uri=NID3.licensee, name="licensee", curie=NID3.curie('licensee'),
                   model_uri=NID3.licensee, domain=ID3Audio, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.mediaType = Slot(uri=NID3.mediaType, name="mediaType", curie=NID3.curie('mediaType'),
                   model_uri=NID3.mediaType, domain=ID3Audio, range=Optional[Union[str, list[str]]])

slots.musicCDIdentifier = Slot(uri=NID3.musicCDIdentifier, name="musicCDIdentifier", curie=NID3.curie('musicCDIdentifier'),
                   model_uri=NID3.musicCDIdentifier, domain=ID3Audio, range=Optional[Union[str, list[str]]])

slots.officialArtistWebpage = Slot(uri=NID3.officialArtistWebpage, name="officialArtistWebpage", curie=NID3.curie('officialArtistWebpage'),
                   model_uri=NID3.officialArtistWebpage, domain=ID3Audio, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.officialAudioSourceWebpage = Slot(uri=NID3.officialAudioSourceWebpage, name="officialAudioSourceWebpage", curie=NID3.curie('officialAudioSourceWebpage'),
                   model_uri=NID3.officialAudioSourceWebpage, domain=ID3Audio, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.officialFileWebpage = Slot(uri=NID3.officialFileWebpage, name="officialFileWebpage", curie=NID3.curie('officialFileWebpage'),
                   model_uri=NID3.officialFileWebpage, domain=ID3Audio, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.officialInternetRadioStationHomepage = Slot(uri=NID3.officialInternetRadioStationHomepage, name="officialInternetRadioStationHomepage", curie=NID3.curie('officialInternetRadioStationHomepage'),
                   model_uri=NID3.officialInternetRadioStationHomepage, domain=ID3Audio, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.originalAlbumTitle = Slot(uri=NID3.originalAlbumTitle, name="originalAlbumTitle", curie=NID3.curie('originalAlbumTitle'),
                   model_uri=NID3.originalAlbumTitle, domain=ID3Audio, range=Optional[Union[str, list[str]]])

slots.originalArtist = Slot(uri=NID3.originalArtist, name="originalArtist", curie=NID3.curie('originalArtist'),
                   model_uri=NID3.originalArtist, domain=ID3Audio, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.originalFilename = Slot(uri=NID3.originalFilename, name="originalFilename", curie=NID3.curie('originalFilename'),
                   model_uri=NID3.originalFilename, domain=ID3Audio, range=Optional[Union[str, list[str]]])

slots.originalReleaseYear = Slot(uri=NID3.originalReleaseYear, name="originalReleaseYear", curie=NID3.curie('originalReleaseYear'),
                   model_uri=NID3.originalReleaseYear, domain=ID3Audio, range=Optional[Union[int, list[int]]])

slots.originalTextWriter = Slot(uri=NID3.originalTextWriter, name="originalTextWriter", curie=NID3.curie('originalTextWriter'),
                   model_uri=NID3.originalTextWriter, domain=ID3Audio, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.partOfSet = Slot(uri=NID3.partOfSet, name="partOfSet", curie=NID3.curie('partOfSet'),
                   model_uri=NID3.partOfSet, domain=ID3Audio, range=Optional[Union[str, list[str]]])

slots.paymentURL = Slot(uri=NID3.paymentURL, name="paymentURL", curie=NID3.curie('paymentURL'),
                   model_uri=NID3.paymentURL, domain=ID3Audio, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.playlistDelay = Slot(uri=NID3.playlistDelay, name="playlistDelay", curie=NID3.curie('playlistDelay'),
                   model_uri=NID3.playlistDelay, domain=ID3Audio, range=Optional[Union[int, list[int]]])

slots.publisher = Slot(uri=NID3.publisher, name="publisher", curie=NID3.curie('publisher'),
                   model_uri=NID3.publisher, domain=ID3Audio, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.publishersWebpage = Slot(uri=NID3.publishersWebpage, name="publishersWebpage", curie=NID3.curie('publishersWebpage'),
                   model_uri=NID3.publishersWebpage, domain=ID3Audio, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.recordingDate = Slot(uri=NID3.recordingDate, name="recordingDate", curie=NID3.curie('recordingDate'),
                   model_uri=NID3.recordingDate, domain=ID3Audio, range=Optional[Union[str, list[str]]])

slots.recordingYear = Slot(uri=NID3.recordingYear, name="recordingYear", curie=NID3.curie('recordingYear'),
                   model_uri=NID3.recordingYear, domain=ID3Audio, range=Optional[Union[int, list[int]]])

slots.subtitle = Slot(uri=NID3.subtitle, name="subtitle", curie=NID3.curie('subtitle'),
                   model_uri=NID3.subtitle, domain=ID3Audio, range=Optional[Union[str, list[str]]])

slots.synchronizedTextContentDescriptor = Slot(uri=NID3.synchronizedTextContentDescriptor, name="synchronizedTextContentDescriptor", curie=NID3.curie('synchronizedTextContentDescriptor'),
                   model_uri=NID3.synchronizedTextContentDescriptor, domain=SynchronizedText, range=Optional[Union[str, list[str]]])

slots.textContentType = Slot(uri=NID3.textContentType, name="textContentType", curie=NID3.curie('textContentType'),
                   model_uri=NID3.textContentType, domain=SynchronizedText, range=Optional[Union[str, list[str]]])

slots.textElementContent = Slot(uri=NID3.textElementContent, name="textElementContent", curie=NID3.curie('textElementContent'),
                   model_uri=NID3.textElementContent, domain=SynchronizedTextElement, range=Optional[Union[str, list[str]]])

slots.textElementTimestamp = Slot(uri=NID3.textElementTimestamp, name="textElementTimestamp", curie=NID3.curie('textElementTimestamp'),
                   model_uri=NID3.textElementTimestamp, domain=SynchronizedTextElement, range=Optional[Union[int, list[int]]])

slots.textWriter = Slot(uri=NID3.textWriter, name="textWriter", curie=NID3.curie('textWriter'),
                   model_uri=NID3.textWriter, domain=ID3Audio, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.time = Slot(uri=NID3.time, name="time", curie=NID3.curie('time'),
                   model_uri=NID3.time, domain=ID3Audio, range=Optional[Union[str, list[str]]])

slots.timestampFormat = Slot(uri=NID3.timestampFormat, name="timestampFormat", curie=NID3.curie('timestampFormat'),
                   model_uri=NID3.timestampFormat, domain=SynchronizedText, range=Optional[Union[str, list[str]]])

slots.title = Slot(uri=NID3.title, name="title", curie=NID3.curie('title'),
                   model_uri=NID3.title, domain=ID3Audio, range=Optional[Union[str, list[str]]])

slots.trackNumber = Slot(uri=NID3.trackNumber, name="trackNumber", curie=NID3.curie('trackNumber'),
                   model_uri=NID3.trackNumber, domain=ID3Audio, range=Optional[Union[str, list[str]]])

slots.uniqueFileIdentifier = Slot(uri=NID3.uniqueFileIdentifier, name="uniqueFileIdentifier", curie=NID3.curie('uniqueFileIdentifier'),
                   model_uri=NID3.uniqueFileIdentifier, domain=ID3Audio, range=Optional[Union[str, list[str]]])

slots.unsynchronizedTextContent = Slot(uri=NID3.unsynchronizedTextContent, name="unsynchronizedTextContent", curie=NID3.curie('unsynchronizedTextContent'),
                   model_uri=NID3.unsynchronizedTextContent, domain=ID3Audio, range=Optional[Union[str, list[str]]])

slots.unsynchronizedTextContentDescriptor = Slot(uri=NID3.unsynchronizedTextContentDescriptor, name="unsynchronizedTextContentDescriptor", curie=NID3.curie('unsynchronizedTextContentDescriptor'),
                   model_uri=NID3.unsynchronizedTextContentDescriptor, domain=ID3Audio, range=Optional[Union[str, list[str]]])

slots.userDefinedFrame = Slot(uri=NID3.userDefinedFrame, name="userDefinedFrame", curie=NID3.curie('userDefinedFrame'),
                   model_uri=NID3.userDefinedFrame, domain=ID3Audio, range=Optional[Union[Union[str, UserDefinedFrameId], list[Union[str, UserDefinedFrameId]]]])

slots.userDefinedFrameDescription = Slot(uri=NID3.userDefinedFrameDescription, name="userDefinedFrameDescription", curie=NID3.curie('userDefinedFrameDescription'),
                   model_uri=NID3.userDefinedFrameDescription, domain=UserDefinedFrame, range=Optional[Union[str, list[str]]])

slots.userDefinedFrameValue = Slot(uri=NID3.userDefinedFrameValue, name="userDefinedFrameValue", curie=NID3.curie('userDefinedFrameValue'),
                   model_uri=NID3.userDefinedFrameValue, domain=UserDefinedFrame, range=Optional[Union[str, list[str]]])

slots.id = Slot(uri=BASE.id, name="id", curie=BASE.curie('id'),
                   model_uri=NID3.id, domain=None, range=URIRef)

