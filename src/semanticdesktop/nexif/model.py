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
from datetime import date as date_type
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
                                     'value': 'sources/v011_nexif.trig.in'},
                     'upstream_package': {'tag': 'upstream_package',
                                          'value': 'shared-desktop-ontologies'},
                     'upstream_version': {'tag': 'upstream_version',
                                          'value': '0.11.0-1'}},
     'classes': {'Photo': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#IFD',
                                              'https://w3id.org/semanticdesktop/nfo#RasterImage'],
                           'class_uri': 'nexif:Photo',
                           'description': 'A photo, an image captured using a '
                                          'camera, an EXIF Image File Directory. '
                                          'Implementation notes: use nie:copyright '
                                          'to store copyright notices.',
                           'exact_mappings': ['legacy_nexif:Photo'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                           'is_a': 'Resource',
                           'name': 'Photo',
                           'slots': ['apertureValue',
                                     'artist',
                                     'bitsPerSample',
                                     'brightnessValue',
                                     'cfaPattern',
                                     'colorSpace',
                                     'componentsConfiguration',
                                     'compressedBitsPerPixel',
                                     'compression',
                                     'contrast',
                                     'copyright',
                                     'customRendered',
                                     'datatype',
                                     'date',
                                     'dateAndOrTime',
                                     'dateTime',
                                     'dateTimeDigitized',
                                     'dateTimeOriginal',
                                     'deviceSettingDescription',
                                     'digitalZoomRatio',
                                     'exifAttribute',
                                     'exifIFDPointer',
                                     'exifVersion',
                                     'exifdata',
                                     'exposureBiasValue',
                                     'exposureIndex',
                                     'exposureMode',
                                     'exposureProgram',
                                     'exposureTime',
                                     'fNumber',
                                     'fileSource',
                                     'flash',
                                     'flashEnergy',
                                     'flashpixVersion',
                                     'focalLength',
                                     'focalLengthIn35mmFilm',
                                     'focalPlaneResolutionUnit',
                                     'focalPlaneXResolution',
                                     'focalPlaneYResolution',
                                     'gainControl',
                                     'geo',
                                     'gps',
                                     'gpsAltitudeRef',
                                     'gpsAreaInformation',
                                     'gpsDOP',
                                     'gpsDateStamp',
                                     'gpsDestBearing',
                                     'gpsDestBearingRef',
                                     'gpsDestDistance',
                                     'gpsDestDistanceRef',
                                     'gpsDestLatitudeRef',
                                     'gpsDestLongitudeRef',
                                     'gpsDifferential',
                                     'gpsImgDirection',
                                     'gpsImgDirectionRef',
                                     'gpsInfo',
                                     'gpsInfoIFDPointer',
                                     'gpsLatitudeRef',
                                     'gpsLongitudeRef',
                                     'gpsMapDatum',
                                     'gpsMeasureMode',
                                     'gpsProcessingMethod',
                                     'gpsSatellites',
                                     'gpsSpeed',
                                     'gpsSpeedRef',
                                     'gpsStatus',
                                     'gpsTimeStamp',
                                     'gpsTrack',
                                     'gpsTrackRef',
                                     'gpsVersionID',
                                     'height',
                                     'ifdPointer',
                                     'imageConfig',
                                     'imageDataCharacter',
                                     'imageDataStruct',
                                     'imageDescription',
                                     'imageLength',
                                     'imageUniqueID',
                                     'imageWidth',
                                     'interopInfo',
                                     'interoperabilityIFDPointer',
                                     'interoperabilityIndex',
                                     'interoperabilityVersion',
                                     'isoSpeedRatings',
                                     'jpegInterchangeFormat',
                                     'jpegInterchangeFormatLength',
                                     'length',
                                     'lightSource',
                                     'make',
                                     'makerNote',
                                     'maxApertureValue',
                                     'meter',
                                     'meteringMode',
                                     'mm',
                                     'model',
                                     'oecf',
                                     'orientation',
                                     'photometricInterpretation',
                                     'pictTaking',
                                     'pimBrightness',
                                     'pimColorBalance',
                                     'pimContrast',
                                     'pimInfo',
                                     'pimSaturation',
                                     'pimSharpness',
                                     'pixelXDimension',
                                     'pixelYDimension',
                                     'planarConfiguration',
                                     'primaryChromaticities',
                                     'printImageMatchingIFDPointer',
                                     'recOffset',
                                     'referenceBlackWhite',
                                     'relatedFile',
                                     'relatedImageFileFormat',
                                     'relatedImageLength',
                                     'relatedImageWidth',
                                     'relatedSoundFile',
                                     'resolution',
                                     'resolutionUnit',
                                     'rowsPerStrip',
                                     'samplesPerPixel',
                                     'saturation',
                                     'sceneCaptureType',
                                     'sceneType',
                                     'seconds',
                                     'sensingMethod',
                                     'sharpness',
                                     'shutterSpeedValue',
                                     'software',
                                     'spatialFrequencyResponse',
                                     'spectralSensitivity',
                                     'stripByteCounts',
                                     'stripOffsets',
                                     'subSecTime',
                                     'subSecTimeDigitized',
                                     'subSecTimeOriginal',
                                     'subjectArea',
                                     'subjectDistance',
                                     'subjectDistanceRange',
                                     'subjectLocation',
                                     'subseconds',
                                     'tagNumber',
                                     'tagid',
                                     'transferFunction',
                                     'unknown',
                                     'userComment',
                                     'userInfo',
                                     'versionInfo',
                                     'whiteBalance',
                                     'whitePoint',
                                     'width',
                                     'xResolution',
                                     'yCbCrCoefficients',
                                     'yCbCrPositioning',
                                     'yCbCrSubSampling',
                                     'yResolution'],
                           'title': 'Photo'}},
     'default_prefix': 'nexif',
     'default_range': 'string',
     'description': 'The NEXIF vocabulary, adapted from its upstream source.',
     'id': 'https://w3id.org/semanticdesktop/nexif',
     'imports': ['linkml:types', 'base'],
     'license': 'BSD-style terms of the upstream LICENSE (upstream offers '
                'BSD-style or CC BY-SA 3.0): https://semanticdesktop.link/licence/',
     'metamodel_version': '1.12.0',
     'name': 'nexif',
     'prefixes': {'legacy_nexif': {'prefix_prefix': 'legacy_nexif',
                                   'prefix_reference': 'http://www.semanticdesktop.org/ontologies/2007/05/10/nexif#'},
                  'linkml': {'prefix_prefix': 'linkml',
                             'prefix_reference': 'https://w3id.org/linkml/'},
                  'nexif': {'prefix_prefix': 'nexif',
                            'prefix_reference': 'https://w3id.org/semanticdesktop/nexif#'}},
     'see_also': ['https://oscaf.sourceforge.net/nexif.html',
                  'https://semanticdesktop.link/original/oscaf/nexif.html'],
     'slots': {'apertureValue': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#apertureValue'],
                                 'description': 'tagNumber: 37378\n'
                                                'The lens aperture. The unit is '
                                                'the APEX value.',
                                 'domain': 'Photo',
                                 'domain_of': ['Photo'],
                                 'exact_mappings': ['legacy_nexif:apertureValue'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                 'is_a': 'pictTaking',
                                 'multivalued': True,
                                 'name': 'apertureValue',
                                 'range': 'float',
                                 'required': False,
                                 'slot_uri': 'nexif:apertureValue',
                                 'title': 'apertureValue'},
               'artist': {'annotations': {'range_term': {'tag': 'range_term',
                                                         'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
                          'broad_mappings': ['http://www.kanzaki.com/ns/exif#artist',
                                             'https://w3id.org/semanticdesktop/nco#creator'],
                          'description': 'tagNumber: 315\n'
                                         'Person who created the image',
                          'domain': 'Photo',
                          'domain_of': ['Photo'],
                          'exact_mappings': ['legacy_nexif:artist'],
                          'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                          'is_a': 'exifAttribute',
                          'multivalued': True,
                          'name': 'artist',
                          'range': 'Resource',
                          'required': False,
                          'slot_uri': 'nexif:artist',
                          'title': 'artist'},
               'bitsPerSample': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#bitsPerSample'],
                                 'description': 'tagNumber: 258\n'
                                                'The number of bits per image '
                                                'component. In this standard each '
                                                'component of the image is 8 bits, '
                                                'so the value for this tag is 8. '
                                                'See also SamplesPerPixel. In JPEG '
                                                'compressed data a JPEG marker is '
                                                'used instead of this tag.',
                                 'domain': 'Photo',
                                 'domain_of': ['Photo'],
                                 'exact_mappings': ['legacy_nexif:bitsPerSample'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                 'is_a': 'imageDataStruct',
                                 'mixins': ['resolution'],
                                 'multivalued': True,
                                 'name': 'bitsPerSample',
                                 'range': 'string',
                                 'required': False,
                                 'slot_uri': 'nexif:bitsPerSample',
                                 'title': 'bitsPerSample'},
               'brightnessValue': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#brightnessValue'],
                                   'description': 'tagNumber: 37379\n'
                                                  'The value of brightness. The '
                                                  'unit is the APEX value. '
                                                  'Ordinarily it is given in the '
                                                  'range of -99.99 to 99.99. Note '
                                                  'that if the numerator of the '
                                                  'recorded value is FFFFFFFF.H, '
                                                  'Unknown shall be indicated.',
                                   'domain': 'Photo',
                                   'domain_of': ['Photo'],
                                   'exact_mappings': ['legacy_nexif:brightnessValue'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                   'is_a': 'pictTaking',
                                   'multivalued': True,
                                   'name': 'brightnessValue',
                                   'range': 'float',
                                   'required': False,
                                   'slot_uri': 'nexif:brightnessValue',
                                   'title': 'brightnessValue'},
               'cfaPattern': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#cfaPattern'],
                              'description': 'tagNumber: 41730\n'
                                             'The color filter array (CFA) '
                                             'geometric pattern of the image '
                                             'sensor when a one-chip color area '
                                             'sensor is used. It does not apply to '
                                             'all sensing methods.',
                              'domain': 'Photo',
                              'domain_of': ['Photo'],
                              'exact_mappings': ['legacy_nexif:cfaPattern'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                              'is_a': 'pictTaking',
                              'multivalued': True,
                              'name': 'cfaPattern',
                              'range': 'string',
                              'required': False,
                              'slot_uri': 'nexif:cfaPattern',
                              'title': 'cfaPattern'},
               'colorSpace': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#colorSpace'],
                              'description': 'tagNumber: 40961\n'
                                             'The color space information tag '
                                             '(ColorSpace) is always recorded as '
                                             'the color space specifier. Normally '
                                             'sRGB (=1) is used to define the '
                                             'color space based on the PC monitor '
                                             'conditions and environment.',
                              'domain': 'Photo',
                              'domain_of': ['Photo'],
                              'exact_mappings': ['legacy_nexif:colorSpace'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                              'is_a': 'imageDataCharacter',
                              'multivalued': True,
                              'name': 'colorSpace',
                              'range': 'string',
                              'required': False,
                              'slot_uri': 'nexif:colorSpace',
                              'title': 'colorSpace'},
               'componentsConfiguration': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#componentsConfiguration'],
                                           'description': 'Information specific to '
                                                          'compressed data. The '
                                                          'channels of each '
                                                          'component are arranged '
                                                          'in order from the 1st '
                                                          'component to the 4th. '
                                                          'For uncompressed data '
                                                          'the data arrangement is '
                                                          'given in the '
                                                          'PhotometricInterpretation '
                                                          'tag. However, since '
                                                          'PhotometricInterpretation '
                                                          'can only express the '
                                                          'order of Y,Cb and Cr, '
                                                          'this tag is provided '
                                                          'for cases when '
                                                          'compressed data uses '
                                                          'components other than '
                                                          'Y, Cb, and Cr and to '
                                                          'enable support of other '
                                                          'sequences.\n'
                                                          'tagNumber: 37121',
                                           'domain': 'Photo',
                                           'domain_of': ['Photo'],
                                           'exact_mappings': ['legacy_nexif:componentsConfiguration'],
                                           'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                           'is_a': 'imageConfig',
                                           'multivalued': True,
                                           'name': 'componentsConfiguration',
                                           'range': 'string',
                                           'required': False,
                                           'slot_uri': 'nexif:componentsConfiguration',
                                           'title': 'componentsConfiguration'},
               'compressedBitsPerPixel': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#compressedBitsPerPixel'],
                                          'description': 'tagNumber: 37122\n'
                                                         'Information specific to '
                                                         'compressed data. The '
                                                         'compression mode used '
                                                         'for a compressed image '
                                                         'is indicated in unit '
                                                         'bits per pixel.',
                                          'domain': 'Photo',
                                          'domain_of': ['Photo'],
                                          'exact_mappings': ['legacy_nexif:compressedBitsPerPixel'],
                                          'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                          'is_a': 'imageConfig',
                                          'multivalued': True,
                                          'name': 'compressedBitsPerPixel',
                                          'range': 'string',
                                          'required': False,
                                          'slot_uri': 'nexif:compressedBitsPerPixel',
                                          'title': 'compressedBitsPerPixel'},
               'compression': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#compression'],
                               'description': 'The compression scheme used for the '
                                              'image data. When a primary image is '
                                              'JPEG compressed, this designation '
                                              'is not necessary and is omitted. '
                                              'When thumbnails use JPEG '
                                              'compression, this tag value is set '
                                              'to 6.\n'
                                              'tagNumber: 259',
                               'domain': 'Photo',
                               'domain_of': ['Photo'],
                               'exact_mappings': ['legacy_nexif:compression'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                               'is_a': 'imageDataStruct',
                               'multivalued': True,
                               'name': 'compression',
                               'range': 'string',
                               'required': False,
                               'slot_uri': 'nexif:compression',
                               'title': 'compression'},
               'contrast': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#contrast'],
                            'description': 'tagNumber: 41992\n'
                                           'The direction of contrast processing '
                                           'applied by the camera when the image '
                                           'was shot.',
                            'domain': 'Photo',
                            'domain_of': ['Photo'],
                            'exact_mappings': ['legacy_nexif:contrast'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                            'is_a': 'pictTaking',
                            'multivalued': True,
                            'name': 'contrast',
                            'range': 'string',
                            'required': False,
                            'slot_uri': 'nexif:contrast',
                            'title': 'contrast'},
               'copyright': {'broad_mappings': ['http://purl.org/dc/elements/1.1/rights',
                                                'http://www.kanzaki.com/ns/exif#copyright',
                                                'https://w3id.org/semanticdesktop/nie#copyright'],
                             'deprecated': 'The source marks this term as '
                                           'deprecated.',
                             'description': 'tagNumber: 33432\n'
                                            'Copyright information. In this '
                                            'standard the tag is used to indicate '
                                            'both the photographer and editor '
                                            'copyrights. It is the copyright '
                                            'notice of the person or organization '
                                            'claiming rights to the image. '
                                            'Deprecated in favor of the more '
                                            'generic nie:copyright.',
                             'domain': 'Photo',
                             'domain_of': ['Photo'],
                             'exact_mappings': ['legacy_nexif:copyright'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                             'is_a': 'exifAttribute',
                             'multivalued': True,
                             'name': 'copyright',
                             'range': 'string',
                             'required': False,
                             'slot_uri': 'nexif:copyright',
                             'title': 'copyright'},
               'customRendered': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#customRendered'],
                                  'description': 'The use of special processing on '
                                                 'image data, such as rendering '
                                                 'geared to output. When special '
                                                 'processing is performed, the '
                                                 'reader is expected to disable or '
                                                 'minimize any further '
                                                 'processing.\n'
                                                 'tagNumber: 41985',
                                  'domain': 'Photo',
                                  'domain_of': ['Photo'],
                                  'exact_mappings': ['legacy_nexif:customRendered'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                  'is_a': 'pictTaking',
                                  'multivalued': True,
                                  'name': 'customRendered',
                                  'range': 'string',
                                  'required': False,
                                  'slot_uri': 'nexif:customRendered',
                                  'title': 'customRendered'},
               'datatype': {'broad_mappings': ['http://purl.org/dc/elements/1.1/type',
                                               'http://www.kanzaki.com/ns/exif#datatype'],
                            'description': 'The Exif field data type, such as '
                                           'ascii, byte, short etc.',
                            'domain': 'Photo',
                            'domain_of': ['Photo'],
                            'exact_mappings': ['legacy_nexif:datatype'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                            'multivalued': True,
                            'name': 'datatype',
                            'range': 'string',
                            'required': False,
                            'slot_uri': 'nexif:datatype',
                            'title': 'datatype'},
               'date': {'broad_mappings': ['http://purl.org/dc/elements/1.1/date',
                                           'http://www.kanzaki.com/ns/exif#date'],
                        'description': 'a date information. Usually saved as '
                                       'YYYY:MM:DD (HH:MM:SS) format in Exif data, '
                                       'but represented here as W3C-DTF format',
                        'domain': 'Photo',
                        'domain_of': ['Photo'],
                        'exact_mappings': ['legacy_nexif:date'],
                        'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                        'multivalued': True,
                        'name': 'date',
                        'range': 'datetime',
                        'required': False,
                        'slot_uri': 'nexif:date',
                        'title': 'date'},
               'dateAndOrTime': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#dateAndOrTime'],
                                 'description': 'An attribute relating to Date '
                                                'and/or Time',
                                 'domain': 'Photo',
                                 'domain_of': ['Photo'],
                                 'exact_mappings': ['legacy_nexif:dateAndOrTime'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                 'is_a': 'exifAttribute',
                                 'multivalued': True,
                                 'name': 'dateAndOrTime',
                                 'range': 'string',
                                 'required': False,
                                 'slot_uri': 'nexif:dateAndOrTime',
                                 'title': 'dateAndOrTime'},
               'dateTime': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#dateTime',
                                               'https://w3id.org/semanticdesktop/nie#lastModified'],
                            'description': 'The date and time of image creation. '
                                           'In this standard it is the date and '
                                           'time the file was changed.\n'
                                           'tagNumber: 306',
                            'domain': 'Photo',
                            'domain_of': ['Photo'],
                            'exact_mappings': ['legacy_nexif:dateTime'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                            'is_a': 'date',
                            'mixins': ['exifAttribute'],
                            'multivalued': True,
                            'name': 'dateTime',
                            'range': 'datetime',
                            'required': False,
                            'slot_uri': 'nexif:dateTime',
                            'title': 'dateTime'},
               'dateTimeDigitized': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#dateTimeDigitized'],
                                     'description': 'The date and time when the '
                                                    'image was stored as digital '
                                                    'data. If, for example, an '
                                                    'image was captured by DSC and '
                                                    'at the same time the file was '
                                                    'recorded, then the '
                                                    'DateTimeOriginal and '
                                                    'DateTimeDigitized will have '
                                                    'the same contents.\n'
                                                    'tagNumber: 36868',
                                     'domain': 'Photo',
                                     'domain_of': ['Photo'],
                                     'exact_mappings': ['legacy_nexif:dateTimeDigitized'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                     'is_a': 'date',
                                     'mixins': ['dateAndOrTime'],
                                     'multivalued': True,
                                     'name': 'dateTimeDigitized',
                                     'range': 'datetime',
                                     'required': False,
                                     'slot_uri': 'nexif:dateTimeDigitized',
                                     'title': 'dateTimeDigitized'},
               'dateTimeOriginal': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#dateTimeOriginal'],
                                    'description': 'tagNumber: 36867\n'
                                                   'The date and time when the '
                                                   'original image data was '
                                                   'generated. For a DSC the date '
                                                   'and time the picture was taken '
                                                   'are recorded.',
                                    'domain': 'Photo',
                                    'domain_of': ['Photo'],
                                    'exact_mappings': ['legacy_nexif:dateTimeOriginal'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                    'is_a': 'date',
                                    'mixins': ['dateAndOrTime'],
                                    'multivalued': True,
                                    'name': 'dateTimeOriginal',
                                    'range': 'datetime',
                                    'required': False,
                                    'slot_uri': 'nexif:dateTimeOriginal',
                                    'title': 'dateTimeOriginal'},
               'deviceSettingDescription': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#deviceSettingDescription'],
                                            'description': 'tagNumber: 41995\n'
                                                           'Information on the '
                                                           'picture-taking '
                                                           'conditions of a '
                                                           'particular camera '
                                                           'model. The tag is used '
                                                           'only to indicate the '
                                                           'picture-taking '
                                                           'conditions in the '
                                                           'reader.',
                                            'domain': 'Photo',
                                            'domain_of': ['Photo'],
                                            'exact_mappings': ['legacy_nexif:deviceSettingDescription'],
                                            'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                            'is_a': 'pictTaking',
                                            'multivalued': True,
                                            'name': 'deviceSettingDescription',
                                            'range': 'string',
                                            'required': False,
                                            'slot_uri': 'nexif:deviceSettingDescription',
                                            'title': 'deviceSettingDescription'},
               'digitalZoomRatio': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#digitalZoomRatio'],
                                    'description': 'tagNumber: 41988\n'
                                                   'The digital zoom ratio when '
                                                   'the image was shot. If the '
                                                   'numerator of the recorded '
                                                   'value is 0, this indicates '
                                                   'that digital zoom was not '
                                                   'used.',
                                    'domain': 'Photo',
                                    'domain_of': ['Photo'],
                                    'exact_mappings': ['legacy_nexif:digitalZoomRatio'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                    'is_a': 'pictTaking',
                                    'multivalued': True,
                                    'name': 'digitalZoomRatio',
                                    'range': 'float',
                                    'required': False,
                                    'slot_uri': 'nexif:digitalZoomRatio',
                                    'title': 'digitalZoomRatio'},
               'exifAttribute': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#exifAttribute'],
                                 'description': 'A property that connects an IFD '
                                                '(or other resource) to one of its '
                                                'entries (Exif attribute). Super '
                                                'property which integrates all '
                                                'Exif tags. Domain definition '
                                                'dropped so that this vocabulary '
                                                'can be used to describe not only '
                                                'Exif IFD, but also general image.',
                                 'domain': 'Photo',
                                 'domain_of': ['Photo'],
                                 'exact_mappings': ['legacy_nexif:exifAttribute'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                 'multivalued': True,
                                 'name': 'exifAttribute',
                                 'range': 'string',
                                 'required': False,
                                 'slot_uri': 'nexif:exifAttribute',
                                 'title': 'exifAttribute'},
               'exifIFDPointer': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#exif_IFD_Pointer'],
                                  'description': 'tagNumber: 34665\n'
                                                 'A pointer to the Exif IFD, which '
                                                 'is a set of tags for recording '
                                                 'Exif-specific attribute '
                                                 'information.',
                                  'domain': 'Photo',
                                  'domain_of': ['Photo'],
                                  'exact_mappings': ['legacy_nexif:exifIFDPointer'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                  'is_a': 'ifdPointer',
                                  'multivalued': True,
                                  'name': 'exifIFDPointer',
                                  'range': 'Photo',
                                  'required': False,
                                  'slot_uri': 'nexif:exifIFDPointer',
                                  'title': 'exifIFDPointer'},
               'exifVersion': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#exifVersion'],
                               'description': 'tagNumber: 36864\nExif Version',
                               'domain': 'Photo',
                               'domain_of': ['Photo'],
                               'exact_mappings': ['legacy_nexif:exifVersion'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                               'is_a': 'versionInfo',
                               'multivalued': True,
                               'name': 'exifVersion',
                               'range': 'string',
                               'required': False,
                               'slot_uri': 'nexif:exifVersion',
                               'title': 'exifVersion'},
               'exifdata': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#exifdata'],
                            'description': 'An Exif IFD data entry',
                            'domain': 'Photo',
                            'domain_of': ['Photo'],
                            'exact_mappings': ['legacy_nexif:exifdata'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                            'multivalued': True,
                            'name': 'exifdata',
                            'range': 'string',
                            'required': False,
                            'slot_uri': 'nexif:exifdata',
                            'title': 'exifdata'},
               'exposureBiasValue': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#exposureBiasValue'],
                                     'description': 'tagNumber: 37380\n'
                                                    'The exposure bias. The unit '
                                                    'is the APEX value. Ordinarily '
                                                    'it is given in the range of '
                                                    '-99.99 to 99.99.',
                                     'domain': 'Photo',
                                     'domain_of': ['Photo'],
                                     'exact_mappings': ['legacy_nexif:exposureBiasValue'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                     'is_a': 'pictTaking',
                                     'multivalued': True,
                                     'name': 'exposureBiasValue',
                                     'range': 'float',
                                     'required': False,
                                     'slot_uri': 'nexif:exposureBiasValue',
                                     'title': 'exposureBiasValue'},
               'exposureIndex': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#exposureIndex'],
                                 'description': 'The exposure index selected on '
                                                'the camera or input device at the '
                                                'time the image is captured.\n'
                                                'tagNumber: 41493',
                                 'domain': 'Photo',
                                 'domain_of': ['Photo'],
                                 'exact_mappings': ['legacy_nexif:exposureIndex'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                 'is_a': 'pictTaking',
                                 'multivalued': True,
                                 'name': 'exposureIndex',
                                 'range': 'float',
                                 'required': False,
                                 'slot_uri': 'nexif:exposureIndex',
                                 'title': 'exposureIndex'},
               'exposureMode': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#exposureMode'],
                                'description': 'tagNumber: 41986\n'
                                               'the exposure mode set when the '
                                               'image was shot. In auto-bracketing '
                                               'mode, the camera shoots a series '
                                               'of frames of the same scene at '
                                               'different exposure settings.',
                                'domain': 'Photo',
                                'domain_of': ['Photo'],
                                'exact_mappings': ['legacy_nexif:exposureMode'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                'is_a': 'pictTaking',
                                'multivalued': True,
                                'name': 'exposureMode',
                                'range': 'string',
                                'required': False,
                                'slot_uri': 'nexif:exposureMode',
                                'title': 'exposureMode'},
               'exposureProgram': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#exposureProgram'],
                                   'description': 'tagNumber: 34850\n'
                                                  'The class of the program used '
                                                  'by the camera to set exposure '
                                                  'when the picture is taken.',
                                   'domain': 'Photo',
                                   'domain_of': ['Photo'],
                                   'exact_mappings': ['legacy_nexif:exposureProgram'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                   'is_a': 'pictTaking',
                                   'multivalued': True,
                                   'name': 'exposureProgram',
                                   'range': 'string',
                                   'required': False,
                                   'slot_uri': 'nexif:exposureProgram',
                                   'title': 'exposureProgram'},
               'exposureTime': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#exposureTime'],
                                'description': 'tagNumber: 33434\n'
                                               'Exposure time, given in seconds '
                                               '(sec).',
                                'domain': 'Photo',
                                'domain_of': ['Photo'],
                                'exact_mappings': ['legacy_nexif:exposureTime'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                'is_a': 'pictTaking',
                                'mixins': ['seconds'],
                                'multivalued': True,
                                'name': 'exposureTime',
                                'range': 'float',
                                'required': False,
                                'slot_uri': 'nexif:exposureTime',
                                'title': 'exposureTime'},
               'fNumber': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#fNumber'],
                           'description': 'tagNumber: 33437\nF number',
                           'domain': 'Photo',
                           'domain_of': ['Photo'],
                           'exact_mappings': ['legacy_nexif:fNumber'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                           'is_a': 'pictTaking',
                           'multivalued': True,
                           'name': 'fNumber',
                           'range': 'float',
                           'required': False,
                           'slot_uri': 'nexif:fNumber',
                           'title': 'fNumber'},
               'fileSource': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#fileSource'],
                              'description': 'The image source. If a DSC recorded '
                                             'the image, this tag value of this '
                                             'tag always be set to 3, indicating '
                                             'that the image was recorded on a '
                                             'DSC.\n'
                                             'tagNumber: 41728',
                              'domain': 'Photo',
                              'domain_of': ['Photo'],
                              'exact_mappings': ['legacy_nexif:fileSource'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                              'is_a': 'pictTaking',
                              'multivalued': True,
                              'name': 'fileSource',
                              'range': 'string',
                              'required': False,
                              'slot_uri': 'nexif:fileSource',
                              'title': 'fileSource'},
               'flash': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#flash'],
                         'description': 'tagNumber: 37385\n'
                                        'The status of flash when the image was '
                                        'shot.',
                         'domain': 'Photo',
                         'domain_of': ['Photo'],
                         'exact_mappings': ['legacy_nexif:flash'],
                         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                         'is_a': 'pictTaking',
                         'multivalued': True,
                         'name': 'flash',
                         'range': 'string',
                         'required': False,
                         'slot_uri': 'nexif:flash',
                         'title': 'flash'},
               'flashEnergy': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#flashEnergy'],
                               'description': 'tagNumber: 41483\n'
                                              'The strobe energy at the time the '
                                              'image is captured, as measured in '
                                              'Beam Candle Power Seconds (BCPS).',
                               'domain': 'Photo',
                               'domain_of': ['Photo'],
                               'exact_mappings': ['legacy_nexif:flashEnergy'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                               'is_a': 'pictTaking',
                               'multivalued': True,
                               'name': 'flashEnergy',
                               'range': 'float',
                               'required': False,
                               'slot_uri': 'nexif:flashEnergy',
                               'title': 'flashEnergy'},
               'flashpixVersion': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#flashpixVersion'],
                                   'description': 'tagNumber: 40960\n'
                                                  'The Flashpix format version '
                                                  'supported by a FPXR file. If '
                                                  'the FPXR function supports '
                                                  'Flashpix format Ver. 1.0, this '
                                                  'is indicated similarly to '
                                                  'ExifVersion by recording "0100" '
                                                  'as 4-byte ASCII.',
                                   'domain': 'Photo',
                                   'domain_of': ['Photo'],
                                   'exact_mappings': ['legacy_nexif:flashpixVersion'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                   'is_a': 'versionInfo',
                                   'multivalued': True,
                                   'name': 'flashpixVersion',
                                   'range': 'string',
                                   'required': False,
                                   'slot_uri': 'nexif:flashpixVersion',
                                   'title': 'flashpixVersion'},
               'focalLength': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#focalLength'],
                               'description': 'The actual focal length of the '
                                              'lens, in mm. Conversion is not made '
                                              'to the focal length of a 35 mm film '
                                              'camera.\n'
                                              'tagNumber: 37386',
                               'domain': 'Photo',
                               'domain_of': ['Photo'],
                               'exact_mappings': ['legacy_nexif:focalLength'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                               'is_a': 'mm',
                               'mixins': ['pictTaking'],
                               'multivalued': True,
                               'name': 'focalLength',
                               'range': 'float',
                               'required': False,
                               'slot_uri': 'nexif:focalLength',
                               'title': 'focalLength'},
               'focalLengthIn35mmFilm': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#focalLengthIn35mmFilm'],
                                         'description': 'The equivalent focal '
                                                        'length assuming a 35mm '
                                                        'film camera, in mm. A '
                                                        'value of 0 means the '
                                                        'focal length is unknown. '
                                                        'Note that this tag '
                                                        'differs from the '
                                                        'FocalLength tag.\n'
                                                        'tagNumber: 41989',
                                         'domain': 'Photo',
                                         'domain_of': ['Photo'],
                                         'exact_mappings': ['legacy_nexif:focalLengthIn35mmFilm'],
                                         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                         'is_a': 'length',
                                         'mixins': ['pictTaking'],
                                         'multivalued': True,
                                         'name': 'focalLengthIn35mmFilm',
                                         'range': 'integer',
                                         'required': False,
                                         'slot_uri': 'nexif:focalLengthIn35mmFilm',
                                         'title': 'focalLengthIn35mmFilm'},
               'focalPlaneResolutionUnit': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#focalPlaneResolutionUnit'],
                                            'description': 'The unit for measuring '
                                                           'FocalPlaneXResolution '
                                                           'and '
                                                           'FocalPlaneYResolution. '
                                                           'This value is the same '
                                                           'as the '
                                                           'ResolutionUnit.\n'
                                                           'tagNumber: 41488',
                                            'domain': 'Photo',
                                            'domain_of': ['Photo'],
                                            'exact_mappings': ['legacy_nexif:focalPlaneResolutionUnit'],
                                            'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                            'is_a': 'pictTaking',
                                            'multivalued': True,
                                            'name': 'focalPlaneResolutionUnit',
                                            'range': 'string',
                                            'required': False,
                                            'slot_uri': 'nexif:focalPlaneResolutionUnit',
                                            'title': 'focalPlaneResolutionUnit'},
               'focalPlaneXResolution': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#focalPlaneXResolution'],
                                         'description': 'The number of pixels in '
                                                        'the image width (X) '
                                                        'direction per '
                                                        'FocalPlaneResolutionUnit '
                                                        'on the camera focal '
                                                        'plane.\n'
                                                        'tagNumber: 41486',
                                         'domain': 'Photo',
                                         'domain_of': ['Photo'],
                                         'exact_mappings': ['legacy_nexif:focalPlaneXResolution'],
                                         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                         'is_a': 'pictTaking',
                                         'mixins': ['resolution'],
                                         'multivalued': True,
                                         'name': 'focalPlaneXResolution',
                                         'range': 'float',
                                         'required': False,
                                         'slot_uri': 'nexif:focalPlaneXResolution',
                                         'title': 'focalPlaneXResolution'},
               'focalPlaneYResolution': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#focalPlaneYResolution'],
                                         'description': 'tagNumber: 41487\n'
                                                        'The number of pixels in '
                                                        'the image height (Y) '
                                                        'direction per '
                                                        'FocalPlaneResolutionUnit '
                                                        'on the camera focal '
                                                        'plane.',
                                         'domain': 'Photo',
                                         'domain_of': ['Photo'],
                                         'exact_mappings': ['legacy_nexif:focalPlaneYResolution'],
                                         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                         'is_a': 'pictTaking',
                                         'mixins': ['resolution'],
                                         'multivalued': True,
                                         'name': 'focalPlaneYResolution',
                                         'range': 'float',
                                         'required': False,
                                         'slot_uri': 'nexif:focalPlaneYResolution',
                                         'title': 'focalPlaneYResolution'},
               'gainControl': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gainControl'],
                               'description': 'tagNumber: 41991\n'
                                              'The degree of overall image gain '
                                              'adjustment.',
                               'domain': 'Photo',
                               'domain_of': ['Photo'],
                               'exact_mappings': ['legacy_nexif:gainControl'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                               'is_a': 'pictTaking',
                               'multivalued': True,
                               'name': 'gainControl',
                               'range': 'string',
                               'required': False,
                               'slot_uri': 'nexif:gainControl',
                               'title': 'gainControl'},
               'geo': {'annotations': {'range_declared': {'tag': 'range_declared',
                                                          'value': 'false'}},
                       'broad_mappings': ['http://www.kanzaki.com/ns/exif#geo'],
                       'description': 'Geometric data such as latitude, longitude '
                                      'and altitude. Usually saved as rational '
                                      'number.',
                       'domain': 'Photo',
                       'domain_of': ['Photo'],
                       'exact_mappings': ['legacy_nexif:geo'],
                       'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                       'multivalued': True,
                       'name': 'geo',
                       'range': 'Resource',
                       'required': False,
                       'slot_uri': 'nexif:geo',
                       'title': 'geo'},
               'gps': {'annotations': {'range_term': {'tag': 'range_term',
                                                      'value': 'http://www.w3.org/2003/01/geo/wgs84_pos#Point'}},
                       'description': 'The location where the picture has been '
                                      'made. This property aggregates values of '
                                      'two properties from the original EXIF '
                                      'specification: gpsLatitute (tag number 2) '
                                      'and gpsLongitude (tag number 4), and '
                                      'gpsAltitude (tag number 6).',
                       'domain': 'Photo',
                       'domain_of': ['Photo'],
                       'exact_mappings': ['legacy_nexif:gps'],
                       'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                       'is_a': 'geo',
                       'multivalued': True,
                       'name': 'gps',
                       'range': 'Resource',
                       'required': False,
                       'slot_uri': 'nexif:gps',
                       'title': 'gps'},
               'gpsAltitudeRef': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsAltitudeRef'],
                                  'description': 'Indicates the altitude used as '
                                                 'the reference altitude. If the '
                                                 'reference is sea level and the '
                                                 'altitude is above sea level, 0 '
                                                 'is given. If the altitude is '
                                                 'below sea level, a value of 1 is '
                                                 'given and the altitude is '
                                                 'indicated as an absolute value '
                                                 'in the GPSAltitude tag. The '
                                                 'reference unit is meters.\n'
                                                 'tagNumber: 5',
                                  'domain': 'Photo',
                                  'domain_of': ['Photo'],
                                  'exact_mappings': ['legacy_nexif:gpsAltitudeRef'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                  'is_a': 'gpsInfo',
                                  'multivalued': True,
                                  'name': 'gpsAltitudeRef',
                                  'range': 'string',
                                  'required': False,
                                  'slot_uri': 'nexif:gpsAltitudeRef',
                                  'title': 'gpsAltitudeRef'},
               'gpsAreaInformation': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsAreaInformation'],
                                      'description': 'A character string recording '
                                                     'the name of the GPS area. '
                                                     'The first byte indicates the '
                                                     'character code used, and '
                                                     'this is followed by the name '
                                                     'of the GPS area.\n'
                                                     'tagNumber: 28',
                                      'domain': 'Photo',
                                      'domain_of': ['Photo'],
                                      'exact_mappings': ['legacy_nexif:gpsAreaInformation'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                      'is_a': 'gpsInfo',
                                      'multivalued': True,
                                      'name': 'gpsAreaInformation',
                                      'range': 'string',
                                      'required': False,
                                      'slot_uri': 'nexif:gpsAreaInformation',
                                      'title': 'gpsAreaInformation'},
               'gpsDOP': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsDOP'],
                          'description': 'The GPS DOP (data degree of precision). '
                                         'An HDOP value is written during '
                                         'two-dimensional measurement, and PDOP '
                                         'during three-dimensional measurement.\n'
                                         'tagNumber: 11',
                          'domain': 'Photo',
                          'domain_of': ['Photo'],
                          'exact_mappings': ['legacy_nexif:gpsDOP'],
                          'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                          'is_a': 'gpsInfo',
                          'multivalued': True,
                          'name': 'gpsDOP',
                          'range': 'string',
                          'required': False,
                          'slot_uri': 'nexif:gpsDOP',
                          'title': 'gpsDOP'},
               'gpsDateStamp': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsDateStamp'],
                                'description': 'tagNumber: 29\n'
                                               'date and time information relative '
                                               'to UTC (Coordinated Universal '
                                               'Time). The record format is '
                                               '"YYYY:MM:DD" while converted to '
                                               'W3C-DTF to use in RDF',
                                'domain': 'Photo',
                                'domain_of': ['Photo'],
                                'exact_mappings': ['legacy_nexif:gpsDateStamp'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                'is_a': 'date',
                                'mixins': ['gpsInfo'],
                                'multivalued': True,
                                'name': 'gpsDateStamp',
                                'range': 'datetime',
                                'required': False,
                                'slot_uri': 'nexif:gpsDateStamp',
                                'title': 'gpsDateStamp'},
               'gpsDest': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                               'value': 'false'},
                                           'range_term': {'tag': 'range_term',
                                                          'value': 'http://www.w3.org/2003/01/geo/wgs84_pos#Point'}},
                           'description': 'Location of the destination. This '
                                          'property aggregates values of two other '
                                          'properties from the original exif '
                                          'specification. gpsDestLatitude (tag '
                                          'number 20) and gpsDestLongitude (tag '
                                          'number 22)',
                           'exact_mappings': ['legacy_nexif:gpsDest'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                           'is_a': 'geo',
                           'multivalued': True,
                           'name': 'gpsDest',
                           'range': 'Resource',
                           'required': False,
                           'slot_uri': 'nexif:gpsDest',
                           'title': 'gpsDest'},
               'gpsDestBearing': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsDestBearing'],
                                  'description': 'The bearing to the destination '
                                                 'point. The range of values is '
                                                 'from 0.00 to 359.99.\n'
                                                 'tagNumber: 24',
                                  'domain': 'Photo',
                                  'domain_of': ['Photo'],
                                  'exact_mappings': ['legacy_nexif:gpsDestBearing'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                  'is_a': 'gpsInfo',
                                  'multivalued': True,
                                  'name': 'gpsDestBearing',
                                  'range': 'string',
                                  'required': False,
                                  'slot_uri': 'nexif:gpsDestBearing',
                                  'title': 'gpsDestBearing'},
               'gpsDestBearingRef': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsDestBearingRef'],
                                     'description': 'Indicates the reference used '
                                                    'for giving the bearing to the '
                                                    "destination point. 'T' "
                                                    'denotes true direction and '
                                                    "'M' is magnetic direction.\n"
                                                    'tagNumber: 23',
                                     'domain': 'Photo',
                                     'domain_of': ['Photo'],
                                     'exact_mappings': ['legacy_nexif:gpsDestBearingRef'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                     'is_a': 'gpsInfo',
                                     'multivalued': True,
                                     'name': 'gpsDestBearingRef',
                                     'range': 'string',
                                     'required': False,
                                     'slot_uri': 'nexif:gpsDestBearingRef',
                                     'title': 'gpsDestBearingRef'},
               'gpsDestDistance': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsDestDistance'],
                                   'description': 'The distance to the destination '
                                                  'point.\n'
                                                  'tagNumber: 26',
                                   'domain': 'Photo',
                                   'domain_of': ['Photo'],
                                   'exact_mappings': ['legacy_nexif:gpsDestDistance'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                   'is_a': 'gpsInfo',
                                   'multivalued': True,
                                   'name': 'gpsDestDistance',
                                   'range': 'string',
                                   'required': False,
                                   'slot_uri': 'nexif:gpsDestDistance',
                                   'title': 'gpsDestDistance'},
               'gpsDestDistanceRef': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsDestDistanceRef'],
                                      'description': 'Indicates the unit used to '
                                                     'express the distance to the '
                                                     "destination point. 'K', 'M' "
                                                     "and 'N' represent "
                                                     'kilometers, miles and '
                                                     'knots.\n'
                                                     'tagNumber: 25',
                                      'domain': 'Photo',
                                      'domain_of': ['Photo'],
                                      'exact_mappings': ['legacy_nexif:gpsDestDistanceRef'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                      'is_a': 'gpsInfo',
                                      'multivalued': True,
                                      'name': 'gpsDestDistanceRef',
                                      'range': 'string',
                                      'required': False,
                                      'slot_uri': 'nexif:gpsDestDistanceRef',
                                      'title': 'gpsDestDistanceRef'},
               'gpsDestLatitudeRef': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsDestLatitudeRef'],
                                      'description': 'tagNumber: 19\n'
                                                     'Reference for latitude of '
                                                     'destination',
                                      'domain': 'Photo',
                                      'domain_of': ['Photo'],
                                      'exact_mappings': ['legacy_nexif:gpsDestLatitudeRef'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                      'is_a': 'gpsInfo',
                                      'multivalued': True,
                                      'name': 'gpsDestLatitudeRef',
                                      'range': 'string',
                                      'required': False,
                                      'slot_uri': 'nexif:gpsDestLatitudeRef',
                                      'title': 'gpsDestLatitudeRef'},
               'gpsDestLongitudeRef': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsDestLongitudeRef'],
                                       'description': 'Reference for longitude of '
                                                      'destination\n'
                                                      'tagNumber: 21',
                                       'domain': 'Photo',
                                       'domain_of': ['Photo'],
                                       'exact_mappings': ['legacy_nexif:gpsDestLongitudeRef'],
                                       'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                       'is_a': 'gpsInfo',
                                       'multivalued': True,
                                       'name': 'gpsDestLongitudeRef',
                                       'range': 'string',
                                       'required': False,
                                       'slot_uri': 'nexif:gpsDestLongitudeRef',
                                       'title': 'gpsDestLongitudeRef'},
               'gpsDifferential': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsDifferential'],
                                   'description': 'tagNumber: 30\n'
                                                  'Indicates whether differential '
                                                  'correction is applied to the '
                                                  'GPS receiver.',
                                   'domain': 'Photo',
                                   'domain_of': ['Photo'],
                                   'exact_mappings': ['legacy_nexif:gpsDifferential'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                   'is_a': 'gpsInfo',
                                   'multivalued': True,
                                   'name': 'gpsDifferential',
                                   'range': 'string',
                                   'required': False,
                                   'slot_uri': 'nexif:gpsDifferential',
                                   'title': 'gpsDifferential'},
               'gpsImgDirection': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsImgDirection'],
                                   'description': 'tagNumber: 17\n'
                                                  'The direction of the image when '
                                                  'it was captured. The range of '
                                                  'values is from 0.00 to 359.99.',
                                   'domain': 'Photo',
                                   'domain_of': ['Photo'],
                                   'exact_mappings': ['legacy_nexif:gpsImgDirection'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                   'is_a': 'gpsInfo',
                                   'multivalued': True,
                                   'name': 'gpsImgDirection',
                                   'range': 'string',
                                   'required': False,
                                   'slot_uri': 'nexif:gpsImgDirection',
                                   'title': 'gpsImgDirection'},
               'gpsImgDirectionRef': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsImgDirectionRef'],
                                      'description': 'tagNumber: 16\n'
                                                     'The reference for giving the '
                                                     'direction of the image when '
                                                     "it is captured. 'T' denotes "
                                                     "true direction and 'M' is "
                                                     'magnetic direction.',
                                      'domain': 'Photo',
                                      'domain_of': ['Photo'],
                                      'exact_mappings': ['legacy_nexif:gpsImgDirectionRef'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                      'is_a': 'gpsInfo',
                                      'multivalued': True,
                                      'name': 'gpsImgDirectionRef',
                                      'range': 'string',
                                      'required': False,
                                      'slot_uri': 'nexif:gpsImgDirectionRef',
                                      'title': 'gpsImgDirectionRef'},
               'gpsInfo': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsInfo'],
                           'description': 'An attribute relating to GPS '
                                          'information',
                           'domain': 'Photo',
                           'domain_of': ['Photo'],
                           'exact_mappings': ['legacy_nexif:gpsInfo'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                           'is_a': 'exifAttribute',
                           'multivalued': True,
                           'name': 'gpsInfo',
                           'range': 'string',
                           'required': False,
                           'slot_uri': 'nexif:gpsInfo',
                           'title': 'gpsInfo'},
               'gpsInfoIFDPointer': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsInfo_IFD_Pointer'],
                                     'description': 'A pointer to the GPS IFD, '
                                                    'which is a set of tags for '
                                                    'recording GPS information.\n'
                                                    'tagNumber: 34853',
                                     'domain': 'Photo',
                                     'domain_of': ['Photo'],
                                     'exact_mappings': ['legacy_nexif:gpsInfoIFDPointer'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                     'is_a': 'ifdPointer',
                                     'multivalued': True,
                                     'name': 'gpsInfoIFDPointer',
                                     'range': 'Photo',
                                     'required': False,
                                     'slot_uri': 'nexif:gpsInfoIFDPointer',
                                     'title': 'gpsInfoIFDPointer'},
               'gpsLatitudeRef': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsLatitudeRef'],
                                  'description': 'tagNumber: 1\n'
                                                 'Indicates whether the latitude '
                                                 'is north or south latitude. The '
                                                 "ASCII value 'N' indicates north "
                                                 "latitude, and 'S' is south "
                                                 'latitude.',
                                  'domain': 'Photo',
                                  'domain_of': ['Photo'],
                                  'exact_mappings': ['legacy_nexif:gpsLatitudeRef'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                  'is_a': 'gpsInfo',
                                  'multivalued': True,
                                  'name': 'gpsLatitudeRef',
                                  'range': 'string',
                                  'required': False,
                                  'slot_uri': 'nexif:gpsLatitudeRef',
                                  'title': 'gpsLatitudeRef'},
               'gpsLongitudeRef': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsLongitudeRef'],
                                   'description': 'tagNumber: 3\n'
                                                  'Indicates whether the longitude '
                                                  'is east or west longitude. '
                                                  "ASCII 'E' indicates east "
                                                  "longitude, and 'W' is west "
                                                  'longitude.',
                                   'domain': 'Photo',
                                   'domain_of': ['Photo'],
                                   'exact_mappings': ['legacy_nexif:gpsLongitudeRef'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                   'is_a': 'gpsInfo',
                                   'multivalued': True,
                                   'name': 'gpsLongitudeRef',
                                   'range': 'string',
                                   'required': False,
                                   'slot_uri': 'nexif:gpsLongitudeRef',
                                   'title': 'gpsLongitudeRef'},
               'gpsMapDatum': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsMapDatum'],
                               'description': 'The geodetic survey data used by '
                                              'the GPS receiver. If the survey '
                                              'data is restricted to Japan, the '
                                              "value of this tag is 'TOKYO' or "
                                              "'WGS-84'. If a GPS Info tag is "
                                              'recorded, it is strongly '
                                              'recommended that this tag be '
                                              'recorded.\n'
                                              'tagNumber: 18',
                               'domain': 'Photo',
                               'domain_of': ['Photo'],
                               'exact_mappings': ['legacy_nexif:gpsMapDatum'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                               'is_a': 'gpsInfo',
                               'multivalued': True,
                               'name': 'gpsMapDatum',
                               'range': 'string',
                               'required': False,
                               'slot_uri': 'nexif:gpsMapDatum',
                               'title': 'gpsMapDatum'},
               'gpsMeasureMode': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsMeasureMode'],
                                  'description': "The GPS measurement mode. '2' "
                                                 'means two-dimensional '
                                                 "measurement and '3' means "
                                                 'three-dimensional measurement is '
                                                 'in progress.\n'
                                                 'tagNumber: 10',
                                  'domain': 'Photo',
                                  'domain_of': ['Photo'],
                                  'exact_mappings': ['legacy_nexif:gpsMeasureMode'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                  'is_a': 'gpsInfo',
                                  'multivalued': True,
                                  'name': 'gpsMeasureMode',
                                  'range': 'string',
                                  'required': False,
                                  'slot_uri': 'nexif:gpsMeasureMode',
                                  'title': 'gpsMeasureMode'},
               'gpsProcessingMethod': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsProcessingMethod'],
                                       'description': 'tagNumber: 27\n'
                                                      'A character string '
                                                      'recording the name of the '
                                                      'method used for location '
                                                      'finding. The first byte '
                                                      'indicates the character '
                                                      'code used, and this is '
                                                      'followed by the name of the '
                                                      'method.',
                                       'domain': 'Photo',
                                       'domain_of': ['Photo'],
                                       'exact_mappings': ['legacy_nexif:gpsProcessingMethod'],
                                       'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                       'is_a': 'gpsInfo',
                                       'multivalued': True,
                                       'name': 'gpsProcessingMethod',
                                       'range': 'string',
                                       'required': False,
                                       'slot_uri': 'nexif:gpsProcessingMethod',
                                       'title': 'gpsProcessingMethod'},
               'gpsSatellites': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsSatellites'],
                                 'description': 'tagNumber: 8\n'
                                                'The GPS satellites used for '
                                                'measurements. This tag can be '
                                                'used to describe the number of '
                                                'satellites, their ID number, '
                                                'angle of elevation, azimuth, SNR '
                                                'and other information in ASCII '
                                                'notation. The format is not '
                                                'specified. If the GPS receiver is '
                                                'incapable of taking measurements, '
                                                'value of the tag shall be set to '
                                                'NULL.',
                                 'domain': 'Photo',
                                 'domain_of': ['Photo'],
                                 'exact_mappings': ['legacy_nexif:gpsSatellites'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                 'is_a': 'gpsInfo',
                                 'multivalued': True,
                                 'name': 'gpsSatellites',
                                 'range': 'string',
                                 'required': False,
                                 'slot_uri': 'nexif:gpsSatellites',
                                 'title': 'gpsSatellites'},
               'gpsSpeed': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsSpeed'],
                            'description': 'The speed of GPS receiver movement.\n'
                                           'tagNumber: 13',
                            'domain': 'Photo',
                            'domain_of': ['Photo'],
                            'exact_mappings': ['legacy_nexif:gpsSpeed'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                            'is_a': 'gpsInfo',
                            'multivalued': True,
                            'name': 'gpsSpeed',
                            'range': 'string',
                            'required': False,
                            'slot_uri': 'nexif:gpsSpeed',
                            'title': 'gpsSpeed'},
               'gpsSpeedRef': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsSpeedRef'],
                               'description': 'tagNumber: 12\n'
                                              'The unit used to express the GPS '
                                              "receiver speed of movement. 'K' 'M' "
                                              "and 'N' represents kilometers per "
                                              'hour, miles per hour, and knots.',
                               'domain': 'Photo',
                               'domain_of': ['Photo'],
                               'exact_mappings': ['legacy_nexif:gpsSpeedRef'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                               'is_a': 'gpsInfo',
                               'multivalued': True,
                               'name': 'gpsSpeedRef',
                               'range': 'string',
                               'required': False,
                               'slot_uri': 'nexif:gpsSpeedRef',
                               'title': 'gpsSpeedRef'},
               'gpsStatus': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsStatus'],
                             'description': 'tagNumber: 9\n'
                                            'The status of the GPS receiver when '
                                            "the image is recorded. 'A' means "
                                            "measurement is in progress, and 'V' "
                                            'means the measurement is '
                                            'Interoperability.',
                             'domain': 'Photo',
                             'domain_of': ['Photo'],
                             'exact_mappings': ['legacy_nexif:gpsStatus'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                             'is_a': 'gpsInfo',
                             'multivalued': True,
                             'name': 'gpsStatus',
                             'range': 'string',
                             'required': False,
                             'slot_uri': 'nexif:gpsStatus',
                             'title': 'gpsStatus'},
               'gpsTimeStamp': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsTimeStamp'],
                                'description': 'tagNumber: 7\n'
                                               'The time as UTC (Coordinated '
                                               'Universal Time). TimeStamp is '
                                               'expressed as three RATIONAL values '
                                               'giving the hour, minute, and '
                                               'second.',
                                'domain': 'Photo',
                                'domain_of': ['Photo'],
                                'exact_mappings': ['legacy_nexif:gpsTimeStamp'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                'is_a': 'gpsInfo',
                                'multivalued': True,
                                'name': 'gpsTimeStamp',
                                'range': 'string',
                                'required': False,
                                'slot_uri': 'nexif:gpsTimeStamp',
                                'title': 'gpsTimeStamp'},
               'gpsTrack': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsTrack'],
                            'description': 'The direction of GPS receiver '
                                           'movement. The range of values is from '
                                           '0.00 to 359.99.\n'
                                           'tagNumber: 15',
                            'domain': 'Photo',
                            'domain_of': ['Photo'],
                            'exact_mappings': ['legacy_nexif:gpsTrack'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                            'is_a': 'gpsInfo',
                            'multivalued': True,
                            'name': 'gpsTrack',
                            'range': 'string',
                            'required': False,
                            'slot_uri': 'nexif:gpsTrack',
                            'title': 'gpsTrack'},
               'gpsTrackRef': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsTrackRef'],
                               'description': 'tagNumber: 14\n'
                                              'The reference for giving the '
                                              'direction of GPS receiver movement. '
                                              "'T' denotes true direction and 'M' "
                                              'is magnetic direction.',
                               'domain': 'Photo',
                               'domain_of': ['Photo'],
                               'exact_mappings': ['legacy_nexif:gpsTrackRef'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                               'is_a': 'gpsInfo',
                               'multivalued': True,
                               'name': 'gpsTrackRef',
                               'range': 'string',
                               'required': False,
                               'slot_uri': 'nexif:gpsTrackRef',
                               'title': 'gpsTrackRef'},
               'gpsVersionID': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsVersionID'],
                                'description': 'The version of GPSInfoIFD. The '
                                               'version is given as 2.2.0.0. This '
                                               'tag is mandatory when GPSInfo tag '
                                               'is present.\n'
                                               'tagNumber: 0',
                                'domain': 'Photo',
                                'domain_of': ['Photo'],
                                'exact_mappings': ['legacy_nexif:gpsVersionID'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                'is_a': 'gpsInfo',
                                'mixins': ['versionInfo'],
                                'multivalued': True,
                                'name': 'gpsVersionID',
                                'range': 'string',
                                'required': False,
                                'slot_uri': 'nexif:gpsVersionID',
                                'title': 'gpsVersionID'},
               'height': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#height'],
                          'description': 'Height of an object',
                          'domain': 'Photo',
                          'domain_of': ['Photo'],
                          'exact_mappings': ['legacy_nexif:height'],
                          'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                          'is_a': 'length',
                          'multivalued': True,
                          'name': 'height',
                          'range': 'integer',
                          'required': False,
                          'slot_uri': 'nexif:height',
                          'title': 'height'},
               'ifdPointer': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#ifdPointer'],
                              'description': 'A tag that refers a child IFD',
                              'domain': 'Photo',
                              'domain_of': ['Photo'],
                              'exact_mappings': ['legacy_nexif:ifdPointer'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                              'is_a': 'exifAttribute',
                              'multivalued': True,
                              'name': 'ifdPointer',
                              'range': 'Photo',
                              'required': False,
                              'slot_uri': 'nexif:ifdPointer',
                              'title': 'ifdPointer'},
               'imageConfig': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#imageConfig'],
                               'description': 'An attribute relating to Image '
                                              'Configuration',
                               'domain': 'Photo',
                               'domain_of': ['Photo'],
                               'exact_mappings': ['legacy_nexif:imageConfig'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                               'is_a': 'exifAttribute',
                               'multivalued': True,
                               'name': 'imageConfig',
                               'range': 'string',
                               'required': False,
                               'slot_uri': 'nexif:imageConfig',
                               'title': 'imageConfig'},
               'imageDataCharacter': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#imageDataCharacter'],
                                      'description': 'An attribute relating to '
                                                     'image data characteristics',
                                      'domain': 'Photo',
                                      'domain_of': ['Photo'],
                                      'exact_mappings': ['legacy_nexif:imageDataCharacter'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                      'is_a': 'exifAttribute',
                                      'multivalued': True,
                                      'name': 'imageDataCharacter',
                                      'range': 'string',
                                      'required': False,
                                      'slot_uri': 'nexif:imageDataCharacter',
                                      'title': 'imageDataCharacter'},
               'imageDataStruct': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#imageDataStruct'],
                                   'description': 'An attribute relating to image '
                                                  'data structure',
                                   'domain': 'Photo',
                                   'domain_of': ['Photo'],
                                   'exact_mappings': ['legacy_nexif:imageDataStruct'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                   'is_a': 'exifAttribute',
                                   'multivalued': True,
                                   'name': 'imageDataStruct',
                                   'range': 'string',
                                   'required': False,
                                   'slot_uri': 'nexif:imageDataStruct',
                                   'title': 'imageDataStruct'},
               'imageDescription': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#imageDescription',
                                                       'https://w3id.org/semanticdesktop/nie#title'],
                                    'description': 'tagNumber: 270\n'
                                                   'A character string giving the '
                                                   'title of the image. It may be '
                                                   'a comment such as "1988 '
                                                   'company picnic" or the like. '
                                                   'Two-byte character codes '
                                                   'cannot be used. When a 2-byte '
                                                   'code is necessary, the Exif '
                                                   'Private tag UserComment is to '
                                                   'be used.',
                                    'domain': 'Photo',
                                    'domain_of': ['Photo'],
                                    'exact_mappings': ['legacy_nexif:imageDescription'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                    'is_a': 'exifAttribute',
                                    'multivalued': True,
                                    'name': 'imageDescription',
                                    'range': 'string',
                                    'required': False,
                                    'slot_uri': 'nexif:imageDescription',
                                    'title': 'imageDescription'},
               'imageLength': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#imageLength',
                                                  'https://w3id.org/semanticdesktop/nfo#height'],
                               'description': 'tagNumber: 257\n'
                                              'Image height. The number of rows of '
                                              'image data. In JPEG compressed data '
                                              'a JPEG marker is used.',
                               'domain': 'Photo',
                               'domain_of': ['Photo'],
                               'exact_mappings': ['legacy_nexif:imageLength'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                               'is_a': 'height',
                               'mixins': ['imageDataStruct'],
                               'multivalued': True,
                               'name': 'imageLength',
                               'range': 'integer',
                               'required': False,
                               'slot_uri': 'nexif:imageLength',
                               'title': 'imageLength'},
               'imageUniqueID': {'broad_mappings': ['http://purl.org/dc/elements/1.1/identifier',
                                                    'http://www.kanzaki.com/ns/exif#imageUniqueID',
                                                    'https://w3id.org/semanticdesktop/nie#identifier'],
                                 'description': 'An identifier assigned uniquely '
                                                'to each image. It is recorded as '
                                                'an ASCII string equivalent to '
                                                'hexadecimal notation and 128-bit '
                                                'fixed length.\n'
                                                'tagNumber: 42016',
                                 'domain': 'Photo',
                                 'domain_of': ['Photo'],
                                 'exact_mappings': ['legacy_nexif:imageUniqueID'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                 'is_a': 'exifAttribute',
                                 'multivalued': True,
                                 'name': 'imageUniqueID',
                                 'range': 'string',
                                 'required': False,
                                 'slot_uri': 'nexif:imageUniqueID',
                                 'title': 'imageUniqueID'},
               'imageWidth': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#imageWidth'],
                              'description': 'tagNumber: 256\n'
                                             'Image width. The number of columns '
                                             'of image data, equal to the number '
                                             'of pixels per row. In JPEG '
                                             'compressed data a JPEG marker is '
                                             'used instead of this tag.',
                              'domain': 'Photo',
                              'domain_of': ['Photo'],
                              'exact_mappings': ['legacy_nexif:imageWidth'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                              'is_a': 'imageDataStruct',
                              'mixins': ['width'],
                              'multivalued': True,
                              'name': 'imageWidth',
                              'range': 'integer',
                              'required': False,
                              'slot_uri': 'nexif:imageWidth',
                              'title': 'imageWidth'},
               'interopInfo': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#interopInfo'],
                               'description': 'An attribute relating to '
                                              'Interoperability. Tags stored in\n'
                                              'Interoperability IFD may be defined '
                                              'dependently to each '
                                              'Interoperability rule.',
                               'domain': 'Photo',
                               'domain_of': ['Photo'],
                               'exact_mappings': ['legacy_nexif:interopInfo'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                               'is_a': 'exifAttribute',
                               'multivalued': True,
                               'name': 'interopInfo',
                               'range': 'string',
                               'required': False,
                               'slot_uri': 'nexif:interopInfo',
                               'title': 'interopInfo'},
               'interoperabilityIFDPointer': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#interoperability_IFD_Pointer'],
                                              'description': 'A pointer to the '
                                                             'Interoperability '
                                                             'IFD, which is '
                                                             'composed of tags '
                                                             'storing the '
                                                             'information to '
                                                             'ensure the '
                                                             'Interoperability\n'
                                                             'tagNumber: 40965',
                                              'domain': 'Photo',
                                              'domain_of': ['Photo'],
                                              'exact_mappings': ['legacy_nexif:interoperabilityIFDPointer'],
                                              'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                              'is_a': 'ifdPointer',
                                              'multivalued': True,
                                              'name': 'interoperabilityIFDPointer',
                                              'range': 'Photo',
                                              'required': False,
                                              'slot_uri': 'nexif:interoperabilityIFDPointer',
                                              'title': 'interoperabilityIFDPointer'},
               'interoperabilityIndex': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#interoperabilityIndex'],
                                         'description': 'Indicates the '
                                                        'identification of the '
                                                        'Interoperability rule. '
                                                        "'R98' = conforming to R98 "
                                                        'file specification of '
                                                        'Recommended Exif '
                                                        'Interoperability Rules '
                                                        '(ExifR98) or to DCF basic '
                                                        'file stipulated by Design '
                                                        'Rule for Camera File '
                                                        "System. 'THM' = "
                                                        'conforming to DCF '
                                                        'thumbnail file stipulated '
                                                        'by Design rule for Camera '
                                                        'File System.\n'
                                                        'tagNumber: 1',
                                         'domain': 'Photo',
                                         'domain_of': ['Photo'],
                                         'exact_mappings': ['legacy_nexif:interoperabilityIndex'],
                                         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                         'is_a': 'interopInfo',
                                         'multivalued': True,
                                         'name': 'interoperabilityIndex',
                                         'range': 'string',
                                         'required': False,
                                         'slot_uri': 'nexif:interoperabilityIndex',
                                         'title': 'interoperabilityIndex'},
               'interoperabilityVersion': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#interoperabilityVersion'],
                                           'description': 'tagNumber: 2\n'
                                                          'Interoperability '
                                                          'Version',
                                           'domain': 'Photo',
                                           'domain_of': ['Photo'],
                                           'exact_mappings': ['legacy_nexif:interoperabilityVersion'],
                                           'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                           'is_a': 'interopInfo',
                                           'multivalued': True,
                                           'name': 'interoperabilityVersion',
                                           'range': 'string',
                                           'required': False,
                                           'slot_uri': 'nexif:interoperabilityVersion',
                                           'title': 'interoperabilityVersion'},
               'isoSpeedRatings': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#isoSpeedRatings'],
                                   'description': 'Indicates the ISO Speed and ISO '
                                                  'Latitude of the camera or input '
                                                  'device as specified in ISO '
                                                  '12232.\n'
                                                  'tagNumber: 34855',
                                   'domain': 'Photo',
                                   'domain_of': ['Photo'],
                                   'exact_mappings': ['legacy_nexif:isoSpeedRatings'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                   'is_a': 'pictTaking',
                                   'multivalued': True,
                                   'name': 'isoSpeedRatings',
                                   'range': 'integer',
                                   'required': False,
                                   'slot_uri': 'nexif:isoSpeedRatings',
                                   'title': 'isoSpeedRatings'},
               'jpegInterchangeFormat': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#jpegInterchangeFormat'],
                                         'description': 'tagNumber: 513\n'
                                                        'The offset to the start '
                                                        'byte (SOI) of JPEG '
                                                        'compressed thumbnail '
                                                        'data. This is not used '
                                                        'for primary image JPEG '
                                                        'data.',
                                         'domain': 'Photo',
                                         'domain_of': ['Photo'],
                                         'exact_mappings': ['legacy_nexif:jpegInterchangeFormat'],
                                         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                         'is_a': 'recOffset',
                                         'multivalued': True,
                                         'name': 'jpegInterchangeFormat',
                                         'range': 'integer',
                                         'required': False,
                                         'slot_uri': 'nexif:jpegInterchangeFormat',
                                         'title': 'jpegInterchangeFormat'},
               'jpegInterchangeFormatLength': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#jpegInterchangeFormatLength'],
                                               'description': 'The number of bytes '
                                                              'of JPEG compressed '
                                                              'thumbnail data. '
                                                              'This is not used '
                                                              'for primary image '
                                                              'JPEG data.\n'
                                                              'tagNumber: 514',
                                               'domain': 'Photo',
                                               'domain_of': ['Photo'],
                                               'exact_mappings': ['legacy_nexif:jpegInterchangeFormatLength'],
                                               'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                               'is_a': 'recOffset',
                                               'multivalued': True,
                                               'name': 'jpegInterchangeFormatLength',
                                               'range': 'integer',
                                               'required': False,
                                               'slot_uri': 'nexif:jpegInterchangeFormatLength',
                                               'title': 'jpegInterchangeFormatLength'},
               'length': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#length'],
                          'description': 'Length of an object. Could be a '
                                         'subProperty of other general schema.',
                          'domain': 'Photo',
                          'domain_of': ['Photo'],
                          'exact_mappings': ['legacy_nexif:length'],
                          'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                          'multivalued': True,
                          'name': 'length',
                          'range': 'string',
                          'required': False,
                          'slot_uri': 'nexif:length',
                          'title': 'length'},
               'lightSource': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#lightSource'],
                               'description': 'tagNumber: 37384\n'
                                              'Light source such as Daylight, '
                                              'Tungsten, Flash etc.',
                               'domain': 'Photo',
                               'domain_of': ['Photo'],
                               'exact_mappings': ['legacy_nexif:lightSource'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                               'is_a': 'pictTaking',
                               'multivalued': True,
                               'name': 'lightSource',
                               'range': 'string',
                               'required': False,
                               'slot_uri': 'nexif:lightSource',
                               'title': 'lightSource'},
               'make': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#make'],
                        'description': 'Manufacturer of image input equipment\n'
                                       'tagNumber: 271',
                        'domain': 'Photo',
                        'domain_of': ['Photo'],
                        'exact_mappings': ['legacy_nexif:make'],
                        'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                        'is_a': 'exifAttribute',
                        'multivalued': True,
                        'name': 'make',
                        'range': 'string',
                        'required': False,
                        'slot_uri': 'nexif:make',
                        'title': 'make'},
               'makerNote': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#makerNote'],
                             'description': 'Manufacturer notes\ntagNumber: 37500',
                             'domain': 'Photo',
                             'domain_of': ['Photo'],
                             'exact_mappings': ['legacy_nexif:makerNote'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                             'is_a': 'userInfo',
                             'multivalued': True,
                             'name': 'makerNote',
                             'range': 'string',
                             'required': False,
                             'slot_uri': 'nexif:makerNote',
                             'title': 'makerNote'},
               'maxApertureValue': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#maxApertureValue'],
                                    'description': 'tagNumber: 37381\n'
                                                   'The smallest F number of the '
                                                   'lens. The unit is the APEX '
                                                   'value. Ordinarily it is given '
                                                   'in the range of 00.00 to '
                                                   '99.99, but it is not limited '
                                                   'to this range.',
                                    'domain': 'Photo',
                                    'domain_of': ['Photo'],
                                    'exact_mappings': ['legacy_nexif:maxApertureValue'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                    'is_a': 'pictTaking',
                                    'multivalued': True,
                                    'name': 'maxApertureValue',
                                    'range': 'float',
                                    'required': False,
                                    'slot_uri': 'nexif:maxApertureValue',
                                    'title': 'maxApertureValue'},
               'meter': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#meter'],
                         'description': 'A length with unit of meter',
                         'domain': 'Photo',
                         'domain_of': ['Photo'],
                         'exact_mappings': ['legacy_nexif:meter'],
                         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                         'is_a': 'length',
                         'multivalued': True,
                         'name': 'meter',
                         'range': 'string',
                         'required': False,
                         'slot_uri': 'nexif:meter',
                         'title': 'meter'},
               'meteringMode': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#meteringMode'],
                                'description': 'Metering mode, such as '
                                               'CenterWeightedAverage, Spot, '
                                               'MultiSpot,Pattern, Partial etc.\n'
                                               'tagNumber: 37383',
                                'domain': 'Photo',
                                'domain_of': ['Photo'],
                                'exact_mappings': ['legacy_nexif:meteringMode'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                'is_a': 'pictTaking',
                                'multivalued': True,
                                'name': 'meteringMode',
                                'range': 'string',
                                'required': False,
                                'slot_uri': 'nexif:meteringMode',
                                'title': 'meteringMode'},
               'mm': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#mm'],
                      'description': 'A length with unit of mm',
                      'domain': 'Photo',
                      'domain_of': ['Photo'],
                      'exact_mappings': ['legacy_nexif:mm'],
                      'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                      'is_a': 'length',
                      'multivalued': True,
                      'name': 'mm',
                      'range': 'string',
                      'required': False,
                      'slot_uri': 'nexif:mm',
                      'title': 'mm'},
               'model': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#model'],
                         'description': 'tagNumber: 272\n'
                                        'Model of image input equipment',
                         'domain': 'Photo',
                         'domain_of': ['Photo'],
                         'exact_mappings': ['legacy_nexif:model'],
                         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                         'is_a': 'exifAttribute',
                         'multivalued': True,
                         'name': 'model',
                         'range': 'string',
                         'required': False,
                         'slot_uri': 'nexif:model',
                         'title': 'model'},
               'oecf': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#oecf'],
                        'description': 'tagNumber: 34856\n'
                                       'Indicates the Opto-Electric Conversion '
                                       'Function (OECF) specified in ISO 14524. '
                                       'OECF is the relationship between the '
                                       'camera optical input and the image values.',
                        'domain': 'Photo',
                        'domain_of': ['Photo'],
                        'exact_mappings': ['legacy_nexif:oecf'],
                        'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                        'is_a': 'pictTaking',
                        'multivalued': True,
                        'name': 'oecf',
                        'range': 'string',
                        'required': False,
                        'slot_uri': 'nexif:oecf',
                        'title': 'oecf'},
               'orientation': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#orientation'],
                               'description': 'The image orientation viewed in '
                                              'terms of rows and columns. As '
                                              'defined in the EXIF specification '
                                              'this is a number between 1 and 8.',
                               'domain': 'Photo',
                               'domain_of': ['Photo'],
                               'exact_mappings': ['legacy_nexif:orientation'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                               'is_a': 'imageDataStruct',
                               'multivalued': True,
                               'name': 'orientation',
                               'range': 'integer',
                               'required': False,
                               'slot_uri': 'nexif:orientation',
                               'title': 'orientation'},
               'photometricInterpretation': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#photometricInterpretation'],
                                             'description': 'Pixel composition. In '
                                                            'JPEG compressed data '
                                                            'a JPEG marker is used '
                                                            'instead of this tag.\n'
                                                            'tagNumber: 262',
                                             'domain': 'Photo',
                                             'domain_of': ['Photo'],
                                             'exact_mappings': ['legacy_nexif:photometricInterpretation'],
                                             'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                             'is_a': 'imageDataStruct',
                                             'multivalued': True,
                                             'name': 'photometricInterpretation',
                                             'range': 'string',
                                             'required': False,
                                             'slot_uri': 'nexif:photometricInterpretation',
                                             'title': 'photometricInterpretation'},
               'pictTaking': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#pictTaking'],
                              'description': 'An attribute relating to '
                                             'Picture-Taking Conditions',
                              'domain': 'Photo',
                              'domain_of': ['Photo'],
                              'exact_mappings': ['legacy_nexif:pictTaking'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                              'is_a': 'exifAttribute',
                              'multivalued': True,
                              'name': 'pictTaking',
                              'range': 'string',
                              'required': False,
                              'slot_uri': 'nexif:pictTaking',
                              'title': 'pictTaking'},
               'pimBrightness': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#pimBrightness'],
                                 'description': 'Brightness info for print image '
                                                'matching\n'
                                                'tagNumber: 10',
                                 'domain': 'Photo',
                                 'domain_of': ['Photo'],
                                 'exact_mappings': ['legacy_nexif:pimBrightness'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                 'is_a': 'pimInfo',
                                 'multivalued': True,
                                 'name': 'pimBrightness',
                                 'range': 'string',
                                 'required': False,
                                 'slot_uri': 'nexif:pimBrightness',
                                 'title': 'pimBrightness'},
               'pimColorBalance': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#pimColorBalance'],
                                   'description': 'tagNumber: 11\n'
                                                  'ColorBalance info for print '
                                                  'image matching',
                                   'domain': 'Photo',
                                   'domain_of': ['Photo'],
                                   'exact_mappings': ['legacy_nexif:pimColorBalance'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                   'is_a': 'pimInfo',
                                   'multivalued': True,
                                   'name': 'pimColorBalance',
                                   'range': 'string',
                                   'required': False,
                                   'slot_uri': 'nexif:pimColorBalance',
                                   'title': 'pimColorBalance'},
               'pimContrast': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#pimContrast'],
                               'description': 'tagNumber: 9\n'
                                              'Contrast info for print image '
                                              'matching',
                               'domain': 'Photo',
                               'domain_of': ['Photo'],
                               'exact_mappings': ['legacy_nexif:pimContrast'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                               'is_a': 'pimInfo',
                               'multivalued': True,
                               'name': 'pimContrast',
                               'range': 'string',
                               'required': False,
                               'slot_uri': 'nexif:pimContrast',
                               'title': 'pimContrast'},
               'pimInfo': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#pimInfo'],
                           'description': 'An attribute relating to print image '
                                          'matching',
                           'domain': 'Photo',
                           'domain_of': ['Photo'],
                           'exact_mappings': ['legacy_nexif:pimInfo'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                           'is_a': 'exifAttribute',
                           'multivalued': True,
                           'name': 'pimInfo',
                           'range': 'string',
                           'required': False,
                           'slot_uri': 'nexif:pimInfo',
                           'title': 'pimInfo'},
               'pimSaturation': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#pimSaturation'],
                                 'description': 'tagNumber: 12\n'
                                                'Saturation info for print image '
                                                'matching',
                                 'domain': 'Photo',
                                 'domain_of': ['Photo'],
                                 'exact_mappings': ['legacy_nexif:pimSaturation'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                 'is_a': 'pimInfo',
                                 'multivalued': True,
                                 'name': 'pimSaturation',
                                 'range': 'string',
                                 'required': False,
                                 'slot_uri': 'nexif:pimSaturation',
                                 'title': 'pimSaturation'},
               'pimSharpness': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#pimSharpness'],
                                'description': 'Sharpness info for print image '
                                               'matching\n'
                                               'tagNumber: 13',
                                'domain': 'Photo',
                                'domain_of': ['Photo'],
                                'exact_mappings': ['legacy_nexif:pimSharpness'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                'is_a': 'pimInfo',
                                'multivalued': True,
                                'name': 'pimSharpness',
                                'range': 'string',
                                'required': False,
                                'slot_uri': 'nexif:pimSharpness',
                                'title': 'pimSharpness'},
               'pixelXDimension': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#pixelXDimension'],
                                   'description': 'Information specific to '
                                                  'compressed data. When a '
                                                  'compressed file is recorded, '
                                                  'the valid width of the '
                                                  'meaningful image shall be '
                                                  'recorded in this tag, whether '
                                                  'or not there is padding data or '
                                                  'a restart marker. This tag '
                                                  'should not exist in an '
                                                  'uncompressed file.\n'
                                                  'tagNumber: 40962',
                                   'domain': 'Photo',
                                   'domain_of': ['Photo'],
                                   'exact_mappings': ['legacy_nexif:pixelXDimension'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                   'is_a': 'imageConfig',
                                   'mixins': ['width'],
                                   'multivalued': True,
                                   'name': 'pixelXDimension',
                                   'range': 'string',
                                   'required': False,
                                   'slot_uri': 'nexif:pixelXDimension',
                                   'title': 'pixelXDimension'},
               'pixelYDimension': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#pixelYDimension'],
                                   'description': 'Information specific to '
                                                  'compressed data. When a '
                                                  'compressed file is recorded, '
                                                  'the valid height of the '
                                                  'meaningful image shall be '
                                                  'recorded in this tag, whether '
                                                  'or not there is padding data or '
                                                  'a restart marker. This tag '
                                                  'should not exist in an '
                                                  'uncompressed file. Since data '
                                                  'padding is unnecessary in the '
                                                  'vertical direction, the number '
                                                  'of lines recorded in this valid '
                                                  'image height tag will in fact '
                                                  'be the same as that recorded in '
                                                  'the SOF.\n'
                                                  'tagNumber: 40963',
                                   'domain': 'Photo',
                                   'domain_of': ['Photo'],
                                   'exact_mappings': ['legacy_nexif:pixelYDimension'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                   'is_a': 'height',
                                   'mixins': ['imageConfig'],
                                   'multivalued': True,
                                   'name': 'pixelYDimension',
                                   'range': 'integer',
                                   'required': False,
                                   'slot_uri': 'nexif:pixelYDimension',
                                   'title': 'pixelYDimension'},
               'planarConfiguration': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#planarConfiguration'],
                                       'description': 'Indicates whether pixel '
                                                      'components are recorded in '
                                                      'chunky or planar format. In '
                                                      'JPEG compressed files a '
                                                      'JPEG marker is used instead '
                                                      'of this tag. If this field '
                                                      'does not exist, the TIFF '
                                                      'default of 1 (chunky) is '
                                                      'assumed.\n'
                                                      'tagNumber: 284',
                                       'domain': 'Photo',
                                       'domain_of': ['Photo'],
                                       'exact_mappings': ['legacy_nexif:planarConfiguration'],
                                       'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                       'is_a': 'imageDataStruct',
                                       'multivalued': True,
                                       'name': 'planarConfiguration',
                                       'range': 'string',
                                       'required': False,
                                       'slot_uri': 'nexif:planarConfiguration',
                                       'title': 'planarConfiguration'},
               'primaryChromaticities': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#primaryChromaticities'],
                                         'description': 'The chromaticity of the '
                                                        'three primary colors of '
                                                        'the image. Normally this '
                                                        'tag is not necessary, '
                                                        'since color space is '
                                                        'specified in the color '
                                                        'space information tag '
                                                        '(ColorSpace).\n'
                                                        'tagNumber: 319',
                                         'domain': 'Photo',
                                         'domain_of': ['Photo'],
                                         'exact_mappings': ['legacy_nexif:primaryChromaticities'],
                                         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                         'is_a': 'imageDataCharacter',
                                         'multivalued': True,
                                         'name': 'primaryChromaticities',
                                         'range': 'string',
                                         'required': False,
                                         'slot_uri': 'nexif:primaryChromaticities',
                                         'title': 'primaryChromaticities'},
               'printImageMatchingIFDPointer': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#printImageMatching_IFD_Pointer'],
                                                'description': 'tagNumber: 50341\n'
                                                               'A pointer to the '
                                                               'print image '
                                                               'matching IFD',
                                                'domain': 'Photo',
                                                'domain_of': ['Photo'],
                                                'exact_mappings': ['legacy_nexif:printImageMatchingIFDPointer'],
                                                'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                                'is_a': 'ifdPointer',
                                                'multivalued': True,
                                                'name': 'printImageMatchingIFDPointer',
                                                'range': 'Photo',
                                                'required': False,
                                                'slot_uri': 'nexif:printImageMatchingIFDPointer',
                                                'title': 'printImageMatchingIFDPointer'},
               'recOffset': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#recOffset'],
                             'description': 'An attribute relating to recording '
                                            'offset',
                             'domain': 'Photo',
                             'domain_of': ['Photo'],
                             'exact_mappings': ['legacy_nexif:recOffset'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                             'is_a': 'exifAttribute',
                             'multivalued': True,
                             'name': 'recOffset',
                             'range': 'integer',
                             'required': False,
                             'slot_uri': 'nexif:recOffset',
                             'title': 'recOffset'},
               'referenceBlackWhite': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#referenceBlackWhite'],
                                       'description': 'tagNumber: 532\n'
                                                      'The reference black point '
                                                      'value and reference white '
                                                      'point value. The color '
                                                      'space is declared in a '
                                                      'color space information '
                                                      'tag, with the default being '
                                                      'the value that gives the '
                                                      'optimal image '
                                                      'characteristics '
                                                      'Interoperability these '
                                                      'conditions.',
                                       'domain': 'Photo',
                                       'domain_of': ['Photo'],
                                       'exact_mappings': ['legacy_nexif:referenceBlackWhite'],
                                       'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                       'is_a': 'imageDataCharacter',
                                       'multivalued': True,
                                       'name': 'referenceBlackWhite',
                                       'range': 'string',
                                       'required': False,
                                       'slot_uri': 'nexif:referenceBlackWhite',
                                       'title': 'referenceBlackWhite'},
               'relatedFile': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#relatedFile'],
                               'description': 'Tag Relating to Related File '
                                              'Information',
                               'domain': 'Photo',
                               'domain_of': ['Photo'],
                               'exact_mappings': ['legacy_nexif:relatedFile'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                               'is_a': 'exifAttribute',
                               'multivalued': True,
                               'name': 'relatedFile',
                               'range': 'string',
                               'required': False,
                               'slot_uri': 'nexif:relatedFile',
                               'title': 'relatedFile'},
               'relatedImageFileFormat': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#relatedImageFileFormat'],
                                          'description': 'Related image file '
                                                         'format\n'
                                                         'tagNumber: 4096',
                                          'domain': 'Photo',
                                          'domain_of': ['Photo'],
                                          'exact_mappings': ['legacy_nexif:relatedImageFileFormat'],
                                          'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                          'is_a': 'interopInfo',
                                          'multivalued': True,
                                          'name': 'relatedImageFileFormat',
                                          'range': 'string',
                                          'required': False,
                                          'slot_uri': 'nexif:relatedImageFileFormat',
                                          'title': 'relatedImageFileFormat'},
               'relatedImageLength': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#relatedImageLength'],
                                      'description': 'Related image length\n'
                                                     'tagNumber: 4098',
                                      'domain': 'Photo',
                                      'domain_of': ['Photo'],
                                      'exact_mappings': ['legacy_nexif:relatedImageLength'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                      'is_a': 'height',
                                      'mixins': ['interopInfo'],
                                      'multivalued': True,
                                      'name': 'relatedImageLength',
                                      'range': 'integer',
                                      'required': False,
                                      'slot_uri': 'nexif:relatedImageLength',
                                      'title': 'relatedImageLength'},
               'relatedImageWidth': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#relatedImageWidth'],
                                     'description': 'tagNumber: 4097\n'
                                                    'Related image width',
                                     'domain': 'Photo',
                                     'domain_of': ['Photo'],
                                     'exact_mappings': ['legacy_nexif:relatedImageWidth'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                     'is_a': 'interopInfo',
                                     'mixins': ['width'],
                                     'multivalued': True,
                                     'name': 'relatedImageWidth',
                                     'range': 'string',
                                     'required': False,
                                     'slot_uri': 'nexif:relatedImageWidth',
                                     'title': 'relatedImageWidth'},
               'relatedSoundFile': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#relatedSoundFile'],
                                    'description': 'Related audio file\n'
                                                   'tagNumber: 40964',
                                    'domain': 'Photo',
                                    'domain_of': ['Photo'],
                                    'exact_mappings': ['legacy_nexif:relatedSoundFile'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                    'is_a': 'relatedFile',
                                    'multivalued': True,
                                    'name': 'relatedSoundFile',
                                    'range': 'string',
                                    'required': False,
                                    'slot_uri': 'nexif:relatedSoundFile',
                                    'title': 'relatedSoundFile'},
               'resolution': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#resolution'],
                              'description': 'a rational number representing a '
                                             'resolution. Could be a subProperty '
                                             'of other general schema.',
                              'domain': 'Photo',
                              'domain_of': ['Photo'],
                              'exact_mappings': ['legacy_nexif:resolution'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                              'multivalued': True,
                              'name': 'resolution',
                              'range': 'float',
                              'required': False,
                              'slot_uri': 'nexif:resolution',
                              'title': 'resolution'},
               'resolutionUnit': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#resolutionUnit'],
                                  'description': 'tagNumber: 296\n'
                                                 'The unit for measuring '
                                                 'XResolution and YResolution. The '
                                                 'same unit is used for both '
                                                 'XResolution and YResolution. If '
                                                 'the image resolution in unknown, '
                                                 '2 (inches) is designated.',
                                  'domain': 'Photo',
                                  'domain_of': ['Photo'],
                                  'exact_mappings': ['legacy_nexif:resolutionUnit'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                  'is_a': 'imageDataStruct',
                                  'multivalued': True,
                                  'name': 'resolutionUnit',
                                  'range': 'string',
                                  'required': False,
                                  'slot_uri': 'nexif:resolutionUnit',
                                  'title': 'resolutionUnit'},
               'rowsPerStrip': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#rowsPerStrip'],
                                'description': 'tagNumber: 278\n'
                                               'The number of rows per strip. This '
                                               'is the number of rows in the image '
                                               'of one strip when an image is '
                                               'divided into strips. With JPEG '
                                               'compressed data this designation '
                                               'is not needed and is omitted.',
                                'domain': 'Photo',
                                'domain_of': ['Photo'],
                                'exact_mappings': ['legacy_nexif:rowsPerStrip'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                'is_a': 'recOffset',
                                'multivalued': True,
                                'name': 'rowsPerStrip',
                                'range': 'integer',
                                'required': False,
                                'slot_uri': 'nexif:rowsPerStrip',
                                'title': 'rowsPerStrip'},
               'samplesPerPixel': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#samplesPerPixel'],
                                   'description': 'The number of components per '
                                                  'pixel. Since this standard '
                                                  'applies to RGB and YCbCr '
                                                  'images, the value set for this '
                                                  'tag is 3. In JPEG compressed '
                                                  'data a JPEG marker is used '
                                                  'instead of this tag.\n'
                                                  'tagNumber: 277',
                                   'domain': 'Photo',
                                   'domain_of': ['Photo'],
                                   'exact_mappings': ['legacy_nexif:samplesPerPixel'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                   'is_a': 'imageDataStruct',
                                   'multivalued': True,
                                   'name': 'samplesPerPixel',
                                   'range': 'integer',
                                   'required': False,
                                   'slot_uri': 'nexif:samplesPerPixel',
                                   'title': 'samplesPerPixel'},
               'saturation': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#saturation'],
                              'description': 'The direction of saturation '
                                             'processing applied by the camera '
                                             'when the image was shot.\n'
                                             'tagNumber: 41993',
                              'domain': 'Photo',
                              'domain_of': ['Photo'],
                              'exact_mappings': ['legacy_nexif:saturation'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                              'is_a': 'pictTaking',
                              'multivalued': True,
                              'name': 'saturation',
                              'range': 'string',
                              'required': False,
                              'slot_uri': 'nexif:saturation',
                              'title': 'saturation'},
               'sceneCaptureType': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#sceneCaptureType'],
                                    'description': 'tagNumber: 41990\n'
                                                   'The type of scene that was '
                                                   'shot. It can also be used to '
                                                   'record the mode in which the '
                                                   'image was shot, such as '
                                                   'Landscape, Portrait etc. Note '
                                                   'that this differs from the '
                                                   'scene type (SceneType) tag.',
                                    'domain': 'Photo',
                                    'domain_of': ['Photo'],
                                    'exact_mappings': ['legacy_nexif:sceneCaptureType'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                    'is_a': 'pictTaking',
                                    'multivalued': True,
                                    'name': 'sceneCaptureType',
                                    'range': 'string',
                                    'required': False,
                                    'slot_uri': 'nexif:sceneCaptureType',
                                    'title': 'sceneCaptureType'},
               'sceneType': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#sceneType'],
                             'description': 'tagNumber: 41729\n'
                                            'The type of scene. If a DSC recorded '
                                            'the image, this tag value shall '
                                            'always be set to 1, indicating that '
                                            'the image was directly photographed.',
                             'domain': 'Photo',
                             'domain_of': ['Photo'],
                             'exact_mappings': ['legacy_nexif:sceneType'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                             'is_a': 'pictTaking',
                             'multivalued': True,
                             'name': 'sceneType',
                             'range': 'string',
                             'required': False,
                             'slot_uri': 'nexif:sceneType',
                             'title': 'sceneType'},
               'seconds': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#seconds'],
                           'description': 'a mesurement of time length with unit '
                                          'of second',
                           'domain': 'Photo',
                           'domain_of': ['Photo'],
                           'exact_mappings': ['legacy_nexif:seconds'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                           'multivalued': True,
                           'name': 'seconds',
                           'range': 'string',
                           'required': False,
                           'slot_uri': 'nexif:seconds',
                           'title': 'seconds'},
               'sensingMethod': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#sensingMethod'],
                                 'description': 'tagNumber: 41495\n'
                                                'The image sensor type on the '
                                                'camera or input device, such as '
                                                'One-chip color area sensor etc.',
                                 'domain': 'Photo',
                                 'domain_of': ['Photo'],
                                 'exact_mappings': ['legacy_nexif:sensingMethod'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                 'is_a': 'pictTaking',
                                 'multivalued': True,
                                 'name': 'sensingMethod',
                                 'range': 'string',
                                 'required': False,
                                 'slot_uri': 'nexif:sensingMethod',
                                 'title': 'sensingMethod'},
               'sharpness': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#sharpness'],
                             'description': 'tagNumber: 41994\n'
                                            'The direction of sharpness processing '
                                            'applied by the camera when the image '
                                            'was shot.',
                             'domain': 'Photo',
                             'domain_of': ['Photo'],
                             'exact_mappings': ['legacy_nexif:sharpness'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                             'is_a': 'pictTaking',
                             'multivalued': True,
                             'name': 'sharpness',
                             'range': 'string',
                             'required': False,
                             'slot_uri': 'nexif:sharpness',
                             'title': 'sharpness'},
               'shutterSpeedValue': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#shutterSpeedValue'],
                                     'description': 'tagNumber: 37377\n'
                                                    'Shutter speed. The unit is '
                                                    'the APEX (Additive System of '
                                                    'Photographic Exposure) '
                                                    'setting',
                                     'domain': 'Photo',
                                     'domain_of': ['Photo'],
                                     'exact_mappings': ['legacy_nexif:shutterSpeedValue'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                     'is_a': 'pictTaking',
                                     'multivalued': True,
                                     'name': 'shutterSpeedValue',
                                     'range': 'float',
                                     'required': False,
                                     'slot_uri': 'nexif:shutterSpeedValue',
                                     'title': 'shutterSpeedValue'},
               'software': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#software'],
                            'description': 'tagNumber: 305\n'
                                           'The name and version of the software '
                                           'or firmware of the camera or image '
                                           'input device used to generate the '
                                           'image.',
                            'domain': 'Photo',
                            'domain_of': ['Photo'],
                            'exact_mappings': ['legacy_nexif:software'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                            'is_a': 'exifAttribute',
                            'multivalued': True,
                            'name': 'software',
                            'range': 'string',
                            'required': False,
                            'slot_uri': 'nexif:software',
                            'title': 'software'},
               'spatialFrequencyResponse': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#spatialFrequencyResponse'],
                                            'description': 'This tag records the '
                                                           'camera or input device '
                                                           'spatial frequency '
                                                           'table and SFR values '
                                                           'in the direction of '
                                                           'image width, image '
                                                           'height, and diagonal '
                                                           'direction, as '
                                                           'specified in ISO '
                                                           '12233.\n'
                                                           'tagNumber: 41484',
                                            'domain': 'Photo',
                                            'domain_of': ['Photo'],
                                            'exact_mappings': ['legacy_nexif:spatialFrequencyResponse'],
                                            'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                            'is_a': 'pictTaking',
                                            'multivalued': True,
                                            'name': 'spatialFrequencyResponse',
                                            'range': 'string',
                                            'required': False,
                                            'slot_uri': 'nexif:spatialFrequencyResponse',
                                            'title': 'spatialFrequencyResponse'},
               'spectralSensitivity': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#spectralSensitivity'],
                                       'description': 'Indicates the spectral '
                                                      'sensitivity of each channel '
                                                      'of the camera used. The tag '
                                                      'value is an ASCII string '
                                                      'compatible with the '
                                                      'standard developed by the '
                                                      'ASTM Technical committee.\n'
                                                      'tagNumber: 34852',
                                       'domain': 'Photo',
                                       'domain_of': ['Photo'],
                                       'exact_mappings': ['legacy_nexif:spectralSensitivity'],
                                       'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                       'is_a': 'pictTaking',
                                       'multivalued': True,
                                       'name': 'spectralSensitivity',
                                       'range': 'string',
                                       'required': False,
                                       'slot_uri': 'nexif:spectralSensitivity',
                                       'title': 'spectralSensitivity'},
               'stripByteCounts': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#stripByteCounts'],
                                   'description': 'tagNumber: 279\n'
                                                  'The total number of bytes in '
                                                  'each strip. With JPEG '
                                                  'compressed data this '
                                                  'designation is not needed and '
                                                  'is omitted.',
                                   'domain': 'Photo',
                                   'domain_of': ['Photo'],
                                   'exact_mappings': ['legacy_nexif:stripByteCounts'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                   'is_a': 'recOffset',
                                   'multivalued': True,
                                   'name': 'stripByteCounts',
                                   'range': 'string',
                                   'required': False,
                                   'slot_uri': 'nexif:stripByteCounts',
                                   'title': 'stripByteCounts'},
               'stripOffsets': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#stripOffsets'],
                                'description': 'For each strip, the byte offset of '
                                               'that strip. With JPEG compressed '
                                               'data this designation is not '
                                               'needed and is omitted.\n'
                                               'tagNumber: 273',
                                'domain': 'Photo',
                                'domain_of': ['Photo'],
                                'exact_mappings': ['legacy_nexif:stripOffsets'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                'is_a': 'recOffset',
                                'multivalued': True,
                                'name': 'stripOffsets',
                                'range': 'string',
                                'required': False,
                                'slot_uri': 'nexif:stripOffsets',
                                'title': 'stripOffsets'},
               'subSecTime': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#subSecTime'],
                              'description': 'tagNumber: 37520\n'
                                             'DateTime subseconds',
                              'domain': 'Photo',
                              'domain_of': ['Photo'],
                              'exact_mappings': ['legacy_nexif:subSecTime'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                              'is_a': 'dateAndOrTime',
                              'mixins': ['subsecond'],
                              'multivalued': True,
                              'name': 'subSecTime',
                              'range': 'string',
                              'required': False,
                              'slot_uri': 'nexif:subSecTime',
                              'title': 'subSecTime'},
               'subSecTimeDigitized': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#subSecTimeDigitized'],
                                       'description': 'tagNumber: 37522\n'
                                                      'DateTimeDigitized '
                                                      'subseconds',
                                       'domain': 'Photo',
                                       'domain_of': ['Photo'],
                                       'exact_mappings': ['legacy_nexif:subSecTimeDigitized'],
                                       'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                       'is_a': 'dateAndOrTime',
                                       'mixins': ['subsecond'],
                                       'multivalued': True,
                                       'name': 'subSecTimeDigitized',
                                       'range': 'string',
                                       'required': False,
                                       'slot_uri': 'nexif:subSecTimeDigitized',
                                       'title': 'subSecTimeDigitized'},
               'subSecTimeOriginal': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#subSecTimeOriginal'],
                                      'description': 'tagNumber: 37521\n'
                                                     'DateTimeOriginal subseconds',
                                      'domain': 'Photo',
                                      'domain_of': ['Photo'],
                                      'exact_mappings': ['legacy_nexif:subSecTimeOriginal'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                      'is_a': 'dateAndOrTime',
                                      'mixins': ['subsecond'],
                                      'multivalued': True,
                                      'name': 'subSecTimeOriginal',
                                      'range': 'string',
                                      'required': False,
                                      'slot_uri': 'nexif:subSecTimeOriginal',
                                      'title': 'subSecTimeOriginal'},
               'subjectArea': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#subjectArea'],
                               'description': 'tagNumber: 37396\n'
                                              'The location and area of the main '
                                              'subject in the overall scene.',
                               'domain': 'Photo',
                               'domain_of': ['Photo'],
                               'exact_mappings': ['legacy_nexif:subjectArea'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                               'is_a': 'pictTaking',
                               'multivalued': True,
                               'name': 'subjectArea',
                               'range': 'string',
                               'required': False,
                               'slot_uri': 'nexif:subjectArea',
                               'title': 'subjectArea'},
               'subjectDistance': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#subjectDistance'],
                                   'description': 'tagNumber: 37382\n'
                                                  'The distance to the subject, '
                                                  'given in meters. Note that if '
                                                  'the numerator of the recorded '
                                                  'value is FFFFFFFF.H, Infinity '
                                                  'shall be indicated; and if the '
                                                  'numerator is 0, Distance '
                                                  'unknown shall be indicated.',
                                   'domain': 'Photo',
                                   'domain_of': ['Photo'],
                                   'exact_mappings': ['legacy_nexif:subjectDistance'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                   'is_a': 'meter',
                                   'mixins': ['pictTaking'],
                                   'multivalued': True,
                                   'name': 'subjectDistance',
                                   'range': 'float',
                                   'required': False,
                                   'slot_uri': 'nexif:subjectDistance',
                                   'title': 'subjectDistance'},
               'subjectDistanceRange': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#subjectDistanceRange'],
                                        'description': 'The distance to the '
                                                       'subject, such as Macro, '
                                                       'Close View or Distant '
                                                       'View.\n'
                                                       'tagNumber: 41996',
                                        'domain': 'Photo',
                                        'domain_of': ['Photo'],
                                        'exact_mappings': ['legacy_nexif:subjectDistanceRange'],
                                        'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                        'is_a': 'pictTaking',
                                        'multivalued': True,
                                        'name': 'subjectDistanceRange',
                                        'range': 'string',
                                        'required': False,
                                        'slot_uri': 'nexif:subjectDistanceRange',
                                        'title': 'subjectDistanceRange'},
               'subjectLocation': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#subjectLocation'],
                                   'description': 'The location of the main '
                                                  'subject in the scene. The value '
                                                  'of this tag represents the '
                                                  'pixel at the center of the main '
                                                  'subject relative to the left '
                                                  'edge, prior to rotation '
                                                  'processing as per the Rotation '
                                                  'tag. The first value indicates '
                                                  'the X column number and second '
                                                  'indicates the Y row number.\n'
                                                  'tagNumber: 41492',
                                   'domain': 'Photo',
                                   'domain_of': ['Photo'],
                                   'exact_mappings': ['legacy_nexif:subjectLocation'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                   'is_a': 'pictTaking',
                                   'multivalued': True,
                                   'name': 'subjectLocation',
                                   'range': 'string',
                                   'required': False,
                                   'slot_uri': 'nexif:subjectLocation',
                                   'title': 'subjectLocation'},
               'subsecond': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                 'value': 'false'},
                                             'range_declared': {'tag': 'range_declared',
                                                                'value': 'false'}},
                             'description': 'The source gives no description.',
                             'exact_mappings': ['legacy_nexif:subsecond'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                             'multivalued': True,
                             'name': 'subsecond',
                             'range': 'Resource',
                             'required': False,
                             'slot_uri': 'nexif:subsecond',
                             'title': 'subsecond'},
               'subseconds': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#subseconds'],
                              'description': 'A tag used to record fractions of '
                                             'seconds for a date property',
                              'domain': 'Photo',
                              'domain_of': ['Photo'],
                              'exact_mappings': ['legacy_nexif:subseconds'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                              'multivalued': True,
                              'name': 'subseconds',
                              'range': 'string',
                              'required': False,
                              'slot_uri': 'nexif:subseconds',
                              'title': 'subseconds'},
               'tagNumber': {'broad_mappings': ['http://purl.org/dc/elements/1.1/identifier',
                                                'http://www.kanzaki.com/ns/exif#tag_number'],
                             'description': 'The Exif tag number (for this schema '
                                            'definition)',
                             'domain': 'Photo',
                             'domain_of': ['Photo'],
                             'exact_mappings': ['legacy_nexif:tagNumber'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                             'multivalued': True,
                             'name': 'tagNumber',
                             'range': 'string',
                             'required': False,
                             'slot_uri': 'nexif:tagNumber',
                             'title': 'tagNumber'},
               'tagid': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#tagid'],
                         'description': 'The Exif tag number with context prefix, '
                                        'such as IFD type or maker name (for this '
                                        'schema definition)',
                         'domain': 'Photo',
                         'domain_of': ['Photo'],
                         'exact_mappings': ['legacy_nexif:tagid'],
                         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                         'is_a': 'tagNumber',
                         'multivalued': True,
                         'name': 'tagid',
                         'range': 'string',
                         'required': False,
                         'slot_uri': 'nexif:tagid',
                         'title': 'tagid'},
               'transferFunction': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#transferFunction'],
                                    'description': 'tagNumber: 301\n'
                                                   'A transfer function for the '
                                                   'image, described in tabular '
                                                   'style. Normally this tag is '
                                                   'not necessary, since color '
                                                   'space is specified in the '
                                                   'color space information tag '
                                                   '(ColorSpace).',
                                    'domain': 'Photo',
                                    'domain_of': ['Photo'],
                                    'exact_mappings': ['legacy_nexif:transferFunction'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                    'is_a': 'imageDataCharacter',
                                    'multivalued': True,
                                    'name': 'transferFunction',
                                    'range': 'string',
                                    'required': False,
                                    'slot_uri': 'nexif:transferFunction',
                                    'title': 'transferFunction'},
               'unknown': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#_unknown'],
                           'description': 'An Exif tag whose meaning is not known',
                           'domain': 'Photo',
                           'domain_of': ['Photo'],
                           'exact_mappings': ['legacy_nexif:unknown'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                           'multivalued': True,
                           'name': 'unknown',
                           'range': 'string',
                           'required': False,
                           'slot_uri': 'nexif:unknown',
                           'title': 'unknown'},
               'userComment': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#userComment'],
                               'description': 'tagNumber: 37510\n'
                                              'A tag for Exif users to write '
                                              'keywords or comments on the image '
                                              'besides those in ImageDescription, '
                                              'and without the character code '
                                              'limitations of the ImageDescription '
                                              'tag. The character code used in the '
                                              'UserComment tag is identified based '
                                              'on an ID code in a fixed 8-byte '
                                              'area at the start of the tag data '
                                              'area.',
                               'domain': 'Photo',
                               'domain_of': ['Photo'],
                               'exact_mappings': ['legacy_nexif:userComment'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                               'is_a': 'userInfo',
                               'multivalued': True,
                               'name': 'userComment',
                               'range': 'string',
                               'required': False,
                               'slot_uri': 'nexif:userComment',
                               'title': 'userComment'},
               'userInfo': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#userInfo'],
                            'description': 'An attribute relating to User '
                                           'Information',
                            'domain': 'Photo',
                            'domain_of': ['Photo'],
                            'exact_mappings': ['legacy_nexif:userInfo'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                            'is_a': 'exifAttribute',
                            'multivalued': True,
                            'name': 'userInfo',
                            'range': 'string',
                            'required': False,
                            'slot_uri': 'nexif:userInfo',
                            'title': 'userInfo'},
               'versionInfo': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#versionInfo'],
                               'description': 'An attribute relating to Version',
                               'domain': 'Photo',
                               'domain_of': ['Photo'],
                               'exact_mappings': ['legacy_nexif:versionInfo'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                               'is_a': 'exifAttribute',
                               'multivalued': True,
                               'name': 'versionInfo',
                               'range': 'string',
                               'required': False,
                               'slot_uri': 'nexif:versionInfo',
                               'title': 'versionInfo'},
               'whiteBalance': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#whiteBalance'],
                                'description': 'tagNumber: 41987\n'
                                               'The white balance mode set when '
                                               'the image was shot.',
                                'domain': 'Photo',
                                'domain_of': ['Photo'],
                                'exact_mappings': ['legacy_nexif:whiteBalance'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                'is_a': 'pictTaking',
                                'multivalued': True,
                                'name': 'whiteBalance',
                                'range': 'string',
                                'required': False,
                                'slot_uri': 'nexif:whiteBalance',
                                'title': 'whiteBalance'},
               'whitePoint': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#whitePoint'],
                              'description': 'The chromaticity of the white point '
                                             'of the image. Normally this tag is '
                                             'not necessary, since color space is '
                                             'specified in the color space '
                                             'information tag (ColorSpace).\n'
                                             'tagNumber: 318',
                              'domain': 'Photo',
                              'domain_of': ['Photo'],
                              'exact_mappings': ['legacy_nexif:whitePoint'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                              'is_a': 'imageDataCharacter',
                              'multivalued': True,
                              'name': 'whitePoint',
                              'range': 'string',
                              'required': False,
                              'slot_uri': 'nexif:whitePoint',
                              'title': 'whitePoint'},
               'width': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#width'],
                         'description': 'Width of an object',
                         'domain': 'Photo',
                         'domain_of': ['Photo'],
                         'exact_mappings': ['legacy_nexif:width'],
                         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                         'is_a': 'length',
                         'multivalued': True,
                         'name': 'width',
                         'range': 'integer',
                         'required': False,
                         'slot_uri': 'nexif:width',
                         'title': 'width'},
               'xResolution': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#xResolution'],
                               'description': 'The number of pixels per '
                                              'ResolutionUnit in the ImageWidth '
                                              'direction. When the image '
                                              'resolution is unknown, 72 [dpi] is '
                                              'designated.\n'
                                              'tagNumber: 282',
                               'domain': 'Photo',
                               'domain_of': ['Photo'],
                               'exact_mappings': ['legacy_nexif:xResolution'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                               'is_a': 'imageDataStruct',
                               'mixins': ['resolution'],
                               'multivalued': True,
                               'name': 'xResolution',
                               'range': 'float',
                               'required': False,
                               'slot_uri': 'nexif:xResolution',
                               'title': 'xResolution'},
               'yCbCrCoefficients': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#yCbCrCoefficients'],
                                     'description': 'tagNumber: 529\n'
                                                    'The matrix coefficients for '
                                                    'transformation from RGB to '
                                                    'YCbCr image data.',
                                     'domain': 'Photo',
                                     'domain_of': ['Photo'],
                                     'exact_mappings': ['legacy_nexif:yCbCrCoefficients'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                     'is_a': 'imageDataCharacter',
                                     'multivalued': True,
                                     'name': 'yCbCrCoefficients',
                                     'range': 'string',
                                     'required': False,
                                     'slot_uri': 'nexif:yCbCrCoefficients',
                                     'title': 'yCbCrCoefficients'},
               'yCbCrPositioning': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#yCbCrPositioning'],
                                    'description': 'The position of chrominance '
                                                   'components in relation to the '
                                                   'luminance component. This '
                                                   'field is designated only for '
                                                   'JPEG compressed data or '
                                                   'uncompressed YCbCr data.\n'
                                                   'tagNumber: 531',
                                    'domain': 'Photo',
                                    'domain_of': ['Photo'],
                                    'exact_mappings': ['legacy_nexif:yCbCrPositioning'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                    'is_a': 'imageDataStruct',
                                    'multivalued': True,
                                    'name': 'yCbCrPositioning',
                                    'range': 'string',
                                    'required': False,
                                    'slot_uri': 'nexif:yCbCrPositioning',
                                    'title': 'yCbCrPositioning'},
               'yCbCrSubSampling': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#yCbCrSubSampling'],
                                    'description': 'The sampling ratio of '
                                                   'chrominance components in '
                                                   'relation to the luminance '
                                                   'component. In JPEG compressed '
                                                   'data a JPEG marker is used '
                                                   'instead of this tag.\n'
                                                   'tagNumber: 530',
                                    'domain': 'Photo',
                                    'domain_of': ['Photo'],
                                    'exact_mappings': ['legacy_nexif:yCbCrSubSampling'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                                    'is_a': 'imageDataStruct',
                                    'multivalued': True,
                                    'name': 'yCbCrSubSampling',
                                    'range': 'string',
                                    'required': False,
                                    'slot_uri': 'nexif:yCbCrSubSampling',
                                    'title': 'yCbCrSubSampling'},
               'yResolution': {'broad_mappings': ['http://www.kanzaki.com/ns/exif#yResolution'],
                               'description': 'tagNumber: 283\n'
                                              'The number of pixels per '
                                              'ResolutionUnit in the ImageLength '
                                              'direction. The same value as '
                                              'XResolution is designated.',
                               'domain': 'Photo',
                               'domain_of': ['Photo'],
                               'exact_mappings': ['legacy_nexif:yResolution'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nexif',
                               'is_a': 'imageDataStruct',
                               'mixins': ['resolution'],
                               'multivalued': True,
                               'name': 'yResolution',
                               'range': 'float',
                               'required': False,
                               'slot_uri': 'nexif:yResolution',
                               'title': 'yResolution'}},
     'source': 'https://sources.debian.org/data/main/s/shared-desktop-ontologies/0.11.0-1/nexif/nexif.trig.in',
     'source_file': 'src/semanticdesktop/schema/nexif.yaml',
     'title': 'NEXIF vocabulary',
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


class Photo(Resource):
    """
    A photo, an image captured using a camera, an EXIF Image File Directory. Implementation notes: use nie:copyright to store copyright notices.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['http://www.kanzaki.com/ns/exif#IFD',
                            'https://w3id.org/semanticdesktop/nfo#RasterImage'],
         'class_uri': 'nexif:Photo',
         'description': 'A photo, an image captured using a camera, an EXIF Image File '
                        'Directory. Implementation notes: use nie:copyright to store '
                        'copyright notices.',
         'exact_mappings': ['legacy_nexif:Photo'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'Resource',
         'name': 'Photo',
         'slots': ['apertureValue',
                   'artist',
                   'bitsPerSample',
                   'brightnessValue',
                   'cfaPattern',
                   'colorSpace',
                   'componentsConfiguration',
                   'compressedBitsPerPixel',
                   'compression',
                   'contrast',
                   'copyright',
                   'customRendered',
                   'datatype',
                   'date',
                   'dateAndOrTime',
                   'dateTime',
                   'dateTimeDigitized',
                   'dateTimeOriginal',
                   'deviceSettingDescription',
                   'digitalZoomRatio',
                   'exifAttribute',
                   'exifIFDPointer',
                   'exifVersion',
                   'exifdata',
                   'exposureBiasValue',
                   'exposureIndex',
                   'exposureMode',
                   'exposureProgram',
                   'exposureTime',
                   'fNumber',
                   'fileSource',
                   'flash',
                   'flashEnergy',
                   'flashpixVersion',
                   'focalLength',
                   'focalLengthIn35mmFilm',
                   'focalPlaneResolutionUnit',
                   'focalPlaneXResolution',
                   'focalPlaneYResolution',
                   'gainControl',
                   'geo',
                   'gps',
                   'gpsAltitudeRef',
                   'gpsAreaInformation',
                   'gpsDOP',
                   'gpsDateStamp',
                   'gpsDestBearing',
                   'gpsDestBearingRef',
                   'gpsDestDistance',
                   'gpsDestDistanceRef',
                   'gpsDestLatitudeRef',
                   'gpsDestLongitudeRef',
                   'gpsDifferential',
                   'gpsImgDirection',
                   'gpsImgDirectionRef',
                   'gpsInfo',
                   'gpsInfoIFDPointer',
                   'gpsLatitudeRef',
                   'gpsLongitudeRef',
                   'gpsMapDatum',
                   'gpsMeasureMode',
                   'gpsProcessingMethod',
                   'gpsSatellites',
                   'gpsSpeed',
                   'gpsSpeedRef',
                   'gpsStatus',
                   'gpsTimeStamp',
                   'gpsTrack',
                   'gpsTrackRef',
                   'gpsVersionID',
                   'height',
                   'ifdPointer',
                   'imageConfig',
                   'imageDataCharacter',
                   'imageDataStruct',
                   'imageDescription',
                   'imageLength',
                   'imageUniqueID',
                   'imageWidth',
                   'interopInfo',
                   'interoperabilityIFDPointer',
                   'interoperabilityIndex',
                   'interoperabilityVersion',
                   'isoSpeedRatings',
                   'jpegInterchangeFormat',
                   'jpegInterchangeFormatLength',
                   'length',
                   'lightSource',
                   'make',
                   'makerNote',
                   'maxApertureValue',
                   'meter',
                   'meteringMode',
                   'mm',
                   'model',
                   'oecf',
                   'orientation',
                   'photometricInterpretation',
                   'pictTaking',
                   'pimBrightness',
                   'pimColorBalance',
                   'pimContrast',
                   'pimInfo',
                   'pimSaturation',
                   'pimSharpness',
                   'pixelXDimension',
                   'pixelYDimension',
                   'planarConfiguration',
                   'primaryChromaticities',
                   'printImageMatchingIFDPointer',
                   'recOffset',
                   'referenceBlackWhite',
                   'relatedFile',
                   'relatedImageFileFormat',
                   'relatedImageLength',
                   'relatedImageWidth',
                   'relatedSoundFile',
                   'resolution',
                   'resolutionUnit',
                   'rowsPerStrip',
                   'samplesPerPixel',
                   'saturation',
                   'sceneCaptureType',
                   'sceneType',
                   'seconds',
                   'sensingMethod',
                   'sharpness',
                   'shutterSpeedValue',
                   'software',
                   'spatialFrequencyResponse',
                   'spectralSensitivity',
                   'stripByteCounts',
                   'stripOffsets',
                   'subSecTime',
                   'subSecTimeDigitized',
                   'subSecTimeOriginal',
                   'subjectArea',
                   'subjectDistance',
                   'subjectDistanceRange',
                   'subjectLocation',
                   'subseconds',
                   'tagNumber',
                   'tagid',
                   'transferFunction',
                   'unknown',
                   'userComment',
                   'userInfo',
                   'versionInfo',
                   'whiteBalance',
                   'whitePoint',
                   'width',
                   'xResolution',
                   'yCbCrCoefficients',
                   'yCbCrPositioning',
                   'yCbCrSubSampling',
                   'yResolution'],
         'title': 'Photo'})

    apertureValue: Optional[list[float]] = Field(default=None, title="apertureValue", description="""tagNumber: 37378
The lens aperture. The unit is the APEX value.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#apertureValue'],
         'description': 'tagNumber: 37378\n'
                        'The lens aperture. The unit is the APEX value.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:apertureValue'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'apertureValue',
         'owner': 'Photo',
         'range': 'float',
         'required': False,
         'slot_uri': 'nexif:apertureValue',
         'title': 'apertureValue'} })
    artist: Optional[list[str]] = Field(default=None, title="artist", description="""tagNumber: 315
Person who created the image""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'broad_mappings': ['http://www.kanzaki.com/ns/exif#artist',
                            'https://w3id.org/semanticdesktop/nco#creator'],
         'description': 'tagNumber: 315\nPerson who created the image',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:artist'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'exifAttribute',
         'multivalued': True,
         'name': 'artist',
         'owner': 'Photo',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nexif:artist',
         'title': 'artist'} })
    bitsPerSample: Optional[list[str]] = Field(default=None, title="bitsPerSample", description="""tagNumber: 258
The number of bits per image component. In this standard each component of the image is 8 bits, so the value for this tag is 8. See also SamplesPerPixel. In JPEG compressed data a JPEG marker is used instead of this tag.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#bitsPerSample'],
         'description': 'tagNumber: 258\n'
                        'The number of bits per image component. In this standard each '
                        'component of the image is 8 bits, so the value for this tag '
                        'is 8. See also SamplesPerPixel. In JPEG compressed data a '
                        'JPEG marker is used instead of this tag.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:bitsPerSample'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'imageDataStruct',
         'mixins': ['resolution'],
         'multivalued': True,
         'name': 'bitsPerSample',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:bitsPerSample',
         'title': 'bitsPerSample'} })
    brightnessValue: Optional[list[float]] = Field(default=None, title="brightnessValue", description="""tagNumber: 37379
The value of brightness. The unit is the APEX value. Ordinarily it is given in the range of -99.99 to 99.99. Note that if the numerator of the recorded value is FFFFFFFF.H, Unknown shall be indicated.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#brightnessValue'],
         'description': 'tagNumber: 37379\n'
                        'The value of brightness. The unit is the APEX value. '
                        'Ordinarily it is given in the range of -99.99 to 99.99. Note '
                        'that if the numerator of the recorded value is FFFFFFFF.H, '
                        'Unknown shall be indicated.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:brightnessValue'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'brightnessValue',
         'owner': 'Photo',
         'range': 'float',
         'required': False,
         'slot_uri': 'nexif:brightnessValue',
         'title': 'brightnessValue'} })
    cfaPattern: Optional[list[str]] = Field(default=None, title="cfaPattern", description="""tagNumber: 41730
The color filter array (CFA) geometric pattern of the image sensor when a one-chip color area sensor is used. It does not apply to all sensing methods.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#cfaPattern'],
         'description': 'tagNumber: 41730\n'
                        'The color filter array (CFA) geometric pattern of the image '
                        'sensor when a one-chip color area sensor is used. It does not '
                        'apply to all sensing methods.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:cfaPattern'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'cfaPattern',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:cfaPattern',
         'title': 'cfaPattern'} })
    colorSpace: Optional[list[str]] = Field(default=None, title="colorSpace", description="""tagNumber: 40961
The color space information tag (ColorSpace) is always recorded as the color space specifier. Normally sRGB (=1) is used to define the color space based on the PC monitor conditions and environment.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#colorSpace'],
         'description': 'tagNumber: 40961\n'
                        'The color space information tag (ColorSpace) is always '
                        'recorded as the color space specifier. Normally sRGB (=1) is '
                        'used to define the color space based on the PC monitor '
                        'conditions and environment.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:colorSpace'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'imageDataCharacter',
         'multivalued': True,
         'name': 'colorSpace',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:colorSpace',
         'title': 'colorSpace'} })
    componentsConfiguration: Optional[list[str]] = Field(default=None, title="componentsConfiguration", description="""Information specific to compressed data. The channels of each component are arranged in order from the 1st component to the 4th. For uncompressed data the data arrangement is given in the PhotometricInterpretation tag. However, since PhotometricInterpretation can only express the order of Y,Cb and Cr, this tag is provided for cases when compressed data uses components other than Y, Cb, and Cr and to enable support of other sequences.
tagNumber: 37121""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#componentsConfiguration'],
         'description': 'Information specific to compressed data. The channels of each '
                        'component are arranged in order from the 1st component to the '
                        '4th. For uncompressed data the data arrangement is given in '
                        'the PhotometricInterpretation tag. However, since '
                        'PhotometricInterpretation can only express the order of Y,Cb '
                        'and Cr, this tag is provided for cases when compressed data '
                        'uses components other than Y, Cb, and Cr and to enable '
                        'support of other sequences.\n'
                        'tagNumber: 37121',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:componentsConfiguration'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'imageConfig',
         'multivalued': True,
         'name': 'componentsConfiguration',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:componentsConfiguration',
         'title': 'componentsConfiguration'} })
    compressedBitsPerPixel: Optional[list[str]] = Field(default=None, title="compressedBitsPerPixel", description="""tagNumber: 37122
Information specific to compressed data. The compression mode used for a compressed image is indicated in unit bits per pixel.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#compressedBitsPerPixel'],
         'description': 'tagNumber: 37122\n'
                        'Information specific to compressed data. The compression mode '
                        'used for a compressed image is indicated in unit bits per '
                        'pixel.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:compressedBitsPerPixel'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'imageConfig',
         'multivalued': True,
         'name': 'compressedBitsPerPixel',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:compressedBitsPerPixel',
         'title': 'compressedBitsPerPixel'} })
    compression: Optional[list[str]] = Field(default=None, title="compression", description="""The compression scheme used for the image data. When a primary image is JPEG compressed, this designation is not necessary and is omitted. When thumbnails use JPEG compression, this tag value is set to 6.
tagNumber: 259""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#compression'],
         'description': 'The compression scheme used for the image data. When a '
                        'primary image is JPEG compressed, this designation is not '
                        'necessary and is omitted. When thumbnails use JPEG '
                        'compression, this tag value is set to 6.\n'
                        'tagNumber: 259',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:compression'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'imageDataStruct',
         'multivalued': True,
         'name': 'compression',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:compression',
         'title': 'compression'} })
    contrast: Optional[list[str]] = Field(default=None, title="contrast", description="""tagNumber: 41992
The direction of contrast processing applied by the camera when the image was shot.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#contrast'],
         'description': 'tagNumber: 41992\n'
                        'The direction of contrast processing applied by the camera '
                        'when the image was shot.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:contrast'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'contrast',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:contrast',
         'title': 'contrast'} })
    copyright: Optional[list[str]] = Field(default=None, title="copyright", description="""tagNumber: 33432
Copyright information. In this standard the tag is used to indicate both the photographer and editor copyrights. It is the copyright notice of the person or organization claiming rights to the image. Deprecated in favor of the more generic nie:copyright.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/rights',
                            'http://www.kanzaki.com/ns/exif#copyright',
                            'https://w3id.org/semanticdesktop/nie#copyright'],
         'deprecated': 'The source marks this term as deprecated.',
         'description': 'tagNumber: 33432\n'
                        'Copyright information. In this standard the tag is used to '
                        'indicate both the photographer and editor copyrights. It is '
                        'the copyright notice of the person or organization claiming '
                        'rights to the image. Deprecated in favor of the more generic '
                        'nie:copyright.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:copyright'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'exifAttribute',
         'multivalued': True,
         'name': 'copyright',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:copyright',
         'title': 'copyright'} })
    customRendered: Optional[list[str]] = Field(default=None, title="customRendered", description="""The use of special processing on image data, such as rendering geared to output. When special processing is performed, the reader is expected to disable or minimize any further processing.
tagNumber: 41985""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#customRendered'],
         'description': 'The use of special processing on image data, such as '
                        'rendering geared to output. When special processing is '
                        'performed, the reader is expected to disable or minimize any '
                        'further processing.\n'
                        'tagNumber: 41985',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:customRendered'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'customRendered',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:customRendered',
         'title': 'customRendered'} })
    datatype: Optional[list[str]] = Field(default=None, title="datatype", description="""The Exif field data type, such as ascii, byte, short etc.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/type',
                            'http://www.kanzaki.com/ns/exif#datatype'],
         'description': 'The Exif field data type, such as ascii, byte, short etc.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:datatype'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'multivalued': True,
         'name': 'datatype',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:datatype',
         'title': 'datatype'} })
    date: Optional[list[datetime ]] = Field(default=None, title="date", description="""a date information. Usually saved as YYYY:MM:DD (HH:MM:SS) format in Exif data, but represented here as W3C-DTF format""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/date',
                            'http://www.kanzaki.com/ns/exif#date'],
         'description': 'a date information. Usually saved as YYYY:MM:DD (HH:MM:SS) '
                        'format in Exif data, but represented here as W3C-DTF format',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:date'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'multivalued': True,
         'name': 'date',
         'owner': 'Photo',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nexif:date',
         'title': 'date'} })
    dateAndOrTime: Optional[list[str]] = Field(default=None, title="dateAndOrTime", description="""An attribute relating to Date and/or Time""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#dateAndOrTime'],
         'description': 'An attribute relating to Date and/or Time',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:dateAndOrTime'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'exifAttribute',
         'multivalued': True,
         'name': 'dateAndOrTime',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:dateAndOrTime',
         'title': 'dateAndOrTime'} })
    dateTime: Optional[list[datetime ]] = Field(default=None, title="dateTime", description="""The date and time of image creation. In this standard it is the date and time the file was changed.
tagNumber: 306""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#dateTime',
                            'https://w3id.org/semanticdesktop/nie#lastModified'],
         'description': 'The date and time of image creation. In this standard it is '
                        'the date and time the file was changed.\n'
                        'tagNumber: 306',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:dateTime'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'date',
         'mixins': ['exifAttribute'],
         'multivalued': True,
         'name': 'dateTime',
         'owner': 'Photo',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nexif:dateTime',
         'title': 'dateTime'} })
    dateTimeDigitized: Optional[list[datetime ]] = Field(default=None, title="dateTimeDigitized", description="""The date and time when the image was stored as digital data. If, for example, an image was captured by DSC and at the same time the file was recorded, then the DateTimeOriginal and DateTimeDigitized will have the same contents.
tagNumber: 36868""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#dateTimeDigitized'],
         'description': 'The date and time when the image was stored as digital data. '
                        'If, for example, an image was captured by DSC and at the same '
                        'time the file was recorded, then the DateTimeOriginal and '
                        'DateTimeDigitized will have the same contents.\n'
                        'tagNumber: 36868',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:dateTimeDigitized'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'date',
         'mixins': ['dateAndOrTime'],
         'multivalued': True,
         'name': 'dateTimeDigitized',
         'owner': 'Photo',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nexif:dateTimeDigitized',
         'title': 'dateTimeDigitized'} })
    dateTimeOriginal: Optional[list[datetime ]] = Field(default=None, title="dateTimeOriginal", description="""tagNumber: 36867
The date and time when the original image data was generated. For a DSC the date and time the picture was taken are recorded.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#dateTimeOriginal'],
         'description': 'tagNumber: 36867\n'
                        'The date and time when the original image data was generated. '
                        'For a DSC the date and time the picture was taken are '
                        'recorded.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:dateTimeOriginal'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'date',
         'mixins': ['dateAndOrTime'],
         'multivalued': True,
         'name': 'dateTimeOriginal',
         'owner': 'Photo',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nexif:dateTimeOriginal',
         'title': 'dateTimeOriginal'} })
    deviceSettingDescription: Optional[list[str]] = Field(default=None, title="deviceSettingDescription", description="""tagNumber: 41995
Information on the picture-taking conditions of a particular camera model. The tag is used only to indicate the picture-taking conditions in the reader.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#deviceSettingDescription'],
         'description': 'tagNumber: 41995\n'
                        'Information on the picture-taking conditions of a particular '
                        'camera model. The tag is used only to indicate the '
                        'picture-taking conditions in the reader.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:deviceSettingDescription'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'deviceSettingDescription',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:deviceSettingDescription',
         'title': 'deviceSettingDescription'} })
    digitalZoomRatio: Optional[list[float]] = Field(default=None, title="digitalZoomRatio", description="""tagNumber: 41988
The digital zoom ratio when the image was shot. If the numerator of the recorded value is 0, this indicates that digital zoom was not used.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#digitalZoomRatio'],
         'description': 'tagNumber: 41988\n'
                        'The digital zoom ratio when the image was shot. If the '
                        'numerator of the recorded value is 0, this indicates that '
                        'digital zoom was not used.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:digitalZoomRatio'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'digitalZoomRatio',
         'owner': 'Photo',
         'range': 'float',
         'required': False,
         'slot_uri': 'nexif:digitalZoomRatio',
         'title': 'digitalZoomRatio'} })
    exifAttribute: Optional[list[str]] = Field(default=None, title="exifAttribute", description="""A property that connects an IFD (or other resource) to one of its entries (Exif attribute). Super property which integrates all Exif tags. Domain definition dropped so that this vocabulary can be used to describe not only Exif IFD, but also general image.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#exifAttribute'],
         'description': 'A property that connects an IFD (or other resource) to one of '
                        'its entries (Exif attribute). Super property which integrates '
                        'all Exif tags. Domain definition dropped so that this '
                        'vocabulary can be used to describe not only Exif IFD, but '
                        'also general image.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:exifAttribute'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'multivalued': True,
         'name': 'exifAttribute',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:exifAttribute',
         'title': 'exifAttribute'} })
    exifIFDPointer: Optional[list[str]] = Field(default=None, title="exifIFDPointer", description="""tagNumber: 34665
A pointer to the Exif IFD, which is a set of tags for recording Exif-specific attribute information.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#exif_IFD_Pointer'],
         'description': 'tagNumber: 34665\n'
                        'A pointer to the Exif IFD, which is a set of tags for '
                        'recording Exif-specific attribute information.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:exifIFDPointer'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'ifdPointer',
         'multivalued': True,
         'name': 'exifIFDPointer',
         'owner': 'Photo',
         'range': 'Photo',
         'required': False,
         'slot_uri': 'nexif:exifIFDPointer',
         'title': 'exifIFDPointer'} })
    exifVersion: Optional[list[str]] = Field(default=None, title="exifVersion", description="""tagNumber: 36864
Exif Version""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#exifVersion'],
         'description': 'tagNumber: 36864\nExif Version',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:exifVersion'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'versionInfo',
         'multivalued': True,
         'name': 'exifVersion',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:exifVersion',
         'title': 'exifVersion'} })
    exifdata: Optional[list[str]] = Field(default=None, title="exifdata", description="""An Exif IFD data entry""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#exifdata'],
         'description': 'An Exif IFD data entry',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:exifdata'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'multivalued': True,
         'name': 'exifdata',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:exifdata',
         'title': 'exifdata'} })
    exposureBiasValue: Optional[list[float]] = Field(default=None, title="exposureBiasValue", description="""tagNumber: 37380
The exposure bias. The unit is the APEX value. Ordinarily it is given in the range of -99.99 to 99.99.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#exposureBiasValue'],
         'description': 'tagNumber: 37380\n'
                        'The exposure bias. The unit is the APEX value. Ordinarily it '
                        'is given in the range of -99.99 to 99.99.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:exposureBiasValue'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'exposureBiasValue',
         'owner': 'Photo',
         'range': 'float',
         'required': False,
         'slot_uri': 'nexif:exposureBiasValue',
         'title': 'exposureBiasValue'} })
    exposureIndex: Optional[list[float]] = Field(default=None, title="exposureIndex", description="""The exposure index selected on the camera or input device at the time the image is captured.
tagNumber: 41493""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#exposureIndex'],
         'description': 'The exposure index selected on the camera or input device at '
                        'the time the image is captured.\n'
                        'tagNumber: 41493',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:exposureIndex'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'exposureIndex',
         'owner': 'Photo',
         'range': 'float',
         'required': False,
         'slot_uri': 'nexif:exposureIndex',
         'title': 'exposureIndex'} })
    exposureMode: Optional[list[str]] = Field(default=None, title="exposureMode", description="""tagNumber: 41986
the exposure mode set when the image was shot. In auto-bracketing mode, the camera shoots a series of frames of the same scene at different exposure settings.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#exposureMode'],
         'description': 'tagNumber: 41986\n'
                        'the exposure mode set when the image was shot. In '
                        'auto-bracketing mode, the camera shoots a series of frames of '
                        'the same scene at different exposure settings.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:exposureMode'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'exposureMode',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:exposureMode',
         'title': 'exposureMode'} })
    exposureProgram: Optional[list[str]] = Field(default=None, title="exposureProgram", description="""tagNumber: 34850
The class of the program used by the camera to set exposure when the picture is taken.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#exposureProgram'],
         'description': 'tagNumber: 34850\n'
                        'The class of the program used by the camera to set exposure '
                        'when the picture is taken.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:exposureProgram'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'exposureProgram',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:exposureProgram',
         'title': 'exposureProgram'} })
    exposureTime: Optional[list[float]] = Field(default=None, title="exposureTime", description="""tagNumber: 33434
Exposure time, given in seconds (sec).""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#exposureTime'],
         'description': 'tagNumber: 33434\nExposure time, given in seconds (sec).',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:exposureTime'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'mixins': ['seconds'],
         'multivalued': True,
         'name': 'exposureTime',
         'owner': 'Photo',
         'range': 'float',
         'required': False,
         'slot_uri': 'nexif:exposureTime',
         'title': 'exposureTime'} })
    fNumber: Optional[list[float]] = Field(default=None, title="fNumber", description="""tagNumber: 33437
F number""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#fNumber'],
         'description': 'tagNumber: 33437\nF number',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:fNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'fNumber',
         'owner': 'Photo',
         'range': 'float',
         'required': False,
         'slot_uri': 'nexif:fNumber',
         'title': 'fNumber'} })
    fileSource: Optional[list[str]] = Field(default=None, title="fileSource", description="""The image source. If a DSC recorded the image, this tag value of this tag always be set to 3, indicating that the image was recorded on a DSC.
tagNumber: 41728""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#fileSource'],
         'description': 'The image source. If a DSC recorded the image, this tag value '
                        'of this tag always be set to 3, indicating that the image was '
                        'recorded on a DSC.\n'
                        'tagNumber: 41728',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:fileSource'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'fileSource',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:fileSource',
         'title': 'fileSource'} })
    flash: Optional[list[str]] = Field(default=None, title="flash", description="""tagNumber: 37385
The status of flash when the image was shot.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#flash'],
         'description': 'tagNumber: 37385\n'
                        'The status of flash when the image was shot.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:flash'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'flash',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:flash',
         'title': 'flash'} })
    flashEnergy: Optional[list[float]] = Field(default=None, title="flashEnergy", description="""tagNumber: 41483
The strobe energy at the time the image is captured, as measured in Beam Candle Power Seconds (BCPS).""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#flashEnergy'],
         'description': 'tagNumber: 41483\n'
                        'The strobe energy at the time the image is captured, as '
                        'measured in Beam Candle Power Seconds (BCPS).',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:flashEnergy'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'flashEnergy',
         'owner': 'Photo',
         'range': 'float',
         'required': False,
         'slot_uri': 'nexif:flashEnergy',
         'title': 'flashEnergy'} })
    flashpixVersion: Optional[list[str]] = Field(default=None, title="flashpixVersion", description="""tagNumber: 40960
The Flashpix format version supported by a FPXR file. If the FPXR function supports Flashpix format Ver. 1.0, this is indicated similarly to ExifVersion by recording \"0100\" as 4-byte ASCII.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#flashpixVersion'],
         'description': 'tagNumber: 40960\n'
                        'The Flashpix format version supported by a FPXR file. If the '
                        'FPXR function supports Flashpix format Ver. 1.0, this is '
                        'indicated similarly to ExifVersion by recording "0100" as '
                        '4-byte ASCII.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:flashpixVersion'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'versionInfo',
         'multivalued': True,
         'name': 'flashpixVersion',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:flashpixVersion',
         'title': 'flashpixVersion'} })
    focalLength: Optional[list[float]] = Field(default=None, title="focalLength", description="""The actual focal length of the lens, in mm. Conversion is not made to the focal length of a 35 mm film camera.
tagNumber: 37386""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#focalLength'],
         'description': 'The actual focal length of the lens, in mm. Conversion is not '
                        'made to the focal length of a 35 mm film camera.\n'
                        'tagNumber: 37386',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:focalLength'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'mm',
         'mixins': ['pictTaking'],
         'multivalued': True,
         'name': 'focalLength',
         'owner': 'Photo',
         'range': 'float',
         'required': False,
         'slot_uri': 'nexif:focalLength',
         'title': 'focalLength'} })
    focalLengthIn35mmFilm: Optional[list[int]] = Field(default=None, title="focalLengthIn35mmFilm", description="""The equivalent focal length assuming a 35mm film camera, in mm. A value of 0 means the focal length is unknown. Note that this tag differs from the FocalLength tag.
tagNumber: 41989""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#focalLengthIn35mmFilm'],
         'description': 'The equivalent focal length assuming a 35mm film camera, in '
                        'mm. A value of 0 means the focal length is unknown. Note that '
                        'this tag differs from the FocalLength tag.\n'
                        'tagNumber: 41989',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:focalLengthIn35mmFilm'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'length',
         'mixins': ['pictTaking'],
         'multivalued': True,
         'name': 'focalLengthIn35mmFilm',
         'owner': 'Photo',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nexif:focalLengthIn35mmFilm',
         'title': 'focalLengthIn35mmFilm'} })
    focalPlaneResolutionUnit: Optional[list[str]] = Field(default=None, title="focalPlaneResolutionUnit", description="""The unit for measuring FocalPlaneXResolution and FocalPlaneYResolution. This value is the same as the ResolutionUnit.
tagNumber: 41488""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#focalPlaneResolutionUnit'],
         'description': 'The unit for measuring FocalPlaneXResolution and '
                        'FocalPlaneYResolution. This value is the same as the '
                        'ResolutionUnit.\n'
                        'tagNumber: 41488',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:focalPlaneResolutionUnit'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'focalPlaneResolutionUnit',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:focalPlaneResolutionUnit',
         'title': 'focalPlaneResolutionUnit'} })
    focalPlaneXResolution: Optional[list[float]] = Field(default=None, title="focalPlaneXResolution", description="""The number of pixels in the image width (X) direction per FocalPlaneResolutionUnit on the camera focal plane.
tagNumber: 41486""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#focalPlaneXResolution'],
         'description': 'The number of pixels in the image width (X) direction per '
                        'FocalPlaneResolutionUnit on the camera focal plane.\n'
                        'tagNumber: 41486',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:focalPlaneXResolution'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'mixins': ['resolution'],
         'multivalued': True,
         'name': 'focalPlaneXResolution',
         'owner': 'Photo',
         'range': 'float',
         'required': False,
         'slot_uri': 'nexif:focalPlaneXResolution',
         'title': 'focalPlaneXResolution'} })
    focalPlaneYResolution: Optional[list[float]] = Field(default=None, title="focalPlaneYResolution", description="""tagNumber: 41487
The number of pixels in the image height (Y) direction per FocalPlaneResolutionUnit on the camera focal plane.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#focalPlaneYResolution'],
         'description': 'tagNumber: 41487\n'
                        'The number of pixels in the image height (Y) direction per '
                        'FocalPlaneResolutionUnit on the camera focal plane.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:focalPlaneYResolution'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'mixins': ['resolution'],
         'multivalued': True,
         'name': 'focalPlaneYResolution',
         'owner': 'Photo',
         'range': 'float',
         'required': False,
         'slot_uri': 'nexif:focalPlaneYResolution',
         'title': 'focalPlaneYResolution'} })
    gainControl: Optional[list[str]] = Field(default=None, title="gainControl", description="""tagNumber: 41991
The degree of overall image gain adjustment.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gainControl'],
         'description': 'tagNumber: 41991\n'
                        'The degree of overall image gain adjustment.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gainControl'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'gainControl',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:gainControl',
         'title': 'gainControl'} })
    geo: Optional[list[str]] = Field(default=None, title="geo", description="""Geometric data such as latitude, longitude and altitude. Usually saved as rational number.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'broad_mappings': ['http://www.kanzaki.com/ns/exif#geo'],
         'description': 'Geometric data such as latitude, longitude and altitude. '
                        'Usually saved as rational number.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:geo'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'multivalued': True,
         'name': 'geo',
         'owner': 'Photo',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nexif:geo',
         'title': 'geo'} })
    gps: Optional[list[str]] = Field(default=None, title="gps", description="""The location where the picture has been made. This property aggregates values of two properties from the original EXIF specification: gpsLatitute (tag number 2) and gpsLongitude (tag number 4), and gpsAltitude (tag number 6).""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'http://www.w3.org/2003/01/geo/wgs84_pos#Point'}},
         'description': 'The location where the picture has been made. This property '
                        'aggregates values of two properties from the original EXIF '
                        'specification: gpsLatitute (tag number 2) and gpsLongitude '
                        '(tag number 4), and gpsAltitude (tag number 6).',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gps'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'geo',
         'multivalued': True,
         'name': 'gps',
         'owner': 'Photo',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nexif:gps',
         'title': 'gps'} })
    gpsAltitudeRef: Optional[list[str]] = Field(default=None, title="gpsAltitudeRef", description="""Indicates the altitude used as the reference altitude. If the reference is sea level and the altitude is above sea level, 0 is given. If the altitude is below sea level, a value of 1 is given and the altitude is indicated as an absolute value in the GPSAltitude tag. The reference unit is meters.
tagNumber: 5""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsAltitudeRef'],
         'description': 'Indicates the altitude used as the reference altitude. If the '
                        'reference is sea level and the altitude is above sea level, 0 '
                        'is given. If the altitude is below sea level, a value of 1 is '
                        'given and the altitude is indicated as an absolute value in '
                        'the GPSAltitude tag. The reference unit is meters.\n'
                        'tagNumber: 5',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gpsAltitudeRef'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'gpsInfo',
         'multivalued': True,
         'name': 'gpsAltitudeRef',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:gpsAltitudeRef',
         'title': 'gpsAltitudeRef'} })
    gpsAreaInformation: Optional[list[str]] = Field(default=None, title="gpsAreaInformation", description="""A character string recording the name of the GPS area. The first byte indicates the character code used, and this is followed by the name of the GPS area.
tagNumber: 28""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsAreaInformation'],
         'description': 'A character string recording the name of the GPS area. The '
                        'first byte indicates the character code used, and this is '
                        'followed by the name of the GPS area.\n'
                        'tagNumber: 28',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gpsAreaInformation'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'gpsInfo',
         'multivalued': True,
         'name': 'gpsAreaInformation',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:gpsAreaInformation',
         'title': 'gpsAreaInformation'} })
    gpsDOP: Optional[list[str]] = Field(default=None, title="gpsDOP", description="""The GPS DOP (data degree of precision). An HDOP value is written during two-dimensional measurement, and PDOP during three-dimensional measurement.
tagNumber: 11""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsDOP'],
         'description': 'The GPS DOP (data degree of precision). An HDOP value is '
                        'written during two-dimensional measurement, and PDOP during '
                        'three-dimensional measurement.\n'
                        'tagNumber: 11',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gpsDOP'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'gpsInfo',
         'multivalued': True,
         'name': 'gpsDOP',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:gpsDOP',
         'title': 'gpsDOP'} })
    gpsDateStamp: Optional[list[datetime ]] = Field(default=None, title="gpsDateStamp", description="""tagNumber: 29
date and time information relative to UTC (Coordinated Universal Time). The record format is \"YYYY:MM:DD\" while converted to W3C-DTF to use in RDF""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsDateStamp'],
         'description': 'tagNumber: 29\n'
                        'date and time information relative to UTC (Coordinated '
                        'Universal Time). The record format is "YYYY:MM:DD" while '
                        'converted to W3C-DTF to use in RDF',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gpsDateStamp'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'date',
         'mixins': ['gpsInfo'],
         'multivalued': True,
         'name': 'gpsDateStamp',
         'owner': 'Photo',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nexif:gpsDateStamp',
         'title': 'gpsDateStamp'} })
    gpsDestBearing: Optional[list[str]] = Field(default=None, title="gpsDestBearing", description="""The bearing to the destination point. The range of values is from 0.00 to 359.99.
tagNumber: 24""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsDestBearing'],
         'description': 'The bearing to the destination point. The range of values is '
                        'from 0.00 to 359.99.\n'
                        'tagNumber: 24',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gpsDestBearing'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'gpsInfo',
         'multivalued': True,
         'name': 'gpsDestBearing',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:gpsDestBearing',
         'title': 'gpsDestBearing'} })
    gpsDestBearingRef: Optional[list[str]] = Field(default=None, title="gpsDestBearingRef", description="""Indicates the reference used for giving the bearing to the destination point. 'T' denotes true direction and 'M' is magnetic direction.
tagNumber: 23""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsDestBearingRef'],
         'description': 'Indicates the reference used for giving the bearing to the '
                        "destination point. 'T' denotes true direction and 'M' is "
                        'magnetic direction.\n'
                        'tagNumber: 23',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gpsDestBearingRef'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'gpsInfo',
         'multivalued': True,
         'name': 'gpsDestBearingRef',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:gpsDestBearingRef',
         'title': 'gpsDestBearingRef'} })
    gpsDestDistance: Optional[list[str]] = Field(default=None, title="gpsDestDistance", description="""The distance to the destination point.
tagNumber: 26""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsDestDistance'],
         'description': 'The distance to the destination point.\ntagNumber: 26',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gpsDestDistance'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'gpsInfo',
         'multivalued': True,
         'name': 'gpsDestDistance',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:gpsDestDistance',
         'title': 'gpsDestDistance'} })
    gpsDestDistanceRef: Optional[list[str]] = Field(default=None, title="gpsDestDistanceRef", description="""Indicates the unit used to express the distance to the destination point. 'K', 'M' and 'N' represent kilometers, miles and knots.
tagNumber: 25""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsDestDistanceRef'],
         'description': 'Indicates the unit used to express the distance to the '
                        "destination point. 'K', 'M' and 'N' represent kilometers, "
                        'miles and knots.\n'
                        'tagNumber: 25',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gpsDestDistanceRef'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'gpsInfo',
         'multivalued': True,
         'name': 'gpsDestDistanceRef',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:gpsDestDistanceRef',
         'title': 'gpsDestDistanceRef'} })
    gpsDestLatitudeRef: Optional[list[str]] = Field(default=None, title="gpsDestLatitudeRef", description="""tagNumber: 19
Reference for latitude of destination""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsDestLatitudeRef'],
         'description': 'tagNumber: 19\nReference for latitude of destination',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gpsDestLatitudeRef'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'gpsInfo',
         'multivalued': True,
         'name': 'gpsDestLatitudeRef',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:gpsDestLatitudeRef',
         'title': 'gpsDestLatitudeRef'} })
    gpsDestLongitudeRef: Optional[list[str]] = Field(default=None, title="gpsDestLongitudeRef", description="""Reference for longitude of destination
tagNumber: 21""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsDestLongitudeRef'],
         'description': 'Reference for longitude of destination\ntagNumber: 21',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gpsDestLongitudeRef'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'gpsInfo',
         'multivalued': True,
         'name': 'gpsDestLongitudeRef',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:gpsDestLongitudeRef',
         'title': 'gpsDestLongitudeRef'} })
    gpsDifferential: Optional[list[str]] = Field(default=None, title="gpsDifferential", description="""tagNumber: 30
Indicates whether differential correction is applied to the GPS receiver.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsDifferential'],
         'description': 'tagNumber: 30\n'
                        'Indicates whether differential correction is applied to the '
                        'GPS receiver.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gpsDifferential'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'gpsInfo',
         'multivalued': True,
         'name': 'gpsDifferential',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:gpsDifferential',
         'title': 'gpsDifferential'} })
    gpsImgDirection: Optional[list[str]] = Field(default=None, title="gpsImgDirection", description="""tagNumber: 17
The direction of the image when it was captured. The range of values is from 0.00 to 359.99.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsImgDirection'],
         'description': 'tagNumber: 17\n'
                        'The direction of the image when it was captured. The range of '
                        'values is from 0.00 to 359.99.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gpsImgDirection'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'gpsInfo',
         'multivalued': True,
         'name': 'gpsImgDirection',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:gpsImgDirection',
         'title': 'gpsImgDirection'} })
    gpsImgDirectionRef: Optional[list[str]] = Field(default=None, title="gpsImgDirectionRef", description="""tagNumber: 16
The reference for giving the direction of the image when it is captured. 'T' denotes true direction and 'M' is magnetic direction.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsImgDirectionRef'],
         'description': 'tagNumber: 16\n'
                        'The reference for giving the direction of the image when it '
                        "is captured. 'T' denotes true direction and 'M' is magnetic "
                        'direction.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gpsImgDirectionRef'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'gpsInfo',
         'multivalued': True,
         'name': 'gpsImgDirectionRef',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:gpsImgDirectionRef',
         'title': 'gpsImgDirectionRef'} })
    gpsInfo: Optional[list[str]] = Field(default=None, title="gpsInfo", description="""An attribute relating to GPS information""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsInfo'],
         'description': 'An attribute relating to GPS information',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gpsInfo'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'exifAttribute',
         'multivalued': True,
         'name': 'gpsInfo',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:gpsInfo',
         'title': 'gpsInfo'} })
    gpsInfoIFDPointer: Optional[list[str]] = Field(default=None, title="gpsInfoIFDPointer", description="""A pointer to the GPS IFD, which is a set of tags for recording GPS information.
tagNumber: 34853""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsInfo_IFD_Pointer'],
         'description': 'A pointer to the GPS IFD, which is a set of tags for '
                        'recording GPS information.\n'
                        'tagNumber: 34853',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gpsInfoIFDPointer'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'ifdPointer',
         'multivalued': True,
         'name': 'gpsInfoIFDPointer',
         'owner': 'Photo',
         'range': 'Photo',
         'required': False,
         'slot_uri': 'nexif:gpsInfoIFDPointer',
         'title': 'gpsInfoIFDPointer'} })
    gpsLatitudeRef: Optional[list[str]] = Field(default=None, title="gpsLatitudeRef", description="""tagNumber: 1
Indicates whether the latitude is north or south latitude. The ASCII value 'N' indicates north latitude, and 'S' is south latitude.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsLatitudeRef'],
         'description': 'tagNumber: 1\n'
                        'Indicates whether the latitude is north or south latitude. '
                        "The ASCII value 'N' indicates north latitude, and 'S' is "
                        'south latitude.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gpsLatitudeRef'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'gpsInfo',
         'multivalued': True,
         'name': 'gpsLatitudeRef',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:gpsLatitudeRef',
         'title': 'gpsLatitudeRef'} })
    gpsLongitudeRef: Optional[list[str]] = Field(default=None, title="gpsLongitudeRef", description="""tagNumber: 3
Indicates whether the longitude is east or west longitude. ASCII 'E' indicates east longitude, and 'W' is west longitude.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsLongitudeRef'],
         'description': 'tagNumber: 3\n'
                        'Indicates whether the longitude is east or west longitude. '
                        "ASCII 'E' indicates east longitude, and 'W' is west "
                        'longitude.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gpsLongitudeRef'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'gpsInfo',
         'multivalued': True,
         'name': 'gpsLongitudeRef',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:gpsLongitudeRef',
         'title': 'gpsLongitudeRef'} })
    gpsMapDatum: Optional[list[str]] = Field(default=None, title="gpsMapDatum", description="""The geodetic survey data used by the GPS receiver. If the survey data is restricted to Japan, the value of this tag is 'TOKYO' or 'WGS-84'. If a GPS Info tag is recorded, it is strongly recommended that this tag be recorded.
tagNumber: 18""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsMapDatum'],
         'description': 'The geodetic survey data used by the GPS receiver. If the '
                        'survey data is restricted to Japan, the value of this tag is '
                        "'TOKYO' or 'WGS-84'. If a GPS Info tag is recorded, it is "
                        'strongly recommended that this tag be recorded.\n'
                        'tagNumber: 18',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gpsMapDatum'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'gpsInfo',
         'multivalued': True,
         'name': 'gpsMapDatum',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:gpsMapDatum',
         'title': 'gpsMapDatum'} })
    gpsMeasureMode: Optional[list[str]] = Field(default=None, title="gpsMeasureMode", description="""The GPS measurement mode. '2' means two-dimensional measurement and '3' means three-dimensional measurement is in progress.
tagNumber: 10""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsMeasureMode'],
         'description': "The GPS measurement mode. '2' means two-dimensional "
                        "measurement and '3' means three-dimensional measurement is in "
                        'progress.\n'
                        'tagNumber: 10',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gpsMeasureMode'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'gpsInfo',
         'multivalued': True,
         'name': 'gpsMeasureMode',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:gpsMeasureMode',
         'title': 'gpsMeasureMode'} })
    gpsProcessingMethod: Optional[list[str]] = Field(default=None, title="gpsProcessingMethod", description="""tagNumber: 27
A character string recording the name of the method used for location finding. The first byte indicates the character code used, and this is followed by the name of the method.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsProcessingMethod'],
         'description': 'tagNumber: 27\n'
                        'A character string recording the name of the method used for '
                        'location finding. The first byte indicates the character code '
                        'used, and this is followed by the name of the method.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gpsProcessingMethod'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'gpsInfo',
         'multivalued': True,
         'name': 'gpsProcessingMethod',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:gpsProcessingMethod',
         'title': 'gpsProcessingMethod'} })
    gpsSatellites: Optional[list[str]] = Field(default=None, title="gpsSatellites", description="""tagNumber: 8
The GPS satellites used for measurements. This tag can be used to describe the number of satellites, their ID number, angle of elevation, azimuth, SNR and other information in ASCII notation. The format is not specified. If the GPS receiver is incapable of taking measurements, value of the tag shall be set to NULL.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsSatellites'],
         'description': 'tagNumber: 8\n'
                        'The GPS satellites used for measurements. This tag can be '
                        'used to describe the number of satellites, their ID number, '
                        'angle of elevation, azimuth, SNR and other information in '
                        'ASCII notation. The format is not specified. If the GPS '
                        'receiver is incapable of taking measurements, value of the '
                        'tag shall be set to NULL.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gpsSatellites'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'gpsInfo',
         'multivalued': True,
         'name': 'gpsSatellites',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:gpsSatellites',
         'title': 'gpsSatellites'} })
    gpsSpeed: Optional[list[str]] = Field(default=None, title="gpsSpeed", description="""The speed of GPS receiver movement.
tagNumber: 13""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsSpeed'],
         'description': 'The speed of GPS receiver movement.\ntagNumber: 13',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gpsSpeed'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'gpsInfo',
         'multivalued': True,
         'name': 'gpsSpeed',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:gpsSpeed',
         'title': 'gpsSpeed'} })
    gpsSpeedRef: Optional[list[str]] = Field(default=None, title="gpsSpeedRef", description="""tagNumber: 12
The unit used to express the GPS receiver speed of movement. 'K' 'M' and 'N' represents kilometers per hour, miles per hour, and knots.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsSpeedRef'],
         'description': 'tagNumber: 12\n'
                        'The unit used to express the GPS receiver speed of movement. '
                        "'K' 'M' and 'N' represents kilometers per hour, miles per "
                        'hour, and knots.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gpsSpeedRef'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'gpsInfo',
         'multivalued': True,
         'name': 'gpsSpeedRef',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:gpsSpeedRef',
         'title': 'gpsSpeedRef'} })
    gpsStatus: Optional[list[str]] = Field(default=None, title="gpsStatus", description="""tagNumber: 9
The status of the GPS receiver when the image is recorded. 'A' means measurement is in progress, and 'V' means the measurement is Interoperability.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsStatus'],
         'description': 'tagNumber: 9\n'
                        'The status of the GPS receiver when the image is recorded. '
                        "'A' means measurement is in progress, and 'V' means the "
                        'measurement is Interoperability.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gpsStatus'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'gpsInfo',
         'multivalued': True,
         'name': 'gpsStatus',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:gpsStatus',
         'title': 'gpsStatus'} })
    gpsTimeStamp: Optional[list[str]] = Field(default=None, title="gpsTimeStamp", description="""tagNumber: 7
The time as UTC (Coordinated Universal Time). TimeStamp is expressed as three RATIONAL values giving the hour, minute, and second.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsTimeStamp'],
         'description': 'tagNumber: 7\n'
                        'The time as UTC (Coordinated Universal Time). TimeStamp is '
                        'expressed as three RATIONAL values giving the hour, minute, '
                        'and second.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gpsTimeStamp'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'gpsInfo',
         'multivalued': True,
         'name': 'gpsTimeStamp',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:gpsTimeStamp',
         'title': 'gpsTimeStamp'} })
    gpsTrack: Optional[list[str]] = Field(default=None, title="gpsTrack", description="""The direction of GPS receiver movement. The range of values is from 0.00 to 359.99.
tagNumber: 15""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsTrack'],
         'description': 'The direction of GPS receiver movement. The range of values '
                        'is from 0.00 to 359.99.\n'
                        'tagNumber: 15',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gpsTrack'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'gpsInfo',
         'multivalued': True,
         'name': 'gpsTrack',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:gpsTrack',
         'title': 'gpsTrack'} })
    gpsTrackRef: Optional[list[str]] = Field(default=None, title="gpsTrackRef", description="""tagNumber: 14
The reference for giving the direction of GPS receiver movement. 'T' denotes true direction and 'M' is magnetic direction.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsTrackRef'],
         'description': 'tagNumber: 14\n'
                        'The reference for giving the direction of GPS receiver '
                        "movement. 'T' denotes true direction and 'M' is magnetic "
                        'direction.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gpsTrackRef'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'gpsInfo',
         'multivalued': True,
         'name': 'gpsTrackRef',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:gpsTrackRef',
         'title': 'gpsTrackRef'} })
    gpsVersionID: Optional[list[str]] = Field(default=None, title="gpsVersionID", description="""The version of GPSInfoIFD. The version is given as 2.2.0.0. This tag is mandatory when GPSInfo tag is present.
tagNumber: 0""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#gpsVersionID'],
         'description': 'The version of GPSInfoIFD. The version is given as 2.2.0.0. '
                        'This tag is mandatory when GPSInfo tag is present.\n'
                        'tagNumber: 0',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:gpsVersionID'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'gpsInfo',
         'mixins': ['versionInfo'],
         'multivalued': True,
         'name': 'gpsVersionID',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:gpsVersionID',
         'title': 'gpsVersionID'} })
    height: Optional[list[int]] = Field(default=None, title="height", description="""Height of an object""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#height'],
         'description': 'Height of an object',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:height'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'length',
         'multivalued': True,
         'name': 'height',
         'owner': 'Photo',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nexif:height',
         'title': 'height'} })
    ifdPointer: Optional[list[str]] = Field(default=None, title="ifdPointer", description="""A tag that refers a child IFD""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#ifdPointer'],
         'description': 'A tag that refers a child IFD',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:ifdPointer'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'exifAttribute',
         'multivalued': True,
         'name': 'ifdPointer',
         'owner': 'Photo',
         'range': 'Photo',
         'required': False,
         'slot_uri': 'nexif:ifdPointer',
         'title': 'ifdPointer'} })
    imageConfig: Optional[list[str]] = Field(default=None, title="imageConfig", description="""An attribute relating to Image Configuration""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#imageConfig'],
         'description': 'An attribute relating to Image Configuration',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:imageConfig'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'exifAttribute',
         'multivalued': True,
         'name': 'imageConfig',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:imageConfig',
         'title': 'imageConfig'} })
    imageDataCharacter: Optional[list[str]] = Field(default=None, title="imageDataCharacter", description="""An attribute relating to image data characteristics""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#imageDataCharacter'],
         'description': 'An attribute relating to image data characteristics',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:imageDataCharacter'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'exifAttribute',
         'multivalued': True,
         'name': 'imageDataCharacter',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:imageDataCharacter',
         'title': 'imageDataCharacter'} })
    imageDataStruct: Optional[list[str]] = Field(default=None, title="imageDataStruct", description="""An attribute relating to image data structure""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#imageDataStruct'],
         'description': 'An attribute relating to image data structure',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:imageDataStruct'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'exifAttribute',
         'multivalued': True,
         'name': 'imageDataStruct',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:imageDataStruct',
         'title': 'imageDataStruct'} })
    imageDescription: Optional[list[str]] = Field(default=None, title="imageDescription", description="""tagNumber: 270
A character string giving the title of the image. It may be a comment such as \"1988 company picnic\" or the like. Two-byte character codes cannot be used. When a 2-byte code is necessary, the Exif Private tag UserComment is to be used.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#imageDescription',
                            'https://w3id.org/semanticdesktop/nie#title'],
         'description': 'tagNumber: 270\n'
                        'A character string giving the title of the image. It may be a '
                        'comment such as "1988 company picnic" or the like. Two-byte '
                        'character codes cannot be used. When a 2-byte code is '
                        'necessary, the Exif Private tag UserComment is to be used.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:imageDescription'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'exifAttribute',
         'multivalued': True,
         'name': 'imageDescription',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:imageDescription',
         'title': 'imageDescription'} })
    imageLength: Optional[list[int]] = Field(default=None, title="imageLength", description="""tagNumber: 257
Image height. The number of rows of image data. In JPEG compressed data a JPEG marker is used.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#imageLength',
                            'https://w3id.org/semanticdesktop/nfo#height'],
         'description': 'tagNumber: 257\n'
                        'Image height. The number of rows of image data. In JPEG '
                        'compressed data a JPEG marker is used.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:imageLength'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'height',
         'mixins': ['imageDataStruct'],
         'multivalued': True,
         'name': 'imageLength',
         'owner': 'Photo',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nexif:imageLength',
         'title': 'imageLength'} })
    imageUniqueID: Optional[list[str]] = Field(default=None, title="imageUniqueID", description="""An identifier assigned uniquely to each image. It is recorded as an ASCII string equivalent to hexadecimal notation and 128-bit fixed length.
tagNumber: 42016""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/identifier',
                            'http://www.kanzaki.com/ns/exif#imageUniqueID',
                            'https://w3id.org/semanticdesktop/nie#identifier'],
         'description': 'An identifier assigned uniquely to each image. It is recorded '
                        'as an ASCII string equivalent to hexadecimal notation and '
                        '128-bit fixed length.\n'
                        'tagNumber: 42016',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:imageUniqueID'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'exifAttribute',
         'multivalued': True,
         'name': 'imageUniqueID',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:imageUniqueID',
         'title': 'imageUniqueID'} })
    imageWidth: Optional[list[int]] = Field(default=None, title="imageWidth", description="""tagNumber: 256
Image width. The number of columns of image data, equal to the number of pixels per row. In JPEG compressed data a JPEG marker is used instead of this tag.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#imageWidth'],
         'description': 'tagNumber: 256\n'
                        'Image width. The number of columns of image data, equal to '
                        'the number of pixels per row. In JPEG compressed data a JPEG '
                        'marker is used instead of this tag.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:imageWidth'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'imageDataStruct',
         'mixins': ['width'],
         'multivalued': True,
         'name': 'imageWidth',
         'owner': 'Photo',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nexif:imageWidth',
         'title': 'imageWidth'} })
    interopInfo: Optional[list[str]] = Field(default=None, title="interopInfo", description="""An attribute relating to Interoperability. Tags stored in
Interoperability IFD may be defined dependently to each Interoperability rule.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#interopInfo'],
         'description': 'An attribute relating to Interoperability. Tags stored in\n'
                        'Interoperability IFD may be defined dependently to each '
                        'Interoperability rule.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:interopInfo'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'exifAttribute',
         'multivalued': True,
         'name': 'interopInfo',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:interopInfo',
         'title': 'interopInfo'} })
    interoperabilityIFDPointer: Optional[list[str]] = Field(default=None, title="interoperabilityIFDPointer", description="""A pointer to the Interoperability IFD, which is composed of tags storing the information to ensure the Interoperability
tagNumber: 40965""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#interoperability_IFD_Pointer'],
         'description': 'A pointer to the Interoperability IFD, which is composed of '
                        'tags storing the information to ensure the Interoperability\n'
                        'tagNumber: 40965',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:interoperabilityIFDPointer'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'ifdPointer',
         'multivalued': True,
         'name': 'interoperabilityIFDPointer',
         'owner': 'Photo',
         'range': 'Photo',
         'required': False,
         'slot_uri': 'nexif:interoperabilityIFDPointer',
         'title': 'interoperabilityIFDPointer'} })
    interoperabilityIndex: Optional[list[str]] = Field(default=None, title="interoperabilityIndex", description="""Indicates the identification of the Interoperability rule. 'R98' = conforming to R98 file specification of Recommended Exif Interoperability Rules (ExifR98) or to DCF basic file stipulated by Design Rule for Camera File System. 'THM' = conforming to DCF thumbnail file stipulated by Design rule for Camera File System.
tagNumber: 1""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#interoperabilityIndex'],
         'description': 'Indicates the identification of the Interoperability rule. '
                        "'R98' = conforming to R98 file specification of Recommended "
                        'Exif Interoperability Rules (ExifR98) or to DCF basic file '
                        "stipulated by Design Rule for Camera File System. 'THM' = "
                        'conforming to DCF thumbnail file stipulated by Design rule '
                        'for Camera File System.\n'
                        'tagNumber: 1',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:interoperabilityIndex'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'interopInfo',
         'multivalued': True,
         'name': 'interoperabilityIndex',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:interoperabilityIndex',
         'title': 'interoperabilityIndex'} })
    interoperabilityVersion: Optional[list[str]] = Field(default=None, title="interoperabilityVersion", description="""tagNumber: 2
Interoperability Version""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#interoperabilityVersion'],
         'description': 'tagNumber: 2\nInteroperability Version',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:interoperabilityVersion'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'interopInfo',
         'multivalued': True,
         'name': 'interoperabilityVersion',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:interoperabilityVersion',
         'title': 'interoperabilityVersion'} })
    isoSpeedRatings: Optional[list[int]] = Field(default=None, title="isoSpeedRatings", description="""Indicates the ISO Speed and ISO Latitude of the camera or input device as specified in ISO 12232.
tagNumber: 34855""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#isoSpeedRatings'],
         'description': 'Indicates the ISO Speed and ISO Latitude of the camera or '
                        'input device as specified in ISO 12232.\n'
                        'tagNumber: 34855',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:isoSpeedRatings'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'isoSpeedRatings',
         'owner': 'Photo',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nexif:isoSpeedRatings',
         'title': 'isoSpeedRatings'} })
    jpegInterchangeFormat: Optional[list[int]] = Field(default=None, title="jpegInterchangeFormat", description="""tagNumber: 513
The offset to the start byte (SOI) of JPEG compressed thumbnail data. This is not used for primary image JPEG data.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#jpegInterchangeFormat'],
         'description': 'tagNumber: 513\n'
                        'The offset to the start byte (SOI) of JPEG compressed '
                        'thumbnail data. This is not used for primary image JPEG data.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:jpegInterchangeFormat'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'recOffset',
         'multivalued': True,
         'name': 'jpegInterchangeFormat',
         'owner': 'Photo',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nexif:jpegInterchangeFormat',
         'title': 'jpegInterchangeFormat'} })
    jpegInterchangeFormatLength: Optional[list[int]] = Field(default=None, title="jpegInterchangeFormatLength", description="""The number of bytes of JPEG compressed thumbnail data. This is not used for primary image JPEG data.
tagNumber: 514""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#jpegInterchangeFormatLength'],
         'description': 'The number of bytes of JPEG compressed thumbnail data. This '
                        'is not used for primary image JPEG data.\n'
                        'tagNumber: 514',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:jpegInterchangeFormatLength'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'recOffset',
         'multivalued': True,
         'name': 'jpegInterchangeFormatLength',
         'owner': 'Photo',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nexif:jpegInterchangeFormatLength',
         'title': 'jpegInterchangeFormatLength'} })
    length: Optional[list[str]] = Field(default=None, title="length", description="""Length of an object. Could be a subProperty of other general schema.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#length'],
         'description': 'Length of an object. Could be a subProperty of other general '
                        'schema.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:length'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'multivalued': True,
         'name': 'length',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:length',
         'title': 'length'} })
    lightSource: Optional[list[str]] = Field(default=None, title="lightSource", description="""tagNumber: 37384
Light source such as Daylight, Tungsten, Flash etc.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#lightSource'],
         'description': 'tagNumber: 37384\n'
                        'Light source such as Daylight, Tungsten, Flash etc.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:lightSource'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'lightSource',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:lightSource',
         'title': 'lightSource'} })
    make: Optional[list[str]] = Field(default=None, title="make", description="""Manufacturer of image input equipment
tagNumber: 271""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#make'],
         'description': 'Manufacturer of image input equipment\ntagNumber: 271',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:make'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'exifAttribute',
         'multivalued': True,
         'name': 'make',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:make',
         'title': 'make'} })
    makerNote: Optional[list[str]] = Field(default=None, title="makerNote", description="""Manufacturer notes
tagNumber: 37500""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#makerNote'],
         'description': 'Manufacturer notes\ntagNumber: 37500',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:makerNote'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'userInfo',
         'multivalued': True,
         'name': 'makerNote',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:makerNote',
         'title': 'makerNote'} })
    maxApertureValue: Optional[list[float]] = Field(default=None, title="maxApertureValue", description="""tagNumber: 37381
The smallest F number of the lens. The unit is the APEX value. Ordinarily it is given in the range of 00.00 to 99.99, but it is not limited to this range.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#maxApertureValue'],
         'description': 'tagNumber: 37381\n'
                        'The smallest F number of the lens. The unit is the APEX '
                        'value. Ordinarily it is given in the range of 00.00 to 99.99, '
                        'but it is not limited to this range.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:maxApertureValue'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'maxApertureValue',
         'owner': 'Photo',
         'range': 'float',
         'required': False,
         'slot_uri': 'nexif:maxApertureValue',
         'title': 'maxApertureValue'} })
    meter: Optional[list[str]] = Field(default=None, title="meter", description="""A length with unit of meter""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#meter'],
         'description': 'A length with unit of meter',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:meter'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'length',
         'multivalued': True,
         'name': 'meter',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:meter',
         'title': 'meter'} })
    meteringMode: Optional[list[str]] = Field(default=None, title="meteringMode", description="""Metering mode, such as CenterWeightedAverage, Spot, MultiSpot,Pattern, Partial etc.
tagNumber: 37383""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#meteringMode'],
         'description': 'Metering mode, such as CenterWeightedAverage, Spot, '
                        'MultiSpot,Pattern, Partial etc.\n'
                        'tagNumber: 37383',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:meteringMode'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'meteringMode',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:meteringMode',
         'title': 'meteringMode'} })
    mm: Optional[list[str]] = Field(default=None, title="mm", description="""A length with unit of mm""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#mm'],
         'description': 'A length with unit of mm',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:mm'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'length',
         'multivalued': True,
         'name': 'mm',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:mm',
         'title': 'mm'} })
    model: Optional[list[str]] = Field(default=None, title="model", description="""tagNumber: 272
Model of image input equipment""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#model'],
         'description': 'tagNumber: 272\nModel of image input equipment',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:model'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'exifAttribute',
         'multivalued': True,
         'name': 'model',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:model',
         'title': 'model'} })
    oecf: Optional[list[str]] = Field(default=None, title="oecf", description="""tagNumber: 34856
Indicates the Opto-Electric Conversion Function (OECF) specified in ISO 14524. OECF is the relationship between the camera optical input and the image values.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#oecf'],
         'description': 'tagNumber: 34856\n'
                        'Indicates the Opto-Electric Conversion Function (OECF) '
                        'specified in ISO 14524. OECF is the relationship between the '
                        'camera optical input and the image values.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:oecf'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'oecf',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:oecf',
         'title': 'oecf'} })
    orientation: Optional[list[int]] = Field(default=None, title="orientation", description="""The image orientation viewed in terms of rows and columns. As defined in the EXIF specification this is a number between 1 and 8.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#orientation'],
         'description': 'The image orientation viewed in terms of rows and columns. As '
                        'defined in the EXIF specification this is a number between 1 '
                        'and 8.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:orientation'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'imageDataStruct',
         'multivalued': True,
         'name': 'orientation',
         'owner': 'Photo',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nexif:orientation',
         'title': 'orientation'} })
    photometricInterpretation: Optional[list[str]] = Field(default=None, title="photometricInterpretation", description="""Pixel composition. In JPEG compressed data a JPEG marker is used instead of this tag.
tagNumber: 262""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#photometricInterpretation'],
         'description': 'Pixel composition. In JPEG compressed data a JPEG marker is '
                        'used instead of this tag.\n'
                        'tagNumber: 262',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:photometricInterpretation'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'imageDataStruct',
         'multivalued': True,
         'name': 'photometricInterpretation',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:photometricInterpretation',
         'title': 'photometricInterpretation'} })
    pictTaking: Optional[list[str]] = Field(default=None, title="pictTaking", description="""An attribute relating to Picture-Taking Conditions""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#pictTaking'],
         'description': 'An attribute relating to Picture-Taking Conditions',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:pictTaking'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'exifAttribute',
         'multivalued': True,
         'name': 'pictTaking',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:pictTaking',
         'title': 'pictTaking'} })
    pimBrightness: Optional[list[str]] = Field(default=None, title="pimBrightness", description="""Brightness info for print image matching
tagNumber: 10""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#pimBrightness'],
         'description': 'Brightness info for print image matching\ntagNumber: 10',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:pimBrightness'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pimInfo',
         'multivalued': True,
         'name': 'pimBrightness',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:pimBrightness',
         'title': 'pimBrightness'} })
    pimColorBalance: Optional[list[str]] = Field(default=None, title="pimColorBalance", description="""tagNumber: 11
ColorBalance info for print image matching""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#pimColorBalance'],
         'description': 'tagNumber: 11\nColorBalance info for print image matching',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:pimColorBalance'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pimInfo',
         'multivalued': True,
         'name': 'pimColorBalance',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:pimColorBalance',
         'title': 'pimColorBalance'} })
    pimContrast: Optional[list[str]] = Field(default=None, title="pimContrast", description="""tagNumber: 9
Contrast info for print image matching""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#pimContrast'],
         'description': 'tagNumber: 9\nContrast info for print image matching',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:pimContrast'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pimInfo',
         'multivalued': True,
         'name': 'pimContrast',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:pimContrast',
         'title': 'pimContrast'} })
    pimInfo: Optional[list[str]] = Field(default=None, title="pimInfo", description="""An attribute relating to print image matching""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#pimInfo'],
         'description': 'An attribute relating to print image matching',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:pimInfo'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'exifAttribute',
         'multivalued': True,
         'name': 'pimInfo',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:pimInfo',
         'title': 'pimInfo'} })
    pimSaturation: Optional[list[str]] = Field(default=None, title="pimSaturation", description="""tagNumber: 12
Saturation info for print image matching""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#pimSaturation'],
         'description': 'tagNumber: 12\nSaturation info for print image matching',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:pimSaturation'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pimInfo',
         'multivalued': True,
         'name': 'pimSaturation',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:pimSaturation',
         'title': 'pimSaturation'} })
    pimSharpness: Optional[list[str]] = Field(default=None, title="pimSharpness", description="""Sharpness info for print image matching
tagNumber: 13""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#pimSharpness'],
         'description': 'Sharpness info for print image matching\ntagNumber: 13',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:pimSharpness'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pimInfo',
         'multivalued': True,
         'name': 'pimSharpness',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:pimSharpness',
         'title': 'pimSharpness'} })
    pixelXDimension: Optional[list[str]] = Field(default=None, title="pixelXDimension", description="""Information specific to compressed data. When a compressed file is recorded, the valid width of the meaningful image shall be recorded in this tag, whether or not there is padding data or a restart marker. This tag should not exist in an uncompressed file.
tagNumber: 40962""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#pixelXDimension'],
         'description': 'Information specific to compressed data. When a compressed '
                        'file is recorded, the valid width of the meaningful image '
                        'shall be recorded in this tag, whether or not there is '
                        'padding data or a restart marker. This tag should not exist '
                        'in an uncompressed file.\n'
                        'tagNumber: 40962',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:pixelXDimension'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'imageConfig',
         'mixins': ['width'],
         'multivalued': True,
         'name': 'pixelXDimension',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:pixelXDimension',
         'title': 'pixelXDimension'} })
    pixelYDimension: Optional[list[int]] = Field(default=None, title="pixelYDimension", description="""Information specific to compressed data. When a compressed file is recorded, the valid height of the meaningful image shall be recorded in this tag, whether or not there is padding data or a restart marker. This tag should not exist in an uncompressed file. Since data padding is unnecessary in the vertical direction, the number of lines recorded in this valid image height tag will in fact be the same as that recorded in the SOF.
tagNumber: 40963""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#pixelYDimension'],
         'description': 'Information specific to compressed data. When a compressed '
                        'file is recorded, the valid height of the meaningful image '
                        'shall be recorded in this tag, whether or not there is '
                        'padding data or a restart marker. This tag should not exist '
                        'in an uncompressed file. Since data padding is unnecessary in '
                        'the vertical direction, the number of lines recorded in this '
                        'valid image height tag will in fact be the same as that '
                        'recorded in the SOF.\n'
                        'tagNumber: 40963',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:pixelYDimension'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'height',
         'mixins': ['imageConfig'],
         'multivalued': True,
         'name': 'pixelYDimension',
         'owner': 'Photo',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nexif:pixelYDimension',
         'title': 'pixelYDimension'} })
    planarConfiguration: Optional[list[str]] = Field(default=None, title="planarConfiguration", description="""Indicates whether pixel components are recorded in chunky or planar format. In JPEG compressed files a JPEG marker is used instead of this tag. If this field does not exist, the TIFF default of 1 (chunky) is assumed.
tagNumber: 284""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#planarConfiguration'],
         'description': 'Indicates whether pixel components are recorded in chunky or '
                        'planar format. In JPEG compressed files a JPEG marker is used '
                        'instead of this tag. If this field does not exist, the TIFF '
                        'default of 1 (chunky) is assumed.\n'
                        'tagNumber: 284',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:planarConfiguration'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'imageDataStruct',
         'multivalued': True,
         'name': 'planarConfiguration',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:planarConfiguration',
         'title': 'planarConfiguration'} })
    primaryChromaticities: Optional[list[str]] = Field(default=None, title="primaryChromaticities", description="""The chromaticity of the three primary colors of the image. Normally this tag is not necessary, since color space is specified in the color space information tag (ColorSpace).
tagNumber: 319""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#primaryChromaticities'],
         'description': 'The chromaticity of the three primary colors of the image. '
                        'Normally this tag is not necessary, since color space is '
                        'specified in the color space information tag (ColorSpace).\n'
                        'tagNumber: 319',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:primaryChromaticities'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'imageDataCharacter',
         'multivalued': True,
         'name': 'primaryChromaticities',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:primaryChromaticities',
         'title': 'primaryChromaticities'} })
    printImageMatchingIFDPointer: Optional[list[str]] = Field(default=None, title="printImageMatchingIFDPointer", description="""tagNumber: 50341
A pointer to the print image matching IFD""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#printImageMatching_IFD_Pointer'],
         'description': 'tagNumber: 50341\nA pointer to the print image matching IFD',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:printImageMatchingIFDPointer'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'ifdPointer',
         'multivalued': True,
         'name': 'printImageMatchingIFDPointer',
         'owner': 'Photo',
         'range': 'Photo',
         'required': False,
         'slot_uri': 'nexif:printImageMatchingIFDPointer',
         'title': 'printImageMatchingIFDPointer'} })
    recOffset: Optional[list[int]] = Field(default=None, title="recOffset", description="""An attribute relating to recording offset""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#recOffset'],
         'description': 'An attribute relating to recording offset',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:recOffset'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'exifAttribute',
         'multivalued': True,
         'name': 'recOffset',
         'owner': 'Photo',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nexif:recOffset',
         'title': 'recOffset'} })
    referenceBlackWhite: Optional[list[str]] = Field(default=None, title="referenceBlackWhite", description="""tagNumber: 532
The reference black point value and reference white point value. The color space is declared in a color space information tag, with the default being the value that gives the optimal image characteristics Interoperability these conditions.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#referenceBlackWhite'],
         'description': 'tagNumber: 532\n'
                        'The reference black point value and reference white point '
                        'value. The color space is declared in a color space '
                        'information tag, with the default being the value that gives '
                        'the optimal image characteristics Interoperability these '
                        'conditions.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:referenceBlackWhite'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'imageDataCharacter',
         'multivalued': True,
         'name': 'referenceBlackWhite',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:referenceBlackWhite',
         'title': 'referenceBlackWhite'} })
    relatedFile: Optional[list[str]] = Field(default=None, title="relatedFile", description="""Tag Relating to Related File Information""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#relatedFile'],
         'description': 'Tag Relating to Related File Information',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:relatedFile'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'exifAttribute',
         'multivalued': True,
         'name': 'relatedFile',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:relatedFile',
         'title': 'relatedFile'} })
    relatedImageFileFormat: Optional[list[str]] = Field(default=None, title="relatedImageFileFormat", description="""Related image file format
tagNumber: 4096""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#relatedImageFileFormat'],
         'description': 'Related image file format\ntagNumber: 4096',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:relatedImageFileFormat'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'interopInfo',
         'multivalued': True,
         'name': 'relatedImageFileFormat',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:relatedImageFileFormat',
         'title': 'relatedImageFileFormat'} })
    relatedImageLength: Optional[list[int]] = Field(default=None, title="relatedImageLength", description="""Related image length
tagNumber: 4098""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#relatedImageLength'],
         'description': 'Related image length\ntagNumber: 4098',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:relatedImageLength'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'height',
         'mixins': ['interopInfo'],
         'multivalued': True,
         'name': 'relatedImageLength',
         'owner': 'Photo',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nexif:relatedImageLength',
         'title': 'relatedImageLength'} })
    relatedImageWidth: Optional[list[str]] = Field(default=None, title="relatedImageWidth", description="""tagNumber: 4097
Related image width""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#relatedImageWidth'],
         'description': 'tagNumber: 4097\nRelated image width',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:relatedImageWidth'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'interopInfo',
         'mixins': ['width'],
         'multivalued': True,
         'name': 'relatedImageWidth',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:relatedImageWidth',
         'title': 'relatedImageWidth'} })
    relatedSoundFile: Optional[list[str]] = Field(default=None, title="relatedSoundFile", description="""Related audio file
tagNumber: 40964""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#relatedSoundFile'],
         'description': 'Related audio file\ntagNumber: 40964',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:relatedSoundFile'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'relatedFile',
         'multivalued': True,
         'name': 'relatedSoundFile',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:relatedSoundFile',
         'title': 'relatedSoundFile'} })
    resolution: Optional[list[float]] = Field(default=None, title="resolution", description="""a rational number representing a resolution. Could be a subProperty of other general schema.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#resolution'],
         'description': 'a rational number representing a resolution. Could be a '
                        'subProperty of other general schema.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:resolution'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'multivalued': True,
         'name': 'resolution',
         'owner': 'Photo',
         'range': 'float',
         'required': False,
         'slot_uri': 'nexif:resolution',
         'title': 'resolution'} })
    resolutionUnit: Optional[list[str]] = Field(default=None, title="resolutionUnit", description="""tagNumber: 296
The unit for measuring XResolution and YResolution. The same unit is used for both XResolution and YResolution. If the image resolution in unknown, 2 (inches) is designated.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#resolutionUnit'],
         'description': 'tagNumber: 296\n'
                        'The unit for measuring XResolution and YResolution. The same '
                        'unit is used for both XResolution and YResolution. If the '
                        'image resolution in unknown, 2 (inches) is designated.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:resolutionUnit'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'imageDataStruct',
         'multivalued': True,
         'name': 'resolutionUnit',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:resolutionUnit',
         'title': 'resolutionUnit'} })
    rowsPerStrip: Optional[list[int]] = Field(default=None, title="rowsPerStrip", description="""tagNumber: 278
The number of rows per strip. This is the number of rows in the image of one strip when an image is divided into strips. With JPEG compressed data this designation is not needed and is omitted.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#rowsPerStrip'],
         'description': 'tagNumber: 278\n'
                        'The number of rows per strip. This is the number of rows in '
                        'the image of one strip when an image is divided into strips. '
                        'With JPEG compressed data this designation is not needed and '
                        'is omitted.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:rowsPerStrip'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'recOffset',
         'multivalued': True,
         'name': 'rowsPerStrip',
         'owner': 'Photo',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nexif:rowsPerStrip',
         'title': 'rowsPerStrip'} })
    samplesPerPixel: Optional[list[int]] = Field(default=None, title="samplesPerPixel", description="""The number of components per pixel. Since this standard applies to RGB and YCbCr images, the value set for this tag is 3. In JPEG compressed data a JPEG marker is used instead of this tag.
tagNumber: 277""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#samplesPerPixel'],
         'description': 'The number of components per pixel. Since this standard '
                        'applies to RGB and YCbCr images, the value set for this tag '
                        'is 3. In JPEG compressed data a JPEG marker is used instead '
                        'of this tag.\n'
                        'tagNumber: 277',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:samplesPerPixel'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'imageDataStruct',
         'multivalued': True,
         'name': 'samplesPerPixel',
         'owner': 'Photo',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nexif:samplesPerPixel',
         'title': 'samplesPerPixel'} })
    saturation: Optional[list[str]] = Field(default=None, title="saturation", description="""The direction of saturation processing applied by the camera when the image was shot.
tagNumber: 41993""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#saturation'],
         'description': 'The direction of saturation processing applied by the camera '
                        'when the image was shot.\n'
                        'tagNumber: 41993',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:saturation'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'saturation',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:saturation',
         'title': 'saturation'} })
    sceneCaptureType: Optional[list[str]] = Field(default=None, title="sceneCaptureType", description="""tagNumber: 41990
The type of scene that was shot. It can also be used to record the mode in which the image was shot, such as Landscape, Portrait etc. Note that this differs from the scene type (SceneType) tag.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#sceneCaptureType'],
         'description': 'tagNumber: 41990\n'
                        'The type of scene that was shot. It can also be used to '
                        'record the mode in which the image was shot, such as '
                        'Landscape, Portrait etc. Note that this differs from the '
                        'scene type (SceneType) tag.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:sceneCaptureType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'sceneCaptureType',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:sceneCaptureType',
         'title': 'sceneCaptureType'} })
    sceneType: Optional[list[str]] = Field(default=None, title="sceneType", description="""tagNumber: 41729
The type of scene. If a DSC recorded the image, this tag value shall always be set to 1, indicating that the image was directly photographed.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#sceneType'],
         'description': 'tagNumber: 41729\n'
                        'The type of scene. If a DSC recorded the image, this tag '
                        'value shall always be set to 1, indicating that the image was '
                        'directly photographed.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:sceneType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'sceneType',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:sceneType',
         'title': 'sceneType'} })
    seconds: Optional[list[str]] = Field(default=None, title="seconds", description="""a mesurement of time length with unit of second""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#seconds'],
         'description': 'a mesurement of time length with unit of second',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:seconds'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'multivalued': True,
         'name': 'seconds',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:seconds',
         'title': 'seconds'} })
    sensingMethod: Optional[list[str]] = Field(default=None, title="sensingMethod", description="""tagNumber: 41495
The image sensor type on the camera or input device, such as One-chip color area sensor etc.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#sensingMethod'],
         'description': 'tagNumber: 41495\n'
                        'The image sensor type on the camera or input device, such as '
                        'One-chip color area sensor etc.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:sensingMethod'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'sensingMethod',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:sensingMethod',
         'title': 'sensingMethod'} })
    sharpness: Optional[list[str]] = Field(default=None, title="sharpness", description="""tagNumber: 41994
The direction of sharpness processing applied by the camera when the image was shot.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#sharpness'],
         'description': 'tagNumber: 41994\n'
                        'The direction of sharpness processing applied by the camera '
                        'when the image was shot.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:sharpness'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'sharpness',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:sharpness',
         'title': 'sharpness'} })
    shutterSpeedValue: Optional[list[float]] = Field(default=None, title="shutterSpeedValue", description="""tagNumber: 37377
Shutter speed. The unit is the APEX (Additive System of Photographic Exposure) setting""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#shutterSpeedValue'],
         'description': 'tagNumber: 37377\n'
                        'Shutter speed. The unit is the APEX (Additive System of '
                        'Photographic Exposure) setting',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:shutterSpeedValue'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'shutterSpeedValue',
         'owner': 'Photo',
         'range': 'float',
         'required': False,
         'slot_uri': 'nexif:shutterSpeedValue',
         'title': 'shutterSpeedValue'} })
    software: Optional[list[str]] = Field(default=None, title="software", description="""tagNumber: 305
The name and version of the software or firmware of the camera or image input device used to generate the image.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#software'],
         'description': 'tagNumber: 305\n'
                        'The name and version of the software or firmware of the '
                        'camera or image input device used to generate the image.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:software'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'exifAttribute',
         'multivalued': True,
         'name': 'software',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:software',
         'title': 'software'} })
    spatialFrequencyResponse: Optional[list[str]] = Field(default=None, title="spatialFrequencyResponse", description="""This tag records the camera or input device spatial frequency table and SFR values in the direction of image width, image height, and diagonal direction, as specified in ISO 12233.
tagNumber: 41484""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#spatialFrequencyResponse'],
         'description': 'This tag records the camera or input device spatial frequency '
                        'table and SFR values in the direction of image width, image '
                        'height, and diagonal direction, as specified in ISO 12233.\n'
                        'tagNumber: 41484',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:spatialFrequencyResponse'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'spatialFrequencyResponse',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:spatialFrequencyResponse',
         'title': 'spatialFrequencyResponse'} })
    spectralSensitivity: Optional[list[str]] = Field(default=None, title="spectralSensitivity", description="""Indicates the spectral sensitivity of each channel of the camera used. The tag value is an ASCII string compatible with the standard developed by the ASTM Technical committee.
tagNumber: 34852""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#spectralSensitivity'],
         'description': 'Indicates the spectral sensitivity of each channel of the '
                        'camera used. The tag value is an ASCII string compatible with '
                        'the standard developed by the ASTM Technical committee.\n'
                        'tagNumber: 34852',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:spectralSensitivity'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'spectralSensitivity',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:spectralSensitivity',
         'title': 'spectralSensitivity'} })
    stripByteCounts: Optional[list[str]] = Field(default=None, title="stripByteCounts", description="""tagNumber: 279
The total number of bytes in each strip. With JPEG compressed data this designation is not needed and is omitted.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#stripByteCounts'],
         'description': 'tagNumber: 279\n'
                        'The total number of bytes in each strip. With JPEG compressed '
                        'data this designation is not needed and is omitted.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:stripByteCounts'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'recOffset',
         'multivalued': True,
         'name': 'stripByteCounts',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:stripByteCounts',
         'title': 'stripByteCounts'} })
    stripOffsets: Optional[list[str]] = Field(default=None, title="stripOffsets", description="""For each strip, the byte offset of that strip. With JPEG compressed data this designation is not needed and is omitted.
tagNumber: 273""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#stripOffsets'],
         'description': 'For each strip, the byte offset of that strip. With JPEG '
                        'compressed data this designation is not needed and is '
                        'omitted.\n'
                        'tagNumber: 273',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:stripOffsets'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'recOffset',
         'multivalued': True,
         'name': 'stripOffsets',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:stripOffsets',
         'title': 'stripOffsets'} })
    subSecTime: Optional[list[str]] = Field(default=None, title="subSecTime", description="""tagNumber: 37520
DateTime subseconds""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#subSecTime'],
         'description': 'tagNumber: 37520\nDateTime subseconds',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:subSecTime'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'dateAndOrTime',
         'mixins': ['subsecond'],
         'multivalued': True,
         'name': 'subSecTime',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:subSecTime',
         'title': 'subSecTime'} })
    subSecTimeDigitized: Optional[list[str]] = Field(default=None, title="subSecTimeDigitized", description="""tagNumber: 37522
DateTimeDigitized subseconds""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#subSecTimeDigitized'],
         'description': 'tagNumber: 37522\nDateTimeDigitized subseconds',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:subSecTimeDigitized'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'dateAndOrTime',
         'mixins': ['subsecond'],
         'multivalued': True,
         'name': 'subSecTimeDigitized',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:subSecTimeDigitized',
         'title': 'subSecTimeDigitized'} })
    subSecTimeOriginal: Optional[list[str]] = Field(default=None, title="subSecTimeOriginal", description="""tagNumber: 37521
DateTimeOriginal subseconds""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#subSecTimeOriginal'],
         'description': 'tagNumber: 37521\nDateTimeOriginal subseconds',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:subSecTimeOriginal'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'dateAndOrTime',
         'mixins': ['subsecond'],
         'multivalued': True,
         'name': 'subSecTimeOriginal',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:subSecTimeOriginal',
         'title': 'subSecTimeOriginal'} })
    subjectArea: Optional[list[str]] = Field(default=None, title="subjectArea", description="""tagNumber: 37396
The location and area of the main subject in the overall scene.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#subjectArea'],
         'description': 'tagNumber: 37396\n'
                        'The location and area of the main subject in the overall '
                        'scene.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:subjectArea'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'subjectArea',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:subjectArea',
         'title': 'subjectArea'} })
    subjectDistance: Optional[list[float]] = Field(default=None, title="subjectDistance", description="""tagNumber: 37382
The distance to the subject, given in meters. Note that if the numerator of the recorded value is FFFFFFFF.H, Infinity shall be indicated; and if the numerator is 0, Distance unknown shall be indicated.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#subjectDistance'],
         'description': 'tagNumber: 37382\n'
                        'The distance to the subject, given in meters. Note that if '
                        'the numerator of the recorded value is FFFFFFFF.H, Infinity '
                        'shall be indicated; and if the numerator is 0, Distance '
                        'unknown shall be indicated.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:subjectDistance'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'meter',
         'mixins': ['pictTaking'],
         'multivalued': True,
         'name': 'subjectDistance',
         'owner': 'Photo',
         'range': 'float',
         'required': False,
         'slot_uri': 'nexif:subjectDistance',
         'title': 'subjectDistance'} })
    subjectDistanceRange: Optional[list[str]] = Field(default=None, title="subjectDistanceRange", description="""The distance to the subject, such as Macro, Close View or Distant View.
tagNumber: 41996""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#subjectDistanceRange'],
         'description': 'The distance to the subject, such as Macro, Close View or '
                        'Distant View.\n'
                        'tagNumber: 41996',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:subjectDistanceRange'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'subjectDistanceRange',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:subjectDistanceRange',
         'title': 'subjectDistanceRange'} })
    subjectLocation: Optional[list[str]] = Field(default=None, title="subjectLocation", description="""The location of the main subject in the scene. The value of this tag represents the pixel at the center of the main subject relative to the left edge, prior to rotation processing as per the Rotation tag. The first value indicates the X column number and second indicates the Y row number.
tagNumber: 41492""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#subjectLocation'],
         'description': 'The location of the main subject in the scene. The value of '
                        'this tag represents the pixel at the center of the main '
                        'subject relative to the left edge, prior to rotation '
                        'processing as per the Rotation tag. The first value indicates '
                        'the X column number and second indicates the Y row number.\n'
                        'tagNumber: 41492',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:subjectLocation'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'subjectLocation',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:subjectLocation',
         'title': 'subjectLocation'} })
    subseconds: Optional[list[str]] = Field(default=None, title="subseconds", description="""A tag used to record fractions of seconds for a date property""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#subseconds'],
         'description': 'A tag used to record fractions of seconds for a date property',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:subseconds'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'multivalued': True,
         'name': 'subseconds',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:subseconds',
         'title': 'subseconds'} })
    tagNumber: Optional[list[str]] = Field(default=None, title="tagNumber", description="""The Exif tag number (for this schema definition)""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/identifier',
                            'http://www.kanzaki.com/ns/exif#tag_number'],
         'description': 'The Exif tag number (for this schema definition)',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:tagNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'multivalued': True,
         'name': 'tagNumber',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:tagNumber',
         'title': 'tagNumber'} })
    tagid: Optional[list[str]] = Field(default=None, title="tagid", description="""The Exif tag number with context prefix, such as IFD type or maker name (for this schema definition)""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#tagid'],
         'description': 'The Exif tag number with context prefix, such as IFD type or '
                        'maker name (for this schema definition)',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:tagid'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'tagNumber',
         'multivalued': True,
         'name': 'tagid',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:tagid',
         'title': 'tagid'} })
    transferFunction: Optional[list[str]] = Field(default=None, title="transferFunction", description="""tagNumber: 301
A transfer function for the image, described in tabular style. Normally this tag is not necessary, since color space is specified in the color space information tag (ColorSpace).""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#transferFunction'],
         'description': 'tagNumber: 301\n'
                        'A transfer function for the image, described in tabular '
                        'style. Normally this tag is not necessary, since color space '
                        'is specified in the color space information tag (ColorSpace).',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:transferFunction'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'imageDataCharacter',
         'multivalued': True,
         'name': 'transferFunction',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:transferFunction',
         'title': 'transferFunction'} })
    unknown: Optional[list[str]] = Field(default=None, title="unknown", description="""An Exif tag whose meaning is not known""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#_unknown'],
         'description': 'An Exif tag whose meaning is not known',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:unknown'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'multivalued': True,
         'name': 'unknown',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:unknown',
         'title': 'unknown'} })
    userComment: Optional[list[str]] = Field(default=None, title="userComment", description="""tagNumber: 37510
A tag for Exif users to write keywords or comments on the image besides those in ImageDescription, and without the character code limitations of the ImageDescription tag. The character code used in the UserComment tag is identified based on an ID code in a fixed 8-byte area at the start of the tag data area.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#userComment'],
         'description': 'tagNumber: 37510\n'
                        'A tag for Exif users to write keywords or comments on the '
                        'image besides those in ImageDescription, and without the '
                        'character code limitations of the ImageDescription tag. The '
                        'character code used in the UserComment tag is identified '
                        'based on an ID code in a fixed 8-byte area at the start of '
                        'the tag data area.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:userComment'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'userInfo',
         'multivalued': True,
         'name': 'userComment',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:userComment',
         'title': 'userComment'} })
    userInfo: Optional[list[str]] = Field(default=None, title="userInfo", description="""An attribute relating to User Information""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#userInfo'],
         'description': 'An attribute relating to User Information',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:userInfo'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'exifAttribute',
         'multivalued': True,
         'name': 'userInfo',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:userInfo',
         'title': 'userInfo'} })
    versionInfo: Optional[list[str]] = Field(default=None, title="versionInfo", description="""An attribute relating to Version""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#versionInfo'],
         'description': 'An attribute relating to Version',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:versionInfo'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'exifAttribute',
         'multivalued': True,
         'name': 'versionInfo',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:versionInfo',
         'title': 'versionInfo'} })
    whiteBalance: Optional[list[str]] = Field(default=None, title="whiteBalance", description="""tagNumber: 41987
The white balance mode set when the image was shot.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#whiteBalance'],
         'description': 'tagNumber: 41987\n'
                        'The white balance mode set when the image was shot.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:whiteBalance'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'pictTaking',
         'multivalued': True,
         'name': 'whiteBalance',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:whiteBalance',
         'title': 'whiteBalance'} })
    whitePoint: Optional[list[str]] = Field(default=None, title="whitePoint", description="""The chromaticity of the white point of the image. Normally this tag is not necessary, since color space is specified in the color space information tag (ColorSpace).
tagNumber: 318""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#whitePoint'],
         'description': 'The chromaticity of the white point of the image. Normally '
                        'this tag is not necessary, since color space is specified in '
                        'the color space information tag (ColorSpace).\n'
                        'tagNumber: 318',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:whitePoint'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'imageDataCharacter',
         'multivalued': True,
         'name': 'whitePoint',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:whitePoint',
         'title': 'whitePoint'} })
    width: Optional[list[int]] = Field(default=None, title="width", description="""Width of an object""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#width'],
         'description': 'Width of an object',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:width'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'length',
         'multivalued': True,
         'name': 'width',
         'owner': 'Photo',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nexif:width',
         'title': 'width'} })
    xResolution: Optional[list[float]] = Field(default=None, title="xResolution", description="""The number of pixels per ResolutionUnit in the ImageWidth direction. When the image resolution is unknown, 72 [dpi] is designated.
tagNumber: 282""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#xResolution'],
         'description': 'The number of pixels per ResolutionUnit in the ImageWidth '
                        'direction. When the image resolution is unknown, 72 [dpi] is '
                        'designated.\n'
                        'tagNumber: 282',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:xResolution'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'imageDataStruct',
         'mixins': ['resolution'],
         'multivalued': True,
         'name': 'xResolution',
         'owner': 'Photo',
         'range': 'float',
         'required': False,
         'slot_uri': 'nexif:xResolution',
         'title': 'xResolution'} })
    yCbCrCoefficients: Optional[list[str]] = Field(default=None, title="yCbCrCoefficients", description="""tagNumber: 529
The matrix coefficients for transformation from RGB to YCbCr image data.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#yCbCrCoefficients'],
         'description': 'tagNumber: 529\n'
                        'The matrix coefficients for transformation from RGB to YCbCr '
                        'image data.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:yCbCrCoefficients'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'imageDataCharacter',
         'multivalued': True,
         'name': 'yCbCrCoefficients',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:yCbCrCoefficients',
         'title': 'yCbCrCoefficients'} })
    yCbCrPositioning: Optional[list[str]] = Field(default=None, title="yCbCrPositioning", description="""The position of chrominance components in relation to the luminance component. This field is designated only for JPEG compressed data or uncompressed YCbCr data.
tagNumber: 531""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#yCbCrPositioning'],
         'description': 'The position of chrominance components in relation to the '
                        'luminance component. This field is designated only for JPEG '
                        'compressed data or uncompressed YCbCr data.\n'
                        'tagNumber: 531',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:yCbCrPositioning'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'imageDataStruct',
         'multivalued': True,
         'name': 'yCbCrPositioning',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:yCbCrPositioning',
         'title': 'yCbCrPositioning'} })
    yCbCrSubSampling: Optional[list[str]] = Field(default=None, title="yCbCrSubSampling", description="""The sampling ratio of chrominance components in relation to the luminance component. In JPEG compressed data a JPEG marker is used instead of this tag.
tagNumber: 530""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#yCbCrSubSampling'],
         'description': 'The sampling ratio of chrominance components in relation to '
                        'the luminance component. In JPEG compressed data a JPEG '
                        'marker is used instead of this tag.\n'
                        'tagNumber: 530',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:yCbCrSubSampling'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'imageDataStruct',
         'multivalued': True,
         'name': 'yCbCrSubSampling',
         'owner': 'Photo',
         'range': 'string',
         'required': False,
         'slot_uri': 'nexif:yCbCrSubSampling',
         'title': 'yCbCrSubSampling'} })
    yResolution: Optional[list[float]] = Field(default=None, title="yResolution", description="""tagNumber: 283
The number of pixels per ResolutionUnit in the ImageLength direction. The same value as XResolution is designated.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.kanzaki.com/ns/exif#yResolution'],
         'description': 'tagNumber: 283\n'
                        'The number of pixels per ResolutionUnit in the ImageLength '
                        'direction. The same value as XResolution is designated.',
         'domain': 'Photo',
         'domain_of': ['Photo'],
         'exact_mappings': ['legacy_nexif:yResolution'],
         'from_schema': 'https://w3id.org/semanticdesktop/nexif',
         'is_a': 'imageDataStruct',
         'mixins': ['resolution'],
         'multivalued': True,
         'name': 'yResolution',
         'owner': 'Photo',
         'range': 'float',
         'required': False,
         'slot_uri': 'nexif:yResolution',
         'title': 'yResolution'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Photo',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
Resource.model_rebuild()
Photo.model_rebuild()
