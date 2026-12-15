# Copyright 2007, NEPOMUK Consortium
# Copyright 2007-2009, DFKI
# Copyright 2009-2010, Evgeny Egorochkin <phreedom.stdin@gmail.com>
# Copyright 2009, Leo Sauermann <leo.sauermann@dfki.de>
# Copyright 2009-2012, Sebastian Trueg <trueg@kde.org>
# Copyright 2010, Andrew Lake <jamboarder@yahoo.com>
# Licence: https://semanticdesktop.link/licence/

# id: https://w3id.org/semanticdesktop/nexif
# description: The NEXIF vocabulary, adapted from its upstream source.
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
LEGACY_NEXIF = CurieNamespace('legacy_nexif', 'http://www.semanticdesktop.org/ontologies/2007/05/10/nexif#')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
NEXIF = CurieNamespace('nexif', 'https://w3id.org/semanticdesktop/nexif#')
RDFS = CurieNamespace('rdfs', 'http://www.w3.org/2000/01/rdf-schema#')
XSD = CurieNamespace('xsd', 'http://www.w3.org/2001/XMLSchema#')
DEFAULT_ = NEXIF


# Types
class XsdDuration(String):
    """ A length of time in the XML Schema duration form. """
    type_class_uri = XSD["duration"]
    type_class_curie = "xsd:duration"
    type_name = "xsdDuration"
    type_model_uri = NEXIF.XsdDuration


# Class references
class ResourceId(URIorCURIE):
    pass


class PhotoId(ResourceId):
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
    class_model_uri: ClassVar[URIRef] = NEXIF.Resource

    id: Union[str, ResourceId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ResourceId):
            self.id = ResourceId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Photo(Resource):
    """
    A photo, an image captured using a camera, an EXIF Image File Directory. Implementation notes: use nie:copyright
    to store copyright notices.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NEXIF["Photo"]
    class_class_curie: ClassVar[str] = "nexif:Photo"
    class_name: ClassVar[str] = "Photo"
    class_model_uri: ClassVar[URIRef] = NEXIF.Photo

    id: Union[str, PhotoId] = None
    apertureValue: Optional[Union[float, list[float]]] = empty_list()
    artist: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    bitsPerSample: Optional[Union[str, list[str]]] = empty_list()
    brightnessValue: Optional[Union[float, list[float]]] = empty_list()
    cfaPattern: Optional[Union[str, list[str]]] = empty_list()
    colorSpace: Optional[Union[str, list[str]]] = empty_list()
    componentsConfiguration: Optional[Union[str, list[str]]] = empty_list()
    compressedBitsPerPixel: Optional[Union[str, list[str]]] = empty_list()
    compression: Optional[Union[str, list[str]]] = empty_list()
    contrast: Optional[Union[str, list[str]]] = empty_list()
    copyright: Optional[Union[str, list[str]]] = empty_list()
    customRendered: Optional[Union[str, list[str]]] = empty_list()
    datatype: Optional[Union[str, list[str]]] = empty_list()
    date: Optional[Union[Union[str, XSDDateTime], list[Union[str, XSDDateTime]]]] = empty_list()
    dateAndOrTime: Optional[Union[str, list[str]]] = empty_list()
    dateTime: Optional[Union[Union[str, XSDDateTime], list[Union[str, XSDDateTime]]]] = empty_list()
    dateTimeDigitized: Optional[Union[Union[str, XSDDateTime], list[Union[str, XSDDateTime]]]] = empty_list()
    dateTimeOriginal: Optional[Union[Union[str, XSDDateTime], list[Union[str, XSDDateTime]]]] = empty_list()
    deviceSettingDescription: Optional[Union[str, list[str]]] = empty_list()
    digitalZoomRatio: Optional[Union[float, list[float]]] = empty_list()
    exifAttribute: Optional[Union[str, list[str]]] = empty_list()
    exifIFDPointer: Optional[Union[Union[str, PhotoId], list[Union[str, PhotoId]]]] = empty_list()
    exifVersion: Optional[Union[str, list[str]]] = empty_list()
    exifdata: Optional[Union[str, list[str]]] = empty_list()
    exposureBiasValue: Optional[Union[float, list[float]]] = empty_list()
    exposureIndex: Optional[Union[float, list[float]]] = empty_list()
    exposureMode: Optional[Union[str, list[str]]] = empty_list()
    exposureProgram: Optional[Union[str, list[str]]] = empty_list()
    exposureTime: Optional[Union[float, list[float]]] = empty_list()
    fNumber: Optional[Union[float, list[float]]] = empty_list()
    fileSource: Optional[Union[str, list[str]]] = empty_list()
    flash: Optional[Union[str, list[str]]] = empty_list()
    flashEnergy: Optional[Union[float, list[float]]] = empty_list()
    flashpixVersion: Optional[Union[str, list[str]]] = empty_list()
    focalLength: Optional[Union[float, list[float]]] = empty_list()
    focalLengthIn35mmFilm: Optional[Union[int, list[int]]] = empty_list()
    focalPlaneResolutionUnit: Optional[Union[str, list[str]]] = empty_list()
    focalPlaneXResolution: Optional[Union[float, list[float]]] = empty_list()
    focalPlaneYResolution: Optional[Union[float, list[float]]] = empty_list()
    gainControl: Optional[Union[str, list[str]]] = empty_list()
    geo: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    gps: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    gpsAltitudeRef: Optional[Union[str, list[str]]] = empty_list()
    gpsAreaInformation: Optional[Union[str, list[str]]] = empty_list()
    gpsDOP: Optional[Union[str, list[str]]] = empty_list()
    gpsDateStamp: Optional[Union[Union[str, XSDDateTime], list[Union[str, XSDDateTime]]]] = empty_list()
    gpsDestBearing: Optional[Union[str, list[str]]] = empty_list()
    gpsDestBearingRef: Optional[Union[str, list[str]]] = empty_list()
    gpsDestDistance: Optional[Union[str, list[str]]] = empty_list()
    gpsDestDistanceRef: Optional[Union[str, list[str]]] = empty_list()
    gpsDestLatitudeRef: Optional[Union[str, list[str]]] = empty_list()
    gpsDestLongitudeRef: Optional[Union[str, list[str]]] = empty_list()
    gpsDifferential: Optional[Union[str, list[str]]] = empty_list()
    gpsImgDirection: Optional[Union[str, list[str]]] = empty_list()
    gpsImgDirectionRef: Optional[Union[str, list[str]]] = empty_list()
    gpsInfo: Optional[Union[str, list[str]]] = empty_list()
    gpsInfoIFDPointer: Optional[Union[Union[str, PhotoId], list[Union[str, PhotoId]]]] = empty_list()
    gpsLatitudeRef: Optional[Union[str, list[str]]] = empty_list()
    gpsLongitudeRef: Optional[Union[str, list[str]]] = empty_list()
    gpsMapDatum: Optional[Union[str, list[str]]] = empty_list()
    gpsMeasureMode: Optional[Union[str, list[str]]] = empty_list()
    gpsProcessingMethod: Optional[Union[str, list[str]]] = empty_list()
    gpsSatellites: Optional[Union[str, list[str]]] = empty_list()
    gpsSpeed: Optional[Union[str, list[str]]] = empty_list()
    gpsSpeedRef: Optional[Union[str, list[str]]] = empty_list()
    gpsStatus: Optional[Union[str, list[str]]] = empty_list()
    gpsTimeStamp: Optional[Union[str, list[str]]] = empty_list()
    gpsTrack: Optional[Union[str, list[str]]] = empty_list()
    gpsTrackRef: Optional[Union[str, list[str]]] = empty_list()
    gpsVersionID: Optional[Union[str, list[str]]] = empty_list()
    height: Optional[Union[int, list[int]]] = empty_list()
    ifdPointer: Optional[Union[Union[str, PhotoId], list[Union[str, PhotoId]]]] = empty_list()
    imageConfig: Optional[Union[str, list[str]]] = empty_list()
    imageDataCharacter: Optional[Union[str, list[str]]] = empty_list()
    imageDataStruct: Optional[Union[str, list[str]]] = empty_list()
    imageDescription: Optional[Union[str, list[str]]] = empty_list()
    imageLength: Optional[Union[int, list[int]]] = empty_list()
    imageUniqueID: Optional[Union[str, list[str]]] = empty_list()
    imageWidth: Optional[Union[int, list[int]]] = empty_list()
    interopInfo: Optional[Union[str, list[str]]] = empty_list()
    interoperabilityIFDPointer: Optional[Union[Union[str, PhotoId], list[Union[str, PhotoId]]]] = empty_list()
    interoperabilityIndex: Optional[Union[str, list[str]]] = empty_list()
    interoperabilityVersion: Optional[Union[str, list[str]]] = empty_list()
    isoSpeedRatings: Optional[Union[int, list[int]]] = empty_list()
    jpegInterchangeFormat: Optional[Union[int, list[int]]] = empty_list()
    jpegInterchangeFormatLength: Optional[Union[int, list[int]]] = empty_list()
    length: Optional[Union[str, list[str]]] = empty_list()
    lightSource: Optional[Union[str, list[str]]] = empty_list()
    make: Optional[Union[str, list[str]]] = empty_list()
    makerNote: Optional[Union[str, list[str]]] = empty_list()
    maxApertureValue: Optional[Union[float, list[float]]] = empty_list()
    meter: Optional[Union[str, list[str]]] = empty_list()
    meteringMode: Optional[Union[str, list[str]]] = empty_list()
    mm: Optional[Union[str, list[str]]] = empty_list()
    model: Optional[Union[str, list[str]]] = empty_list()
    oecf: Optional[Union[str, list[str]]] = empty_list()
    orientation: Optional[Union[int, list[int]]] = empty_list()
    photometricInterpretation: Optional[Union[str, list[str]]] = empty_list()
    pictTaking: Optional[Union[str, list[str]]] = empty_list()
    pimBrightness: Optional[Union[str, list[str]]] = empty_list()
    pimColorBalance: Optional[Union[str, list[str]]] = empty_list()
    pimContrast: Optional[Union[str, list[str]]] = empty_list()
    pimInfo: Optional[Union[str, list[str]]] = empty_list()
    pimSaturation: Optional[Union[str, list[str]]] = empty_list()
    pimSharpness: Optional[Union[str, list[str]]] = empty_list()
    pixelXDimension: Optional[Union[str, list[str]]] = empty_list()
    pixelYDimension: Optional[Union[int, list[int]]] = empty_list()
    planarConfiguration: Optional[Union[str, list[str]]] = empty_list()
    primaryChromaticities: Optional[Union[str, list[str]]] = empty_list()
    printImageMatchingIFDPointer: Optional[Union[Union[str, PhotoId], list[Union[str, PhotoId]]]] = empty_list()
    recOffset: Optional[Union[int, list[int]]] = empty_list()
    referenceBlackWhite: Optional[Union[str, list[str]]] = empty_list()
    relatedFile: Optional[Union[str, list[str]]] = empty_list()
    relatedImageFileFormat: Optional[Union[str, list[str]]] = empty_list()
    relatedImageLength: Optional[Union[int, list[int]]] = empty_list()
    relatedImageWidth: Optional[Union[str, list[str]]] = empty_list()
    relatedSoundFile: Optional[Union[str, list[str]]] = empty_list()
    resolution: Optional[Union[float, list[float]]] = empty_list()
    resolutionUnit: Optional[Union[str, list[str]]] = empty_list()
    rowsPerStrip: Optional[Union[int, list[int]]] = empty_list()
    samplesPerPixel: Optional[Union[int, list[int]]] = empty_list()
    saturation: Optional[Union[str, list[str]]] = empty_list()
    sceneCaptureType: Optional[Union[str, list[str]]] = empty_list()
    sceneType: Optional[Union[str, list[str]]] = empty_list()
    seconds: Optional[Union[str, list[str]]] = empty_list()
    sensingMethod: Optional[Union[str, list[str]]] = empty_list()
    sharpness: Optional[Union[str, list[str]]] = empty_list()
    shutterSpeedValue: Optional[Union[float, list[float]]] = empty_list()
    software: Optional[Union[str, list[str]]] = empty_list()
    spatialFrequencyResponse: Optional[Union[str, list[str]]] = empty_list()
    spectralSensitivity: Optional[Union[str, list[str]]] = empty_list()
    stripByteCounts: Optional[Union[str, list[str]]] = empty_list()
    stripOffsets: Optional[Union[str, list[str]]] = empty_list()
    subSecTime: Optional[Union[str, list[str]]] = empty_list()
    subSecTimeDigitized: Optional[Union[str, list[str]]] = empty_list()
    subSecTimeOriginal: Optional[Union[str, list[str]]] = empty_list()
    subjectArea: Optional[Union[str, list[str]]] = empty_list()
    subjectDistance: Optional[Union[float, list[float]]] = empty_list()
    subjectDistanceRange: Optional[Union[str, list[str]]] = empty_list()
    subjectLocation: Optional[Union[str, list[str]]] = empty_list()
    subseconds: Optional[Union[str, list[str]]] = empty_list()
    tagNumber: Optional[Union[str, list[str]]] = empty_list()
    tagid: Optional[Union[str, list[str]]] = empty_list()
    transferFunction: Optional[Union[str, list[str]]] = empty_list()
    unknown: Optional[Union[str, list[str]]] = empty_list()
    userComment: Optional[Union[str, list[str]]] = empty_list()
    userInfo: Optional[Union[str, list[str]]] = empty_list()
    versionInfo: Optional[Union[str, list[str]]] = empty_list()
    whiteBalance: Optional[Union[str, list[str]]] = empty_list()
    whitePoint: Optional[Union[str, list[str]]] = empty_list()
    width: Optional[Union[int, list[int]]] = empty_list()
    xResolution: Optional[Union[float, list[float]]] = empty_list()
    yCbCrCoefficients: Optional[Union[str, list[str]]] = empty_list()
    yCbCrPositioning: Optional[Union[str, list[str]]] = empty_list()
    yCbCrSubSampling: Optional[Union[str, list[str]]] = empty_list()
    yResolution: Optional[Union[float, list[float]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, PhotoId):
            self.id = PhotoId(self.id)

        if not isinstance(self.apertureValue, list):
            self.apertureValue = [self.apertureValue] if self.apertureValue is not None else []
        self.apertureValue = [v if isinstance(v, float) else float(v) for v in self.apertureValue]

        if not isinstance(self.artist, list):
            self.artist = [self.artist] if self.artist is not None else []
        self.artist = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.artist]

        if not isinstance(self.bitsPerSample, list):
            self.bitsPerSample = [self.bitsPerSample] if self.bitsPerSample is not None else []
        self.bitsPerSample = [v if isinstance(v, str) else str(v) for v in self.bitsPerSample]

        if not isinstance(self.brightnessValue, list):
            self.brightnessValue = [self.brightnessValue] if self.brightnessValue is not None else []
        self.brightnessValue = [v if isinstance(v, float) else float(v) for v in self.brightnessValue]

        if not isinstance(self.cfaPattern, list):
            self.cfaPattern = [self.cfaPattern] if self.cfaPattern is not None else []
        self.cfaPattern = [v if isinstance(v, str) else str(v) for v in self.cfaPattern]

        if not isinstance(self.colorSpace, list):
            self.colorSpace = [self.colorSpace] if self.colorSpace is not None else []
        self.colorSpace = [v if isinstance(v, str) else str(v) for v in self.colorSpace]

        if not isinstance(self.componentsConfiguration, list):
            self.componentsConfiguration = [self.componentsConfiguration] if self.componentsConfiguration is not None else []
        self.componentsConfiguration = [v if isinstance(v, str) else str(v) for v in self.componentsConfiguration]

        if not isinstance(self.compressedBitsPerPixel, list):
            self.compressedBitsPerPixel = [self.compressedBitsPerPixel] if self.compressedBitsPerPixel is not None else []
        self.compressedBitsPerPixel = [v if isinstance(v, str) else str(v) for v in self.compressedBitsPerPixel]

        if not isinstance(self.compression, list):
            self.compression = [self.compression] if self.compression is not None else []
        self.compression = [v if isinstance(v, str) else str(v) for v in self.compression]

        if not isinstance(self.contrast, list):
            self.contrast = [self.contrast] if self.contrast is not None else []
        self.contrast = [v if isinstance(v, str) else str(v) for v in self.contrast]

        if not isinstance(self.copyright, list):
            self.copyright = [self.copyright] if self.copyright is not None else []
        self.copyright = [v if isinstance(v, str) else str(v) for v in self.copyright]

        if not isinstance(self.customRendered, list):
            self.customRendered = [self.customRendered] if self.customRendered is not None else []
        self.customRendered = [v if isinstance(v, str) else str(v) for v in self.customRendered]

        if not isinstance(self.datatype, list):
            self.datatype = [self.datatype] if self.datatype is not None else []
        self.datatype = [v if isinstance(v, str) else str(v) for v in self.datatype]

        if not isinstance(self.date, list):
            self.date = [self.date] if self.date is not None else []
        self.date = [v if isinstance(v, XSDDateTime) else XSDDateTime(v) for v in self.date]

        if not isinstance(self.dateAndOrTime, list):
            self.dateAndOrTime = [self.dateAndOrTime] if self.dateAndOrTime is not None else []
        self.dateAndOrTime = [v if isinstance(v, str) else str(v) for v in self.dateAndOrTime]

        if not isinstance(self.dateTime, list):
            self.dateTime = [self.dateTime] if self.dateTime is not None else []
        self.dateTime = [v if isinstance(v, XSDDateTime) else XSDDateTime(v) for v in self.dateTime]

        if not isinstance(self.dateTimeDigitized, list):
            self.dateTimeDigitized = [self.dateTimeDigitized] if self.dateTimeDigitized is not None else []
        self.dateTimeDigitized = [v if isinstance(v, XSDDateTime) else XSDDateTime(v) for v in self.dateTimeDigitized]

        if not isinstance(self.dateTimeOriginal, list):
            self.dateTimeOriginal = [self.dateTimeOriginal] if self.dateTimeOriginal is not None else []
        self.dateTimeOriginal = [v if isinstance(v, XSDDateTime) else XSDDateTime(v) for v in self.dateTimeOriginal]

        if not isinstance(self.deviceSettingDescription, list):
            self.deviceSettingDescription = [self.deviceSettingDescription] if self.deviceSettingDescription is not None else []
        self.deviceSettingDescription = [v if isinstance(v, str) else str(v) for v in self.deviceSettingDescription]

        if not isinstance(self.digitalZoomRatio, list):
            self.digitalZoomRatio = [self.digitalZoomRatio] if self.digitalZoomRatio is not None else []
        self.digitalZoomRatio = [v if isinstance(v, float) else float(v) for v in self.digitalZoomRatio]

        if not isinstance(self.exifAttribute, list):
            self.exifAttribute = [self.exifAttribute] if self.exifAttribute is not None else []
        self.exifAttribute = [v if isinstance(v, str) else str(v) for v in self.exifAttribute]

        if not isinstance(self.exifIFDPointer, list):
            self.exifIFDPointer = [self.exifIFDPointer] if self.exifIFDPointer is not None else []
        self.exifIFDPointer = [v if isinstance(v, PhotoId) else PhotoId(v) for v in self.exifIFDPointer]

        if not isinstance(self.exifVersion, list):
            self.exifVersion = [self.exifVersion] if self.exifVersion is not None else []
        self.exifVersion = [v if isinstance(v, str) else str(v) for v in self.exifVersion]

        if not isinstance(self.exifdata, list):
            self.exifdata = [self.exifdata] if self.exifdata is not None else []
        self.exifdata = [v if isinstance(v, str) else str(v) for v in self.exifdata]

        if not isinstance(self.exposureBiasValue, list):
            self.exposureBiasValue = [self.exposureBiasValue] if self.exposureBiasValue is not None else []
        self.exposureBiasValue = [v if isinstance(v, float) else float(v) for v in self.exposureBiasValue]

        if not isinstance(self.exposureIndex, list):
            self.exposureIndex = [self.exposureIndex] if self.exposureIndex is not None else []
        self.exposureIndex = [v if isinstance(v, float) else float(v) for v in self.exposureIndex]

        if not isinstance(self.exposureMode, list):
            self.exposureMode = [self.exposureMode] if self.exposureMode is not None else []
        self.exposureMode = [v if isinstance(v, str) else str(v) for v in self.exposureMode]

        if not isinstance(self.exposureProgram, list):
            self.exposureProgram = [self.exposureProgram] if self.exposureProgram is not None else []
        self.exposureProgram = [v if isinstance(v, str) else str(v) for v in self.exposureProgram]

        if not isinstance(self.exposureTime, list):
            self.exposureTime = [self.exposureTime] if self.exposureTime is not None else []
        self.exposureTime = [v if isinstance(v, float) else float(v) for v in self.exposureTime]

        if not isinstance(self.fNumber, list):
            self.fNumber = [self.fNumber] if self.fNumber is not None else []
        self.fNumber = [v if isinstance(v, float) else float(v) for v in self.fNumber]

        if not isinstance(self.fileSource, list):
            self.fileSource = [self.fileSource] if self.fileSource is not None else []
        self.fileSource = [v if isinstance(v, str) else str(v) for v in self.fileSource]

        if not isinstance(self.flash, list):
            self.flash = [self.flash] if self.flash is not None else []
        self.flash = [v if isinstance(v, str) else str(v) for v in self.flash]

        if not isinstance(self.flashEnergy, list):
            self.flashEnergy = [self.flashEnergy] if self.flashEnergy is not None else []
        self.flashEnergy = [v if isinstance(v, float) else float(v) for v in self.flashEnergy]

        if not isinstance(self.flashpixVersion, list):
            self.flashpixVersion = [self.flashpixVersion] if self.flashpixVersion is not None else []
        self.flashpixVersion = [v if isinstance(v, str) else str(v) for v in self.flashpixVersion]

        if not isinstance(self.focalLength, list):
            self.focalLength = [self.focalLength] if self.focalLength is not None else []
        self.focalLength = [v if isinstance(v, float) else float(v) for v in self.focalLength]

        if not isinstance(self.focalLengthIn35mmFilm, list):
            self.focalLengthIn35mmFilm = [self.focalLengthIn35mmFilm] if self.focalLengthIn35mmFilm is not None else []
        self.focalLengthIn35mmFilm = [v if isinstance(v, int) else int(v) for v in self.focalLengthIn35mmFilm]

        if not isinstance(self.focalPlaneResolutionUnit, list):
            self.focalPlaneResolutionUnit = [self.focalPlaneResolutionUnit] if self.focalPlaneResolutionUnit is not None else []
        self.focalPlaneResolutionUnit = [v if isinstance(v, str) else str(v) for v in self.focalPlaneResolutionUnit]

        if not isinstance(self.focalPlaneXResolution, list):
            self.focalPlaneXResolution = [self.focalPlaneXResolution] if self.focalPlaneXResolution is not None else []
        self.focalPlaneXResolution = [v if isinstance(v, float) else float(v) for v in self.focalPlaneXResolution]

        if not isinstance(self.focalPlaneYResolution, list):
            self.focalPlaneYResolution = [self.focalPlaneYResolution] if self.focalPlaneYResolution is not None else []
        self.focalPlaneYResolution = [v if isinstance(v, float) else float(v) for v in self.focalPlaneYResolution]

        if not isinstance(self.gainControl, list):
            self.gainControl = [self.gainControl] if self.gainControl is not None else []
        self.gainControl = [v if isinstance(v, str) else str(v) for v in self.gainControl]

        if not isinstance(self.geo, list):
            self.geo = [self.geo] if self.geo is not None else []
        self.geo = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.geo]

        if not isinstance(self.gps, list):
            self.gps = [self.gps] if self.gps is not None else []
        self.gps = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.gps]

        if not isinstance(self.gpsAltitudeRef, list):
            self.gpsAltitudeRef = [self.gpsAltitudeRef] if self.gpsAltitudeRef is not None else []
        self.gpsAltitudeRef = [v if isinstance(v, str) else str(v) for v in self.gpsAltitudeRef]

        if not isinstance(self.gpsAreaInformation, list):
            self.gpsAreaInformation = [self.gpsAreaInformation] if self.gpsAreaInformation is not None else []
        self.gpsAreaInformation = [v if isinstance(v, str) else str(v) for v in self.gpsAreaInformation]

        if not isinstance(self.gpsDOP, list):
            self.gpsDOP = [self.gpsDOP] if self.gpsDOP is not None else []
        self.gpsDOP = [v if isinstance(v, str) else str(v) for v in self.gpsDOP]

        if not isinstance(self.gpsDateStamp, list):
            self.gpsDateStamp = [self.gpsDateStamp] if self.gpsDateStamp is not None else []
        self.gpsDateStamp = [v if isinstance(v, XSDDateTime) else XSDDateTime(v) for v in self.gpsDateStamp]

        if not isinstance(self.gpsDestBearing, list):
            self.gpsDestBearing = [self.gpsDestBearing] if self.gpsDestBearing is not None else []
        self.gpsDestBearing = [v if isinstance(v, str) else str(v) for v in self.gpsDestBearing]

        if not isinstance(self.gpsDestBearingRef, list):
            self.gpsDestBearingRef = [self.gpsDestBearingRef] if self.gpsDestBearingRef is not None else []
        self.gpsDestBearingRef = [v if isinstance(v, str) else str(v) for v in self.gpsDestBearingRef]

        if not isinstance(self.gpsDestDistance, list):
            self.gpsDestDistance = [self.gpsDestDistance] if self.gpsDestDistance is not None else []
        self.gpsDestDistance = [v if isinstance(v, str) else str(v) for v in self.gpsDestDistance]

        if not isinstance(self.gpsDestDistanceRef, list):
            self.gpsDestDistanceRef = [self.gpsDestDistanceRef] if self.gpsDestDistanceRef is not None else []
        self.gpsDestDistanceRef = [v if isinstance(v, str) else str(v) for v in self.gpsDestDistanceRef]

        if not isinstance(self.gpsDestLatitudeRef, list):
            self.gpsDestLatitudeRef = [self.gpsDestLatitudeRef] if self.gpsDestLatitudeRef is not None else []
        self.gpsDestLatitudeRef = [v if isinstance(v, str) else str(v) for v in self.gpsDestLatitudeRef]

        if not isinstance(self.gpsDestLongitudeRef, list):
            self.gpsDestLongitudeRef = [self.gpsDestLongitudeRef] if self.gpsDestLongitudeRef is not None else []
        self.gpsDestLongitudeRef = [v if isinstance(v, str) else str(v) for v in self.gpsDestLongitudeRef]

        if not isinstance(self.gpsDifferential, list):
            self.gpsDifferential = [self.gpsDifferential] if self.gpsDifferential is not None else []
        self.gpsDifferential = [v if isinstance(v, str) else str(v) for v in self.gpsDifferential]

        if not isinstance(self.gpsImgDirection, list):
            self.gpsImgDirection = [self.gpsImgDirection] if self.gpsImgDirection is not None else []
        self.gpsImgDirection = [v if isinstance(v, str) else str(v) for v in self.gpsImgDirection]

        if not isinstance(self.gpsImgDirectionRef, list):
            self.gpsImgDirectionRef = [self.gpsImgDirectionRef] if self.gpsImgDirectionRef is not None else []
        self.gpsImgDirectionRef = [v if isinstance(v, str) else str(v) for v in self.gpsImgDirectionRef]

        if not isinstance(self.gpsInfo, list):
            self.gpsInfo = [self.gpsInfo] if self.gpsInfo is not None else []
        self.gpsInfo = [v if isinstance(v, str) else str(v) for v in self.gpsInfo]

        if not isinstance(self.gpsInfoIFDPointer, list):
            self.gpsInfoIFDPointer = [self.gpsInfoIFDPointer] if self.gpsInfoIFDPointer is not None else []
        self.gpsInfoIFDPointer = [v if isinstance(v, PhotoId) else PhotoId(v) for v in self.gpsInfoIFDPointer]

        if not isinstance(self.gpsLatitudeRef, list):
            self.gpsLatitudeRef = [self.gpsLatitudeRef] if self.gpsLatitudeRef is not None else []
        self.gpsLatitudeRef = [v if isinstance(v, str) else str(v) for v in self.gpsLatitudeRef]

        if not isinstance(self.gpsLongitudeRef, list):
            self.gpsLongitudeRef = [self.gpsLongitudeRef] if self.gpsLongitudeRef is not None else []
        self.gpsLongitudeRef = [v if isinstance(v, str) else str(v) for v in self.gpsLongitudeRef]

        if not isinstance(self.gpsMapDatum, list):
            self.gpsMapDatum = [self.gpsMapDatum] if self.gpsMapDatum is not None else []
        self.gpsMapDatum = [v if isinstance(v, str) else str(v) for v in self.gpsMapDatum]

        if not isinstance(self.gpsMeasureMode, list):
            self.gpsMeasureMode = [self.gpsMeasureMode] if self.gpsMeasureMode is not None else []
        self.gpsMeasureMode = [v if isinstance(v, str) else str(v) for v in self.gpsMeasureMode]

        if not isinstance(self.gpsProcessingMethod, list):
            self.gpsProcessingMethod = [self.gpsProcessingMethod] if self.gpsProcessingMethod is not None else []
        self.gpsProcessingMethod = [v if isinstance(v, str) else str(v) for v in self.gpsProcessingMethod]

        if not isinstance(self.gpsSatellites, list):
            self.gpsSatellites = [self.gpsSatellites] if self.gpsSatellites is not None else []
        self.gpsSatellites = [v if isinstance(v, str) else str(v) for v in self.gpsSatellites]

        if not isinstance(self.gpsSpeed, list):
            self.gpsSpeed = [self.gpsSpeed] if self.gpsSpeed is not None else []
        self.gpsSpeed = [v if isinstance(v, str) else str(v) for v in self.gpsSpeed]

        if not isinstance(self.gpsSpeedRef, list):
            self.gpsSpeedRef = [self.gpsSpeedRef] if self.gpsSpeedRef is not None else []
        self.gpsSpeedRef = [v if isinstance(v, str) else str(v) for v in self.gpsSpeedRef]

        if not isinstance(self.gpsStatus, list):
            self.gpsStatus = [self.gpsStatus] if self.gpsStatus is not None else []
        self.gpsStatus = [v if isinstance(v, str) else str(v) for v in self.gpsStatus]

        if not isinstance(self.gpsTimeStamp, list):
            self.gpsTimeStamp = [self.gpsTimeStamp] if self.gpsTimeStamp is not None else []
        self.gpsTimeStamp = [v if isinstance(v, str) else str(v) for v in self.gpsTimeStamp]

        if not isinstance(self.gpsTrack, list):
            self.gpsTrack = [self.gpsTrack] if self.gpsTrack is not None else []
        self.gpsTrack = [v if isinstance(v, str) else str(v) for v in self.gpsTrack]

        if not isinstance(self.gpsTrackRef, list):
            self.gpsTrackRef = [self.gpsTrackRef] if self.gpsTrackRef is not None else []
        self.gpsTrackRef = [v if isinstance(v, str) else str(v) for v in self.gpsTrackRef]

        if not isinstance(self.gpsVersionID, list):
            self.gpsVersionID = [self.gpsVersionID] if self.gpsVersionID is not None else []
        self.gpsVersionID = [v if isinstance(v, str) else str(v) for v in self.gpsVersionID]

        if not isinstance(self.height, list):
            self.height = [self.height] if self.height is not None else []
        self.height = [v if isinstance(v, int) else int(v) for v in self.height]

        if not isinstance(self.ifdPointer, list):
            self.ifdPointer = [self.ifdPointer] if self.ifdPointer is not None else []
        self.ifdPointer = [v if isinstance(v, PhotoId) else PhotoId(v) for v in self.ifdPointer]

        if not isinstance(self.imageConfig, list):
            self.imageConfig = [self.imageConfig] if self.imageConfig is not None else []
        self.imageConfig = [v if isinstance(v, str) else str(v) for v in self.imageConfig]

        if not isinstance(self.imageDataCharacter, list):
            self.imageDataCharacter = [self.imageDataCharacter] if self.imageDataCharacter is not None else []
        self.imageDataCharacter = [v if isinstance(v, str) else str(v) for v in self.imageDataCharacter]

        if not isinstance(self.imageDataStruct, list):
            self.imageDataStruct = [self.imageDataStruct] if self.imageDataStruct is not None else []
        self.imageDataStruct = [v if isinstance(v, str) else str(v) for v in self.imageDataStruct]

        if not isinstance(self.imageDescription, list):
            self.imageDescription = [self.imageDescription] if self.imageDescription is not None else []
        self.imageDescription = [v if isinstance(v, str) else str(v) for v in self.imageDescription]

        if not isinstance(self.imageLength, list):
            self.imageLength = [self.imageLength] if self.imageLength is not None else []
        self.imageLength = [v if isinstance(v, int) else int(v) for v in self.imageLength]

        if not isinstance(self.imageUniqueID, list):
            self.imageUniqueID = [self.imageUniqueID] if self.imageUniqueID is not None else []
        self.imageUniqueID = [v if isinstance(v, str) else str(v) for v in self.imageUniqueID]

        if not isinstance(self.imageWidth, list):
            self.imageWidth = [self.imageWidth] if self.imageWidth is not None else []
        self.imageWidth = [v if isinstance(v, int) else int(v) for v in self.imageWidth]

        if not isinstance(self.interopInfo, list):
            self.interopInfo = [self.interopInfo] if self.interopInfo is not None else []
        self.interopInfo = [v if isinstance(v, str) else str(v) for v in self.interopInfo]

        if not isinstance(self.interoperabilityIFDPointer, list):
            self.interoperabilityIFDPointer = [self.interoperabilityIFDPointer] if self.interoperabilityIFDPointer is not None else []
        self.interoperabilityIFDPointer = [v if isinstance(v, PhotoId) else PhotoId(v) for v in self.interoperabilityIFDPointer]

        if not isinstance(self.interoperabilityIndex, list):
            self.interoperabilityIndex = [self.interoperabilityIndex] if self.interoperabilityIndex is not None else []
        self.interoperabilityIndex = [v if isinstance(v, str) else str(v) for v in self.interoperabilityIndex]

        if not isinstance(self.interoperabilityVersion, list):
            self.interoperabilityVersion = [self.interoperabilityVersion] if self.interoperabilityVersion is not None else []
        self.interoperabilityVersion = [v if isinstance(v, str) else str(v) for v in self.interoperabilityVersion]

        if not isinstance(self.isoSpeedRatings, list):
            self.isoSpeedRatings = [self.isoSpeedRatings] if self.isoSpeedRatings is not None else []
        self.isoSpeedRatings = [v if isinstance(v, int) else int(v) for v in self.isoSpeedRatings]

        if not isinstance(self.jpegInterchangeFormat, list):
            self.jpegInterchangeFormat = [self.jpegInterchangeFormat] if self.jpegInterchangeFormat is not None else []
        self.jpegInterchangeFormat = [v if isinstance(v, int) else int(v) for v in self.jpegInterchangeFormat]

        if not isinstance(self.jpegInterchangeFormatLength, list):
            self.jpegInterchangeFormatLength = [self.jpegInterchangeFormatLength] if self.jpegInterchangeFormatLength is not None else []
        self.jpegInterchangeFormatLength = [v if isinstance(v, int) else int(v) for v in self.jpegInterchangeFormatLength]

        if not isinstance(self.length, list):
            self.length = [self.length] if self.length is not None else []
        self.length = [v if isinstance(v, str) else str(v) for v in self.length]

        if not isinstance(self.lightSource, list):
            self.lightSource = [self.lightSource] if self.lightSource is not None else []
        self.lightSource = [v if isinstance(v, str) else str(v) for v in self.lightSource]

        if not isinstance(self.make, list):
            self.make = [self.make] if self.make is not None else []
        self.make = [v if isinstance(v, str) else str(v) for v in self.make]

        if not isinstance(self.makerNote, list):
            self.makerNote = [self.makerNote] if self.makerNote is not None else []
        self.makerNote = [v if isinstance(v, str) else str(v) for v in self.makerNote]

        if not isinstance(self.maxApertureValue, list):
            self.maxApertureValue = [self.maxApertureValue] if self.maxApertureValue is not None else []
        self.maxApertureValue = [v if isinstance(v, float) else float(v) for v in self.maxApertureValue]

        if not isinstance(self.meter, list):
            self.meter = [self.meter] if self.meter is not None else []
        self.meter = [v if isinstance(v, str) else str(v) for v in self.meter]

        if not isinstance(self.meteringMode, list):
            self.meteringMode = [self.meteringMode] if self.meteringMode is not None else []
        self.meteringMode = [v if isinstance(v, str) else str(v) for v in self.meteringMode]

        if not isinstance(self.mm, list):
            self.mm = [self.mm] if self.mm is not None else []
        self.mm = [v if isinstance(v, str) else str(v) for v in self.mm]

        if not isinstance(self.model, list):
            self.model = [self.model] if self.model is not None else []
        self.model = [v if isinstance(v, str) else str(v) for v in self.model]

        if not isinstance(self.oecf, list):
            self.oecf = [self.oecf] if self.oecf is not None else []
        self.oecf = [v if isinstance(v, str) else str(v) for v in self.oecf]

        if not isinstance(self.orientation, list):
            self.orientation = [self.orientation] if self.orientation is not None else []
        self.orientation = [v if isinstance(v, int) else int(v) for v in self.orientation]

        if not isinstance(self.photometricInterpretation, list):
            self.photometricInterpretation = [self.photometricInterpretation] if self.photometricInterpretation is not None else []
        self.photometricInterpretation = [v if isinstance(v, str) else str(v) for v in self.photometricInterpretation]

        if not isinstance(self.pictTaking, list):
            self.pictTaking = [self.pictTaking] if self.pictTaking is not None else []
        self.pictTaking = [v if isinstance(v, str) else str(v) for v in self.pictTaking]

        if not isinstance(self.pimBrightness, list):
            self.pimBrightness = [self.pimBrightness] if self.pimBrightness is not None else []
        self.pimBrightness = [v if isinstance(v, str) else str(v) for v in self.pimBrightness]

        if not isinstance(self.pimColorBalance, list):
            self.pimColorBalance = [self.pimColorBalance] if self.pimColorBalance is not None else []
        self.pimColorBalance = [v if isinstance(v, str) else str(v) for v in self.pimColorBalance]

        if not isinstance(self.pimContrast, list):
            self.pimContrast = [self.pimContrast] if self.pimContrast is not None else []
        self.pimContrast = [v if isinstance(v, str) else str(v) for v in self.pimContrast]

        if not isinstance(self.pimInfo, list):
            self.pimInfo = [self.pimInfo] if self.pimInfo is not None else []
        self.pimInfo = [v if isinstance(v, str) else str(v) for v in self.pimInfo]

        if not isinstance(self.pimSaturation, list):
            self.pimSaturation = [self.pimSaturation] if self.pimSaturation is not None else []
        self.pimSaturation = [v if isinstance(v, str) else str(v) for v in self.pimSaturation]

        if not isinstance(self.pimSharpness, list):
            self.pimSharpness = [self.pimSharpness] if self.pimSharpness is not None else []
        self.pimSharpness = [v if isinstance(v, str) else str(v) for v in self.pimSharpness]

        if not isinstance(self.pixelXDimension, list):
            self.pixelXDimension = [self.pixelXDimension] if self.pixelXDimension is not None else []
        self.pixelXDimension = [v if isinstance(v, str) else str(v) for v in self.pixelXDimension]

        if not isinstance(self.pixelYDimension, list):
            self.pixelYDimension = [self.pixelYDimension] if self.pixelYDimension is not None else []
        self.pixelYDimension = [v if isinstance(v, int) else int(v) for v in self.pixelYDimension]

        if not isinstance(self.planarConfiguration, list):
            self.planarConfiguration = [self.planarConfiguration] if self.planarConfiguration is not None else []
        self.planarConfiguration = [v if isinstance(v, str) else str(v) for v in self.planarConfiguration]

        if not isinstance(self.primaryChromaticities, list):
            self.primaryChromaticities = [self.primaryChromaticities] if self.primaryChromaticities is not None else []
        self.primaryChromaticities = [v if isinstance(v, str) else str(v) for v in self.primaryChromaticities]

        if not isinstance(self.printImageMatchingIFDPointer, list):
            self.printImageMatchingIFDPointer = [self.printImageMatchingIFDPointer] if self.printImageMatchingIFDPointer is not None else []
        self.printImageMatchingIFDPointer = [v if isinstance(v, PhotoId) else PhotoId(v) for v in self.printImageMatchingIFDPointer]

        if not isinstance(self.recOffset, list):
            self.recOffset = [self.recOffset] if self.recOffset is not None else []
        self.recOffset = [v if isinstance(v, int) else int(v) for v in self.recOffset]

        if not isinstance(self.referenceBlackWhite, list):
            self.referenceBlackWhite = [self.referenceBlackWhite] if self.referenceBlackWhite is not None else []
        self.referenceBlackWhite = [v if isinstance(v, str) else str(v) for v in self.referenceBlackWhite]

        if not isinstance(self.relatedFile, list):
            self.relatedFile = [self.relatedFile] if self.relatedFile is not None else []
        self.relatedFile = [v if isinstance(v, str) else str(v) for v in self.relatedFile]

        if not isinstance(self.relatedImageFileFormat, list):
            self.relatedImageFileFormat = [self.relatedImageFileFormat] if self.relatedImageFileFormat is not None else []
        self.relatedImageFileFormat = [v if isinstance(v, str) else str(v) for v in self.relatedImageFileFormat]

        if not isinstance(self.relatedImageLength, list):
            self.relatedImageLength = [self.relatedImageLength] if self.relatedImageLength is not None else []
        self.relatedImageLength = [v if isinstance(v, int) else int(v) for v in self.relatedImageLength]

        if not isinstance(self.relatedImageWidth, list):
            self.relatedImageWidth = [self.relatedImageWidth] if self.relatedImageWidth is not None else []
        self.relatedImageWidth = [v if isinstance(v, str) else str(v) for v in self.relatedImageWidth]

        if not isinstance(self.relatedSoundFile, list):
            self.relatedSoundFile = [self.relatedSoundFile] if self.relatedSoundFile is not None else []
        self.relatedSoundFile = [v if isinstance(v, str) else str(v) for v in self.relatedSoundFile]

        if not isinstance(self.resolution, list):
            self.resolution = [self.resolution] if self.resolution is not None else []
        self.resolution = [v if isinstance(v, float) else float(v) for v in self.resolution]

        if not isinstance(self.resolutionUnit, list):
            self.resolutionUnit = [self.resolutionUnit] if self.resolutionUnit is not None else []
        self.resolutionUnit = [v if isinstance(v, str) else str(v) for v in self.resolutionUnit]

        if not isinstance(self.rowsPerStrip, list):
            self.rowsPerStrip = [self.rowsPerStrip] if self.rowsPerStrip is not None else []
        self.rowsPerStrip = [v if isinstance(v, int) else int(v) for v in self.rowsPerStrip]

        if not isinstance(self.samplesPerPixel, list):
            self.samplesPerPixel = [self.samplesPerPixel] if self.samplesPerPixel is not None else []
        self.samplesPerPixel = [v if isinstance(v, int) else int(v) for v in self.samplesPerPixel]

        if not isinstance(self.saturation, list):
            self.saturation = [self.saturation] if self.saturation is not None else []
        self.saturation = [v if isinstance(v, str) else str(v) for v in self.saturation]

        if not isinstance(self.sceneCaptureType, list):
            self.sceneCaptureType = [self.sceneCaptureType] if self.sceneCaptureType is not None else []
        self.sceneCaptureType = [v if isinstance(v, str) else str(v) for v in self.sceneCaptureType]

        if not isinstance(self.sceneType, list):
            self.sceneType = [self.sceneType] if self.sceneType is not None else []
        self.sceneType = [v if isinstance(v, str) else str(v) for v in self.sceneType]

        if not isinstance(self.seconds, list):
            self.seconds = [self.seconds] if self.seconds is not None else []
        self.seconds = [v if isinstance(v, str) else str(v) for v in self.seconds]

        if not isinstance(self.sensingMethod, list):
            self.sensingMethod = [self.sensingMethod] if self.sensingMethod is not None else []
        self.sensingMethod = [v if isinstance(v, str) else str(v) for v in self.sensingMethod]

        if not isinstance(self.sharpness, list):
            self.sharpness = [self.sharpness] if self.sharpness is not None else []
        self.sharpness = [v if isinstance(v, str) else str(v) for v in self.sharpness]

        if not isinstance(self.shutterSpeedValue, list):
            self.shutterSpeedValue = [self.shutterSpeedValue] if self.shutterSpeedValue is not None else []
        self.shutterSpeedValue = [v if isinstance(v, float) else float(v) for v in self.shutterSpeedValue]

        if not isinstance(self.software, list):
            self.software = [self.software] if self.software is not None else []
        self.software = [v if isinstance(v, str) else str(v) for v in self.software]

        if not isinstance(self.spatialFrequencyResponse, list):
            self.spatialFrequencyResponse = [self.spatialFrequencyResponse] if self.spatialFrequencyResponse is not None else []
        self.spatialFrequencyResponse = [v if isinstance(v, str) else str(v) for v in self.spatialFrequencyResponse]

        if not isinstance(self.spectralSensitivity, list):
            self.spectralSensitivity = [self.spectralSensitivity] if self.spectralSensitivity is not None else []
        self.spectralSensitivity = [v if isinstance(v, str) else str(v) for v in self.spectralSensitivity]

        if not isinstance(self.stripByteCounts, list):
            self.stripByteCounts = [self.stripByteCounts] if self.stripByteCounts is not None else []
        self.stripByteCounts = [v if isinstance(v, str) else str(v) for v in self.stripByteCounts]

        if not isinstance(self.stripOffsets, list):
            self.stripOffsets = [self.stripOffsets] if self.stripOffsets is not None else []
        self.stripOffsets = [v if isinstance(v, str) else str(v) for v in self.stripOffsets]

        if not isinstance(self.subSecTime, list):
            self.subSecTime = [self.subSecTime] if self.subSecTime is not None else []
        self.subSecTime = [v if isinstance(v, str) else str(v) for v in self.subSecTime]

        if not isinstance(self.subSecTimeDigitized, list):
            self.subSecTimeDigitized = [self.subSecTimeDigitized] if self.subSecTimeDigitized is not None else []
        self.subSecTimeDigitized = [v if isinstance(v, str) else str(v) for v in self.subSecTimeDigitized]

        if not isinstance(self.subSecTimeOriginal, list):
            self.subSecTimeOriginal = [self.subSecTimeOriginal] if self.subSecTimeOriginal is not None else []
        self.subSecTimeOriginal = [v if isinstance(v, str) else str(v) for v in self.subSecTimeOriginal]

        if not isinstance(self.subjectArea, list):
            self.subjectArea = [self.subjectArea] if self.subjectArea is not None else []
        self.subjectArea = [v if isinstance(v, str) else str(v) for v in self.subjectArea]

        if not isinstance(self.subjectDistance, list):
            self.subjectDistance = [self.subjectDistance] if self.subjectDistance is not None else []
        self.subjectDistance = [v if isinstance(v, float) else float(v) for v in self.subjectDistance]

        if not isinstance(self.subjectDistanceRange, list):
            self.subjectDistanceRange = [self.subjectDistanceRange] if self.subjectDistanceRange is not None else []
        self.subjectDistanceRange = [v if isinstance(v, str) else str(v) for v in self.subjectDistanceRange]

        if not isinstance(self.subjectLocation, list):
            self.subjectLocation = [self.subjectLocation] if self.subjectLocation is not None else []
        self.subjectLocation = [v if isinstance(v, str) else str(v) for v in self.subjectLocation]

        if not isinstance(self.subseconds, list):
            self.subseconds = [self.subseconds] if self.subseconds is not None else []
        self.subseconds = [v if isinstance(v, str) else str(v) for v in self.subseconds]

        if not isinstance(self.tagNumber, list):
            self.tagNumber = [self.tagNumber] if self.tagNumber is not None else []
        self.tagNumber = [v if isinstance(v, str) else str(v) for v in self.tagNumber]

        if not isinstance(self.tagid, list):
            self.tagid = [self.tagid] if self.tagid is not None else []
        self.tagid = [v if isinstance(v, str) else str(v) for v in self.tagid]

        if not isinstance(self.transferFunction, list):
            self.transferFunction = [self.transferFunction] if self.transferFunction is not None else []
        self.transferFunction = [v if isinstance(v, str) else str(v) for v in self.transferFunction]

        if not isinstance(self.unknown, list):
            self.unknown = [self.unknown] if self.unknown is not None else []
        self.unknown = [v if isinstance(v, str) else str(v) for v in self.unknown]

        if not isinstance(self.userComment, list):
            self.userComment = [self.userComment] if self.userComment is not None else []
        self.userComment = [v if isinstance(v, str) else str(v) for v in self.userComment]

        if not isinstance(self.userInfo, list):
            self.userInfo = [self.userInfo] if self.userInfo is not None else []
        self.userInfo = [v if isinstance(v, str) else str(v) for v in self.userInfo]

        if not isinstance(self.versionInfo, list):
            self.versionInfo = [self.versionInfo] if self.versionInfo is not None else []
        self.versionInfo = [v if isinstance(v, str) else str(v) for v in self.versionInfo]

        if not isinstance(self.whiteBalance, list):
            self.whiteBalance = [self.whiteBalance] if self.whiteBalance is not None else []
        self.whiteBalance = [v if isinstance(v, str) else str(v) for v in self.whiteBalance]

        if not isinstance(self.whitePoint, list):
            self.whitePoint = [self.whitePoint] if self.whitePoint is not None else []
        self.whitePoint = [v if isinstance(v, str) else str(v) for v in self.whitePoint]

        if not isinstance(self.width, list):
            self.width = [self.width] if self.width is not None else []
        self.width = [v if isinstance(v, int) else int(v) for v in self.width]

        if not isinstance(self.xResolution, list):
            self.xResolution = [self.xResolution] if self.xResolution is not None else []
        self.xResolution = [v if isinstance(v, float) else float(v) for v in self.xResolution]

        if not isinstance(self.yCbCrCoefficients, list):
            self.yCbCrCoefficients = [self.yCbCrCoefficients] if self.yCbCrCoefficients is not None else []
        self.yCbCrCoefficients = [v if isinstance(v, str) else str(v) for v in self.yCbCrCoefficients]

        if not isinstance(self.yCbCrPositioning, list):
            self.yCbCrPositioning = [self.yCbCrPositioning] if self.yCbCrPositioning is not None else []
        self.yCbCrPositioning = [v if isinstance(v, str) else str(v) for v in self.yCbCrPositioning]

        if not isinstance(self.yCbCrSubSampling, list):
            self.yCbCrSubSampling = [self.yCbCrSubSampling] if self.yCbCrSubSampling is not None else []
        self.yCbCrSubSampling = [v if isinstance(v, str) else str(v) for v in self.yCbCrSubSampling]

        if not isinstance(self.yResolution, list):
            self.yResolution = [self.yResolution] if self.yResolution is not None else []
        self.yResolution = [v if isinstance(v, float) else float(v) for v in self.yResolution]

        super().__post_init__(**kwargs)


# Enumerations


# Slots
class slots:
    pass

slots.apertureValue = Slot(uri=NEXIF.apertureValue, name="apertureValue", curie=NEXIF.curie('apertureValue'),
                   model_uri=NEXIF.apertureValue, domain=Photo, range=Optional[Union[float, list[float]]])

slots.artist = Slot(uri=NEXIF.artist, name="artist", curie=NEXIF.curie('artist'),
                   model_uri=NEXIF.artist, domain=Photo, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.bitsPerSample = Slot(uri=NEXIF.bitsPerSample, name="bitsPerSample", curie=NEXIF.curie('bitsPerSample'),
                   model_uri=NEXIF.bitsPerSample, domain=Photo, range=Optional[Union[str, list[str]]])

slots.brightnessValue = Slot(uri=NEXIF.brightnessValue, name="brightnessValue", curie=NEXIF.curie('brightnessValue'),
                   model_uri=NEXIF.brightnessValue, domain=Photo, range=Optional[Union[float, list[float]]])

slots.cfaPattern = Slot(uri=NEXIF.cfaPattern, name="cfaPattern", curie=NEXIF.curie('cfaPattern'),
                   model_uri=NEXIF.cfaPattern, domain=Photo, range=Optional[Union[str, list[str]]])

slots.colorSpace = Slot(uri=NEXIF.colorSpace, name="colorSpace", curie=NEXIF.curie('colorSpace'),
                   model_uri=NEXIF.colorSpace, domain=Photo, range=Optional[Union[str, list[str]]])

slots.componentsConfiguration = Slot(uri=NEXIF.componentsConfiguration, name="componentsConfiguration", curie=NEXIF.curie('componentsConfiguration'),
                   model_uri=NEXIF.componentsConfiguration, domain=Photo, range=Optional[Union[str, list[str]]])

slots.compressedBitsPerPixel = Slot(uri=NEXIF.compressedBitsPerPixel, name="compressedBitsPerPixel", curie=NEXIF.curie('compressedBitsPerPixel'),
                   model_uri=NEXIF.compressedBitsPerPixel, domain=Photo, range=Optional[Union[str, list[str]]])

slots.compression = Slot(uri=NEXIF.compression, name="compression", curie=NEXIF.curie('compression'),
                   model_uri=NEXIF.compression, domain=Photo, range=Optional[Union[str, list[str]]])

slots.contrast = Slot(uri=NEXIF.contrast, name="contrast", curie=NEXIF.curie('contrast'),
                   model_uri=NEXIF.contrast, domain=Photo, range=Optional[Union[str, list[str]]])

slots.copyright = Slot(uri=NEXIF.copyright, name="copyright", curie=NEXIF.curie('copyright'),
                   model_uri=NEXIF.copyright, domain=Photo, range=Optional[Union[str, list[str]]])

slots.customRendered = Slot(uri=NEXIF.customRendered, name="customRendered", curie=NEXIF.curie('customRendered'),
                   model_uri=NEXIF.customRendered, domain=Photo, range=Optional[Union[str, list[str]]])

slots.datatype = Slot(uri=NEXIF.datatype, name="datatype", curie=NEXIF.curie('datatype'),
                   model_uri=NEXIF.datatype, domain=Photo, range=Optional[Union[str, list[str]]])

slots.date = Slot(uri=NEXIF.date, name="date", curie=NEXIF.curie('date'),
                   model_uri=NEXIF.date, domain=Photo, range=Optional[Union[Union[str, XSDDateTime], list[Union[str, XSDDateTime]]]])

slots.dateAndOrTime = Slot(uri=NEXIF.dateAndOrTime, name="dateAndOrTime", curie=NEXIF.curie('dateAndOrTime'),
                   model_uri=NEXIF.dateAndOrTime, domain=Photo, range=Optional[Union[str, list[str]]])

slots.dateTime = Slot(uri=NEXIF.dateTime, name="dateTime", curie=NEXIF.curie('dateTime'),
                   model_uri=NEXIF.dateTime, domain=Photo, range=Optional[Union[Union[str, XSDDateTime], list[Union[str, XSDDateTime]]]])

slots.dateTimeDigitized = Slot(uri=NEXIF.dateTimeDigitized, name="dateTimeDigitized", curie=NEXIF.curie('dateTimeDigitized'),
                   model_uri=NEXIF.dateTimeDigitized, domain=Photo, range=Optional[Union[Union[str, XSDDateTime], list[Union[str, XSDDateTime]]]])

slots.dateTimeOriginal = Slot(uri=NEXIF.dateTimeOriginal, name="dateTimeOriginal", curie=NEXIF.curie('dateTimeOriginal'),
                   model_uri=NEXIF.dateTimeOriginal, domain=Photo, range=Optional[Union[Union[str, XSDDateTime], list[Union[str, XSDDateTime]]]])

slots.deviceSettingDescription = Slot(uri=NEXIF.deviceSettingDescription, name="deviceSettingDescription", curie=NEXIF.curie('deviceSettingDescription'),
                   model_uri=NEXIF.deviceSettingDescription, domain=Photo, range=Optional[Union[str, list[str]]])

slots.digitalZoomRatio = Slot(uri=NEXIF.digitalZoomRatio, name="digitalZoomRatio", curie=NEXIF.curie('digitalZoomRatio'),
                   model_uri=NEXIF.digitalZoomRatio, domain=Photo, range=Optional[Union[float, list[float]]])

slots.exifAttribute = Slot(uri=NEXIF.exifAttribute, name="exifAttribute", curie=NEXIF.curie('exifAttribute'),
                   model_uri=NEXIF.exifAttribute, domain=Photo, range=Optional[Union[str, list[str]]])

slots.exifIFDPointer = Slot(uri=NEXIF.exifIFDPointer, name="exifIFDPointer", curie=NEXIF.curie('exifIFDPointer'),
                   model_uri=NEXIF.exifIFDPointer, domain=Photo, range=Optional[Union[Union[str, PhotoId], list[Union[str, PhotoId]]]])

slots.exifVersion = Slot(uri=NEXIF.exifVersion, name="exifVersion", curie=NEXIF.curie('exifVersion'),
                   model_uri=NEXIF.exifVersion, domain=Photo, range=Optional[Union[str, list[str]]])

slots.exifdata = Slot(uri=NEXIF.exifdata, name="exifdata", curie=NEXIF.curie('exifdata'),
                   model_uri=NEXIF.exifdata, domain=Photo, range=Optional[Union[str, list[str]]])

slots.exposureBiasValue = Slot(uri=NEXIF.exposureBiasValue, name="exposureBiasValue", curie=NEXIF.curie('exposureBiasValue'),
                   model_uri=NEXIF.exposureBiasValue, domain=Photo, range=Optional[Union[float, list[float]]])

slots.exposureIndex = Slot(uri=NEXIF.exposureIndex, name="exposureIndex", curie=NEXIF.curie('exposureIndex'),
                   model_uri=NEXIF.exposureIndex, domain=Photo, range=Optional[Union[float, list[float]]])

slots.exposureMode = Slot(uri=NEXIF.exposureMode, name="exposureMode", curie=NEXIF.curie('exposureMode'),
                   model_uri=NEXIF.exposureMode, domain=Photo, range=Optional[Union[str, list[str]]])

slots.exposureProgram = Slot(uri=NEXIF.exposureProgram, name="exposureProgram", curie=NEXIF.curie('exposureProgram'),
                   model_uri=NEXIF.exposureProgram, domain=Photo, range=Optional[Union[str, list[str]]])

slots.exposureTime = Slot(uri=NEXIF.exposureTime, name="exposureTime", curie=NEXIF.curie('exposureTime'),
                   model_uri=NEXIF.exposureTime, domain=Photo, range=Optional[Union[float, list[float]]])

slots.fNumber = Slot(uri=NEXIF.fNumber, name="fNumber", curie=NEXIF.curie('fNumber'),
                   model_uri=NEXIF.fNumber, domain=Photo, range=Optional[Union[float, list[float]]])

slots.fileSource = Slot(uri=NEXIF.fileSource, name="fileSource", curie=NEXIF.curie('fileSource'),
                   model_uri=NEXIF.fileSource, domain=Photo, range=Optional[Union[str, list[str]]])

slots.flash = Slot(uri=NEXIF.flash, name="flash", curie=NEXIF.curie('flash'),
                   model_uri=NEXIF.flash, domain=Photo, range=Optional[Union[str, list[str]]])

slots.flashEnergy = Slot(uri=NEXIF.flashEnergy, name="flashEnergy", curie=NEXIF.curie('flashEnergy'),
                   model_uri=NEXIF.flashEnergy, domain=Photo, range=Optional[Union[float, list[float]]])

slots.flashpixVersion = Slot(uri=NEXIF.flashpixVersion, name="flashpixVersion", curie=NEXIF.curie('flashpixVersion'),
                   model_uri=NEXIF.flashpixVersion, domain=Photo, range=Optional[Union[str, list[str]]])

slots.focalLength = Slot(uri=NEXIF.focalLength, name="focalLength", curie=NEXIF.curie('focalLength'),
                   model_uri=NEXIF.focalLength, domain=Photo, range=Optional[Union[float, list[float]]])

slots.focalLengthIn35mmFilm = Slot(uri=NEXIF.focalLengthIn35mmFilm, name="focalLengthIn35mmFilm", curie=NEXIF.curie('focalLengthIn35mmFilm'),
                   model_uri=NEXIF.focalLengthIn35mmFilm, domain=Photo, range=Optional[Union[int, list[int]]])

slots.focalPlaneResolutionUnit = Slot(uri=NEXIF.focalPlaneResolutionUnit, name="focalPlaneResolutionUnit", curie=NEXIF.curie('focalPlaneResolutionUnit'),
                   model_uri=NEXIF.focalPlaneResolutionUnit, domain=Photo, range=Optional[Union[str, list[str]]])

slots.focalPlaneXResolution = Slot(uri=NEXIF.focalPlaneXResolution, name="focalPlaneXResolution", curie=NEXIF.curie('focalPlaneXResolution'),
                   model_uri=NEXIF.focalPlaneXResolution, domain=Photo, range=Optional[Union[float, list[float]]])

slots.focalPlaneYResolution = Slot(uri=NEXIF.focalPlaneYResolution, name="focalPlaneYResolution", curie=NEXIF.curie('focalPlaneYResolution'),
                   model_uri=NEXIF.focalPlaneYResolution, domain=Photo, range=Optional[Union[float, list[float]]])

slots.gainControl = Slot(uri=NEXIF.gainControl, name="gainControl", curie=NEXIF.curie('gainControl'),
                   model_uri=NEXIF.gainControl, domain=Photo, range=Optional[Union[str, list[str]]])

slots.geo = Slot(uri=NEXIF.geo, name="geo", curie=NEXIF.curie('geo'),
                   model_uri=NEXIF.geo, domain=Photo, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.gps = Slot(uri=NEXIF.gps, name="gps", curie=NEXIF.curie('gps'),
                   model_uri=NEXIF.gps, domain=Photo, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.gpsAltitudeRef = Slot(uri=NEXIF.gpsAltitudeRef, name="gpsAltitudeRef", curie=NEXIF.curie('gpsAltitudeRef'),
                   model_uri=NEXIF.gpsAltitudeRef, domain=Photo, range=Optional[Union[str, list[str]]])

slots.gpsAreaInformation = Slot(uri=NEXIF.gpsAreaInformation, name="gpsAreaInformation", curie=NEXIF.curie('gpsAreaInformation'),
                   model_uri=NEXIF.gpsAreaInformation, domain=Photo, range=Optional[Union[str, list[str]]])

slots.gpsDOP = Slot(uri=NEXIF.gpsDOP, name="gpsDOP", curie=NEXIF.curie('gpsDOP'),
                   model_uri=NEXIF.gpsDOP, domain=Photo, range=Optional[Union[str, list[str]]])

slots.gpsDateStamp = Slot(uri=NEXIF.gpsDateStamp, name="gpsDateStamp", curie=NEXIF.curie('gpsDateStamp'),
                   model_uri=NEXIF.gpsDateStamp, domain=Photo, range=Optional[Union[Union[str, XSDDateTime], list[Union[str, XSDDateTime]]]])

slots.gpsDest = Slot(uri=NEXIF.gpsDest, name="gpsDest", curie=NEXIF.curie('gpsDest'),
                   model_uri=NEXIF.gpsDest, domain=Photo, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.gpsDestBearing = Slot(uri=NEXIF.gpsDestBearing, name="gpsDestBearing", curie=NEXIF.curie('gpsDestBearing'),
                   model_uri=NEXIF.gpsDestBearing, domain=Photo, range=Optional[Union[str, list[str]]])

slots.gpsDestBearingRef = Slot(uri=NEXIF.gpsDestBearingRef, name="gpsDestBearingRef", curie=NEXIF.curie('gpsDestBearingRef'),
                   model_uri=NEXIF.gpsDestBearingRef, domain=Photo, range=Optional[Union[str, list[str]]])

slots.gpsDestDistance = Slot(uri=NEXIF.gpsDestDistance, name="gpsDestDistance", curie=NEXIF.curie('gpsDestDistance'),
                   model_uri=NEXIF.gpsDestDistance, domain=Photo, range=Optional[Union[str, list[str]]])

slots.gpsDestDistanceRef = Slot(uri=NEXIF.gpsDestDistanceRef, name="gpsDestDistanceRef", curie=NEXIF.curie('gpsDestDistanceRef'),
                   model_uri=NEXIF.gpsDestDistanceRef, domain=Photo, range=Optional[Union[str, list[str]]])

slots.gpsDestLatitudeRef = Slot(uri=NEXIF.gpsDestLatitudeRef, name="gpsDestLatitudeRef", curie=NEXIF.curie('gpsDestLatitudeRef'),
                   model_uri=NEXIF.gpsDestLatitudeRef, domain=Photo, range=Optional[Union[str, list[str]]])

slots.gpsDestLongitudeRef = Slot(uri=NEXIF.gpsDestLongitudeRef, name="gpsDestLongitudeRef", curie=NEXIF.curie('gpsDestLongitudeRef'),
                   model_uri=NEXIF.gpsDestLongitudeRef, domain=Photo, range=Optional[Union[str, list[str]]])

slots.gpsDifferential = Slot(uri=NEXIF.gpsDifferential, name="gpsDifferential", curie=NEXIF.curie('gpsDifferential'),
                   model_uri=NEXIF.gpsDifferential, domain=Photo, range=Optional[Union[str, list[str]]])

slots.gpsImgDirection = Slot(uri=NEXIF.gpsImgDirection, name="gpsImgDirection", curie=NEXIF.curie('gpsImgDirection'),
                   model_uri=NEXIF.gpsImgDirection, domain=Photo, range=Optional[Union[str, list[str]]])

slots.gpsImgDirectionRef = Slot(uri=NEXIF.gpsImgDirectionRef, name="gpsImgDirectionRef", curie=NEXIF.curie('gpsImgDirectionRef'),
                   model_uri=NEXIF.gpsImgDirectionRef, domain=Photo, range=Optional[Union[str, list[str]]])

slots.gpsInfo = Slot(uri=NEXIF.gpsInfo, name="gpsInfo", curie=NEXIF.curie('gpsInfo'),
                   model_uri=NEXIF.gpsInfo, domain=Photo, range=Optional[Union[str, list[str]]])

slots.gpsInfoIFDPointer = Slot(uri=NEXIF.gpsInfoIFDPointer, name="gpsInfoIFDPointer", curie=NEXIF.curie('gpsInfoIFDPointer'),
                   model_uri=NEXIF.gpsInfoIFDPointer, domain=Photo, range=Optional[Union[Union[str, PhotoId], list[Union[str, PhotoId]]]])

slots.gpsLatitudeRef = Slot(uri=NEXIF.gpsLatitudeRef, name="gpsLatitudeRef", curie=NEXIF.curie('gpsLatitudeRef'),
                   model_uri=NEXIF.gpsLatitudeRef, domain=Photo, range=Optional[Union[str, list[str]]])

slots.gpsLongitudeRef = Slot(uri=NEXIF.gpsLongitudeRef, name="gpsLongitudeRef", curie=NEXIF.curie('gpsLongitudeRef'),
                   model_uri=NEXIF.gpsLongitudeRef, domain=Photo, range=Optional[Union[str, list[str]]])

slots.gpsMapDatum = Slot(uri=NEXIF.gpsMapDatum, name="gpsMapDatum", curie=NEXIF.curie('gpsMapDatum'),
                   model_uri=NEXIF.gpsMapDatum, domain=Photo, range=Optional[Union[str, list[str]]])

slots.gpsMeasureMode = Slot(uri=NEXIF.gpsMeasureMode, name="gpsMeasureMode", curie=NEXIF.curie('gpsMeasureMode'),
                   model_uri=NEXIF.gpsMeasureMode, domain=Photo, range=Optional[Union[str, list[str]]])

slots.gpsProcessingMethod = Slot(uri=NEXIF.gpsProcessingMethod, name="gpsProcessingMethod", curie=NEXIF.curie('gpsProcessingMethod'),
                   model_uri=NEXIF.gpsProcessingMethod, domain=Photo, range=Optional[Union[str, list[str]]])

slots.gpsSatellites = Slot(uri=NEXIF.gpsSatellites, name="gpsSatellites", curie=NEXIF.curie('gpsSatellites'),
                   model_uri=NEXIF.gpsSatellites, domain=Photo, range=Optional[Union[str, list[str]]])

slots.gpsSpeed = Slot(uri=NEXIF.gpsSpeed, name="gpsSpeed", curie=NEXIF.curie('gpsSpeed'),
                   model_uri=NEXIF.gpsSpeed, domain=Photo, range=Optional[Union[str, list[str]]])

slots.gpsSpeedRef = Slot(uri=NEXIF.gpsSpeedRef, name="gpsSpeedRef", curie=NEXIF.curie('gpsSpeedRef'),
                   model_uri=NEXIF.gpsSpeedRef, domain=Photo, range=Optional[Union[str, list[str]]])

slots.gpsStatus = Slot(uri=NEXIF.gpsStatus, name="gpsStatus", curie=NEXIF.curie('gpsStatus'),
                   model_uri=NEXIF.gpsStatus, domain=Photo, range=Optional[Union[str, list[str]]])

slots.gpsTimeStamp = Slot(uri=NEXIF.gpsTimeStamp, name="gpsTimeStamp", curie=NEXIF.curie('gpsTimeStamp'),
                   model_uri=NEXIF.gpsTimeStamp, domain=Photo, range=Optional[Union[str, list[str]]])

slots.gpsTrack = Slot(uri=NEXIF.gpsTrack, name="gpsTrack", curie=NEXIF.curie('gpsTrack'),
                   model_uri=NEXIF.gpsTrack, domain=Photo, range=Optional[Union[str, list[str]]])

slots.gpsTrackRef = Slot(uri=NEXIF.gpsTrackRef, name="gpsTrackRef", curie=NEXIF.curie('gpsTrackRef'),
                   model_uri=NEXIF.gpsTrackRef, domain=Photo, range=Optional[Union[str, list[str]]])

slots.gpsVersionID = Slot(uri=NEXIF.gpsVersionID, name="gpsVersionID", curie=NEXIF.curie('gpsVersionID'),
                   model_uri=NEXIF.gpsVersionID, domain=Photo, range=Optional[Union[str, list[str]]])

slots.height = Slot(uri=NEXIF.height, name="height", curie=NEXIF.curie('height'),
                   model_uri=NEXIF.height, domain=Photo, range=Optional[Union[int, list[int]]])

slots.ifdPointer = Slot(uri=NEXIF.ifdPointer, name="ifdPointer", curie=NEXIF.curie('ifdPointer'),
                   model_uri=NEXIF.ifdPointer, domain=Photo, range=Optional[Union[Union[str, PhotoId], list[Union[str, PhotoId]]]])

slots.imageConfig = Slot(uri=NEXIF.imageConfig, name="imageConfig", curie=NEXIF.curie('imageConfig'),
                   model_uri=NEXIF.imageConfig, domain=Photo, range=Optional[Union[str, list[str]]])

slots.imageDataCharacter = Slot(uri=NEXIF.imageDataCharacter, name="imageDataCharacter", curie=NEXIF.curie('imageDataCharacter'),
                   model_uri=NEXIF.imageDataCharacter, domain=Photo, range=Optional[Union[str, list[str]]])

slots.imageDataStruct = Slot(uri=NEXIF.imageDataStruct, name="imageDataStruct", curie=NEXIF.curie('imageDataStruct'),
                   model_uri=NEXIF.imageDataStruct, domain=Photo, range=Optional[Union[str, list[str]]])

slots.imageDescription = Slot(uri=NEXIF.imageDescription, name="imageDescription", curie=NEXIF.curie('imageDescription'),
                   model_uri=NEXIF.imageDescription, domain=Photo, range=Optional[Union[str, list[str]]])

slots.imageLength = Slot(uri=NEXIF.imageLength, name="imageLength", curie=NEXIF.curie('imageLength'),
                   model_uri=NEXIF.imageLength, domain=Photo, range=Optional[Union[int, list[int]]])

slots.imageUniqueID = Slot(uri=NEXIF.imageUniqueID, name="imageUniqueID", curie=NEXIF.curie('imageUniqueID'),
                   model_uri=NEXIF.imageUniqueID, domain=Photo, range=Optional[Union[str, list[str]]])

slots.imageWidth = Slot(uri=NEXIF.imageWidth, name="imageWidth", curie=NEXIF.curie('imageWidth'),
                   model_uri=NEXIF.imageWidth, domain=Photo, range=Optional[Union[int, list[int]]])

slots.interopInfo = Slot(uri=NEXIF.interopInfo, name="interopInfo", curie=NEXIF.curie('interopInfo'),
                   model_uri=NEXIF.interopInfo, domain=Photo, range=Optional[Union[str, list[str]]])

slots.interoperabilityIFDPointer = Slot(uri=NEXIF.interoperabilityIFDPointer, name="interoperabilityIFDPointer", curie=NEXIF.curie('interoperabilityIFDPointer'),
                   model_uri=NEXIF.interoperabilityIFDPointer, domain=Photo, range=Optional[Union[Union[str, PhotoId], list[Union[str, PhotoId]]]])

slots.interoperabilityIndex = Slot(uri=NEXIF.interoperabilityIndex, name="interoperabilityIndex", curie=NEXIF.curie('interoperabilityIndex'),
                   model_uri=NEXIF.interoperabilityIndex, domain=Photo, range=Optional[Union[str, list[str]]])

slots.interoperabilityVersion = Slot(uri=NEXIF.interoperabilityVersion, name="interoperabilityVersion", curie=NEXIF.curie('interoperabilityVersion'),
                   model_uri=NEXIF.interoperabilityVersion, domain=Photo, range=Optional[Union[str, list[str]]])

slots.isoSpeedRatings = Slot(uri=NEXIF.isoSpeedRatings, name="isoSpeedRatings", curie=NEXIF.curie('isoSpeedRatings'),
                   model_uri=NEXIF.isoSpeedRatings, domain=Photo, range=Optional[Union[int, list[int]]])

slots.jpegInterchangeFormat = Slot(uri=NEXIF.jpegInterchangeFormat, name="jpegInterchangeFormat", curie=NEXIF.curie('jpegInterchangeFormat'),
                   model_uri=NEXIF.jpegInterchangeFormat, domain=Photo, range=Optional[Union[int, list[int]]])

slots.jpegInterchangeFormatLength = Slot(uri=NEXIF.jpegInterchangeFormatLength, name="jpegInterchangeFormatLength", curie=NEXIF.curie('jpegInterchangeFormatLength'),
                   model_uri=NEXIF.jpegInterchangeFormatLength, domain=Photo, range=Optional[Union[int, list[int]]])

slots.length = Slot(uri=NEXIF.length, name="length", curie=NEXIF.curie('length'),
                   model_uri=NEXIF.length, domain=Photo, range=Optional[Union[str, list[str]]])

slots.lightSource = Slot(uri=NEXIF.lightSource, name="lightSource", curie=NEXIF.curie('lightSource'),
                   model_uri=NEXIF.lightSource, domain=Photo, range=Optional[Union[str, list[str]]])

slots.make = Slot(uri=NEXIF.make, name="make", curie=NEXIF.curie('make'),
                   model_uri=NEXIF.make, domain=Photo, range=Optional[Union[str, list[str]]])

slots.makerNote = Slot(uri=NEXIF.makerNote, name="makerNote", curie=NEXIF.curie('makerNote'),
                   model_uri=NEXIF.makerNote, domain=Photo, range=Optional[Union[str, list[str]]])

slots.maxApertureValue = Slot(uri=NEXIF.maxApertureValue, name="maxApertureValue", curie=NEXIF.curie('maxApertureValue'),
                   model_uri=NEXIF.maxApertureValue, domain=Photo, range=Optional[Union[float, list[float]]])

slots.meter = Slot(uri=NEXIF.meter, name="meter", curie=NEXIF.curie('meter'),
                   model_uri=NEXIF.meter, domain=Photo, range=Optional[Union[str, list[str]]])

slots.meteringMode = Slot(uri=NEXIF.meteringMode, name="meteringMode", curie=NEXIF.curie('meteringMode'),
                   model_uri=NEXIF.meteringMode, domain=Photo, range=Optional[Union[str, list[str]]])

slots.mm = Slot(uri=NEXIF.mm, name="mm", curie=NEXIF.curie('mm'),
                   model_uri=NEXIF.mm, domain=Photo, range=Optional[Union[str, list[str]]])

slots.model = Slot(uri=NEXIF.model, name="model", curie=NEXIF.curie('model'),
                   model_uri=NEXIF.model, domain=Photo, range=Optional[Union[str, list[str]]])

slots.oecf = Slot(uri=NEXIF.oecf, name="oecf", curie=NEXIF.curie('oecf'),
                   model_uri=NEXIF.oecf, domain=Photo, range=Optional[Union[str, list[str]]])

slots.orientation = Slot(uri=NEXIF.orientation, name="orientation", curie=NEXIF.curie('orientation'),
                   model_uri=NEXIF.orientation, domain=Photo, range=Optional[Union[int, list[int]]])

slots.photometricInterpretation = Slot(uri=NEXIF.photometricInterpretation, name="photometricInterpretation", curie=NEXIF.curie('photometricInterpretation'),
                   model_uri=NEXIF.photometricInterpretation, domain=Photo, range=Optional[Union[str, list[str]]])

slots.pictTaking = Slot(uri=NEXIF.pictTaking, name="pictTaking", curie=NEXIF.curie('pictTaking'),
                   model_uri=NEXIF.pictTaking, domain=Photo, range=Optional[Union[str, list[str]]])

slots.pimBrightness = Slot(uri=NEXIF.pimBrightness, name="pimBrightness", curie=NEXIF.curie('pimBrightness'),
                   model_uri=NEXIF.pimBrightness, domain=Photo, range=Optional[Union[str, list[str]]])

slots.pimColorBalance = Slot(uri=NEXIF.pimColorBalance, name="pimColorBalance", curie=NEXIF.curie('pimColorBalance'),
                   model_uri=NEXIF.pimColorBalance, domain=Photo, range=Optional[Union[str, list[str]]])

slots.pimContrast = Slot(uri=NEXIF.pimContrast, name="pimContrast", curie=NEXIF.curie('pimContrast'),
                   model_uri=NEXIF.pimContrast, domain=Photo, range=Optional[Union[str, list[str]]])

slots.pimInfo = Slot(uri=NEXIF.pimInfo, name="pimInfo", curie=NEXIF.curie('pimInfo'),
                   model_uri=NEXIF.pimInfo, domain=Photo, range=Optional[Union[str, list[str]]])

slots.pimSaturation = Slot(uri=NEXIF.pimSaturation, name="pimSaturation", curie=NEXIF.curie('pimSaturation'),
                   model_uri=NEXIF.pimSaturation, domain=Photo, range=Optional[Union[str, list[str]]])

slots.pimSharpness = Slot(uri=NEXIF.pimSharpness, name="pimSharpness", curie=NEXIF.curie('pimSharpness'),
                   model_uri=NEXIF.pimSharpness, domain=Photo, range=Optional[Union[str, list[str]]])

slots.pixelXDimension = Slot(uri=NEXIF.pixelXDimension, name="pixelXDimension", curie=NEXIF.curie('pixelXDimension'),
                   model_uri=NEXIF.pixelXDimension, domain=Photo, range=Optional[Union[str, list[str]]])

slots.pixelYDimension = Slot(uri=NEXIF.pixelYDimension, name="pixelYDimension", curie=NEXIF.curie('pixelYDimension'),
                   model_uri=NEXIF.pixelYDimension, domain=Photo, range=Optional[Union[int, list[int]]])

slots.planarConfiguration = Slot(uri=NEXIF.planarConfiguration, name="planarConfiguration", curie=NEXIF.curie('planarConfiguration'),
                   model_uri=NEXIF.planarConfiguration, domain=Photo, range=Optional[Union[str, list[str]]])

slots.primaryChromaticities = Slot(uri=NEXIF.primaryChromaticities, name="primaryChromaticities", curie=NEXIF.curie('primaryChromaticities'),
                   model_uri=NEXIF.primaryChromaticities, domain=Photo, range=Optional[Union[str, list[str]]])

slots.printImageMatchingIFDPointer = Slot(uri=NEXIF.printImageMatchingIFDPointer, name="printImageMatchingIFDPointer", curie=NEXIF.curie('printImageMatchingIFDPointer'),
                   model_uri=NEXIF.printImageMatchingIFDPointer, domain=Photo, range=Optional[Union[Union[str, PhotoId], list[Union[str, PhotoId]]]])

slots.recOffset = Slot(uri=NEXIF.recOffset, name="recOffset", curie=NEXIF.curie('recOffset'),
                   model_uri=NEXIF.recOffset, domain=Photo, range=Optional[Union[int, list[int]]])

slots.referenceBlackWhite = Slot(uri=NEXIF.referenceBlackWhite, name="referenceBlackWhite", curie=NEXIF.curie('referenceBlackWhite'),
                   model_uri=NEXIF.referenceBlackWhite, domain=Photo, range=Optional[Union[str, list[str]]])

slots.relatedFile = Slot(uri=NEXIF.relatedFile, name="relatedFile", curie=NEXIF.curie('relatedFile'),
                   model_uri=NEXIF.relatedFile, domain=Photo, range=Optional[Union[str, list[str]]])

slots.relatedImageFileFormat = Slot(uri=NEXIF.relatedImageFileFormat, name="relatedImageFileFormat", curie=NEXIF.curie('relatedImageFileFormat'),
                   model_uri=NEXIF.relatedImageFileFormat, domain=Photo, range=Optional[Union[str, list[str]]])

slots.relatedImageLength = Slot(uri=NEXIF.relatedImageLength, name="relatedImageLength", curie=NEXIF.curie('relatedImageLength'),
                   model_uri=NEXIF.relatedImageLength, domain=Photo, range=Optional[Union[int, list[int]]])

slots.relatedImageWidth = Slot(uri=NEXIF.relatedImageWidth, name="relatedImageWidth", curie=NEXIF.curie('relatedImageWidth'),
                   model_uri=NEXIF.relatedImageWidth, domain=Photo, range=Optional[Union[str, list[str]]])

slots.relatedSoundFile = Slot(uri=NEXIF.relatedSoundFile, name="relatedSoundFile", curie=NEXIF.curie('relatedSoundFile'),
                   model_uri=NEXIF.relatedSoundFile, domain=Photo, range=Optional[Union[str, list[str]]])

slots.resolution = Slot(uri=NEXIF.resolution, name="resolution", curie=NEXIF.curie('resolution'),
                   model_uri=NEXIF.resolution, domain=Photo, range=Optional[Union[float, list[float]]])

slots.resolutionUnit = Slot(uri=NEXIF.resolutionUnit, name="resolutionUnit", curie=NEXIF.curie('resolutionUnit'),
                   model_uri=NEXIF.resolutionUnit, domain=Photo, range=Optional[Union[str, list[str]]])

slots.rowsPerStrip = Slot(uri=NEXIF.rowsPerStrip, name="rowsPerStrip", curie=NEXIF.curie('rowsPerStrip'),
                   model_uri=NEXIF.rowsPerStrip, domain=Photo, range=Optional[Union[int, list[int]]])

slots.samplesPerPixel = Slot(uri=NEXIF.samplesPerPixel, name="samplesPerPixel", curie=NEXIF.curie('samplesPerPixel'),
                   model_uri=NEXIF.samplesPerPixel, domain=Photo, range=Optional[Union[int, list[int]]])

slots.saturation = Slot(uri=NEXIF.saturation, name="saturation", curie=NEXIF.curie('saturation'),
                   model_uri=NEXIF.saturation, domain=Photo, range=Optional[Union[str, list[str]]])

slots.sceneCaptureType = Slot(uri=NEXIF.sceneCaptureType, name="sceneCaptureType", curie=NEXIF.curie('sceneCaptureType'),
                   model_uri=NEXIF.sceneCaptureType, domain=Photo, range=Optional[Union[str, list[str]]])

slots.sceneType = Slot(uri=NEXIF.sceneType, name="sceneType", curie=NEXIF.curie('sceneType'),
                   model_uri=NEXIF.sceneType, domain=Photo, range=Optional[Union[str, list[str]]])

slots.seconds = Slot(uri=NEXIF.seconds, name="seconds", curie=NEXIF.curie('seconds'),
                   model_uri=NEXIF.seconds, domain=Photo, range=Optional[Union[str, list[str]]])

slots.sensingMethod = Slot(uri=NEXIF.sensingMethod, name="sensingMethod", curie=NEXIF.curie('sensingMethod'),
                   model_uri=NEXIF.sensingMethod, domain=Photo, range=Optional[Union[str, list[str]]])

slots.sharpness = Slot(uri=NEXIF.sharpness, name="sharpness", curie=NEXIF.curie('sharpness'),
                   model_uri=NEXIF.sharpness, domain=Photo, range=Optional[Union[str, list[str]]])

slots.shutterSpeedValue = Slot(uri=NEXIF.shutterSpeedValue, name="shutterSpeedValue", curie=NEXIF.curie('shutterSpeedValue'),
                   model_uri=NEXIF.shutterSpeedValue, domain=Photo, range=Optional[Union[float, list[float]]])

slots.software = Slot(uri=NEXIF.software, name="software", curie=NEXIF.curie('software'),
                   model_uri=NEXIF.software, domain=Photo, range=Optional[Union[str, list[str]]])

slots.spatialFrequencyResponse = Slot(uri=NEXIF.spatialFrequencyResponse, name="spatialFrequencyResponse", curie=NEXIF.curie('spatialFrequencyResponse'),
                   model_uri=NEXIF.spatialFrequencyResponse, domain=Photo, range=Optional[Union[str, list[str]]])

slots.spectralSensitivity = Slot(uri=NEXIF.spectralSensitivity, name="spectralSensitivity", curie=NEXIF.curie('spectralSensitivity'),
                   model_uri=NEXIF.spectralSensitivity, domain=Photo, range=Optional[Union[str, list[str]]])

slots.stripByteCounts = Slot(uri=NEXIF.stripByteCounts, name="stripByteCounts", curie=NEXIF.curie('stripByteCounts'),
                   model_uri=NEXIF.stripByteCounts, domain=Photo, range=Optional[Union[str, list[str]]])

slots.stripOffsets = Slot(uri=NEXIF.stripOffsets, name="stripOffsets", curie=NEXIF.curie('stripOffsets'),
                   model_uri=NEXIF.stripOffsets, domain=Photo, range=Optional[Union[str, list[str]]])

slots.subSecTime = Slot(uri=NEXIF.subSecTime, name="subSecTime", curie=NEXIF.curie('subSecTime'),
                   model_uri=NEXIF.subSecTime, domain=Photo, range=Optional[Union[str, list[str]]])

slots.subSecTimeDigitized = Slot(uri=NEXIF.subSecTimeDigitized, name="subSecTimeDigitized", curie=NEXIF.curie('subSecTimeDigitized'),
                   model_uri=NEXIF.subSecTimeDigitized, domain=Photo, range=Optional[Union[str, list[str]]])

slots.subSecTimeOriginal = Slot(uri=NEXIF.subSecTimeOriginal, name="subSecTimeOriginal", curie=NEXIF.curie('subSecTimeOriginal'),
                   model_uri=NEXIF.subSecTimeOriginal, domain=Photo, range=Optional[Union[str, list[str]]])

slots.subjectArea = Slot(uri=NEXIF.subjectArea, name="subjectArea", curie=NEXIF.curie('subjectArea'),
                   model_uri=NEXIF.subjectArea, domain=Photo, range=Optional[Union[str, list[str]]])

slots.subjectDistance = Slot(uri=NEXIF.subjectDistance, name="subjectDistance", curie=NEXIF.curie('subjectDistance'),
                   model_uri=NEXIF.subjectDistance, domain=Photo, range=Optional[Union[float, list[float]]])

slots.subjectDistanceRange = Slot(uri=NEXIF.subjectDistanceRange, name="subjectDistanceRange", curie=NEXIF.curie('subjectDistanceRange'),
                   model_uri=NEXIF.subjectDistanceRange, domain=Photo, range=Optional[Union[str, list[str]]])

slots.subjectLocation = Slot(uri=NEXIF.subjectLocation, name="subjectLocation", curie=NEXIF.curie('subjectLocation'),
                   model_uri=NEXIF.subjectLocation, domain=Photo, range=Optional[Union[str, list[str]]])

slots.subsecond = Slot(uri=NEXIF.subsecond, name="subsecond", curie=NEXIF.curie('subsecond'),
                   model_uri=NEXIF.subsecond, domain=None, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.subseconds = Slot(uri=NEXIF.subseconds, name="subseconds", curie=NEXIF.curie('subseconds'),
                   model_uri=NEXIF.subseconds, domain=Photo, range=Optional[Union[str, list[str]]])

slots.tagNumber = Slot(uri=NEXIF.tagNumber, name="tagNumber", curie=NEXIF.curie('tagNumber'),
                   model_uri=NEXIF.tagNumber, domain=Photo, range=Optional[Union[str, list[str]]])

slots.tagid = Slot(uri=NEXIF.tagid, name="tagid", curie=NEXIF.curie('tagid'),
                   model_uri=NEXIF.tagid, domain=Photo, range=Optional[Union[str, list[str]]])

slots.transferFunction = Slot(uri=NEXIF.transferFunction, name="transferFunction", curie=NEXIF.curie('transferFunction'),
                   model_uri=NEXIF.transferFunction, domain=Photo, range=Optional[Union[str, list[str]]])

slots.unknown = Slot(uri=NEXIF.unknown, name="unknown", curie=NEXIF.curie('unknown'),
                   model_uri=NEXIF.unknown, domain=Photo, range=Optional[Union[str, list[str]]])

slots.userComment = Slot(uri=NEXIF.userComment, name="userComment", curie=NEXIF.curie('userComment'),
                   model_uri=NEXIF.userComment, domain=Photo, range=Optional[Union[str, list[str]]])

slots.userInfo = Slot(uri=NEXIF.userInfo, name="userInfo", curie=NEXIF.curie('userInfo'),
                   model_uri=NEXIF.userInfo, domain=Photo, range=Optional[Union[str, list[str]]])

slots.versionInfo = Slot(uri=NEXIF.versionInfo, name="versionInfo", curie=NEXIF.curie('versionInfo'),
                   model_uri=NEXIF.versionInfo, domain=Photo, range=Optional[Union[str, list[str]]])

slots.whiteBalance = Slot(uri=NEXIF.whiteBalance, name="whiteBalance", curie=NEXIF.curie('whiteBalance'),
                   model_uri=NEXIF.whiteBalance, domain=Photo, range=Optional[Union[str, list[str]]])

slots.whitePoint = Slot(uri=NEXIF.whitePoint, name="whitePoint", curie=NEXIF.curie('whitePoint'),
                   model_uri=NEXIF.whitePoint, domain=Photo, range=Optional[Union[str, list[str]]])

slots.width = Slot(uri=NEXIF.width, name="width", curie=NEXIF.curie('width'),
                   model_uri=NEXIF.width, domain=Photo, range=Optional[Union[int, list[int]]])

slots.xResolution = Slot(uri=NEXIF.xResolution, name="xResolution", curie=NEXIF.curie('xResolution'),
                   model_uri=NEXIF.xResolution, domain=Photo, range=Optional[Union[float, list[float]]])

slots.yCbCrCoefficients = Slot(uri=NEXIF.yCbCrCoefficients, name="yCbCrCoefficients", curie=NEXIF.curie('yCbCrCoefficients'),
                   model_uri=NEXIF.yCbCrCoefficients, domain=Photo, range=Optional[Union[str, list[str]]])

slots.yCbCrPositioning = Slot(uri=NEXIF.yCbCrPositioning, name="yCbCrPositioning", curie=NEXIF.curie('yCbCrPositioning'),
                   model_uri=NEXIF.yCbCrPositioning, domain=Photo, range=Optional[Union[str, list[str]]])

slots.yCbCrSubSampling = Slot(uri=NEXIF.yCbCrSubSampling, name="yCbCrSubSampling", curie=NEXIF.curie('yCbCrSubSampling'),
                   model_uri=NEXIF.yCbCrSubSampling, domain=Photo, range=Optional[Union[str, list[str]]])

slots.yResolution = Slot(uri=NEXIF.yResolution, name="yResolution", curie=NEXIF.curie('yResolution'),
                   model_uri=NEXIF.yResolution, domain=Photo, range=Optional[Union[float, list[float]]])

slots.id = Slot(uri=BASE.id, name="id", curie=BASE.curie('id'),
                   model_uri=NEXIF.id, domain=None, range=URIRef)

