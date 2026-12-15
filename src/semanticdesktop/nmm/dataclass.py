# Copyright 2007, NEPOMUK Consortium
# Copyright 2007-2009, DFKI
# Copyright 2009-2010, Evgeny Egorochkin <phreedom.stdin@gmail.com>
# Copyright 2009, Leo Sauermann <leo.sauermann@dfki.de>
# Copyright 2009-2012, Sebastian Trueg <trueg@kde.org>
# Copyright 2010, Andrew Lake <jamboarder@yahoo.com>
# Licence: https://semanticdesktop.link/licence/

# id: https://w3id.org/semanticdesktop/nmm
# description: The NMM vocabulary, adapted from its upstream source.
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

from linkml_runtime.linkml_model.types import Datetime, Float, Integer, String, Uriorcurie
from linkml_runtime.utils.metamodelcore import URIorCURIE, XSDDateTime

metamodel_version = "1.12.0"
version = "0.1.0"

# Namespaces
BASE = CurieNamespace('base', 'https://w3id.org/semanticdesktop/base#')
LEGACY_NMM = CurieNamespace('legacy_nmm', 'http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
NMM = CurieNamespace('nmm', 'https://w3id.org/semanticdesktop/nmm#')
RDFS = CurieNamespace('rdfs', 'http://www.w3.org/2000/01/rdf-schema#')
XSD = CurieNamespace('xsd', 'http://www.w3.org/2001/XMLSchema#')
DEFAULT_ = NMM


# Types
class XsdDuration(String):
    """ A length of time in the XML Schema duration form. """
    type_class_uri = XSD["duration"]
    type_class_curie = "xsd:duration"
    type_name = "xsdDuration"
    type_model_uri = NMM.XsdDuration


# Class references
class ResourceId(URIorCURIE):
    pass


class MovieId(ResourceId):
    pass


class MusicAlbumId(ResourceId):
    pass


class MusicPieceId(ResourceId):
    pass


class TVSeasonId(ResourceId):
    pass


class TVSeriesId(ResourceId):
    pass


class TVShowId(ResourceId):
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
    class_model_uri: ClassVar[URIRef] = NMM.Resource

    id: Union[str, ResourceId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ResourceId):
            self.id = ResourceId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Movie(Resource):
    """
    A Movie
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NMM["Movie"]
    class_class_curie: ClassVar[str] = "nmm:Movie"
    class_name: ClassVar[str] = "Movie"
    class_model_uri: ClassVar[URIRef] = NMM.Movie

    id: Union[str, MovieId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MovieId):
            self.id = MovieId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MusicAlbum(Resource):
    """
    The music album as provided by the publisher. Not to be confused with media lists or collections.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NMM["MusicAlbum"]
    class_class_curie: ClassVar[str] = "nmm:MusicAlbum"
    class_name: ClassVar[str] = "MusicAlbum"
    class_model_uri: ClassVar[URIRef] = NMM.MusicAlbum

    id: Union[str, MusicAlbumId] = None
    albumArtist: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    albumConductor: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    albumGain: Optional[float] = None
    albumPeakGain: Optional[float] = None
    albumProducer: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    albumTrackCount: Optional[int] = None
    internationalStandardRecordingCode: Optional[str] = None
    musicBrainzAlbumID: Optional[str] = None
    musicCDIdentifier: Optional[Union[str, list[str]]] = empty_list()
    setSize: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MusicAlbumId):
            self.id = MusicAlbumId(self.id)

        if not isinstance(self.albumArtist, list):
            self.albumArtist = [self.albumArtist] if self.albumArtist is not None else []
        self.albumArtist = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.albumArtist]

        if not isinstance(self.albumConductor, list):
            self.albumConductor = [self.albumConductor] if self.albumConductor is not None else []
        self.albumConductor = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.albumConductor]

        if self.albumGain is not None and not isinstance(self.albumGain, float):
            self.albumGain = float(self.albumGain)

        if self.albumPeakGain is not None and not isinstance(self.albumPeakGain, float):
            self.albumPeakGain = float(self.albumPeakGain)

        if not isinstance(self.albumProducer, list):
            self.albumProducer = [self.albumProducer] if self.albumProducer is not None else []
        self.albumProducer = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.albumProducer]

        if self.albumTrackCount is not None and not isinstance(self.albumTrackCount, int):
            self.albumTrackCount = int(self.albumTrackCount)

        if self.internationalStandardRecordingCode is not None and not isinstance(self.internationalStandardRecordingCode, str):
            self.internationalStandardRecordingCode = str(self.internationalStandardRecordingCode)

        if self.musicBrainzAlbumID is not None and not isinstance(self.musicBrainzAlbumID, str):
            self.musicBrainzAlbumID = str(self.musicBrainzAlbumID)

        if not isinstance(self.musicCDIdentifier, list):
            self.musicCDIdentifier = [self.musicCDIdentifier] if self.musicCDIdentifier is not None else []
        self.musicCDIdentifier = [v if isinstance(v, str) else str(v) for v in self.musicCDIdentifier]

        if self.setSize is not None and not isinstance(self.setSize, int):
            self.setSize = int(self.setSize)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MusicPiece(Resource):
    """
    Used to assign music-specific properties such a BPM to video and audio
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NMM["MusicPiece"]
    class_class_curie: ClassVar[str] = "nmm:MusicPiece"
    class_name: ClassVar[str] = "MusicPiece"
    class_model_uri: ClassVar[URIRef] = NMM.MusicPiece

    id: Union[str, MusicPieceId] = None
    beatsPerMinute: Optional[Union[int, list[int]]] = empty_list()
    composer: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    lyricist: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    musicAlbum: Optional[Union[str, MusicAlbumId]] = None
    musicBrainzTrackID: Optional[str] = None
    performer: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    setNumber: Optional[int] = None
    trackGain: Optional[float] = None
    trackNumber: Optional[int] = None
    trackPeakGain: Optional[float] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MusicPieceId):
            self.id = MusicPieceId(self.id)

        if not isinstance(self.beatsPerMinute, list):
            self.beatsPerMinute = [self.beatsPerMinute] if self.beatsPerMinute is not None else []
        self.beatsPerMinute = [v if isinstance(v, int) else int(v) for v in self.beatsPerMinute]

        if not isinstance(self.composer, list):
            self.composer = [self.composer] if self.composer is not None else []
        self.composer = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.composer]

        if not isinstance(self.lyricist, list):
            self.lyricist = [self.lyricist] if self.lyricist is not None else []
        self.lyricist = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.lyricist]

        if self.musicAlbum is not None and not isinstance(self.musicAlbum, MusicAlbumId):
            self.musicAlbum = MusicAlbumId(self.musicAlbum)

        if self.musicBrainzTrackID is not None and not isinstance(self.musicBrainzTrackID, str):
            self.musicBrainzTrackID = str(self.musicBrainzTrackID)

        if not isinstance(self.performer, list):
            self.performer = [self.performer] if self.performer is not None else []
        self.performer = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.performer]

        if self.setNumber is not None and not isinstance(self.setNumber, int):
            self.setNumber = int(self.setNumber)

        if self.trackGain is not None and not isinstance(self.trackGain, float):
            self.trackGain = float(self.trackGain)

        if self.trackNumber is not None and not isinstance(self.trackNumber, int):
            self.trackNumber = int(self.trackNumber)

        if self.trackPeakGain is not None and not isinstance(self.trackPeakGain, float):
            self.trackPeakGain = float(self.trackPeakGain)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TVSeason(Resource):
    """
    A season of a TV Show
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NMM["TVSeason"]
    class_class_curie: ClassVar[str] = "nmm:TVSeason"
    class_name: ClassVar[str] = "TVSeason"
    class_model_uri: ClassVar[URIRef] = NMM.TVSeason

    id: Union[str, TVSeasonId] = None
    seasonNumber: int = None
    seasonOf: Union[str, TVSeriesId] = None
    hasSeasonEpisode: Optional[Union[Union[str, TVShowId], list[Union[str, TVShowId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TVSeasonId):
            self.id = TVSeasonId(self.id)

        if self._is_empty(self.seasonNumber):
            self.MissingRequiredField("seasonNumber")
        if not isinstance(self.seasonNumber, int):
            self.seasonNumber = int(self.seasonNumber)

        if self._is_empty(self.seasonOf):
            self.MissingRequiredField("seasonOf")
        if not isinstance(self.seasonOf, TVSeriesId):
            self.seasonOf = TVSeriesId(self.seasonOf)

        if not isinstance(self.hasSeasonEpisode, list):
            self.hasSeasonEpisode = [self.hasSeasonEpisode] if self.hasSeasonEpisode is not None else []
        self.hasSeasonEpisode = [v if isinstance(v, TVShowId) else TVShowId(v) for v in self.hasSeasonEpisode]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TVSeries(Resource):
    """
    A TV Series has multiple seasons and episodes
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NMM["TVSeries"]
    class_class_curie: ClassVar[str] = "nmm:TVSeries"
    class_name: ClassVar[str] = "TVSeries"
    class_model_uri: ClassVar[URIRef] = NMM.TVSeries

    id: Union[str, TVSeriesId] = None
    hasEpisode: Optional[Union[Union[str, TVShowId], list[Union[str, TVShowId]]]] = empty_list()
    hasSeason: Optional[Union[Union[str, TVSeasonId], list[Union[str, TVSeasonId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TVSeriesId):
            self.id = TVSeriesId(self.id)

        if not isinstance(self.hasEpisode, list):
            self.hasEpisode = [self.hasEpisode] if self.hasEpisode is not None else []
        self.hasEpisode = [v if isinstance(v, TVShowId) else TVShowId(v) for v in self.hasEpisode]

        if not isinstance(self.hasSeason, list):
            self.hasSeason = [self.hasSeason] if self.hasSeason is not None else []
        self.hasSeason = [v if isinstance(v, TVSeasonId) else TVSeasonId(v) for v in self.hasSeason]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TVShow(Resource):
    """
    A TV Show
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NMM["TVShow"]
    class_class_curie: ClassVar[str] = "nmm:TVShow"
    class_name: ClassVar[str] = "TVShow"
    class_model_uri: ClassVar[URIRef] = NMM.TVShow

    id: Union[str, TVShowId] = None
    episodeNumber: Optional[int] = None
    isPartOfSeason: Optional[Union[str, TVSeasonId]] = None
    season: Optional[int] = None
    series: Optional[Union[str, TVSeriesId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TVShowId):
            self.id = TVShowId(self.id)

        if self.episodeNumber is not None and not isinstance(self.episodeNumber, int):
            self.episodeNumber = int(self.episodeNumber)

        if self.isPartOfSeason is not None and not isinstance(self.isPartOfSeason, TVSeasonId):
            self.isPartOfSeason = TVSeasonId(self.isPartOfSeason)

        if self.season is not None and not isinstance(self.season, int):
            self.season = int(self.season)

        if self.series is not None and not isinstance(self.series, TVSeriesId):
            self.series = TVSeriesId(self.series)

        super().__post_init__(**kwargs)


# Enumerations


# Slots
class slots:
    pass

slots.actor = Slot(uri=NMM.actor, name="actor", curie=NMM.curie('actor'),
                   model_uri=NMM.actor, domain=None, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.albumArtist = Slot(uri=NMM.albumArtist, name="albumArtist", curie=NMM.curie('albumArtist'),
                   model_uri=NMM.albumArtist, domain=MusicAlbum, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.albumConductor = Slot(uri=NMM.albumConductor, name="albumConductor", curie=NMM.curie('albumConductor'),
                   model_uri=NMM.albumConductor, domain=MusicAlbum, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.albumGain = Slot(uri=NMM.albumGain, name="albumGain", curie=NMM.curie('albumGain'),
                   model_uri=NMM.albumGain, domain=MusicAlbum, range=Optional[float])

slots.albumPeakGain = Slot(uri=NMM.albumPeakGain, name="albumPeakGain", curie=NMM.curie('albumPeakGain'),
                   model_uri=NMM.albumPeakGain, domain=MusicAlbum, range=Optional[float])

slots.albumProducer = Slot(uri=NMM.albumProducer, name="albumProducer", curie=NMM.curie('albumProducer'),
                   model_uri=NMM.albumProducer, domain=MusicAlbum, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.albumTrackCount = Slot(uri=NMM.albumTrackCount, name="albumTrackCount", curie=NMM.curie('albumTrackCount'),
                   model_uri=NMM.albumTrackCount, domain=MusicAlbum, range=Optional[int])

slots.artwork = Slot(uri=NMM.artwork, name="artwork", curie=NMM.curie('artwork'),
                   model_uri=NMM.artwork, domain=None, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.assistantDirector = Slot(uri=NMM.assistantDirector, name="assistantDirector", curie=NMM.curie('assistantDirector'),
                   model_uri=NMM.assistantDirector, domain=None, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.audienceRating = Slot(uri=NMM.audienceRating, name="audienceRating", curie=NMM.curie('audienceRating'),
                   model_uri=NMM.audienceRating, domain=None, range=Optional[Union[str, list[str]]])

slots.beatsPerMinute = Slot(uri=NMM.beatsPerMinute, name="beatsPerMinute", curie=NMM.curie('beatsPerMinute'),
                   model_uri=NMM.beatsPerMinute, domain=MusicPiece, range=Optional[Union[int, list[int]]])

slots.cinematographer = Slot(uri=NMM.cinematographer, name="cinematographer", curie=NMM.curie('cinematographer'),
                   model_uri=NMM.cinematographer, domain=None, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.composer = Slot(uri=NMM.composer, name="composer", curie=NMM.curie('composer'),
                   model_uri=NMM.composer, domain=MusicPiece, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.director = Slot(uri=NMM.director, name="director", curie=NMM.curie('director'),
                   model_uri=NMM.director, domain=None, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.episodeNumber = Slot(uri=NMM.episodeNumber, name="episodeNumber", curie=NMM.curie('episodeNumber'),
                   model_uri=NMM.episodeNumber, domain=TVShow, range=Optional[int])

slots.genre = Slot(uri=NMM.genre, name="genre", curie=NMM.curie('genre'),
                   model_uri=NMM.genre, domain=None, range=Optional[Union[str, list[str]]])

slots.hasEpisode = Slot(uri=NMM.hasEpisode, name="hasEpisode", curie=NMM.curie('hasEpisode'),
                   model_uri=NMM.hasEpisode, domain=TVSeries, range=Optional[Union[Union[str, TVShowId], list[Union[str, TVShowId]]]])

slots.hasSeason = Slot(uri=NMM.hasSeason, name="hasSeason", curie=NMM.curie('hasSeason'),
                   model_uri=NMM.hasSeason, domain=TVSeries, range=Optional[Union[Union[str, TVSeasonId], list[Union[str, TVSeasonId]]]])

slots.hasSeasonEpisode = Slot(uri=NMM.hasSeasonEpisode, name="hasSeasonEpisode", curie=NMM.curie('hasSeasonEpisode'),
                   model_uri=NMM.hasSeasonEpisode, domain=TVSeason, range=Optional[Union[Union[str, TVShowId], list[Union[str, TVShowId]]]])

slots.internationalStandardRecordingCode = Slot(uri=NMM.internationalStandardRecordingCode, name="internationalStandardRecordingCode", curie=NMM.curie('internationalStandardRecordingCode'),
                   model_uri=NMM.internationalStandardRecordingCode, domain=MusicAlbum, range=Optional[str])

slots.isPartOfSeason = Slot(uri=NMM.isPartOfSeason, name="isPartOfSeason", curie=NMM.curie('isPartOfSeason'),
                   model_uri=NMM.isPartOfSeason, domain=TVShow, range=Optional[Union[str, TVSeasonId]])

slots.lyricist = Slot(uri=NMM.lyricist, name="lyricist", curie=NMM.curie('lyricist'),
                   model_uri=NMM.lyricist, domain=MusicPiece, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.musicAlbum = Slot(uri=NMM.musicAlbum, name="musicAlbum", curie=NMM.curie('musicAlbum'),
                   model_uri=NMM.musicAlbum, domain=MusicPiece, range=Optional[Union[str, MusicAlbumId]])

slots.musicBrainzAlbumID = Slot(uri=NMM.musicBrainzAlbumID, name="musicBrainzAlbumID", curie=NMM.curie('musicBrainzAlbumID'),
                   model_uri=NMM.musicBrainzAlbumID, domain=MusicAlbum, range=Optional[str])

slots.musicBrainzTrackID = Slot(uri=NMM.musicBrainzTrackID, name="musicBrainzTrackID", curie=NMM.curie('musicBrainzTrackID'),
                   model_uri=NMM.musicBrainzTrackID, domain=MusicPiece, range=Optional[str])

slots.musicCDIdentifier = Slot(uri=NMM.musicCDIdentifier, name="musicCDIdentifier", curie=NMM.curie('musicCDIdentifier'),
                   model_uri=NMM.musicCDIdentifier, domain=MusicAlbum, range=Optional[Union[str, list[str]]])

slots.performer = Slot(uri=NMM.performer, name="performer", curie=NMM.curie('performer'),
                   model_uri=NMM.performer, domain=MusicPiece, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.producer = Slot(uri=NMM.producer, name="producer", curie=NMM.curie('producer'),
                   model_uri=NMM.producer, domain=None, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.releaseDate = Slot(uri=NMM.releaseDate, name="releaseDate", curie=NMM.curie('releaseDate'),
                   model_uri=NMM.releaseDate, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.season = Slot(uri=NMM.season, name="season", curie=NMM.curie('season'),
                   model_uri=NMM.season, domain=TVShow, range=Optional[int])

slots.seasonNumber = Slot(uri=NMM.seasonNumber, name="seasonNumber", curie=NMM.curie('seasonNumber'),
                   model_uri=NMM.seasonNumber, domain=TVSeason, range=int)

slots.seasonOf = Slot(uri=NMM.seasonOf, name="seasonOf", curie=NMM.curie('seasonOf'),
                   model_uri=NMM.seasonOf, domain=TVSeason, range=Union[str, TVSeriesId])

slots.series = Slot(uri=NMM.series, name="series", curie=NMM.curie('series'),
                   model_uri=NMM.series, domain=TVShow, range=Optional[Union[str, TVSeriesId]])

slots.setNumber = Slot(uri=NMM.setNumber, name="setNumber", curie=NMM.curie('setNumber'),
                   model_uri=NMM.setNumber, domain=MusicPiece, range=Optional[int])

slots.setSize = Slot(uri=NMM.setSize, name="setSize", curie=NMM.curie('setSize'),
                   model_uri=NMM.setSize, domain=MusicAlbum, range=Optional[int])

slots.synopsis = Slot(uri=NMM.synopsis, name="synopsis", curie=NMM.curie('synopsis'),
                   model_uri=NMM.synopsis, domain=None, range=Optional[str])

slots.trackGain = Slot(uri=NMM.trackGain, name="trackGain", curie=NMM.curie('trackGain'),
                   model_uri=NMM.trackGain, domain=MusicPiece, range=Optional[float])

slots.trackNumber = Slot(uri=NMM.trackNumber, name="trackNumber", curie=NMM.curie('trackNumber'),
                   model_uri=NMM.trackNumber, domain=MusicPiece, range=Optional[int])

slots.trackPeakGain = Slot(uri=NMM.trackPeakGain, name="trackPeakGain", curie=NMM.curie('trackPeakGain'),
                   model_uri=NMM.trackPeakGain, domain=MusicPiece, range=Optional[float])

slots.writer = Slot(uri=NMM.writer, name="writer", curie=NMM.curie('writer'),
                   model_uri=NMM.writer, domain=None, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.id = Slot(uri=BASE.id, name="id", curie=BASE.curie('id'),
                   model_uri=NMM.id, domain=None, range=URIRef)

