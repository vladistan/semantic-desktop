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
                                     'value': 'sources/v011_nie.trig.in'},
                     'upstream_package': {'tag': 'upstream_package',
                                          'value': 'shared-desktop-ontologies'},
                     'upstream_version': {'tag': 'upstream_version',
                                          'value': '0.11.0-1'}},
     'classes': {'DataObject': {'class_uri': 'nie:DataObject',
                                'description': 'A unit of data that is created, '
                                               'annotated and processed on the '
                                               'user desktop. It represents a '
                                               'native structure the user works '
                                               'with. The usage of the term '
                                               "'native' is important. It means "
                                               'that a DataObject can be directly '
                                               'mapped to a data structure '
                                               'maintained by a native '
                                               'application. This may be a file, a '
                                               'set of files or a part of a file. '
                                               'The granularity depends on the '
                                               'user. This class is not intended '
                                               'to be instantiated by itself. Use '
                                               'more specific subclasses.',
                                'exact_mappings': ['legacy_nie:DataObject'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nie',
                                'is_a': 'Resource',
                                'name': 'DataObject',
                                'slots': ['byteSize',
                                          'coreGraph',
                                          'created',
                                          'dataSource',
                                          'interpretedAs',
                                          'isPartOf',
                                          'lastModified',
                                          'lastRefreshed',
                                          'modified',
                                          'url'],
                                'title': 'DataObject'},
                 'DataSource': {'class_uri': 'nie:DataSource',
                                'description': 'A superclass for all entities from '
                                               'which DataObjects can be '
                                               'extracted. Each entity represents '
                                               'a native application or some other '
                                               'system that manages information '
                                               'that may be of interest to the '
                                               'user of the Semantic Desktop. '
                                               'Subclasses may include '
                                               'FileSystems, Mailboxes, Calendars, '
                                               'websites etc. The exact choice of '
                                               'subclasses and their properties is '
                                               'considered application-specific. '
                                               'Each data extraction application '
                                               "is supposed to provide it's own "
                                               'DataSource ontology. Such an '
                                               'ontology should contain supported '
                                               'data source types coupled with '
                                               'properties necessary for the '
                                               'application to gain access to the '
                                               'data sources.  (paths, urls, '
                                               'passwords  etc...)',
                                'exact_mappings': ['legacy_nie:DataSource'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nie',
                                'is_a': 'Resource',
                                'name': 'DataSource',
                                'title': 'DataSource'},
                 'InformationElement': {'class_uri': 'nie:InformationElement',
                                        'description': 'A unit of content the user '
                                                       'works with. This is a '
                                                       'superclass for all '
                                                       'interpretations of a '
                                                       'DataObject.',
                                        'exact_mappings': ['legacy_nie:InformationElement'],
                                        'from_schema': 'https://w3id.org/semanticdesktop/nie',
                                        'is_a': 'Resource',
                                        'name': 'InformationElement',
                                        'slots': ['characterSet',
                                                  'comment',
                                                  'contentCreated',
                                                  'contentLastModified',
                                                  'contentModified',
                                                  'contentSize',
                                                  'description',
                                                  'generator',
                                                  'generatorOption',
                                                  'hasLogicalPart',
                                                  'hasPart',
                                                  'htmlContent',
                                                  'identifier',
                                                  'informationElementDate',
                                                  'isLogicalPartOf',
                                                  'isStoredAs',
                                                  'keyword',
                                                  'language',
                                                  'legal',
                                                  'links',
                                                  'mimeType',
                                                  'plainTextContent',
                                                  'relatedTo',
                                                  'rootElementOf',
                                                  'subject',
                                                  'title',
                                                  'version'],
                                        'title': 'InformationElement'}},
     'default_prefix': 'nie',
     'default_range': 'string',
     'description': 'The NIE vocabulary, adapted from its upstream source.',
     'id': 'https://w3id.org/semanticdesktop/nie',
     'imports': ['linkml:types', 'base'],
     'license': 'BSD-style terms of the upstream LICENSE (upstream offers '
                'BSD-style or CC BY-SA 3.0): https://semanticdesktop.link/licence/',
     'metamodel_version': '1.12.0',
     'name': 'nie',
     'prefixes': {'legacy_nie': {'prefix_prefix': 'legacy_nie',
                                 'prefix_reference': 'http://www.semanticdesktop.org/ontologies/2007/01/19/nie#'},
                  'linkml': {'prefix_prefix': 'linkml',
                             'prefix_reference': 'https://w3id.org/linkml/'},
                  'nie': {'prefix_prefix': 'nie',
                          'prefix_reference': 'https://w3id.org/semanticdesktop/nie#'}},
     'see_also': ['https://oscaf.sourceforge.net/nie.html',
                  'https://semanticdesktop.link/original/oscaf/nie.html'],
     'slots': {'byteSize': {'description': 'The overall size of the data object in '
                                           'bytes. That means the space taken by '
                                           'the DataObject in its container, and '
                                           'not the size of the content that is of '
                                           'interest to the user. For cases where '
                                           'the content size is different (e.g. in '
                                           'compressed files the content is '
                                           'larger, in messages the content '
                                           'excludes headings and is smaller) use '
                                           'more specific properties, not '
                                           'necessarily subproperties of this one.',
                            'domain': 'DataObject',
                            'domain_of': ['DataObject'],
                            'exact_mappings': ['legacy_nie:byteSize'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nie',
                            'multivalued': False,
                            'name': 'byteSize',
                            'range': 'integer',
                            'required': False,
                            'slot_uri': 'nie:byteSize',
                            'title': 'byteSize'},
               'characterSet': {'description': 'Characterset in which the content '
                                               'of the InformationElement was '
                                               'created. Example: ISO-8859-1, '
                                               'UTF-8. One of the registered '
                                               'character sets at '
                                               'http://www.iana.org/assignments/character-sets. '
                                               'This characterSet is used to '
                                               'interpret any textual parts of the '
                                               'content. If more than one '
                                               'characterSet is used within one '
                                               'data object, use more specific '
                                               'properties.',
                                'domain': 'InformationElement',
                                'domain_of': ['InformationElement'],
                                'exact_mappings': ['legacy_nie:characterSet'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nie',
                                'multivalued': False,
                                'name': 'characterSet',
                                'range': 'string',
                                'required': False,
                                'slot_uri': 'nie:characterSet',
                                'title': 'characterSet'},
               'comment': {'description': 'A user comment about an '
                                          'InformationElement.',
                           'domain': 'InformationElement',
                           'domain_of': ['InformationElement'],
                           'exact_mappings': ['legacy_nie:comment'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nie',
                           'multivalued': True,
                           'name': 'comment',
                           'range': 'string',
                           'required': False,
                           'slot_uri': 'nie:comment',
                           'title': 'comment'},
               'contentCreated': {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#created'],
                                  'description': 'The date of the content '
                                                 'creation. This may not '
                                                 'necessarily be equal to the date '
                                                 'when the DataObject (i.e. the '
                                                 'physical representation) itself '
                                                 'was created. Compare with '
                                                 'nie:created property.',
                                  'domain': 'InformationElement',
                                  'domain_of': ['InformationElement'],
                                  'exact_mappings': ['legacy_nie:contentCreated'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nie',
                                  'is_a': 'contentModified',
                                  'mixins': ['informationElementDate'],
                                  'multivalued': False,
                                  'name': 'contentCreated',
                                  'range': 'datetime',
                                  'required': False,
                                  'slot_uri': 'nie:contentCreated',
                                  'title': 'contentCreated'},
               'contentLastModified': {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#lastModified'],
                                       'description': 'The date of the last '
                                                      'modification of the '
                                                      'original content (not its '
                                                      'corresponding DataObject or '
                                                      'local copy). Compare with '
                                                      'nie:lastModified.',
                                       'domain': 'InformationElement',
                                       'domain_of': ['InformationElement'],
                                       'exact_mappings': ['legacy_nie:contentLastModified'],
                                       'from_schema': 'https://w3id.org/semanticdesktop/nie',
                                       'is_a': 'contentModified',
                                       'mixins': ['informationElementDate'],
                                       'multivalued': False,
                                       'name': 'contentLastModified',
                                       'range': 'datetime',
                                       'required': False,
                                       'slot_uri': 'nie:contentLastModified',
                                       'title': 'contentLastModified'},
               'contentModified': {'description': 'The date of a modification of '
                                                  'the original content (not its '
                                                  'corresponding DataObject or '
                                                  'local copy). Compare with '
                                                  'nie:modified.',
                                   'domain': 'InformationElement',
                                   'domain_of': ['InformationElement'],
                                   'exact_mappings': ['legacy_nie:contentModified'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nie',
                                   'multivalued': True,
                                   'name': 'contentModified',
                                   'range': 'datetime',
                                   'required': False,
                                   'slot_uri': 'nie:contentModified',
                                   'title': 'modified'},
               'contentSize': {'description': 'The size of the content. This '
                                              'property can be used whenever the '
                                              'size of the content of an '
                                              'InformationElement differs from the '
                                              'size of the DataObject. (e.g. '
                                              'because of compression, encoding, '
                                              'encryption or any other '
                                              'representation issues). The '
                                              'contentSize in expressed in bytes.',
                               'domain': 'InformationElement',
                               'domain_of': ['InformationElement'],
                               'exact_mappings': ['legacy_nie:contentSize'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nie',
                               'multivalued': False,
                               'name': 'contentSize',
                               'range': 'integer',
                               'required': False,
                               'slot_uri': 'nie:contentSize',
                               'title': 'contentSize'},
               'copyright': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                 'value': 'false'}},
                             'broad_mappings': ['http://purl.org/dc/terms/accessRights'],
                             'description': 'Content copyright',
                             'exact_mappings': ['legacy_nie:copyright'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nie',
                             'is_a': 'legal',
                             'multivalued': True,
                             'name': 'copyright',
                             'range': 'string',
                             'required': False,
                             'slot_uri': 'nie:copyright',
                             'title': 'copyright'},
               'coreGraph': {'annotations': {'range_term': {'tag': 'range_term',
                                                            'value': 'https://w3id.org/semanticdesktop/nrl#InstanceBase'}},
                             'deprecated': 'The source marks this term as '
                                           'deprecated.',
                             'description': 'Connects the data object with the '
                                            'graph that contains information about '
                                            'it. Deprecated in favor of a more '
                                            'generic nao:isDataGraphFor.',
                             'domain': 'DataObject',
                             'domain_of': ['DataObject'],
                             'exact_mappings': ['legacy_nie:coreGraph'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nie',
                             'multivalued': True,
                             'name': 'coreGraph',
                             'range': 'Resource',
                             'required': False,
                             'slot_uri': 'nie:coreGraph',
                             'title': 'coreGraph'},
               'created': {'broad_mappings': ['http://purl.org/dc/terms/created',
                                              'https://w3id.org/semanticdesktop/nao#created'],
                           'description': 'Date of creation of the DataObject. '
                                          'Note that this date refers to the '
                                          'creation of the DataObject itself (i.e. '
                                          'the physical representation). Compare '
                                          'with nie:contentCreated.',
                           'domain': 'DataObject',
                           'domain_of': ['DataObject'],
                           'exact_mappings': ['legacy_nie:created'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nie',
                           'is_a': 'modified',
                           'multivalued': False,
                           'name': 'created',
                           'range': 'datetime',
                           'required': False,
                           'slot_uri': 'nie:created',
                           'title': 'created'},
               'dataSource': {'broad_mappings': ['http://purl.org/dc/elements/1.1/source'],
                              'description': 'Marks the provenance of a '
                                             'DataObject, what source does a data '
                                             'object come from.',
                              'domain': 'DataObject',
                              'domain_of': ['DataObject'],
                              'exact_mappings': ['legacy_nie:dataSource'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nie',
                              'multivalued': True,
                              'name': 'dataSource',
                              'range': 'DataSource',
                              'required': True,
                              'slot_uri': 'nie:dataSource',
                              'title': 'dataSource'},
               'depends': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                               'value': 'false'}},
                           'description': 'Dependency relation. A piece of content '
                                          'depends on another piece of data in '
                                          'order to be properly '
                                          'understood/used/interpreted.',
                           'exact_mappings': ['legacy_nie:depends'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nie',
                           'is_a': 'relatedTo',
                           'multivalued': True,
                           'name': 'depends',
                           'range': 'DataObject',
                           'required': False,
                           'slot_uri': 'nie:depends',
                           'title': 'depends'},
               'description': {'broad_mappings': ['http://purl.org/dc/elements/1.1/description',
                                                  'https://w3id.org/semanticdesktop/nao#description'],
                               'description': 'A textual description of the '
                                              'resource. This property may be used '
                                              'for any metadata fields that '
                                              'provide some meta-information or '
                                              'comment about a resource in the '
                                              'form of a passage of text. This '
                                              'property is not to be confused with '
                                              'nie:plainTextContent. Use more '
                                              'specific subproperties wherever '
                                              'possible.',
                               'domain': 'InformationElement',
                               'domain_of': ['InformationElement'],
                               'exact_mappings': ['legacy_nie:description'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nie',
                               'multivalued': True,
                               'name': 'description',
                               'range': 'string',
                               'required': False,
                               'slot_uri': 'nie:description',
                               'title': 'description'},
               'disclaimer': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                  'value': 'false'}},
                              'description': 'A disclaimer',
                              'exact_mappings': ['legacy_nie:disclaimer'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nie',
                              'is_a': 'legal',
                              'multivalued': True,
                              'name': 'disclaimer',
                              'range': 'string',
                              'required': False,
                              'slot_uri': 'nie:disclaimer',
                              'title': 'disclaimer'},
               'generator': {'description': 'Software used to "generate" the '
                                            'contents. E.g. a word processor name.',
                             'domain': 'InformationElement',
                             'domain_of': ['InformationElement'],
                             'exact_mappings': ['legacy_nie:generator'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nie',
                             'multivalued': True,
                             'name': 'generator',
                             'range': 'string',
                             'required': False,
                             'slot_uri': 'nie:generator',
                             'title': 'generator'},
               'generatorOption': {'annotations': {'range_declared': {'tag': 'range_declared',
                                                                      'value': 'false'}},
                                   'description': 'A common superproperty for all '
                                                  'settings used by the generating '
                                                  'software. This may include '
                                                  'compression settings, '
                                                  'algorithms, autosave, '
                                                  'interlaced/non-interlaced etc. '
                                                  'Note that this property has no '
                                                  'range specified and therefore '
                                                  'should not be used directly. '
                                                  'Always use more specific '
                                                  'properties.',
                                   'domain': 'InformationElement',
                                   'domain_of': ['InformationElement'],
                                   'exact_mappings': ['legacy_nie:generatorOption'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nie',
                                   'multivalued': True,
                                   'name': 'generatorOption',
                                   'range': 'Resource',
                                   'required': False,
                                   'slot_uri': 'nie:generatorOption',
                                   'title': 'generatorOption'},
               'hasLogicalPart': {'broad_mappings': ['http://purl.org/dc/terms/hasPart'],
                                  'description': 'Generic property used to express '
                                                 "'logical' containment "
                                                 'relationships between '
                                                 'InformationElements. NIE '
                                                 'extensions are encouraged to '
                                                 'provide more specific '
                                                 'subproperties of this one. It is '
                                                 'advisable for actual instances '
                                                 'of InformationElement to use '
                                                 'those specific subproperties. '
                                                 'Note the difference between '
                                                 "'physical' containment (hasPart) "
                                                 'and logical containment '
                                                 '(hasLogicalPart)',
                                  'domain': 'InformationElement',
                                  'domain_of': ['InformationElement'],
                                  'exact_mappings': ['legacy_nie:hasLogicalPart'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nie',
                                  'inverse': 'isLogicalPartOf',
                                  'multivalued': True,
                                  'name': 'hasLogicalPart',
                                  'range': 'InformationElement',
                                  'required': False,
                                  'slot_uri': 'nie:hasLogicalPart',
                                  'title': 'hasLogicalPart'},
               'hasPart': {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                                    'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'},
                                           'userVisible': {'tag': 'userVisible',
                                                           'value': 'false'}},
                           'broad_mappings': ['http://purl.org/dc/terms/hasPart'],
                           'description': 'Generic property used to express '
                                          "'physical' containment relationships "
                                          'between DataObjects. NIE extensions are '
                                          'encouraged to provide more specific '
                                          'subproperties of this one. It is '
                                          'advisable for actual instances of '
                                          'DataObjects to use those specific '
                                          'subproperties. Note to the developers: '
                                          'Please be aware of the distinction '
                                          'between containment relation and '
                                          'provenance. The hasPart relation models '
                                          'physical containment, an '
                                          'InformationElement (a nmo:Message) can '
                                          "have a 'physical' part (an "
                                          'nfo:Attachment).  Also, please note the '
                                          'difference between physical containment '
                                          '(hasPart) and logical containment '
                                          '(hasLogicalPart) the former has more '
                                          'strict meaning. They may occur '
                                          'independently of each other.',
                           'domain': 'InformationElement',
                           'domain_of': ['InformationElement'],
                           'exact_mappings': ['legacy_nie:hasPart'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nie',
                           'inverse': 'isPartOf',
                           'is_a': 'relatedTo',
                           'multivalued': True,
                           'name': 'hasPart',
                           'range': 'DataObject',
                           'required': False,
                           'slot_uri': 'nie:hasPart',
                           'title': 'hasPart'},
               'htmlContent': {'description': 'The HTML content of an information '
                                              'element. This property can be used '
                                              'to store text including formatting '
                                              'in a generic fashion.',
                               'domain': 'InformationElement',
                               'domain_of': ['InformationElement'],
                               'exact_mappings': ['legacy_nie:htmlContent'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nie',
                               'multivalued': False,
                               'name': 'htmlContent',
                               'range': 'string',
                               'required': False,
                               'slot_uri': 'nie:htmlContent',
                               'title': 'html content'},
               'identifier': {'broad_mappings': ['http://purl.org/dc/elements/1.1/identifier',
                                                 'https://w3id.org/semanticdesktop/nao#identifier'],
                              'description': 'An unambiguous reference to the '
                                             'InformationElement within a given '
                                             'context. Recommended best practice '
                                             'is to identify the resource by means '
                                             'of a string conforming to a formal '
                                             'identification system.',
                              'domain': 'InformationElement',
                              'domain_of': ['InformationElement'],
                              'exact_mappings': ['legacy_nie:identifier'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nie',
                              'multivalued': True,
                              'name': 'identifier',
                              'range': 'string',
                              'required': False,
                              'slot_uri': 'nie:identifier',
                              'title': 'identifier'},
               'informationElementDate': {'broad_mappings': ['http://purl.org/dc/elements/1.1/date'],
                                          'description': 'A point or period of '
                                                         'time associated with an '
                                                         'event in the lifecycle '
                                                         'of an Information '
                                                         'Element. A common '
                                                         'superproperty for all '
                                                         'date-related properties '
                                                         'of InformationElements '
                                                         'in the NIE Framework.',
                                          'domain': 'InformationElement',
                                          'domain_of': ['InformationElement'],
                                          'exact_mappings': ['legacy_nie:informationElementDate'],
                                          'from_schema': 'https://w3id.org/semanticdesktop/nie',
                                          'multivalued': True,
                                          'name': 'informationElementDate',
                                          'range': 'datetime',
                                          'required': False,
                                          'slot_uri': 'nie:informationElementDate',
                                          'title': 'informationElementDate'},
               'interpretedAs': {'description': 'Links the DataObject with the '
                                                'InformationElement it is '
                                                'interpreted as.',
                                 'domain': 'DataObject',
                                 'domain_of': ['DataObject'],
                                 'exact_mappings': ['legacy_nie:interpretedAs'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nie',
                                 'inverse': 'isStoredAs',
                                 'multivalued': True,
                                 'name': 'interpretedAs',
                                 'range': 'InformationElement',
                                 'required': False,
                                 'slot_uri': 'nie:interpretedAs',
                                 'title': 'interpretedAs'},
               'isLogicalPartOf': {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                                            'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
                                   'broad_mappings': ['http://purl.org/dc/terms/isPartOf'],
                                   'description': 'Generic property used to '
                                                  "express 'logical' containment "
                                                  'relationships between '
                                                  'DataObjects. NIE extensions are '
                                                  'encouraged to provide more '
                                                  'specific subproperties of this '
                                                  'one. It is advisable for actual '
                                                  'instances of InformationElement '
                                                  'to use those specific '
                                                  'subproperties. Note the '
                                                  "difference between 'physical' "
                                                  'containment (isPartOf) and '
                                                  'logical containment '
                                                  '(isLogicalPartOf)',
                                   'domain': 'InformationElement',
                                   'domain_of': ['InformationElement'],
                                   'exact_mappings': ['legacy_nie:isLogicalPartOf'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nie',
                                   'inverse': 'hasLogicalPart',
                                   'multivalued': True,
                                   'name': 'isLogicalPartOf',
                                   'range': 'InformationElement',
                                   'required': False,
                                   'slot_uri': 'nie:isLogicalPartOf',
                                   'title': 'isLogicalPartOf'},
               'isPartOf': {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                                     'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty '
                                                                              'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#FunctionalProperty'},
                                            'userVisible': {'tag': 'userVisible',
                                                            'value': 'false'}},
                            'broad_mappings': ['http://purl.org/dc/terms/isPartOf'],
                            'description': 'Generic property used to express '
                                           'containment relationships between '
                                           'DataObjects. NIE extensions are '
                                           'encouraged to provide more specific '
                                           'subproperties of this one. It is '
                                           'advisable for actual instances of '
                                           'DataObjects to use those specific '
                                           'subproperties. Note to the developers: '
                                           'Please be aware of the distinction '
                                           'between containment relation and '
                                           'provenance. The isPartOf relation '
                                           'models physical containment, a '
                                           'nie:DataObject (e.g. an '
                                           "nfo:Attachment) is a 'physical' part "
                                           'of an nie:InformationElement (a '
                                           'nmo:Message). Also, please note the '
                                           'difference between physical '
                                           'containment (isPartOf) and logical '
                                           'containment (isLogicalPartOf) the '
                                           'former has more strict meaning. They '
                                           'may occur independently of each other.',
                            'domain': 'DataObject',
                            'domain_of': ['DataObject'],
                            'exact_mappings': ['legacy_nie:isPartOf'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nie',
                            'inverse': 'hasPart',
                            'multivalued': True,
                            'name': 'isPartOf',
                            'range': 'InformationElement',
                            'required': False,
                            'slot_uri': 'nie:isPartOf',
                            'title': 'isPartOf'},
               'isStoredAs': {'description': 'Links the information element with '
                                             'the DataObject it is stored in.',
                              'domain': 'InformationElement',
                              'domain_of': ['InformationElement'],
                              'exact_mappings': ['legacy_nie:isStoredAs'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nie',
                              'inverse': 'interpretedAs',
                              'multivalued': True,
                              'name': 'isStoredAs',
                              'range': 'DataObject',
                              'required': False,
                              'slot_uri': 'nie:isStoredAs',
                              'title': 'isStoredAs'},
               'keyword': {'description': 'Adapted DublinCore: The topic of the '
                                          'content of the resource, as keyword. No '
                                          'sentences here. Recommended best '
                                          'practice is to select a value from a '
                                          'controlled vocabulary or formal '
                                          'classification scheme. ',
                           'domain': 'InformationElement',
                           'domain_of': ['InformationElement'],
                           'exact_mappings': ['legacy_nie:keyword'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nie',
                           'multivalued': True,
                           'name': 'keyword',
                           'range': 'string',
                           'required': False,
                           'slot_uri': 'nie:keyword',
                           'title': 'keyword'},
               'language': {'broad_mappings': ['http://purl.org/dc/elements/1.1/language'],
                            'description': 'Language the InformationElement is '
                                           'expressed in. This property applies to '
                                           'the data object in its entirety. If '
                                           'the data object is divisible into '
                                           'parts expressed in multiple languages '
                                           '- more specific properties should be '
                                           'used. Users are encouraged to use the '
                                           'two-letter code specified in the RFC '
                                           '3066',
                            'domain': 'InformationElement',
                            'domain_of': ['InformationElement'],
                            'exact_mappings': ['legacy_nie:language'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nie',
                            'multivalued': False,
                            'name': 'language',
                            'range': 'string',
                            'required': False,
                            'slot_uri': 'nie:language',
                            'title': 'language'},
               'lastModified': {'broad_mappings': ['http://purl.org/dc/elements/1.1/date',
                                                   'https://w3id.org/semanticdesktop/nao#lastModified'],
                                'description': 'Last modification date of the '
                                               'DataObject. Note that this date '
                                               'refers to the modification of the '
                                               'DataObject itself (i.e. the '
                                               'physical representation). Compare '
                                               'with nie:contentLastModified.',
                                'domain': 'DataObject',
                                'domain_of': ['DataObject'],
                                'exact_mappings': ['legacy_nie:lastModified'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nie',
                                'is_a': 'modified',
                                'multivalued': False,
                                'name': 'lastModified',
                                'range': 'datetime',
                                'required': False,
                                'slot_uri': 'nie:lastModified',
                                'title': 'lastModified'},
               'lastRefreshed': {'broad_mappings': ['http://purl.org/dc/elements/1.1/date'],
                                 'description': 'Date when information about this '
                                                'data object was retrieved (for '
                                                'the first time) or last refreshed '
                                                'from the data source. This '
                                                'property is important for '
                                                'metadata extraction applications '
                                                "that don't receive any "
                                                'notifications of changes in the '
                                                'data source and have to poll it '
                                                'regularly. This may lead to '
                                                'information becoming out of date. '
                                                'In these cases this property may '
                                                'be used to determine the age of '
                                                'data, which is an important '
                                                "element of it's dependability. ",
                                 'domain': 'DataObject',
                                 'domain_of': ['DataObject'],
                                 'exact_mappings': ['legacy_nie:lastRefreshed'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nie',
                                 'multivalued': False,
                                 'name': 'lastRefreshed',
                                 'range': 'datetime',
                                 'required': False,
                                 'slot_uri': 'nie:lastRefreshed',
                                 'title': 'lastRefreshed'},
               'legal': {'broad_mappings': ['http://purl.org/dc/elements/1.1/rights'],
                         'description': 'A common superproperty for all properties '
                                        'that point at legal information about an '
                                        'Information Element',
                         'domain': 'InformationElement',
                         'domain_of': ['InformationElement'],
                         'exact_mappings': ['legacy_nie:legal'],
                         'from_schema': 'https://w3id.org/semanticdesktop/nie',
                         'multivalued': True,
                         'name': 'legal',
                         'range': 'string',
                         'required': False,
                         'slot_uri': 'nie:legal',
                         'title': 'legal'},
               'license': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                               'value': 'false'}},
                           'broad_mappings': ['http://purl.org/dc/terms/license'],
                           'description': 'Terms and intellectual property rights '
                                          'licensing conditions.',
                           'exact_mappings': ['legacy_nie:license'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nie',
                           'is_a': 'legal',
                           'multivalued': True,
                           'name': 'license',
                           'range': 'string',
                           'required': False,
                           'slot_uri': 'nie:license',
                           'title': 'license'},
               'licenseType': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                   'value': 'false'}},
                               'description': 'The type of the license. Possible '
                                              'values for this field may include '
                                              '"GPL", "BSD", "Creative Commons" '
                                              'etc.',
                               'exact_mappings': ['legacy_nie:licenseType'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nie',
                               'is_a': 'legal',
                               'multivalued': True,
                               'name': 'licenseType',
                               'range': 'string',
                               'required': False,
                               'slot_uri': 'nie:licenseType',
                               'title': 'licenseType'},
               'links': {'description': 'A linking relation. A piece of content '
                                        'links/mentions a piece of data',
                         'domain': 'InformationElement',
                         'domain_of': ['InformationElement'],
                         'exact_mappings': ['legacy_nie:links'],
                         'from_schema': 'https://w3id.org/semanticdesktop/nie',
                         'is_a': 'relatedTo',
                         'multivalued': True,
                         'name': 'links',
                         'range': 'DataObject',
                         'required': False,
                         'slot_uri': 'nie:links',
                         'title': 'links'},
               'mimeType': {'description': 'The mime type of the resource, if '
                                           'available. Example: "text/plain". See '
                                           'http://www.iana.org/assignments/media-types/. '
                                           'This property applies to data objects '
                                           'that can be described with one mime '
                                           'type. In cases where the object as a '
                                           "whole has one mime type, while it's "
                                           'parts have other mime types, or there '
                                           'is no mime type that can be applied to '
                                           'the object as a whole, but some parts '
                                           'of the content have mime types - use '
                                           'more specific properties.',
                            'domain': 'InformationElement',
                            'domain_of': ['InformationElement'],
                            'exact_mappings': ['legacy_nie:mimeType'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nie',
                            'multivalued': False,
                            'name': 'mimeType',
                            'range': 'string',
                            'required': False,
                            'slot_uri': 'nie:mimeType',
                            'title': 'mimeType'},
               'modified': {'description': 'Date the DataObject was changed in any '
                                           'way.  Note that this date refers to '
                                           'the modification of the DataObject '
                                           'itself (i.e. the physical '
                                           'representation). Compare with '
                                           'nie:contentModified.',
                            'domain': 'DataObject',
                            'domain_of': ['DataObject'],
                            'exact_mappings': ['legacy_nie:modified'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nie',
                            'multivalued': True,
                            'name': 'modified',
                            'range': 'datetime',
                            'required': False,
                            'slot_uri': 'nie:modified',
                            'title': 'modified'},
               'plainTextContent': {'description': 'Plain-text representation of '
                                                   'the content of a '
                                                   'InformationElement with all '
                                                   'markup removed. The main '
                                                   'purpose of this property is '
                                                   'full-text indexing and search. '
                                                   'Its exact content is '
                                                   'considered '
                                                   'application-specific. The user '
                                                   'can make no assumptions about '
                                                   'what is and what is not '
                                                   'contained within. Applications '
                                                   'should use more specific '
                                                   'properties wherever possible.',
                                    'domain': 'InformationElement',
                                    'domain_of': ['InformationElement'],
                                    'exact_mappings': ['legacy_nie:plainTextContent'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nie',
                                    'multivalued': False,
                                    'name': 'plainTextContent',
                                    'range': 'string',
                                    'required': False,
                                    'slot_uri': 'nie:plainTextContent',
                                    'title': 'plainTextContent'},
               'relatedTo': {'broad_mappings': ['http://purl.org/dc/elements/1.1/relation'],
                             'description': 'A common superproperty for all '
                                            'relations between a piece of content '
                                            'and other pieces of data (which may '
                                            'be interpreted as other pieces of '
                                            'content).',
                             'domain': 'InformationElement',
                             'domain_of': ['InformationElement'],
                             'exact_mappings': ['legacy_nie:relatedTo'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nie',
                             'multivalued': True,
                             'name': 'relatedTo',
                             'range': 'DataObject',
                             'required': False,
                             'slot_uri': 'nie:relatedTo',
                             'title': 'relatedTo'},
               'rootElementOf': {'description': 'DataObjects extracted from a '
                                                'single data source are organized '
                                                'into a containment tree. This '
                                                'property links the root of that '
                                                'tree with the datasource it has '
                                                'been extracted from',
                                 'domain': 'InformationElement',
                                 'domain_of': ['InformationElement'],
                                 'exact_mappings': ['legacy_nie:rootElementOf'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nie',
                                 'multivalued': True,
                                 'name': 'rootElementOf',
                                 'range': 'DataSource',
                                 'required': False,
                                 'slot_uri': 'nie:rootElementOf',
                                 'title': 'rootElementOf'},
               'subject': {'broad_mappings': ['http://purl.org/dc/elements/1.1/subject'],
                           'description': 'An overall topic of the content of a '
                                          'InformationElement',
                           'domain': 'InformationElement',
                           'domain_of': ['InformationElement'],
                           'exact_mappings': ['legacy_nie:subject'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nie',
                           'multivalued': True,
                           'name': 'subject',
                           'range': 'string',
                           'required': False,
                           'slot_uri': 'nie:subject',
                           'title': 'subject'},
               'title': {'broad_mappings': ['http://purl.org/dc/elements/1.1/title',
                                            'https://w3id.org/semanticdesktop/nao#prefLabel'],
                         'description': 'Name given to an InformationElement',
                         'domain': 'InformationElement',
                         'domain_of': ['InformationElement'],
                         'exact_mappings': ['legacy_nie:title'],
                         'from_schema': 'https://w3id.org/semanticdesktop/nie',
                         'multivalued': False,
                         'name': 'title',
                         'range': 'string',
                         'required': False,
                         'slot_uri': 'nie:title',
                         'title': 'title'},
               'url': {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                                'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
                       'description': 'URL of a DataObject. It points to the '
                                      'location of the object. A typial usage is '
                                      'FileDataObject. In cases where creating a '
                                      'simple file:// or http:// URL for a file is '
                                      'difficult (e.g. for files inside compressed '
                                      'archives) the applications are encouraged '
                                      'to use conventions defined by Apache '
                                      'Commons VFS Project at '
                                      'http://jakarta.apache.org/  commons/ vfs/ '
                                      'filesystems.html.',
                       'domain': 'DataObject',
                       'domain_of': ['DataObject'],
                       'exact_mappings': ['legacy_nie:url'],
                       'from_schema': 'https://w3id.org/semanticdesktop/nie',
                       'multivalued': False,
                       'name': 'url',
                       'range': 'Resource',
                       'required': False,
                       'slot_uri': 'nie:url',
                       'title': 'url'},
               'version': {'broad_mappings': ['http://purl.org/dc/terms/hasVersion'],
                           'description': 'The current version of the given data '
                                          'object. Exact semantics is unspecified '
                                          'at this level. Use more specific '
                                          'subproperties if needed.',
                           'domain': 'InformationElement',
                           'domain_of': ['InformationElement'],
                           'exact_mappings': ['legacy_nie:version'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nie',
                           'multivalued': True,
                           'name': 'version',
                           'range': 'string',
                           'required': False,
                           'slot_uri': 'nie:version',
                           'title': 'version'}},
     'source': 'https://sources.debian.org/data/main/s/shared-desktop-ontologies/0.11.0-1/nie/nie.trig.in',
     'source_file': 'src/semanticdesktop/schema/nie.yaml',
     'title': 'NIE vocabulary',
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


class DataObject(Resource):
    """
    A unit of data that is created, annotated and processed on the user desktop. It represents a native structure the user works with. The usage of the term 'native' is important. It means that a DataObject can be directly mapped to a data structure maintained by a native application. This may be a file, a set of files or a part of a file. The granularity depends on the user. This class is not intended to be instantiated by itself. Use more specific subclasses.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nie:DataObject',
         'description': 'A unit of data that is created, annotated and processed on '
                        'the user desktop. It represents a native structure the user '
                        "works with. The usage of the term 'native' is important. It "
                        'means that a DataObject can be directly mapped to a data '
                        'structure maintained by a native application. This may be a '
                        'file, a set of files or a part of a file. The granularity '
                        'depends on the user. This class is not intended to be '
                        'instantiated by itself. Use more specific subclasses.',
         'exact_mappings': ['legacy_nie:DataObject'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'is_a': 'Resource',
         'name': 'DataObject',
         'slots': ['byteSize',
                   'coreGraph',
                   'created',
                   'dataSource',
                   'interpretedAs',
                   'isPartOf',
                   'lastModified',
                   'lastRefreshed',
                   'modified',
                   'url'],
         'title': 'DataObject'})

    byteSize: Optional[int] = Field(default=None, title="byteSize", description="""The overall size of the data object in bytes. That means the space taken by the DataObject in its container, and not the size of the content that is of interest to the user. For cases where the content size is different (e.g. in compressed files the content is larger, in messages the content excludes headings and is smaller) use more specific properties, not necessarily subproperties of this one.""", json_schema_extra = { "linkml_meta": {'description': 'The overall size of the data object in bytes. That means the '
                        'space taken by the DataObject in its container, and not the '
                        'size of the content that is of interest to the user. For '
                        'cases where the content size is different (e.g. in compressed '
                        'files the content is larger, in messages the content excludes '
                        'headings and is smaller) use more specific properties, not '
                        'necessarily subproperties of this one.',
         'domain': 'DataObject',
         'domain_of': ['DataObject'],
         'exact_mappings': ['legacy_nie:byteSize'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'multivalued': False,
         'name': 'byteSize',
         'owner': 'DataObject',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nie:byteSize',
         'title': 'byteSize'} })
    coreGraph: Optional[list[str]] = Field(default=None, title="coreGraph", description="""Connects the data object with the graph that contains information about it. Deprecated in favor of a more generic nao:isDataGraphFor.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nrl#InstanceBase'}},
         'deprecated': 'The source marks this term as deprecated.',
         'description': 'Connects the data object with the graph that contains '
                        'information about it. Deprecated in favor of a more generic '
                        'nao:isDataGraphFor.',
         'domain': 'DataObject',
         'domain_of': ['DataObject'],
         'exact_mappings': ['legacy_nie:coreGraph'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'multivalued': True,
         'name': 'coreGraph',
         'owner': 'DataObject',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nie:coreGraph',
         'title': 'coreGraph'} })
    created: Optional[list[datetime ]] = Field(default=None, title="created", description="""Date of creation of the DataObject. Note that this date refers to the creation of the DataObject itself (i.e. the physical representation). Compare with nie:contentCreated.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/terms/created',
                            'https://w3id.org/semanticdesktop/nao#created'],
         'description': 'Date of creation of the DataObject. Note that this date '
                        'refers to the creation of the DataObject itself (i.e. the '
                        'physical representation). Compare with nie:contentCreated.',
         'domain': 'DataObject',
         'domain_of': ['DataObject'],
         'exact_mappings': ['legacy_nie:created'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'is_a': 'modified',
         'multivalued': True,
         'name': 'created',
         'owner': 'DataObject',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nie:created',
         'title': 'created'} })
    dataSource: list[str] = Field(default=..., title="dataSource", description="""Marks the provenance of a DataObject, what source does a data object come from.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/source'],
         'description': 'Marks the provenance of a DataObject, what source does a data '
                        'object come from.',
         'domain': 'DataObject',
         'domain_of': ['DataObject'],
         'exact_mappings': ['legacy_nie:dataSource'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'multivalued': True,
         'name': 'dataSource',
         'owner': 'DataObject',
         'range': 'DataSource',
         'required': True,
         'slot_uri': 'nie:dataSource',
         'title': 'dataSource'} })
    interpretedAs: Optional[list[str]] = Field(default=None, title="interpretedAs", description="""Links the DataObject with the InformationElement it is interpreted as.""", json_schema_extra = { "linkml_meta": {'description': 'Links the DataObject with the InformationElement it is '
                        'interpreted as.',
         'domain': 'DataObject',
         'domain_of': ['DataObject'],
         'exact_mappings': ['legacy_nie:interpretedAs'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'inverse': 'isStoredAs',
         'multivalued': True,
         'name': 'interpretedAs',
         'owner': 'DataObject',
         'range': 'InformationElement',
         'required': False,
         'slot_uri': 'nie:interpretedAs',
         'title': 'interpretedAs'} })
    isPartOf: Optional[list[str]] = Field(default=None, title="isPartOf", description="""Generic property used to express containment relationships between DataObjects. NIE extensions are encouraged to provide more specific subproperties of this one. It is advisable for actual instances of DataObjects to use those specific subproperties. Note to the developers: Please be aware of the distinction between containment relation and provenance. The isPartOf relation models physical containment, a nie:DataObject (e.g. an nfo:Attachment) is a 'physical' part of an nie:InformationElement (a nmo:Message). Also, please note the difference between physical containment (isPartOf) and logical containment (isLogicalPartOf) the former has more strict meaning. They may occur independently of each other.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty '
                                                           'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#FunctionalProperty'},
                         'userVisible': {'tag': 'userVisible', 'value': 'false'}},
         'broad_mappings': ['http://purl.org/dc/terms/isPartOf'],
         'description': 'Generic property used to express containment relationships '
                        'between DataObjects. NIE extensions are encouraged to provide '
                        'more specific subproperties of this one. It is advisable for '
                        'actual instances of DataObjects to use those specific '
                        'subproperties. Note to the developers: Please be aware of the '
                        'distinction between containment relation and provenance. The '
                        'isPartOf relation models physical containment, a '
                        "nie:DataObject (e.g. an nfo:Attachment) is a 'physical' part "
                        'of an nie:InformationElement (a nmo:Message). Also, please '
                        'note the difference between physical containment (isPartOf) '
                        'and logical containment (isLogicalPartOf) the former has more '
                        'strict meaning. They may occur independently of each other.',
         'domain': 'DataObject',
         'domain_of': ['DataObject'],
         'exact_mappings': ['legacy_nie:isPartOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'inverse': 'hasPart',
         'multivalued': True,
         'name': 'isPartOf',
         'owner': 'DataObject',
         'range': 'InformationElement',
         'required': False,
         'slot_uri': 'nie:isPartOf',
         'title': 'isPartOf'} })
    lastModified: Optional[list[datetime ]] = Field(default=None, title="lastModified", description="""Last modification date of the DataObject. Note that this date refers to the modification of the DataObject itself (i.e. the physical representation). Compare with nie:contentLastModified.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/date',
                            'https://w3id.org/semanticdesktop/nao#lastModified'],
         'description': 'Last modification date of the DataObject. Note that this date '
                        'refers to the modification of the DataObject itself (i.e. the '
                        'physical representation). Compare with '
                        'nie:contentLastModified.',
         'domain': 'DataObject',
         'domain_of': ['DataObject'],
         'exact_mappings': ['legacy_nie:lastModified'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'is_a': 'modified',
         'multivalued': True,
         'name': 'lastModified',
         'owner': 'DataObject',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nie:lastModified',
         'title': 'lastModified'} })
    lastRefreshed: Optional[datetime ] = Field(default=None, title="lastRefreshed", description="""Date when information about this data object was retrieved (for the first time) or last refreshed from the data source. This property is important for metadata extraction applications that don't receive any notifications of changes in the data source and have to poll it regularly. This may lead to information becoming out of date. In these cases this property may be used to determine the age of data, which is an important element of it's dependability. """, json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/date'],
         'description': 'Date when information about this data object was retrieved '
                        '(for the first time) or last refreshed from the data source. '
                        'This property is important for metadata extraction '
                        "applications that don't receive any notifications of changes "
                        'in the data source and have to poll it regularly. This may '
                        'lead to information becoming out of date. In these cases this '
                        'property may be used to determine the age of data, which is '
                        "an important element of it's dependability. ",
         'domain': 'DataObject',
         'domain_of': ['DataObject'],
         'exact_mappings': ['legacy_nie:lastRefreshed'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'multivalued': False,
         'name': 'lastRefreshed',
         'owner': 'DataObject',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nie:lastRefreshed',
         'title': 'lastRefreshed'} })
    modified: Optional[list[datetime ]] = Field(default=None, title="modified", description="""Date the DataObject was changed in any way.  Note that this date refers to the modification of the DataObject itself (i.e. the physical representation). Compare with nie:contentModified.""", json_schema_extra = { "linkml_meta": {'description': 'Date the DataObject was changed in any way.  Note that this '
                        'date refers to the modification of the DataObject itself '
                        '(i.e. the physical representation). Compare with '
                        'nie:contentModified.',
         'domain': 'DataObject',
         'domain_of': ['DataObject'],
         'exact_mappings': ['legacy_nie:modified'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'multivalued': True,
         'name': 'modified',
         'owner': 'DataObject',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nie:modified',
         'title': 'modified'} })
    url: Optional[str] = Field(default=None, title="url", description="""URL of a DataObject. It points to the location of the object. A typial usage is FileDataObject. In cases where creating a simple file:// or http:// URL for a file is difficult (e.g. for files inside compressed archives) the applications are encouraged to use conventions defined by Apache Commons VFS Project at http://jakarta.apache.org/  commons/ vfs/ filesystems.html.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'description': 'URL of a DataObject. It points to the location of the object. '
                        'A typial usage is FileDataObject. In cases where creating a '
                        'simple file:// or http:// URL for a file is difficult (e.g. '
                        'for files inside compressed archives) the applications are '
                        'encouraged to use conventions defined by Apache Commons VFS '
                        'Project at http://jakarta.apache.org/  commons/ vfs/ '
                        'filesystems.html.',
         'domain': 'DataObject',
         'domain_of': ['DataObject'],
         'exact_mappings': ['legacy_nie:url'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'multivalued': False,
         'name': 'url',
         'owner': 'DataObject',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nie:url',
         'title': 'url'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'DataObject',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class DataSource(Resource):
    """
    A superclass for all entities from which DataObjects can be extracted. Each entity represents a native application or some other system that manages information that may be of interest to the user of the Semantic Desktop. Subclasses may include FileSystems, Mailboxes, Calendars, websites etc. The exact choice of subclasses and their properties is considered application-specific. Each data extraction application is supposed to provide it's own DataSource ontology. Such an ontology should contain supported data source types coupled with properties necessary for the application to gain access to the data sources.  (paths, urls, passwords  etc...)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nie:DataSource',
         'description': 'A superclass for all entities from which DataObjects can be '
                        'extracted. Each entity represents a native application or '
                        'some other system that manages information that may be of '
                        'interest to the user of the Semantic Desktop. Subclasses may '
                        'include FileSystems, Mailboxes, Calendars, websites etc. The '
                        'exact choice of subclasses and their properties is considered '
                        'application-specific. Each data extraction application is '
                        "supposed to provide it's own DataSource ontology. Such an "
                        'ontology should contain supported data source types coupled '
                        'with properties necessary for the application to gain access '
                        'to the data sources.  (paths, urls, passwords  etc...)',
         'exact_mappings': ['legacy_nie:DataSource'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'is_a': 'Resource',
         'name': 'DataSource',
         'title': 'DataSource'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'DataSource',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class InformationElement(Resource):
    """
    A unit of content the user works with. This is a superclass for all interpretations of a DataObject.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nie:InformationElement',
         'description': 'A unit of content the user works with. This is a superclass '
                        'for all interpretations of a DataObject.',
         'exact_mappings': ['legacy_nie:InformationElement'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'is_a': 'Resource',
         'name': 'InformationElement',
         'slots': ['characterSet',
                   'comment',
                   'contentCreated',
                   'contentLastModified',
                   'contentModified',
                   'contentSize',
                   'description',
                   'generator',
                   'generatorOption',
                   'hasLogicalPart',
                   'hasPart',
                   'htmlContent',
                   'identifier',
                   'informationElementDate',
                   'isLogicalPartOf',
                   'isStoredAs',
                   'keyword',
                   'language',
                   'legal',
                   'links',
                   'mimeType',
                   'plainTextContent',
                   'relatedTo',
                   'rootElementOf',
                   'subject',
                   'title',
                   'version'],
         'title': 'InformationElement'})

    characterSet: Optional[str] = Field(default=None, title="characterSet", description="""Characterset in which the content of the InformationElement was created. Example: ISO-8859-1, UTF-8. One of the registered character sets at http://www.iana.org/assignments/character-sets. This characterSet is used to interpret any textual parts of the content. If more than one characterSet is used within one data object, use more specific properties.""", json_schema_extra = { "linkml_meta": {'description': 'Characterset in which the content of the InformationElement '
                        'was created. Example: ISO-8859-1, UTF-8. One of the '
                        'registered character sets at '
                        'http://www.iana.org/assignments/character-sets. This '
                        'characterSet is used to interpret any textual parts of the '
                        'content. If more than one characterSet is used within one '
                        'data object, use more specific properties.',
         'domain': 'InformationElement',
         'domain_of': ['InformationElement'],
         'exact_mappings': ['legacy_nie:characterSet'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'multivalued': False,
         'name': 'characterSet',
         'owner': 'InformationElement',
         'range': 'string',
         'required': False,
         'slot_uri': 'nie:characterSet',
         'title': 'characterSet'} })
    comment: Optional[list[str]] = Field(default=None, title="comment", description="""A user comment about an InformationElement.""", json_schema_extra = { "linkml_meta": {'description': 'A user comment about an InformationElement.',
         'domain': 'InformationElement',
         'domain_of': ['InformationElement'],
         'exact_mappings': ['legacy_nie:comment'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'multivalued': True,
         'name': 'comment',
         'owner': 'InformationElement',
         'range': 'string',
         'required': False,
         'slot_uri': 'nie:comment',
         'title': 'comment'} })
    contentCreated: Optional[list[datetime ]] = Field(default=None, title="contentCreated", description="""The date of the content creation. This may not necessarily be equal to the date when the DataObject (i.e. the physical representation) itself was created. Compare with nie:created property.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#created'],
         'description': 'The date of the content creation. This may not necessarily be '
                        'equal to the date when the DataObject (i.e. the physical '
                        'representation) itself was created. Compare with nie:created '
                        'property.',
         'domain': 'InformationElement',
         'domain_of': ['InformationElement'],
         'exact_mappings': ['legacy_nie:contentCreated'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'is_a': 'contentModified',
         'mixins': ['informationElementDate'],
         'multivalued': True,
         'name': 'contentCreated',
         'owner': 'InformationElement',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nie:contentCreated',
         'title': 'contentCreated'} })
    contentLastModified: Optional[list[datetime ]] = Field(default=None, title="contentLastModified", description="""The date of the last modification of the original content (not its corresponding DataObject or local copy). Compare with nie:lastModified.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#lastModified'],
         'description': 'The date of the last modification of the original content '
                        '(not its corresponding DataObject or local copy). Compare '
                        'with nie:lastModified.',
         'domain': 'InformationElement',
         'domain_of': ['InformationElement'],
         'exact_mappings': ['legacy_nie:contentLastModified'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'is_a': 'contentModified',
         'mixins': ['informationElementDate'],
         'multivalued': True,
         'name': 'contentLastModified',
         'owner': 'InformationElement',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nie:contentLastModified',
         'title': 'contentLastModified'} })
    contentModified: Optional[list[datetime ]] = Field(default=None, title="modified", description="""The date of a modification of the original content (not its corresponding DataObject or local copy). Compare with nie:modified.""", json_schema_extra = { "linkml_meta": {'description': 'The date of a modification of the original content (not its '
                        'corresponding DataObject or local copy). Compare with '
                        'nie:modified.',
         'domain': 'InformationElement',
         'domain_of': ['InformationElement'],
         'exact_mappings': ['legacy_nie:contentModified'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'multivalued': True,
         'name': 'contentModified',
         'owner': 'InformationElement',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nie:contentModified',
         'title': 'modified'} })
    contentSize: Optional[int] = Field(default=None, title="contentSize", description="""The size of the content. This property can be used whenever the size of the content of an InformationElement differs from the size of the DataObject. (e.g. because of compression, encoding, encryption or any other representation issues). The contentSize in expressed in bytes.""", json_schema_extra = { "linkml_meta": {'description': 'The size of the content. This property can be used whenever '
                        'the size of the content of an InformationElement differs from '
                        'the size of the DataObject. (e.g. because of compression, '
                        'encoding, encryption or any other representation issues). The '
                        'contentSize in expressed in bytes.',
         'domain': 'InformationElement',
         'domain_of': ['InformationElement'],
         'exact_mappings': ['legacy_nie:contentSize'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'multivalued': False,
         'name': 'contentSize',
         'owner': 'InformationElement',
         'range': 'integer',
         'required': False,
         'slot_uri': 'nie:contentSize',
         'title': 'contentSize'} })
    description: Optional[list[str]] = Field(default=None, title="description", description="""A textual description of the resource. This property may be used for any metadata fields that provide some meta-information or comment about a resource in the form of a passage of text. This property is not to be confused with nie:plainTextContent. Use more specific subproperties wherever possible.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/description',
                            'https://w3id.org/semanticdesktop/nao#description'],
         'description': 'A textual description of the resource. This property may be '
                        'used for any metadata fields that provide some '
                        'meta-information or comment about a resource in the form of a '
                        'passage of text. This property is not to be confused with '
                        'nie:plainTextContent. Use more specific subproperties '
                        'wherever possible.',
         'domain': 'InformationElement',
         'domain_of': ['InformationElement'],
         'exact_mappings': ['legacy_nie:description'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'multivalued': True,
         'name': 'description',
         'owner': 'InformationElement',
         'range': 'string',
         'required': False,
         'slot_uri': 'nie:description',
         'title': 'description'} })
    generator: Optional[list[str]] = Field(default=None, title="generator", description="""Software used to \"generate\" the contents. E.g. a word processor name.""", json_schema_extra = { "linkml_meta": {'description': 'Software used to "generate" the contents. E.g. a word '
                        'processor name.',
         'domain': 'InformationElement',
         'domain_of': ['InformationElement'],
         'exact_mappings': ['legacy_nie:generator'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'multivalued': True,
         'name': 'generator',
         'owner': 'InformationElement',
         'range': 'string',
         'required': False,
         'slot_uri': 'nie:generator',
         'title': 'generator'} })
    generatorOption: Optional[list[str]] = Field(default=None, title="generatorOption", description="""A common superproperty for all settings used by the generating software. This may include compression settings, algorithms, autosave, interlaced/non-interlaced etc. Note that this property has no range specified and therefore should not be used directly. Always use more specific properties.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'description': 'A common superproperty for all settings used by the '
                        'generating software. This may include compression settings, '
                        'algorithms, autosave, interlaced/non-interlaced etc. Note '
                        'that this property has no range specified and therefore '
                        'should not be used directly. Always use more specific '
                        'properties.',
         'domain': 'InformationElement',
         'domain_of': ['InformationElement'],
         'exact_mappings': ['legacy_nie:generatorOption'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'multivalued': True,
         'name': 'generatorOption',
         'owner': 'InformationElement',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nie:generatorOption',
         'title': 'generatorOption'} })
    hasLogicalPart: Optional[list[str]] = Field(default=None, title="hasLogicalPart", description="""Generic property used to express 'logical' containment relationships between InformationElements. NIE extensions are encouraged to provide more specific subproperties of this one. It is advisable for actual instances of InformationElement to use those specific subproperties. Note the difference between 'physical' containment (hasPart) and logical containment (hasLogicalPart)""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/terms/hasPart'],
         'description': "Generic property used to express 'logical' containment "
                        'relationships between InformationElements. NIE extensions are '
                        'encouraged to provide more specific subproperties of this '
                        'one. It is advisable for actual instances of '
                        'InformationElement to use those specific subproperties. Note '
                        "the difference between 'physical' containment (hasPart) and "
                        'logical containment (hasLogicalPart)',
         'domain': 'InformationElement',
         'domain_of': ['InformationElement'],
         'exact_mappings': ['legacy_nie:hasLogicalPart'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'inverse': 'isLogicalPartOf',
         'multivalued': True,
         'name': 'hasLogicalPart',
         'owner': 'InformationElement',
         'range': 'InformationElement',
         'required': False,
         'slot_uri': 'nie:hasLogicalPart',
         'title': 'hasLogicalPart'} })
    hasPart: Optional[list[str]] = Field(default=None, title="hasPart", description="""Generic property used to express 'physical' containment relationships between DataObjects. NIE extensions are encouraged to provide more specific subproperties of this one. It is advisable for actual instances of DataObjects to use those specific subproperties. Note to the developers: Please be aware of the distinction between containment relation and provenance. The hasPart relation models physical containment, an InformationElement (a nmo:Message) can have a 'physical' part (an nfo:Attachment).  Also, please note the difference between physical containment (hasPart) and logical containment (hasLogicalPart) the former has more strict meaning. They may occur independently of each other.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'},
                         'userVisible': {'tag': 'userVisible', 'value': 'false'}},
         'broad_mappings': ['http://purl.org/dc/terms/hasPart'],
         'description': "Generic property used to express 'physical' containment "
                        'relationships between DataObjects. NIE extensions are '
                        'encouraged to provide more specific subproperties of this '
                        'one. It is advisable for actual instances of DataObjects to '
                        'use those specific subproperties. Note to the developers: '
                        'Please be aware of the distinction between containment '
                        'relation and provenance. The hasPart relation models physical '
                        'containment, an InformationElement (a nmo:Message) can have a '
                        "'physical' part (an nfo:Attachment).  Also, please note the "
                        'difference between physical containment (hasPart) and logical '
                        'containment (hasLogicalPart) the former has more strict '
                        'meaning. They may occur independently of each other.',
         'domain': 'InformationElement',
         'domain_of': ['InformationElement'],
         'exact_mappings': ['legacy_nie:hasPart'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'inverse': 'isPartOf',
         'is_a': 'relatedTo',
         'multivalued': True,
         'name': 'hasPart',
         'owner': 'InformationElement',
         'range': 'DataObject',
         'required': False,
         'slot_uri': 'nie:hasPart',
         'title': 'hasPart'} })
    htmlContent: Optional[str] = Field(default=None, title="html content", description="""The HTML content of an information element. This property can be used to store text including formatting in a generic fashion.""", json_schema_extra = { "linkml_meta": {'description': 'The HTML content of an information element. This property can '
                        'be used to store text including formatting in a generic '
                        'fashion.',
         'domain': 'InformationElement',
         'domain_of': ['InformationElement'],
         'exact_mappings': ['legacy_nie:htmlContent'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'multivalued': False,
         'name': 'htmlContent',
         'owner': 'InformationElement',
         'range': 'string',
         'required': False,
         'slot_uri': 'nie:htmlContent',
         'title': 'html content'} })
    identifier: Optional[list[str]] = Field(default=None, title="identifier", description="""An unambiguous reference to the InformationElement within a given context. Recommended best practice is to identify the resource by means of a string conforming to a formal identification system.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/identifier',
                            'https://w3id.org/semanticdesktop/nao#identifier'],
         'description': 'An unambiguous reference to the InformationElement within a '
                        'given context. Recommended best practice is to identify the '
                        'resource by means of a string conforming to a formal '
                        'identification system.',
         'domain': 'InformationElement',
         'domain_of': ['InformationElement'],
         'exact_mappings': ['legacy_nie:identifier'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'multivalued': True,
         'name': 'identifier',
         'owner': 'InformationElement',
         'range': 'string',
         'required': False,
         'slot_uri': 'nie:identifier',
         'title': 'identifier'} })
    informationElementDate: Optional[list[datetime ]] = Field(default=None, title="informationElementDate", description="""A point or period of time associated with an event in the lifecycle of an Information Element. A common superproperty for all date-related properties of InformationElements in the NIE Framework.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/date'],
         'description': 'A point or period of time associated with an event in the '
                        'lifecycle of an Information Element. A common superproperty '
                        'for all date-related properties of InformationElements in the '
                        'NIE Framework.',
         'domain': 'InformationElement',
         'domain_of': ['InformationElement'],
         'exact_mappings': ['legacy_nie:informationElementDate'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'multivalued': True,
         'name': 'informationElementDate',
         'owner': 'InformationElement',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nie:informationElementDate',
         'title': 'informationElementDate'} })
    isLogicalPartOf: Optional[list[str]] = Field(default=None, title="isLogicalPartOf", description="""Generic property used to express 'logical' containment relationships between DataObjects. NIE extensions are encouraged to provide more specific subproperties of this one. It is advisable for actual instances of InformationElement to use those specific subproperties. Note the difference between 'physical' containment (isPartOf) and logical containment (isLogicalPartOf)""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'broad_mappings': ['http://purl.org/dc/terms/isPartOf'],
         'description': "Generic property used to express 'logical' containment "
                        'relationships between DataObjects. NIE extensions are '
                        'encouraged to provide more specific subproperties of this '
                        'one. It is advisable for actual instances of '
                        'InformationElement to use those specific subproperties. Note '
                        "the difference between 'physical' containment (isPartOf) and "
                        'logical containment (isLogicalPartOf)',
         'domain': 'InformationElement',
         'domain_of': ['InformationElement'],
         'exact_mappings': ['legacy_nie:isLogicalPartOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'inverse': 'hasLogicalPart',
         'multivalued': True,
         'name': 'isLogicalPartOf',
         'owner': 'InformationElement',
         'range': 'InformationElement',
         'required': False,
         'slot_uri': 'nie:isLogicalPartOf',
         'title': 'isLogicalPartOf'} })
    isStoredAs: Optional[list[str]] = Field(default=None, title="isStoredAs", description="""Links the information element with the DataObject it is stored in.""", json_schema_extra = { "linkml_meta": {'description': 'Links the information element with the DataObject it is '
                        'stored in.',
         'domain': 'InformationElement',
         'domain_of': ['InformationElement'],
         'exact_mappings': ['legacy_nie:isStoredAs'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'inverse': 'interpretedAs',
         'multivalued': True,
         'name': 'isStoredAs',
         'owner': 'InformationElement',
         'range': 'DataObject',
         'required': False,
         'slot_uri': 'nie:isStoredAs',
         'title': 'isStoredAs'} })
    keyword: Optional[list[str]] = Field(default=None, title="keyword", description="""Adapted DublinCore: The topic of the content of the resource, as keyword. No sentences here. Recommended best practice is to select a value from a controlled vocabulary or formal classification scheme. """, json_schema_extra = { "linkml_meta": {'description': 'Adapted DublinCore: The topic of the content of the resource, '
                        'as keyword. No sentences here. Recommended best practice is '
                        'to select a value from a controlled vocabulary or formal '
                        'classification scheme. ',
         'domain': 'InformationElement',
         'domain_of': ['InformationElement'],
         'exact_mappings': ['legacy_nie:keyword'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'multivalued': True,
         'name': 'keyword',
         'owner': 'InformationElement',
         'range': 'string',
         'required': False,
         'slot_uri': 'nie:keyword',
         'title': 'keyword'} })
    language: Optional[str] = Field(default=None, title="language", description="""Language the InformationElement is expressed in. This property applies to the data object in its entirety. If the data object is divisible into parts expressed in multiple languages - more specific properties should be used. Users are encouraged to use the two-letter code specified in the RFC 3066""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/language'],
         'description': 'Language the InformationElement is expressed in. This '
                        'property applies to the data object in its entirety. If the '
                        'data object is divisible into parts expressed in multiple '
                        'languages - more specific properties should be used. Users '
                        'are encouraged to use the two-letter code specified in the '
                        'RFC 3066',
         'domain': 'InformationElement',
         'domain_of': ['InformationElement'],
         'exact_mappings': ['legacy_nie:language'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'multivalued': False,
         'name': 'language',
         'owner': 'InformationElement',
         'range': 'string',
         'required': False,
         'slot_uri': 'nie:language',
         'title': 'language'} })
    legal: Optional[list[str]] = Field(default=None, title="legal", description="""A common superproperty for all properties that point at legal information about an Information Element""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/rights'],
         'description': 'A common superproperty for all properties that point at legal '
                        'information about an Information Element',
         'domain': 'InformationElement',
         'domain_of': ['InformationElement'],
         'exact_mappings': ['legacy_nie:legal'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'multivalued': True,
         'name': 'legal',
         'owner': 'InformationElement',
         'range': 'string',
         'required': False,
         'slot_uri': 'nie:legal',
         'title': 'legal'} })
    links: Optional[list[str]] = Field(default=None, title="links", description="""A linking relation. A piece of content links/mentions a piece of data""", json_schema_extra = { "linkml_meta": {'description': 'A linking relation. A piece of content links/mentions a piece '
                        'of data',
         'domain': 'InformationElement',
         'domain_of': ['InformationElement'],
         'exact_mappings': ['legacy_nie:links'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'is_a': 'relatedTo',
         'multivalued': True,
         'name': 'links',
         'owner': 'InformationElement',
         'range': 'DataObject',
         'required': False,
         'slot_uri': 'nie:links',
         'title': 'links'} })
    mimeType: Optional[str] = Field(default=None, title="mimeType", description="""The mime type of the resource, if available. Example: \"text/plain\". See http://www.iana.org/assignments/media-types/. This property applies to data objects that can be described with one mime type. In cases where the object as a whole has one mime type, while it's parts have other mime types, or there is no mime type that can be applied to the object as a whole, but some parts of the content have mime types - use more specific properties.""", json_schema_extra = { "linkml_meta": {'description': 'The mime type of the resource, if available. Example: '
                        '"text/plain". See '
                        'http://www.iana.org/assignments/media-types/. This property '
                        'applies to data objects that can be described with one mime '
                        'type. In cases where the object as a whole has one mime type, '
                        "while it's parts have other mime types, or there is no mime "
                        'type that can be applied to the object as a whole, but some '
                        'parts of the content have mime types - use more specific '
                        'properties.',
         'domain': 'InformationElement',
         'domain_of': ['InformationElement'],
         'exact_mappings': ['legacy_nie:mimeType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'multivalued': False,
         'name': 'mimeType',
         'owner': 'InformationElement',
         'range': 'string',
         'required': False,
         'slot_uri': 'nie:mimeType',
         'title': 'mimeType'} })
    plainTextContent: Optional[str] = Field(default=None, title="plainTextContent", description="""Plain-text representation of the content of a InformationElement with all markup removed. The main purpose of this property is full-text indexing and search. Its exact content is considered application-specific. The user can make no assumptions about what is and what is not contained within. Applications should use more specific properties wherever possible.""", json_schema_extra = { "linkml_meta": {'description': 'Plain-text representation of the content of a '
                        'InformationElement with all markup removed. The main purpose '
                        'of this property is full-text indexing and search. Its exact '
                        'content is considered application-specific. The user can make '
                        'no assumptions about what is and what is not contained '
                        'within. Applications should use more specific properties '
                        'wherever possible.',
         'domain': 'InformationElement',
         'domain_of': ['InformationElement'],
         'exact_mappings': ['legacy_nie:plainTextContent'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'multivalued': False,
         'name': 'plainTextContent',
         'owner': 'InformationElement',
         'range': 'string',
         'required': False,
         'slot_uri': 'nie:plainTextContent',
         'title': 'plainTextContent'} })
    relatedTo: Optional[list[str]] = Field(default=None, title="relatedTo", description="""A common superproperty for all relations between a piece of content and other pieces of data (which may be interpreted as other pieces of content).""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/relation'],
         'description': 'A common superproperty for all relations between a piece of '
                        'content and other pieces of data (which may be interpreted as '
                        'other pieces of content).',
         'domain': 'InformationElement',
         'domain_of': ['InformationElement'],
         'exact_mappings': ['legacy_nie:relatedTo'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'multivalued': True,
         'name': 'relatedTo',
         'owner': 'InformationElement',
         'range': 'DataObject',
         'required': False,
         'slot_uri': 'nie:relatedTo',
         'title': 'relatedTo'} })
    rootElementOf: Optional[list[str]] = Field(default=None, title="rootElementOf", description="""DataObjects extracted from a single data source are organized into a containment tree. This property links the root of that tree with the datasource it has been extracted from""", json_schema_extra = { "linkml_meta": {'description': 'DataObjects extracted from a single data source are organized '
                        'into a containment tree. This property links the root of that '
                        'tree with the datasource it has been extracted from',
         'domain': 'InformationElement',
         'domain_of': ['InformationElement'],
         'exact_mappings': ['legacy_nie:rootElementOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'multivalued': True,
         'name': 'rootElementOf',
         'owner': 'InformationElement',
         'range': 'DataSource',
         'required': False,
         'slot_uri': 'nie:rootElementOf',
         'title': 'rootElementOf'} })
    subject: Optional[list[str]] = Field(default=None, title="subject", description="""An overall topic of the content of a InformationElement""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/subject'],
         'description': 'An overall topic of the content of a InformationElement',
         'domain': 'InformationElement',
         'domain_of': ['InformationElement'],
         'exact_mappings': ['legacy_nie:subject'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'multivalued': True,
         'name': 'subject',
         'owner': 'InformationElement',
         'range': 'string',
         'required': False,
         'slot_uri': 'nie:subject',
         'title': 'subject'} })
    title: Optional[str] = Field(default=None, title="title", description="""Name given to an InformationElement""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/title',
                            'https://w3id.org/semanticdesktop/nao#prefLabel'],
         'description': 'Name given to an InformationElement',
         'domain': 'InformationElement',
         'domain_of': ['InformationElement'],
         'exact_mappings': ['legacy_nie:title'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'multivalued': False,
         'name': 'title',
         'owner': 'InformationElement',
         'range': 'string',
         'required': False,
         'slot_uri': 'nie:title',
         'title': 'title'} })
    version: Optional[list[str]] = Field(default=None, title="version", description="""The current version of the given data object. Exact semantics is unspecified at this level. Use more specific subproperties if needed.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/terms/hasVersion'],
         'description': 'The current version of the given data object. Exact semantics '
                        'is unspecified at this level. Use more specific subproperties '
                        'if needed.',
         'domain': 'InformationElement',
         'domain_of': ['InformationElement'],
         'exact_mappings': ['legacy_nie:version'],
         'from_schema': 'https://w3id.org/semanticdesktop/nie',
         'multivalued': True,
         'name': 'version',
         'owner': 'InformationElement',
         'range': 'string',
         'required': False,
         'slot_uri': 'nie:version',
         'title': 'version'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'InformationElement',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
Resource.model_rebuild()
DataObject.model_rebuild()
DataSource.model_rebuild()
InformationElement.model_rebuild()
