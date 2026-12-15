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


linkml_meta = LinkMLMeta({'annotations': {'skipped_subjects': {'tag': 'skipped_subjects',
                                          'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#Graph '
                                                   'http://www.w3.org/1999/02/22-rdf-syntax-ns#Property '
                                                   'http://www.w3.org/2000/01/rdf-schema#Class '
                                                   'http://www.w3.org/2000/01/rdf-schema#Resource'},
                     'source_file': {'tag': 'source_file',
                                     'value': 'sources/v011_nao.trig.in'},
                     'upstream_package': {'tag': 'upstream_package',
                                          'value': 'shared-desktop-ontologies'},
                     'upstream_version': {'tag': 'upstream_version',
                                          'value': '0.11.0-1'}},
     'classes': {'Agent': {'class_uri': 'nao:Agent',
                           'description': 'An agent is the artificial counterpart '
                                          'to nao:Party. It can be a software '
                                          'component or some service.',
                           'exact_mappings': ['legacy_nao:Agent'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nao',
                           'is_a': 'Resource',
                           'name': 'Agent',
                           'title': 'agent'},
                 'FreeDesktopIcon': {'class_uri': 'nao:FreeDesktopIcon',
                                     'description': 'Represents a desktop icon as '
                                                    'defined in the FreeDesktop '
                                                    'Icon Naming Standard '
                                                    '(http://standards.freedesktop.org/icon-naming-spec/icon-naming-spec-latest.html).',
                                     'exact_mappings': ['legacy_nao:FreeDesktopIcon'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/nao',
                                     'is_a': 'Symbol',
                                     'name': 'FreeDesktopIcon',
                                     'slots': ['iconName'],
                                     'title': 'freedesktopicon'},
                 'Party': {'class_uri': 'nao:Party',
                           'description': 'Represents a single or a group of '
                                          'individuals',
                           'exact_mappings': ['legacy_nao:Party'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nao',
                           'is_a': 'Resource',
                           'name': 'Party',
                           'title': 'party'},
                 'Symbol': {'class_uri': 'nao:Symbol',
                            'description': 'Represents a symbol, a visual '
                                           'representation of a resource. '
                                           'Typically a local or remote file would '
                                           'be double-typed to be used as a '
                                           'symbol. An alternative is '
                                           'nao:FreeDesktopIcon.',
                            'exact_mappings': ['legacy_nao:Symbol'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nao',
                            'is_a': 'Resource',
                            'name': 'Symbol',
                            'title': 'symbol'},
                 'Tag': {'class_uri': 'nao:Tag',
                         'description': 'Represents a generic tag',
                         'exact_mappings': ['legacy_nao:Tag'],
                         'from_schema': 'https://w3id.org/semanticdesktop/nao',
                         'is_a': 'Resource',
                         'name': 'Tag',
                         'slots': ['isTagFor'],
                         'title': 'tag'}},
     'default_prefix': 'nao',
     'default_range': 'string',
     'description': 'The NAO vocabulary, adapted from its upstream source.',
     'id': 'https://w3id.org/semanticdesktop/nao',
     'imports': ['linkml:types', 'base'],
     'license': 'BSD-style terms of the upstream LICENSE (upstream offers '
                'BSD-style or CC BY-SA 3.0): https://semanticdesktop.link/licence/',
     'metamodel_version': '1.12.0',
     'name': 'nao',
     'prefixes': {'legacy_nao': {'prefix_prefix': 'legacy_nao',
                                 'prefix_reference': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nao#'},
                  'linkml': {'prefix_prefix': 'linkml',
                             'prefix_reference': 'https://w3id.org/linkml/'},
                  'nao': {'prefix_prefix': 'nao',
                          'prefix_reference': 'https://w3id.org/semanticdesktop/nao#'}},
     'see_also': ['https://oscaf.sourceforge.net/nao.html',
                  'https://semanticdesktop.link/original/oscaf/nao.html'],
     'slots': {'altLabel': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                'value': 'false'}},
                            'broad_mappings': ['http://www.w3.org/2000/01/rdf-schema#label'],
                            'description': 'An alternative label alongside the '
                                           'preferred label for a resource',
                            'exact_mappings': ['legacy_nao:altLabel'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nao',
                            'multivalued': True,
                            'name': 'altLabel',
                            'range': 'string',
                            'required': False,
                            'slot_uri': 'nao:altLabel',
                            'title': 'alternative label'},
               'altSymbol': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                             'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'}},
                             'description': 'An alternative symbol representation '
                                            'for a resource',
                             'exact_mappings': ['legacy_nao:altSymbol'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nao',
                             'is_a': 'hasSymbol',
                             'multivalued': True,
                             'name': 'altSymbol',
                             'range': 'Symbol',
                             'required': False,
                             'slot_uri': 'nao:altSymbol',
                             'title': 'alternative symbol'},
               'annotation': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                              'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'},
                                              'range_declared': {'tag': 'range_declared',
                                                                 'value': 'false'}},
                              'description': 'Generic annotation for a resource',
                              'exact_mappings': ['legacy_nao:annotation'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nao',
                              'multivalued': True,
                              'name': 'annotation',
                              'range': 'Resource',
                              'required': False,
                              'slot_uri': 'nao:annotation',
                              'title': 'annotation'},
               'contributor': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                               'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'}},
                               'broad_mappings': ['http://purl.org/dc/elements/1.1/contributor'],
                               'description': 'Refers to a single or a group of '
                                              'individuals that contributed to a '
                                              'resource',
                               'exact_mappings': ['legacy_nao:contributor'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nao',
                               'is_a': 'annotation',
                               'multivalued': True,
                               'name': 'contributor',
                               'range': 'Party',
                               'required': False,
                               'slot_uri': 'nao:contributor',
                               'title': 'contributor'},
               'created': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                           'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'}},
                           'description': 'States the creation, or first '
                                          'modification time for a resource',
                           'exact_mappings': ['legacy_nao:created'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nao',
                           'is_a': 'modified',
                           'multivalued': False,
                           'name': 'created',
                           'range': 'datetime',
                           'required': False,
                           'slot_uri': 'nao:created',
                           'title': 'created at'},
               'creator': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                           'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'}},
                           'broad_mappings': ['http://purl.org/dc/elements/1.1/creator'],
                           'description': 'Refers to the single or group of '
                                          'individuals that created the resource',
                           'exact_mappings': ['legacy_nao:creator'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nao',
                           'is_a': 'annotation',
                           'multivalued': False,
                           'name': 'creator',
                           'range': 'Party',
                           'required': False,
                           'slot_uri': 'nao:creator',
                           'title': 'creator'},
               'deprecated': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                              'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'}},
                              'description': 'If this property is assigned, the '
                                             'subject class, property, or '
                                             'resource, is deprecated and should '
                                             'not be used in production systems '
                                             'any longer. It may be removed '
                                             'without further notice.',
                              'exact_mappings': ['legacy_nao:deprecated'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nao',
                              'multivalued': False,
                              'name': 'deprecated',
                              'range': 'Resource',
                              'required': False,
                              'slot_uri': 'nao:deprecated',
                              'title': 'deprecated'},
               'description': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                   'value': 'false'}},
                               'broad_mappings': ['http://www.w3.org/2000/01/rdf-schema#comment'],
                               'description': 'A non-technical textual annotation '
                                              'for a resource',
                               'exact_mappings': ['legacy_nao:description'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nao',
                               'is_a': 'annotation',
                               'multivalued': True,
                               'name': 'description',
                               'range': 'string',
                               'required': False,
                               'slot_uri': 'nao:description',
                               'title': 'description'},
               'engineeringTool': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                                   'value': 'https://w3id.org/semanticdesktop/nrl#Data'}},
                                   'description': 'Specifies the engineering tool '
                                                  'used to generate the graph',
                                   'exact_mappings': ['legacy_nao:engineeringTool'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nao',
                                   'is_a': 'annotation',
                                   'multivalued': True,
                                   'name': 'engineeringTool',
                                   'range': 'string',
                                   'required': False,
                                   'slot_uri': 'nao:engineeringTool',
                                   'title': 'engineering tool'},
               'hasDefaultNamespace': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                                       'value': 'https://w3id.org/semanticdesktop/nrl#Data'}},
                                       'description': 'Defines the default static '
                                                      'namespace for a graph',
                                       'exact_mappings': ['legacy_nao:hasDefaultNamespace'],
                                       'from_schema': 'https://w3id.org/semanticdesktop/nao',
                                       'is_a': 'annotation',
                                       'multivalued': False,
                                       'name': 'hasDefaultNamespace',
                                       'range': 'string',
                                       'required': False,
                                       'slot_uri': 'nao:hasDefaultNamespace',
                                       'title': 'has default namespace'},
               'hasDefaultNamespaceAbbreviation': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                                                   'value': 'https://w3id.org/semanticdesktop/nrl#Data'}},
                                                   'description': 'Defines the '
                                                                  'default static '
                                                                  'namespace '
                                                                  'abbreviation '
                                                                  'for a graph',
                                                   'exact_mappings': ['legacy_nao:hasDefaultNamespaceAbbreviation'],
                                                   'from_schema': 'https://w3id.org/semanticdesktop/nao',
                                                   'is_a': 'annotation',
                                                   'multivalued': False,
                                                   'name': 'hasDefaultNamespaceAbbreviation',
                                                   'range': 'string',
                                                   'required': False,
                                                   'slot_uri': 'nao:hasDefaultNamespaceAbbreviation',
                                                   'title': 'has default namespace '
                                                            'abbreviation'},
               'hasSubResource': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                      'value': 'false'},
                                                  'userVisible': {'tag': 'userVisible',
                                                                  'value': 'false'}},
                                  'description': 'Defines a relationship between a '
                                                 'resource and one or more sub '
                                                 'resources. Descriptions of '
                                                 'sub-resources are only '
                                                 'interpretable when the '
                                                 'super-resource exists. Deleting '
                                                 'a super-resource should then '
                                                 'also delete all sub-resources, '
                                                 'and transferring a '
                                                 'super-resource (for example, '
                                                 'sending it to another user) must '
                                                 'also include the sub-resource.',
                                  'exact_mappings': ['legacy_nao:hasSubResource'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nao',
                                  'inverse': 'hasSuperResource',
                                  'is_a': 'isRelated',
                                  'multivalued': True,
                                  'name': 'hasSubResource',
                                  'range': 'Resource',
                                  'required': False,
                                  'slot_uri': 'nao:hasSubResource',
                                  'title': 'has Subresource'},
               'hasSuperResource': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                        'value': 'false'},
                                                    'userVisible': {'tag': 'userVisible',
                                                                    'value': 'false'}},
                                    'description': 'Defines a relationship between '
                                                   'a resource and one or more '
                                                   'super resources',
                                    'exact_mappings': ['legacy_nao:hasSuperResource'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nao',
                                    'inverse': 'hasSubResource',
                                    'is_a': 'isRelated',
                                    'multivalued': True,
                                    'name': 'hasSuperResource',
                                    'range': 'Resource',
                                    'required': False,
                                    'slot_uri': 'nao:hasSuperResource',
                                    'title': 'has Superresource'},
               'hasSymbol': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                             'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'}},
                             'description': 'Annotation for a resource in the form '
                                            'of a visual representation. Typically '
                                            'the symbol is a double-typed image '
                                            'file or a nao:FreeDesktopIcon.',
                             'exact_mappings': ['legacy_nao:hasSymbol'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nao',
                             'multivalued': True,
                             'name': 'hasSymbol',
                             'range': 'Symbol',
                             'required': False,
                             'slot_uri': 'nao:hasSymbol',
                             'title': 'has symbol'},
               'hasTag': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                          'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'}},
                          'description': 'Defines an existing tag for a resource',
                          'exact_mappings': ['legacy_nao:hasTag'],
                          'from_schema': 'https://w3id.org/semanticdesktop/nao',
                          'inverse': 'isTagFor',
                          'is_a': 'annotation',
                          'multivalued': True,
                          'name': 'hasTag',
                          'range': 'Tag',
                          'required': False,
                          'slot_uri': 'nao:hasTag',
                          'title': 'has tag'},
               'hasTopic': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                'value': 'false'}},
                            'description': 'Defines a relationship between two '
                                           'resources, where the object is a topic '
                                           'of the subject',
                            'exact_mappings': ['legacy_nao:hasTopic'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nao',
                            'inverse': 'isTopicOf',
                            'is_a': 'isRelated',
                            'multivalued': True,
                            'name': 'hasTopic',
                            'range': 'Resource',
                            'required': False,
                            'slot_uri': 'nao:hasTopic',
                            'title': 'has topic'},
               'iconName': {'description': 'Defines a name for a FreeDesktop Icon '
                                           'as defined in the FreeDesktop Icon '
                                           'Naming Standard',
                            'domain': 'FreeDesktopIcon',
                            'domain_of': ['FreeDesktopIcon'],
                            'exact_mappings': ['legacy_nao:iconName'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nao',
                            'is_a': 'identifier',
                            'multivalued': True,
                            'name': 'iconName',
                            'range': 'string',
                            'required': True,
                            'slot_uri': 'nao:iconName',
                            'title': 'iconname'},
               'identifier': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                              'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'},
                                              'range_declared': {'tag': 'range_declared',
                                                                 'value': 'false'}},
                              'description': 'Defines a generic identifier for a '
                                             'resource',
                              'exact_mappings': ['legacy_nao:identifier'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nao',
                              'multivalued': True,
                              'name': 'identifier',
                              'range': 'Resource',
                              'required': False,
                              'slot_uri': 'nao:identifier',
                              'title': 'identifier'},
               'isDataGraphFor': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                                  'value': 'https://w3id.org/semanticdesktop/nrl#InstanceBase'}},
                                  'description': 'Links a named graph to the '
                                                 'resource for which it contains '
                                                 'metadata. Its typical usage '
                                                 'would be to link the graph '
                                                 'containing extracted file '
                                                 'metadata to the file resource. '
                                                 'This allows for easy maintenance '
                                                 'later on.',
                                  'exact_mappings': ['legacy_nao:isDataGraphFor'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nao',
                                  'multivalued': True,
                                  'name': 'isDataGraphFor',
                                  'range': 'Resource',
                                  'required': False,
                                  'slot_uri': 'nao:isDataGraphFor',
                                  'title': 'is data graph for'},
               'isRelated': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                 'value': 'false'}},
                             'description': 'Defines an annotation for a resource '
                                            'in the form of a relationship between '
                                            'the subject resource and another '
                                            'resource',
                             'exact_mappings': ['legacy_nao:isRelated'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nao',
                             'is_a': 'annotation',
                             'multivalued': True,
                             'name': 'isRelated',
                             'range': 'Resource',
                             'required': False,
                             'slot_uri': 'nao:isRelated',
                             'symmetric': True,
                             'title': 'is related to'},
               'isTagFor': {'description': 'States which resources a tag is '
                                           'associated with',
                            'domain': 'Tag',
                            'domain_of': ['Tag'],
                            'exact_mappings': ['legacy_nao:isTagFor'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nao',
                            'inverse': 'hasTag',
                            'is_a': 'annotation',
                            'multivalued': True,
                            'name': 'isTagFor',
                            'range': 'Resource',
                            'required': False,
                            'slot_uri': 'nao:isTagFor',
                            'title': 'is tag for'},
               'isTopicOf': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                 'value': 'false'}},
                             'description': 'Defines a relationship between two '
                                            'resources, where the subject is a '
                                            'topic of the object',
                             'exact_mappings': ['legacy_nao:isTopicOf'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nao',
                             'inverse': 'hasTopic',
                             'is_a': 'isRelated',
                             'multivalued': True,
                             'name': 'isTopicOf',
                             'range': 'Resource',
                             'required': False,
                             'slot_uri': 'nao:isTopicOf',
                             'title': 'is topic of'},
               'lastModified': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                                'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'}},
                                'description': 'States the last modification time '
                                               'for a resource',
                                'exact_mappings': ['legacy_nao:lastModified'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nao',
                                'is_a': 'modified',
                                'multivalued': False,
                                'name': 'lastModified',
                                'range': 'datetime',
                                'required': False,
                                'slot_uri': 'nao:lastModified',
                                'title': 'last modified at'},
               'maintainedBy': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                                'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'}},
                                'description': 'The agent that maintains this '
                                               'resource, ie. created it and knows '
                                               'what to do with it.',
                                'exact_mappings': ['legacy_nao:maintainedBy'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nao',
                                'is_a': 'annotation',
                                'multivalued': True,
                                'name': 'maintainedBy',
                                'range': 'Agent',
                                'required': False,
                                'slot_uri': 'nao:maintainedBy',
                                'title': 'maintained by'},
               'modified': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                            'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'}},
                            'broad_mappings': ['http://purl.org/dc/terms/modified'],
                            'description': 'States the modification time for a '
                                           'resource',
                            'exact_mappings': ['legacy_nao:modified'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nao',
                            'is_a': 'annotation',
                            'multivalued': True,
                            'name': 'modified',
                            'range': 'datetime',
                            'required': False,
                            'slot_uri': 'nao:modified',
                            'title': 'modified at'},
               'numericRating': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                                 'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'}},
                                 'description': ' Annotation for a resource in the '
                                                'form of a numeric rating (float '
                                                'value), allowed values are '
                                                'between 1 and 10 whereas 0 is '
                                                'interpreted as not set',
                                 'exact_mappings': ['legacy_nao:numericRating'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nao',
                                 'is_a': 'rating',
                                 'mixins': ['scoreParameter'],
                                 'multivalued': False,
                                 'name': 'numericRating',
                                 'range': 'integer',
                                 'required': False,
                                 'slot_uri': 'nao:numericRating',
                                 'title': 'numeric rating'},
               'personalIdentifier': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                          'value': 'false'},
                                                      'source_property_type': {'tag': 'source_property_type',
                                                                               'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
                                      'description': 'Defines a personal string '
                                                     'identifier for a resource',
                                      'exact_mappings': ['legacy_nao:personalIdentifier'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/nao',
                                      'is_a': 'identifier',
                                      'multivalued': True,
                                      'name': 'personalIdentifier',
                                      'range': 'string',
                                      'required': False,
                                      'slot_uri': 'nao:personalIdentifier',
                                      'title': 'personal identifier'},
               'pluralPrefLabel': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                       'value': 'false'}},
                                   'broad_mappings': ['http://www.w3.org/2000/01/rdf-schema#label'],
                                   'description': 'The plural form of the '
                                                  'preferred label for a resource',
                                   'exact_mappings': ['legacy_nao:pluralPrefLabel'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nao',
                                   'multivalued': False,
                                   'name': 'pluralPrefLabel',
                                   'range': 'string',
                                   'required': False,
                                   'slot_uri': 'nao:pluralPrefLabel',
                                   'title': 'preferred label plural form'},
               'prefLabel': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                 'value': 'false'}},
                             'broad_mappings': ['http://www.w3.org/2000/01/rdf-schema#label'],
                             'description': 'A preferred label for a resource',
                             'exact_mappings': ['legacy_nao:prefLabel'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nao',
                             'multivalued': False,
                             'name': 'prefLabel',
                             'range': 'string',
                             'required': False,
                             'slot_uri': 'nao:prefLabel',
                             'title': 'preferred label'},
               'prefSymbol': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                              'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'}},
                              'description': 'A unique preferred symbol '
                                             'representation for a resource',
                              'exact_mappings': ['legacy_nao:prefSymbol'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nao',
                              'is_a': 'hasSymbol',
                              'multivalued': False,
                              'name': 'prefSymbol',
                              'range': 'Symbol',
                              'required': False,
                              'slot_uri': 'nao:prefSymbol',
                              'title': 'preferred symbol'},
               'rating': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                          'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'},
                                          'range_declared': {'tag': 'range_declared',
                                                             'value': 'false'},
                                          'source_property_type': {'tag': 'source_property_type',
                                                                   'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#NonDefiningProperty'}},
                          'description': 'Annotation for a resource in the form of '
                                         'an unrestricted rating',
                          'exact_mappings': ['legacy_nao:rating'],
                          'from_schema': 'https://w3id.org/semanticdesktop/nao',
                          'is_a': 'annotation',
                          'multivalued': True,
                          'name': 'rating',
                          'range': 'Resource',
                          'required': False,
                          'slot_uri': 'nao:rating',
                          'title': 'rating'},
               'score': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                         'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'},
                                         'userVisible': {'tag': 'userVisible',
                                                         'value': 'false'}},
                         'description': 'An authoritative score for an item valued '
                                        'between 0 and 1',
                         'exact_mappings': ['legacy_nao:score'],
                         'from_schema': 'https://w3id.org/semanticdesktop/nao',
                         'is_a': 'annotation',
                         'multivalued': False,
                         'name': 'score',
                         'range': 'float',
                         'required': False,
                         'slot_uri': 'nao:score',
                         'title': 'score'},
               'scoreParameter': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                                  'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'}},
                                  'description': 'A marker property to mark '
                                                 'selected properties which are '
                                                 'input to a mathematical '
                                                 'algorithm to generate scores for '
                                                 'resources. Properties are marked '
                                                 'by being defined as '
                                                 'subproperties of this property',
                                  'exact_mappings': ['legacy_nao:scoreParameter'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nao',
                                  'is_a': 'annotation',
                                  'multivalued': True,
                                  'name': 'scoreParameter',
                                  'range': 'float',
                                  'required': False,
                                  'slot_uri': 'nao:scoreParameter',
                                  'title': 'scoreparameter'},
               'serializationLanguage': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                                         'value': 'https://w3id.org/semanticdesktop/nrl#DocumentGraph'}},
                                         'description': 'States the serialization '
                                                        'language for a named '
                                                        'graph that is represented '
                                                        'within a document',
                                         'exact_mappings': ['legacy_nao:serializationLanguage'],
                                         'from_schema': 'https://w3id.org/semanticdesktop/nao',
                                         'multivalued': False,
                                         'name': 'serializationLanguage',
                                         'range': 'string',
                                         'required': False,
                                         'slot_uri': 'nao:serializationLanguage',
                                         'title': 'serialization language'},
               'status': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                          'value': 'https://w3id.org/semanticdesktop/nrl#Data'}},
                          'description': 'Specifies the status of a graph, stable, '
                                         'unstable or testing',
                          'exact_mappings': ['legacy_nao:status'],
                          'from_schema': 'https://w3id.org/semanticdesktop/nao',
                          'is_a': 'annotation',
                          'multivalued': False,
                          'name': 'status',
                          'range': 'string',
                          'required': False,
                          'slot_uri': 'nao:status',
                          'title': 'status'},
               'userVisible': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                               'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'},
                                               'userVisible': {'tag': 'userVisible',
                                                               'value': 'false'}},
                               'description': 'Mark a property, class, or even '
                                              'resource as user visible or not. '
                                              'Non-user-visible entities should '
                                              'never be presented to the user. By '
                                              'default everything is user-visible.',
                               'exact_mappings': ['legacy_nao:userVisible'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nao',
                               'multivalued': False,
                               'name': 'userVisible',
                               'range': 'boolean',
                               'required': False,
                               'slot_uri': 'nao:userVisible',
                               'title': 'user visible'},
               'version': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                           'value': 'https://w3id.org/semanticdesktop/nrl#Data'}},
                           'description': 'Specifies the version of a graph, in '
                                          'numeric format',
                           'exact_mappings': ['legacy_nao:version'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nao',
                           'is_a': 'annotation',
                           'multivalued': False,
                           'name': 'version',
                           'range': 'float',
                           'required': False,
                           'slot_uri': 'nao:version',
                           'title': 'version'}},
     'source': 'https://sources.debian.org/data/main/s/shared-desktop-ontologies/0.11.0-1/nao/nao.trig.in',
     'source_file': 'src/semanticdesktop/schema/nao.yaml',
     'title': 'NAO vocabulary',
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


class Agent(Resource):
    """
    An agent is the artificial counterpart to nao:Party. It can be a software component or some service.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nao:Agent',
         'description': 'An agent is the artificial counterpart to nao:Party. It can '
                        'be a software component or some service.',
         'exact_mappings': ['legacy_nao:Agent'],
         'from_schema': 'https://w3id.org/semanticdesktop/nao',
         'is_a': 'Resource',
         'name': 'Agent',
         'title': 'agent'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Agent',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Party(Resource):
    """
    Represents a single or a group of individuals
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nao:Party',
         'description': 'Represents a single or a group of individuals',
         'exact_mappings': ['legacy_nao:Party'],
         'from_schema': 'https://w3id.org/semanticdesktop/nao',
         'is_a': 'Resource',
         'name': 'Party',
         'title': 'party'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Party',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Symbol(Resource):
    """
    Represents a symbol, a visual representation of a resource. Typically a local or remote file would be double-typed to be used as a symbol. An alternative is nao:FreeDesktopIcon.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nao:Symbol',
         'description': 'Represents a symbol, a visual representation of a resource. '
                        'Typically a local or remote file would be double-typed to be '
                        'used as a symbol. An alternative is nao:FreeDesktopIcon.',
         'exact_mappings': ['legacy_nao:Symbol'],
         'from_schema': 'https://w3id.org/semanticdesktop/nao',
         'is_a': 'Resource',
         'name': 'Symbol',
         'title': 'symbol'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Symbol',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class FreeDesktopIcon(Symbol):
    """
    Represents a desktop icon as defined in the FreeDesktop Icon Naming Standard (http://standards.freedesktop.org/icon-naming-spec/icon-naming-spec-latest.html).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nao:FreeDesktopIcon',
         'description': 'Represents a desktop icon as defined in the FreeDesktop Icon '
                        'Naming Standard '
                        '(http://standards.freedesktop.org/icon-naming-spec/icon-naming-spec-latest.html).',
         'exact_mappings': ['legacy_nao:FreeDesktopIcon'],
         'from_schema': 'https://w3id.org/semanticdesktop/nao',
         'is_a': 'Symbol',
         'name': 'FreeDesktopIcon',
         'slots': ['iconName'],
         'title': 'freedesktopicon'})

    iconName: list[str] = Field(default=..., title="iconname", description="""Defines a name for a FreeDesktop Icon as defined in the FreeDesktop Icon Naming Standard""", json_schema_extra = { "linkml_meta": {'description': 'Defines a name for a FreeDesktop Icon as defined in the '
                        'FreeDesktop Icon Naming Standard',
         'domain': 'FreeDesktopIcon',
         'domain_of': ['FreeDesktopIcon'],
         'exact_mappings': ['legacy_nao:iconName'],
         'from_schema': 'https://w3id.org/semanticdesktop/nao',
         'is_a': 'identifier',
         'multivalued': True,
         'name': 'iconName',
         'owner': 'FreeDesktopIcon',
         'range': 'string',
         'required': True,
         'slot_uri': 'nao:iconName',
         'title': 'iconname'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'FreeDesktopIcon',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Tag(Resource):
    """
    Represents a generic tag
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nao:Tag',
         'description': 'Represents a generic tag',
         'exact_mappings': ['legacy_nao:Tag'],
         'from_schema': 'https://w3id.org/semanticdesktop/nao',
         'is_a': 'Resource',
         'name': 'Tag',
         'slots': ['isTagFor'],
         'title': 'tag'})

    isTagFor: Optional[list[str]] = Field(default=None, title="is tag for", description="""States which resources a tag is associated with""", json_schema_extra = { "linkml_meta": {'description': 'States which resources a tag is associated with',
         'domain': 'Tag',
         'domain_of': ['Tag'],
         'exact_mappings': ['legacy_nao:isTagFor'],
         'from_schema': 'https://w3id.org/semanticdesktop/nao',
         'inverse': 'hasTag',
         'is_a': 'annotation',
         'multivalued': True,
         'name': 'isTagFor',
         'owner': 'Tag',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nao:isTagFor',
         'title': 'is tag for'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Tag',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
Resource.model_rebuild()
Agent.model_rebuild()
Party.model_rebuild()
Symbol.model_rebuild()
FreeDesktopIcon.model_rebuild()
Tag.model_rebuild()
