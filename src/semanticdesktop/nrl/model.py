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
version = "0.2.1"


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
                                     'value': 'sources/v011_nrl.trig.in'},
                     'upstream_package': {'tag': 'upstream_package',
                                          'value': 'shared-desktop-ontologies'},
                     'upstream_version': {'tag': 'upstream_version',
                                          'value': '0.11.0-1'}},
     'classes': {'AsymmetricProperty': {'class_uri': 'nrl:AsymmetricProperty',
                                        'description': 'A marker class to identify '
                                                       'asymmetric properties. It '
                                                       'names an RDF property '
                                                       'characteristic and does '
                                                       'not constrain slots in '
                                                       'this model.',
                                        'exact_mappings': ['legacy_nrl:AsymmetricProperty'],
                                        'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                        'in_subset': ['property_characteristics'],
                                        'is_a': 'Resource',
                                        'name': 'AsymmetricProperty',
                                        'title': 'AsymmetricProperty'},
                 'Configuration': {'class_uri': 'nrl:Configuration',
                                   'description': 'Represents a named graph '
                                                  'containing configuration data',
                                   'exact_mappings': ['legacy_nrl:Configuration'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                   'in_subset': ['ontology_and_schema'],
                                   'is_a': 'Data',
                                   'name': 'Configuration',
                                   'title': 'Configuration'},
                 'Data': {'class_uri': 'nrl:Data',
                          'description': 'An abstract class representing all named '
                                         'graph roles',
                          'exact_mappings': ['legacy_nrl:Data'],
                          'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                          'in_subset': ['graphs_and_data'],
                          'is_a': 'Graph',
                          'name': 'Data',
                          'slots': ['hasSemantics', 'imports'],
                          'title': 'Data'},
                 'DefiningProperty': {'broad_mappings': ['http://www.w3.org/1999/02/22-rdf-syntax-ns#Property'],
                                      'class_uri': 'nrl:DefiningProperty',
                                      'description': "A defining property's value "
                                                     'is part of what defines a '
                                                     'resource, changing it means\n'
                                                     '                          '
                                                     'means chaning the identity '
                                                     'of the resource. The set of '
                                                     'values of all defining\n'
                                                     '                          '
                                                     'properties of a resource '
                                                     'make up its identify.\n'
                                                     '                          '
                                                     'Whenever comparing resources '
                                                     'or sharing them the value of '
                                                     'this property should\n'
                                                     '                          be '
                                                     'taken into account. By '
                                                     'default all properties with '
                                                     'a literal range are to be\n'
                                                     '                          '
                                                     'treated as defining '
                                                     'properties unless they are '
                                                     'marked as '
                                                     'nrl:NonDefiningProperty.\n'
                                                     '\n'
                                                     'It names an RDF property '
                                                     'characteristic and does not '
                                                     'constrain slots in this '
                                                     'model.',
                                      'exact_mappings': ['legacy_nrl:DefiningProperty'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                      'in_subset': ['property_characteristics'],
                                      'is_a': 'Resource',
                                      'name': 'DefiningProperty',
                                      'title': 'defining property'},
                 'DiscardableInstanceBase': {'class_uri': 'nrl:DiscardableInstanceBase',
                                             'description': 'A named graph '
                                                            'containing instance '
                                                            'data that can be '
                                                            'recreated by '
                                                            'analyzing the '
                                                            'original resources. '
                                                            'Intended to be used '
                                                            'by metadata '
                                                            'extractors.',
                                             'exact_mappings': ['legacy_nrl:DiscardableInstanceBase'],
                                             'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                             'in_subset': ['graphs_and_data'],
                                             'is_a': 'InstanceBase',
                                             'name': 'DiscardableInstanceBase',
                                             'title': 'DiscardableInstanceBase'},
                 'DocumentGraph': {'class_uri': 'nrl:DocumentGraph',
                                   'description': 'A marker class to identify '
                                                  'named graphs that exist within '
                                                  'a physical document',
                                   'exact_mappings': ['legacy_nrl:DocumentGraph'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                   'in_subset': ['graphs_and_data'],
                                   'is_a': 'Graph',
                                   'name': 'DocumentGraph',
                                   'title': 'DocumentGraph'},
                 'ExternalViewSpecification': {'class_uri': 'nrl:ExternalViewSpecification',
                                               'description': 'Represents an '
                                                              'external view '
                                                              'specification, this '
                                                              'usually being a '
                                                              'program which '
                                                              'automatically '
                                                              'generates the '
                                                              'required view for '
                                                              'an input graph',
                                               'exact_mappings': ['legacy_nrl:ExternalViewSpecification'],
                                               'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                               'in_subset': ['views_and_rules'],
                                               'is_a': 'ViewSpecification',
                                               'name': 'ExternalViewSpecification',
                                               'slots': ['externalRealizer'],
                                               'title': 'ExternalViewSpecification'},
                 'FunctionalProperty': {'class_uri': 'nrl:FunctionalProperty',
                                        'description': 'A marker class to identify '
                                                       'functional properties. It '
                                                       'names an RDF property '
                                                       'characteristic and does '
                                                       'not constrain slots in '
                                                       'this model.',
                                        'exact_mappings': ['legacy_nrl:FunctionalProperty'],
                                        'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                        'in_subset': ['property_characteristics'],
                                        'is_a': 'Resource',
                                        'name': 'FunctionalProperty',
                                        'title': 'FunctionalProperty'},
                 'Graph': {'class_uri': 'nrl:Graph',
                           'description': 'Represents a named graph',
                           'exact_mappings': ['legacy_nrl:Graph'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                           'in_subset': ['graphs_and_data'],
                           'is_a': 'Resource',
                           'name': 'Graph',
                           'slots': ['equivalentGraph',
                                     'subGraphOf',
                                     'superGraphOf',
                                     'updatable'],
                           'title': 'Graph'},
                 'GraphMetadata': {'class_uri': 'nrl:GraphMetadata',
                                   'description': 'Represents a special named '
                                                  'graph that contains metadata '
                                                  'for another graph',
                                   'exact_mappings': ['legacy_nrl:GraphMetadata'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                   'in_subset': ['graphs_and_data'],
                                   'is_a': 'Data',
                                   'name': 'GraphMetadata',
                                   'slots': ['coreGraphMetadataFor',
                                             'graphMetadataFor'],
                                   'title': 'GraphMetadata'},
                 'GraphView': {'class_uri': 'nrl:GraphView',
                               'description': 'Identifies a graph which is itself '
                                              'a view of another named graph',
                               'exact_mappings': ['legacy_nrl:GraphView'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                               'in_subset': ['graphs_and_data'],
                               'is_a': 'Graph',
                               'name': 'GraphView',
                               'slots': ['hasSpecification', 'viewOn'],
                               'title': 'GraphView'},
                 'InstanceBase': {'class_uri': 'nrl:InstanceBase',
                                  'description': 'Represents a named graph '
                                                 'containing instance data',
                                  'exact_mappings': ['legacy_nrl:InstanceBase'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                  'in_subset': ['graphs_and_data'],
                                  'is_a': 'Data',
                                  'name': 'InstanceBase',
                                  'title': 'InstanceBase'},
                 'InverseFunctionalProperty': {'class_uri': 'nrl:InverseFunctionalProperty',
                                               'description': 'A marker class to '
                                                              'identify inverse '
                                                              'functional '
                                                              'properties. It '
                                                              'names an RDF '
                                                              'property '
                                                              'characteristic and '
                                                              'does not constrain '
                                                              'slots in this '
                                                              'model.',
                                               'exact_mappings': ['legacy_nrl:InverseFunctionalProperty'],
                                               'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                               'in_subset': ['property_characteristics'],
                                               'is_a': 'Resource',
                                               'name': 'InverseFunctionalProperty',
                                               'title': 'InverseFunctionalProperty'},
                 'KnowledgeBase': {'class_uri': 'nrl:KnowledgeBase',
                                   'description': 'Represents a named graph '
                                                  'containing both schematic and '
                                                  'instance data',
                                   'exact_mappings': ['legacy_nrl:KnowledgeBase'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                   'in_subset': ['ontology_and_schema'],
                                   'is_a': 'InstanceBase',
                                   'mixins': ['Ontology'],
                                   'name': 'KnowledgeBase',
                                   'title': 'KnowledgeBase'},
                 'NonDefiningProperty': {'broad_mappings': ['http://www.w3.org/1999/02/22-rdf-syntax-ns#Property'],
                                         'class_uri': 'nrl:NonDefiningProperty',
                                         'description': "A non-defining property's "
                                                        'value is not part of what '
                                                        'defines a resource, it '
                                                        'rather\n'
                                                        '                          '
                                                        "is part of the resource's "
                                                        'state or expresses an '
                                                        'opinion about the '
                                                        'resource. Whenever\n'
                                                        '                          '
                                                        'comparing resources or '
                                                        'sharing them the value of '
                                                        'this property should not '
                                                        'be taken into\n'
                                                        '                          '
                                                        'account. By default all '
                                                        'properties with a '
                                                        'resource range are to be '
                                                        'treated as\n'
                                                        '                          '
                                                        'non-defining properties '
                                                        'unless they are marked as '
                                                        'nrl:DefiningProperty.\n'
                                                        '\n'
                                                        'It names an RDF property '
                                                        'characteristic and does '
                                                        'not constrain slots in '
                                                        'this model.',
                                         'exact_mappings': ['legacy_nrl:NonDefiningProperty'],
                                         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                         'in_subset': ['property_characteristics'],
                                         'is_a': 'Resource',
                                         'name': 'NonDefiningProperty',
                                         'title': 'non-defining property'},
                 'Ontology': {'class_uri': 'nrl:Ontology',
                              'description': 'Represents a named graph having the '
                                             'role of an Ontology',
                              'exact_mappings': ['legacy_nrl:Ontology'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                              'in_subset': ['ontology_and_schema'],
                              'is_a': 'Schema',
                              'name': 'Ontology',
                              'title': 'Ontology'},
                 'ReflexiveProperty': {'class_uri': 'nrl:ReflexiveProperty',
                                       'description': 'A marker class to identify '
                                                      'reflexive properties. It '
                                                      'names an RDF property '
                                                      'characteristic and does not '
                                                      'constrain slots in this '
                                                      'model.',
                                       'exact_mappings': ['legacy_nrl:ReflexiveProperty'],
                                       'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                       'in_subset': ['property_characteristics'],
                                       'is_a': 'Resource',
                                       'name': 'ReflexiveProperty',
                                       'title': 'ReflexiveProperty'},
                 'RuleViewSpecification': {'class_uri': 'nrl:RuleViewSpecification',
                                           'description': 'Represents a view '
                                                          'specification that is '
                                                          'composed of a set of '
                                                          'rules which generate '
                                                          'the required view from '
                                                          'the input graph upon '
                                                          'firing',
                                           'exact_mappings': ['legacy_nrl:RuleViewSpecification'],
                                           'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                           'in_subset': ['views_and_rules'],
                                           'is_a': 'ViewSpecification',
                                           'name': 'RuleViewSpecification',
                                           'slots': ['rule', 'ruleLanguage'],
                                           'title': 'RuleViewSpecification'},
                 'Schema': {'class_uri': 'nrl:Schema',
                            'description': 'Represents a named graph containing '
                                           'schematic data',
                            'exact_mappings': ['legacy_nrl:Schema'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                            'in_subset': ['ontology_and_schema'],
                            'is_a': 'Data',
                            'name': 'Schema',
                            'title': 'Schema'},
                 'Semantics': {'class_uri': 'nrl:Semantics',
                               'description': 'Represents some declarative '
                                              'semantics',
                               'exact_mappings': ['legacy_nrl:Semantics'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                               'in_subset': ['ontology_and_schema'],
                               'is_a': 'Resource',
                               'name': 'Semantics',
                               'slots': ['semanticsDefinedBy'],
                               'title': 'Semantics'},
                 'SymmetricProperty': {'class_uri': 'nrl:SymmetricProperty',
                                       'description': 'A marker class to identify '
                                                      'symmetric properties. It '
                                                      'names an RDF property '
                                                      'characteristic and does not '
                                                      'constrain slots in this '
                                                      'model.',
                                       'exact_mappings': ['legacy_nrl:SymmetricProperty'],
                                       'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                       'in_subset': ['property_characteristics'],
                                       'is_a': 'Resource',
                                       'name': 'SymmetricProperty',
                                       'title': 'SymmetricProperty'},
                 'TransitiveProperty': {'class_uri': 'nrl:TransitiveProperty',
                                        'description': 'A marker class to identify '
                                                       'transitive properties. It '
                                                       'names an RDF property '
                                                       'characteristic and does '
                                                       'not constrain slots in '
                                                       'this model.',
                                        'exact_mappings': ['legacy_nrl:TransitiveProperty'],
                                        'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                        'in_subset': ['property_characteristics'],
                                        'is_a': 'Resource',
                                        'name': 'TransitiveProperty',
                                        'title': 'TransitiveProperty'},
                 'ViewSpecification': {'class_uri': 'nrl:ViewSpecification',
                                       'description': 'Represents a specification '
                                                      'of the means to achieve a '
                                                      'transformation of an input '
                                                      'graph into the required '
                                                      'graph view',
                                       'exact_mappings': ['legacy_nrl:ViewSpecification'],
                                       'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                       'in_subset': ['views_and_rules'],
                                       'is_a': 'Resource',
                                       'name': 'ViewSpecification',
                                       'slots': ['realizes'],
                                       'title': 'ViewSpecification'}},
     'default_prefix': 'nrl',
     'default_range': 'string',
     'description': 'The NRL vocabulary, adapted from its upstream source.',
     'enums': {'GraphEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                              'value': 'https://w3id.org/semanticdesktop/nrl#Graph'}},
                             'description': 'Individuals of the class Graph.',
                             'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                             'name': 'GraphEnum',
                             'permissible_values': {'DefaultGraph': {'description': 'Represents '
                                                                                    'the '
                                                                                    'default '
                                                                                    'graph, '
                                                                                    'the '
                                                                                    'graph '
                                                                                    'which '
                                                                                    'contains '
                                                                                    'any '
                                                                                    'triple '
                                                                                    'that '
                                                                                    'does '
                                                                                    'not '
                                                                                    'belong '
                                                                                    'to '
                                                                                    'any '
                                                                                    'other '
                                                                                    'named '
                                                                                    'graph',
                                                                     'exact_mappings': ['legacy_nrl:DefaultGraph'],
                                                                     'meaning': 'nrl:DefaultGraph',
                                                                     'text': 'DefaultGraph',
                                                                     'title': 'DefaultGraph'}}}},
     'id': 'https://w3id.org/semanticdesktop/nrl',
     'imports': ['linkml:types', 'base'],
     'license': 'BSD-style terms of the upstream LICENSE (upstream offers '
                'BSD-style or CC BY-SA 3.0): https://semanticdesktop.link/licence/',
     'metamodel_version': '1.12.0',
     'name': 'nrl',
     'prefixes': {'legacy_nrl': {'prefix_prefix': 'legacy_nrl',
                                 'prefix_reference': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#'},
                  'linkml': {'prefix_prefix': 'linkml',
                             'prefix_reference': 'https://w3id.org/linkml/'},
                  'nrl': {'prefix_prefix': 'nrl',
                          'prefix_reference': 'https://w3id.org/semanticdesktop/nrl#'}},
     'see_also': ['https://oscaf.sourceforge.net/nrl.html'],
     'slots': {'cardinality': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                               'value': 'http://www.w3.org/1999/02/22-rdf-syntax-ns#Property'}},
                               'description': 'Specifies the precise value '
                                              'cardinality for a specific property',
                               'exact_mappings': ['legacy_nrl:cardinality'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                               'in_subset': ['property_characteristics'],
                               'multivalued': True,
                               'name': 'cardinality',
                               'range': 'string',
                               'required': False,
                               'slot_uri': 'nrl:cardinality',
                               'title': 'cardinality'},
               'coreGraphMetadataFor': {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                                                 'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
                                        'description': 'Links a metadata graph to '
                                                       'the graph for which it '
                                                       'specifies the core graph '
                                                       'properties including the '
                                                       'semantics and the graph '
                                                       'namespace. A graph can '
                                                       'have only one unique core '
                                                       'metadata graph',
                                        'domain': 'GraphMetadata',
                                        'domain_of': ['GraphMetadata'],
                                        'exact_mappings': ['legacy_nrl:coreGraphMetadataFor'],
                                        'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                        'in_subset': ['graphs_and_data'],
                                        'is_a': 'graphMetadataFor',
                                        'multivalued': True,
                                        'name': 'coreGraphMetadataFor',
                                        'range': 'Graph',
                                        'required': False,
                                        'slot_uri': 'nrl:coreGraphMetadataFor',
                                        'title': 'coreGraphMetadataFor'},
               'equivalentGraph': {'description': 'Links two equivalent named '
                                                  'graphs. A symmetric property',
                                   'domain': 'Graph',
                                   'domain_of': ['Graph'],
                                   'exact_mappings': ['legacy_nrl:equivalentGraph'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                   'in_subset': ['graphs_and_data'],
                                   'multivalued': True,
                                   'name': 'equivalentGraph',
                                   'range': 'Graph',
                                   'required': False,
                                   'slot_uri': 'nrl:equivalentGraph',
                                   'symmetric': True,
                                   'title': 'equivalentGraph'},
               'externalRealizer': {'description': 'Points to the location of the '
                                                   'realizer for the external view '
                                                   'specification',
                                    'domain': 'ExternalViewSpecification',
                                    'domain_of': ['ExternalViewSpecification'],
                                    'exact_mappings': ['legacy_nrl:externalRealizer'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                    'in_subset': ['views_and_rules'],
                                    'multivalued': True,
                                    'name': 'externalRealizer',
                                    'range': 'string',
                                    'required': False,
                                    'slot_uri': 'nrl:externalRealizer',
                                    'title': 'externalRealizer'},
               'graphMetadataFor': {'description': 'Links a metadata graph to the '
                                                   'graph that is being described. '
                                                   'A unique value is compulsory',
                                    'domain': 'GraphMetadata',
                                    'domain_of': ['GraphMetadata'],
                                    'exact_mappings': ['legacy_nrl:graphMetadataFor'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                    'in_subset': ['graphs_and_data'],
                                    'multivalued': True,
                                    'name': 'graphMetadataFor',
                                    'range': 'Graph',
                                    'required': True,
                                    'slot_uri': 'nrl:graphMetadataFor',
                                    'title': 'graphMetadataFor'},
               'hasSemantics': {'description': 'Points to a representation of the '
                                               'declarative semantics for a graph '
                                               'role',
                                'domain': 'Data',
                                'domain_of': ['Data'],
                                'exact_mappings': ['legacy_nrl:hasSemantics'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                'in_subset': ['graphs_and_data'],
                                'multivalued': True,
                                'name': 'hasSemantics',
                                'range': 'Semantics',
                                'required': False,
                                'slot_uri': 'nrl:hasSemantics',
                                'title': 'hasSemantics'},
               'hasSpecification': {'description': 'Points to the representation '
                                                   'of the view specification '
                                                   'required to generate the graph '
                                                   'view in question',
                                    'domain': 'GraphView',
                                    'domain_of': ['GraphView'],
                                    'exact_mappings': ['legacy_nrl:hasSpecification'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                    'in_subset': ['graphs_and_data'],
                                    'multivalued': True,
                                    'name': 'hasSpecification',
                                    'range': 'ViewSpecification',
                                    'required': False,
                                    'slot_uri': 'nrl:hasSpecification',
                                    'title': 'hasSpecification'},
               'imports': {'description': 'Models a subsumption relationship '
                                          'between two graphs, stating that the '
                                          'object graph is imported and included '
                                          'in the subject graph',
                           'domain': 'Data',
                           'domain_of': ['Data'],
                           'exact_mappings': ['legacy_nrl:imports'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                           'in_subset': ['graphs_and_data'],
                           'is_a': 'superGraphOf',
                           'multivalued': True,
                           'name': 'imports',
                           'range': 'Data',
                           'required': False,
                           'slot_uri': 'nrl:imports',
                           'title': 'imports'},
               'inverseProperty': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                                   'value': 'http://www.w3.org/1999/02/22-rdf-syntax-ns#Property'},
                                                   'range_term': {'tag': 'range_term',
                                                                  'value': 'http://www.w3.org/1999/02/22-rdf-syntax-ns#Property'}},
                                   'description': 'Links two properties and '
                                                  'specifies their inverse '
                                                  'behaviour',
                                   'exact_mappings': ['legacy_nrl:inverseProperty'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                   'in_subset': ['property_characteristics'],
                                   'multivalued': True,
                                   'name': 'inverseProperty',
                                   'range': 'Resource',
                                   'required': False,
                                   'slot_uri': 'nrl:inverseProperty',
                                   'title': 'inverseProperty'},
               'maxCardinality': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                                  'value': 'http://www.w3.org/1999/02/22-rdf-syntax-ns#Property'}},
                                  'description': 'Specifies a maximum value '
                                                 'cardinality for a specific '
                                                 'property',
                                  'exact_mappings': ['legacy_nrl:maxCardinality'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                  'in_subset': ['property_characteristics'],
                                  'multivalued': True,
                                  'name': 'maxCardinality',
                                  'range': 'string',
                                  'required': False,
                                  'slot_uri': 'nrl:maxCardinality',
                                  'title': 'maxCardinality'},
               'minCardinality': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                                  'value': 'http://www.w3.org/1999/02/22-rdf-syntax-ns#Property'}},
                                  'description': 'Specifies a minimum value '
                                                 'cardinality for a specific '
                                                 'property',
                                  'exact_mappings': ['legacy_nrl:minCardinality'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                  'in_subset': ['property_characteristics'],
                                  'multivalued': True,
                                  'name': 'minCardinality',
                                  'range': 'string',
                                  'required': False,
                                  'slot_uri': 'nrl:minCardinality',
                                  'title': 'minCardinality'},
               'realizes': {'description': 'Points to a representation of the '
                                           'declarative semantics that the view '
                                           'specification realizes',
                            'domain': 'ViewSpecification',
                            'domain_of': ['ViewSpecification'],
                            'exact_mappings': ['legacy_nrl:realizes'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                            'in_subset': ['views_and_rules'],
                            'multivalued': True,
                            'name': 'realizes',
                            'range': 'Semantics',
                            'required': False,
                            'slot_uri': 'nrl:realizes',
                            'title': 'realizes'},
               'rule': {'description': 'Specifies rules for a view specification '
                                       'that is driven by rules',
                        'domain': 'RuleViewSpecification',
                        'domain_of': ['RuleViewSpecification'],
                        'exact_mappings': ['legacy_nrl:rule'],
                        'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                        'in_subset': ['views_and_rules'],
                        'multivalued': True,
                        'name': 'rule',
                        'range': 'string',
                        'required': False,
                        'slot_uri': 'nrl:rule',
                        'title': 'rule'},
               'ruleLanguage': {'description': 'Specifies the rule language for a '
                                               'view specification that is driven '
                                               'by rules',
                                'domain': 'RuleViewSpecification',
                                'domain_of': ['RuleViewSpecification'],
                                'exact_mappings': ['legacy_nrl:ruleLanguage'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                'in_subset': ['views_and_rules'],
                                'multivalued': True,
                                'name': 'ruleLanguage',
                                'range': 'string',
                                'required': False,
                                'slot_uri': 'nrl:ruleLanguage',
                                'title': 'ruleLanguage'},
               'semanticsDefinedBy': {'description': 'Points to the human readable '
                                                     'specifications for a '
                                                     'representation of some '
                                                     'declarative semantics',
                                      'domain': 'Semantics',
                                      'domain_of': ['Semantics'],
                                      'exact_mappings': ['legacy_nrl:semanticsDefinedBy'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                      'in_subset': ['ontology_and_schema'],
                                      'multivalued': True,
                                      'name': 'semanticsDefinedBy',
                                      'range': 'Resource',
                                      'required': False,
                                      'slot_uri': 'nrl:semanticsDefinedBy',
                                      'title': 'semanticsDefinedBy'},
               'subGraphOf': {'description': 'Specifies a containment relationship '
                                             'between two graphs, meaning that the '
                                             'subject graph is included in the '
                                             'object graph',
                              'domain': 'Graph',
                              'domain_of': ['Graph'],
                              'exact_mappings': ['legacy_nrl:subGraphOf'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                              'in_subset': ['graphs_and_data'],
                              'inverse': 'superGraphOf',
                              'multivalued': True,
                              'name': 'subGraphOf',
                              'range': 'Graph',
                              'required': False,
                              'slot_uri': 'nrl:subGraphOf',
                              'title': 'subGraphOf'},
               'superGraphOf': {'description': 'Specifies a subsumption '
                                               'relationship between two graphs, '
                                               'meaning that the object graph is '
                                               'included in the subject graph',
                                'domain': 'Graph',
                                'domain_of': ['Graph'],
                                'exact_mappings': ['legacy_nrl:superGraphOf'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                'in_subset': ['graphs_and_data'],
                                'inverse': 'subGraphOf',
                                'multivalued': True,
                                'name': 'superGraphOf',
                                'range': 'Graph',
                                'required': False,
                                'slot_uri': 'nrl:superGraphOf',
                                'title': 'superGraphOf'},
               'updatable': {'description': 'A core graph metadata property, this '
                                            'defines whether a graph can be freely '
                                            "updated '1' or otherwise '0'",
                             'domain': 'Graph',
                             'domain_of': ['Graph'],
                             'exact_mappings': ['legacy_nrl:updatable'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                             'in_subset': ['graphs_and_data'],
                             'multivalued': False,
                             'name': 'updatable',
                             'range': 'boolean',
                             'required': False,
                             'slot_uri': 'nrl:updatable',
                             'title': 'updatable'},
               'viewOn': {'description': 'Points to a graph view over the subject '
                                         'named graph',
                          'domain': 'GraphView',
                          'domain_of': ['GraphView'],
                          'exact_mappings': ['legacy_nrl:viewOn'],
                          'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                          'in_subset': ['views_and_rules'],
                          'multivalued': True,
                          'name': 'viewOn',
                          'range': 'Graph',
                          'required': False,
                          'slot_uri': 'nrl:viewOn',
                          'title': 'viewOn'}},
     'source': 'https://sources.debian.org/data/main/s/shared-desktop-ontologies/0.11.0-1/nrl/nrl.trig.in',
     'source_file': 'src/semanticdesktop/schema/nrl.yaml',
     'subsets': {'graphs_and_data': {'description': 'Classes for named graphs, '
                                                    'their roles and their '
                                                    'metadata, and the slots that '
                                                    'relate graphs.',
                                     'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                     'name': 'graphs_and_data',
                                     'title': 'Graphs and data'},
                 'ontology_and_schema': {'description': 'Classes for named graphs '
                                                        'that hold an ontology, a '
                                                        'schema or a knowledge '
                                                        'base, and their '
                                                        'semantics.',
                                         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                         'name': 'ontology_and_schema',
                                         'title': 'Ontology and schema'},
                 'property_characteristics': {'description': 'Classes that mark an '
                                                             'RDF property '
                                                             'characteristic, and '
                                                             'the slots that state '
                                                             'a cardinality or an '
                                                             'inverse.',
                                              'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                              'name': 'property_characteristics',
                                              'title': 'Property characteristics'},
                 'views_and_rules': {'description': 'Classes and slots that '
                                                    'specify a graph view, by '
                                                    'rules or by an external '
                                                    'realizer.',
                                     'from_schema': 'https://w3id.org/semanticdesktop/nrl',
                                     'name': 'views_and_rules',
                                     'title': 'Views and rules'}},
     'title': 'NRL vocabulary',
     'version': '0.2.1'} )

class GraphEnum(str, Enum):
    """
    Individuals of the class Graph.
    """
    DefaultGraph = "DefaultGraph"
    """
    Represents the default graph, the graph which contains any triple that does not belong to any other named graph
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


class AsymmetricProperty(Resource):
    """
    A marker class to identify asymmetric properties. It names an RDF property characteristic and does not constrain slots in this model.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nrl:AsymmetricProperty',
         'description': 'A marker class to identify asymmetric properties. It names an '
                        'RDF property characteristic and does not constrain slots in '
                        'this model.',
         'exact_mappings': ['legacy_nrl:AsymmetricProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['property_characteristics'],
         'is_a': 'Resource',
         'name': 'AsymmetricProperty',
         'title': 'AsymmetricProperty'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'AsymmetricProperty',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class DefiningProperty(Resource):
    """
    A defining property's value is part of what defines a resource, changing it means
                              means chaning the identity of the resource. The set of values of all defining
                              properties of a resource make up its identify.
                              Whenever comparing resources or sharing them the value of this property should
                              be taken into account. By default all properties with a literal range are to be
                              treated as defining properties unless they are marked as nrl:NonDefiningProperty.

    It names an RDF property characteristic and does not constrain slots in this model.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['http://www.w3.org/1999/02/22-rdf-syntax-ns#Property'],
         'class_uri': 'nrl:DefiningProperty',
         'description': "A defining property's value is part of what defines a "
                        'resource, changing it means\n'
                        '                          means chaning the identity of the '
                        'resource. The set of values of all defining\n'
                        '                          properties of a resource make up '
                        'its identify.\n'
                        '                          Whenever comparing resources or '
                        'sharing them the value of this property should\n'
                        '                          be taken into account. By default '
                        'all properties with a literal range are to be\n'
                        '                          treated as defining properties '
                        'unless they are marked as nrl:NonDefiningProperty.\n'
                        '\n'
                        'It names an RDF property characteristic and does not '
                        'constrain slots in this model.',
         'exact_mappings': ['legacy_nrl:DefiningProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['property_characteristics'],
         'is_a': 'Resource',
         'name': 'DefiningProperty',
         'title': 'defining property'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'DefiningProperty',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class FunctionalProperty(Resource):
    """
    A marker class to identify functional properties. It names an RDF property characteristic and does not constrain slots in this model.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nrl:FunctionalProperty',
         'description': 'A marker class to identify functional properties. It names an '
                        'RDF property characteristic and does not constrain slots in '
                        'this model.',
         'exact_mappings': ['legacy_nrl:FunctionalProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['property_characteristics'],
         'is_a': 'Resource',
         'name': 'FunctionalProperty',
         'title': 'FunctionalProperty'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'FunctionalProperty',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Graph(Resource):
    """
    Represents a named graph
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nrl:Graph',
         'description': 'Represents a named graph',
         'exact_mappings': ['legacy_nrl:Graph'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'is_a': 'Resource',
         'name': 'Graph',
         'slots': ['equivalentGraph', 'subGraphOf', 'superGraphOf', 'updatable'],
         'title': 'Graph'})

    equivalentGraph: Optional[list[str]] = Field(default=None, title="equivalentGraph", description="""Links two equivalent named graphs. A symmetric property""", json_schema_extra = { "linkml_meta": {'description': 'Links two equivalent named graphs. A symmetric property',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:equivalentGraph'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': True,
         'name': 'equivalentGraph',
         'owner': 'Graph',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:equivalentGraph',
         'symmetric': True,
         'title': 'equivalentGraph'} })
    subGraphOf: Optional[list[str]] = Field(default=None, title="subGraphOf", description="""Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph""", json_schema_extra = { "linkml_meta": {'description': 'Specifies a containment relationship between two graphs, '
                        'meaning that the subject graph is included in the object '
                        'graph',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:subGraphOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'inverse': 'superGraphOf',
         'multivalued': True,
         'name': 'subGraphOf',
         'owner': 'Graph',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:subGraphOf',
         'title': 'subGraphOf'} })
    superGraphOf: Optional[list[str]] = Field(default=None, title="superGraphOf", description="""Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph""", json_schema_extra = { "linkml_meta": {'description': 'Specifies a subsumption relationship between two graphs, '
                        'meaning that the object graph is included in the subject '
                        'graph',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:superGraphOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'inverse': 'subGraphOf',
         'multivalued': True,
         'name': 'superGraphOf',
         'owner': 'Graph',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:superGraphOf',
         'title': 'superGraphOf'} })
    updatable: Optional[bool] = Field(default=None, title="updatable", description="""A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0'""", json_schema_extra = { "linkml_meta": {'description': 'A core graph metadata property, this defines whether a graph '
                        "can be freely updated '1' or otherwise '0'",
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:updatable'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': False,
         'name': 'updatable',
         'owner': 'Graph',
         'range': 'boolean',
         'required': False,
         'slot_uri': 'nrl:updatable',
         'title': 'updatable'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Graph',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Data(Graph):
    """
    An abstract class representing all named graph roles
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nrl:Data',
         'description': 'An abstract class representing all named graph roles',
         'exact_mappings': ['legacy_nrl:Data'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'is_a': 'Graph',
         'name': 'Data',
         'slots': ['hasSemantics', 'imports'],
         'title': 'Data'})

    hasSemantics: Optional[list[str]] = Field(default=None, title="hasSemantics", description="""Points to a representation of the declarative semantics for a graph role""", json_schema_extra = { "linkml_meta": {'description': 'Points to a representation of the declarative semantics for a '
                        'graph role',
         'domain': 'Data',
         'domain_of': ['Data'],
         'exact_mappings': ['legacy_nrl:hasSemantics'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': True,
         'name': 'hasSemantics',
         'owner': 'Data',
         'range': 'Semantics',
         'required': False,
         'slot_uri': 'nrl:hasSemantics',
         'title': 'hasSemantics'} })
    imports: Optional[list[str]] = Field(default=None, title="imports", description="""Models a subsumption relationship between two graphs, stating that the object graph is imported and included in the subject graph""", json_schema_extra = { "linkml_meta": {'description': 'Models a subsumption relationship between two graphs, stating '
                        'that the object graph is imported and included in the subject '
                        'graph',
         'domain': 'Data',
         'domain_of': ['Data'],
         'exact_mappings': ['legacy_nrl:imports'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'is_a': 'superGraphOf',
         'multivalued': True,
         'name': 'imports',
         'owner': 'Data',
         'range': 'Data',
         'required': False,
         'slot_uri': 'nrl:imports',
         'title': 'imports'} })
    equivalentGraph: Optional[list[str]] = Field(default=None, title="equivalentGraph", description="""Links two equivalent named graphs. A symmetric property""", json_schema_extra = { "linkml_meta": {'description': 'Links two equivalent named graphs. A symmetric property',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:equivalentGraph'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': True,
         'name': 'equivalentGraph',
         'owner': 'Data',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:equivalentGraph',
         'symmetric': True,
         'title': 'equivalentGraph'} })
    subGraphOf: Optional[list[str]] = Field(default=None, title="subGraphOf", description="""Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph""", json_schema_extra = { "linkml_meta": {'description': 'Specifies a containment relationship between two graphs, '
                        'meaning that the subject graph is included in the object '
                        'graph',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:subGraphOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'inverse': 'superGraphOf',
         'multivalued': True,
         'name': 'subGraphOf',
         'owner': 'Data',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:subGraphOf',
         'title': 'subGraphOf'} })
    superGraphOf: Optional[list[str]] = Field(default=None, title="superGraphOf", description="""Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph""", json_schema_extra = { "linkml_meta": {'description': 'Specifies a subsumption relationship between two graphs, '
                        'meaning that the object graph is included in the subject '
                        'graph',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:superGraphOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'inverse': 'subGraphOf',
         'multivalued': True,
         'name': 'superGraphOf',
         'owner': 'Data',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:superGraphOf',
         'title': 'superGraphOf'} })
    updatable: Optional[bool] = Field(default=None, title="updatable", description="""A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0'""", json_schema_extra = { "linkml_meta": {'description': 'A core graph metadata property, this defines whether a graph '
                        "can be freely updated '1' or otherwise '0'",
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:updatable'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': False,
         'name': 'updatable',
         'owner': 'Data',
         'range': 'boolean',
         'required': False,
         'slot_uri': 'nrl:updatable',
         'title': 'updatable'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Data',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Configuration(Data):
    """
    Represents a named graph containing configuration data
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nrl:Configuration',
         'description': 'Represents a named graph containing configuration data',
         'exact_mappings': ['legacy_nrl:Configuration'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['ontology_and_schema'],
         'is_a': 'Data',
         'name': 'Configuration',
         'title': 'Configuration'})

    hasSemantics: Optional[list[str]] = Field(default=None, title="hasSemantics", description="""Points to a representation of the declarative semantics for a graph role""", json_schema_extra = { "linkml_meta": {'description': 'Points to a representation of the declarative semantics for a '
                        'graph role',
         'domain': 'Data',
         'domain_of': ['Data'],
         'exact_mappings': ['legacy_nrl:hasSemantics'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': True,
         'name': 'hasSemantics',
         'owner': 'Configuration',
         'range': 'Semantics',
         'required': False,
         'slot_uri': 'nrl:hasSemantics',
         'title': 'hasSemantics'} })
    imports: Optional[list[str]] = Field(default=None, title="imports", description="""Models a subsumption relationship between two graphs, stating that the object graph is imported and included in the subject graph""", json_schema_extra = { "linkml_meta": {'description': 'Models a subsumption relationship between two graphs, stating '
                        'that the object graph is imported and included in the subject '
                        'graph',
         'domain': 'Data',
         'domain_of': ['Data'],
         'exact_mappings': ['legacy_nrl:imports'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'is_a': 'superGraphOf',
         'multivalued': True,
         'name': 'imports',
         'owner': 'Configuration',
         'range': 'Data',
         'required': False,
         'slot_uri': 'nrl:imports',
         'title': 'imports'} })
    equivalentGraph: Optional[list[str]] = Field(default=None, title="equivalentGraph", description="""Links two equivalent named graphs. A symmetric property""", json_schema_extra = { "linkml_meta": {'description': 'Links two equivalent named graphs. A symmetric property',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:equivalentGraph'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': True,
         'name': 'equivalentGraph',
         'owner': 'Configuration',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:equivalentGraph',
         'symmetric': True,
         'title': 'equivalentGraph'} })
    subGraphOf: Optional[list[str]] = Field(default=None, title="subGraphOf", description="""Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph""", json_schema_extra = { "linkml_meta": {'description': 'Specifies a containment relationship between two graphs, '
                        'meaning that the subject graph is included in the object '
                        'graph',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:subGraphOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'inverse': 'superGraphOf',
         'multivalued': True,
         'name': 'subGraphOf',
         'owner': 'Configuration',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:subGraphOf',
         'title': 'subGraphOf'} })
    superGraphOf: Optional[list[str]] = Field(default=None, title="superGraphOf", description="""Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph""", json_schema_extra = { "linkml_meta": {'description': 'Specifies a subsumption relationship between two graphs, '
                        'meaning that the object graph is included in the subject '
                        'graph',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:superGraphOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'inverse': 'subGraphOf',
         'multivalued': True,
         'name': 'superGraphOf',
         'owner': 'Configuration',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:superGraphOf',
         'title': 'superGraphOf'} })
    updatable: Optional[bool] = Field(default=None, title="updatable", description="""A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0'""", json_schema_extra = { "linkml_meta": {'description': 'A core graph metadata property, this defines whether a graph '
                        "can be freely updated '1' or otherwise '0'",
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:updatable'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': False,
         'name': 'updatable',
         'owner': 'Configuration',
         'range': 'boolean',
         'required': False,
         'slot_uri': 'nrl:updatable',
         'title': 'updatable'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Configuration',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class DocumentGraph(Graph):
    """
    A marker class to identify named graphs that exist within a physical document
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nrl:DocumentGraph',
         'description': 'A marker class to identify named graphs that exist within a '
                        'physical document',
         'exact_mappings': ['legacy_nrl:DocumentGraph'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'is_a': 'Graph',
         'name': 'DocumentGraph',
         'title': 'DocumentGraph'})

    equivalentGraph: Optional[list[str]] = Field(default=None, title="equivalentGraph", description="""Links two equivalent named graphs. A symmetric property""", json_schema_extra = { "linkml_meta": {'description': 'Links two equivalent named graphs. A symmetric property',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:equivalentGraph'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': True,
         'name': 'equivalentGraph',
         'owner': 'DocumentGraph',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:equivalentGraph',
         'symmetric': True,
         'title': 'equivalentGraph'} })
    subGraphOf: Optional[list[str]] = Field(default=None, title="subGraphOf", description="""Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph""", json_schema_extra = { "linkml_meta": {'description': 'Specifies a containment relationship between two graphs, '
                        'meaning that the subject graph is included in the object '
                        'graph',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:subGraphOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'inverse': 'superGraphOf',
         'multivalued': True,
         'name': 'subGraphOf',
         'owner': 'DocumentGraph',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:subGraphOf',
         'title': 'subGraphOf'} })
    superGraphOf: Optional[list[str]] = Field(default=None, title="superGraphOf", description="""Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph""", json_schema_extra = { "linkml_meta": {'description': 'Specifies a subsumption relationship between two graphs, '
                        'meaning that the object graph is included in the subject '
                        'graph',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:superGraphOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'inverse': 'subGraphOf',
         'multivalued': True,
         'name': 'superGraphOf',
         'owner': 'DocumentGraph',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:superGraphOf',
         'title': 'superGraphOf'} })
    updatable: Optional[bool] = Field(default=None, title="updatable", description="""A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0'""", json_schema_extra = { "linkml_meta": {'description': 'A core graph metadata property, this defines whether a graph '
                        "can be freely updated '1' or otherwise '0'",
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:updatable'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': False,
         'name': 'updatable',
         'owner': 'DocumentGraph',
         'range': 'boolean',
         'required': False,
         'slot_uri': 'nrl:updatable',
         'title': 'updatable'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'DocumentGraph',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class GraphMetadata(Data):
    """
    Represents a special named graph that contains metadata for another graph
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nrl:GraphMetadata',
         'description': 'Represents a special named graph that contains metadata for '
                        'another graph',
         'exact_mappings': ['legacy_nrl:GraphMetadata'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'is_a': 'Data',
         'name': 'GraphMetadata',
         'slots': ['coreGraphMetadataFor', 'graphMetadataFor'],
         'title': 'GraphMetadata'})

    coreGraphMetadataFor: list[str] = Field(default=..., title="coreGraphMetadataFor", description="""Links a metadata graph to the graph for which it specifies the core graph properties including the semantics and the graph namespace. A graph can have only one unique core metadata graph""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
         'description': 'Links a metadata graph to the graph for which it specifies '
                        'the core graph properties including the semantics and the '
                        'graph namespace. A graph can have only one unique core '
                        'metadata graph',
         'domain': 'GraphMetadata',
         'domain_of': ['GraphMetadata'],
         'exact_mappings': ['legacy_nrl:coreGraphMetadataFor'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'is_a': 'graphMetadataFor',
         'multivalued': True,
         'name': 'coreGraphMetadataFor',
         'owner': 'GraphMetadata',
         'range': 'Graph',
         'required': True,
         'slot_uri': 'nrl:coreGraphMetadataFor',
         'title': 'coreGraphMetadataFor'} })
    graphMetadataFor: list[str] = Field(default=..., title="graphMetadataFor", description="""Links a metadata graph to the graph that is being described. A unique value is compulsory""", json_schema_extra = { "linkml_meta": {'description': 'Links a metadata graph to the graph that is being described. '
                        'A unique value is compulsory',
         'domain': 'GraphMetadata',
         'domain_of': ['GraphMetadata'],
         'exact_mappings': ['legacy_nrl:graphMetadataFor'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': True,
         'name': 'graphMetadataFor',
         'owner': 'GraphMetadata',
         'range': 'Graph',
         'required': True,
         'slot_uri': 'nrl:graphMetadataFor',
         'title': 'graphMetadataFor'} })
    hasSemantics: Optional[list[str]] = Field(default=None, title="hasSemantics", description="""Points to a representation of the declarative semantics for a graph role""", json_schema_extra = { "linkml_meta": {'description': 'Points to a representation of the declarative semantics for a '
                        'graph role',
         'domain': 'Data',
         'domain_of': ['Data'],
         'exact_mappings': ['legacy_nrl:hasSemantics'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': True,
         'name': 'hasSemantics',
         'owner': 'GraphMetadata',
         'range': 'Semantics',
         'required': False,
         'slot_uri': 'nrl:hasSemantics',
         'title': 'hasSemantics'} })
    imports: Optional[list[str]] = Field(default=None, title="imports", description="""Models a subsumption relationship between two graphs, stating that the object graph is imported and included in the subject graph""", json_schema_extra = { "linkml_meta": {'description': 'Models a subsumption relationship between two graphs, stating '
                        'that the object graph is imported and included in the subject '
                        'graph',
         'domain': 'Data',
         'domain_of': ['Data'],
         'exact_mappings': ['legacy_nrl:imports'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'is_a': 'superGraphOf',
         'multivalued': True,
         'name': 'imports',
         'owner': 'GraphMetadata',
         'range': 'Data',
         'required': False,
         'slot_uri': 'nrl:imports',
         'title': 'imports'} })
    equivalentGraph: Optional[list[str]] = Field(default=None, title="equivalentGraph", description="""Links two equivalent named graphs. A symmetric property""", json_schema_extra = { "linkml_meta": {'description': 'Links two equivalent named graphs. A symmetric property',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:equivalentGraph'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': True,
         'name': 'equivalentGraph',
         'owner': 'GraphMetadata',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:equivalentGraph',
         'symmetric': True,
         'title': 'equivalentGraph'} })
    subGraphOf: Optional[list[str]] = Field(default=None, title="subGraphOf", description="""Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph""", json_schema_extra = { "linkml_meta": {'description': 'Specifies a containment relationship between two graphs, '
                        'meaning that the subject graph is included in the object '
                        'graph',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:subGraphOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'inverse': 'superGraphOf',
         'multivalued': True,
         'name': 'subGraphOf',
         'owner': 'GraphMetadata',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:subGraphOf',
         'title': 'subGraphOf'} })
    superGraphOf: Optional[list[str]] = Field(default=None, title="superGraphOf", description="""Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph""", json_schema_extra = { "linkml_meta": {'description': 'Specifies a subsumption relationship between two graphs, '
                        'meaning that the object graph is included in the subject '
                        'graph',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:superGraphOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'inverse': 'subGraphOf',
         'multivalued': True,
         'name': 'superGraphOf',
         'owner': 'GraphMetadata',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:superGraphOf',
         'title': 'superGraphOf'} })
    updatable: Optional[bool] = Field(default=None, title="updatable", description="""A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0'""", json_schema_extra = { "linkml_meta": {'description': 'A core graph metadata property, this defines whether a graph '
                        "can be freely updated '1' or otherwise '0'",
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:updatable'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': False,
         'name': 'updatable',
         'owner': 'GraphMetadata',
         'range': 'boolean',
         'required': False,
         'slot_uri': 'nrl:updatable',
         'title': 'updatable'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'GraphMetadata',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class GraphView(Graph):
    """
    Identifies a graph which is itself a view of another named graph
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nrl:GraphView',
         'description': 'Identifies a graph which is itself a view of another named '
                        'graph',
         'exact_mappings': ['legacy_nrl:GraphView'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'is_a': 'Graph',
         'name': 'GraphView',
         'slots': ['hasSpecification', 'viewOn'],
         'title': 'GraphView'})

    hasSpecification: Optional[list[str]] = Field(default=None, title="hasSpecification", description="""Points to the representation of the view specification required to generate the graph view in question""", json_schema_extra = { "linkml_meta": {'description': 'Points to the representation of the view specification '
                        'required to generate the graph view in question',
         'domain': 'GraphView',
         'domain_of': ['GraphView'],
         'exact_mappings': ['legacy_nrl:hasSpecification'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': True,
         'name': 'hasSpecification',
         'owner': 'GraphView',
         'range': 'ViewSpecification',
         'required': False,
         'slot_uri': 'nrl:hasSpecification',
         'title': 'hasSpecification'} })
    viewOn: Optional[list[str]] = Field(default=None, title="viewOn", description="""Points to a graph view over the subject named graph""", json_schema_extra = { "linkml_meta": {'description': 'Points to a graph view over the subject named graph',
         'domain': 'GraphView',
         'domain_of': ['GraphView'],
         'exact_mappings': ['legacy_nrl:viewOn'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['views_and_rules'],
         'multivalued': True,
         'name': 'viewOn',
         'owner': 'GraphView',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:viewOn',
         'title': 'viewOn'} })
    equivalentGraph: Optional[list[str]] = Field(default=None, title="equivalentGraph", description="""Links two equivalent named graphs. A symmetric property""", json_schema_extra = { "linkml_meta": {'description': 'Links two equivalent named graphs. A symmetric property',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:equivalentGraph'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': True,
         'name': 'equivalentGraph',
         'owner': 'GraphView',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:equivalentGraph',
         'symmetric': True,
         'title': 'equivalentGraph'} })
    subGraphOf: Optional[list[str]] = Field(default=None, title="subGraphOf", description="""Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph""", json_schema_extra = { "linkml_meta": {'description': 'Specifies a containment relationship between two graphs, '
                        'meaning that the subject graph is included in the object '
                        'graph',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:subGraphOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'inverse': 'superGraphOf',
         'multivalued': True,
         'name': 'subGraphOf',
         'owner': 'GraphView',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:subGraphOf',
         'title': 'subGraphOf'} })
    superGraphOf: Optional[list[str]] = Field(default=None, title="superGraphOf", description="""Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph""", json_schema_extra = { "linkml_meta": {'description': 'Specifies a subsumption relationship between two graphs, '
                        'meaning that the object graph is included in the subject '
                        'graph',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:superGraphOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'inverse': 'subGraphOf',
         'multivalued': True,
         'name': 'superGraphOf',
         'owner': 'GraphView',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:superGraphOf',
         'title': 'superGraphOf'} })
    updatable: Optional[bool] = Field(default=None, title="updatable", description="""A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0'""", json_schema_extra = { "linkml_meta": {'description': 'A core graph metadata property, this defines whether a graph '
                        "can be freely updated '1' or otherwise '0'",
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:updatable'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': False,
         'name': 'updatable',
         'owner': 'GraphView',
         'range': 'boolean',
         'required': False,
         'slot_uri': 'nrl:updatable',
         'title': 'updatable'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'GraphView',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class InstanceBase(Data):
    """
    Represents a named graph containing instance data
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nrl:InstanceBase',
         'description': 'Represents a named graph containing instance data',
         'exact_mappings': ['legacy_nrl:InstanceBase'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'is_a': 'Data',
         'name': 'InstanceBase',
         'title': 'InstanceBase'})

    hasSemantics: Optional[list[str]] = Field(default=None, title="hasSemantics", description="""Points to a representation of the declarative semantics for a graph role""", json_schema_extra = { "linkml_meta": {'description': 'Points to a representation of the declarative semantics for a '
                        'graph role',
         'domain': 'Data',
         'domain_of': ['Data'],
         'exact_mappings': ['legacy_nrl:hasSemantics'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': True,
         'name': 'hasSemantics',
         'owner': 'InstanceBase',
         'range': 'Semantics',
         'required': False,
         'slot_uri': 'nrl:hasSemantics',
         'title': 'hasSemantics'} })
    imports: Optional[list[str]] = Field(default=None, title="imports", description="""Models a subsumption relationship between two graphs, stating that the object graph is imported and included in the subject graph""", json_schema_extra = { "linkml_meta": {'description': 'Models a subsumption relationship between two graphs, stating '
                        'that the object graph is imported and included in the subject '
                        'graph',
         'domain': 'Data',
         'domain_of': ['Data'],
         'exact_mappings': ['legacy_nrl:imports'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'is_a': 'superGraphOf',
         'multivalued': True,
         'name': 'imports',
         'owner': 'InstanceBase',
         'range': 'Data',
         'required': False,
         'slot_uri': 'nrl:imports',
         'title': 'imports'} })
    equivalentGraph: Optional[list[str]] = Field(default=None, title="equivalentGraph", description="""Links two equivalent named graphs. A symmetric property""", json_schema_extra = { "linkml_meta": {'description': 'Links two equivalent named graphs. A symmetric property',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:equivalentGraph'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': True,
         'name': 'equivalentGraph',
         'owner': 'InstanceBase',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:equivalentGraph',
         'symmetric': True,
         'title': 'equivalentGraph'} })
    subGraphOf: Optional[list[str]] = Field(default=None, title="subGraphOf", description="""Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph""", json_schema_extra = { "linkml_meta": {'description': 'Specifies a containment relationship between two graphs, '
                        'meaning that the subject graph is included in the object '
                        'graph',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:subGraphOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'inverse': 'superGraphOf',
         'multivalued': True,
         'name': 'subGraphOf',
         'owner': 'InstanceBase',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:subGraphOf',
         'title': 'subGraphOf'} })
    superGraphOf: Optional[list[str]] = Field(default=None, title="superGraphOf", description="""Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph""", json_schema_extra = { "linkml_meta": {'description': 'Specifies a subsumption relationship between two graphs, '
                        'meaning that the object graph is included in the subject '
                        'graph',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:superGraphOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'inverse': 'subGraphOf',
         'multivalued': True,
         'name': 'superGraphOf',
         'owner': 'InstanceBase',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:superGraphOf',
         'title': 'superGraphOf'} })
    updatable: Optional[bool] = Field(default=None, title="updatable", description="""A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0'""", json_schema_extra = { "linkml_meta": {'description': 'A core graph metadata property, this defines whether a graph '
                        "can be freely updated '1' or otherwise '0'",
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:updatable'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': False,
         'name': 'updatable',
         'owner': 'InstanceBase',
         'range': 'boolean',
         'required': False,
         'slot_uri': 'nrl:updatable',
         'title': 'updatable'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'InstanceBase',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class DiscardableInstanceBase(InstanceBase):
    """
    A named graph containing instance data that can be recreated by analyzing the original resources. Intended to be used by metadata extractors.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nrl:DiscardableInstanceBase',
         'description': 'A named graph containing instance data that can be recreated '
                        'by analyzing the original resources. Intended to be used by '
                        'metadata extractors.',
         'exact_mappings': ['legacy_nrl:DiscardableInstanceBase'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'is_a': 'InstanceBase',
         'name': 'DiscardableInstanceBase',
         'title': 'DiscardableInstanceBase'})

    hasSemantics: Optional[list[str]] = Field(default=None, title="hasSemantics", description="""Points to a representation of the declarative semantics for a graph role""", json_schema_extra = { "linkml_meta": {'description': 'Points to a representation of the declarative semantics for a '
                        'graph role',
         'domain': 'Data',
         'domain_of': ['Data'],
         'exact_mappings': ['legacy_nrl:hasSemantics'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': True,
         'name': 'hasSemantics',
         'owner': 'DiscardableInstanceBase',
         'range': 'Semantics',
         'required': False,
         'slot_uri': 'nrl:hasSemantics',
         'title': 'hasSemantics'} })
    imports: Optional[list[str]] = Field(default=None, title="imports", description="""Models a subsumption relationship between two graphs, stating that the object graph is imported and included in the subject graph""", json_schema_extra = { "linkml_meta": {'description': 'Models a subsumption relationship between two graphs, stating '
                        'that the object graph is imported and included in the subject '
                        'graph',
         'domain': 'Data',
         'domain_of': ['Data'],
         'exact_mappings': ['legacy_nrl:imports'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'is_a': 'superGraphOf',
         'multivalued': True,
         'name': 'imports',
         'owner': 'DiscardableInstanceBase',
         'range': 'Data',
         'required': False,
         'slot_uri': 'nrl:imports',
         'title': 'imports'} })
    equivalentGraph: Optional[list[str]] = Field(default=None, title="equivalentGraph", description="""Links two equivalent named graphs. A symmetric property""", json_schema_extra = { "linkml_meta": {'description': 'Links two equivalent named graphs. A symmetric property',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:equivalentGraph'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': True,
         'name': 'equivalentGraph',
         'owner': 'DiscardableInstanceBase',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:equivalentGraph',
         'symmetric': True,
         'title': 'equivalentGraph'} })
    subGraphOf: Optional[list[str]] = Field(default=None, title="subGraphOf", description="""Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph""", json_schema_extra = { "linkml_meta": {'description': 'Specifies a containment relationship between two graphs, '
                        'meaning that the subject graph is included in the object '
                        'graph',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:subGraphOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'inverse': 'superGraphOf',
         'multivalued': True,
         'name': 'subGraphOf',
         'owner': 'DiscardableInstanceBase',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:subGraphOf',
         'title': 'subGraphOf'} })
    superGraphOf: Optional[list[str]] = Field(default=None, title="superGraphOf", description="""Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph""", json_schema_extra = { "linkml_meta": {'description': 'Specifies a subsumption relationship between two graphs, '
                        'meaning that the object graph is included in the subject '
                        'graph',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:superGraphOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'inverse': 'subGraphOf',
         'multivalued': True,
         'name': 'superGraphOf',
         'owner': 'DiscardableInstanceBase',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:superGraphOf',
         'title': 'superGraphOf'} })
    updatable: Optional[bool] = Field(default=None, title="updatable", description="""A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0'""", json_schema_extra = { "linkml_meta": {'description': 'A core graph metadata property, this defines whether a graph '
                        "can be freely updated '1' or otherwise '0'",
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:updatable'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': False,
         'name': 'updatable',
         'owner': 'DiscardableInstanceBase',
         'range': 'boolean',
         'required': False,
         'slot_uri': 'nrl:updatable',
         'title': 'updatable'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'DiscardableInstanceBase',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class InverseFunctionalProperty(Resource):
    """
    A marker class to identify inverse functional properties. It names an RDF property characteristic and does not constrain slots in this model.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nrl:InverseFunctionalProperty',
         'description': 'A marker class to identify inverse functional properties. It '
                        'names an RDF property characteristic and does not constrain '
                        'slots in this model.',
         'exact_mappings': ['legacy_nrl:InverseFunctionalProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['property_characteristics'],
         'is_a': 'Resource',
         'name': 'InverseFunctionalProperty',
         'title': 'InverseFunctionalProperty'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'InverseFunctionalProperty',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class NonDefiningProperty(Resource):
    """
    A non-defining property's value is not part of what defines a resource, it rather
                              is part of the resource's state or expresses an opinion about the resource. Whenever
                              comparing resources or sharing them the value of this property should not be taken into
                              account. By default all properties with a resource range are to be treated as
                              non-defining properties unless they are marked as nrl:DefiningProperty.

    It names an RDF property characteristic and does not constrain slots in this model.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['http://www.w3.org/1999/02/22-rdf-syntax-ns#Property'],
         'class_uri': 'nrl:NonDefiningProperty',
         'description': "A non-defining property's value is not part of what defines a "
                        'resource, it rather\n'
                        "                          is part of the resource's state or "
                        'expresses an opinion about the resource. Whenever\n'
                        '                          comparing resources or sharing them '
                        'the value of this property should not be taken into\n'
                        '                          account. By default all properties '
                        'with a resource range are to be treated as\n'
                        '                          non-defining properties unless they '
                        'are marked as nrl:DefiningProperty.\n'
                        '\n'
                        'It names an RDF property characteristic and does not '
                        'constrain slots in this model.',
         'exact_mappings': ['legacy_nrl:NonDefiningProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['property_characteristics'],
         'is_a': 'Resource',
         'name': 'NonDefiningProperty',
         'title': 'non-defining property'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'NonDefiningProperty',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class ReflexiveProperty(Resource):
    """
    A marker class to identify reflexive properties. It names an RDF property characteristic and does not constrain slots in this model.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nrl:ReflexiveProperty',
         'description': 'A marker class to identify reflexive properties. It names an '
                        'RDF property characteristic and does not constrain slots in '
                        'this model.',
         'exact_mappings': ['legacy_nrl:ReflexiveProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['property_characteristics'],
         'is_a': 'Resource',
         'name': 'ReflexiveProperty',
         'title': 'ReflexiveProperty'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'ReflexiveProperty',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Schema(Data):
    """
    Represents a named graph containing schematic data
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nrl:Schema',
         'description': 'Represents a named graph containing schematic data',
         'exact_mappings': ['legacy_nrl:Schema'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['ontology_and_schema'],
         'is_a': 'Data',
         'name': 'Schema',
         'title': 'Schema'})

    hasSemantics: Optional[list[str]] = Field(default=None, title="hasSemantics", description="""Points to a representation of the declarative semantics for a graph role""", json_schema_extra = { "linkml_meta": {'description': 'Points to a representation of the declarative semantics for a '
                        'graph role',
         'domain': 'Data',
         'domain_of': ['Data'],
         'exact_mappings': ['legacy_nrl:hasSemantics'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': True,
         'name': 'hasSemantics',
         'owner': 'Schema',
         'range': 'Semantics',
         'required': False,
         'slot_uri': 'nrl:hasSemantics',
         'title': 'hasSemantics'} })
    imports: Optional[list[str]] = Field(default=None, title="imports", description="""Models a subsumption relationship between two graphs, stating that the object graph is imported and included in the subject graph""", json_schema_extra = { "linkml_meta": {'description': 'Models a subsumption relationship between two graphs, stating '
                        'that the object graph is imported and included in the subject '
                        'graph',
         'domain': 'Data',
         'domain_of': ['Data'],
         'exact_mappings': ['legacy_nrl:imports'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'is_a': 'superGraphOf',
         'multivalued': True,
         'name': 'imports',
         'owner': 'Schema',
         'range': 'Data',
         'required': False,
         'slot_uri': 'nrl:imports',
         'title': 'imports'} })
    equivalentGraph: Optional[list[str]] = Field(default=None, title="equivalentGraph", description="""Links two equivalent named graphs. A symmetric property""", json_schema_extra = { "linkml_meta": {'description': 'Links two equivalent named graphs. A symmetric property',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:equivalentGraph'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': True,
         'name': 'equivalentGraph',
         'owner': 'Schema',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:equivalentGraph',
         'symmetric': True,
         'title': 'equivalentGraph'} })
    subGraphOf: Optional[list[str]] = Field(default=None, title="subGraphOf", description="""Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph""", json_schema_extra = { "linkml_meta": {'description': 'Specifies a containment relationship between two graphs, '
                        'meaning that the subject graph is included in the object '
                        'graph',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:subGraphOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'inverse': 'superGraphOf',
         'multivalued': True,
         'name': 'subGraphOf',
         'owner': 'Schema',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:subGraphOf',
         'title': 'subGraphOf'} })
    superGraphOf: Optional[list[str]] = Field(default=None, title="superGraphOf", description="""Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph""", json_schema_extra = { "linkml_meta": {'description': 'Specifies a subsumption relationship between two graphs, '
                        'meaning that the object graph is included in the subject '
                        'graph',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:superGraphOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'inverse': 'subGraphOf',
         'multivalued': True,
         'name': 'superGraphOf',
         'owner': 'Schema',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:superGraphOf',
         'title': 'superGraphOf'} })
    updatable: Optional[bool] = Field(default=None, title="updatable", description="""A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0'""", json_schema_extra = { "linkml_meta": {'description': 'A core graph metadata property, this defines whether a graph '
                        "can be freely updated '1' or otherwise '0'",
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:updatable'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': False,
         'name': 'updatable',
         'owner': 'Schema',
         'range': 'boolean',
         'required': False,
         'slot_uri': 'nrl:updatable',
         'title': 'updatable'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Schema',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Ontology(Schema):
    """
    Represents a named graph having the role of an Ontology
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nrl:Ontology',
         'description': 'Represents a named graph having the role of an Ontology',
         'exact_mappings': ['legacy_nrl:Ontology'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['ontology_and_schema'],
         'is_a': 'Schema',
         'name': 'Ontology',
         'title': 'Ontology'})

    hasSemantics: Optional[list[str]] = Field(default=None, title="hasSemantics", description="""Points to a representation of the declarative semantics for a graph role""", json_schema_extra = { "linkml_meta": {'description': 'Points to a representation of the declarative semantics for a '
                        'graph role',
         'domain': 'Data',
         'domain_of': ['Data'],
         'exact_mappings': ['legacy_nrl:hasSemantics'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': True,
         'name': 'hasSemantics',
         'owner': 'Ontology',
         'range': 'Semantics',
         'required': False,
         'slot_uri': 'nrl:hasSemantics',
         'title': 'hasSemantics'} })
    imports: Optional[list[str]] = Field(default=None, title="imports", description="""Models a subsumption relationship between two graphs, stating that the object graph is imported and included in the subject graph""", json_schema_extra = { "linkml_meta": {'description': 'Models a subsumption relationship between two graphs, stating '
                        'that the object graph is imported and included in the subject '
                        'graph',
         'domain': 'Data',
         'domain_of': ['Data'],
         'exact_mappings': ['legacy_nrl:imports'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'is_a': 'superGraphOf',
         'multivalued': True,
         'name': 'imports',
         'owner': 'Ontology',
         'range': 'Data',
         'required': False,
         'slot_uri': 'nrl:imports',
         'title': 'imports'} })
    equivalentGraph: Optional[list[str]] = Field(default=None, title="equivalentGraph", description="""Links two equivalent named graphs. A symmetric property""", json_schema_extra = { "linkml_meta": {'description': 'Links two equivalent named graphs. A symmetric property',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:equivalentGraph'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': True,
         'name': 'equivalentGraph',
         'owner': 'Ontology',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:equivalentGraph',
         'symmetric': True,
         'title': 'equivalentGraph'} })
    subGraphOf: Optional[list[str]] = Field(default=None, title="subGraphOf", description="""Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph""", json_schema_extra = { "linkml_meta": {'description': 'Specifies a containment relationship between two graphs, '
                        'meaning that the subject graph is included in the object '
                        'graph',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:subGraphOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'inverse': 'superGraphOf',
         'multivalued': True,
         'name': 'subGraphOf',
         'owner': 'Ontology',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:subGraphOf',
         'title': 'subGraphOf'} })
    superGraphOf: Optional[list[str]] = Field(default=None, title="superGraphOf", description="""Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph""", json_schema_extra = { "linkml_meta": {'description': 'Specifies a subsumption relationship between two graphs, '
                        'meaning that the object graph is included in the subject '
                        'graph',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:superGraphOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'inverse': 'subGraphOf',
         'multivalued': True,
         'name': 'superGraphOf',
         'owner': 'Ontology',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:superGraphOf',
         'title': 'superGraphOf'} })
    updatable: Optional[bool] = Field(default=None, title="updatable", description="""A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0'""", json_schema_extra = { "linkml_meta": {'description': 'A core graph metadata property, this defines whether a graph '
                        "can be freely updated '1' or otherwise '0'",
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:updatable'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': False,
         'name': 'updatable',
         'owner': 'Ontology',
         'range': 'boolean',
         'required': False,
         'slot_uri': 'nrl:updatable',
         'title': 'updatable'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Ontology',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class KnowledgeBase(Ontology, InstanceBase):
    """
    Represents a named graph containing both schematic and instance data
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nrl:KnowledgeBase',
         'description': 'Represents a named graph containing both schematic and '
                        'instance data',
         'exact_mappings': ['legacy_nrl:KnowledgeBase'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['ontology_and_schema'],
         'is_a': 'InstanceBase',
         'mixins': ['Ontology'],
         'name': 'KnowledgeBase',
         'title': 'KnowledgeBase'})

    hasSemantics: Optional[list[str]] = Field(default=None, title="hasSemantics", description="""Points to a representation of the declarative semantics for a graph role""", json_schema_extra = { "linkml_meta": {'description': 'Points to a representation of the declarative semantics for a '
                        'graph role',
         'domain': 'Data',
         'domain_of': ['Data'],
         'exact_mappings': ['legacy_nrl:hasSemantics'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': True,
         'name': 'hasSemantics',
         'owner': 'KnowledgeBase',
         'range': 'Semantics',
         'required': False,
         'slot_uri': 'nrl:hasSemantics',
         'title': 'hasSemantics'} })
    imports: Optional[list[str]] = Field(default=None, title="imports", description="""Models a subsumption relationship between two graphs, stating that the object graph is imported and included in the subject graph""", json_schema_extra = { "linkml_meta": {'description': 'Models a subsumption relationship between two graphs, stating '
                        'that the object graph is imported and included in the subject '
                        'graph',
         'domain': 'Data',
         'domain_of': ['Data'],
         'exact_mappings': ['legacy_nrl:imports'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'is_a': 'superGraphOf',
         'multivalued': True,
         'name': 'imports',
         'owner': 'KnowledgeBase',
         'range': 'Data',
         'required': False,
         'slot_uri': 'nrl:imports',
         'title': 'imports'} })
    equivalentGraph: Optional[list[str]] = Field(default=None, title="equivalentGraph", description="""Links two equivalent named graphs. A symmetric property""", json_schema_extra = { "linkml_meta": {'description': 'Links two equivalent named graphs. A symmetric property',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:equivalentGraph'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': True,
         'name': 'equivalentGraph',
         'owner': 'KnowledgeBase',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:equivalentGraph',
         'symmetric': True,
         'title': 'equivalentGraph'} })
    subGraphOf: Optional[list[str]] = Field(default=None, title="subGraphOf", description="""Specifies a containment relationship between two graphs, meaning that the subject graph is included in the object graph""", json_schema_extra = { "linkml_meta": {'description': 'Specifies a containment relationship between two graphs, '
                        'meaning that the subject graph is included in the object '
                        'graph',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:subGraphOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'inverse': 'superGraphOf',
         'multivalued': True,
         'name': 'subGraphOf',
         'owner': 'KnowledgeBase',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:subGraphOf',
         'title': 'subGraphOf'} })
    superGraphOf: Optional[list[str]] = Field(default=None, title="superGraphOf", description="""Specifies a subsumption relationship between two graphs, meaning that the object graph is included in the subject graph""", json_schema_extra = { "linkml_meta": {'description': 'Specifies a subsumption relationship between two graphs, '
                        'meaning that the object graph is included in the subject '
                        'graph',
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:superGraphOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'inverse': 'subGraphOf',
         'multivalued': True,
         'name': 'superGraphOf',
         'owner': 'KnowledgeBase',
         'range': 'Graph',
         'required': False,
         'slot_uri': 'nrl:superGraphOf',
         'title': 'superGraphOf'} })
    updatable: Optional[bool] = Field(default=None, title="updatable", description="""A core graph metadata property, this defines whether a graph can be freely updated '1' or otherwise '0'""", json_schema_extra = { "linkml_meta": {'description': 'A core graph metadata property, this defines whether a graph '
                        "can be freely updated '1' or otherwise '0'",
         'domain': 'Graph',
         'domain_of': ['Graph'],
         'exact_mappings': ['legacy_nrl:updatable'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['graphs_and_data'],
         'multivalued': False,
         'name': 'updatable',
         'owner': 'KnowledgeBase',
         'range': 'boolean',
         'required': False,
         'slot_uri': 'nrl:updatable',
         'title': 'updatable'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'KnowledgeBase',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Semantics(Resource):
    """
    Represents some declarative semantics
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nrl:Semantics',
         'description': 'Represents some declarative semantics',
         'exact_mappings': ['legacy_nrl:Semantics'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['ontology_and_schema'],
         'is_a': 'Resource',
         'name': 'Semantics',
         'slots': ['semanticsDefinedBy'],
         'title': 'Semantics'})

    semanticsDefinedBy: Optional[list[str]] = Field(default=None, title="semanticsDefinedBy", description="""Points to the human readable specifications for a representation of some declarative semantics""", json_schema_extra = { "linkml_meta": {'description': 'Points to the human readable specifications for a '
                        'representation of some declarative semantics',
         'domain': 'Semantics',
         'domain_of': ['Semantics'],
         'exact_mappings': ['legacy_nrl:semanticsDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['ontology_and_schema'],
         'multivalued': True,
         'name': 'semanticsDefinedBy',
         'owner': 'Semantics',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nrl:semanticsDefinedBy',
         'title': 'semanticsDefinedBy'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Semantics',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class SymmetricProperty(Resource):
    """
    A marker class to identify symmetric properties. It names an RDF property characteristic and does not constrain slots in this model.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nrl:SymmetricProperty',
         'description': 'A marker class to identify symmetric properties. It names an '
                        'RDF property characteristic and does not constrain slots in '
                        'this model.',
         'exact_mappings': ['legacy_nrl:SymmetricProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['property_characteristics'],
         'is_a': 'Resource',
         'name': 'SymmetricProperty',
         'title': 'SymmetricProperty'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'SymmetricProperty',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class TransitiveProperty(Resource):
    """
    A marker class to identify transitive properties. It names an RDF property characteristic and does not constrain slots in this model.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nrl:TransitiveProperty',
         'description': 'A marker class to identify transitive properties. It names an '
                        'RDF property characteristic and does not constrain slots in '
                        'this model.',
         'exact_mappings': ['legacy_nrl:TransitiveProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['property_characteristics'],
         'is_a': 'Resource',
         'name': 'TransitiveProperty',
         'title': 'TransitiveProperty'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'TransitiveProperty',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class ViewSpecification(Resource):
    """
    Represents a specification of the means to achieve a transformation of an input graph into the required graph view
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nrl:ViewSpecification',
         'description': 'Represents a specification of the means to achieve a '
                        'transformation of an input graph into the required graph view',
         'exact_mappings': ['legacy_nrl:ViewSpecification'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['views_and_rules'],
         'is_a': 'Resource',
         'name': 'ViewSpecification',
         'slots': ['realizes'],
         'title': 'ViewSpecification'})

    realizes: Optional[list[str]] = Field(default=None, title="realizes", description="""Points to a representation of the declarative semantics that the view specification realizes""", json_schema_extra = { "linkml_meta": {'description': 'Points to a representation of the declarative semantics that '
                        'the view specification realizes',
         'domain': 'ViewSpecification',
         'domain_of': ['ViewSpecification'],
         'exact_mappings': ['legacy_nrl:realizes'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['views_and_rules'],
         'multivalued': True,
         'name': 'realizes',
         'owner': 'ViewSpecification',
         'range': 'Semantics',
         'required': False,
         'slot_uri': 'nrl:realizes',
         'title': 'realizes'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'ViewSpecification',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class ExternalViewSpecification(ViewSpecification):
    """
    Represents an external view specification, this usually being a program which automatically generates the required view for an input graph
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nrl:ExternalViewSpecification',
         'description': 'Represents an external view specification, this usually being '
                        'a program which automatically generates the required view for '
                        'an input graph',
         'exact_mappings': ['legacy_nrl:ExternalViewSpecification'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['views_and_rules'],
         'is_a': 'ViewSpecification',
         'name': 'ExternalViewSpecification',
         'slots': ['externalRealizer'],
         'title': 'ExternalViewSpecification'})

    externalRealizer: Optional[list[str]] = Field(default=None, title="externalRealizer", description="""Points to the location of the realizer for the external view specification""", json_schema_extra = { "linkml_meta": {'description': 'Points to the location of the realizer for the external view '
                        'specification',
         'domain': 'ExternalViewSpecification',
         'domain_of': ['ExternalViewSpecification'],
         'exact_mappings': ['legacy_nrl:externalRealizer'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['views_and_rules'],
         'multivalued': True,
         'name': 'externalRealizer',
         'owner': 'ExternalViewSpecification',
         'range': 'string',
         'required': False,
         'slot_uri': 'nrl:externalRealizer',
         'title': 'externalRealizer'} })
    realizes: Optional[list[str]] = Field(default=None, title="realizes", description="""Points to a representation of the declarative semantics that the view specification realizes""", json_schema_extra = { "linkml_meta": {'description': 'Points to a representation of the declarative semantics that '
                        'the view specification realizes',
         'domain': 'ViewSpecification',
         'domain_of': ['ViewSpecification'],
         'exact_mappings': ['legacy_nrl:realizes'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['views_and_rules'],
         'multivalued': True,
         'name': 'realizes',
         'owner': 'ExternalViewSpecification',
         'range': 'Semantics',
         'required': False,
         'slot_uri': 'nrl:realizes',
         'title': 'realizes'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'ExternalViewSpecification',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class RuleViewSpecification(ViewSpecification):
    """
    Represents a view specification that is composed of a set of rules which generate the required view from the input graph upon firing
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nrl:RuleViewSpecification',
         'description': 'Represents a view specification that is composed of a set of '
                        'rules which generate the required view from the input graph '
                        'upon firing',
         'exact_mappings': ['legacy_nrl:RuleViewSpecification'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['views_and_rules'],
         'is_a': 'ViewSpecification',
         'name': 'RuleViewSpecification',
         'slots': ['rule', 'ruleLanguage'],
         'title': 'RuleViewSpecification'})

    rule: Optional[list[str]] = Field(default=None, title="rule", description="""Specifies rules for a view specification that is driven by rules""", json_schema_extra = { "linkml_meta": {'description': 'Specifies rules for a view specification that is driven by '
                        'rules',
         'domain': 'RuleViewSpecification',
         'domain_of': ['RuleViewSpecification'],
         'exact_mappings': ['legacy_nrl:rule'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['views_and_rules'],
         'multivalued': True,
         'name': 'rule',
         'owner': 'RuleViewSpecification',
         'range': 'string',
         'required': False,
         'slot_uri': 'nrl:rule',
         'title': 'rule'} })
    ruleLanguage: Optional[list[str]] = Field(default=None, title="ruleLanguage", description="""Specifies the rule language for a view specification that is driven by rules""", json_schema_extra = { "linkml_meta": {'description': 'Specifies the rule language for a view specification that is '
                        'driven by rules',
         'domain': 'RuleViewSpecification',
         'domain_of': ['RuleViewSpecification'],
         'exact_mappings': ['legacy_nrl:ruleLanguage'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['views_and_rules'],
         'multivalued': True,
         'name': 'ruleLanguage',
         'owner': 'RuleViewSpecification',
         'range': 'string',
         'required': False,
         'slot_uri': 'nrl:ruleLanguage',
         'title': 'ruleLanguage'} })
    realizes: Optional[list[str]] = Field(default=None, title="realizes", description="""Points to a representation of the declarative semantics that the view specification realizes""", json_schema_extra = { "linkml_meta": {'description': 'Points to a representation of the declarative semantics that '
                        'the view specification realizes',
         'domain': 'ViewSpecification',
         'domain_of': ['ViewSpecification'],
         'exact_mappings': ['legacy_nrl:realizes'],
         'from_schema': 'https://w3id.org/semanticdesktop/nrl',
         'in_subset': ['views_and_rules'],
         'multivalued': True,
         'name': 'realizes',
         'owner': 'RuleViewSpecification',
         'range': 'Semantics',
         'required': False,
         'slot_uri': 'nrl:realizes',
         'title': 'realizes'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'RuleViewSpecification',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
Resource.model_rebuild()
AsymmetricProperty.model_rebuild()
DefiningProperty.model_rebuild()
FunctionalProperty.model_rebuild()
Graph.model_rebuild()
Data.model_rebuild()
Configuration.model_rebuild()
DocumentGraph.model_rebuild()
GraphMetadata.model_rebuild()
GraphView.model_rebuild()
InstanceBase.model_rebuild()
DiscardableInstanceBase.model_rebuild()
InverseFunctionalProperty.model_rebuild()
NonDefiningProperty.model_rebuild()
ReflexiveProperty.model_rebuild()
Schema.model_rebuild()
Ontology.model_rebuild()
KnowledgeBase.model_rebuild()
Semantics.model_rebuild()
SymmetricProperty.model_rebuild()
TransitiveProperty.model_rebuild()
ViewSpecification.model_rebuild()
ExternalViewSpecification.model_rebuild()
RuleViewSpecification.model_rebuild()
