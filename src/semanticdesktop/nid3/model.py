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
from datetime import date as date_type, time as time_type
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
version = "0.2.0"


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
                                     'value': 'sources/v011_nid3.trig.in'},
                     'upstream_package': {'tag': 'upstream_package',
                                          'value': 'shared-desktop-ontologies'},
                     'upstream_version': {'tag': 'upstream_version',
                                          'value': '0.11.0-1'}},
     'classes': {'ID3Audio': {'broad_mappings': ['https://w3id.org/semanticdesktop/nfo#Audio'],
                              'class_uri': 'nid3:ID3Audio',
                              'description': 'A File annotated with ID3 tags. '
                                             'Implementation notes: use nie:title '
                                             'for the actual name of the piece '
                                             "(TIT2, the 'Title/Songname/Content "
                                             "description' frame); use "
                                             'nie:language for the languages of '
                                             'the text or lyrics spoken or sung in '
                                             "the audio (TLAN, the 'Language(s)' "
                                             'frame); use nie:comment for any kind '
                                             'of full text information that does '
                                             'not fit in any other frame (COMM '
                                             'frame).',
                              'exact_mappings': ['legacy_nid3:ID3Audio'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                              'is_a': 'Resource',
                              'name': 'ID3Audio',
                              'slots': ['albumTitle',
                                        'attachedPicture',
                                        'audiofileSize',
                                        'backgroundArtist',
                                        'beatsPerMinute',
                                        'comments',
                                        'commercialInformationURL',
                                        'composer',
                                        'conductor',
                                        'contentGroupDescription',
                                        'contentType',
                                        'copyrightInformationURL',
                                        'copyrightMessage',
                                        'date',
                                        'encodedBy',
                                        'encodingSettings',
                                        'fileType',
                                        'generalEncapsulatedObject',
                                        'hasSynchronizedText',
                                        'initialKey',
                                        'internationalStandardRecordingCode',
                                        'internetRadioStationName',
                                        'internetRadioStationOwner',
                                        'interpretedBy',
                                        'involvedPerson',
                                        'language',
                                        'leadArtist',
                                        'length',
                                        'licensee',
                                        'mediaType',
                                        'musicCDIdentifier',
                                        'officialArtistWebpage',
                                        'officialAudioSourceWebpage',
                                        'officialFileWebpage',
                                        'officialInternetRadioStationHomepage',
                                        'originalAlbumTitle',
                                        'originalArtist',
                                        'originalFilename',
                                        'originalReleaseYear',
                                        'originalTextWriter',
                                        'partOfSet',
                                        'paymentURL',
                                        'playlistDelay',
                                        'publisher',
                                        'publishersWebpage',
                                        'recordingDate',
                                        'recordingYear',
                                        'subtitle',
                                        'textWriter',
                                        'time',
                                        'title',
                                        'trackNumber',
                                        'uniqueFileIdentifier',
                                        'unsynchronizedTextContent',
                                        'unsynchronizedTextContentDescriptor',
                                        'userDefinedFrame'],
                              'title': 'ID3Audio'},
                 'InvolvedPerson': {'class_uri': 'nid3:InvolvedPerson',
                                    'description': 'Since there might be a lot of '
                                                   'people contributing to an '
                                                   'audio file in various ways, '
                                                   'such as musicians and '
                                                   "technicians, the 'Text "
                                                   "information frames' are often "
                                                   'insufficient to list everyone '
                                                   'involved in a project. The '
                                                   "'Involved people list' is a "
                                                   'frame containing the names of '
                                                   'those involved, and how they '
                                                   'were involved. The body simply '
                                                   'contains a terminated string '
                                                   'with the involvement directly '
                                                   'followed by a terminated '
                                                   'string with the involvee '
                                                   'followed by a new involvement '
                                                   'and so on. There may only be '
                                                   'one "IPLS" frame in each tag.\n'
                                                   'Note that in this RDF '
                                                   'representation each '
                                                   'InvolvedPerson is represented '
                                                   'with a separate instance of '
                                                   'the InvolvedPerson class and '
                                                   'with a separate involvedPerson '
                                                   'triple.',
                                    'exact_mappings': ['legacy_nid3:InvolvedPerson'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                    'is_a': 'Resource',
                                    'name': 'InvolvedPerson',
                                    'slots': ['involvedPersonContact',
                                              'involvment'],
                                    'title': 'InvolvedPerson'},
                 'SynchronizedText': {'class_uri': 'nid3:SynchronizedText',
                                      'description': 'SYLT This is another way of '
                                                     'incorporating the words, '
                                                     'said or sung lyrics, in the '
                                                     'audio file as text, this '
                                                     'time, however, in sync with '
                                                     'the audio. It might also be '
                                                     'used to describing events '
                                                     'e.g. occurring on a stage or '
                                                     'on the screen in sync with '
                                                     'the audio. The header '
                                                     'includes a content '
                                                     'descriptor, represented with '
                                                     'as terminated textstring. If '
                                                     'no descriptor is entered, '
                                                     "'Content descriptor' is $00 "
                                                     '(00) only.',
                                      'exact_mappings': ['legacy_nid3:SynchronizedText'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                      'is_a': 'Resource',
                                      'name': 'SynchronizedText',
                                      'slots': ['hasSynchronizedTextElement',
                                                'synchronizedTextContentDescriptor',
                                                'textContentType',
                                                'timestampFormat'],
                                      'title': 'SynchronizedText'},
                 'SynchronizedTextElement': {'class_uri': 'nid3:SynchronizedTextElement',
                                             'description': 'An element of the '
                                                            'synchronized text. It '
                                                            'aggregates the actual '
                                                            'text content, with '
                                                            'the timestamp.',
                                             'exact_mappings': ['legacy_nid3:SynchronizedTextElement'],
                                             'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                             'is_a': 'Resource',
                                             'name': 'SynchronizedTextElement',
                                             'slots': ['textElementContent',
                                                       'textElementTimestamp'],
                                             'title': 'SynchronizedTextElement'},
                 'UserDefinedFrame': {'class_uri': 'nid3:UserDefinedFrame',
                                      'description': 'This frame is intended for '
                                                     'one-string text information '
                                                     'concerning the audiofile in '
                                                     'a similar way to the other '
                                                     '"T"-frames. The frame body '
                                                     'consists of a description of '
                                                     'the string, represented as a '
                                                     'terminated string, followed '
                                                     'by the actual string. There '
                                                     'may be more than one "TXXX" '
                                                     'frame in each tag, but only '
                                                     'one with the same '
                                                     'description.',
                                      'exact_mappings': ['legacy_nid3:UserDefinedFrame'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                      'is_a': 'Resource',
                                      'name': 'UserDefinedFrame',
                                      'slots': ['userDefinedFrameDescription',
                                                'userDefinedFrameValue'],
                                      'title': 'UserDefinedFrame'},
                 'UserDefinedURLFrame': {'class_uri': 'nid3:UserDefinedURLFrame',
                                         'description': 'This frame is intended '
                                                        'for URL links concerning '
                                                        'the audiofile in a '
                                                        'similar way to the other '
                                                        '"W"-frames. The frame '
                                                        'body consists of a '
                                                        'description of the '
                                                        'string, represented as a '
                                                        'terminated string, '
                                                        'followed by the actual '
                                                        'URL. The URL is always '
                                                        'encoded with ISO-8859-1. '
                                                        'There may be more than '
                                                        'one "WXXX" frame in each '
                                                        'tag, but only one with '
                                                        'the same description.',
                                         'exact_mappings': ['legacy_nid3:UserDefinedURLFrame'],
                                         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                         'is_a': 'UserDefinedFrame',
                                         'name': 'UserDefinedURLFrame',
                                         'title': 'UserDefinedURLFrame'}},
     'default_prefix': 'nid3',
     'default_range': 'string',
     'description': 'The NID3 vocabulary, adapted from its upstream source.',
     'id': 'https://w3id.org/semanticdesktop/nid3',
     'imports': ['linkml:types', 'base'],
     'license': 'BSD-style terms of the upstream LICENSE (upstream offers '
                'BSD-style or CC BY-SA 3.0): https://semanticdesktop.link/licence/',
     'metamodel_version': '1.12.0',
     'name': 'nid3',
     'prefixes': {'legacy_nid3': {'prefix_prefix': 'legacy_nid3',
                                  'prefix_reference': 'http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#'},
                  'linkml': {'prefix_prefix': 'linkml',
                             'prefix_reference': 'https://w3id.org/linkml/'},
                  'nid3': {'prefix_prefix': 'nid3',
                           'prefix_reference': 'https://w3id.org/semanticdesktop/nid3#'}},
     'slots': {'albumTitle': {'description': 'TALB\n'
                                             "The 'Album/Movie/Show title' frame "
                                             'is intended for the title of the '
                                             'recording(/source of sound) which '
                                             'the audio in the file is taken from.',
                              'domain': 'ID3Audio',
                              'domain_of': ['ID3Audio'],
                              'exact_mappings': ['legacy_nid3:albumTitle'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                              'multivalued': True,
                              'name': 'albumTitle',
                              'range': 'string',
                              'required': False,
                              'slot_uri': 'nid3:albumTitle',
                              'title': 'albumTitle'},
               'attachedPicture': {'annotations': {'range_term': {'tag': 'range_term',
                                                                  'value': 'https://w3id.org/semanticdesktop/nie#DataObject'}},
                                   'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasPart'],
                                   'description': 'A picture attached to an audio '
                                                  'file. The DataObject refered to '
                                                  'by this property is usually '
                                                  'interpreted as an nfo:Image '
                                                  'Inspired by the attached '
                                                  'picture tag defined in '
                                                  'http://www.id3.org/id3v2.3.0 '
                                                  'sec. 4.15)',
                                   'domain': 'ID3Audio',
                                   'domain_of': ['ID3Audio'],
                                   'exact_mappings': ['legacy_nid3:attachedPicture'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                   'multivalued': True,
                                   'name': 'attachedPicture',
                                   'range': 'Resource',
                                   'required': False,
                                   'slot_uri': 'nid3:attachedPicture',
                                   'title': 'attachedPicture'},
               'audiofileSize': {'description': 'TSIZ\n'
                                                "The 'Size' frame contains the "
                                                'size of the audiofile in bytes, '
                                                'excluding the ID3v2 tag, '
                                                'represented as a numeric string.',
                                 'domain': 'ID3Audio',
                                 'domain_of': ['ID3Audio'],
                                 'exact_mappings': ['legacy_nid3:audiofileSize'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                 'multivalued': True,
                                 'name': 'audiofileSize',
                                 'range': 'integer',
                                 'required': False,
                                 'slot_uri': 'nid3:audiofileSize',
                                 'title': 'audiofileSize'},
               'backgroundArtist': {'annotations': {'range_term': {'tag': 'range_term',
                                                                   'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
                                    'broad_mappings': ['https://w3id.org/semanticdesktop/nco#contributor'],
                                    'description': 'TPE2\n'
                                                   'The '
                                                   "'Band/Orchestra/Accompaniment' "
                                                   'frame is used for additional '
                                                   'information about the '
                                                   'performers in the recording.',
                                    'domain': 'ID3Audio',
                                    'domain_of': ['ID3Audio'],
                                    'exact_mappings': ['legacy_nid3:backgroundArtist'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                    'multivalued': True,
                                    'name': 'backgroundArtist',
                                    'range': 'Resource',
                                    'required': False,
                                    'slot_uri': 'nid3:backgroundArtist',
                                    'title': 'backgroundArtist'},
               'beatsPerMinute': {'description': 'TBPM\n'
                                                 "The 'BPM' frame contains the "
                                                 'number of beats per minute in '
                                                 'the mainpart of the audio. The '
                                                 'BPM is an integer and '
                                                 'represented as a numerical '
                                                 'string.',
                                  'domain': 'ID3Audio',
                                  'domain_of': ['ID3Audio'],
                                  'exact_mappings': ['legacy_nid3:beatsPerMinute'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                  'multivalued': True,
                                  'name': 'beatsPerMinute',
                                  'range': 'integer',
                                  'required': False,
                                  'slot_uri': 'nid3:beatsPerMinute',
                                  'title': 'beatsPerMinute'},
               'comments': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#comment'],
                            'deprecated': 'The source marks this term as '
                                          'deprecated.',
                            'description': 'COMM - This frame is indended for any '
                                           'kind of full text information that '
                                           'does not fit in any other frame. It '
                                           'consists of a frame header followed by '
                                           'encoding, language and content '
                                           'descriptors and is ended with the '
                                           'actual comment as a text string. '
                                           'Newline characters are allowed in the '
                                           'comment text string. There may be more '
                                           'than one comment frame in each tag, '
                                           'but only one with the same language '
                                           'and content descriptor. Deprecated in '
                                           'favor of the more generic nie:comment.',
                            'domain': 'ID3Audio',
                            'domain_of': ['ID3Audio'],
                            'exact_mappings': ['legacy_nid3:comments'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                            'multivalued': True,
                            'name': 'comments',
                            'range': 'string',
                            'required': False,
                            'slot_uri': 'nid3:comments',
                            'title': 'comments'},
               'commercialInformationURL': {'description': 'WCOM\n'
                                                           "The 'Commercial "
                                                           "information' frame is "
                                                           'a URL pointing at a '
                                                           'webpage with '
                                                           'information such as '
                                                           'where the album can be '
                                                           'bought. There may be '
                                                           'more than one "WCOM" '
                                                           'frame in a tag, but '
                                                           'not with the same '
                                                           'content.',
                                            'domain': 'ID3Audio',
                                            'domain_of': ['ID3Audio'],
                                            'exact_mappings': ['legacy_nid3:commercialInformationURL'],
                                            'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                            'multivalued': True,
                                            'name': 'commercialInformationURL',
                                            'range': 'Resource',
                                            'required': False,
                                            'slot_uri': 'nid3:commercialInformationURL',
                                            'title': 'commercialInformationURL'},
               'composer': {'annotations': {'range_term': {'tag': 'range_term',
                                                           'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
                            'broad_mappings': ['https://w3id.org/semanticdesktop/nco#creator'],
                            'description': 'TCOM\n'
                                           "The 'Composer(s)' frame is intended "
                                           'for the name of the composer(s). They '
                                           'are seperated with the "/" character.\n'
                                           'Note that in the RDF representation '
                                           'each composer is represented with a '
                                           'separate triple.',
                            'domain': 'ID3Audio',
                            'domain_of': ['ID3Audio'],
                            'exact_mappings': ['legacy_nid3:composer'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                            'multivalued': True,
                            'name': 'composer',
                            'range': 'Resource',
                            'required': False,
                            'slot_uri': 'nid3:composer',
                            'title': 'composer'},
               'conductor': {'annotations': {'range_term': {'tag': 'range_term',
                                                            'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
                             'broad_mappings': ['https://w3id.org/semanticdesktop/nco#contributor'],
                             'description': 'TPE3\n'
                                            "The 'Conductor' frame is used for the "
                                            'name of the conductor.',
                             'domain': 'ID3Audio',
                             'domain_of': ['ID3Audio'],
                             'exact_mappings': ['legacy_nid3:conductor'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                             'multivalued': True,
                             'name': 'conductor',
                             'range': 'Resource',
                             'required': False,
                             'slot_uri': 'nid3:conductor',
                             'title': 'conductor'},
               'contentGroupDescription': {'description': 'TIT1\n'
                                                          "The 'Content group "
                                                          "description' frame is "
                                                          'used if the sound '
                                                          'belongs to a larger '
                                                          'category of '
                                                          'sounds/music. For '
                                                          'example, classical '
                                                          'music is often sorted '
                                                          'in different musical '
                                                          'sections (e.g. "Piano '
                                                          'Concerto", "Weather - '
                                                          'Hurricane").',
                                           'domain': 'ID3Audio',
                                           'domain_of': ['ID3Audio'],
                                           'exact_mappings': ['legacy_nid3:contentGroupDescription'],
                                           'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                           'multivalued': True,
                                           'name': 'contentGroupDescription',
                                           'range': 'string',
                                           'required': False,
                                           'slot_uri': 'nid3:contentGroupDescription',
                                           'title': 'contentGroupDescription'},
               'contentType': {'description': 'TCON\n'
                                              '\n'
                                              "The 'Content type', which "
                                              'previously was stored as a one byte '
                                              'numeric value only, is now a '
                                              'numeric string. You may use one or '
                                              'several of the types as ID3v1.1 did '
                                              'or, since the category list would '
                                              'be impossible to maintain with '
                                              'accurate and up to date categories, '
                                              'define your own. \n'
                                              '\n'
                                              'References to the ID3v1 genres can '
                                              'be made by, as first byte, enter '
                                              '"(" followed by a number from the '
                                              'genres list (appendix A) and ended '
                                              'with a ")" character. This is '
                                              'optionally followed by a '
                                              'refinement, e.g. "(21)" or '
                                              '"(4)Eurodisco". Several references '
                                              'can be made in the same frame, e.g. '
                                              '"(51)(39)". If the refinement '
                                              'should begin with a "(" character '
                                              'it should be replaced with "((", '
                                              'e.g. "((I can figure out any '
                                              'genre)" or "(55)((I think...)". The '
                                              'following new content types is '
                                              'defined in ID3v2 and is implemented '
                                              'in the same way as the numerig '
                                              'content types, e.g. "(RX)". \n'
                                              'RX    Remix \n'
                                              'CR    Cover',
                               'domain': 'ID3Audio',
                               'domain_of': ['ID3Audio'],
                               'exact_mappings': ['legacy_nid3:contentType'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                               'multivalued': True,
                               'name': 'contentType',
                               'range': 'string',
                               'required': False,
                               'slot_uri': 'nid3:contentType',
                               'title': 'contentType'},
               'copyrightInformationURL': {'description': 'WCOP\n'
                                                          "The 'Copyright/Legal "
                                                          "information' frame is a "
                                                          'URL pointing at a '
                                                          'webpage where the terms '
                                                          'of use and ownership of '
                                                          'the file is described.',
                                           'domain': 'ID3Audio',
                                           'domain_of': ['ID3Audio'],
                                           'exact_mappings': ['legacy_nid3:copyrightInformationURL'],
                                           'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                           'multivalued': True,
                                           'name': 'copyrightInformationURL',
                                           'range': 'Resource',
                                           'required': False,
                                           'slot_uri': 'nid3:copyrightInformationURL',
                                           'title': 'copyrightInformationURL'},
               'copyrightMessage': {'broad_mappings': ['http://purl.org/dc/elements/1.1/rights'],
                                    'description': 'TCOP\n'
                                                   "The 'Copyright message' frame, "
                                                   'which must begin with a year '
                                                   'and a space character (making '
                                                   'five characters), is intended '
                                                   'for the copyright holder of '
                                                   'the original sound, not the '
                                                   'audio file itself. The absence '
                                                   'of this frame means only that '
                                                   'the copyright information is '
                                                   'unavailable or has been '
                                                   'removed, and must not be '
                                                   'interpreted to mean that the '
                                                   'sound is public domain. Every '
                                                   'time this field is displayed '
                                                   'the field must be preceded '
                                                   'with "Copyright".',
                                    'domain': 'ID3Audio',
                                    'domain_of': ['ID3Audio'],
                                    'exact_mappings': ['legacy_nid3:copyrightMessage'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                    'multivalued': True,
                                    'name': 'copyrightMessage',
                                    'range': 'string',
                                    'required': False,
                                    'slot_uri': 'nid3:copyrightMessage',
                                    'title': 'copyrightMessage'},
               'date': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#contentCreated'],
                        'description': 'TDAT\n'
                                       "The 'Date' frame is a numeric string in "
                                       'the DDMM format containing the date for '
                                       'the recording. This field is always four '
                                       'characters long.',
                        'domain': 'ID3Audio',
                        'domain_of': ['ID3Audio'],
                        'exact_mappings': ['legacy_nid3:date'],
                        'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                        'multivalued': True,
                        'name': 'date',
                        'range': 'datetime',
                        'required': False,
                        'slot_uri': 'nid3:date',
                        'title': 'date'},
               'encodedBy': {'annotations': {'range_term': {'tag': 'range_term',
                                                            'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
                             'broad_mappings': ['https://w3id.org/semanticdesktop/nco#contributor'],
                             'description': 'TENC\n'
                                            "The 'Encoded by' frame contains the "
                                            'name of the person or organisation '
                                            'that encoded the audio file. This '
                                            'field may contain a copyright '
                                            'message, if the audio file also is '
                                            'copyrighted by the encoder.\n'
                                            'Note that the RDF representation '
                                            "doesn't allow the copyright message "
                                            'in this field. Please move it to the '
                                            'copyrightMessage field.',
                             'domain': 'ID3Audio',
                             'domain_of': ['ID3Audio'],
                             'exact_mappings': ['legacy_nid3:encodedBy'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                             'multivalued': True,
                             'name': 'encodedBy',
                             'range': 'Resource',
                             'required': False,
                             'slot_uri': 'nid3:encodedBy',
                             'title': 'encodedBy'},
               'encodingSettings': {'description': 'TSSE\n'
                                                   "The 'Software/Hardware and "
                                                   "settings used for encoding' "
                                                   'frame includes the used audio '
                                                   'encoder and its settings when '
                                                   'the file was encoded. Hardware '
                                                   'refers to hardware encoders, '
                                                   'not the computer on which a '
                                                   'program was run.',
                                    'domain': 'ID3Audio',
                                    'domain_of': ['ID3Audio'],
                                    'exact_mappings': ['legacy_nid3:encodingSettings'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                    'multivalued': True,
                                    'name': 'encodingSettings',
                                    'range': 'string',
                                    'required': False,
                                    'slot_uri': 'nid3:encodingSettings',
                                    'title': 'encodingSettings'},
               'fileOwner': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                 'value': 'false'},
                                             'range_term': {'tag': 'range_term',
                                                            'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
                             'broad_mappings': ['http://purl.org/dc/elements/1.1/rights'],
                             'description': 'TOWN\n'
                                            "The 'File owner/licensee' frame "
                                            'contains the name of the owner or '
                                            "licensee of the file and it's "
                                            'contents.',
                             'exact_mappings': ['legacy_nid3:fileOwner'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                             'multivalued': True,
                             'name': 'fileOwner',
                             'range': 'Resource',
                             'required': False,
                             'slot_uri': 'nid3:fileOwner',
                             'title': 'fileOwner'},
               'fileType': {'description': 'TFLT\n'
                                           "The 'File type' frame indicates which "
                                           'type of audio this tag defines. The '
                                           'following type and refinements are '
                                           'defined: \n'
                                           'MPG MPEG Audio; \n'
                                           '/1 MPEG 1/2 layer I;\n'
                                           '/2 MPEG 1/2 layer II;\n'
                                           '/3 MPEG 1/2 layer III;\n'
                                           '/2.5 MPEG 2.5;\n'
                                           '/AAC Advanced audio compression;\n'
                                           'VQF Transform-domain Weighted '
                                           'Interleave Vector Quantization;\n'
                                           'PCM Pulse Code Modulated audio;',
                            'domain': 'ID3Audio',
                            'domain_of': ['ID3Audio'],
                            'exact_mappings': ['legacy_nid3:fileType'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                            'multivalued': True,
                            'name': 'fileType',
                            'range': 'string',
                            'required': False,
                            'slot_uri': 'nid3:fileType',
                            'title': 'fileType'},
               'generalEncapsulatedObject': {'annotations': {'range_term': {'tag': 'range_term',
                                                                            'value': 'https://w3id.org/semanticdesktop/nie#DataObject'}},
                                             'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasPart'],
                                             'description': 'An arbitrary file '
                                                            'embedded in an audio '
                                                            'file. Inspired by '
                                                            'http://www.id3.org/id3v2.3.0 '
                                                            'sec. \n'
                                                            '4.16)',
                                             'domain': 'ID3Audio',
                                             'domain_of': ['ID3Audio'],
                                             'exact_mappings': ['legacy_nid3:generalEncapsulatedObject'],
                                             'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                             'multivalued': True,
                                             'name': 'generalEncapsulatedObject',
                                             'range': 'Resource',
                                             'required': False,
                                             'slot_uri': 'nid3:generalEncapsulatedObject',
                                             'title': 'generalEncapsulatedObject'},
               'hasSynchronizedText': {'description': 'Links the ID3Audio with an '
                                                      'instance of '
                                                      'SynchronizedText',
                                       'domain': 'ID3Audio',
                                       'domain_of': ['ID3Audio'],
                                       'exact_mappings': ['legacy_nid3:hasSynchronizedText'],
                                       'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                       'multivalued': True,
                                       'name': 'hasSynchronizedText',
                                       'range': 'SynchronizedText',
                                       'required': False,
                                       'slot_uri': 'nid3:hasSynchronizedText',
                                       'title': 'hasSynchronizedText'},
               'hasSynchronizedTextElement': {'description': 'Links the '
                                                             'synchronized text '
                                                             'object with the text '
                                                             'elements.',
                                              'domain': 'SynchronizedText',
                                              'domain_of': ['SynchronizedText'],
                                              'exact_mappings': ['legacy_nid3:hasSynchronizedTextElement'],
                                              'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                              'multivalued': True,
                                              'name': 'hasSynchronizedTextElement',
                                              'range': 'SynchronizedTextElement',
                                              'required': False,
                                              'slot_uri': 'nid3:hasSynchronizedTextElement',
                                              'title': 'hasSynchronizedTextElement'},
               'initialKey': {'description': 'TKEY\n'
                                             "The 'Initial key' frame contains the "
                                             'musical key in which the sound '
                                             'starts. It is represented as a '
                                             'string with a maximum length of '
                                             'three characters. The ground keys '
                                             'are represented with '
                                             '"A","B","C","D","E", "F" and "G" and '
                                             'halfkeys represented with "b" and '
                                             '"#". Minor is represented as "m". '
                                             'Example "Cbm". Off key is '
                                             'represented with an "o" only.',
                              'domain': 'ID3Audio',
                              'domain_of': ['ID3Audio'],
                              'exact_mappings': ['legacy_nid3:initialKey'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                              'multivalued': True,
                              'name': 'initialKey',
                              'range': 'string',
                              'required': False,
                              'slot_uri': 'nid3:initialKey',
                              'title': 'initialKey'},
               'internationalStandardRecordingCode': {'description': 'TSRC\n'
                                                                     "The 'ISRC' "
                                                                     'frame should '
                                                                     'contain the '
                                                                     'International '
                                                                     'Standard '
                                                                     'Recording '
                                                                     'Code (ISRC) '
                                                                     '(12 '
                                                                     'characters).',
                                                      'domain': 'ID3Audio',
                                                      'domain_of': ['ID3Audio'],
                                                      'exact_mappings': ['legacy_nid3:internationalStandardRecordingCode'],
                                                      'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                                      'multivalued': True,
                                                      'name': 'internationalStandardRecordingCode',
                                                      'range': 'string',
                                                      'required': False,
                                                      'slot_uri': 'nid3:internationalStandardRecordingCode',
                                                      'title': 'internationalStandardRecordingCode'},
               'internetRadioStationName': {'description': 'TRSN\n'
                                                           "The 'Internet radio "
                                                           "station name' frame "
                                                           'contains the name of '
                                                           'the internet radio '
                                                           'station from which the '
                                                           'audio is streamed.',
                                            'domain': 'ID3Audio',
                                            'domain_of': ['ID3Audio'],
                                            'exact_mappings': ['legacy_nid3:internetRadioStationName'],
                                            'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                            'multivalued': True,
                                            'name': 'internetRadioStationName',
                                            'range': 'string',
                                            'required': False,
                                            'slot_uri': 'nid3:internetRadioStationName',
                                            'title': 'internetRadioStationName'},
               'internetRadioStationOwner': {'annotations': {'range_term': {'tag': 'range_term',
                                                                            'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
                                             'description': 'TRSO\n'
                                                            "The 'Internet radio "
                                                            "station owner' frame "
                                                            'contains the name of '
                                                            'the owner of the '
                                                            'internet radio '
                                                            'station from which '
                                                            'the audio is '
                                                            'streamed.',
                                             'domain': 'ID3Audio',
                                             'domain_of': ['ID3Audio'],
                                             'exact_mappings': ['legacy_nid3:internetRadioStationOwner'],
                                             'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                             'multivalued': True,
                                             'name': 'internetRadioStationOwner',
                                             'range': 'Resource',
                                             'required': False,
                                             'slot_uri': 'nid3:internetRadioStationOwner',
                                             'title': 'internetRadioStationOwner'},
               'interpretedBy': {'annotations': {'range_term': {'tag': 'range_term',
                                                                'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
                                 'broad_mappings': ['https://w3id.org/semanticdesktop/nco#contributor'],
                                 'description': 'TPE4\n'
                                                "The 'Interpreted, remixed, or "
                                                "otherwise modified by' frame "
                                                'contains more information about '
                                                'the people behind a remix and '
                                                'similar interpretations of '
                                                'another existing piece.',
                                 'domain': 'ID3Audio',
                                 'domain_of': ['ID3Audio'],
                                 'exact_mappings': ['legacy_nid3:interpretedBy'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                 'multivalued': True,
                                 'name': 'interpretedBy',
                                 'range': 'Resource',
                                 'required': False,
                                 'slot_uri': 'nid3:interpretedBy',
                                 'title': 'interpretedBy'},
               'involvedPerson': {'description': 'Links an ID3 file to an '
                                                 'InvolvedPerson, an equivalent of '
                                                 'the involvedPeopleList tag. '
                                                 'Since there might be a lot of '
                                                 'people contributing to an audio '
                                                 'file in various ways, such as '
                                                 'musicians and technicians, the '
                                                 "'Text information frames' are "
                                                 'often insufficient to list '
                                                 'everyone involved in a project. '
                                                 "The 'Involved people list' is a "
                                                 'frame containing the names of '
                                                 'those involved, and how they '
                                                 'were involved. The body simply '
                                                 'contains a terminated string '
                                                 'with the involvement directly '
                                                 'followed by a terminated string '
                                                 'with the involvee followed by a '
                                                 'new involvement and so on. There '
                                                 'may only be one "IPLS" frame in '
                                                 'each tag.',
                                  'domain': 'ID3Audio',
                                  'domain_of': ['ID3Audio'],
                                  'exact_mappings': ['legacy_nid3:involvedPerson'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                  'multivalued': True,
                                  'name': 'involvedPerson',
                                  'range': 'InvolvedPerson',
                                  'required': False,
                                  'slot_uri': 'nid3:involvedPerson',
                                  'title': 'involvedPerson'},
               'involvedPersonContact': {'annotations': {'range_term': {'tag': 'range_term',
                                                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
                                         'description': 'An actual contact to the '
                                                        'involved person.',
                                         'domain': 'InvolvedPerson',
                                         'domain_of': ['InvolvedPerson'],
                                         'exact_mappings': ['legacy_nid3:involvedPersonContact'],
                                         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                         'multivalued': True,
                                         'name': 'involvedPersonContact',
                                         'range': 'Resource',
                                         'required': False,
                                         'slot_uri': 'nid3:involvedPersonContact',
                                         'title': 'involvedPersonContact'},
               'involvment': {'description': 'How was this particular person '
                                             'involved in this particular track.',
                              'domain': 'InvolvedPerson',
                              'domain_of': ['InvolvedPerson'],
                              'exact_mappings': ['legacy_nid3:involvment'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                              'multivalued': True,
                              'name': 'involvment',
                              'range': 'string',
                              'required': False,
                              'slot_uri': 'nid3:involvment',
                              'title': 'involvment'},
               'language': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#language'],
                            'deprecated': 'The source marks this term as '
                                          'deprecated.',
                            'description': 'TLAN\n'
                                           "The 'Language(s)' frame should contain "
                                           'the languages of the text or lyrics '
                                           'spoken or sung in the audio. The '
                                           'language is represented with three '
                                           'characters according to ISO-639-2. If '
                                           'more than one language is used in the '
                                           'text their language codes should '
                                           'follow according to their usage. '
                                           'Deprecated in favor of the more '
                                           'generic nie:language.',
                            'domain': 'ID3Audio',
                            'domain_of': ['ID3Audio'],
                            'exact_mappings': ['legacy_nid3:language'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                            'multivalued': True,
                            'name': 'language',
                            'range': 'string',
                            'required': False,
                            'slot_uri': 'nid3:language',
                            'title': 'language'},
               'leadArtist': {'annotations': {'range_term': {'tag': 'range_term',
                                                             'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
                              'broad_mappings': ['http://purl.org/dc/elements/1.1/creator'],
                              'description': 'TPE1\n'
                                             "The 'Lead artist(s)/Lead "
                                             'performer(s)/Soloist(s)/Performing '
                                             "group' is used for the main "
                                             'artist(s). They are seperated with '
                                             'the "/" character.',
                              'domain': 'ID3Audio',
                              'domain_of': ['ID3Audio'],
                              'exact_mappings': ['legacy_nid3:leadArtist'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                              'multivalued': True,
                              'name': 'leadArtist',
                              'range': 'Resource',
                              'required': False,
                              'slot_uri': 'nid3:leadArtist',
                              'title': 'leadArtist'},
               'length': {'description': 'TLEN\n'
                                         "The 'Length' frame contains the length "
                                         'of the audiofile in milliseconds, '
                                         'represented as a numeric string.',
                          'domain': 'ID3Audio',
                          'domain_of': ['ID3Audio'],
                          'exact_mappings': ['legacy_nid3:length'],
                          'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                          'multivalued': True,
                          'name': 'length',
                          'range': 'string',
                          'required': False,
                          'slot_uri': 'nid3:length',
                          'title': 'length'},
               'licensee': {'annotations': {'range_term': {'tag': 'range_term',
                                                           'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
                            'description': 'TOWN\n'
                                           "The 'File owner/licensee' frame "
                                           'contains the name of the owner or '
                                           "licensee of the file and it's "
                                           'contents.',
                            'domain': 'ID3Audio',
                            'domain_of': ['ID3Audio'],
                            'exact_mappings': ['legacy_nid3:licensee'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                            'multivalued': True,
                            'name': 'licensee',
                            'range': 'Resource',
                            'required': False,
                            'slot_uri': 'nid3:licensee',
                            'title': 'licensee'},
               'mediaType': {'description': 'TMED\n'
                                            "The 'Media type' frame describes from "
                                            'which media the sound originated. '
                                            'This may be a text string or a '
                                            'reference to the predefined media '
                                            'types found in the list below. '
                                            'References are made within "(" and '
                                            '")" and are optionally followed by a '
                                            'text refinement, e.g. "(MC) with four '
                                            'channels". If a text refinement '
                                            'should begin with a "(" character it '
                                            'should be replaced with "((" in the '
                                            'same way as in the "TCO" frame. '
                                            'Predefined refinements is appended '
                                            'after the media type, e.g. "(CD/A)" '
                                            'or "(VID/PAL/VHS)".\n'
                                            'See http://www.id3.org/id3v2.3.0 for '
                                            'details.',
                             'domain': 'ID3Audio',
                             'domain_of': ['ID3Audio'],
                             'exact_mappings': ['legacy_nid3:mediaType'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                             'multivalued': True,
                             'name': 'mediaType',
                             'range': 'string',
                             'required': False,
                             'slot_uri': 'nid3:mediaType',
                             'title': 'mediaType'},
               'musicCDIdentifier': {'description': 'This frame is intended for '
                                                    'music that comes from a CD, '
                                                    'so that the CD can be '
                                                    'identified in databases such '
                                                    'as the CDDB. The frame '
                                                    'consists of a binary dump of '
                                                    'the Table Of Contents, TOC, '
                                                    'from the CD, which is a '
                                                    'header of 4 bytes and then 8 '
                                                    'bytes/track on the CD plus 8 '
                                                    "bytes for the 'lead out' "
                                                    'making a maximum of 804 '
                                                    'bytes. The offset to the '
                                                    'beginning of every track on '
                                                    'the CD should be described '
                                                    'with a four bytes absolute '
                                                    'CD-frame address per track, '
                                                    'and not with absolute time. '
                                                    'This frame requires a present '
                                                    'and valid "TRCK" frame, even '
                                                    "if the CD's only got one "
                                                    'track. There may only be one '
                                                    '"MCDI" frame in each tag.',
                                     'domain': 'ID3Audio',
                                     'domain_of': ['ID3Audio'],
                                     'exact_mappings': ['legacy_nid3:musicCDIdentifier'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                     'multivalued': True,
                                     'name': 'musicCDIdentifier',
                                     'range': 'string',
                                     'required': False,
                                     'slot_uri': 'nid3:musicCDIdentifier',
                                     'title': 'musicCDIdentifier'},
               'officialArtistWebpage': {'description': 'The source gives no '
                                                        'description.',
                                         'domain': 'ID3Audio',
                                         'domain_of': ['ID3Audio'],
                                         'exact_mappings': ['legacy_nid3:officialArtistWebpage'],
                                         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                         'multivalued': True,
                                         'name': 'officialArtistWebpage',
                                         'range': 'Resource',
                                         'required': False,
                                         'slot_uri': 'nid3:officialArtistWebpage',
                                         'title': 'officialArtistWebpage'},
               'officialAudioSourceWebpage': {'description': 'WOAS\n'
                                                             "The 'Official audio "
                                                             "source webpage' "
                                                             'frame is a URL '
                                                             'pointing at the '
                                                             'official webpage for '
                                                             'the source of the '
                                                             'audio file, e.g. a '
                                                             'movie.',
                                              'domain': 'ID3Audio',
                                              'domain_of': ['ID3Audio'],
                                              'exact_mappings': ['legacy_nid3:officialAudioSourceWebpage'],
                                              'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                              'multivalued': True,
                                              'name': 'officialAudioSourceWebpage',
                                              'range': 'Resource',
                                              'required': False,
                                              'slot_uri': 'nid3:officialAudioSourceWebpage',
                                              'title': 'officialAudioSourceWebpage'},
               'officialFileWebpage': {'description': 'WOAF\n'
                                                      "The 'Official audio file "
                                                      "webpage' frame is a URL "
                                                      'pointing at a file specific '
                                                      'webpage.',
                                       'domain': 'ID3Audio',
                                       'domain_of': ['ID3Audio'],
                                       'exact_mappings': ['legacy_nid3:officialFileWebpage'],
                                       'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                       'multivalued': True,
                                       'name': 'officialFileWebpage',
                                       'range': 'Resource',
                                       'required': False,
                                       'slot_uri': 'nid3:officialFileWebpage',
                                       'title': 'officialFileWebpage'},
               'officialInternetRadioStationHomepage': {'description': 'WORS\n'
                                                                       'The '
                                                                       "'Official "
                                                                       'internet '
                                                                       'radio '
                                                                       'station '
                                                                       "homepage' "
                                                                       'contains a '
                                                                       'URL '
                                                                       'pointing '
                                                                       'at the '
                                                                       'homepage '
                                                                       'of the '
                                                                       'internet '
                                                                       'radio '
                                                                       'station.',
                                                        'domain': 'ID3Audio',
                                                        'domain_of': ['ID3Audio'],
                                                        'exact_mappings': ['legacy_nid3:officialInternetRadioStationHomepage'],
                                                        'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                                        'multivalued': True,
                                                        'name': 'officialInternetRadioStationHomepage',
                                                        'range': 'Resource',
                                                        'required': False,
                                                        'slot_uri': 'nid3:officialInternetRadioStationHomepage',
                                                        'title': 'officialInternetRadioStationHomepage'},
               'originalAlbumTitle': {'description': 'TOAL\n'
                                                     "The 'Original "
                                                     "album/movie/show title' "
                                                     'frame is intended for the '
                                                     'title of the original '
                                                     'recording (or source of '
                                                     'sound), if for example the '
                                                     'music in the file should be '
                                                     'a cover of a previously '
                                                     'released song.',
                                      'domain': 'ID3Audio',
                                      'domain_of': ['ID3Audio'],
                                      'exact_mappings': ['legacy_nid3:originalAlbumTitle'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                      'multivalued': True,
                                      'name': 'originalAlbumTitle',
                                      'range': 'string',
                                      'required': False,
                                      'slot_uri': 'nid3:originalAlbumTitle',
                                      'title': 'originalAlbumTitle'},
               'originalArtist': {'annotations': {'range_term': {'tag': 'range_term',
                                                                 'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
                                  'broad_mappings': ['https://w3id.org/semanticdesktop/nco#creator'],
                                  'description': 'TOPE\n'
                                                 "The 'Original "
                                                 "artist(s)/performer(s)' frame is "
                                                 'intended for the performer(s) of '
                                                 'the original recording, if for '
                                                 'example the music in the file '
                                                 'should be a cover of a '
                                                 'previously released song. The '
                                                 'performers are seperated with '
                                                 'the "/" character.\n'
                                                 'Note that in the RDF '
                                                 'repressentation each orignal '
                                                 'artist is represented with a '
                                                 'separate triple.',
                                  'domain': 'ID3Audio',
                                  'domain_of': ['ID3Audio'],
                                  'exact_mappings': ['legacy_nid3:originalArtist'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                  'multivalued': True,
                                  'name': 'originalArtist',
                                  'range': 'Resource',
                                  'required': False,
                                  'slot_uri': 'nid3:originalArtist',
                                  'title': 'originalArtist'},
               'originalFilename': {'description': 'TOFN\n'
                                                   "The 'Original filename' frame "
                                                   'contains the preferred '
                                                   'filename for the file, since '
                                                   "some media doesn't allow the "
                                                   'desired length of the '
                                                   'filename. The filename is case '
                                                   'sensitive and includes its '
                                                   'suffix.',
                                    'domain': 'ID3Audio',
                                    'domain_of': ['ID3Audio'],
                                    'exact_mappings': ['legacy_nid3:originalFilename'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                    'multivalued': True,
                                    'name': 'originalFilename',
                                    'range': 'string',
                                    'required': False,
                                    'slot_uri': 'nid3:originalFilename',
                                    'title': 'originalFilename'},
               'originalReleaseYear': {'description': 'TORY\n'
                                                      "The 'Original release year' "
                                                      'frame is intended for the '
                                                      'year when the original '
                                                      'recording, if for example '
                                                      'the music in the file '
                                                      'should be a cover of a '
                                                      'previously released song, '
                                                      'was released. The field is '
                                                      'formatted as in the "TYER" '
                                                      'frame.',
                                       'domain': 'ID3Audio',
                                       'domain_of': ['ID3Audio'],
                                       'exact_mappings': ['legacy_nid3:originalReleaseYear'],
                                       'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                       'multivalued': True,
                                       'name': 'originalReleaseYear',
                                       'range': 'integer',
                                       'required': False,
                                       'slot_uri': 'nid3:originalReleaseYear',
                                       'title': 'originalReleaseYear'},
               'originalTextWriter': {'annotations': {'range_term': {'tag': 'range_term',
                                                                     'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
                                      'broad_mappings': ['https://w3id.org/semanticdesktop/nco#contributor'],
                                      'description': 'TOLY\n'
                                                     "The 'Original "
                                                     "lyricist(s)/text writer(s)' "
                                                     'frame is intended for the '
                                                     'text writer(s) of the '
                                                     'original recording, if for '
                                                     'example the music in the '
                                                     'file should be a cover of a '
                                                     'previously released song. '
                                                     'The text writers are '
                                                     'seperated with the "/" '
                                                     'character.\n'
                                                     'Note that in the RDF '
                                                     'representation each original '
                                                     'lyricist is represented with '
                                                     'a separate triple.',
                                      'domain': 'ID3Audio',
                                      'domain_of': ['ID3Audio'],
                                      'exact_mappings': ['legacy_nid3:originalTextWriter'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                      'multivalued': True,
                                      'name': 'originalTextWriter',
                                      'range': 'Resource',
                                      'required': False,
                                      'slot_uri': 'nid3:originalTextWriter',
                                      'title': 'originalTextWriter'},
               'partOfSet': {'description': 'TPOS\n'
                                            "The 'Part of a set' frame is a "
                                            'numeric string that describes which '
                                            'part of a set the audio came from. '
                                            'This frame is used if the source '
                                            'described in the "TALB" frame is '
                                            'divided into several mediums, e.g. a '
                                            'double CD. The value may be extended '
                                            'with a "/" character and a numeric '
                                            'string containing the total number of '
                                            'parts in the set. E.g. "1/2".',
                             'domain': 'ID3Audio',
                             'domain_of': ['ID3Audio'],
                             'exact_mappings': ['legacy_nid3:partOfSet'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                             'multivalued': True,
                             'name': 'partOfSet',
                             'range': 'string',
                             'required': False,
                             'slot_uri': 'nid3:partOfSet',
                             'title': 'partOfSet'},
               'paymentURL': {'description': 'WPAY\n'
                                             "The 'Payment' frame is a URL "
                                             'pointing at a webpage that will '
                                             'handle the process of paying for '
                                             'this file.',
                              'domain': 'ID3Audio',
                              'domain_of': ['ID3Audio'],
                              'exact_mappings': ['legacy_nid3:paymentURL'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                              'multivalued': True,
                              'name': 'paymentURL',
                              'range': 'Resource',
                              'required': False,
                              'slot_uri': 'nid3:paymentURL',
                              'title': 'paymentURL'},
               'playlistDelay': {'description': 'TDLY\n'
                                                "The 'Playlist delay' defines the "
                                                'numbers of milliseconds of '
                                                'silence between every song in a '
                                                'playlist. The player should use '
                                                'the "ETC" frame, if present, to '
                                                'skip initial silence and silence '
                                                'at the end of the audio to match '
                                                "the 'Playlist delay' time. The "
                                                'time is represented as a numeric '
                                                'string.',
                                 'domain': 'ID3Audio',
                                 'domain_of': ['ID3Audio'],
                                 'exact_mappings': ['legacy_nid3:playlistDelay'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                 'multivalued': True,
                                 'name': 'playlistDelay',
                                 'range': 'integer',
                                 'required': False,
                                 'slot_uri': 'nid3:playlistDelay',
                                 'title': 'playlistDelay'},
               'publisher': {'annotations': {'range_term': {'tag': 'range_term',
                                                            'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
                             'broad_mappings': ['https://w3id.org/semanticdesktop/nco#publisher'],
                             'description': 'TPUB\n'
                                            "The 'Publisher' frame simply contains "
                                            'the name of the label or publisher.',
                             'domain': 'ID3Audio',
                             'domain_of': ['ID3Audio'],
                             'exact_mappings': ['legacy_nid3:publisher'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                             'multivalued': True,
                             'name': 'publisher',
                             'range': 'Resource',
                             'required': False,
                             'slot_uri': 'nid3:publisher',
                             'title': 'publisher'},
               'publishersWebpage': {'description': 'WPUB\n'
                                                    "The 'Publishers official "
                                                    "webpage' frame is a URL "
                                                    'pointing at the official '
                                                    'wepage for the publisher.',
                                     'domain': 'ID3Audio',
                                     'domain_of': ['ID3Audio'],
                                     'exact_mappings': ['legacy_nid3:publishersWebpage'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                     'multivalued': True,
                                     'name': 'publishersWebpage',
                                     'range': 'Resource',
                                     'required': False,
                                     'slot_uri': 'nid3:publishersWebpage',
                                     'title': 'publishersWebpage'},
               'recordingDate': {'description': 'TRDA\n'
                                                "The 'Recording dates' frame is a "
                                                'intended to be used as complement '
                                                'to the "TYER", "TDAT" and "TIME" '
                                                'frames. E.g. "4th-7th June, 12th '
                                                'June" in combination with the '
                                                '"TYER" frame.',
                                 'domain': 'ID3Audio',
                                 'domain_of': ['ID3Audio'],
                                 'exact_mappings': ['legacy_nid3:recordingDate'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                 'multivalued': True,
                                 'name': 'recordingDate',
                                 'range': 'string',
                                 'required': False,
                                 'slot_uri': 'nid3:recordingDate',
                                 'title': 'recordingDate'},
               'recordingYear': {'description': 'TYER\n'
                                                "The 'Year' frame is a numeric "
                                                'string with a year of the '
                                                'recording. This frames is always '
                                                'four characters long (until the '
                                                'year 10000).',
                                 'domain': 'ID3Audio',
                                 'domain_of': ['ID3Audio'],
                                 'exact_mappings': ['legacy_nid3:recordingYear'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                 'multivalued': True,
                                 'name': 'recordingYear',
                                 'range': 'integer',
                                 'required': False,
                                 'slot_uri': 'nid3:recordingYear',
                                 'title': 'recordingYear'},
               'subtitle': {'description': 'TIT3\n'
                                           "The 'Subtitle/Description refinement' "
                                           'frame is used for information directly '
                                           'related to the contents title (e.g. '
                                           '"Op. 16" or "Performed live at '
                                           'Wembley").',
                            'domain': 'ID3Audio',
                            'domain_of': ['ID3Audio'],
                            'exact_mappings': ['legacy_nid3:subtitle'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                            'multivalued': True,
                            'name': 'subtitle',
                            'range': 'string',
                            'required': False,
                            'slot_uri': 'nid3:subtitle',
                            'title': 'subtitle'},
               'synchronizedTextContentDescriptor': {'description': 'Synchronized '
                                                                    'text content '
                                                                    'descriptor. '
                                                                    'Inspired by '
                                                                    'the content '
                                                                    'descriptor '
                                                                    'part of the '
                                                                    'SYLT frame '
                                                                    'defined in '
                                                                    'ID3 2.3.0 '
                                                                    'spec sec. '
                                                                    '4.10',
                                                     'domain': 'SynchronizedText',
                                                     'domain_of': ['SynchronizedText'],
                                                     'exact_mappings': ['legacy_nid3:synchronizedTextContentDescriptor'],
                                                     'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                                     'multivalued': True,
                                                     'name': 'synchronizedTextContentDescriptor',
                                                     'range': 'string',
                                                     'required': False,
                                                     'slot_uri': 'nid3:synchronizedTextContentDescriptor',
                                                     'title': 'synchronizedTextContentDescriptor'},
               'textContentType': {'description': 'Content type: \n'
                                                  '$00     is other \n'
                                                  '$01     is lyrics\n'
                                                  '$02     is text transcription\n'
                                                  '$03     is movement/part name '
                                                  '(e.g. "Adagio")\n'
                                                  '$04     is events (e.g. "Don '
                                                  'Quijote enters the stage")\n'
                                                  '$05     is chord (e.g. "Bb F '
                                                  'Fsus")\n'
                                                  "$06     is trivia/'pop up' "
                                                  'information',
                                   'domain': 'SynchronizedText',
                                   'domain_of': ['SynchronizedText'],
                                   'exact_mappings': ['legacy_nid3:textContentType'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                   'multivalued': True,
                                   'name': 'textContentType',
                                   'range': 'string',
                                   'required': False,
                                   'slot_uri': 'nid3:textContentType',
                                   'title': 'textContentType'},
               'textElementContent': {'description': 'The source gives no '
                                                     'description.',
                                      'domain': 'SynchronizedTextElement',
                                      'domain_of': ['SynchronizedTextElement'],
                                      'exact_mappings': ['legacy_nid3:textElementContent'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                      'multivalued': True,
                                      'name': 'textElementContent',
                                      'range': 'string',
                                      'required': False,
                                      'slot_uri': 'nid3:textElementContent',
                                      'title': 'textElementContent'},
               'textElementTimestamp': {'description': "The 'time stamp' is set to "
                                                       'zero or the whole sync is '
                                                       'omitted if located '
                                                       'directly at the beginning '
                                                       'of the sound. All time '
                                                       'stamps should be sorted in '
                                                       'chronological order. The '
                                                       'sync can be considered as '
                                                       'a validator of the '
                                                       'subsequent string.',
                                        'domain': 'SynchronizedTextElement',
                                        'domain_of': ['SynchronizedTextElement'],
                                        'exact_mappings': ['legacy_nid3:textElementTimestamp'],
                                        'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                        'multivalued': True,
                                        'name': 'textElementTimestamp',
                                        'range': 'integer',
                                        'required': False,
                                        'slot_uri': 'nid3:textElementTimestamp',
                                        'title': 'textElementTimestamp'},
               'textWriter': {'annotations': {'range_term': {'tag': 'range_term',
                                                             'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
                              'broad_mappings': ['https://w3id.org/semanticdesktop/nco#contributor'],
                              'description': 'TEXT\n'
                                             "The 'Lyricist(s)/Text writer(s)' "
                                             'frame is intended for the writer(s) '
                                             'of the text or lyrics in the '
                                             'recording. They are seperated with '
                                             'the "/" character.\n'
                                             'Note that in the RDF representation '
                                             'each text writer is represented with '
                                             'a separate triple.',
                              'domain': 'ID3Audio',
                              'domain_of': ['ID3Audio'],
                              'exact_mappings': ['legacy_nid3:textWriter'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                              'multivalued': True,
                              'name': 'textWriter',
                              'range': 'Resource',
                              'required': False,
                              'slot_uri': 'nid3:textWriter',
                              'title': 'textWriter'},
               'time': {'description': 'TIME\n'
                                       "The 'Time' frame is a numeric string in "
                                       'the HHMM format containing the time for '
                                       'the recording. This field is always four '
                                       'characters long.',
                        'domain': 'ID3Audio',
                        'domain_of': ['ID3Audio'],
                        'exact_mappings': ['legacy_nid3:time'],
                        'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                        'multivalued': True,
                        'name': 'time',
                        'range': 'string',
                        'required': False,
                        'slot_uri': 'nid3:time',
                        'title': 'time'},
               'timestampFormat': {'description': 'Time stamp format is: \n'
                                                  '$01 Absolute time, 32 bit '
                                                  'sized, using MPEG frames as '
                                                  'unit\n'
                                                  '$02 Absolute time, 32 bit '
                                                  'sized, using milliseconds as '
                                                  'unit',
                                   'domain': 'SynchronizedText',
                                   'domain_of': ['SynchronizedText'],
                                   'exact_mappings': ['legacy_nid3:timestampFormat'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                   'multivalued': True,
                                   'name': 'timestampFormat',
                                   'range': 'string',
                                   'required': False,
                                   'slot_uri': 'nid3:timestampFormat',
                                   'title': 'timestampFormat'},
               'title': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#title'],
                         'deprecated': 'The source marks this term as deprecated.',
                         'description': 'TIT2\n'
                                        "The 'Title/Songname/Content description' "
                                        'frame is the actual name of the piece '
                                        '(e.g. "Adagio", "Hurricane Donna"). '
                                        'Deprecated in favor of the more generic '
                                        'nie:title.',
                         'domain': 'ID3Audio',
                         'domain_of': ['ID3Audio'],
                         'exact_mappings': ['legacy_nid3:title'],
                         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                         'multivalued': True,
                         'name': 'title',
                         'range': 'string',
                         'required': False,
                         'slot_uri': 'nid3:title',
                         'title': 'title'},
               'trackNumber': {'description': 'TRCK\n'
                                              "The 'Track number/Position in set' "
                                              'frame is a numeric string '
                                              'containing the order number of the '
                                              'audio-file on its original '
                                              'recording. This may be extended '
                                              'with a "/" character and a numeric '
                                              'string containing the total numer '
                                              'of tracks/elements on the original '
                                              'recording. E.g. "4/9".',
                               'domain': 'ID3Audio',
                               'domain_of': ['ID3Audio'],
                               'exact_mappings': ['legacy_nid3:trackNumber'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                               'multivalued': True,
                               'name': 'trackNumber',
                               'range': 'string',
                               'required': False,
                               'slot_uri': 'nid3:trackNumber',
                               'title': 'trackNumber'},
               'uniqueFileIdentifier': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#identifier'],
                                        'description': "This frame's purpose is to "
                                                       'be able to identify the '
                                                       'audio file in a database '
                                                       'that may contain more '
                                                       'information relevant to '
                                                       'the content. Since '
                                                       'standardisation of such a '
                                                       'database is beyond this '
                                                       'document, all frames begin '
                                                       'with a null-terminated '
                                                       'string with a URL '
                                                       'containing an email '
                                                       'address, or a link to a '
                                                       'location where an email '
                                                       'address can be found, that '
                                                       'belongs to the '
                                                       'organisation responsible '
                                                       'for this specific database '
                                                       'implementation. Questions '
                                                       'regarding the database '
                                                       'should be sent to the '
                                                       'indicated email address. '
                                                       'The URL should not be used '
                                                       'for the actual database '
                                                       'queries. The string '
                                                       '"http://www.id3.org/dummy/ufid.html" '
                                                       'should be used for tests. '
                                                       "Software that isn't told "
                                                       'otherwise may safely '
                                                       'remove such frames. The '
                                                       "'Owner identifier' must be "
                                                       'non-empty (more than just '
                                                       "a termination). The 'Owner "
                                                       "identifier' is then "
                                                       'followed by the actual '
                                                       'identifier, which may be '
                                                       'up to 64 bytes. There may '
                                                       'be more than one "UFID" '
                                                       'frame in a tag, but only '
                                                       "one with the same 'Owner "
                                                       "identifier'.",
                                        'domain': 'ID3Audio',
                                        'domain_of': ['ID3Audio'],
                                        'exact_mappings': ['legacy_nid3:uniqueFileIdentifier'],
                                        'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                        'multivalued': True,
                                        'name': 'uniqueFileIdentifier',
                                        'range': 'string',
                                        'required': False,
                                        'slot_uri': 'nid3:uniqueFileIdentifier',
                                        'title': 'uniqueFileIdentifier'},
               'unsynchronizedTextContent': {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#plainTextContent'],
                                             'description': 'Unsynchronized text '
                                                            'content. Inspired by '
                                                            'the content part of '
                                                            'the USLT frame '
                                                            'defined in the ID3 '
                                                            '2.3.0 Spec sec. 4.9',
                                             'domain': 'ID3Audio',
                                             'domain_of': ['ID3Audio'],
                                             'exact_mappings': ['legacy_nid3:unsynchronizedTextContent'],
                                             'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                             'multivalued': True,
                                             'name': 'unsynchronizedTextContent',
                                             'range': 'string',
                                             'required': False,
                                             'slot_uri': 'nid3:unsynchronizedTextContent',
                                             'title': 'unsynchronizedTextContent'},
               'unsynchronizedTextContentDescriptor': {'description': 'The content '
                                                                      'descriptor '
                                                                      'of the '
                                                                      'unsynchronized '
                                                                      'text. '
                                                                      'Inspired by '
                                                                      'the Content '
                                                                      'Descriptor '
                                                                      'field of '
                                                                      'the USLT '
                                                                      'frame, '
                                                                      'defined in '
                                                                      'ID3 2.3.0 '
                                                                      'Spec sec. '
                                                                      '4.9',
                                                       'domain': 'ID3Audio',
                                                       'domain_of': ['ID3Audio'],
                                                       'exact_mappings': ['legacy_nid3:unsynchronizedTextContentDescriptor'],
                                                       'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                                       'multivalued': True,
                                                       'name': 'unsynchronizedTextContentDescriptor',
                                                       'range': 'string',
                                                       'required': False,
                                                       'slot_uri': 'nid3:unsynchronizedTextContentDescriptor',
                                                       'title': 'unsynchronizedTextContentDescriptor'},
               'userDefinedFrame': {'description': 'Links the ID3 file to a '
                                                   'user-defined frame.',
                                    'domain': 'ID3Audio',
                                    'domain_of': ['ID3Audio'],
                                    'exact_mappings': ['legacy_nid3:userDefinedFrame'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                    'multivalued': True,
                                    'name': 'userDefinedFrame',
                                    'range': 'UserDefinedFrame',
                                    'required': False,
                                    'slot_uri': 'nid3:userDefinedFrame',
                                    'title': 'userDefinedFrame'},
               'userDefinedFrameDescription': {'description': 'Description of a '
                                                              'user-defined frame.',
                                               'domain': 'UserDefinedFrame',
                                               'domain_of': ['UserDefinedFrame'],
                                               'exact_mappings': ['legacy_nid3:userDefinedFrameDescription'],
                                               'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                               'multivalued': True,
                                               'name': 'userDefinedFrameDescription',
                                               'range': 'string',
                                               'required': False,
                                               'slot_uri': 'nid3:userDefinedFrameDescription',
                                               'title': 'userDefinedFrameDescription'},
               'userDefinedFrameValue': {'description': 'Value of a user-defined '
                                                        'frame.',
                                         'domain': 'UserDefinedFrame',
                                         'domain_of': ['UserDefinedFrame'],
                                         'exact_mappings': ['legacy_nid3:userDefinedFrameValue'],
                                         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
                                         'multivalued': True,
                                         'name': 'userDefinedFrameValue',
                                         'range': 'string',
                                         'required': False,
                                         'slot_uri': 'nid3:userDefinedFrameValue',
                                         'title': 'userDefinedFrameValue'}},
     'source': 'https://sources.debian.org/data/main/s/shared-desktop-ontologies/0.11.0-1/nid3/nid3.trig.in',
     'source_file': 'src/semanticdesktop/schema/nid3.yaml',
     'title': 'NID3 vocabulary',
     'version': '0.2.0'} )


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


class ID3Audio(Resource):
    """
    A File annotated with ID3 tags. Implementation notes: use nie:title for the actual name of the piece (TIT2, the 'Title/Songname/Content description' frame); use nie:language for the languages of the text or lyrics spoken or sung in the audio (TLAN, the 'Language(s)' frame); use nie:comment for any kind of full text information that does not fit in any other frame (COMM frame).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nfo#Audio'],
         'class_uri': 'nid3:ID3Audio',
         'description': 'A File annotated with ID3 tags. Implementation notes: use '
                        'nie:title for the actual name of the piece (TIT2, the '
                        "'Title/Songname/Content description' frame); use nie:language "
                        'for the languages of the text or lyrics spoken or sung in the '
                        "audio (TLAN, the 'Language(s)' frame); use nie:comment for "
                        'any kind of full text information that does not fit in any '
                        'other frame (COMM frame).',
         'exact_mappings': ['legacy_nid3:ID3Audio'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'is_a': 'Resource',
         'name': 'ID3Audio',
         'slots': ['albumTitle',
                   'attachedPicture',
                   'audiofileSize',
                   'backgroundArtist',
                   'beatsPerMinute',
                   'comments',
                   'commercialInformationURL',
                   'composer',
                   'conductor',
                   'contentGroupDescription',
                   'contentType',
                   'copyrightInformationURL',
                   'copyrightMessage',
                   'date',
                   'encodedBy',
                   'encodingSettings',
                   'fileType',
                   'generalEncapsulatedObject',
                   'hasSynchronizedText',
                   'initialKey',
                   'internationalStandardRecordingCode',
                   'internetRadioStationName',
                   'internetRadioStationOwner',
                   'interpretedBy',
                   'involvedPerson',
                   'language',
                   'leadArtist',
                   'length',
                   'licensee',
                   'mediaType',
                   'musicCDIdentifier',
                   'officialArtistWebpage',
                   'officialAudioSourceWebpage',
                   'officialFileWebpage',
                   'officialInternetRadioStationHomepage',
                   'originalAlbumTitle',
                   'originalArtist',
                   'originalFilename',
                   'originalReleaseYear',
                   'originalTextWriter',
                   'partOfSet',
                   'paymentURL',
                   'playlistDelay',
                   'publisher',
                   'publishersWebpage',
                   'recordingDate',
                   'recordingYear',
                   'subtitle',
                   'textWriter',
                   'time',
                   'title',
                   'trackNumber',
                   'uniqueFileIdentifier',
                   'unsynchronizedTextContent',
                   'unsynchronizedTextContentDescriptor',
                   'userDefinedFrame'],
         'title': 'ID3Audio'})

    albumTitle: Optional[list[str]] = Field(default=None, title="albumTitle", description="""TALB
The 'Album/Movie/Show title' frame is intended for the title of the recording(/source of sound) which the audio in the file is taken from.""", json_schema_extra = { "linkml_meta": {'description': 'TALB\n'
                        "The 'Album/Movie/Show title' frame is intended for the title "
                        'of the recording(/source of sound) which the audio in the '
                        'file is taken from.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:albumTitle'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'albumTitle',
         'owner': 'ID3Audio',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:albumTitle',
         'title': 'albumTitle'} })
    attachedPicture: Optional[list[str]] = Field(default=None, title="attachedPicture", description="""A picture attached to an audio file. The DataObject refered to by this property is usually interpreted as an nfo:Image Inspired by the attached picture tag defined in http://www.id3.org/id3v2.3.0 sec. 4.15)""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#DataObject'}},
         'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasPart'],
         'description': 'A picture attached to an audio file. The DataObject refered '
                        'to by this property is usually interpreted as an nfo:Image '
                        'Inspired by the attached picture tag defined in '
                        'http://www.id3.org/id3v2.3.0 sec. 4.15)',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:attachedPicture'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'attachedPicture',
         'owner': 'ID3Audio',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nid3:attachedPicture',
         'title': 'attachedPicture'} })
    audiofileSize: Optional[list[int]] = Field(default=None, title="audiofileSize", description="""TSIZ
The 'Size' frame contains the size of the audiofile in bytes, excluding the ID3v2 tag, represented as a numeric string.""", json_schema_extra = { "linkml_meta": {'description': 'TSIZ\n'
                        "The 'Size' frame contains the size of the audiofile in bytes, "
                        'excluding the ID3v2 tag, represented as a numeric string.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:audiofileSize'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'audiofileSize',
         'owner': 'ID3Audio',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nid3:audiofileSize',
         'title': 'audiofileSize'} })
    backgroundArtist: Optional[list[str]] = Field(default=None, title="backgroundArtist", description="""TPE2
The 'Band/Orchestra/Accompaniment' frame is used for additional information about the performers in the recording.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'broad_mappings': ['https://w3id.org/semanticdesktop/nco#contributor'],
         'description': 'TPE2\n'
                        "The 'Band/Orchestra/Accompaniment' frame is used for "
                        'additional information about the performers in the recording.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:backgroundArtist'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'backgroundArtist',
         'owner': 'ID3Audio',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nid3:backgroundArtist',
         'title': 'backgroundArtist'} })
    beatsPerMinute: Optional[list[int]] = Field(default=None, title="beatsPerMinute", description="""TBPM
The 'BPM' frame contains the number of beats per minute in the mainpart of the audio. The BPM is an integer and represented as a numerical string.""", json_schema_extra = { "linkml_meta": {'description': 'TBPM\n'
                        "The 'BPM' frame contains the number of beats per minute in "
                        'the mainpart of the audio. The BPM is an integer and '
                        'represented as a numerical string.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:beatsPerMinute'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'beatsPerMinute',
         'owner': 'ID3Audio',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nid3:beatsPerMinute',
         'title': 'beatsPerMinute'} })
    comments: Optional[list[str]] = Field(default=None, title="comments", description="""COMM - This frame is indended for any kind of full text information that does not fit in any other frame. It consists of a frame header followed by encoding, language and content descriptors and is ended with the actual comment as a text string. Newline characters are allowed in the comment text string. There may be more than one comment frame in each tag, but only one with the same language and content descriptor. Deprecated in favor of the more generic nie:comment.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#comment'],
         'deprecated': 'The source marks this term as deprecated.',
         'description': 'COMM - This frame is indended for any kind of full text '
                        'information that does not fit in any other frame. It consists '
                        'of a frame header followed by encoding, language and content '
                        'descriptors and is ended with the actual comment as a text '
                        'string. Newline characters are allowed in the comment text '
                        'string. There may be more than one comment frame in each tag, '
                        'but only one with the same language and content descriptor. '
                        'Deprecated in favor of the more generic nie:comment.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:comments'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'comments',
         'owner': 'ID3Audio',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:comments',
         'title': 'comments'} })
    commercialInformationURL: Optional[list[str]] = Field(default=None, title="commercialInformationURL", description="""WCOM
The 'Commercial information' frame is a URL pointing at a webpage with information such as where the album can be bought. There may be more than one \"WCOM\" frame in a tag, but not with the same content.""", json_schema_extra = { "linkml_meta": {'description': 'WCOM\n'
                        "The 'Commercial information' frame is a URL pointing at a "
                        'webpage with information such as where the album can be '
                        'bought. There may be more than one "WCOM" frame in a tag, but '
                        'not with the same content.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:commercialInformationURL'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'commercialInformationURL',
         'owner': 'ID3Audio',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nid3:commercialInformationURL',
         'title': 'commercialInformationURL'} })
    composer: Optional[list[str]] = Field(default=None, title="composer", description="""TCOM
The 'Composer(s)' frame is intended for the name of the composer(s). They are seperated with the \"/\" character.
Note that in the RDF representation each composer is represented with a separate triple.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'broad_mappings': ['https://w3id.org/semanticdesktop/nco#creator'],
         'description': 'TCOM\n'
                        "The 'Composer(s)' frame is intended for the name of the "
                        'composer(s). They are seperated with the "/" character.\n'
                        'Note that in the RDF representation each composer is '
                        'represented with a separate triple.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:composer'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'composer',
         'owner': 'ID3Audio',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nid3:composer',
         'title': 'composer'} })
    conductor: Optional[list[str]] = Field(default=None, title="conductor", description="""TPE3
The 'Conductor' frame is used for the name of the conductor.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'broad_mappings': ['https://w3id.org/semanticdesktop/nco#contributor'],
         'description': 'TPE3\n'
                        "The 'Conductor' frame is used for the name of the conductor.",
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:conductor'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'conductor',
         'owner': 'ID3Audio',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nid3:conductor',
         'title': 'conductor'} })
    contentGroupDescription: Optional[list[str]] = Field(default=None, title="contentGroupDescription", description="""TIT1
The 'Content group description' frame is used if the sound belongs to a larger category of sounds/music. For example, classical music is often sorted in different musical sections (e.g. \"Piano Concerto\", \"Weather - Hurricane\").""", json_schema_extra = { "linkml_meta": {'description': 'TIT1\n'
                        "The 'Content group description' frame is used if the sound "
                        'belongs to a larger category of sounds/music. For example, '
                        'classical music is often sorted in different musical sections '
                        '(e.g. "Piano Concerto", "Weather - Hurricane").',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:contentGroupDescription'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'contentGroupDescription',
         'owner': 'ID3Audio',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:contentGroupDescription',
         'title': 'contentGroupDescription'} })
    contentType: Optional[list[str]] = Field(default=None, title="contentType", description="""TCON

The 'Content type', which previously was stored as a one byte numeric value only, is now a numeric string. You may use one or several of the types as ID3v1.1 did or, since the category list would be impossible to maintain with accurate and up to date categories, define your own. 

References to the ID3v1 genres can be made by, as first byte, enter \"(\" followed by a number from the genres list (appendix A) and ended with a \")\" character. This is optionally followed by a refinement, e.g. \"(21)\" or \"(4)Eurodisco\". Several references can be made in the same frame, e.g. \"(51)(39)\". If the refinement should begin with a \"(\" character it should be replaced with \"((\", e.g. \"((I can figure out any genre)\" or \"(55)((I think...)\". The following new content types is defined in ID3v2 and is implemented in the same way as the numerig content types, e.g. \"(RX)\". 
RX    Remix 
CR    Cover""", json_schema_extra = { "linkml_meta": {'description': 'TCON\n'
                        '\n'
                        "The 'Content type', which previously was stored as a one byte "
                        'numeric value only, is now a numeric string. You may use one '
                        'or several of the types as ID3v1.1 did or, since the category '
                        'list would be impossible to maintain with accurate and up to '
                        'date categories, define your own. \n'
                        '\n'
                        'References to the ID3v1 genres can be made by, as first byte, '
                        'enter "(" followed by a number from the genres list (appendix '
                        'A) and ended with a ")" character. This is optionally '
                        'followed by a refinement, e.g. "(21)" or "(4)Eurodisco". '
                        'Several references can be made in the same frame, e.g. '
                        '"(51)(39)". If the refinement should begin with a "(" '
                        'character it should be replaced with "((", e.g. "((I can '
                        'figure out any genre)" or "(55)((I think...)". The following '
                        'new content types is defined in ID3v2 and is implemented in '
                        'the same way as the numerig content types, e.g. "(RX)". \n'
                        'RX    Remix \n'
                        'CR    Cover',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:contentType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'contentType',
         'owner': 'ID3Audio',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:contentType',
         'title': 'contentType'} })
    copyrightInformationURL: Optional[list[str]] = Field(default=None, title="copyrightInformationURL", description="""WCOP
The 'Copyright/Legal information' frame is a URL pointing at a webpage where the terms of use and ownership of the file is described.""", json_schema_extra = { "linkml_meta": {'description': 'WCOP\n'
                        "The 'Copyright/Legal information' frame is a URL pointing at "
                        'a webpage where the terms of use and ownership of the file is '
                        'described.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:copyrightInformationURL'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'copyrightInformationURL',
         'owner': 'ID3Audio',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nid3:copyrightInformationURL',
         'title': 'copyrightInformationURL'} })
    copyrightMessage: Optional[list[str]] = Field(default=None, title="copyrightMessage", description="""TCOP
The 'Copyright message' frame, which must begin with a year and a space character (making five characters), is intended for the copyright holder of the original sound, not the audio file itself. The absence of this frame means only that the copyright information is unavailable or has been removed, and must not be interpreted to mean that the sound is public domain. Every time this field is displayed the field must be preceded with \"Copyright\".""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/rights'],
         'description': 'TCOP\n'
                        "The 'Copyright message' frame, which must begin with a year "
                        'and a space character (making five characters), is intended '
                        'for the copyright holder of the original sound, not the audio '
                        'file itself. The absence of this frame means only that the '
                        'copyright information is unavailable or has been removed, and '
                        'must not be interpreted to mean that the sound is public '
                        'domain. Every time this field is displayed the field must be '
                        'preceded with "Copyright".',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:copyrightMessage'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'copyrightMessage',
         'owner': 'ID3Audio',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:copyrightMessage',
         'title': 'copyrightMessage'} })
    date: Optional[list[datetime ]] = Field(default=None, title="date", description="""TDAT
The 'Date' frame is a numeric string in the DDMM format containing the date for the recording. This field is always four characters long.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#contentCreated'],
         'description': 'TDAT\n'
                        "The 'Date' frame is a numeric string in the DDMM format "
                        'containing the date for the recording. This field is always '
                        'four characters long.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:date'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'date',
         'owner': 'ID3Audio',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nid3:date',
         'title': 'date'} })
    encodedBy: Optional[list[str]] = Field(default=None, title="encodedBy", description="""TENC
The 'Encoded by' frame contains the name of the person or organisation that encoded the audio file. This field may contain a copyright message, if the audio file also is copyrighted by the encoder.
Note that the RDF representation doesn't allow the copyright message in this field. Please move it to the copyrightMessage field.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'broad_mappings': ['https://w3id.org/semanticdesktop/nco#contributor'],
         'description': 'TENC\n'
                        "The 'Encoded by' frame contains the name of the person or "
                        'organisation that encoded the audio file. This field may '
                        'contain a copyright message, if the audio file also is '
                        'copyrighted by the encoder.\n'
                        "Note that the RDF representation doesn't allow the copyright "
                        'message in this field. Please move it to the copyrightMessage '
                        'field.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:encodedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'encodedBy',
         'owner': 'ID3Audio',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nid3:encodedBy',
         'title': 'encodedBy'} })
    encodingSettings: Optional[list[str]] = Field(default=None, title="encodingSettings", description="""TSSE
The 'Software/Hardware and settings used for encoding' frame includes the used audio encoder and its settings when the file was encoded. Hardware refers to hardware encoders, not the computer on which a program was run.""", json_schema_extra = { "linkml_meta": {'description': 'TSSE\n'
                        "The 'Software/Hardware and settings used for encoding' frame "
                        'includes the used audio encoder and its settings when the '
                        'file was encoded. Hardware refers to hardware encoders, not '
                        'the computer on which a program was run.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:encodingSettings'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'encodingSettings',
         'owner': 'ID3Audio',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:encodingSettings',
         'title': 'encodingSettings'} })
    fileType: Optional[list[str]] = Field(default=None, title="fileType", description="""TFLT
The 'File type' frame indicates which type of audio this tag defines. The following type and refinements are defined: 
MPG MPEG Audio; 
/1 MPEG 1/2 layer I;
/2 MPEG 1/2 layer II;
/3 MPEG 1/2 layer III;
/2.5 MPEG 2.5;
/AAC Advanced audio compression;
VQF Transform-domain Weighted Interleave Vector Quantization;
PCM Pulse Code Modulated audio;""", json_schema_extra = { "linkml_meta": {'description': 'TFLT\n'
                        "The 'File type' frame indicates which type of audio this tag "
                        'defines. The following type and refinements are defined: \n'
                        'MPG MPEG Audio; \n'
                        '/1 MPEG 1/2 layer I;\n'
                        '/2 MPEG 1/2 layer II;\n'
                        '/3 MPEG 1/2 layer III;\n'
                        '/2.5 MPEG 2.5;\n'
                        '/AAC Advanced audio compression;\n'
                        'VQF Transform-domain Weighted Interleave Vector '
                        'Quantization;\n'
                        'PCM Pulse Code Modulated audio;',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:fileType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'fileType',
         'owner': 'ID3Audio',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:fileType',
         'title': 'fileType'} })
    generalEncapsulatedObject: Optional[list[str]] = Field(default=None, title="generalEncapsulatedObject", description="""An arbitrary file embedded in an audio file. Inspired by http://www.id3.org/id3v2.3.0 sec. 
4.16)""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#DataObject'}},
         'broad_mappings': ['https://w3id.org/semanticdesktop/nie#hasPart'],
         'description': 'An arbitrary file embedded in an audio file. Inspired by '
                        'http://www.id3.org/id3v2.3.0 sec. \n'
                        '4.16)',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:generalEncapsulatedObject'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'generalEncapsulatedObject',
         'owner': 'ID3Audio',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nid3:generalEncapsulatedObject',
         'title': 'generalEncapsulatedObject'} })
    hasSynchronizedText: Optional[list[str]] = Field(default=None, title="hasSynchronizedText", description="""Links the ID3Audio with an instance of SynchronizedText""", json_schema_extra = { "linkml_meta": {'description': 'Links the ID3Audio with an instance of SynchronizedText',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:hasSynchronizedText'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'hasSynchronizedText',
         'owner': 'ID3Audio',
         'range': 'SynchronizedText',
         'required': False,
         'slot_uri': 'nid3:hasSynchronizedText',
         'title': 'hasSynchronizedText'} })
    initialKey: Optional[list[str]] = Field(default=None, title="initialKey", description="""TKEY
The 'Initial key' frame contains the musical key in which the sound starts. It is represented as a string with a maximum length of three characters. The ground keys are represented with \"A\",\"B\",\"C\",\"D\",\"E\", \"F\" and \"G\" and halfkeys represented with \"b\" and \"#\". Minor is represented as \"m\". Example \"Cbm\". Off key is represented with an \"o\" only.""", json_schema_extra = { "linkml_meta": {'description': 'TKEY\n'
                        "The 'Initial key' frame contains the musical key in which the "
                        'sound starts. It is represented as a string with a maximum '
                        'length of three characters. The ground keys are represented '
                        'with "A","B","C","D","E", "F" and "G" and halfkeys '
                        'represented with "b" and "#". Minor is represented as "m". '
                        'Example "Cbm". Off key is represented with an "o" only.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:initialKey'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'initialKey',
         'owner': 'ID3Audio',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:initialKey',
         'title': 'initialKey'} })
    internationalStandardRecordingCode: Optional[list[str]] = Field(default=None, title="internationalStandardRecordingCode", description="""TSRC
The 'ISRC' frame should contain the International Standard Recording Code (ISRC) (12 characters).""", json_schema_extra = { "linkml_meta": {'description': 'TSRC\n'
                        "The 'ISRC' frame should contain the International Standard "
                        'Recording Code (ISRC) (12 characters).',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:internationalStandardRecordingCode'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'internationalStandardRecordingCode',
         'owner': 'ID3Audio',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:internationalStandardRecordingCode',
         'title': 'internationalStandardRecordingCode'} })
    internetRadioStationName: Optional[list[str]] = Field(default=None, title="internetRadioStationName", description="""TRSN
The 'Internet radio station name' frame contains the name of the internet radio station from which the audio is streamed.""", json_schema_extra = { "linkml_meta": {'description': 'TRSN\n'
                        "The 'Internet radio station name' frame contains the name of "
                        'the internet radio station from which the audio is streamed.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:internetRadioStationName'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'internetRadioStationName',
         'owner': 'ID3Audio',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:internetRadioStationName',
         'title': 'internetRadioStationName'} })
    internetRadioStationOwner: Optional[list[str]] = Field(default=None, title="internetRadioStationOwner", description="""TRSO
The 'Internet radio station owner' frame contains the name of the owner of the internet radio station from which the audio is streamed.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'description': 'TRSO\n'
                        "The 'Internet radio station owner' frame contains the name of "
                        'the owner of the internet radio station from which the audio '
                        'is streamed.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:internetRadioStationOwner'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'internetRadioStationOwner',
         'owner': 'ID3Audio',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nid3:internetRadioStationOwner',
         'title': 'internetRadioStationOwner'} })
    interpretedBy: Optional[list[str]] = Field(default=None, title="interpretedBy", description="""TPE4
The 'Interpreted, remixed, or otherwise modified by' frame contains more information about the people behind a remix and similar interpretations of another existing piece.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'broad_mappings': ['https://w3id.org/semanticdesktop/nco#contributor'],
         'description': 'TPE4\n'
                        "The 'Interpreted, remixed, or otherwise modified by' frame "
                        'contains more information about the people behind a remix and '
                        'similar interpretations of another existing piece.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:interpretedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'interpretedBy',
         'owner': 'ID3Audio',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nid3:interpretedBy',
         'title': 'interpretedBy'} })
    involvedPerson: Optional[list[str]] = Field(default=None, title="involvedPerson", description="""Links an ID3 file to an InvolvedPerson, an equivalent of the involvedPeopleList tag. Since there might be a lot of people contributing to an audio file in various ways, such as musicians and technicians, the 'Text information frames' are often insufficient to list everyone involved in a project. The 'Involved people list' is a frame containing the names of those involved, and how they were involved. The body simply contains a terminated string with the involvement directly followed by a terminated string with the involvee followed by a new involvement and so on. There may only be one \"IPLS\" frame in each tag.""", json_schema_extra = { "linkml_meta": {'description': 'Links an ID3 file to an InvolvedPerson, an equivalent of the '
                        'involvedPeopleList tag. Since there might be a lot of people '
                        'contributing to an audio file in various ways, such as '
                        "musicians and technicians, the 'Text information frames' are "
                        'often insufficient to list everyone involved in a project. '
                        "The 'Involved people list' is a frame containing the names of "
                        'those involved, and how they were involved. The body simply '
                        'contains a terminated string with the involvement directly '
                        'followed by a terminated string with the involvee followed by '
                        'a new involvement and so on. There may only be one "IPLS" '
                        'frame in each tag.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:involvedPerson'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'involvedPerson',
         'owner': 'ID3Audio',
         'range': 'InvolvedPerson',
         'required': False,
         'slot_uri': 'nid3:involvedPerson',
         'title': 'involvedPerson'} })
    language: Optional[list[str]] = Field(default=None, title="language", description="""TLAN
The 'Language(s)' frame should contain the languages of the text or lyrics spoken or sung in the audio. The language is represented with three characters according to ISO-639-2. If more than one language is used in the text their language codes should follow according to their usage. Deprecated in favor of the more generic nie:language.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#language'],
         'deprecated': 'The source marks this term as deprecated.',
         'description': 'TLAN\n'
                        "The 'Language(s)' frame should contain the languages of the "
                        'text or lyrics spoken or sung in the audio. The language is '
                        'represented with three characters according to ISO-639-2. If '
                        'more than one language is used in the text their language '
                        'codes should follow according to their usage. Deprecated in '
                        'favor of the more generic nie:language.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:language'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'language',
         'owner': 'ID3Audio',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:language',
         'title': 'language'} })
    leadArtist: Optional[list[str]] = Field(default=None, title="leadArtist", description="""TPE1
The 'Lead artist(s)/Lead performer(s)/Soloist(s)/Performing group' is used for the main artist(s). They are seperated with the \"/\" character.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'broad_mappings': ['http://purl.org/dc/elements/1.1/creator'],
         'description': 'TPE1\n'
                        "The 'Lead artist(s)/Lead performer(s)/Soloist(s)/Performing "
                        "group' is used for the main artist(s). They are seperated "
                        'with the "/" character.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:leadArtist'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'leadArtist',
         'owner': 'ID3Audio',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nid3:leadArtist',
         'title': 'leadArtist'} })
    length: Optional[list[str]] = Field(default=None, title="length", description="""TLEN
The 'Length' frame contains the length of the audiofile in milliseconds, represented as a numeric string.""", json_schema_extra = { "linkml_meta": {'description': 'TLEN\n'
                        "The 'Length' frame contains the length of the audiofile in "
                        'milliseconds, represented as a numeric string.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:length'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'length',
         'owner': 'ID3Audio',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:length',
         'title': 'length'} })
    licensee: Optional[list[str]] = Field(default=None, title="licensee", description="""TOWN
The 'File owner/licensee' frame contains the name of the owner or licensee of the file and it's contents.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'description': 'TOWN\n'
                        "The 'File owner/licensee' frame contains the name of the "
                        "owner or licensee of the file and it's contents.",
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:licensee'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'licensee',
         'owner': 'ID3Audio',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nid3:licensee',
         'title': 'licensee'} })
    mediaType: Optional[list[str]] = Field(default=None, title="mediaType", description="""TMED
The 'Media type' frame describes from which media the sound originated. This may be a text string or a reference to the predefined media types found in the list below. References are made within \"(\" and \")\" and are optionally followed by a text refinement, e.g. \"(MC) with four channels\". If a text refinement should begin with a \"(\" character it should be replaced with \"((\" in the same way as in the \"TCO\" frame. Predefined refinements is appended after the media type, e.g. \"(CD/A)\" or \"(VID/PAL/VHS)\".
See http://www.id3.org/id3v2.3.0 for details.""", json_schema_extra = { "linkml_meta": {'description': 'TMED\n'
                        "The 'Media type' frame describes from which media the sound "
                        'originated. This may be a text string or a reference to the '
                        'predefined media types found in the list below. References '
                        'are made within "(" and ")" and are optionally followed by a '
                        'text refinement, e.g. "(MC) with four channels". If a text '
                        'refinement should begin with a "(" character it should be '
                        'replaced with "((" in the same way as in the "TCO" frame. '
                        'Predefined refinements is appended after the media type, e.g. '
                        '"(CD/A)" or "(VID/PAL/VHS)".\n'
                        'See http://www.id3.org/id3v2.3.0 for details.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:mediaType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'mediaType',
         'owner': 'ID3Audio',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:mediaType',
         'title': 'mediaType'} })
    musicCDIdentifier: Optional[list[str]] = Field(default=None, title="musicCDIdentifier", description="""This frame is intended for music that comes from a CD, so that the CD can be identified in databases such as the CDDB. The frame consists of a binary dump of the Table Of Contents, TOC, from the CD, which is a header of 4 bytes and then 8 bytes/track on the CD plus 8 bytes for the 'lead out' making a maximum of 804 bytes. The offset to the beginning of every track on the CD should be described with a four bytes absolute CD-frame address per track, and not with absolute time. This frame requires a present and valid \"TRCK\" frame, even if the CD's only got one track. There may only be one \"MCDI\" frame in each tag.""", json_schema_extra = { "linkml_meta": {'description': 'This frame is intended for music that comes from a CD, so '
                        'that the CD can be identified in databases such as the CDDB. '
                        'The frame consists of a binary dump of the Table Of Contents, '
                        'TOC, from the CD, which is a header of 4 bytes and then 8 '
                        "bytes/track on the CD plus 8 bytes for the 'lead out' making "
                        'a maximum of 804 bytes. The offset to the beginning of every '
                        'track on the CD should be described with a four bytes '
                        'absolute CD-frame address per track, and not with absolute '
                        'time. This frame requires a present and valid "TRCK" frame, '
                        "even if the CD's only got one track. There may only be one "
                        '"MCDI" frame in each tag.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:musicCDIdentifier'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'musicCDIdentifier',
         'owner': 'ID3Audio',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:musicCDIdentifier',
         'title': 'musicCDIdentifier'} })
    officialArtistWebpage: Optional[list[str]] = Field(default=None, title="officialArtistWebpage", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:officialArtistWebpage'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'officialArtistWebpage',
         'owner': 'ID3Audio',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nid3:officialArtistWebpage',
         'title': 'officialArtistWebpage'} })
    officialAudioSourceWebpage: Optional[list[str]] = Field(default=None, title="officialAudioSourceWebpage", description="""WOAS
The 'Official audio source webpage' frame is a URL pointing at the official webpage for the source of the audio file, e.g. a movie.""", json_schema_extra = { "linkml_meta": {'description': 'WOAS\n'
                        "The 'Official audio source webpage' frame is a URL pointing "
                        'at the official webpage for the source of the audio file, '
                        'e.g. a movie.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:officialAudioSourceWebpage'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'officialAudioSourceWebpage',
         'owner': 'ID3Audio',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nid3:officialAudioSourceWebpage',
         'title': 'officialAudioSourceWebpage'} })
    officialFileWebpage: Optional[list[str]] = Field(default=None, title="officialFileWebpage", description="""WOAF
The 'Official audio file webpage' frame is a URL pointing at a file specific webpage.""", json_schema_extra = { "linkml_meta": {'description': 'WOAF\n'
                        "The 'Official audio file webpage' frame is a URL pointing at "
                        'a file specific webpage.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:officialFileWebpage'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'officialFileWebpage',
         'owner': 'ID3Audio',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nid3:officialFileWebpage',
         'title': 'officialFileWebpage'} })
    officialInternetRadioStationHomepage: Optional[list[str]] = Field(default=None, title="officialInternetRadioStationHomepage", description="""WORS
The 'Official internet radio station homepage' contains a URL pointing at the homepage of the internet radio station.""", json_schema_extra = { "linkml_meta": {'description': 'WORS\n'
                        "The 'Official internet radio station homepage' contains a URL "
                        'pointing at the homepage of the internet radio station.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:officialInternetRadioStationHomepage'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'officialInternetRadioStationHomepage',
         'owner': 'ID3Audio',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nid3:officialInternetRadioStationHomepage',
         'title': 'officialInternetRadioStationHomepage'} })
    originalAlbumTitle: Optional[list[str]] = Field(default=None, title="originalAlbumTitle", description="""TOAL
The 'Original album/movie/show title' frame is intended for the title of the original recording (or source of sound), if for example the music in the file should be a cover of a previously released song.""", json_schema_extra = { "linkml_meta": {'description': 'TOAL\n'
                        "The 'Original album/movie/show title' frame is intended for "
                        'the title of the original recording (or source of sound), if '
                        'for example the music in the file should be a cover of a '
                        'previously released song.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:originalAlbumTitle'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'originalAlbumTitle',
         'owner': 'ID3Audio',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:originalAlbumTitle',
         'title': 'originalAlbumTitle'} })
    originalArtist: Optional[list[str]] = Field(default=None, title="originalArtist", description="""TOPE
The 'Original artist(s)/performer(s)' frame is intended for the performer(s) of the original recording, if for example the music in the file should be a cover of a previously released song. The performers are seperated with the \"/\" character.
Note that in the RDF repressentation each orignal artist is represented with a separate triple.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'broad_mappings': ['https://w3id.org/semanticdesktop/nco#creator'],
         'description': 'TOPE\n'
                        "The 'Original artist(s)/performer(s)' frame is intended for "
                        'the performer(s) of the original recording, if for example '
                        'the music in the file should be a cover of a previously '
                        'released song. The performers are seperated with the "/" '
                        'character.\n'
                        'Note that in the RDF repressentation each orignal artist is '
                        'represented with a separate triple.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:originalArtist'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'originalArtist',
         'owner': 'ID3Audio',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nid3:originalArtist',
         'title': 'originalArtist'} })
    originalFilename: Optional[list[str]] = Field(default=None, title="originalFilename", description="""TOFN
The 'Original filename' frame contains the preferred filename for the file, since some media doesn't allow the desired length of the filename. The filename is case sensitive and includes its suffix.""", json_schema_extra = { "linkml_meta": {'description': 'TOFN\n'
                        "The 'Original filename' frame contains the preferred filename "
                        "for the file, since some media doesn't allow the desired "
                        'length of the filename. The filename is case sensitive and '
                        'includes its suffix.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:originalFilename'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'originalFilename',
         'owner': 'ID3Audio',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:originalFilename',
         'title': 'originalFilename'} })
    originalReleaseYear: Optional[list[int]] = Field(default=None, title="originalReleaseYear", description="""TORY
The 'Original release year' frame is intended for the year when the original recording, if for example the music in the file should be a cover of a previously released song, was released. The field is formatted as in the \"TYER\" frame.""", json_schema_extra = { "linkml_meta": {'description': 'TORY\n'
                        "The 'Original release year' frame is intended for the year "
                        'when the original recording, if for example the music in the '
                        'file should be a cover of a previously released song, was '
                        'released. The field is formatted as in the "TYER" frame.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:originalReleaseYear'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'originalReleaseYear',
         'owner': 'ID3Audio',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nid3:originalReleaseYear',
         'title': 'originalReleaseYear'} })
    originalTextWriter: Optional[list[str]] = Field(default=None, title="originalTextWriter", description="""TOLY
The 'Original lyricist(s)/text writer(s)' frame is intended for the text writer(s) of the original recording, if for example the music in the file should be a cover of a previously released song. The text writers are seperated with the \"/\" character.
Note that in the RDF representation each original lyricist is represented with a separate triple.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'broad_mappings': ['https://w3id.org/semanticdesktop/nco#contributor'],
         'description': 'TOLY\n'
                        "The 'Original lyricist(s)/text writer(s)' frame is intended "
                        'for the text writer(s) of the original recording, if for '
                        'example the music in the file should be a cover of a '
                        'previously released song. The text writers are seperated with '
                        'the "/" character.\n'
                        'Note that in the RDF representation each original lyricist is '
                        'represented with a separate triple.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:originalTextWriter'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'originalTextWriter',
         'owner': 'ID3Audio',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nid3:originalTextWriter',
         'title': 'originalTextWriter'} })
    partOfSet: Optional[list[str]] = Field(default=None, title="partOfSet", description="""TPOS
The 'Part of a set' frame is a numeric string that describes which part of a set the audio came from. This frame is used if the source described in the \"TALB\" frame is divided into several mediums, e.g. a double CD. The value may be extended with a \"/\" character and a numeric string containing the total number of parts in the set. E.g. \"1/2\".""", json_schema_extra = { "linkml_meta": {'description': 'TPOS\n'
                        "The 'Part of a set' frame is a numeric string that describes "
                        'which part of a set the audio came from. This frame is used '
                        'if the source described in the "TALB" frame is divided into '
                        'several mediums, e.g. a double CD. The value may be extended '
                        'with a "/" character and a numeric string containing the '
                        'total number of parts in the set. E.g. "1/2".',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:partOfSet'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'partOfSet',
         'owner': 'ID3Audio',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:partOfSet',
         'title': 'partOfSet'} })
    paymentURL: Optional[list[str]] = Field(default=None, title="paymentURL", description="""WPAY
The 'Payment' frame is a URL pointing at a webpage that will handle the process of paying for this file.""", json_schema_extra = { "linkml_meta": {'description': 'WPAY\n'
                        "The 'Payment' frame is a URL pointing at a webpage that will "
                        'handle the process of paying for this file.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:paymentURL'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'paymentURL',
         'owner': 'ID3Audio',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nid3:paymentURL',
         'title': 'paymentURL'} })
    playlistDelay: Optional[list[int]] = Field(default=None, title="playlistDelay", description="""TDLY
The 'Playlist delay' defines the numbers of milliseconds of silence between every song in a playlist. The player should use the \"ETC\" frame, if present, to skip initial silence and silence at the end of the audio to match the 'Playlist delay' time. The time is represented as a numeric string.""", json_schema_extra = { "linkml_meta": {'description': 'TDLY\n'
                        "The 'Playlist delay' defines the numbers of milliseconds of "
                        'silence between every song in a playlist. The player should '
                        'use the "ETC" frame, if present, to skip initial silence and '
                        "silence at the end of the audio to match the 'Playlist delay' "
                        'time. The time is represented as a numeric string.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:playlistDelay'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'playlistDelay',
         'owner': 'ID3Audio',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nid3:playlistDelay',
         'title': 'playlistDelay'} })
    publisher: Optional[list[str]] = Field(default=None, title="publisher", description="""TPUB
The 'Publisher' frame simply contains the name of the label or publisher.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'broad_mappings': ['https://w3id.org/semanticdesktop/nco#publisher'],
         'description': 'TPUB\n'
                        "The 'Publisher' frame simply contains the name of the label "
                        'or publisher.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:publisher'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'publisher',
         'owner': 'ID3Audio',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nid3:publisher',
         'title': 'publisher'} })
    publishersWebpage: Optional[list[str]] = Field(default=None, title="publishersWebpage", description="""WPUB
The 'Publishers official webpage' frame is a URL pointing at the official wepage for the publisher.""", json_schema_extra = { "linkml_meta": {'description': 'WPUB\n'
                        "The 'Publishers official webpage' frame is a URL pointing at "
                        'the official wepage for the publisher.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:publishersWebpage'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'publishersWebpage',
         'owner': 'ID3Audio',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nid3:publishersWebpage',
         'title': 'publishersWebpage'} })
    recordingDate: Optional[list[str]] = Field(default=None, title="recordingDate", description="""TRDA
The 'Recording dates' frame is a intended to be used as complement to the \"TYER\", \"TDAT\" and \"TIME\" frames. E.g. \"4th-7th June, 12th June\" in combination with the \"TYER\" frame.""", json_schema_extra = { "linkml_meta": {'description': 'TRDA\n'
                        "The 'Recording dates' frame is a intended to be used as "
                        'complement to the "TYER", "TDAT" and "TIME" frames. E.g. '
                        '"4th-7th June, 12th June" in combination with the "TYER" '
                        'frame.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:recordingDate'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'recordingDate',
         'owner': 'ID3Audio',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:recordingDate',
         'title': 'recordingDate'} })
    recordingYear: Optional[list[int]] = Field(default=None, title="recordingYear", description="""TYER
The 'Year' frame is a numeric string with a year of the recording. This frames is always four characters long (until the year 10000).""", json_schema_extra = { "linkml_meta": {'description': 'TYER\n'
                        "The 'Year' frame is a numeric string with a year of the "
                        'recording. This frames is always four characters long (until '
                        'the year 10000).',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:recordingYear'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'recordingYear',
         'owner': 'ID3Audio',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nid3:recordingYear',
         'title': 'recordingYear'} })
    subtitle: Optional[list[str]] = Field(default=None, title="subtitle", description="""TIT3
The 'Subtitle/Description refinement' frame is used for information directly related to the contents title (e.g. \"Op. 16\" or \"Performed live at Wembley\").""", json_schema_extra = { "linkml_meta": {'description': 'TIT3\n'
                        "The 'Subtitle/Description refinement' frame is used for "
                        'information directly related to the contents title (e.g. "Op. '
                        '16" or "Performed live at Wembley").',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:subtitle'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'subtitle',
         'owner': 'ID3Audio',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:subtitle',
         'title': 'subtitle'} })
    textWriter: Optional[list[str]] = Field(default=None, title="textWriter", description="""TEXT
The 'Lyricist(s)/Text writer(s)' frame is intended for the writer(s) of the text or lyrics in the recording. They are seperated with the \"/\" character.
Note that in the RDF representation each text writer is represented with a separate triple.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'broad_mappings': ['https://w3id.org/semanticdesktop/nco#contributor'],
         'description': 'TEXT\n'
                        "The 'Lyricist(s)/Text writer(s)' frame is intended for the "
                        'writer(s) of the text or lyrics in the recording. They are '
                        'seperated with the "/" character.\n'
                        'Note that in the RDF representation each text writer is '
                        'represented with a separate triple.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:textWriter'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'textWriter',
         'owner': 'ID3Audio',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nid3:textWriter',
         'title': 'textWriter'} })
    time: Optional[list[str]] = Field(default=None, title="time", description="""TIME
The 'Time' frame is a numeric string in the HHMM format containing the time for the recording. This field is always four characters long.""", json_schema_extra = { "linkml_meta": {'description': 'TIME\n'
                        "The 'Time' frame is a numeric string in the HHMM format "
                        'containing the time for the recording. This field is always '
                        'four characters long.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:time'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'time',
         'owner': 'ID3Audio',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:time',
         'title': 'time'} })
    title: Optional[list[str]] = Field(default=None, title="title", description="""TIT2
The 'Title/Songname/Content description' frame is the actual name of the piece (e.g. \"Adagio\", \"Hurricane Donna\"). Deprecated in favor of the more generic nie:title.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#title'],
         'deprecated': 'The source marks this term as deprecated.',
         'description': 'TIT2\n'
                        "The 'Title/Songname/Content description' frame is the actual "
                        'name of the piece (e.g. "Adagio", "Hurricane Donna"). '
                        'Deprecated in favor of the more generic nie:title.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:title'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'title',
         'owner': 'ID3Audio',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:title',
         'title': 'title'} })
    trackNumber: Optional[list[str]] = Field(default=None, title="trackNumber", description="""TRCK
The 'Track number/Position in set' frame is a numeric string containing the order number of the audio-file on its original recording. This may be extended with a \"/\" character and a numeric string containing the total numer of tracks/elements on the original recording. E.g. \"4/9\".""", json_schema_extra = { "linkml_meta": {'description': 'TRCK\n'
                        "The 'Track number/Position in set' frame is a numeric string "
                        'containing the order number of the audio-file on its original '
                        'recording. This may be extended with a "/" character and a '
                        'numeric string containing the total numer of tracks/elements '
                        'on the original recording. E.g. "4/9".',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:trackNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'trackNumber',
         'owner': 'ID3Audio',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:trackNumber',
         'title': 'trackNumber'} })
    uniqueFileIdentifier: Optional[list[str]] = Field(default=None, title="uniqueFileIdentifier", description="""This frame's purpose is to be able to identify the audio file in a database that may contain more information relevant to the content. Since standardisation of such a database is beyond this document, all frames begin with a null-terminated string with a URL containing an email address, or a link to a location where an email address can be found, that belongs to the organisation responsible for this specific database implementation. Questions regarding the database should be sent to the indicated email address. The URL should not be used for the actual database queries. The string \"http://www.id3.org/dummy/ufid.html\" should be used for tests. Software that isn't told otherwise may safely remove such frames. The 'Owner identifier' must be non-empty (more than just a termination). The 'Owner identifier' is then followed by the actual identifier, which may be up to 64 bytes. There may be more than one \"UFID\" frame in a tag, but only one with the same 'Owner identifier'.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#identifier'],
         'description': "This frame's purpose is to be able to identify the audio file "
                        'in a database that may contain more information relevant to '
                        'the content. Since standardisation of such a database is '
                        'beyond this document, all frames begin with a null-terminated '
                        'string with a URL containing an email address, or a link to a '
                        'location where an email address can be found, that belongs to '
                        'the organisation responsible for this specific database '
                        'implementation. Questions regarding the database should be '
                        'sent to the indicated email address. The URL should not be '
                        'used for the actual database queries. The string '
                        '"http://www.id3.org/dummy/ufid.html" should be used for '
                        "tests. Software that isn't told otherwise may safely remove "
                        "such frames. The 'Owner identifier' must be non-empty (more "
                        "than just a termination). The 'Owner identifier' is then "
                        'followed by the actual identifier, which may be up to 64 '
                        'bytes. There may be more than one "UFID" frame in a tag, but '
                        "only one with the same 'Owner identifier'.",
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:uniqueFileIdentifier'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'uniqueFileIdentifier',
         'owner': 'ID3Audio',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:uniqueFileIdentifier',
         'title': 'uniqueFileIdentifier'} })
    unsynchronizedTextContent: Optional[list[str]] = Field(default=None, title="unsynchronizedTextContent", description="""Unsynchronized text content. Inspired by the content part of the USLT frame defined in the ID3 2.3.0 Spec sec. 4.9""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nie#plainTextContent'],
         'description': 'Unsynchronized text content. Inspired by the content part of '
                        'the USLT frame defined in the ID3 2.3.0 Spec sec. 4.9',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:unsynchronizedTextContent'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'unsynchronizedTextContent',
         'owner': 'ID3Audio',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:unsynchronizedTextContent',
         'title': 'unsynchronizedTextContent'} })
    unsynchronizedTextContentDescriptor: Optional[list[str]] = Field(default=None, title="unsynchronizedTextContentDescriptor", description="""The content descriptor of the unsynchronized text. Inspired by the Content Descriptor field of the USLT frame, defined in ID3 2.3.0 Spec sec. 4.9""", json_schema_extra = { "linkml_meta": {'description': 'The content descriptor of the unsynchronized text. Inspired '
                        'by the Content Descriptor field of the USLT frame, defined in '
                        'ID3 2.3.0 Spec sec. 4.9',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:unsynchronizedTextContentDescriptor'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'unsynchronizedTextContentDescriptor',
         'owner': 'ID3Audio',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:unsynchronizedTextContentDescriptor',
         'title': 'unsynchronizedTextContentDescriptor'} })
    userDefinedFrame: Optional[list[str]] = Field(default=None, title="userDefinedFrame", description="""Links the ID3 file to a user-defined frame.""", json_schema_extra = { "linkml_meta": {'description': 'Links the ID3 file to a user-defined frame.',
         'domain': 'ID3Audio',
         'domain_of': ['ID3Audio'],
         'exact_mappings': ['legacy_nid3:userDefinedFrame'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'userDefinedFrame',
         'owner': 'ID3Audio',
         'range': 'UserDefinedFrame',
         'required': False,
         'slot_uri': 'nid3:userDefinedFrame',
         'title': 'userDefinedFrame'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'ID3Audio',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class InvolvedPerson(Resource):
    """
    Since there might be a lot of people contributing to an audio file in various ways, such as musicians and technicians, the 'Text information frames' are often insufficient to list everyone involved in a project. The 'Involved people list' is a frame containing the names of those involved, and how they were involved. The body simply contains a terminated string with the involvement directly followed by a terminated string with the involvee followed by a new involvement and so on. There may only be one \"IPLS\" frame in each tag.
    Note that in this RDF representation each InvolvedPerson is represented with a separate instance of the InvolvedPerson class and with a separate involvedPerson triple.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nid3:InvolvedPerson',
         'description': 'Since there might be a lot of people contributing to an audio '
                        'file in various ways, such as musicians and technicians, the '
                        "'Text information frames' are often insufficient to list "
                        "everyone involved in a project. The 'Involved people list' is "
                        'a frame containing the names of those involved, and how they '
                        'were involved. The body simply contains a terminated string '
                        'with the involvement directly followed by a terminated string '
                        'with the involvee followed by a new involvement and so on. '
                        'There may only be one "IPLS" frame in each tag.\n'
                        'Note that in this RDF representation each InvolvedPerson is '
                        'represented with a separate instance of the InvolvedPerson '
                        'class and with a separate involvedPerson triple.',
         'exact_mappings': ['legacy_nid3:InvolvedPerson'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'is_a': 'Resource',
         'name': 'InvolvedPerson',
         'slots': ['involvedPersonContact', 'involvment'],
         'title': 'InvolvedPerson'})

    involvedPersonContact: Optional[list[str]] = Field(default=None, title="involvedPersonContact", description="""An actual contact to the involved person.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
         'description': 'An actual contact to the involved person.',
         'domain': 'InvolvedPerson',
         'domain_of': ['InvolvedPerson'],
         'exact_mappings': ['legacy_nid3:involvedPersonContact'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'involvedPersonContact',
         'owner': 'InvolvedPerson',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nid3:involvedPersonContact',
         'title': 'involvedPersonContact'} })
    involvment: Optional[list[str]] = Field(default=None, title="involvment", description="""How was this particular person involved in this particular track.""", json_schema_extra = { "linkml_meta": {'description': 'How was this particular person involved in this particular '
                        'track.',
         'domain': 'InvolvedPerson',
         'domain_of': ['InvolvedPerson'],
         'exact_mappings': ['legacy_nid3:involvment'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'involvment',
         'owner': 'InvolvedPerson',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:involvment',
         'title': 'involvment'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'InvolvedPerson',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class SynchronizedText(Resource):
    """
    SYLT This is another way of incorporating the words, said or sung lyrics, in the audio file as text, this time, however, in sync with the audio. It might also be used to describing events e.g. occurring on a stage or on the screen in sync with the audio. The header includes a content descriptor, represented with as terminated textstring. If no descriptor is entered, 'Content descriptor' is $00 (00) only.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nid3:SynchronizedText',
         'description': 'SYLT This is another way of incorporating the words, said or '
                        'sung lyrics, in the audio file as text, this time, however, '
                        'in sync with the audio. It might also be used to describing '
                        'events e.g. occurring on a stage or on the screen in sync '
                        'with the audio. The header includes a content descriptor, '
                        'represented with as terminated textstring. If no descriptor '
                        "is entered, 'Content descriptor' is $00 (00) only.",
         'exact_mappings': ['legacy_nid3:SynchronizedText'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'is_a': 'Resource',
         'name': 'SynchronizedText',
         'slots': ['hasSynchronizedTextElement',
                   'synchronizedTextContentDescriptor',
                   'textContentType',
                   'timestampFormat'],
         'title': 'SynchronizedText'})

    hasSynchronizedTextElement: Optional[list[str]] = Field(default=None, title="hasSynchronizedTextElement", description="""Links the synchronized text object with the text elements.""", json_schema_extra = { "linkml_meta": {'description': 'Links the synchronized text object with the text elements.',
         'domain': 'SynchronizedText',
         'domain_of': ['SynchronizedText'],
         'exact_mappings': ['legacy_nid3:hasSynchronizedTextElement'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'hasSynchronizedTextElement',
         'owner': 'SynchronizedText',
         'range': 'SynchronizedTextElement',
         'required': False,
         'slot_uri': 'nid3:hasSynchronizedTextElement',
         'title': 'hasSynchronizedTextElement'} })
    synchronizedTextContentDescriptor: Optional[list[str]] = Field(default=None, title="synchronizedTextContentDescriptor", description="""Synchronized text content descriptor. Inspired by the content descriptor part of the SYLT frame defined in ID3 2.3.0 spec sec. 4.10""", json_schema_extra = { "linkml_meta": {'description': 'Synchronized text content descriptor. Inspired by the content '
                        'descriptor part of the SYLT frame defined in ID3 2.3.0 spec '
                        'sec. 4.10',
         'domain': 'SynchronizedText',
         'domain_of': ['SynchronizedText'],
         'exact_mappings': ['legacy_nid3:synchronizedTextContentDescriptor'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'synchronizedTextContentDescriptor',
         'owner': 'SynchronizedText',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:synchronizedTextContentDescriptor',
         'title': 'synchronizedTextContentDescriptor'} })
    textContentType: Optional[list[str]] = Field(default=None, title="textContentType", description="""Content type: 
$00     is other 
$01     is lyrics
$02     is text transcription
$03     is movement/part name (e.g. \"Adagio\")
$04     is events (e.g. \"Don Quijote enters the stage\")
$05     is chord (e.g. \"Bb F Fsus\")
$06     is trivia/'pop up' information""", json_schema_extra = { "linkml_meta": {'description': 'Content type: \n'
                        '$00     is other \n'
                        '$01     is lyrics\n'
                        '$02     is text transcription\n'
                        '$03     is movement/part name (e.g. "Adagio")\n'
                        '$04     is events (e.g. "Don Quijote enters the stage")\n'
                        '$05     is chord (e.g. "Bb F Fsus")\n'
                        "$06     is trivia/'pop up' information",
         'domain': 'SynchronizedText',
         'domain_of': ['SynchronizedText'],
         'exact_mappings': ['legacy_nid3:textContentType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'textContentType',
         'owner': 'SynchronizedText',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:textContentType',
         'title': 'textContentType'} })
    timestampFormat: Optional[list[str]] = Field(default=None, title="timestampFormat", description="""Time stamp format is: 
$01 Absolute time, 32 bit sized, using MPEG frames as unit
$02 Absolute time, 32 bit sized, using milliseconds as unit""", json_schema_extra = { "linkml_meta": {'description': 'Time stamp format is: \n'
                        '$01 Absolute time, 32 bit sized, using MPEG frames as unit\n'
                        '$02 Absolute time, 32 bit sized, using milliseconds as unit',
         'domain': 'SynchronizedText',
         'domain_of': ['SynchronizedText'],
         'exact_mappings': ['legacy_nid3:timestampFormat'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'timestampFormat',
         'owner': 'SynchronizedText',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:timestampFormat',
         'title': 'timestampFormat'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'SynchronizedText',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class SynchronizedTextElement(Resource):
    """
    An element of the synchronized text. It aggregates the actual text content, with the timestamp.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nid3:SynchronizedTextElement',
         'description': 'An element of the synchronized text. It aggregates the actual '
                        'text content, with the timestamp.',
         'exact_mappings': ['legacy_nid3:SynchronizedTextElement'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'is_a': 'Resource',
         'name': 'SynchronizedTextElement',
         'slots': ['textElementContent', 'textElementTimestamp'],
         'title': 'SynchronizedTextElement'})

    textElementContent: Optional[list[str]] = Field(default=None, title="textElementContent", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'SynchronizedTextElement',
         'domain_of': ['SynchronizedTextElement'],
         'exact_mappings': ['legacy_nid3:textElementContent'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'textElementContent',
         'owner': 'SynchronizedTextElement',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:textElementContent',
         'title': 'textElementContent'} })
    textElementTimestamp: Optional[list[int]] = Field(default=None, title="textElementTimestamp", description="""The 'time stamp' is set to zero or the whole sync is omitted if located directly at the beginning of the sound. All time stamps should be sorted in chronological order. The sync can be considered as a validator of the subsequent string.""", json_schema_extra = { "linkml_meta": {'description': "The 'time stamp' is set to zero or the whole sync is omitted "
                        'if located directly at the beginning of the sound. All time '
                        'stamps should be sorted in chronological order. The sync can '
                        'be considered as a validator of the subsequent string.',
         'domain': 'SynchronizedTextElement',
         'domain_of': ['SynchronizedTextElement'],
         'exact_mappings': ['legacy_nid3:textElementTimestamp'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'textElementTimestamp',
         'owner': 'SynchronizedTextElement',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nid3:textElementTimestamp',
         'title': 'textElementTimestamp'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'SynchronizedTextElement',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class UserDefinedFrame(Resource):
    """
    This frame is intended for one-string text information concerning the audiofile in a similar way to the other \"T\"-frames. The frame body consists of a description of the string, represented as a terminated string, followed by the actual string. There may be more than one \"TXXX\" frame in each tag, but only one with the same description.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nid3:UserDefinedFrame',
         'description': 'This frame is intended for one-string text information '
                        'concerning the audiofile in a similar way to the other '
                        '"T"-frames. The frame body consists of a description of the '
                        'string, represented as a terminated string, followed by the '
                        'actual string. There may be more than one "TXXX" frame in '
                        'each tag, but only one with the same description.',
         'exact_mappings': ['legacy_nid3:UserDefinedFrame'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'is_a': 'Resource',
         'name': 'UserDefinedFrame',
         'slots': ['userDefinedFrameDescription', 'userDefinedFrameValue'],
         'title': 'UserDefinedFrame'})

    userDefinedFrameDescription: Optional[list[str]] = Field(default=None, title="userDefinedFrameDescription", description="""Description of a user-defined frame.""", json_schema_extra = { "linkml_meta": {'description': 'Description of a user-defined frame.',
         'domain': 'UserDefinedFrame',
         'domain_of': ['UserDefinedFrame'],
         'exact_mappings': ['legacy_nid3:userDefinedFrameDescription'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'userDefinedFrameDescription',
         'owner': 'UserDefinedFrame',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:userDefinedFrameDescription',
         'title': 'userDefinedFrameDescription'} })
    userDefinedFrameValue: Optional[list[str]] = Field(default=None, title="userDefinedFrameValue", description="""Value of a user-defined frame.""", json_schema_extra = { "linkml_meta": {'description': 'Value of a user-defined frame.',
         'domain': 'UserDefinedFrame',
         'domain_of': ['UserDefinedFrame'],
         'exact_mappings': ['legacy_nid3:userDefinedFrameValue'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'userDefinedFrameValue',
         'owner': 'UserDefinedFrame',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:userDefinedFrameValue',
         'title': 'userDefinedFrameValue'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'UserDefinedFrame',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class UserDefinedURLFrame(UserDefinedFrame):
    """
    This frame is intended for URL links concerning the audiofile in a similar way to the other \"W\"-frames. The frame body consists of a description of the string, represented as a terminated string, followed by the actual URL. The URL is always encoded with ISO-8859-1. There may be more than one \"WXXX\" frame in each tag, but only one with the same description.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nid3:UserDefinedURLFrame',
         'description': 'This frame is intended for URL links concerning the audiofile '
                        'in a similar way to the other "W"-frames. The frame body '
                        'consists of a description of the string, represented as a '
                        'terminated string, followed by the actual URL. The URL is '
                        'always encoded with ISO-8859-1. There may be more than one '
                        '"WXXX" frame in each tag, but only one with the same '
                        'description.',
         'exact_mappings': ['legacy_nid3:UserDefinedURLFrame'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'is_a': 'UserDefinedFrame',
         'name': 'UserDefinedURLFrame',
         'title': 'UserDefinedURLFrame'})

    userDefinedFrameDescription: Optional[list[str]] = Field(default=None, title="userDefinedFrameDescription", description="""Description of a user-defined frame.""", json_schema_extra = { "linkml_meta": {'description': 'Description of a user-defined frame.',
         'domain': 'UserDefinedFrame',
         'domain_of': ['UserDefinedFrame'],
         'exact_mappings': ['legacy_nid3:userDefinedFrameDescription'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'userDefinedFrameDescription',
         'owner': 'UserDefinedURLFrame',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:userDefinedFrameDescription',
         'title': 'userDefinedFrameDescription'} })
    userDefinedFrameValue: Optional[list[str]] = Field(default=None, title="userDefinedFrameValue", description="""Value of a user-defined frame.""", json_schema_extra = { "linkml_meta": {'description': 'Value of a user-defined frame.',
         'domain': 'UserDefinedFrame',
         'domain_of': ['UserDefinedFrame'],
         'exact_mappings': ['legacy_nid3:userDefinedFrameValue'],
         'from_schema': 'https://w3id.org/semanticdesktop/nid3',
         'multivalued': True,
         'name': 'userDefinedFrameValue',
         'owner': 'UserDefinedURLFrame',
         'range': 'string',
         'required': False,
         'slot_uri': 'nid3:userDefinedFrameValue',
         'title': 'userDefinedFrameValue'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'UserDefinedURLFrame',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
Resource.model_rebuild()
ID3Audio.model_rebuild()
InvolvedPerson.model_rebuild()
SynchronizedText.model_rebuild()
SynchronizedTextElement.model_rebuild()
UserDefinedFrame.model_rebuild()
UserDefinedURLFrame.model_rebuild()
