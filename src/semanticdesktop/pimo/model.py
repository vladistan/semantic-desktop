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


linkml_meta = LinkMLMeta({'annotations': {'skipped_subjects': {'tag': 'skipped_subjects',
                                          'value': 'http://www.w3.org/2003/01/geo/wgs84_pos#alt '
                                                   'http://www.w3.org/2003/01/geo/wgs84_pos#lat '
                                                   'http://www.w3.org/2003/01/geo/wgs84_pos#long'},
                     'source_file': {'tag': 'source_file',
                                     'value': 'sources/v011_pimo.trig.in'},
                     'upstream_package': {'tag': 'upstream_package',
                                          'value': 'shared-desktop-ontologies'},
                     'upstream_version': {'tag': 'upstream_version',
                                          'value': '0.11.0-1'}},
     'classes': {'Agent': {'annotations': {'classRole': {'tag': 'classRole',
                                                         'value': 'http://www.semanticdesktop.org/ontologies/2007/11/01/pimo#AbstractClass'},
                                           'role': {'tag': 'role',
                                                    'value': 'abstract'}},
                           'class_uri': 'pimo:Agent',
                           'description': 'An agent (eg. person, group, software '
                                          'or physical artifact). The Agent class '
                                          'is the class of agents; things that do '
                                          'stuff. A well known sub-class is '
                                          'Person, representing people. Other '
                                          'kinds of agents include Organization '
                                          'and Group.\n'
                                          '(inspired by FOAF).\n'
                                          'Agent is not a subclass of NAO:Party.',
                           'exact_mappings': ['legacy_pimo:Agent'],
                           'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                           'in_subset': ['people_and_organisations'],
                           'is_a': 'Thing',
                           'name': 'Agent',
                           'slots': ['createdPimo', 'isOrganizationMemberOf'],
                           'title': 'Agent'},
                 'Association': {'class_uri': 'pimo:Association',
                                 'description': 'An association between two or '
                                                'more pimo-things. This is used to '
                                                'model n-ary relations and '
                                                'metadata about relations. For '
                                                'example, the asociation of a '
                                                'person being organizational '
                                                'member is only effectual within a '
                                                'period of time (after the person '
                                                'joined the organization and '
                                                'before the person left the '
                                                'organization). There can be '
                                                'multiple periods of time when '
                                                'associations are valid.',
                                 'exact_mappings': ['legacy_pimo:Association'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                 'in_subset': ['core_model'],
                                 'is_a': 'ClassOrThingOrPropertyOrAssociation',
                                 'name': 'Association',
                                 'slots': ['associationEffectual',
                                           'associationMember'],
                                 'title': 'Association'},
                 'Attendee': {'class_uri': 'pimo:Attendee',
                              'description': 'The role of someone attending a '
                                             'social event.',
                              'exact_mappings': ['legacy_pimo:Attendee'],
                              'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                              'in_subset': ['people_and_organisations'],
                              'is_a': 'PersonRole',
                              'name': 'Attendee',
                              'slots': ['attendingMeeting'],
                              'title': 'Attendee'},
                 'BlogPost': {'class_uri': 'pimo:BlogPost',
                              'description': 'A blog note. You just want to write '
                                             'something down right now and need a '
                                             'place to do that. Add a blog-note! '
                                             'This is an example class for a '
                                             'document type, there are more '
                                             'detailled ontologies to model '
                                             'Blog-Posts (like SIOC).',
                              'exact_mappings': ['legacy_pimo:BlogPost'],
                              'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                              'in_subset': ['documents'],
                              'is_a': 'Document',
                              'name': 'BlogPost',
                              'title': 'Blog Post'},
                 'Building': {'class_uri': 'pimo:Building',
                              'description': 'A structure that has a roof and '
                                             'walls and stands more or less '
                                             'permanently in one place; "there was '
                                             'a three-story building on the '
                                             'corner"; "it was an imposing '
                                             'edifice". (Definition from SUMO).',
                              'exact_mappings': ['legacy_pimo:Building'],
                              'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                              'in_subset': ['places'],
                              'is_a': 'Location',
                              'name': 'Building',
                              'title': 'Building'},
                 'City': {'class_uri': 'pimo:City',
                          'description': 'A large and densely populated urban '
                                         'area; may include several independent '
                                         'administrative districts; "Ancient Troy '
                                         'was a great city". (Definition from '
                                         'SUMO)',
                          'exact_mappings': ['legacy_pimo:City'],
                          'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                          'in_subset': ['places'],
                          'is_a': 'Location',
                          'name': 'City',
                          'title': 'City'},
                 'ClassOrThing': {'annotations': {'classRole': {'tag': 'classRole',
                                                                'value': 'http://www.semanticdesktop.org/ontologies/2007/11/01/pimo#AbstractClass'},
                                                  'role': {'tag': 'role',
                                                           'value': 'abstract'}},
                                  'class_uri': 'pimo:ClassOrThing',
                                  'description': 'Superclass of class and thing. '
                                                 'To add properties to both class '
                                                 'and thing.',
                                  'exact_mappings': ['legacy_pimo:ClassOrThing'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                  'in_subset': ['core_model'],
                                  'is_a': 'ClassOrThingOrPropertyOrAssociation',
                                  'name': 'ClassOrThing',
                                  'slots': ['hasFolder', 'wikiText'],
                                  'title': 'ClassOrThing'},
                 'ClassOrThingOrPropertyOrAssociation': {'annotations': {'classRole': {'tag': 'classRole',
                                                                                       'value': 'http://www.semanticdesktop.org/ontologies/2007/11/01/pimo#AbstractClass'},
                                                                         'role': {'tag': 'role',
                                                                                  'value': 'abstract'}},
                                                         'class_uri': 'pimo:ClassOrThingOrPropertyOrAssociation',
                                                         'description': 'Superclass '
                                                                        'of '
                                                                        'resources '
                                                                        'that can '
                                                                        'be '
                                                                        'generated '
                                                                        'by the '
                                                                        'user.',
                                                         'exact_mappings': ['legacy_pimo:ClassOrThingOrPropertyOrAssociation'],
                                                         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                                         'in_subset': ['core_model'],
                                                         'is_a': 'Resource',
                                                         'name': 'ClassOrThingOrPropertyOrAssociation',
                                                         'slots': ['isDefinedBy'],
                                                         'title': 'ClassOrThingOrPropertyOrAssociation'},
                 'ClassRole': {'class_uri': 'pimo:ClassRole',
                               'description': 'Roles of classes in PIMO: concrete '
                                              'instances are Abstract and '
                                              'Concrete.',
                               'exact_mappings': ['legacy_pimo:ClassRole'],
                               'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                               'in_subset': ['core_model'],
                               'is_a': 'Resource',
                               'name': 'ClassRole',
                               'title': 'ClassRole'},
                 'Collection': {'class_uri': 'pimo:Collection',
                                'description': 'A collection of Things, '
                                               'independent of their class. The '
                                               'items in the collection share a '
                                               'common property. Which property '
                                               'may be modelled explicitly or '
                                               'mentioned in the description of '
                                               'the Collection. The requirement of '
                                               'explicit modelling the semantic '
                                               'meaning of the collection is not '
                                               'mandatory, as collections can be '
                                               'created ad-hoc. Implizit modelling '
                                               'can be applied by the system by '
                                               'learning the properties. For '
                                               'example, a Collection of '
                                               '"Coworkers" could be defined as '
                                               'that all elements must be of class '
                                               '"Person" and have an attribute '
                                               '"work for the same Organization as '
                                               'the user". Further standards can '
                                               'be used to model these attributes.',
                                'exact_mappings': ['legacy_pimo:Collection'],
                                'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                'in_subset': ['organising'],
                                'is_a': 'Thing',
                                'name': 'Collection',
                                'title': 'Collection'},
                 'Contract': {'class_uri': 'pimo:Contract',
                              'description': 'A binding agreement between two or '
                                             'more persons that is enforceable by '
                                             'law. (Definition from SUMO). This is '
                                             'an example class for a document '
                                             'type, there are more detailled '
                                             'ontologies to model Contracts.',
                              'exact_mappings': ['legacy_pimo:Contract'],
                              'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                              'in_subset': ['documents'],
                              'is_a': 'Document',
                              'name': 'Contract',
                              'title': 'Contract'},
                 'Country': {'class_uri': 'pimo:Country',
                             'description': 'The territory occupied by a nation; '
                                            '"he returned to the land of his '
                                            'birth"; "he visited several European '
                                            'countries". (Definition from SUMO)',
                             'exact_mappings': ['legacy_pimo:Country'],
                             'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                             'in_subset': ['places'],
                             'is_a': 'Location',
                             'name': 'Country',
                             'title': 'Country'},
                 'Document': {'class_uri': 'pimo:Document',
                              'description': 'A generic document. This is a '
                                             'placeholder class for '
                                             'document-management domain '
                                             'ontologies to subclass. Create more '
                                             'and specified subclasses of '
                                             'pimo:Document for the document types '
                                             'in your domain. Documents are '
                                             'typically instances of both '
                                             'NFO:Document (modeling the '
                                             'information element used to store '
                                             'the document) and a LogicalMediaType '
                                             'subclass. Two examples are given for '
                                             'what to model here: a contract for a '
                                             'business domain, a BlogPost for an '
                                             'informal domain.',
                              'exact_mappings': ['legacy_pimo:Document'],
                              'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                              'in_subset': ['documents'],
                              'is_a': 'LogicalMediaType',
                              'name': 'Document',
                              'title': 'Document'},
                 'Event': {'class_uri': 'pimo:Event',
                           'description': 'Something that happens\n'
                                          'An Event is conceived as compact in '
                                          'time. (Definition from Merriam-Webster)',
                           'exact_mappings': ['legacy_pimo:Event'],
                           'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                           'in_subset': ['events_and_work'],
                           'is_a': 'ProcessConcept',
                           'name': 'Event',
                           'title': 'Event'},
                 'Locatable': {'annotations': {'classRole': {'tag': 'classRole',
                                                             'value': 'http://www.semanticdesktop.org/ontologies/2007/11/01/pimo#AbstractClass'},
                                               'role': {'tag': 'role',
                                                        'value': 'abstract'}},
                               'class_uri': 'pimo:Locatable',
                               'description': 'Things that can be at a location. '
                                              'Abstract class, use it as a '
                                              'superclass of things that can be '
                                              'placed in physical space.',
                               'exact_mappings': ['legacy_pimo:Locatable'],
                               'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                               'in_subset': ['places'],
                               'is_a': 'Thing',
                               'name': 'Locatable',
                               'slots': ['hasLocation'],
                               'title': 'Locatable'},
                 'Location': {'broad_mappings': ['http://www.w3.org/2003/01/geo/wgs84_pos#SpatialThing'],
                              'class_uri': 'pimo:Location',
                              'description': 'A physical location. Subclasses are '
                                             'modeled for the most common '
                                             'locations humans work in: Building, '
                                             'City, Country, Room, State. This '
                                             'selection is intended to be '
                                             'applicable cross-cultural and '
                                             'cross-domain. City is a prototype '
                                             'that can be further refined for '
                                             'villages, etc. Subclass of a '
                                             'WGS84:SpatialThing, can have '
                                             'geo-coordinates.',
                              'exact_mappings': ['legacy_pimo:Location'],
                              'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                              'in_subset': ['places'],
                              'is_a': 'Thing',
                              'name': 'Location',
                              'slots': ['containsLocation',
                                        'isLocationOf',
                                        'locatedWithin'],
                              'title': 'Location'},
                 'LogicalMediaType': {'annotations': {'classRole': {'tag': 'classRole',
                                                                    'value': 'http://www.semanticdesktop.org/ontologies/2007/11/01/pimo#AbstractClass'},
                                                      'role': {'tag': 'role',
                                                               'value': 'abstract'}},
                                      'class_uri': 'pimo:LogicalMediaType',
                                      'description': 'Logical media types '
                                                     'represent the content aspect '
                                                     'of information elements e.g. '
                                                     'a flyer, a contract, a '
                                                     'promotional video, a todo '
                                                     'list.  The user can create '
                                                     'new logical media types '
                                                     'dependend on their domain: a '
                                                     'salesman will need '
                                                     'MarketingFlyer, Offer, '
                                                     'Invoice while a student '
                                                     'might create Report, Thesis '
                                                     'and Homework. This is '
                                                     'independent from the '
                                                     'information element and data '
                                                     'object (NIE/NFO) in which '
                                                     'the media type will be '
                                                     'stored. The same contract '
                                                     'can be stored in a PDF file, '
                                                     'a text file, or an HTML '
                                                     'website.\n'
                                                     'The groundingOccurrence of a '
                                                     'LogicalMediaType is the '
                                                     'Document that stores the '
                                                     'content.',
                                      'exact_mappings': ['legacy_pimo:LogicalMediaType'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                      'in_subset': ['documents'],
                                      'is_a': 'Thing',
                                      'name': 'LogicalMediaType',
                                      'title': 'Logical Media Type'},
                 'Meeting': {'class_uri': 'pimo:Meeting',
                             'description': 'The social act of assembling for some '
                                            'common purpose; "his meeting with the '
                                            'salesman was the high point of his '
                                            'day". (Definition from SUMO)',
                             'exact_mappings': ['legacy_pimo:Meeting'],
                             'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                             'in_subset': ['events_and_work'],
                             'is_a': 'SocialEvent',
                             'name': 'Meeting',
                             'title': 'Meeting'},
                 'Note': {'class_uri': 'pimo:Note',
                          'description': 'A note. The textual contents of the note '
                                         'should be expressed in the '
                                         'nao:description value of the note.',
                          'exact_mappings': ['legacy_pimo:Note'],
                          'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                          'in_subset': ['documents'],
                          'is_a': 'Document',
                          'name': 'Note',
                          'title': 'Note'},
                 'Organization': {'class_uri': 'pimo:Organization',
                                  'description': 'An administrative and functional '
                                                 'structure (as a business or a '
                                                 'political party). (Definition '
                                                 'from Merriam-Webster)',
                                  'exact_mappings': ['legacy_pimo:Organization'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                  'in_subset': ['people_and_organisations'],
                                  'is_a': 'Agent',
                                  'mixins': ['Locatable'],
                                  'name': 'Organization',
                                  'slots': ['hasOrganizationMember'],
                                  'title': 'Organization'},
                 'OrganizationMember': {'class_uri': 'pimo:OrganizationMember',
                                        'description': 'The role of one or '
                                                       'multiple persons being a '
                                                       'member in one or multiple '
                                                       'organizations. Use '
                                                       'pimo:organization and '
                                                       'pimo:roleHolder to link to '
                                                       'the organizations and '
                                                       'persons.',
                                        'exact_mappings': ['legacy_pimo:OrganizationMember'],
                                        'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                        'in_subset': ['people_and_organisations'],
                                        'is_a': 'PersonRole',
                                        'name': 'OrganizationMember',
                                        'slots': ['organization'],
                                        'title': 'Member'},
                 'Person': {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#Party'],
                            'class_uri': 'pimo:Person',
                            'description': 'Represents a person. Either living, '
                                           'dead, real or imaginary. (Definition '
                                           'from foaf:Person)',
                            'exact_mappings': ['legacy_pimo:Person'],
                            'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                            'in_subset': ['people_and_organisations'],
                            'is_a': 'Agent',
                            'mixins': ['Locatable'],
                            'name': 'Person',
                            'slots': ['attends', 'jabberId'],
                            'title': 'Person'},
                 'PersonGroup': {'class_uri': 'pimo:PersonGroup',
                                 'description': 'A group of Persons. They are '
                                                'connected to each other by '
                                                'sharing a common attribute, for '
                                                'example they all belong to the '
                                                'same organization or have a '
                                                'common interest. Refer to '
                                                'pimo:Collection for more '
                                                'information about defining '
                                                'collections.',
                                 'exact_mappings': ['legacy_pimo:PersonGroup'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                 'in_subset': ['people_and_organisations'],
                                 'is_a': 'Agent',
                                 'mixins': ['Collection'],
                                 'name': 'PersonGroup',
                                 'title': 'Group of Persons'},
                 'PersonRole': {'class_uri': 'pimo:PersonRole',
                                'description': 'A person takes a certain role in a '
                                               'given context. The role can be '
                                               'that of "a mentor or another '
                                               'person" or "giving a talk at a '
                                               'meeting", etc.',
                                'exact_mappings': ['legacy_pimo:PersonRole'],
                                'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                'in_subset': ['people_and_organisations'],
                                'is_a': 'Association',
                                'name': 'PersonRole',
                                'slots': ['roleContext', 'roleHolder'],
                                'title': 'Role of Person'},
                 'PersonalInformationModel': {'broad_mappings': ['https://w3id.org/semanticdesktop/nrl#KnowledgeBase'],
                                              'class_uri': 'pimo:PersonalInformationModel',
                                              'description': 'A Personal '
                                                             'Information Model '
                                                             '(PIMO) of a user. '
                                                             'Represents the sum '
                                                             'of all information '
                                                             'from the personal '
                                                             'knowledge workspace '
                                                             '(in literature also '
                                                             'referred to as '
                                                             'Personal Space of '
                                                             'Information (PSI)) '
                                                             'which a user needs '
                                                             'for Personal '
                                                             'Information '
                                                             'Management (PIM).',
                                              'exact_mappings': ['legacy_pimo:PersonalInformationModel'],
                                              'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                              'in_subset': ['core_model'],
                                              'is_a': 'Resource',
                                              'name': 'PersonalInformationModel',
                                              'slots': ['creator',
                                                        'hasGlobalNamespace',
                                                        'hasLocalNamespace',
                                                        'hasRootTopic'],
                                              'title': 'Personal Information '
                                                       'Model'},
                 'ProcessConcept': {'annotations': {'classRole': {'tag': 'classRole',
                                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/11/01/pimo#AbstractClass'},
                                                    'role': {'tag': 'role',
                                                             'value': 'abstract'}},
                                    'class_uri': 'pimo:ProcessConcept',
                                    'description': 'Concepts that relate to a '
                                                   'series of actions or '
                                                   'operations conducing to an '
                                                   'end. Abstract class. Defines '
                                                   'optional start and endtime '
                                                   'properties, names taken from '
                                                   'NCAL.',
                                    'exact_mappings': ['legacy_pimo:ProcessConcept'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                    'in_subset': ['events_and_work'],
                                    'is_a': 'Thing',
                                    'name': 'ProcessConcept',
                                    'slots': ['dtend', 'dtstart', 'duration'],
                                    'title': 'Process Concept'},
                 'Project': {'class_uri': 'pimo:Project',
                             'description': 'Any piece of work that is undertaken '
                                            'or attempted (Wordnet). An enterprise '
                                            'carefully planned to achieve a '
                                            'particular aim (Oxford Dictionary).',
                             'exact_mappings': ['legacy_pimo:Project'],
                             'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                             'in_subset': ['events_and_work'],
                             'is_a': 'ProcessConcept',
                             'name': 'Project',
                             'title': 'Project'},
                 'Room': {'class_uri': 'pimo:Room',
                          'description': 'A properPart of a Building which is '
                                         'separated from the exterior of the '
                                         'Building and/or other Rooms of the '
                                         'Building by walls. Some Rooms may have a '
                                         'specific purpose, e.g. sleeping, '
                                         'bathing, cooking, entertainment, etc. '
                                         '(Definition from SUMO).',
                          'exact_mappings': ['legacy_pimo:Room'],
                          'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                          'in_subset': ['places'],
                          'is_a': 'Location',
                          'name': 'Room',
                          'title': 'Room'},
                 'SocialEvent': {'class_uri': 'pimo:SocialEvent',
                                 'description': 'A social occasion or activity. '
                                                '(Definition from Merriam-Webster)',
                                 'exact_mappings': ['legacy_pimo:SocialEvent'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                 'in_subset': ['events_and_work'],
                                 'is_a': 'Event',
                                 'mixins': ['Locatable'],
                                 'name': 'SocialEvent',
                                 'slots': ['attendee'],
                                 'title': 'Social Event'},
                 'State': {'class_uri': 'pimo:State',
                           'description': 'Administrative subdivisions of a Nation '
                                          'that are broader than any other '
                                          'political subdivisions that may exist. '
                                          'This Class includes the states of the '
                                          'United States, as well as the provinces '
                                          'of Canada and European countries. '
                                          '(Definition from SUMO).',
                           'exact_mappings': ['legacy_pimo:State'],
                           'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                           'in_subset': ['places'],
                           'is_a': 'Location',
                           'name': 'State',
                           'title': 'State'},
                 'Tag': {'annotations': {'classRole': {'tag': 'classRole',
                                                       'value': 'http://www.semanticdesktop.org/ontologies/2007/11/01/pimo#AbstractClass'},
                                         'role': {'tag': 'role',
                                                  'value': 'abstract'}},
                         'broad_mappings': ['https://w3id.org/semanticdesktop/nao#Tag'],
                         'class_uri': 'pimo:Tag',
                         'description': 'Tags in the context of PIMO. A marker '
                                        'class for Things that are used to '
                                        'categorize documents (or other things). '
                                        'Tags must be a kind of Thing and must '
                                        'have a unique label. Documents should not '
                                        'be Tags by default.',
                         'exact_mappings': ['legacy_pimo:Tag'],
                         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                         'in_subset': ['organising'],
                         'is_a': 'Thing',
                         'name': 'Tag',
                         'slots': ['isTagFor', 'tagLabel'],
                         'title': 'Tag'},
                 'Task': {'class_uri': 'pimo:Task',
                          'description': 'A (usually assigned) piece of work '
                                         '(often to be finished within a certain '
                                         'time). (Definition from Merriam-Webster)',
                          'exact_mappings': ['legacy_pimo:Task'],
                          'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                          'in_subset': ['events_and_work'],
                          'is_a': 'ProcessConcept',
                          'name': 'Task',
                          'slots': ['taskDueTime'],
                          'title': 'Task'},
                 'Thing': {'class_uri': 'pimo:Thing',
                           'description': 'Entities that are in the direct '
                                          'attention of the user when doing '
                                          'knowledge work.',
                           'exact_mappings': ['legacy_pimo:Thing'],
                           'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                           'in_subset': ['core_model'],
                           'is_a': 'ClassOrThing',
                           'name': 'Thing',
                           'slots': ['datatypeProperty',
                                     'groundingOccurrence',
                                     'hasDeprecatedRepresentation',
                                     'hasOtherRepresentation',
                                     'hasPart',
                                     'hasTag',
                                     'isRelated',
                                     'objectProperty',
                                     'occurrence',
                                     'partOf',
                                     'referencingOccurrence'],
                           'title': 'Thing'},
                 'Topic': {'class_uri': 'pimo:Topic',
                           'description': 'A topic is the subject of a discussion '
                                          'or document. Topics are distinguished '
                                          'from Things in their taxonomic nature, '
                                          'examples are scientific areas such as '
                                          '"Information Science", "Biology", or '
                                          'categories used in content syndication '
                                          'such as "Sports", "Politics". They are '
                                          "specific to the user's domain.",
                           'exact_mappings': ['legacy_pimo:Topic'],
                           'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                           'in_subset': ['organising'],
                           'is_a': 'Tag',
                           'mixins': ['Thing'],
                           'name': 'Topic',
                           'slots': ['subTopic', 'superTopic'],
                           'title': 'Topic'}},
     'default_prefix': 'pimo',
     'default_range': 'string',
     'description': 'The PIMO vocabulary, adapted from its upstream source.',
     'enums': {'ClassRoleEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                  'value': 'https://w3id.org/semanticdesktop/pimo#ClassRole'}},
                                 'description': 'Individuals of the class '
                                                'ClassRole.',
                                 'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                 'name': 'ClassRoleEnum',
                                 'permissible_values': {'AbstractClass': {'description': 'The '
                                                                                         'source '
                                                                                         'gives '
                                                                                         'no '
                                                                                         'description.',
                                                                          'exact_mappings': ['legacy_pimo:AbstractClass'],
                                                                          'meaning': 'pimo:AbstractClass',
                                                                          'text': 'AbstractClass',
                                                                          'title': 'AbstractClass'},
                                                        'ConcreteClass': {'description': 'The '
                                                                                         'source '
                                                                                         'gives '
                                                                                         'no '
                                                                                         'description.',
                                                                          'exact_mappings': ['legacy_pimo:ConcreteClass'],
                                                                          'meaning': 'pimo:ConcreteClass',
                                                                          'text': 'ConcreteClass',
                                                                          'title': 'ConcreteClass'}}},
               'GraphViewEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                  'value': 'https://w3id.org/semanticdesktop/nrl#GraphView'}},
                                 'description': 'Individuals of the class '
                                                'GraphView.',
                                 'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                 'name': 'GraphViewEnum',
                                 'permissible_values': {'FullPimoView': {'description': 'The '
                                                                                        'source '
                                                                                        'gives '
                                                                                        'no '
                                                                                        'description.',
                                                                         'exact_mappings': ['legacy_pimo:FullPimoView'],
                                                                         'meaning': 'pimo:FullPimoView',
                                                                         'text': 'FullPimoView',
                                                                         'title': 'FullPimoView'},
                                                        'GroundingClosure': {'description': 'The '
                                                                                            'source '
                                                                                            'gives '
                                                                                            'no '
                                                                                            'description.',
                                                                             'exact_mappings': ['legacy_pimo:GroundingClosure'],
                                                                             'meaning': 'pimo:GroundingClosure',
                                                                             'text': 'GroundingClosure',
                                                                             'title': 'GroundingClosure'},
                                                        'InferOccurrences': {'description': 'The '
                                                                                            'source '
                                                                                            'gives '
                                                                                            'no '
                                                                                            'description.',
                                                                             'exact_mappings': ['legacy_pimo:InferOccurrences'],
                                                                             'meaning': 'pimo:InferOccurrences',
                                                                             'text': 'InferOccurrences',
                                                                             'title': 'InferOccurrences'},
                                                        'OccurrenceClosure': {'description': 'The '
                                                                                             'source '
                                                                                             'gives '
                                                                                             'no '
                                                                                             'description.',
                                                                              'exact_mappings': ['legacy_pimo:OccurrenceClosure'],
                                                                              'meaning': 'pimo:OccurrenceClosure',
                                                                              'text': 'OccurrenceClosure',
                                                                              'title': 'OccurrenceClosure'}}},
               'RuleViewSpecificationEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                              'value': 'https://w3id.org/semanticdesktop/nrl#RuleViewSpecification'}},
                                             'description': 'Individuals of the '
                                                            'class '
                                                            'RuleViewSpecification.',
                                             'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                             'name': 'RuleViewSpecificationEnum',
                                             'permissible_values': {'RuleViewSpecificationGroundingClosure': {'description': 'The '
                                                                                                                             'source '
                                                                                                                             'gives '
                                                                                                                             'no '
                                                                                                                             'description.',
                                                                                                              'exact_mappings': ['legacy_pimo:RuleViewSpecificationGroundingClosure'],
                                                                                                              'meaning': 'pimo:RuleViewSpecificationGroundingClosure',
                                                                                                              'text': 'RuleViewSpecificationGroundingClosure',
                                                                                                              'title': 'RuleViewSpecificationGroundingClosure'},
                                                                    'RuleViewSpecificationInferOccurrences': {'description': 'The '
                                                                                                                             'source '
                                                                                                                             'gives '
                                                                                                                             'no '
                                                                                                                             'description.',
                                                                                                              'exact_mappings': ['legacy_pimo:RuleViewSpecificationInferOccurrences'],
                                                                                                              'meaning': 'pimo:RuleViewSpecificationInferOccurrences',
                                                                                                              'text': 'RuleViewSpecificationInferOccurrences',
                                                                                                              'title': 'RuleViewSpecificationInferOccurrences'},
                                                                    'RuleViewSpecificationOccurrenceClosure': {'description': 'The '
                                                                                                                              'source '
                                                                                                                              'gives '
                                                                                                                              'no '
                                                                                                                              'description.',
                                                                                                               'exact_mappings': ['legacy_pimo:RuleViewSpecificationOccurrenceClosure'],
                                                                                                               'meaning': 'pimo:RuleViewSpecificationOccurrenceClosure',
                                                                                                               'text': 'RuleViewSpecificationOccurrenceClosure',
                                                                                                               'title': 'RuleViewSpecificationOccurrenceClosure'}}}},
     'id': 'https://w3id.org/semanticdesktop/pimo',
     'imports': ['linkml:types', 'base'],
     'license': 'BSD-style terms of the upstream LICENSE (upstream offers '
                'BSD-style or CC BY-SA 3.0): https://semanticdesktop.link/licence/',
     'metamodel_version': '1.12.0',
     'name': 'pimo',
     'prefixes': {'legacy_pimo': {'prefix_prefix': 'legacy_pimo',
                                  'prefix_reference': 'http://www.semanticdesktop.org/ontologies/2007/11/01/pimo#'},
                  'linkml': {'prefix_prefix': 'linkml',
                             'prefix_reference': 'https://w3id.org/linkml/'},
                  'pimo': {'prefix_prefix': 'pimo',
                           'prefix_reference': 'https://w3id.org/semanticdesktop/pimo#'}},
     'see_also': ['https://oscaf.sourceforge.net/pimo.html'],
     'slots': {'associationEffectual': {'description': 'During which time is this '
                                                       'association effective? If '
                                                       'omitted, the association '
                                                       'is always effective. Start '
                                                       'time and end-time may be '
                                                       'left open, an open start '
                                                       'time indicates that the '
                                                       'fact is unknown, an open '
                                                       'end-time indicates that '
                                                       'the end-date is either '
                                                       'unknown or the association '
                                                       'has not ended.\n'
                                                       'There can be multiple '
                                                       'effectual periods.',
                                        'domain': 'Association',
                                        'domain_of': ['Association'],
                                        'exact_mappings': ['legacy_pimo:associationEffectual'],
                                        'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                        'in_subset': ['core_model'],
                                        'multivalued': True,
                                        'name': 'associationEffectual',
                                        'range': 'Resource',
                                        'required': False,
                                        'slot_uri': 'pimo:associationEffectual',
                                        'title': 'association effectual during'},
               'associationMember': {'description': 'An super-property of all '
                                                    'roles that an entity can have '
                                                    'in an association. Member is '
                                                    'the generic role of a thing '
                                                    'in an association. '
                                                    'Association subclasses should '
                                                    'define sub-properties of this '
                                                    'property. Associations can '
                                                    'have Things as',
                                     'domain': 'Association',
                                     'domain_of': ['Association'],
                                     'exact_mappings': ['legacy_pimo:associationMember'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                     'in_subset': ['core_model'],
                                     'multivalued': True,
                                     'name': 'associationMember',
                                     'range': 'Thing',
                                     'required': False,
                                     'slot_uri': 'pimo:associationMember',
                                     'title': 'association member'},
               'attendee': {'description': 'A social event is attended by a '
                                           'person.',
                            'domain': 'SocialEvent',
                            'domain_of': ['SocialEvent'],
                            'exact_mappings': ['legacy_pimo:attendee'],
                            'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                            'in_subset': ['events_and_work'],
                            'inverse': 'attends',
                            'is_a': 'isRelated',
                            'multivalued': True,
                            'name': 'attendee',
                            'range': 'Person',
                            'required': False,
                            'slot_uri': 'pimo:attendee',
                            'title': 'attendee'},
               'attendingMeeting': {'description': 'the attended meeting',
                                    'domain': 'Attendee',
                                    'domain_of': ['Attendee'],
                                    'exact_mappings': ['legacy_pimo:attendingMeeting'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                    'in_subset': ['people_and_organisations'],
                                    'is_a': 'roleContext',
                                    'multivalued': True,
                                    'name': 'attendingMeeting',
                                    'range': 'SocialEvent',
                                    'required': False,
                                    'slot_uri': 'pimo:attendingMeeting',
                                    'title': 'attending meeting'},
               'attends': {'description': 'A person attends a social event.',
                           'domain': 'Person',
                           'domain_of': ['Person'],
                           'exact_mappings': ['legacy_pimo:attends'],
                           'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                           'in_subset': ['people_and_organisations'],
                           'inverse': 'attendee',
                           'is_a': 'isRelated',
                           'multivalued': True,
                           'name': 'attends',
                           'range': 'SocialEvent',
                           'required': False,
                           'slot_uri': 'pimo:attends',
                           'title': 'attends event'},
               'classRole': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                 'value': 'false'}},
                             'description': 'Annotating abstract and concrete '
                                            'classes. Implementations may offer '
                                            'the feature to hide abstract classes. '
                                            'By default, classes are concrete. '
                                            'Classes can be declared abstract by '
                                            'setting their classRole to abstract. '
                                            'Instances should not have an abstract '
                                            'class as type (if not inferred).',
                             'exact_mappings': ['legacy_pimo:classRole'],
                             'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                             'in_subset': ['core_model'],
                             'multivalued': False,
                             'name': 'classRole',
                             'range': 'ClassRole',
                             'required': False,
                             'slot_uri': 'pimo:classRole',
                             'title': 'class role'},
               'containsLocation': {'description': 'The subject location contains '
                                                   'the object location. For '
                                                   'example, a building contains a '
                                                   'room or a country contains a '
                                                   'city.',
                                    'domain': 'Location',
                                    'domain_of': ['Location'],
                                    'exact_mappings': ['legacy_pimo:containsLocation'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                    'in_subset': ['places'],
                                    'inverse': 'locatedWithin',
                                    'is_a': 'hasPart',
                                    'multivalued': True,
                                    'name': 'containsLocation',
                                    'range': 'Location',
                                    'required': False,
                                    'slot_uri': 'pimo:containsLocation',
                                    'title': 'contains location'},
               'createdPimo': {'description': 'The creator of the Personal '
                                              'Information Model. The human being '
                                              'whose mental models are represented '
                                              'in the PIMO.',
                               'domain': 'Agent',
                               'domain_of': ['Agent'],
                               'exact_mappings': ['legacy_pimo:createdPimo'],
                               'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                               'in_subset': ['people_and_organisations'],
                               'inverse': 'creator',
                               'multivalued': True,
                               'name': 'createdPimo',
                               'range': 'PersonalInformationModel',
                               'required': False,
                               'slot_uri': 'pimo:createdPimo',
                               'title': 'created Pimo'},
               'creator': {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#creator'],
                           'description': 'The creator of the Personal Information '
                                          'Model. A subproperty of NAO:creator. '
                                          'The human being whose mental models are '
                                          'represented in the PIMO. Range is an '
                                          'Agent.',
                           'domain': 'PersonalInformationModel',
                           'domain_of': ['PersonalInformationModel'],
                           'exact_mappings': ['legacy_pimo:creator'],
                           'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                           'in_subset': ['core_model'],
                           'inverse': 'createdPimo',
                           'multivalued': False,
                           'name': 'creator',
                           'range': 'Agent',
                           'required': True,
                           'slot_uri': 'pimo:creator',
                           'title': 'creator'},
               'datatypeProperty': {'annotations': {'range_declared': {'tag': 'range_declared',
                                                                       'value': 'false'}},
                                    'description': 'The object of statements is a '
                                                   'literal, resource, or datatype '
                                                   'value describing the subject '
                                                   'thing. Users should be able to '
                                                   'edit statements defined with '
                                                   'this property. Abstract '
                                                   'super-property.',
                                    'domain': 'Thing',
                                    'domain_of': ['Thing'],
                                    'exact_mappings': ['legacy_pimo:datatypeProperty'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                    'in_subset': ['core_model'],
                                    'multivalued': True,
                                    'name': 'datatypeProperty',
                                    'range': 'Resource',
                                    'required': False,
                                    'slot_uri': 'pimo:datatypeProperty',
                                    'title': 'datatype property'},
               'dtend': {'description': 'This property specifies the date and time '
                                        'when a process ends. Inspired by '
                                        'NCAL:dtend.',
                         'domain': 'ProcessConcept',
                         'domain_of': ['ProcessConcept'],
                         'exact_mappings': ['legacy_pimo:dtend'],
                         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                         'in_subset': ['events_and_work'],
                         'is_a': 'datatypeProperty',
                         'multivalued': False,
                         'name': 'dtend',
                         'range': 'datetime',
                         'required': False,
                         'slot_uri': 'pimo:dtend',
                         'title': 'end date'},
               'dtstart': {'description': 'This property specifies when the '
                                          'process begins. Inspired by '
                                          'NCAL:dtstart.',
                           'domain': 'ProcessConcept',
                           'domain_of': ['ProcessConcept'],
                           'exact_mappings': ['legacy_pimo:dtstart'],
                           'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                           'in_subset': ['events_and_work'],
                           'is_a': 'datatypeProperty',
                           'multivalued': False,
                           'name': 'dtstart',
                           'range': 'datetime',
                           'required': False,
                           'slot_uri': 'pimo:dtstart',
                           'title': 'start date'},
               'duration': {'description': 'The duration of the process (meeting, '
                                           'event, etc). Difference between start '
                                           'and end time.',
                            'domain': 'ProcessConcept',
                            'domain_of': ['ProcessConcept'],
                            'exact_mappings': ['legacy_pimo:duration'],
                            'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                            'in_subset': ['events_and_work'],
                            'is_a': 'datatypeProperty',
                            'multivalued': False,
                            'name': 'duration',
                            'range': 'xsdDuration',
                            'required': False,
                            'slot_uri': 'pimo:duration',
                            'title': 'duration'},
               'groundingForDeletedThing': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                                'value': 'false'}},
                                            'description': 'This NIE Information '
                                                           'Element was used as a '
                                                           'grounding occurrence '
                                                           'for the object Thing. '
                                                           'The Thing was then '
                                                           'deleted by the user '
                                                           'manually, indicating '
                                                           'that this Information '
                                                           'Element should not '
                                                           'cause an automatic '
                                                           'creation of another '
                                                           'Thing in the future. '
                                                           'The object resource '
                                                           'has no range to '
                                                           'indicate that it was '
                                                           'completely removed '
                                                           "from the user's PIMO, "
                                                           'including the rdf:type '
                                                           'statement. Relevant '
                                                           'for data alignment and '
                                                           'enrichment algorithms.',
                                            'exact_mappings': ['legacy_pimo:groundingForDeletedThing'],
                                            'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                            'in_subset': ['core_model'],
                                            'multivalued': True,
                                            'name': 'groundingForDeletedThing',
                                            'range': 'Resource',
                                            'required': False,
                                            'slot_uri': 'pimo:groundingForDeletedThing',
                                            'title': 'grounding for deleted thing'},
               'groundingOccurrence': {'annotations': {'range_term': {'tag': 'range_term',
                                                                      'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'},
                                                       'source_property_type': {'tag': 'source_property_type',
                                                                                'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
                                       'description': 'The subject Thing '
                                                      'represents the entity that '
                                                      'is described in the object '
                                                      'InformationElement. The '
                                                      'subject Thing is the '
                                                      'canonical, unique '
                                                      'representation in the '
                                                      'personal information model '
                                                      'for the entity described in '
                                                      'the object. Multiple '
                                                      'InformationElements can be '
                                                      'the grounding occurrence of '
                                                      'the same Thing,  one '
                                                      'InformationElement can be '
                                                      'the groundingOccurrence of '
                                                      'only one Thing.',
                                       'domain': 'Thing',
                                       'domain_of': ['Thing'],
                                       'exact_mappings': ['legacy_pimo:groundingOccurrence'],
                                       'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                       'in_subset': ['core_model'],
                                       'is_a': 'occurrence',
                                       'multivalued': True,
                                       'name': 'groundingOccurrence',
                                       'range': 'Resource',
                                       'required': False,
                                       'slot_uri': 'pimo:groundingOccurrence',
                                       'title': 'grounding occurrence'},
               'hasDeprecatedRepresentation': {'description': 'The subject Thing '
                                                              'was represented '
                                                              'previously using '
                                                              'the object '
                                                              'resource. This '
                                                              'indicates that the '
                                                              'object resource was '
                                                              'a duplicate '
                                                              'representation of '
                                                              'the subject and '
                                                              'merged with the '
                                                              'subject. '
                                                              'Implementations can '
                                                              'use this property '
                                                              'to resolve dangling '
                                                              'links in '
                                                              'distributed system. '
                                                              'When encountering '
                                                              'resources that are '
                                                              'deprecated '
                                                              'representations of '
                                                              'a Thing, they '
                                                              'should be replaced '
                                                              'with the Thing. The '
                                                              'range is not '
                                                              'declared as we '
                                                              'assume all '
                                                              'knowledge about the '
                                                              'object is gone, '
                                                              'including its '
                                                              'rdf:type.',
                                               'domain': 'Thing',
                                               'domain_of': ['Thing'],
                                               'exact_mappings': ['legacy_pimo:hasDeprecatedRepresentation'],
                                               'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                               'in_subset': ['core_model'],
                                               'multivalued': True,
                                               'name': 'hasDeprecatedRepresentation',
                                               'range': 'Resource',
                                               'required': False,
                                               'slot_uri': 'pimo:hasDeprecatedRepresentation',
                                               'title': 'has deprecated '
                                                        'representation'},
               'hasFolder': {'annotations': {'range_term': {'tag': 'range_term',
                                                            'value': 'https://w3id.org/semanticdesktop/nfo#Folder'}},
                             'description': 'Folders can be used to store '
                                            'information elements related to a '
                                            'Thing or Class. This property can be '
                                            'used to connect a Class or Thing to '
                                            'existing Folders. Implementations can '
                                            'suggest annotations for documents '
                                            'stored inside these folders or  '
                                            'suggest the folder for new documents '
                                            'related to the Thing or Class.',
                             'domain': 'ClassOrThing',
                             'domain_of': ['ClassOrThing'],
                             'exact_mappings': ['legacy_pimo:hasFolder'],
                             'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                             'in_subset': ['core_model'],
                             'multivalued': True,
                             'name': 'hasFolder',
                             'range': 'Resource',
                             'required': False,
                             'slot_uri': 'pimo:hasFolder',
                             'title': 'has folder'},
               'hasGlobalNamespace': {'description': 'The global namespace of this '
                                                     'user using the semdesk uri '
                                                     'scheme, based on the Global '
                                                     'Identifier of the user. '
                                                     'Example '
                                                     'semdesk://bob@example.com/things/. '
                                                     'See '
                                                     'http://dev.nepomuk.semanticdesktop.org/repos/trunk/doc/2008_09_semdeskurischeme/index.html',
                                      'domain': 'PersonalInformationModel',
                                      'domain_of': ['PersonalInformationModel'],
                                      'exact_mappings': ['legacy_pimo:hasGlobalNamespace'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                      'in_subset': ['core_model'],
                                      'multivalued': True,
                                      'name': 'hasGlobalNamespace',
                                      'range': 'string',
                                      'required': False,
                                      'slot_uri': 'pimo:hasGlobalNamespace',
                                      'title': 'global namespace'},
               'hasLocalNamespace': {'description': 'The local namespace of this '
                                                    'user using the semdesk uri '
                                                    'scheme, based on the Local '
                                                    'Identifier of the user. '
                                                    'Example '
                                                    'semdesk://bob@/things/. See '
                                                    'http://dev.nepomuk.semanticdesktop.org/repos/trunk/doc/2008_09_semdeskurischeme/index.html',
                                     'domain': 'PersonalInformationModel',
                                     'domain_of': ['PersonalInformationModel'],
                                     'exact_mappings': ['legacy_pimo:hasLocalNamespace'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                     'in_subset': ['core_model'],
                                     'multivalued': True,
                                     'name': 'hasLocalNamespace',
                                     'range': 'string',
                                     'required': False,
                                     'slot_uri': 'pimo:hasLocalNamespace',
                                     'title': 'local namespace'},
               'hasLocation': {'description': 'The subject thing is currently '
                                              'located at the object location.',
                               'domain': 'Locatable',
                               'domain_of': ['Locatable'],
                               'exact_mappings': ['legacy_pimo:hasLocation'],
                               'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                               'in_subset': ['places'],
                               'inverse': 'isLocationOf',
                               'is_a': 'isRelated',
                               'multivalued': False,
                               'name': 'hasLocation',
                               'range': 'Location',
                               'required': False,
                               'slot_uri': 'pimo:hasLocation',
                               'title': 'has location'},
               'hasOrganizationMember': {'description': 'The subject organization '
                                                        'has the object person or '
                                                        'organization (Agent) as a '
                                                        'member.',
                                         'domain': 'Organization',
                                         'domain_of': ['Organization'],
                                         'exact_mappings': ['legacy_pimo:hasOrganizationMember'],
                                         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                         'in_subset': ['people_and_organisations'],
                                         'inverse': 'isOrganizationMemberOf',
                                         'is_a': 'hasPart',
                                         'multivalued': True,
                                         'name': 'hasOrganizationMember',
                                         'range': 'Agent',
                                         'required': False,
                                         'slot_uri': 'pimo:hasOrganizationMember',
                                         'title': 'organization has member'},
               'hasOtherConceptualization': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                                             'value': 'http://www.w3.org/2000/01/rdf-schema#Class'},
                                                             'range_term': {'tag': 'range_term',
                                                                            'value': 'http://www.w3.org/2000/01/rdf-schema#Class'}},
                                             'broad_mappings': ['http://www.w3.org/2000/01/rdf-schema#subClassOf'],
                                             'description': 'Short: '
                                                            'hasOtherRepresentation '
                                                            'points from a Class '
                                                            'in your PIMO to a '
                                                            'class in a domain '
                                                            'ontology that '
                                                            'represents the same '
                                                            'class. Longer: '
                                                            'hasOtherConceptualization '
                                                            'means that a class of '
                                                            'real world objects O '
                                                            'represented by a '
                                                            'concept C1 in the '
                                                            'ontology has '
                                                            'additional '
                                                            'conceptualizations '
                                                            '(as classes C2-Cn in '
                                                            'different domain '
                                                            'ontologies).\n'
                                                            'This means: IF (O_i '
                                                            'is conceptialized by '
                                                            'C_j in Ontology_k) '
                                                            'AND (O_l is '
                                                            'conceptialized by C_m '
                                                            'in Ontology_n) THEN '
                                                            '(O_i and O_l is the '
                                                            'same set of '
                                                            'objects).\n'
                                                            'hasOtherConceptualization '
                                                            'is an transitive '
                                                            'relation, but not '
                                                            'equivalent (not '
                                                            'symmetric nor '
                                                            'reflexive).',
                                             'exact_mappings': ['legacy_pimo:hasOtherConceptualization'],
                                             'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                             'in_subset': ['core_model'],
                                             'is_a': 'occurrence',
                                             'multivalued': True,
                                             'name': 'hasOtherConceptualization',
                                             'range': 'Resource',
                                             'required': False,
                                             'slot_uri': 'pimo:hasOtherConceptualization',
                                             'title': 'has other conceptualization',
                                             'transitive': True},
               'hasOtherRepresentation': {'description': 'hasOtherRepresentation '
                                                         'points from a Thing in '
                                                         'your PIMO to a thing in '
                                                         'an ontology that '
                                                         'represents the same real '
                                                         'world thing. \n'
                                                         'This means that the real '
                                                         'world object O '
                                                         'represented by an '
                                                         'instance I1 has '
                                                         'additional '
                                                         'representations (as '
                                                         'instances I2-In of '
                                                         'different '
                                                         'conceptualizations).\n'
                                                         'This means: IF (I_i '
                                                         'represents O_j in '
                                                         'Ontology_k) AND (I_m '
                                                         'represents O_n in '
                                                         'Ontology_o) THEN (O_n '
                                                         'and O_j are the same '
                                                         'object).\n'
                                                         'hasOtherRepresentation '
                                                         'is a transitive '
                                                         'relation, but not '
                                                         'equivalent (not '
                                                         'symmetric nor '
                                                         'reflexive).\n'
                                                         '\n'
                                                         'For example, the URI of '
                                                         'a  foaf:Person '
                                                         'representation published '
                                                         'on the web is a '
                                                         'hasOtherRepresentation '
                                                         'for the person. This '
                                                         'property is inverse '
                                                         'functional, two Things '
                                                         'from two information '
                                                         'models having the same '
                                                         'hasOtherRepresentation '
                                                         'are considered to be '
                                                         'representations of the '
                                                         'same entity from the '
                                                         'real world.\n'
                                                         '\n'
                                                         'TODO: rename this to '
                                                         'subjectIndicatorRef to '
                                                         'resemble topic maps '
                                                         'ideas?',
                                          'domain': 'Thing',
                                          'domain_of': ['Thing'],
                                          'exact_mappings': ['legacy_pimo:hasOtherRepresentation'],
                                          'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                          'in_subset': ['core_model'],
                                          'is_a': 'occurrence',
                                          'multivalued': True,
                                          'name': 'hasOtherRepresentation',
                                          'range': 'Resource',
                                          'required': False,
                                          'slot_uri': 'pimo:hasOtherRepresentation',
                                          'title': 'has other representation',
                                          'transitive': True},
               'hasOtherSlot': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                                'value': 'http://www.w3.org/1999/02/22-rdf-syntax-ns#Property'},
                                                'range_term': {'tag': 'range_term',
                                                               'value': 'http://www.w3.org/1999/02/22-rdf-syntax-ns#Property '
                                                                        'http://www.w3.org/2000/01/rdf-schema#Resource'}},
                                'broad_mappings': ['http://www.w3.org/2000/01/rdf-schema#subPropertyOf'],
                                'description': 'hasOtherSlot points from a clot  '
                                               'in your PIMO to a slot in a domain '
                                               'ontology that represents the same '
                                               'connection idea.',
                                'exact_mappings': ['legacy_pimo:hasOtherSlot'],
                                'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                'in_subset': ['core_model'],
                                'multivalued': True,
                                'name': 'hasOtherSlot',
                                'range': 'Resource',
                                'required': False,
                                'slot_uri': 'pimo:hasOtherSlot',
                                'title': 'represented by other slot',
                                'transitive': True},
               'hasPart': {'description': 'The object is part of the subject. Like '
                                          'a page is part of a book or an engine '
                                          'is part of a car. You can make '
                                          'sub-properties of this to reflect more '
                                          'detailed relations. The semantics of '
                                          'this relations is the same as '
                                          'skos:narrowerPartitive',
                           'domain': 'Thing',
                           'domain_of': ['Thing'],
                           'exact_mappings': ['legacy_pimo:hasPart'],
                           'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                           'in_subset': ['core_model'],
                           'inverse': 'partOf',
                           'is_a': 'objectProperty',
                           'multivalued': True,
                           'name': 'hasPart',
                           'range': 'Thing',
                           'required': False,
                           'slot_uri': 'pimo:hasPart',
                           'title': 'has part'},
               'hasRootTopic': {'description': 'The root topics of this '
                                               "PersonalInformationModel's topic "
                                               'hierarchy. Every topic that has no '
                                               'pimo:superTopic is a root topic. '
                                               'Semantically equivalent to '
                                               'skos:hasTopConcept.',
                                'domain': 'PersonalInformationModel',
                                'domain_of': ['PersonalInformationModel'],
                                'exact_mappings': ['legacy_pimo:hasRootTopic'],
                                'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                'in_subset': ['core_model'],
                                'multivalued': True,
                                'name': 'hasRootTopic',
                                'range': 'Topic',
                                'required': False,
                                'slot_uri': 'pimo:hasRootTopic',
                                'title': 'root topic'},
               'hasTag': {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#hasTag'],
                          'description': "The subject's contents describes the "
                                         'object. Or the subject can be seen as '
                                         'belonging to the thing described by the '
                                         'object.  Similar semantics as '
                                         'skos:subject.',
                          'domain': 'Thing',
                          'domain_of': ['Thing'],
                          'exact_mappings': ['legacy_pimo:hasTag'],
                          'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                          'in_subset': ['core_model'],
                          'inverse': 'isTagFor',
                          'is_a': 'objectProperty',
                          'multivalued': True,
                          'name': 'hasTag',
                          'range': 'Tag',
                          'required': False,
                          'slot_uri': 'pimo:hasTag',
                          'title': 'has tag'},
               'isDefinedBy': {'description': 'Each element in a PIMO must be '
                                              'connected to the PIMO, to be able '
                                              'to track multiple PIMOs in a '
                                              'distributed scenario. Also, this is '
                                              'the way to find the user that this '
                                              'Thing belongs to.',
                               'domain': 'ClassOrThingOrPropertyOrAssociation',
                               'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
                               'exact_mappings': ['legacy_pimo:isDefinedBy'],
                               'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                               'in_subset': ['core_model'],
                               'multivalued': False,
                               'name': 'isDefinedBy',
                               'range': 'PersonalInformationModel',
                               'required': True,
                               'slot_uri': 'pimo:isDefinedBy',
                               'title': 'is defined by'},
               'isLocationOf': {'description': 'The subject location is the '
                                               'current location of the object.',
                                'domain': 'Location',
                                'domain_of': ['Location'],
                                'exact_mappings': ['legacy_pimo:isLocationOf'],
                                'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                'in_subset': ['places'],
                                'inverse': 'hasLocation',
                                'is_a': 'isRelated',
                                'multivalued': True,
                                'name': 'isLocationOf',
                                'range': 'Thing',
                                'required': False,
                                'slot_uri': 'pimo:isLocationOf',
                                'title': 'is location of'},
               'isOrganizationMemberOf': {'description': 'The subject person or '
                                                         'organozation (Agent) is '
                                                         'member of the object '
                                                         'organization.',
                                          'domain': 'Agent',
                                          'domain_of': ['Agent'],
                                          'exact_mappings': ['legacy_pimo:isOrganizationMemberOf'],
                                          'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                          'in_subset': ['people_and_organisations'],
                                          'inverse': 'hasOrganizationMember',
                                          'is_a': 'partOf',
                                          'multivalued': True,
                                          'name': 'isOrganizationMemberOf',
                                          'range': 'Organization',
                                          'required': False,
                                          'slot_uri': 'pimo:isOrganizationMemberOf',
                                          'title': 'is member of organization'},
               'isRelated': {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isRelated'],
                             'description': 'The thing is related to the other '
                                            'thing. Similar in meaning to '
                                            'skos:related. Symmetric but not '
                                            'transitive.',
                             'domain': 'Thing',
                             'domain_of': ['Thing'],
                             'exact_mappings': ['legacy_pimo:isRelated'],
                             'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                             'in_subset': ['core_model'],
                             'inverse': 'isRelated',
                             'is_a': 'objectProperty',
                             'multivalued': True,
                             'name': 'isRelated',
                             'range': 'Thing',
                             'required': False,
                             'slot_uri': 'pimo:isRelated',
                             'title': 'is related'},
               'isTagFor': {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isTagFor'],
                            'description': 'This thing is described further in the '
                                           'object thing. Similar  semantics as '
                                           'skos:isSubjectOf.',
                            'domain': 'Tag',
                            'domain_of': ['Tag'],
                            'exact_mappings': ['legacy_pimo:isTagFor'],
                            'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                            'in_subset': ['organising'],
                            'inverse': 'hasTag',
                            'is_a': 'objectProperty',
                            'multivalued': True,
                            'name': 'isTagFor',
                            'range': 'Thing',
                            'required': False,
                            'slot_uri': 'pimo:isTagFor',
                            'title': 'is tag for'},
               'isWriteable': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                   'value': 'false'}},
                               'description': 'Defines if this information model '
                                              'can be modified by the user of the '
                                              'system. This is usually false for '
                                              'imported ontologies and true for '
                                              "the user's own "
                                              'PersonalInformationModel.',
                               'exact_mappings': ['legacy_pimo:isWriteable'],
                               'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                               'in_subset': ['core_model'],
                               'multivalued': True,
                               'name': 'isWriteable',
                               'range': 'string',
                               'required': False,
                               'slot_uri': 'pimo:isWriteable',
                               'title': 'is writeable'},
               'jabberId': {'description': 'Jabber-ID of the user. Used to '
                                           'communicate amongst peers in the '
                                           'social scenario of the semantic '
                                           'desktop. Use the xmpp node identifier '
                                           'as specified by RFC3920, see '
                                           'http://www.xmpp.org/specs/rfc3920.html#addressing-node. '
                                           'The format is the same as e-mail '
                                           'addresses: username@hostname.',
                            'domain': 'Person',
                            'domain_of': ['Person'],
                            'exact_mappings': ['legacy_pimo:jabberId'],
                            'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                            'in_subset': ['people_and_organisations'],
                            'multivalued': False,
                            'name': 'jabberId',
                            'range': 'string',
                            'required': False,
                            'slot_uri': 'pimo:jabberId',
                            'title': 'jabber ID of the user'},
               'locatedWithin': {'description': 'The subject location is contained '
                                                'within the object location. For '
                                                'example, a room is located within '
                                                'a building or a city is located '
                                                'within a country.',
                                 'domain': 'Location',
                                 'domain_of': ['Location'],
                                 'exact_mappings': ['legacy_pimo:locatedWithin'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                 'in_subset': ['places'],
                                 'inverse': 'containsLocation',
                                 'is_a': 'partOf',
                                 'multivalued': True,
                                 'name': 'locatedWithin',
                                 'range': 'Location',
                                 'required': False,
                                 'slot_uri': 'pimo:locatedWithin',
                                 'title': 'located within'},
               'objectProperty': {'description': 'The object of statements is '
                                                 'another Thing. Users should be '
                                                 'able to edit statements defined '
                                                 'with this property. Abstract '
                                                 'super-property.',
                                  'domain': 'Thing',
                                  'domain_of': ['Thing'],
                                  'exact_mappings': ['legacy_pimo:objectProperty'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                  'in_subset': ['core_model'],
                                  'multivalued': True,
                                  'name': 'objectProperty',
                                  'range': 'Thing',
                                  'required': False,
                                  'slot_uri': 'pimo:objectProperty',
                                  'title': 'object property'},
               'occurrence': {'description': 'The subject Thing is represented '
                                             'also in the object resource. All '
                                             'facts added to the object resource '
                                             'are valid for the subject thing. The '
                                             'subject is the canonical '
                                             'represtation of the object. In '
                                             'particual, this implies when '
                                             '(?object ?p ?v) -> (?subject ?p ?v) '
                                             'and (?s ?p ?object) -> (?s ?p '
                                             '?subject). The class of the object '
                                             'is not defined, but should be '
                                             'compatible with the class of the '
                                             'subject. Occurrence relations can be '
                                             'inferred through same identifiers or '
                                             'referencingOccurrence relations.',
                              'domain': 'Thing',
                              'domain_of': ['Thing'],
                              'exact_mappings': ['legacy_pimo:occurrence'],
                              'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                              'in_subset': ['core_model'],
                              'multivalued': True,
                              'name': 'occurrence',
                              'range': 'Resource',
                              'required': False,
                              'slot_uri': 'pimo:occurrence',
                              'title': 'occurrence'},
               'organization': {'description': 'relation to the organization in an '
                                               'OrganizationMember association.',
                                'domain': 'OrganizationMember',
                                'domain_of': ['OrganizationMember'],
                                'exact_mappings': ['legacy_pimo:organization'],
                                'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                'in_subset': ['people_and_organisations'],
                                'is_a': 'associationMember',
                                'multivalued': True,
                                'name': 'organization',
                                'range': 'Organization',
                                'required': False,
                                'slot_uri': 'pimo:organization',
                                'title': 'organization'},
               'partOf': {'description': 'This is part of the object. Like a page '
                                         'is part of a book or an engine is part '
                                         'of a car. You can make sub-properties of '
                                         'this to reflect more detailed relations.',
                          'domain': 'Thing',
                          'domain_of': ['Thing'],
                          'exact_mappings': ['legacy_pimo:partOf'],
                          'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                          'in_subset': ['core_model'],
                          'inverse': 'hasPart',
                          'is_a': 'objectProperty',
                          'multivalued': True,
                          'name': 'partOf',
                          'range': 'Thing',
                          'required': False,
                          'slot_uri': 'pimo:partOf',
                          'title': 'part of'},
               'referencingOccurrence': {'annotations': {'range_term': {'tag': 'range_term',
                                                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
                                         'description': 'The subject thing is '
                                                        'described in the object '
                                                        'document. Ideally, the '
                                                        'document is public and '
                                                        'its primary topic is the '
                                                        'thing. Although this '
                                                        'property is not '
                                                        'inverse-functional '
                                                        '(because the Occurrences '
                                                        'are not canonical '
                                                        'elements of a formal '
                                                        'ontology) this property '
                                                        'allows to use public '
                                                        'documents, such as '
                                                        'wikipedia pages, as '
                                                        'indicators identity.  The '
                                                        'more formal '
                                                        'hasOtherRepresentation '
                                                        'property can be used when '
                                                        'an ontology about the '
                                                        'subject exists.',
                                         'domain': 'Thing',
                                         'domain_of': ['Thing'],
                                         'exact_mappings': ['legacy_pimo:referencingOccurrence'],
                                         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                         'in_subset': ['core_model'],
                                         'multivalued': True,
                                         'name': 'referencingOccurrence',
                                         'range': 'Resource',
                                         'required': False,
                                         'slot_uri': 'pimo:referencingOccurrence',
                                         'title': 'referencing occurrence'},
               'roleContext': {'description': 'The context where the role-holder '
                                              'impersonates this role. For '
                                              'example, the company where a person '
                                              'is employed.',
                               'domain': 'PersonRole',
                               'domain_of': ['PersonRole'],
                               'exact_mappings': ['legacy_pimo:roleContext'],
                               'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                               'in_subset': ['people_and_organisations'],
                               'is_a': 'associationMember',
                               'multivalued': True,
                               'name': 'roleContext',
                               'range': 'Thing',
                               'required': False,
                               'slot_uri': 'pimo:roleContext',
                               'title': 'role context'},
               'roleHolder': {'description': 'the person taking the role',
                              'domain': 'PersonRole',
                              'domain_of': ['PersonRole'],
                              'exact_mappings': ['legacy_pimo:roleHolder'],
                              'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                              'in_subset': ['people_and_organisations'],
                              'is_a': 'associationMember',
                              'multivalued': True,
                              'name': 'roleHolder',
                              'range': 'Person',
                              'required': False,
                              'slot_uri': 'pimo:roleHolder',
                              'title': 'role holder'},
               'subTopic': {'description': 'The object topic is more specific in '
                                           'meaning than the subject topic. '
                                           'Transitive. Similar in meaning to '
                                           'skos:narrower',
                            'domain': 'Topic',
                            'domain_of': ['Topic'],
                            'exact_mappings': ['legacy_pimo:subTopic'],
                            'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                            'in_subset': ['organising'],
                            'inverse': 'superTopic',
                            'is_a': 'hasPart',
                            'mixins': ['objectProperty'],
                            'multivalued': True,
                            'name': 'subTopic',
                            'range': 'Topic',
                            'required': False,
                            'slot_uri': 'pimo:subTopic',
                            'title': 'sub topic',
                            'transitive': True},
               'superTopic': {'description': 'The object topic is more general in '
                                             'meaning than the subject topic. '
                                             'Transitive. Similar to skos:broader.',
                              'domain': 'Topic',
                              'domain_of': ['Topic'],
                              'exact_mappings': ['legacy_pimo:superTopic'],
                              'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                              'in_subset': ['organising'],
                              'inverse': 'subTopic',
                              'is_a': 'objectProperty',
                              'mixins': ['partOf'],
                              'multivalued': True,
                              'name': 'superTopic',
                              'range': 'Topic',
                              'required': False,
                              'slot_uri': 'pimo:superTopic',
                              'title': 'broader topic',
                              'transitive': True},
               'tagLabel': {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#personalIdentifier',
                                               'https://w3id.org/semanticdesktop/nao#prefLabel'],
                            'description': 'The unique label of the tag. The label '
                                           'must be unique within the scope of one '
                                           'PersonalInformationModel. It is '
                                           'required and a subproperty of '
                                           'nao:prefLabel. It clarifies the use of '
                                           'nao:personalIdentifier by restricting '
                                           'the scope to tags. Semantically '
                                           'equivalent to skos:prefLabel, where '
                                           'uniqueness of labels is also '
                                           'recommended.',
                            'domain': 'Tag',
                            'domain_of': ['Tag'],
                            'exact_mappings': ['legacy_pimo:tagLabel'],
                            'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                            'in_subset': ['organising'],
                            'multivalued': False,
                            'name': 'tagLabel',
                            'range': 'string',
                            'required': True,
                            'slot_uri': 'pimo:tagLabel',
                            'title': 'tag label'},
               'taskDueTime': {'description': 'when is this task due? Represented '
                                              'in ISO 8601, example: '
                                              '2003-11-22T17:00:00',
                               'domain': 'Task',
                               'domain_of': ['Task'],
                               'exact_mappings': ['legacy_pimo:taskDueTime'],
                               'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                               'in_subset': ['events_and_work'],
                               'is_a': 'datatypeProperty',
                               'multivalued': False,
                               'name': 'taskDueTime',
                               'range': 'datetime',
                               'required': False,
                               'slot_uri': 'pimo:taskDueTime',
                               'title': 'task due time'},
               'wikiText': {'description': 'A wiki-like free-text description of a '
                                           'Thing or a Class. The text can be '
                                           'formatted using a limited set of HTML '
                                           'elements and can contain links to '
                                           'other Things. The format is described '
                                           'in detail in the WIF specification '
                                           '(http://semanticweb.org/wiki/Wiki_Interchange_Format).',
                            'domain': 'ClassOrThing',
                            'domain_of': ['ClassOrThing'],
                            'exact_mappings': ['legacy_pimo:wikiText'],
                            'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                            'in_subset': ['core_model'],
                            'multivalued': False,
                            'name': 'wikiText',
                            'range': 'string',
                            'required': False,
                            'slot_uri': 'pimo:wikiText',
                            'title': 'wiki text'}},
     'source': 'https://sources.debian.org/data/main/s/shared-desktop-ontologies/0.11.0-1/pimo/pimo.trig.in',
     'source_file': 'src/semanticdesktop/schema/pimo.yaml',
     'subsets': {'core_model': {'description': 'The base classes of the model, and '
                                               'the slots of Thing and of the '
                                               'model itself.',
                                'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                'name': 'core_model',
                                'title': 'Core model'},
                 'documents': {'description': 'Documents and their media types.',
                               'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                               'name': 'documents',
                               'title': 'Documents'},
                 'events_and_work': {'description': 'Events, meetings, projects '
                                                    'and tasks.',
                                     'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                     'name': 'events_and_work',
                                     'title': 'Events and work'},
                 'organising': {'description': 'Tags, topics and collections.',
                                'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                'name': 'organising',
                                'title': 'Organising'},
                 'people_and_organisations': {'description': 'Agents, people and '
                                                             'organisations, and '
                                                             'their roles.',
                                              'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                                              'name': 'people_and_organisations',
                                              'title': 'People and organisations'},
                 'places': {'description': 'Locations and things that have a '
                                           'location.',
                            'from_schema': 'https://w3id.org/semanticdesktop/pimo',
                            'name': 'places',
                            'title': 'Places'}},
     'title': 'PIMO vocabulary',
     'version': '0.2.1'} )

class ClassRoleEnum(str, Enum):
    """
    Individuals of the class ClassRole.
    """
    AbstractClass = "AbstractClass"
    """
    The source gives no description.
    """
    ConcreteClass = "ConcreteClass"
    """
    The source gives no description.
    """


class GraphViewEnum(str, Enum):
    """
    Individuals of the class GraphView.
    """
    FullPimoView = "FullPimoView"
    """
    The source gives no description.
    """
    GroundingClosure = "GroundingClosure"
    """
    The source gives no description.
    """
    InferOccurrences = "InferOccurrences"
    """
    The source gives no description.
    """
    OccurrenceClosure = "OccurrenceClosure"
    """
    The source gives no description.
    """


class RuleViewSpecificationEnum(str, Enum):
    """
    Individuals of the class RuleViewSpecification.
    """
    RuleViewSpecificationGroundingClosure = "RuleViewSpecificationGroundingClosure"
    """
    The source gives no description.
    """
    RuleViewSpecificationInferOccurrences = "RuleViewSpecificationInferOccurrences"
    """
    The source gives no description.
    """
    RuleViewSpecificationOccurrenceClosure = "RuleViewSpecificationOccurrenceClosure"
    """
    The source gives no description.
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


class ClassOrThingOrPropertyOrAssociation(Resource):
    """
    Superclass of resources that can be generated by the user.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'annotations': {'classRole': {'tag': 'classRole',
                                       'value': 'http://www.semanticdesktop.org/ontologies/2007/11/01/pimo#AbstractClass'},
                         'role': {'tag': 'role', 'value': 'abstract'}},
         'class_uri': 'pimo:ClassOrThingOrPropertyOrAssociation',
         'description': 'Superclass of resources that can be generated by the user.',
         'exact_mappings': ['legacy_pimo:ClassOrThingOrPropertyOrAssociation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'Resource',
         'name': 'ClassOrThingOrPropertyOrAssociation',
         'slots': ['isDefinedBy'],
         'title': 'ClassOrThingOrPropertyOrAssociation'})

    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'ClassOrThingOrPropertyOrAssociation',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'ClassOrThingOrPropertyOrAssociation',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Association(ClassOrThingOrPropertyOrAssociation):
    """
    An association between two or more pimo-things. This is used to model n-ary relations and metadata about relations. For example, the asociation of a person being organizational member is only effectual within a period of time (after the person joined the organization and before the person left the organization). There can be multiple periods of time when associations are valid.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'pimo:Association',
         'description': 'An association between two or more pimo-things. This is used '
                        'to model n-ary relations and metadata about relations. For '
                        'example, the asociation of a person being organizational '
                        'member is only effectual within a period of time (after the '
                        'person joined the organization and before the person left the '
                        'organization). There can be multiple periods of time when '
                        'associations are valid.',
         'exact_mappings': ['legacy_pimo:Association'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'ClassOrThingOrPropertyOrAssociation',
         'name': 'Association',
         'slots': ['associationEffectual', 'associationMember'],
         'title': 'Association'})

    associationEffectual: Optional[list[str]] = Field(default=None, title="association effectual during", description="""During which time is this association effective? If omitted, the association is always effective. Start time and end-time may be left open, an open start time indicates that the fact is unknown, an open end-time indicates that the end-date is either unknown or the association has not ended.
There can be multiple effectual periods.""", json_schema_extra = { "linkml_meta": {'description': 'During which time is this association effective? If omitted, '
                        'the association is always effective. Start time and end-time '
                        'may be left open, an open start time indicates that the fact '
                        'is unknown, an open end-time indicates that the end-date is '
                        'either unknown or the association has not ended.\n'
                        'There can be multiple effectual periods.',
         'domain': 'Association',
         'domain_of': ['Association'],
         'exact_mappings': ['legacy_pimo:associationEffectual'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'associationEffectual',
         'owner': 'Association',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:associationEffectual',
         'title': 'association effectual during'} })
    associationMember: Optional[list[str]] = Field(default=None, title="association member", description="""An super-property of all roles that an entity can have in an association. Member is the generic role of a thing in an association. Association subclasses should define sub-properties of this property. Associations can have Things as""", json_schema_extra = { "linkml_meta": {'description': 'An super-property of all roles that an entity can have in an '
                        'association. Member is the generic role of a thing in an '
                        'association. Association subclasses should define '
                        'sub-properties of this property. Associations can have Things '
                        'as',
         'domain': 'Association',
         'domain_of': ['Association'],
         'exact_mappings': ['legacy_pimo:associationMember'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'associationMember',
         'owner': 'Association',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:associationMember',
         'title': 'association member'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'Association',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Association',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class ClassOrThing(ClassOrThingOrPropertyOrAssociation):
    """
    Superclass of class and thing. To add properties to both class and thing.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'annotations': {'classRole': {'tag': 'classRole',
                                       'value': 'http://www.semanticdesktop.org/ontologies/2007/11/01/pimo#AbstractClass'},
                         'role': {'tag': 'role', 'value': 'abstract'}},
         'class_uri': 'pimo:ClassOrThing',
         'description': 'Superclass of class and thing. To add properties to both '
                        'class and thing.',
         'exact_mappings': ['legacy_pimo:ClassOrThing'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'ClassOrThingOrPropertyOrAssociation',
         'name': 'ClassOrThing',
         'slots': ['hasFolder', 'wikiText'],
         'title': 'ClassOrThing'})

    hasFolder: Optional[list[str]] = Field(default=None, title="has folder", description="""Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or  suggest the folder for new documents related to the Thing or Class.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nfo#Folder'}},
         'description': 'Folders can be used to store information elements related to '
                        'a Thing or Class. This property can be used to connect a '
                        'Class or Thing to existing Folders. Implementations can '
                        'suggest annotations for documents stored inside these folders '
                        'or  suggest the folder for new documents related to the Thing '
                        'or Class.',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:hasFolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasFolder',
         'owner': 'ClassOrThing',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasFolder',
         'title': 'has folder'} })
    wikiText: Optional[str] = Field(default=None, title="wiki text", description="""A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format).""", json_schema_extra = { "linkml_meta": {'description': 'A wiki-like free-text description of a Thing or a Class. The '
                        'text can be formatted using a limited set of HTML elements '
                        'and can contain links to other Things. The format is '
                        'described in detail in the WIF specification '
                        '(http://semanticweb.org/wiki/Wiki_Interchange_Format).',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:wikiText'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'wikiText',
         'owner': 'ClassOrThing',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:wikiText',
         'title': 'wiki text'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'ClassOrThing',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'ClassOrThing',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class ClassRole(Resource):
    """
    Roles of classes in PIMO: concrete instances are Abstract and Concrete.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'pimo:ClassRole',
         'description': 'Roles of classes in PIMO: concrete instances are Abstract and '
                        'Concrete.',
         'exact_mappings': ['legacy_pimo:ClassRole'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'Resource',
         'name': 'ClassRole',
         'title': 'ClassRole'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'ClassRole',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class PersonRole(Association):
    """
    A person takes a certain role in a given context. The role can be that of \"a mentor or another person\" or \"giving a talk at a meeting\", etc.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'pimo:PersonRole',
         'description': 'A person takes a certain role in a given context. The role '
                        'can be that of "a mentor or another person" or "giving a talk '
                        'at a meeting", etc.',
         'exact_mappings': ['legacy_pimo:PersonRole'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['people_and_organisations'],
         'is_a': 'Association',
         'name': 'PersonRole',
         'slots': ['roleContext', 'roleHolder'],
         'title': 'Role of Person'})

    roleContext: Optional[list[str]] = Field(default=None, title="role context", description="""The context where the role-holder impersonates this role. For example, the company where a person is employed.""", json_schema_extra = { "linkml_meta": {'description': 'The context where the role-holder impersonates this role. For '
                        'example, the company where a person is employed.',
         'domain': 'PersonRole',
         'domain_of': ['PersonRole'],
         'exact_mappings': ['legacy_pimo:roleContext'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['people_and_organisations'],
         'is_a': 'associationMember',
         'multivalued': True,
         'name': 'roleContext',
         'owner': 'PersonRole',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:roleContext',
         'title': 'role context'} })
    roleHolder: Optional[list[str]] = Field(default=None, title="role holder", description="""the person taking the role""", json_schema_extra = { "linkml_meta": {'description': 'the person taking the role',
         'domain': 'PersonRole',
         'domain_of': ['PersonRole'],
         'exact_mappings': ['legacy_pimo:roleHolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['people_and_organisations'],
         'is_a': 'associationMember',
         'multivalued': True,
         'name': 'roleHolder',
         'owner': 'PersonRole',
         'range': 'Person',
         'required': False,
         'slot_uri': 'pimo:roleHolder',
         'title': 'role holder'} })
    associationEffectual: Optional[list[str]] = Field(default=None, title="association effectual during", description="""During which time is this association effective? If omitted, the association is always effective. Start time and end-time may be left open, an open start time indicates that the fact is unknown, an open end-time indicates that the end-date is either unknown or the association has not ended.
There can be multiple effectual periods.""", json_schema_extra = { "linkml_meta": {'description': 'During which time is this association effective? If omitted, '
                        'the association is always effective. Start time and end-time '
                        'may be left open, an open start time indicates that the fact '
                        'is unknown, an open end-time indicates that the end-date is '
                        'either unknown or the association has not ended.\n'
                        'There can be multiple effectual periods.',
         'domain': 'Association',
         'domain_of': ['Association'],
         'exact_mappings': ['legacy_pimo:associationEffectual'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'associationEffectual',
         'owner': 'PersonRole',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:associationEffectual',
         'title': 'association effectual during'} })
    associationMember: Optional[list[str]] = Field(default=None, title="association member", description="""An super-property of all roles that an entity can have in an association. Member is the generic role of a thing in an association. Association subclasses should define sub-properties of this property. Associations can have Things as""", json_schema_extra = { "linkml_meta": {'description': 'An super-property of all roles that an entity can have in an '
                        'association. Member is the generic role of a thing in an '
                        'association. Association subclasses should define '
                        'sub-properties of this property. Associations can have Things '
                        'as',
         'domain': 'Association',
         'domain_of': ['Association'],
         'exact_mappings': ['legacy_pimo:associationMember'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'associationMember',
         'owner': 'PersonRole',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:associationMember',
         'title': 'association member'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'PersonRole',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'PersonRole',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Attendee(PersonRole):
    """
    The role of someone attending a social event.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'pimo:Attendee',
         'description': 'The role of someone attending a social event.',
         'exact_mappings': ['legacy_pimo:Attendee'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['people_and_organisations'],
         'is_a': 'PersonRole',
         'name': 'Attendee',
         'slots': ['attendingMeeting'],
         'title': 'Attendee'})

    attendingMeeting: Optional[list[str]] = Field(default=None, title="attending meeting", description="""the attended meeting""", json_schema_extra = { "linkml_meta": {'description': 'the attended meeting',
         'domain': 'Attendee',
         'domain_of': ['Attendee'],
         'exact_mappings': ['legacy_pimo:attendingMeeting'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['people_and_organisations'],
         'is_a': 'roleContext',
         'multivalued': True,
         'name': 'attendingMeeting',
         'owner': 'Attendee',
         'range': 'SocialEvent',
         'required': False,
         'slot_uri': 'pimo:attendingMeeting',
         'title': 'attending meeting'} })
    roleContext: Optional[list[str]] = Field(default=None, title="role context", description="""The context where the role-holder impersonates this role. For example, the company where a person is employed.""", json_schema_extra = { "linkml_meta": {'description': 'The context where the role-holder impersonates this role. For '
                        'example, the company where a person is employed.',
         'domain': 'PersonRole',
         'domain_of': ['PersonRole'],
         'exact_mappings': ['legacy_pimo:roleContext'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['people_and_organisations'],
         'is_a': 'associationMember',
         'multivalued': True,
         'name': 'roleContext',
         'owner': 'Attendee',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:roleContext',
         'title': 'role context'} })
    roleHolder: Optional[list[str]] = Field(default=None, title="role holder", description="""the person taking the role""", json_schema_extra = { "linkml_meta": {'description': 'the person taking the role',
         'domain': 'PersonRole',
         'domain_of': ['PersonRole'],
         'exact_mappings': ['legacy_pimo:roleHolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['people_and_organisations'],
         'is_a': 'associationMember',
         'multivalued': True,
         'name': 'roleHolder',
         'owner': 'Attendee',
         'range': 'Person',
         'required': False,
         'slot_uri': 'pimo:roleHolder',
         'title': 'role holder'} })
    associationEffectual: Optional[list[str]] = Field(default=None, title="association effectual during", description="""During which time is this association effective? If omitted, the association is always effective. Start time and end-time may be left open, an open start time indicates that the fact is unknown, an open end-time indicates that the end-date is either unknown or the association has not ended.
There can be multiple effectual periods.""", json_schema_extra = { "linkml_meta": {'description': 'During which time is this association effective? If omitted, '
                        'the association is always effective. Start time and end-time '
                        'may be left open, an open start time indicates that the fact '
                        'is unknown, an open end-time indicates that the end-date is '
                        'either unknown or the association has not ended.\n'
                        'There can be multiple effectual periods.',
         'domain': 'Association',
         'domain_of': ['Association'],
         'exact_mappings': ['legacy_pimo:associationEffectual'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'associationEffectual',
         'owner': 'Attendee',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:associationEffectual',
         'title': 'association effectual during'} })
    associationMember: Optional[list[str]] = Field(default=None, title="association member", description="""An super-property of all roles that an entity can have in an association. Member is the generic role of a thing in an association. Association subclasses should define sub-properties of this property. Associations can have Things as""", json_schema_extra = { "linkml_meta": {'description': 'An super-property of all roles that an entity can have in an '
                        'association. Member is the generic role of a thing in an '
                        'association. Association subclasses should define '
                        'sub-properties of this property. Associations can have Things '
                        'as',
         'domain': 'Association',
         'domain_of': ['Association'],
         'exact_mappings': ['legacy_pimo:associationMember'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'associationMember',
         'owner': 'Attendee',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:associationMember',
         'title': 'association member'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'Attendee',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Attendee',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class OrganizationMember(PersonRole):
    """
    The role of one or multiple persons being a member in one or multiple organizations. Use pimo:organization and pimo:roleHolder to link to the organizations and persons.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'pimo:OrganizationMember',
         'description': 'The role of one or multiple persons being a member in one or '
                        'multiple organizations. Use pimo:organization and '
                        'pimo:roleHolder to link to the organizations and persons.',
         'exact_mappings': ['legacy_pimo:OrganizationMember'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['people_and_organisations'],
         'is_a': 'PersonRole',
         'name': 'OrganizationMember',
         'slots': ['organization'],
         'title': 'Member'})

    organization: Optional[list[str]] = Field(default=None, title="organization", description="""relation to the organization in an OrganizationMember association.""", json_schema_extra = { "linkml_meta": {'description': 'relation to the organization in an OrganizationMember '
                        'association.',
         'domain': 'OrganizationMember',
         'domain_of': ['OrganizationMember'],
         'exact_mappings': ['legacy_pimo:organization'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['people_and_organisations'],
         'is_a': 'associationMember',
         'multivalued': True,
         'name': 'organization',
         'owner': 'OrganizationMember',
         'range': 'Organization',
         'required': False,
         'slot_uri': 'pimo:organization',
         'title': 'organization'} })
    roleContext: Optional[list[str]] = Field(default=None, title="role context", description="""The context where the role-holder impersonates this role. For example, the company where a person is employed.""", json_schema_extra = { "linkml_meta": {'description': 'The context where the role-holder impersonates this role. For '
                        'example, the company where a person is employed.',
         'domain': 'PersonRole',
         'domain_of': ['PersonRole'],
         'exact_mappings': ['legacy_pimo:roleContext'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['people_and_organisations'],
         'is_a': 'associationMember',
         'multivalued': True,
         'name': 'roleContext',
         'owner': 'OrganizationMember',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:roleContext',
         'title': 'role context'} })
    roleHolder: Optional[list[str]] = Field(default=None, title="role holder", description="""the person taking the role""", json_schema_extra = { "linkml_meta": {'description': 'the person taking the role',
         'domain': 'PersonRole',
         'domain_of': ['PersonRole'],
         'exact_mappings': ['legacy_pimo:roleHolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['people_and_organisations'],
         'is_a': 'associationMember',
         'multivalued': True,
         'name': 'roleHolder',
         'owner': 'OrganizationMember',
         'range': 'Person',
         'required': False,
         'slot_uri': 'pimo:roleHolder',
         'title': 'role holder'} })
    associationEffectual: Optional[list[str]] = Field(default=None, title="association effectual during", description="""During which time is this association effective? If omitted, the association is always effective. Start time and end-time may be left open, an open start time indicates that the fact is unknown, an open end-time indicates that the end-date is either unknown or the association has not ended.
There can be multiple effectual periods.""", json_schema_extra = { "linkml_meta": {'description': 'During which time is this association effective? If omitted, '
                        'the association is always effective. Start time and end-time '
                        'may be left open, an open start time indicates that the fact '
                        'is unknown, an open end-time indicates that the end-date is '
                        'either unknown or the association has not ended.\n'
                        'There can be multiple effectual periods.',
         'domain': 'Association',
         'domain_of': ['Association'],
         'exact_mappings': ['legacy_pimo:associationEffectual'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'associationEffectual',
         'owner': 'OrganizationMember',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:associationEffectual',
         'title': 'association effectual during'} })
    associationMember: Optional[list[str]] = Field(default=None, title="association member", description="""An super-property of all roles that an entity can have in an association. Member is the generic role of a thing in an association. Association subclasses should define sub-properties of this property. Associations can have Things as""", json_schema_extra = { "linkml_meta": {'description': 'An super-property of all roles that an entity can have in an '
                        'association. Member is the generic role of a thing in an '
                        'association. Association subclasses should define '
                        'sub-properties of this property. Associations can have Things '
                        'as',
         'domain': 'Association',
         'domain_of': ['Association'],
         'exact_mappings': ['legacy_pimo:associationMember'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'associationMember',
         'owner': 'OrganizationMember',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:associationMember',
         'title': 'association member'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'OrganizationMember',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'OrganizationMember',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class PersonalInformationModel(Resource):
    """
    A Personal Information Model (PIMO) of a user. Represents the sum of all information from the personal knowledge workspace (in literature also referred to as Personal Space of Information (PSI)) which a user needs for Personal Information Management (PIM).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nrl#KnowledgeBase'],
         'class_uri': 'pimo:PersonalInformationModel',
         'description': 'A Personal Information Model (PIMO) of a user. Represents the '
                        'sum of all information from the personal knowledge workspace '
                        '(in literature also referred to as Personal Space of '
                        'Information (PSI)) which a user needs for Personal '
                        'Information Management (PIM).',
         'exact_mappings': ['legacy_pimo:PersonalInformationModel'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'Resource',
         'name': 'PersonalInformationModel',
         'slots': ['creator',
                   'hasGlobalNamespace',
                   'hasLocalNamespace',
                   'hasRootTopic'],
         'title': 'Personal Information Model'})

    creator: str = Field(default=..., title="creator", description="""The creator of the Personal Information Model. A subproperty of NAO:creator. The human being whose mental models are represented in the PIMO. Range is an Agent.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#creator'],
         'description': 'The creator of the Personal Information Model. A subproperty '
                        'of NAO:creator. The human being whose mental models are '
                        'represented in the PIMO. Range is an Agent.',
         'domain': 'PersonalInformationModel',
         'domain_of': ['PersonalInformationModel'],
         'exact_mappings': ['legacy_pimo:creator'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'createdPimo',
         'multivalued': False,
         'name': 'creator',
         'owner': 'PersonalInformationModel',
         'range': 'Agent',
         'required': True,
         'slot_uri': 'pimo:creator',
         'title': 'creator'} })
    hasGlobalNamespace: Optional[list[str]] = Field(default=None, title="global namespace", description="""The global namespace of this user using the semdesk uri scheme, based on the Global Identifier of the user. Example semdesk://bob@example.com/things/. See http://dev.nepomuk.semanticdesktop.org/repos/trunk/doc/2008_09_semdeskurischeme/index.html""", json_schema_extra = { "linkml_meta": {'description': 'The global namespace of this user using the semdesk uri '
                        'scheme, based on the Global Identifier of the user. Example '
                        'semdesk://bob@example.com/things/. See '
                        'http://dev.nepomuk.semanticdesktop.org/repos/trunk/doc/2008_09_semdeskurischeme/index.html',
         'domain': 'PersonalInformationModel',
         'domain_of': ['PersonalInformationModel'],
         'exact_mappings': ['legacy_pimo:hasGlobalNamespace'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasGlobalNamespace',
         'owner': 'PersonalInformationModel',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:hasGlobalNamespace',
         'title': 'global namespace'} })
    hasLocalNamespace: Optional[list[str]] = Field(default=None, title="local namespace", description="""The local namespace of this user using the semdesk uri scheme, based on the Local Identifier of the user. Example semdesk://bob@/things/. See http://dev.nepomuk.semanticdesktop.org/repos/trunk/doc/2008_09_semdeskurischeme/index.html""", json_schema_extra = { "linkml_meta": {'description': 'The local namespace of this user using the semdesk uri '
                        'scheme, based on the Local Identifier of the user. Example '
                        'semdesk://bob@/things/. See '
                        'http://dev.nepomuk.semanticdesktop.org/repos/trunk/doc/2008_09_semdeskurischeme/index.html',
         'domain': 'PersonalInformationModel',
         'domain_of': ['PersonalInformationModel'],
         'exact_mappings': ['legacy_pimo:hasLocalNamespace'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasLocalNamespace',
         'owner': 'PersonalInformationModel',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:hasLocalNamespace',
         'title': 'local namespace'} })
    hasRootTopic: Optional[list[str]] = Field(default=None, title="root topic", description="""The root topics of this PersonalInformationModel's topic hierarchy. Every topic that has no pimo:superTopic is a root topic. Semantically equivalent to skos:hasTopConcept.""", json_schema_extra = { "linkml_meta": {'description': "The root topics of this PersonalInformationModel's topic "
                        'hierarchy. Every topic that has no pimo:superTopic is a root '
                        'topic. Semantically equivalent to skos:hasTopConcept.',
         'domain': 'PersonalInformationModel',
         'domain_of': ['PersonalInformationModel'],
         'exact_mappings': ['legacy_pimo:hasRootTopic'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasRootTopic',
         'owner': 'PersonalInformationModel',
         'range': 'Topic',
         'required': False,
         'slot_uri': 'pimo:hasRootTopic',
         'title': 'root topic'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'PersonalInformationModel',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Thing(ClassOrThing):
    """
    Entities that are in the direct attention of the user when doing knowledge work.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'pimo:Thing',
         'description': 'Entities that are in the direct attention of the user when '
                        'doing knowledge work.',
         'exact_mappings': ['legacy_pimo:Thing'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'ClassOrThing',
         'name': 'Thing',
         'slots': ['datatypeProperty',
                   'groundingOccurrence',
                   'hasDeprecatedRepresentation',
                   'hasOtherRepresentation',
                   'hasPart',
                   'hasTag',
                   'isRelated',
                   'objectProperty',
                   'occurrence',
                   'partOf',
                   'referencingOccurrence'],
         'title': 'Thing'})

    datatypeProperty: Optional[list[str]] = Field(default=None, title="datatype property", description="""The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'description': 'The object of statements is a literal, resource, or datatype '
                        'value describing the subject thing. Users should be able to '
                        'edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:datatypeProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'datatypeProperty',
         'owner': 'Thing',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:datatypeProperty',
         'title': 'datatype property'} })
    groundingOccurrence: Optional[list[str]] = Field(default=None, title="grounding occurrence", description="""The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing,  one InformationElement can be the groundingOccurrence of only one Thing.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
         'description': 'The subject Thing represents the entity that is described in '
                        'the object InformationElement. The subject Thing is the '
                        'canonical, unique representation in the personal information '
                        'model for the entity described in the object. Multiple '
                        'InformationElements can be the grounding occurrence of the '
                        'same Thing,  one InformationElement can be the '
                        'groundingOccurrence of only one Thing.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:groundingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'groundingOccurrence',
         'owner': 'Thing',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:groundingOccurrence',
         'title': 'grounding occurrence'} })
    hasDeprecatedRepresentation: Optional[list[str]] = Field(default=None, title="has deprecated representation", description="""The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing was represented previously using the object '
                        'resource. This indicates that the object resource was a '
                        'duplicate representation of the subject and merged with the '
                        'subject. Implementations can use this property to resolve '
                        'dangling links in distributed system. When encountering '
                        'resources that are deprecated representations of a Thing, '
                        'they should be replaced with the Thing. The range is not '
                        'declared as we assume all knowledge about the object is gone, '
                        'including its rdf:type.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasDeprecatedRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasDeprecatedRepresentation',
         'owner': 'Thing',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasDeprecatedRepresentation',
         'title': 'has deprecated representation'} })
    hasOtherRepresentation: Optional[list[str]] = Field(default=None, title="has other representation", description="""hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. 
This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations).
This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object).
hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive).

For example, the URI of a  foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world.

TODO: rename this to subjectIndicatorRef to resemble topic maps ideas?""", json_schema_extra = { "linkml_meta": {'description': 'hasOtherRepresentation points from a Thing in your PIMO to a '
                        'thing in an ontology that represents the same real world '
                        'thing. \n'
                        'This means that the real world object O represented by an '
                        'instance I1 has additional representations (as instances '
                        'I2-In of different conceptualizations).\n'
                        'This means: IF (I_i represents O_j in Ontology_k) AND (I_m '
                        'represents O_n in Ontology_o) THEN (O_n and O_j are the same '
                        'object).\n'
                        'hasOtherRepresentation is a transitive relation, but not '
                        'equivalent (not symmetric nor reflexive).\n'
                        '\n'
                        'For example, the URI of a  foaf:Person representation '
                        'published on the web is a hasOtherRepresentation for the '
                        'person. This property is inverse functional, two Things from '
                        'two information models having the same hasOtherRepresentation '
                        'are considered to be representations of the same entity from '
                        'the real world.\n'
                        '\n'
                        'TODO: rename this to subjectIndicatorRef to resemble topic '
                        'maps ideas?',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasOtherRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'hasOtherRepresentation',
         'owner': 'Thing',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasOtherRepresentation',
         'title': 'has other representation',
         'transitive': True} })
    hasPart: Optional[list[str]] = Field(default=None, title="has part", description="""The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive""", json_schema_extra = { "linkml_meta": {'description': 'The object is part of the subject. Like a page is part of a '
                        'book or an engine is part of a car. You can make '
                        'sub-properties of this to reflect more detailed relations. '
                        'The semantics of this relations is the same as '
                        'skos:narrowerPartitive',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasPart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'partOf',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasPart',
         'owner': 'Thing',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:hasPart',
         'title': 'has part'} })
    hasTag: Optional[list[str]] = Field(default=None, title="has tag", description="""The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object.  Similar semantics as skos:subject.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#hasTag'],
         'description': "The subject's contents describes the object. Or the subject "
                        'can be seen as belonging to the thing described by the '
                        'object.  Similar semantics as skos:subject.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasTag'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isTagFor',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasTag',
         'owner': 'Thing',
         'range': 'Tag',
         'required': False,
         'slot_uri': 'pimo:hasTag',
         'title': 'has tag'} })
    isRelated: Optional[list[str]] = Field(default=None, title="is related", description="""The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isRelated'],
         'description': 'The thing is related to the other thing. Similar in meaning '
                        'to skos:related. Symmetric but not transitive.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:isRelated'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isRelated',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'isRelated',
         'owner': 'Thing',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isRelated',
         'title': 'is related'} })
    objectProperty: Optional[list[str]] = Field(default=None, title="object property", description="""The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'description': 'The object of statements is another Thing. Users should be '
                        'able to edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:objectProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'objectProperty',
         'owner': 'Thing',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:objectProperty',
         'title': 'object property'} })
    occurrence: Optional[list[str]] = Field(default=None, title="occurrence", description="""The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing is represented also in the object resource. '
                        'All facts added to the object resource are valid for the '
                        'subject thing. The subject is the canonical represtation of '
                        'the object. In particual, this implies when (?object ?p ?v) '
                        '-> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). '
                        'The class of the object is not defined, but should be '
                        'compatible with the class of the subject. Occurrence '
                        'relations can be inferred through same identifiers or '
                        'referencingOccurrence relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:occurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'occurrence',
         'owner': 'Thing',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:occurrence',
         'title': 'occurrence'} })
    partOf: Optional[list[str]] = Field(default=None, title="part of", description="""This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations.""", json_schema_extra = { "linkml_meta": {'description': 'This is part of the object. Like a page is part of a book or '
                        'an engine is part of a car. You can make sub-properties of '
                        'this to reflect more detailed relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:partOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'hasPart',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'partOf',
         'owner': 'Thing',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:partOf',
         'title': 'part of'} })
    referencingOccurrence: Optional[list[str]] = Field(default=None, title="referencing occurrence", description="""The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity.  The more formal hasOtherRepresentation property can be used when an ontology about the subject exists.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'The subject thing is described in the object document. '
                        'Ideally, the document is public and its primary topic is the '
                        'thing. Although this property is not inverse-functional '
                        '(because the Occurrences are not canonical elements of a '
                        'formal ontology) this property allows to use public '
                        'documents, such as wikipedia pages, as indicators identity.  '
                        'The more formal hasOtherRepresentation property can be used '
                        'when an ontology about the subject exists.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:referencingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'referencingOccurrence',
         'owner': 'Thing',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:referencingOccurrence',
         'title': 'referencing occurrence'} })
    hasFolder: Optional[list[str]] = Field(default=None, title="has folder", description="""Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or  suggest the folder for new documents related to the Thing or Class.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nfo#Folder'}},
         'description': 'Folders can be used to store information elements related to '
                        'a Thing or Class. This property can be used to connect a '
                        'Class or Thing to existing Folders. Implementations can '
                        'suggest annotations for documents stored inside these folders '
                        'or  suggest the folder for new documents related to the Thing '
                        'or Class.',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:hasFolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasFolder',
         'owner': 'Thing',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasFolder',
         'title': 'has folder'} })
    wikiText: Optional[str] = Field(default=None, title="wiki text", description="""A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format).""", json_schema_extra = { "linkml_meta": {'description': 'A wiki-like free-text description of a Thing or a Class. The '
                        'text can be formatted using a limited set of HTML elements '
                        'and can contain links to other Things. The format is '
                        'described in detail in the WIF specification '
                        '(http://semanticweb.org/wiki/Wiki_Interchange_Format).',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:wikiText'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'wikiText',
         'owner': 'Thing',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:wikiText',
         'title': 'wiki text'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'Thing',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Thing',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Agent(Thing):
    """
    An agent (eg. person, group, software or physical artifact). The Agent class is the class of agents; things that do stuff. A well known sub-class is Person, representing people. Other kinds of agents include Organization and Group.
    (inspired by FOAF).
    Agent is not a subclass of NAO:Party.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'annotations': {'classRole': {'tag': 'classRole',
                                       'value': 'http://www.semanticdesktop.org/ontologies/2007/11/01/pimo#AbstractClass'},
                         'role': {'tag': 'role', 'value': 'abstract'}},
         'class_uri': 'pimo:Agent',
         'description': 'An agent (eg. person, group, software or physical artifact). '
                        'The Agent class is the class of agents; things that do stuff. '
                        'A well known sub-class is Person, representing people. Other '
                        'kinds of agents include Organization and Group.\n'
                        '(inspired by FOAF).\n'
                        'Agent is not a subclass of NAO:Party.',
         'exact_mappings': ['legacy_pimo:Agent'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['people_and_organisations'],
         'is_a': 'Thing',
         'name': 'Agent',
         'slots': ['createdPimo', 'isOrganizationMemberOf'],
         'title': 'Agent'})

    createdPimo: Optional[list[str]] = Field(default=None, title="created Pimo", description="""The creator of the Personal Information Model. The human being whose mental models are represented in the PIMO.""", json_schema_extra = { "linkml_meta": {'description': 'The creator of the Personal Information Model. The human '
                        'being whose mental models are represented in the PIMO.',
         'domain': 'Agent',
         'domain_of': ['Agent'],
         'exact_mappings': ['legacy_pimo:createdPimo'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['people_and_organisations'],
         'inverse': 'creator',
         'multivalued': True,
         'name': 'createdPimo',
         'owner': 'Agent',
         'range': 'PersonalInformationModel',
         'required': False,
         'slot_uri': 'pimo:createdPimo',
         'title': 'created Pimo'} })
    isOrganizationMemberOf: Optional[list[str]] = Field(default=None, title="is member of organization", description="""The subject person or organozation (Agent) is member of the object organization.""", json_schema_extra = { "linkml_meta": {'description': 'The subject person or organozation (Agent) is member of the '
                        'object organization.',
         'domain': 'Agent',
         'domain_of': ['Agent'],
         'exact_mappings': ['legacy_pimo:isOrganizationMemberOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['people_and_organisations'],
         'inverse': 'hasOrganizationMember',
         'is_a': 'partOf',
         'multivalued': True,
         'name': 'isOrganizationMemberOf',
         'owner': 'Agent',
         'range': 'Organization',
         'required': False,
         'slot_uri': 'pimo:isOrganizationMemberOf',
         'title': 'is member of organization'} })
    datatypeProperty: Optional[list[str]] = Field(default=None, title="datatype property", description="""The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'description': 'The object of statements is a literal, resource, or datatype '
                        'value describing the subject thing. Users should be able to '
                        'edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:datatypeProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'datatypeProperty',
         'owner': 'Agent',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:datatypeProperty',
         'title': 'datatype property'} })
    groundingOccurrence: Optional[list[str]] = Field(default=None, title="grounding occurrence", description="""The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing,  one InformationElement can be the groundingOccurrence of only one Thing.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
         'description': 'The subject Thing represents the entity that is described in '
                        'the object InformationElement. The subject Thing is the '
                        'canonical, unique representation in the personal information '
                        'model for the entity described in the object. Multiple '
                        'InformationElements can be the grounding occurrence of the '
                        'same Thing,  one InformationElement can be the '
                        'groundingOccurrence of only one Thing.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:groundingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'groundingOccurrence',
         'owner': 'Agent',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:groundingOccurrence',
         'title': 'grounding occurrence'} })
    hasDeprecatedRepresentation: Optional[list[str]] = Field(default=None, title="has deprecated representation", description="""The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing was represented previously using the object '
                        'resource. This indicates that the object resource was a '
                        'duplicate representation of the subject and merged with the '
                        'subject. Implementations can use this property to resolve '
                        'dangling links in distributed system. When encountering '
                        'resources that are deprecated representations of a Thing, '
                        'they should be replaced with the Thing. The range is not '
                        'declared as we assume all knowledge about the object is gone, '
                        'including its rdf:type.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasDeprecatedRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasDeprecatedRepresentation',
         'owner': 'Agent',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasDeprecatedRepresentation',
         'title': 'has deprecated representation'} })
    hasOtherRepresentation: Optional[list[str]] = Field(default=None, title="has other representation", description="""hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. 
This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations).
This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object).
hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive).

For example, the URI of a  foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world.

TODO: rename this to subjectIndicatorRef to resemble topic maps ideas?""", json_schema_extra = { "linkml_meta": {'description': 'hasOtherRepresentation points from a Thing in your PIMO to a '
                        'thing in an ontology that represents the same real world '
                        'thing. \n'
                        'This means that the real world object O represented by an '
                        'instance I1 has additional representations (as instances '
                        'I2-In of different conceptualizations).\n'
                        'This means: IF (I_i represents O_j in Ontology_k) AND (I_m '
                        'represents O_n in Ontology_o) THEN (O_n and O_j are the same '
                        'object).\n'
                        'hasOtherRepresentation is a transitive relation, but not '
                        'equivalent (not symmetric nor reflexive).\n'
                        '\n'
                        'For example, the URI of a  foaf:Person representation '
                        'published on the web is a hasOtherRepresentation for the '
                        'person. This property is inverse functional, two Things from '
                        'two information models having the same hasOtherRepresentation '
                        'are considered to be representations of the same entity from '
                        'the real world.\n'
                        '\n'
                        'TODO: rename this to subjectIndicatorRef to resemble topic '
                        'maps ideas?',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasOtherRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'hasOtherRepresentation',
         'owner': 'Agent',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasOtherRepresentation',
         'title': 'has other representation',
         'transitive': True} })
    hasPart: Optional[list[str]] = Field(default=None, title="has part", description="""The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive""", json_schema_extra = { "linkml_meta": {'description': 'The object is part of the subject. Like a page is part of a '
                        'book or an engine is part of a car. You can make '
                        'sub-properties of this to reflect more detailed relations. '
                        'The semantics of this relations is the same as '
                        'skos:narrowerPartitive',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasPart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'partOf',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasPart',
         'owner': 'Agent',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:hasPart',
         'title': 'has part'} })
    hasTag: Optional[list[str]] = Field(default=None, title="has tag", description="""The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object.  Similar semantics as skos:subject.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#hasTag'],
         'description': "The subject's contents describes the object. Or the subject "
                        'can be seen as belonging to the thing described by the '
                        'object.  Similar semantics as skos:subject.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasTag'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isTagFor',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasTag',
         'owner': 'Agent',
         'range': 'Tag',
         'required': False,
         'slot_uri': 'pimo:hasTag',
         'title': 'has tag'} })
    isRelated: Optional[list[str]] = Field(default=None, title="is related", description="""The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isRelated'],
         'description': 'The thing is related to the other thing. Similar in meaning '
                        'to skos:related. Symmetric but not transitive.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:isRelated'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isRelated',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'isRelated',
         'owner': 'Agent',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isRelated',
         'title': 'is related'} })
    objectProperty: Optional[list[str]] = Field(default=None, title="object property", description="""The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'description': 'The object of statements is another Thing. Users should be '
                        'able to edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:objectProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'objectProperty',
         'owner': 'Agent',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:objectProperty',
         'title': 'object property'} })
    occurrence: Optional[list[str]] = Field(default=None, title="occurrence", description="""The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing is represented also in the object resource. '
                        'All facts added to the object resource are valid for the '
                        'subject thing. The subject is the canonical represtation of '
                        'the object. In particual, this implies when (?object ?p ?v) '
                        '-> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). '
                        'The class of the object is not defined, but should be '
                        'compatible with the class of the subject. Occurrence '
                        'relations can be inferred through same identifiers or '
                        'referencingOccurrence relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:occurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'occurrence',
         'owner': 'Agent',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:occurrence',
         'title': 'occurrence'} })
    partOf: Optional[list[str]] = Field(default=None, title="part of", description="""This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations.""", json_schema_extra = { "linkml_meta": {'description': 'This is part of the object. Like a page is part of a book or '
                        'an engine is part of a car. You can make sub-properties of '
                        'this to reflect more detailed relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:partOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'hasPart',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'partOf',
         'owner': 'Agent',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:partOf',
         'title': 'part of'} })
    referencingOccurrence: Optional[list[str]] = Field(default=None, title="referencing occurrence", description="""The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity.  The more formal hasOtherRepresentation property can be used when an ontology about the subject exists.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'The subject thing is described in the object document. '
                        'Ideally, the document is public and its primary topic is the '
                        'thing. Although this property is not inverse-functional '
                        '(because the Occurrences are not canonical elements of a '
                        'formal ontology) this property allows to use public '
                        'documents, such as wikipedia pages, as indicators identity.  '
                        'The more formal hasOtherRepresentation property can be used '
                        'when an ontology about the subject exists.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:referencingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'referencingOccurrence',
         'owner': 'Agent',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:referencingOccurrence',
         'title': 'referencing occurrence'} })
    hasFolder: Optional[list[str]] = Field(default=None, title="has folder", description="""Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or  suggest the folder for new documents related to the Thing or Class.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nfo#Folder'}},
         'description': 'Folders can be used to store information elements related to '
                        'a Thing or Class. This property can be used to connect a '
                        'Class or Thing to existing Folders. Implementations can '
                        'suggest annotations for documents stored inside these folders '
                        'or  suggest the folder for new documents related to the Thing '
                        'or Class.',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:hasFolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasFolder',
         'owner': 'Agent',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasFolder',
         'title': 'has folder'} })
    wikiText: Optional[str] = Field(default=None, title="wiki text", description="""A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format).""", json_schema_extra = { "linkml_meta": {'description': 'A wiki-like free-text description of a Thing or a Class. The '
                        'text can be formatted using a limited set of HTML elements '
                        'and can contain links to other Things. The format is '
                        'described in detail in the WIF specification '
                        '(http://semanticweb.org/wiki/Wiki_Interchange_Format).',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:wikiText'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'wikiText',
         'owner': 'Agent',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:wikiText',
         'title': 'wiki text'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'Agent',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Agent',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Collection(Thing):
    """
    A collection of Things, independent of their class. The items in the collection share a common property. Which property may be modelled explicitly or mentioned in the description of the Collection. The requirement of explicit modelling the semantic meaning of the collection is not mandatory, as collections can be created ad-hoc. Implizit modelling can be applied by the system by learning the properties. For example, a Collection of \"Coworkers\" could be defined as that all elements must be of class \"Person\" and have an attribute \"work for the same Organization as the user\". Further standards can be used to model these attributes.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'pimo:Collection',
         'description': 'A collection of Things, independent of their class. The items '
                        'in the collection share a common property. Which property may '
                        'be modelled explicitly or mentioned in the description of the '
                        'Collection. The requirement of explicit modelling the '
                        'semantic meaning of the collection is not mandatory, as '
                        'collections can be created ad-hoc. Implizit modelling can be '
                        'applied by the system by learning the properties. For '
                        'example, a Collection of "Coworkers" could be defined as that '
                        'all elements must be of class "Person" and have an attribute '
                        '"work for the same Organization as the user". Further '
                        'standards can be used to model these attributes.',
         'exact_mappings': ['legacy_pimo:Collection'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['organising'],
         'is_a': 'Thing',
         'name': 'Collection',
         'title': 'Collection'})

    datatypeProperty: Optional[list[str]] = Field(default=None, title="datatype property", description="""The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'description': 'The object of statements is a literal, resource, or datatype '
                        'value describing the subject thing. Users should be able to '
                        'edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:datatypeProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'datatypeProperty',
         'owner': 'Collection',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:datatypeProperty',
         'title': 'datatype property'} })
    groundingOccurrence: Optional[list[str]] = Field(default=None, title="grounding occurrence", description="""The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing,  one InformationElement can be the groundingOccurrence of only one Thing.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
         'description': 'The subject Thing represents the entity that is described in '
                        'the object InformationElement. The subject Thing is the '
                        'canonical, unique representation in the personal information '
                        'model for the entity described in the object. Multiple '
                        'InformationElements can be the grounding occurrence of the '
                        'same Thing,  one InformationElement can be the '
                        'groundingOccurrence of only one Thing.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:groundingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'groundingOccurrence',
         'owner': 'Collection',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:groundingOccurrence',
         'title': 'grounding occurrence'} })
    hasDeprecatedRepresentation: Optional[list[str]] = Field(default=None, title="has deprecated representation", description="""The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing was represented previously using the object '
                        'resource. This indicates that the object resource was a '
                        'duplicate representation of the subject and merged with the '
                        'subject. Implementations can use this property to resolve '
                        'dangling links in distributed system. When encountering '
                        'resources that are deprecated representations of a Thing, '
                        'they should be replaced with the Thing. The range is not '
                        'declared as we assume all knowledge about the object is gone, '
                        'including its rdf:type.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasDeprecatedRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasDeprecatedRepresentation',
         'owner': 'Collection',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasDeprecatedRepresentation',
         'title': 'has deprecated representation'} })
    hasOtherRepresentation: Optional[list[str]] = Field(default=None, title="has other representation", description="""hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. 
This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations).
This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object).
hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive).

For example, the URI of a  foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world.

TODO: rename this to subjectIndicatorRef to resemble topic maps ideas?""", json_schema_extra = { "linkml_meta": {'description': 'hasOtherRepresentation points from a Thing in your PIMO to a '
                        'thing in an ontology that represents the same real world '
                        'thing. \n'
                        'This means that the real world object O represented by an '
                        'instance I1 has additional representations (as instances '
                        'I2-In of different conceptualizations).\n'
                        'This means: IF (I_i represents O_j in Ontology_k) AND (I_m '
                        'represents O_n in Ontology_o) THEN (O_n and O_j are the same '
                        'object).\n'
                        'hasOtherRepresentation is a transitive relation, but not '
                        'equivalent (not symmetric nor reflexive).\n'
                        '\n'
                        'For example, the URI of a  foaf:Person representation '
                        'published on the web is a hasOtherRepresentation for the '
                        'person. This property is inverse functional, two Things from '
                        'two information models having the same hasOtherRepresentation '
                        'are considered to be representations of the same entity from '
                        'the real world.\n'
                        '\n'
                        'TODO: rename this to subjectIndicatorRef to resemble topic '
                        'maps ideas?',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasOtherRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'hasOtherRepresentation',
         'owner': 'Collection',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasOtherRepresentation',
         'title': 'has other representation',
         'transitive': True} })
    hasPart: Optional[list[str]] = Field(default=None, title="has part", description="""The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive""", json_schema_extra = { "linkml_meta": {'description': 'The object is part of the subject. Like a page is part of a '
                        'book or an engine is part of a car. You can make '
                        'sub-properties of this to reflect more detailed relations. '
                        'The semantics of this relations is the same as '
                        'skos:narrowerPartitive',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasPart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'partOf',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasPart',
         'owner': 'Collection',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:hasPart',
         'title': 'has part'} })
    hasTag: Optional[list[str]] = Field(default=None, title="has tag", description="""The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object.  Similar semantics as skos:subject.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#hasTag'],
         'description': "The subject's contents describes the object. Or the subject "
                        'can be seen as belonging to the thing described by the '
                        'object.  Similar semantics as skos:subject.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasTag'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isTagFor',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasTag',
         'owner': 'Collection',
         'range': 'Tag',
         'required': False,
         'slot_uri': 'pimo:hasTag',
         'title': 'has tag'} })
    isRelated: Optional[list[str]] = Field(default=None, title="is related", description="""The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isRelated'],
         'description': 'The thing is related to the other thing. Similar in meaning '
                        'to skos:related. Symmetric but not transitive.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:isRelated'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isRelated',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'isRelated',
         'owner': 'Collection',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isRelated',
         'title': 'is related'} })
    objectProperty: Optional[list[str]] = Field(default=None, title="object property", description="""The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'description': 'The object of statements is another Thing. Users should be '
                        'able to edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:objectProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'objectProperty',
         'owner': 'Collection',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:objectProperty',
         'title': 'object property'} })
    occurrence: Optional[list[str]] = Field(default=None, title="occurrence", description="""The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing is represented also in the object resource. '
                        'All facts added to the object resource are valid for the '
                        'subject thing. The subject is the canonical represtation of '
                        'the object. In particual, this implies when (?object ?p ?v) '
                        '-> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). '
                        'The class of the object is not defined, but should be '
                        'compatible with the class of the subject. Occurrence '
                        'relations can be inferred through same identifiers or '
                        'referencingOccurrence relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:occurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'occurrence',
         'owner': 'Collection',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:occurrence',
         'title': 'occurrence'} })
    partOf: Optional[list[str]] = Field(default=None, title="part of", description="""This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations.""", json_schema_extra = { "linkml_meta": {'description': 'This is part of the object. Like a page is part of a book or '
                        'an engine is part of a car. You can make sub-properties of '
                        'this to reflect more detailed relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:partOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'hasPart',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'partOf',
         'owner': 'Collection',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:partOf',
         'title': 'part of'} })
    referencingOccurrence: Optional[list[str]] = Field(default=None, title="referencing occurrence", description="""The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity.  The more formal hasOtherRepresentation property can be used when an ontology about the subject exists.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'The subject thing is described in the object document. '
                        'Ideally, the document is public and its primary topic is the '
                        'thing. Although this property is not inverse-functional '
                        '(because the Occurrences are not canonical elements of a '
                        'formal ontology) this property allows to use public '
                        'documents, such as wikipedia pages, as indicators identity.  '
                        'The more formal hasOtherRepresentation property can be used '
                        'when an ontology about the subject exists.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:referencingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'referencingOccurrence',
         'owner': 'Collection',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:referencingOccurrence',
         'title': 'referencing occurrence'} })
    hasFolder: Optional[list[str]] = Field(default=None, title="has folder", description="""Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or  suggest the folder for new documents related to the Thing or Class.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nfo#Folder'}},
         'description': 'Folders can be used to store information elements related to '
                        'a Thing or Class. This property can be used to connect a '
                        'Class or Thing to existing Folders. Implementations can '
                        'suggest annotations for documents stored inside these folders '
                        'or  suggest the folder for new documents related to the Thing '
                        'or Class.',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:hasFolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasFolder',
         'owner': 'Collection',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasFolder',
         'title': 'has folder'} })
    wikiText: Optional[str] = Field(default=None, title="wiki text", description="""A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format).""", json_schema_extra = { "linkml_meta": {'description': 'A wiki-like free-text description of a Thing or a Class. The '
                        'text can be formatted using a limited set of HTML elements '
                        'and can contain links to other Things. The format is '
                        'described in detail in the WIF specification '
                        '(http://semanticweb.org/wiki/Wiki_Interchange_Format).',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:wikiText'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'wikiText',
         'owner': 'Collection',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:wikiText',
         'title': 'wiki text'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'Collection',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Collection',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Locatable(Thing):
    """
    Things that can be at a location. Abstract class, use it as a superclass of things that can be placed in physical space.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'annotations': {'classRole': {'tag': 'classRole',
                                       'value': 'http://www.semanticdesktop.org/ontologies/2007/11/01/pimo#AbstractClass'},
                         'role': {'tag': 'role', 'value': 'abstract'}},
         'class_uri': 'pimo:Locatable',
         'description': 'Things that can be at a location. Abstract class, use it as a '
                        'superclass of things that can be placed in physical space.',
         'exact_mappings': ['legacy_pimo:Locatable'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'is_a': 'Thing',
         'name': 'Locatable',
         'slots': ['hasLocation'],
         'title': 'Locatable'})

    hasLocation: Optional[list[str]] = Field(default=None, title="has location", description="""The subject thing is currently located at the object location.""", json_schema_extra = { "linkml_meta": {'description': 'The subject thing is currently located at the object '
                        'location.',
         'domain': 'Locatable',
         'domain_of': ['Locatable'],
         'exact_mappings': ['legacy_pimo:hasLocation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'inverse': 'isLocationOf',
         'is_a': 'isRelated',
         'multivalued': True,
         'name': 'hasLocation',
         'owner': 'Locatable',
         'range': 'Location',
         'required': False,
         'slot_uri': 'pimo:hasLocation',
         'title': 'has location'} })
    datatypeProperty: Optional[list[str]] = Field(default=None, title="datatype property", description="""The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'description': 'The object of statements is a literal, resource, or datatype '
                        'value describing the subject thing. Users should be able to '
                        'edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:datatypeProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'datatypeProperty',
         'owner': 'Locatable',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:datatypeProperty',
         'title': 'datatype property'} })
    groundingOccurrence: Optional[list[str]] = Field(default=None, title="grounding occurrence", description="""The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing,  one InformationElement can be the groundingOccurrence of only one Thing.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
         'description': 'The subject Thing represents the entity that is described in '
                        'the object InformationElement. The subject Thing is the '
                        'canonical, unique representation in the personal information '
                        'model for the entity described in the object. Multiple '
                        'InformationElements can be the grounding occurrence of the '
                        'same Thing,  one InformationElement can be the '
                        'groundingOccurrence of only one Thing.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:groundingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'groundingOccurrence',
         'owner': 'Locatable',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:groundingOccurrence',
         'title': 'grounding occurrence'} })
    hasDeprecatedRepresentation: Optional[list[str]] = Field(default=None, title="has deprecated representation", description="""The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing was represented previously using the object '
                        'resource. This indicates that the object resource was a '
                        'duplicate representation of the subject and merged with the '
                        'subject. Implementations can use this property to resolve '
                        'dangling links in distributed system. When encountering '
                        'resources that are deprecated representations of a Thing, '
                        'they should be replaced with the Thing. The range is not '
                        'declared as we assume all knowledge about the object is gone, '
                        'including its rdf:type.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasDeprecatedRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasDeprecatedRepresentation',
         'owner': 'Locatable',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasDeprecatedRepresentation',
         'title': 'has deprecated representation'} })
    hasOtherRepresentation: Optional[list[str]] = Field(default=None, title="has other representation", description="""hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. 
This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations).
This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object).
hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive).

For example, the URI of a  foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world.

TODO: rename this to subjectIndicatorRef to resemble topic maps ideas?""", json_schema_extra = { "linkml_meta": {'description': 'hasOtherRepresentation points from a Thing in your PIMO to a '
                        'thing in an ontology that represents the same real world '
                        'thing. \n'
                        'This means that the real world object O represented by an '
                        'instance I1 has additional representations (as instances '
                        'I2-In of different conceptualizations).\n'
                        'This means: IF (I_i represents O_j in Ontology_k) AND (I_m '
                        'represents O_n in Ontology_o) THEN (O_n and O_j are the same '
                        'object).\n'
                        'hasOtherRepresentation is a transitive relation, but not '
                        'equivalent (not symmetric nor reflexive).\n'
                        '\n'
                        'For example, the URI of a  foaf:Person representation '
                        'published on the web is a hasOtherRepresentation for the '
                        'person. This property is inverse functional, two Things from '
                        'two information models having the same hasOtherRepresentation '
                        'are considered to be representations of the same entity from '
                        'the real world.\n'
                        '\n'
                        'TODO: rename this to subjectIndicatorRef to resemble topic '
                        'maps ideas?',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasOtherRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'hasOtherRepresentation',
         'owner': 'Locatable',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasOtherRepresentation',
         'title': 'has other representation',
         'transitive': True} })
    hasPart: Optional[list[str]] = Field(default=None, title="has part", description="""The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive""", json_schema_extra = { "linkml_meta": {'description': 'The object is part of the subject. Like a page is part of a '
                        'book or an engine is part of a car. You can make '
                        'sub-properties of this to reflect more detailed relations. '
                        'The semantics of this relations is the same as '
                        'skos:narrowerPartitive',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasPart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'partOf',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasPart',
         'owner': 'Locatable',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:hasPart',
         'title': 'has part'} })
    hasTag: Optional[list[str]] = Field(default=None, title="has tag", description="""The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object.  Similar semantics as skos:subject.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#hasTag'],
         'description': "The subject's contents describes the object. Or the subject "
                        'can be seen as belonging to the thing described by the '
                        'object.  Similar semantics as skos:subject.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasTag'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isTagFor',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasTag',
         'owner': 'Locatable',
         'range': 'Tag',
         'required': False,
         'slot_uri': 'pimo:hasTag',
         'title': 'has tag'} })
    isRelated: Optional[list[str]] = Field(default=None, title="is related", description="""The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isRelated'],
         'description': 'The thing is related to the other thing. Similar in meaning '
                        'to skos:related. Symmetric but not transitive.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:isRelated'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isRelated',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'isRelated',
         'owner': 'Locatable',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isRelated',
         'title': 'is related'} })
    objectProperty: Optional[list[str]] = Field(default=None, title="object property", description="""The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'description': 'The object of statements is another Thing. Users should be '
                        'able to edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:objectProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'objectProperty',
         'owner': 'Locatable',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:objectProperty',
         'title': 'object property'} })
    occurrence: Optional[list[str]] = Field(default=None, title="occurrence", description="""The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing is represented also in the object resource. '
                        'All facts added to the object resource are valid for the '
                        'subject thing. The subject is the canonical represtation of '
                        'the object. In particual, this implies when (?object ?p ?v) '
                        '-> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). '
                        'The class of the object is not defined, but should be '
                        'compatible with the class of the subject. Occurrence '
                        'relations can be inferred through same identifiers or '
                        'referencingOccurrence relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:occurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'occurrence',
         'owner': 'Locatable',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:occurrence',
         'title': 'occurrence'} })
    partOf: Optional[list[str]] = Field(default=None, title="part of", description="""This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations.""", json_schema_extra = { "linkml_meta": {'description': 'This is part of the object. Like a page is part of a book or '
                        'an engine is part of a car. You can make sub-properties of '
                        'this to reflect more detailed relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:partOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'hasPart',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'partOf',
         'owner': 'Locatable',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:partOf',
         'title': 'part of'} })
    referencingOccurrence: Optional[list[str]] = Field(default=None, title="referencing occurrence", description="""The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity.  The more formal hasOtherRepresentation property can be used when an ontology about the subject exists.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'The subject thing is described in the object document. '
                        'Ideally, the document is public and its primary topic is the '
                        'thing. Although this property is not inverse-functional '
                        '(because the Occurrences are not canonical elements of a '
                        'formal ontology) this property allows to use public '
                        'documents, such as wikipedia pages, as indicators identity.  '
                        'The more formal hasOtherRepresentation property can be used '
                        'when an ontology about the subject exists.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:referencingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'referencingOccurrence',
         'owner': 'Locatable',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:referencingOccurrence',
         'title': 'referencing occurrence'} })
    hasFolder: Optional[list[str]] = Field(default=None, title="has folder", description="""Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or  suggest the folder for new documents related to the Thing or Class.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nfo#Folder'}},
         'description': 'Folders can be used to store information elements related to '
                        'a Thing or Class. This property can be used to connect a '
                        'Class or Thing to existing Folders. Implementations can '
                        'suggest annotations for documents stored inside these folders '
                        'or  suggest the folder for new documents related to the Thing '
                        'or Class.',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:hasFolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasFolder',
         'owner': 'Locatable',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasFolder',
         'title': 'has folder'} })
    wikiText: Optional[str] = Field(default=None, title="wiki text", description="""A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format).""", json_schema_extra = { "linkml_meta": {'description': 'A wiki-like free-text description of a Thing or a Class. The '
                        'text can be formatted using a limited set of HTML elements '
                        'and can contain links to other Things. The format is '
                        'described in detail in the WIF specification '
                        '(http://semanticweb.org/wiki/Wiki_Interchange_Format).',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:wikiText'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'wikiText',
         'owner': 'Locatable',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:wikiText',
         'title': 'wiki text'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'Locatable',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Locatable',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Location(Thing):
    """
    A physical location. Subclasses are modeled for the most common locations humans work in: Building, City, Country, Room, State. This selection is intended to be applicable cross-cultural and cross-domain. City is a prototype that can be further refined for villages, etc. Subclass of a WGS84:SpatialThing, can have geo-coordinates.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['http://www.w3.org/2003/01/geo/wgs84_pos#SpatialThing'],
         'class_uri': 'pimo:Location',
         'description': 'A physical location. Subclasses are modeled for the most '
                        'common locations humans work in: Building, City, Country, '
                        'Room, State. This selection is intended to be applicable '
                        'cross-cultural and cross-domain. City is a prototype that can '
                        'be further refined for villages, etc. Subclass of a '
                        'WGS84:SpatialThing, can have geo-coordinates.',
         'exact_mappings': ['legacy_pimo:Location'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'is_a': 'Thing',
         'name': 'Location',
         'slots': ['containsLocation', 'isLocationOf', 'locatedWithin'],
         'title': 'Location'})

    containsLocation: Optional[list[str]] = Field(default=None, title="contains location", description="""The subject location contains the object location. For example, a building contains a room or a country contains a city.""", json_schema_extra = { "linkml_meta": {'description': 'The subject location contains the object location. For '
                        'example, a building contains a room or a country contains a '
                        'city.',
         'domain': 'Location',
         'domain_of': ['Location'],
         'exact_mappings': ['legacy_pimo:containsLocation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'inverse': 'locatedWithin',
         'is_a': 'hasPart',
         'multivalued': True,
         'name': 'containsLocation',
         'owner': 'Location',
         'range': 'Location',
         'required': False,
         'slot_uri': 'pimo:containsLocation',
         'title': 'contains location'} })
    isLocationOf: Optional[list[str]] = Field(default=None, title="is location of", description="""The subject location is the current location of the object.""", json_schema_extra = { "linkml_meta": {'description': 'The subject location is the current location of the object.',
         'domain': 'Location',
         'domain_of': ['Location'],
         'exact_mappings': ['legacy_pimo:isLocationOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'inverse': 'hasLocation',
         'is_a': 'isRelated',
         'multivalued': True,
         'name': 'isLocationOf',
         'owner': 'Location',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isLocationOf',
         'title': 'is location of'} })
    locatedWithin: Optional[list[str]] = Field(default=None, title="located within", description="""The subject location is contained within the object location. For example, a room is located within a building or a city is located within a country.""", json_schema_extra = { "linkml_meta": {'description': 'The subject location is contained within the object location. '
                        'For example, a room is located within a building or a city is '
                        'located within a country.',
         'domain': 'Location',
         'domain_of': ['Location'],
         'exact_mappings': ['legacy_pimo:locatedWithin'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'inverse': 'containsLocation',
         'is_a': 'partOf',
         'multivalued': True,
         'name': 'locatedWithin',
         'owner': 'Location',
         'range': 'Location',
         'required': False,
         'slot_uri': 'pimo:locatedWithin',
         'title': 'located within'} })
    datatypeProperty: Optional[list[str]] = Field(default=None, title="datatype property", description="""The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'description': 'The object of statements is a literal, resource, or datatype '
                        'value describing the subject thing. Users should be able to '
                        'edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:datatypeProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'datatypeProperty',
         'owner': 'Location',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:datatypeProperty',
         'title': 'datatype property'} })
    groundingOccurrence: Optional[list[str]] = Field(default=None, title="grounding occurrence", description="""The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing,  one InformationElement can be the groundingOccurrence of only one Thing.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
         'description': 'The subject Thing represents the entity that is described in '
                        'the object InformationElement. The subject Thing is the '
                        'canonical, unique representation in the personal information '
                        'model for the entity described in the object. Multiple '
                        'InformationElements can be the grounding occurrence of the '
                        'same Thing,  one InformationElement can be the '
                        'groundingOccurrence of only one Thing.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:groundingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'groundingOccurrence',
         'owner': 'Location',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:groundingOccurrence',
         'title': 'grounding occurrence'} })
    hasDeprecatedRepresentation: Optional[list[str]] = Field(default=None, title="has deprecated representation", description="""The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing was represented previously using the object '
                        'resource. This indicates that the object resource was a '
                        'duplicate representation of the subject and merged with the '
                        'subject. Implementations can use this property to resolve '
                        'dangling links in distributed system. When encountering '
                        'resources that are deprecated representations of a Thing, '
                        'they should be replaced with the Thing. The range is not '
                        'declared as we assume all knowledge about the object is gone, '
                        'including its rdf:type.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasDeprecatedRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasDeprecatedRepresentation',
         'owner': 'Location',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasDeprecatedRepresentation',
         'title': 'has deprecated representation'} })
    hasOtherRepresentation: Optional[list[str]] = Field(default=None, title="has other representation", description="""hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. 
This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations).
This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object).
hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive).

For example, the URI of a  foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world.

TODO: rename this to subjectIndicatorRef to resemble topic maps ideas?""", json_schema_extra = { "linkml_meta": {'description': 'hasOtherRepresentation points from a Thing in your PIMO to a '
                        'thing in an ontology that represents the same real world '
                        'thing. \n'
                        'This means that the real world object O represented by an '
                        'instance I1 has additional representations (as instances '
                        'I2-In of different conceptualizations).\n'
                        'This means: IF (I_i represents O_j in Ontology_k) AND (I_m '
                        'represents O_n in Ontology_o) THEN (O_n and O_j are the same '
                        'object).\n'
                        'hasOtherRepresentation is a transitive relation, but not '
                        'equivalent (not symmetric nor reflexive).\n'
                        '\n'
                        'For example, the URI of a  foaf:Person representation '
                        'published on the web is a hasOtherRepresentation for the '
                        'person. This property is inverse functional, two Things from '
                        'two information models having the same hasOtherRepresentation '
                        'are considered to be representations of the same entity from '
                        'the real world.\n'
                        '\n'
                        'TODO: rename this to subjectIndicatorRef to resemble topic '
                        'maps ideas?',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasOtherRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'hasOtherRepresentation',
         'owner': 'Location',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasOtherRepresentation',
         'title': 'has other representation',
         'transitive': True} })
    hasPart: Optional[list[str]] = Field(default=None, title="has part", description="""The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive""", json_schema_extra = { "linkml_meta": {'description': 'The object is part of the subject. Like a page is part of a '
                        'book or an engine is part of a car. You can make '
                        'sub-properties of this to reflect more detailed relations. '
                        'The semantics of this relations is the same as '
                        'skos:narrowerPartitive',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasPart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'partOf',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasPart',
         'owner': 'Location',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:hasPart',
         'title': 'has part'} })
    hasTag: Optional[list[str]] = Field(default=None, title="has tag", description="""The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object.  Similar semantics as skos:subject.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#hasTag'],
         'description': "The subject's contents describes the object. Or the subject "
                        'can be seen as belonging to the thing described by the '
                        'object.  Similar semantics as skos:subject.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasTag'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isTagFor',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasTag',
         'owner': 'Location',
         'range': 'Tag',
         'required': False,
         'slot_uri': 'pimo:hasTag',
         'title': 'has tag'} })
    isRelated: Optional[list[str]] = Field(default=None, title="is related", description="""The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isRelated'],
         'description': 'The thing is related to the other thing. Similar in meaning '
                        'to skos:related. Symmetric but not transitive.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:isRelated'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isRelated',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'isRelated',
         'owner': 'Location',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isRelated',
         'title': 'is related'} })
    objectProperty: Optional[list[str]] = Field(default=None, title="object property", description="""The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'description': 'The object of statements is another Thing. Users should be '
                        'able to edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:objectProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'objectProperty',
         'owner': 'Location',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:objectProperty',
         'title': 'object property'} })
    occurrence: Optional[list[str]] = Field(default=None, title="occurrence", description="""The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing is represented also in the object resource. '
                        'All facts added to the object resource are valid for the '
                        'subject thing. The subject is the canonical represtation of '
                        'the object. In particual, this implies when (?object ?p ?v) '
                        '-> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). '
                        'The class of the object is not defined, but should be '
                        'compatible with the class of the subject. Occurrence '
                        'relations can be inferred through same identifiers or '
                        'referencingOccurrence relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:occurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'occurrence',
         'owner': 'Location',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:occurrence',
         'title': 'occurrence'} })
    partOf: Optional[list[str]] = Field(default=None, title="part of", description="""This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations.""", json_schema_extra = { "linkml_meta": {'description': 'This is part of the object. Like a page is part of a book or '
                        'an engine is part of a car. You can make sub-properties of '
                        'this to reflect more detailed relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:partOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'hasPart',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'partOf',
         'owner': 'Location',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:partOf',
         'title': 'part of'} })
    referencingOccurrence: Optional[list[str]] = Field(default=None, title="referencing occurrence", description="""The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity.  The more formal hasOtherRepresentation property can be used when an ontology about the subject exists.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'The subject thing is described in the object document. '
                        'Ideally, the document is public and its primary topic is the '
                        'thing. Although this property is not inverse-functional '
                        '(because the Occurrences are not canonical elements of a '
                        'formal ontology) this property allows to use public '
                        'documents, such as wikipedia pages, as indicators identity.  '
                        'The more formal hasOtherRepresentation property can be used '
                        'when an ontology about the subject exists.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:referencingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'referencingOccurrence',
         'owner': 'Location',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:referencingOccurrence',
         'title': 'referencing occurrence'} })
    hasFolder: Optional[list[str]] = Field(default=None, title="has folder", description="""Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or  suggest the folder for new documents related to the Thing or Class.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nfo#Folder'}},
         'description': 'Folders can be used to store information elements related to '
                        'a Thing or Class. This property can be used to connect a '
                        'Class or Thing to existing Folders. Implementations can '
                        'suggest annotations for documents stored inside these folders '
                        'or  suggest the folder for new documents related to the Thing '
                        'or Class.',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:hasFolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasFolder',
         'owner': 'Location',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasFolder',
         'title': 'has folder'} })
    wikiText: Optional[str] = Field(default=None, title="wiki text", description="""A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format).""", json_schema_extra = { "linkml_meta": {'description': 'A wiki-like free-text description of a Thing or a Class. The '
                        'text can be formatted using a limited set of HTML elements '
                        'and can contain links to other Things. The format is '
                        'described in detail in the WIF specification '
                        '(http://semanticweb.org/wiki/Wiki_Interchange_Format).',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:wikiText'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'wikiText',
         'owner': 'Location',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:wikiText',
         'title': 'wiki text'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'Location',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Location',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Building(Location):
    """
    A structure that has a roof and walls and stands more or less permanently in one place; \"there was a three-story building on the corner\"; \"it was an imposing edifice\". (Definition from SUMO).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'pimo:Building',
         'description': 'A structure that has a roof and walls and stands more or less '
                        'permanently in one place; "there was a three-story building '
                        'on the corner"; "it was an imposing edifice". (Definition '
                        'from SUMO).',
         'exact_mappings': ['legacy_pimo:Building'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'is_a': 'Location',
         'name': 'Building',
         'title': 'Building'})

    containsLocation: Optional[list[str]] = Field(default=None, title="contains location", description="""The subject location contains the object location. For example, a building contains a room or a country contains a city.""", json_schema_extra = { "linkml_meta": {'description': 'The subject location contains the object location. For '
                        'example, a building contains a room or a country contains a '
                        'city.',
         'domain': 'Location',
         'domain_of': ['Location'],
         'exact_mappings': ['legacy_pimo:containsLocation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'inverse': 'locatedWithin',
         'is_a': 'hasPart',
         'multivalued': True,
         'name': 'containsLocation',
         'owner': 'Building',
         'range': 'Location',
         'required': False,
         'slot_uri': 'pimo:containsLocation',
         'title': 'contains location'} })
    isLocationOf: Optional[list[str]] = Field(default=None, title="is location of", description="""The subject location is the current location of the object.""", json_schema_extra = { "linkml_meta": {'description': 'The subject location is the current location of the object.',
         'domain': 'Location',
         'domain_of': ['Location'],
         'exact_mappings': ['legacy_pimo:isLocationOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'inverse': 'hasLocation',
         'is_a': 'isRelated',
         'multivalued': True,
         'name': 'isLocationOf',
         'owner': 'Building',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isLocationOf',
         'title': 'is location of'} })
    locatedWithin: Optional[list[str]] = Field(default=None, title="located within", description="""The subject location is contained within the object location. For example, a room is located within a building or a city is located within a country.""", json_schema_extra = { "linkml_meta": {'description': 'The subject location is contained within the object location. '
                        'For example, a room is located within a building or a city is '
                        'located within a country.',
         'domain': 'Location',
         'domain_of': ['Location'],
         'exact_mappings': ['legacy_pimo:locatedWithin'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'inverse': 'containsLocation',
         'is_a': 'partOf',
         'multivalued': True,
         'name': 'locatedWithin',
         'owner': 'Building',
         'range': 'Location',
         'required': False,
         'slot_uri': 'pimo:locatedWithin',
         'title': 'located within'} })
    datatypeProperty: Optional[list[str]] = Field(default=None, title="datatype property", description="""The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'description': 'The object of statements is a literal, resource, or datatype '
                        'value describing the subject thing. Users should be able to '
                        'edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:datatypeProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'datatypeProperty',
         'owner': 'Building',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:datatypeProperty',
         'title': 'datatype property'} })
    groundingOccurrence: Optional[list[str]] = Field(default=None, title="grounding occurrence", description="""The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing,  one InformationElement can be the groundingOccurrence of only one Thing.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
         'description': 'The subject Thing represents the entity that is described in '
                        'the object InformationElement. The subject Thing is the '
                        'canonical, unique representation in the personal information '
                        'model for the entity described in the object. Multiple '
                        'InformationElements can be the grounding occurrence of the '
                        'same Thing,  one InformationElement can be the '
                        'groundingOccurrence of only one Thing.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:groundingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'groundingOccurrence',
         'owner': 'Building',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:groundingOccurrence',
         'title': 'grounding occurrence'} })
    hasDeprecatedRepresentation: Optional[list[str]] = Field(default=None, title="has deprecated representation", description="""The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing was represented previously using the object '
                        'resource. This indicates that the object resource was a '
                        'duplicate representation of the subject and merged with the '
                        'subject. Implementations can use this property to resolve '
                        'dangling links in distributed system. When encountering '
                        'resources that are deprecated representations of a Thing, '
                        'they should be replaced with the Thing. The range is not '
                        'declared as we assume all knowledge about the object is gone, '
                        'including its rdf:type.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasDeprecatedRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasDeprecatedRepresentation',
         'owner': 'Building',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasDeprecatedRepresentation',
         'title': 'has deprecated representation'} })
    hasOtherRepresentation: Optional[list[str]] = Field(default=None, title="has other representation", description="""hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. 
This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations).
This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object).
hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive).

For example, the URI of a  foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world.

TODO: rename this to subjectIndicatorRef to resemble topic maps ideas?""", json_schema_extra = { "linkml_meta": {'description': 'hasOtherRepresentation points from a Thing in your PIMO to a '
                        'thing in an ontology that represents the same real world '
                        'thing. \n'
                        'This means that the real world object O represented by an '
                        'instance I1 has additional representations (as instances '
                        'I2-In of different conceptualizations).\n'
                        'This means: IF (I_i represents O_j in Ontology_k) AND (I_m '
                        'represents O_n in Ontology_o) THEN (O_n and O_j are the same '
                        'object).\n'
                        'hasOtherRepresentation is a transitive relation, but not '
                        'equivalent (not symmetric nor reflexive).\n'
                        '\n'
                        'For example, the URI of a  foaf:Person representation '
                        'published on the web is a hasOtherRepresentation for the '
                        'person. This property is inverse functional, two Things from '
                        'two information models having the same hasOtherRepresentation '
                        'are considered to be representations of the same entity from '
                        'the real world.\n'
                        '\n'
                        'TODO: rename this to subjectIndicatorRef to resemble topic '
                        'maps ideas?',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasOtherRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'hasOtherRepresentation',
         'owner': 'Building',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasOtherRepresentation',
         'title': 'has other representation',
         'transitive': True} })
    hasPart: Optional[list[str]] = Field(default=None, title="has part", description="""The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive""", json_schema_extra = { "linkml_meta": {'description': 'The object is part of the subject. Like a page is part of a '
                        'book or an engine is part of a car. You can make '
                        'sub-properties of this to reflect more detailed relations. '
                        'The semantics of this relations is the same as '
                        'skos:narrowerPartitive',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasPart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'partOf',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasPart',
         'owner': 'Building',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:hasPart',
         'title': 'has part'} })
    hasTag: Optional[list[str]] = Field(default=None, title="has tag", description="""The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object.  Similar semantics as skos:subject.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#hasTag'],
         'description': "The subject's contents describes the object. Or the subject "
                        'can be seen as belonging to the thing described by the '
                        'object.  Similar semantics as skos:subject.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasTag'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isTagFor',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasTag',
         'owner': 'Building',
         'range': 'Tag',
         'required': False,
         'slot_uri': 'pimo:hasTag',
         'title': 'has tag'} })
    isRelated: Optional[list[str]] = Field(default=None, title="is related", description="""The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isRelated'],
         'description': 'The thing is related to the other thing. Similar in meaning '
                        'to skos:related. Symmetric but not transitive.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:isRelated'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isRelated',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'isRelated',
         'owner': 'Building',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isRelated',
         'title': 'is related'} })
    objectProperty: Optional[list[str]] = Field(default=None, title="object property", description="""The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'description': 'The object of statements is another Thing. Users should be '
                        'able to edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:objectProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'objectProperty',
         'owner': 'Building',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:objectProperty',
         'title': 'object property'} })
    occurrence: Optional[list[str]] = Field(default=None, title="occurrence", description="""The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing is represented also in the object resource. '
                        'All facts added to the object resource are valid for the '
                        'subject thing. The subject is the canonical represtation of '
                        'the object. In particual, this implies when (?object ?p ?v) '
                        '-> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). '
                        'The class of the object is not defined, but should be '
                        'compatible with the class of the subject. Occurrence '
                        'relations can be inferred through same identifiers or '
                        'referencingOccurrence relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:occurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'occurrence',
         'owner': 'Building',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:occurrence',
         'title': 'occurrence'} })
    partOf: Optional[list[str]] = Field(default=None, title="part of", description="""This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations.""", json_schema_extra = { "linkml_meta": {'description': 'This is part of the object. Like a page is part of a book or '
                        'an engine is part of a car. You can make sub-properties of '
                        'this to reflect more detailed relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:partOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'hasPart',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'partOf',
         'owner': 'Building',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:partOf',
         'title': 'part of'} })
    referencingOccurrence: Optional[list[str]] = Field(default=None, title="referencing occurrence", description="""The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity.  The more formal hasOtherRepresentation property can be used when an ontology about the subject exists.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'The subject thing is described in the object document. '
                        'Ideally, the document is public and its primary topic is the '
                        'thing. Although this property is not inverse-functional '
                        '(because the Occurrences are not canonical elements of a '
                        'formal ontology) this property allows to use public '
                        'documents, such as wikipedia pages, as indicators identity.  '
                        'The more formal hasOtherRepresentation property can be used '
                        'when an ontology about the subject exists.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:referencingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'referencingOccurrence',
         'owner': 'Building',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:referencingOccurrence',
         'title': 'referencing occurrence'} })
    hasFolder: Optional[list[str]] = Field(default=None, title="has folder", description="""Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or  suggest the folder for new documents related to the Thing or Class.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nfo#Folder'}},
         'description': 'Folders can be used to store information elements related to '
                        'a Thing or Class. This property can be used to connect a '
                        'Class or Thing to existing Folders. Implementations can '
                        'suggest annotations for documents stored inside these folders '
                        'or  suggest the folder for new documents related to the Thing '
                        'or Class.',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:hasFolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasFolder',
         'owner': 'Building',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasFolder',
         'title': 'has folder'} })
    wikiText: Optional[str] = Field(default=None, title="wiki text", description="""A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format).""", json_schema_extra = { "linkml_meta": {'description': 'A wiki-like free-text description of a Thing or a Class. The '
                        'text can be formatted using a limited set of HTML elements '
                        'and can contain links to other Things. The format is '
                        'described in detail in the WIF specification '
                        '(http://semanticweb.org/wiki/Wiki_Interchange_Format).',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:wikiText'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'wikiText',
         'owner': 'Building',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:wikiText',
         'title': 'wiki text'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'Building',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Building',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class City(Location):
    """
    A large and densely populated urban area; may include several independent administrative districts; \"Ancient Troy was a great city\". (Definition from SUMO)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'pimo:City',
         'description': 'A large and densely populated urban area; may include several '
                        'independent administrative districts; "Ancient Troy was a '
                        'great city". (Definition from SUMO)',
         'exact_mappings': ['legacy_pimo:City'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'is_a': 'Location',
         'name': 'City',
         'title': 'City'})

    containsLocation: Optional[list[str]] = Field(default=None, title="contains location", description="""The subject location contains the object location. For example, a building contains a room or a country contains a city.""", json_schema_extra = { "linkml_meta": {'description': 'The subject location contains the object location. For '
                        'example, a building contains a room or a country contains a '
                        'city.',
         'domain': 'Location',
         'domain_of': ['Location'],
         'exact_mappings': ['legacy_pimo:containsLocation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'inverse': 'locatedWithin',
         'is_a': 'hasPart',
         'multivalued': True,
         'name': 'containsLocation',
         'owner': 'City',
         'range': 'Location',
         'required': False,
         'slot_uri': 'pimo:containsLocation',
         'title': 'contains location'} })
    isLocationOf: Optional[list[str]] = Field(default=None, title="is location of", description="""The subject location is the current location of the object.""", json_schema_extra = { "linkml_meta": {'description': 'The subject location is the current location of the object.',
         'domain': 'Location',
         'domain_of': ['Location'],
         'exact_mappings': ['legacy_pimo:isLocationOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'inverse': 'hasLocation',
         'is_a': 'isRelated',
         'multivalued': True,
         'name': 'isLocationOf',
         'owner': 'City',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isLocationOf',
         'title': 'is location of'} })
    locatedWithin: Optional[list[str]] = Field(default=None, title="located within", description="""The subject location is contained within the object location. For example, a room is located within a building or a city is located within a country.""", json_schema_extra = { "linkml_meta": {'description': 'The subject location is contained within the object location. '
                        'For example, a room is located within a building or a city is '
                        'located within a country.',
         'domain': 'Location',
         'domain_of': ['Location'],
         'exact_mappings': ['legacy_pimo:locatedWithin'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'inverse': 'containsLocation',
         'is_a': 'partOf',
         'multivalued': True,
         'name': 'locatedWithin',
         'owner': 'City',
         'range': 'Location',
         'required': False,
         'slot_uri': 'pimo:locatedWithin',
         'title': 'located within'} })
    datatypeProperty: Optional[list[str]] = Field(default=None, title="datatype property", description="""The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'description': 'The object of statements is a literal, resource, or datatype '
                        'value describing the subject thing. Users should be able to '
                        'edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:datatypeProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'datatypeProperty',
         'owner': 'City',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:datatypeProperty',
         'title': 'datatype property'} })
    groundingOccurrence: Optional[list[str]] = Field(default=None, title="grounding occurrence", description="""The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing,  one InformationElement can be the groundingOccurrence of only one Thing.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
         'description': 'The subject Thing represents the entity that is described in '
                        'the object InformationElement. The subject Thing is the '
                        'canonical, unique representation in the personal information '
                        'model for the entity described in the object. Multiple '
                        'InformationElements can be the grounding occurrence of the '
                        'same Thing,  one InformationElement can be the '
                        'groundingOccurrence of only one Thing.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:groundingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'groundingOccurrence',
         'owner': 'City',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:groundingOccurrence',
         'title': 'grounding occurrence'} })
    hasDeprecatedRepresentation: Optional[list[str]] = Field(default=None, title="has deprecated representation", description="""The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing was represented previously using the object '
                        'resource. This indicates that the object resource was a '
                        'duplicate representation of the subject and merged with the '
                        'subject. Implementations can use this property to resolve '
                        'dangling links in distributed system. When encountering '
                        'resources that are deprecated representations of a Thing, '
                        'they should be replaced with the Thing. The range is not '
                        'declared as we assume all knowledge about the object is gone, '
                        'including its rdf:type.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasDeprecatedRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasDeprecatedRepresentation',
         'owner': 'City',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasDeprecatedRepresentation',
         'title': 'has deprecated representation'} })
    hasOtherRepresentation: Optional[list[str]] = Field(default=None, title="has other representation", description="""hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. 
This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations).
This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object).
hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive).

For example, the URI of a  foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world.

TODO: rename this to subjectIndicatorRef to resemble topic maps ideas?""", json_schema_extra = { "linkml_meta": {'description': 'hasOtherRepresentation points from a Thing in your PIMO to a '
                        'thing in an ontology that represents the same real world '
                        'thing. \n'
                        'This means that the real world object O represented by an '
                        'instance I1 has additional representations (as instances '
                        'I2-In of different conceptualizations).\n'
                        'This means: IF (I_i represents O_j in Ontology_k) AND (I_m '
                        'represents O_n in Ontology_o) THEN (O_n and O_j are the same '
                        'object).\n'
                        'hasOtherRepresentation is a transitive relation, but not '
                        'equivalent (not symmetric nor reflexive).\n'
                        '\n'
                        'For example, the URI of a  foaf:Person representation '
                        'published on the web is a hasOtherRepresentation for the '
                        'person. This property is inverse functional, two Things from '
                        'two information models having the same hasOtherRepresentation '
                        'are considered to be representations of the same entity from '
                        'the real world.\n'
                        '\n'
                        'TODO: rename this to subjectIndicatorRef to resemble topic '
                        'maps ideas?',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasOtherRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'hasOtherRepresentation',
         'owner': 'City',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasOtherRepresentation',
         'title': 'has other representation',
         'transitive': True} })
    hasPart: Optional[list[str]] = Field(default=None, title="has part", description="""The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive""", json_schema_extra = { "linkml_meta": {'description': 'The object is part of the subject. Like a page is part of a '
                        'book or an engine is part of a car. You can make '
                        'sub-properties of this to reflect more detailed relations. '
                        'The semantics of this relations is the same as '
                        'skos:narrowerPartitive',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasPart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'partOf',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasPart',
         'owner': 'City',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:hasPart',
         'title': 'has part'} })
    hasTag: Optional[list[str]] = Field(default=None, title="has tag", description="""The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object.  Similar semantics as skos:subject.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#hasTag'],
         'description': "The subject's contents describes the object. Or the subject "
                        'can be seen as belonging to the thing described by the '
                        'object.  Similar semantics as skos:subject.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasTag'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isTagFor',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasTag',
         'owner': 'City',
         'range': 'Tag',
         'required': False,
         'slot_uri': 'pimo:hasTag',
         'title': 'has tag'} })
    isRelated: Optional[list[str]] = Field(default=None, title="is related", description="""The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isRelated'],
         'description': 'The thing is related to the other thing. Similar in meaning '
                        'to skos:related. Symmetric but not transitive.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:isRelated'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isRelated',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'isRelated',
         'owner': 'City',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isRelated',
         'title': 'is related'} })
    objectProperty: Optional[list[str]] = Field(default=None, title="object property", description="""The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'description': 'The object of statements is another Thing. Users should be '
                        'able to edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:objectProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'objectProperty',
         'owner': 'City',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:objectProperty',
         'title': 'object property'} })
    occurrence: Optional[list[str]] = Field(default=None, title="occurrence", description="""The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing is represented also in the object resource. '
                        'All facts added to the object resource are valid for the '
                        'subject thing. The subject is the canonical represtation of '
                        'the object. In particual, this implies when (?object ?p ?v) '
                        '-> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). '
                        'The class of the object is not defined, but should be '
                        'compatible with the class of the subject. Occurrence '
                        'relations can be inferred through same identifiers or '
                        'referencingOccurrence relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:occurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'occurrence',
         'owner': 'City',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:occurrence',
         'title': 'occurrence'} })
    partOf: Optional[list[str]] = Field(default=None, title="part of", description="""This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations.""", json_schema_extra = { "linkml_meta": {'description': 'This is part of the object. Like a page is part of a book or '
                        'an engine is part of a car. You can make sub-properties of '
                        'this to reflect more detailed relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:partOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'hasPart',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'partOf',
         'owner': 'City',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:partOf',
         'title': 'part of'} })
    referencingOccurrence: Optional[list[str]] = Field(default=None, title="referencing occurrence", description="""The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity.  The more formal hasOtherRepresentation property can be used when an ontology about the subject exists.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'The subject thing is described in the object document. '
                        'Ideally, the document is public and its primary topic is the '
                        'thing. Although this property is not inverse-functional '
                        '(because the Occurrences are not canonical elements of a '
                        'formal ontology) this property allows to use public '
                        'documents, such as wikipedia pages, as indicators identity.  '
                        'The more formal hasOtherRepresentation property can be used '
                        'when an ontology about the subject exists.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:referencingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'referencingOccurrence',
         'owner': 'City',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:referencingOccurrence',
         'title': 'referencing occurrence'} })
    hasFolder: Optional[list[str]] = Field(default=None, title="has folder", description="""Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or  suggest the folder for new documents related to the Thing or Class.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nfo#Folder'}},
         'description': 'Folders can be used to store information elements related to '
                        'a Thing or Class. This property can be used to connect a '
                        'Class or Thing to existing Folders. Implementations can '
                        'suggest annotations for documents stored inside these folders '
                        'or  suggest the folder for new documents related to the Thing '
                        'or Class.',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:hasFolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasFolder',
         'owner': 'City',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasFolder',
         'title': 'has folder'} })
    wikiText: Optional[str] = Field(default=None, title="wiki text", description="""A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format).""", json_schema_extra = { "linkml_meta": {'description': 'A wiki-like free-text description of a Thing or a Class. The '
                        'text can be formatted using a limited set of HTML elements '
                        'and can contain links to other Things. The format is '
                        'described in detail in the WIF specification '
                        '(http://semanticweb.org/wiki/Wiki_Interchange_Format).',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:wikiText'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'wikiText',
         'owner': 'City',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:wikiText',
         'title': 'wiki text'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'City',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'City',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Country(Location):
    """
    The territory occupied by a nation; \"he returned to the land of his birth\"; \"he visited several European countries\". (Definition from SUMO)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'pimo:Country',
         'description': 'The territory occupied by a nation; "he returned to the land '
                        'of his birth"; "he visited several European countries". '
                        '(Definition from SUMO)',
         'exact_mappings': ['legacy_pimo:Country'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'is_a': 'Location',
         'name': 'Country',
         'title': 'Country'})

    containsLocation: Optional[list[str]] = Field(default=None, title="contains location", description="""The subject location contains the object location. For example, a building contains a room or a country contains a city.""", json_schema_extra = { "linkml_meta": {'description': 'The subject location contains the object location. For '
                        'example, a building contains a room or a country contains a '
                        'city.',
         'domain': 'Location',
         'domain_of': ['Location'],
         'exact_mappings': ['legacy_pimo:containsLocation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'inverse': 'locatedWithin',
         'is_a': 'hasPart',
         'multivalued': True,
         'name': 'containsLocation',
         'owner': 'Country',
         'range': 'Location',
         'required': False,
         'slot_uri': 'pimo:containsLocation',
         'title': 'contains location'} })
    isLocationOf: Optional[list[str]] = Field(default=None, title="is location of", description="""The subject location is the current location of the object.""", json_schema_extra = { "linkml_meta": {'description': 'The subject location is the current location of the object.',
         'domain': 'Location',
         'domain_of': ['Location'],
         'exact_mappings': ['legacy_pimo:isLocationOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'inverse': 'hasLocation',
         'is_a': 'isRelated',
         'multivalued': True,
         'name': 'isLocationOf',
         'owner': 'Country',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isLocationOf',
         'title': 'is location of'} })
    locatedWithin: Optional[list[str]] = Field(default=None, title="located within", description="""The subject location is contained within the object location. For example, a room is located within a building or a city is located within a country.""", json_schema_extra = { "linkml_meta": {'description': 'The subject location is contained within the object location. '
                        'For example, a room is located within a building or a city is '
                        'located within a country.',
         'domain': 'Location',
         'domain_of': ['Location'],
         'exact_mappings': ['legacy_pimo:locatedWithin'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'inverse': 'containsLocation',
         'is_a': 'partOf',
         'multivalued': True,
         'name': 'locatedWithin',
         'owner': 'Country',
         'range': 'Location',
         'required': False,
         'slot_uri': 'pimo:locatedWithin',
         'title': 'located within'} })
    datatypeProperty: Optional[list[str]] = Field(default=None, title="datatype property", description="""The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'description': 'The object of statements is a literal, resource, or datatype '
                        'value describing the subject thing. Users should be able to '
                        'edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:datatypeProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'datatypeProperty',
         'owner': 'Country',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:datatypeProperty',
         'title': 'datatype property'} })
    groundingOccurrence: Optional[list[str]] = Field(default=None, title="grounding occurrence", description="""The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing,  one InformationElement can be the groundingOccurrence of only one Thing.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
         'description': 'The subject Thing represents the entity that is described in '
                        'the object InformationElement. The subject Thing is the '
                        'canonical, unique representation in the personal information '
                        'model for the entity described in the object. Multiple '
                        'InformationElements can be the grounding occurrence of the '
                        'same Thing,  one InformationElement can be the '
                        'groundingOccurrence of only one Thing.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:groundingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'groundingOccurrence',
         'owner': 'Country',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:groundingOccurrence',
         'title': 'grounding occurrence'} })
    hasDeprecatedRepresentation: Optional[list[str]] = Field(default=None, title="has deprecated representation", description="""The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing was represented previously using the object '
                        'resource. This indicates that the object resource was a '
                        'duplicate representation of the subject and merged with the '
                        'subject. Implementations can use this property to resolve '
                        'dangling links in distributed system. When encountering '
                        'resources that are deprecated representations of a Thing, '
                        'they should be replaced with the Thing. The range is not '
                        'declared as we assume all knowledge about the object is gone, '
                        'including its rdf:type.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasDeprecatedRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasDeprecatedRepresentation',
         'owner': 'Country',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasDeprecatedRepresentation',
         'title': 'has deprecated representation'} })
    hasOtherRepresentation: Optional[list[str]] = Field(default=None, title="has other representation", description="""hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. 
This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations).
This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object).
hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive).

For example, the URI of a  foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world.

TODO: rename this to subjectIndicatorRef to resemble topic maps ideas?""", json_schema_extra = { "linkml_meta": {'description': 'hasOtherRepresentation points from a Thing in your PIMO to a '
                        'thing in an ontology that represents the same real world '
                        'thing. \n'
                        'This means that the real world object O represented by an '
                        'instance I1 has additional representations (as instances '
                        'I2-In of different conceptualizations).\n'
                        'This means: IF (I_i represents O_j in Ontology_k) AND (I_m '
                        'represents O_n in Ontology_o) THEN (O_n and O_j are the same '
                        'object).\n'
                        'hasOtherRepresentation is a transitive relation, but not '
                        'equivalent (not symmetric nor reflexive).\n'
                        '\n'
                        'For example, the URI of a  foaf:Person representation '
                        'published on the web is a hasOtherRepresentation for the '
                        'person. This property is inverse functional, two Things from '
                        'two information models having the same hasOtherRepresentation '
                        'are considered to be representations of the same entity from '
                        'the real world.\n'
                        '\n'
                        'TODO: rename this to subjectIndicatorRef to resemble topic '
                        'maps ideas?',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasOtherRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'hasOtherRepresentation',
         'owner': 'Country',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasOtherRepresentation',
         'title': 'has other representation',
         'transitive': True} })
    hasPart: Optional[list[str]] = Field(default=None, title="has part", description="""The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive""", json_schema_extra = { "linkml_meta": {'description': 'The object is part of the subject. Like a page is part of a '
                        'book or an engine is part of a car. You can make '
                        'sub-properties of this to reflect more detailed relations. '
                        'The semantics of this relations is the same as '
                        'skos:narrowerPartitive',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasPart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'partOf',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasPart',
         'owner': 'Country',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:hasPart',
         'title': 'has part'} })
    hasTag: Optional[list[str]] = Field(default=None, title="has tag", description="""The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object.  Similar semantics as skos:subject.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#hasTag'],
         'description': "The subject's contents describes the object. Or the subject "
                        'can be seen as belonging to the thing described by the '
                        'object.  Similar semantics as skos:subject.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasTag'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isTagFor',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasTag',
         'owner': 'Country',
         'range': 'Tag',
         'required': False,
         'slot_uri': 'pimo:hasTag',
         'title': 'has tag'} })
    isRelated: Optional[list[str]] = Field(default=None, title="is related", description="""The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isRelated'],
         'description': 'The thing is related to the other thing. Similar in meaning '
                        'to skos:related. Symmetric but not transitive.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:isRelated'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isRelated',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'isRelated',
         'owner': 'Country',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isRelated',
         'title': 'is related'} })
    objectProperty: Optional[list[str]] = Field(default=None, title="object property", description="""The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'description': 'The object of statements is another Thing. Users should be '
                        'able to edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:objectProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'objectProperty',
         'owner': 'Country',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:objectProperty',
         'title': 'object property'} })
    occurrence: Optional[list[str]] = Field(default=None, title="occurrence", description="""The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing is represented also in the object resource. '
                        'All facts added to the object resource are valid for the '
                        'subject thing. The subject is the canonical represtation of '
                        'the object. In particual, this implies when (?object ?p ?v) '
                        '-> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). '
                        'The class of the object is not defined, but should be '
                        'compatible with the class of the subject. Occurrence '
                        'relations can be inferred through same identifiers or '
                        'referencingOccurrence relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:occurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'occurrence',
         'owner': 'Country',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:occurrence',
         'title': 'occurrence'} })
    partOf: Optional[list[str]] = Field(default=None, title="part of", description="""This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations.""", json_schema_extra = { "linkml_meta": {'description': 'This is part of the object. Like a page is part of a book or '
                        'an engine is part of a car. You can make sub-properties of '
                        'this to reflect more detailed relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:partOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'hasPart',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'partOf',
         'owner': 'Country',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:partOf',
         'title': 'part of'} })
    referencingOccurrence: Optional[list[str]] = Field(default=None, title="referencing occurrence", description="""The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity.  The more formal hasOtherRepresentation property can be used when an ontology about the subject exists.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'The subject thing is described in the object document. '
                        'Ideally, the document is public and its primary topic is the '
                        'thing. Although this property is not inverse-functional '
                        '(because the Occurrences are not canonical elements of a '
                        'formal ontology) this property allows to use public '
                        'documents, such as wikipedia pages, as indicators identity.  '
                        'The more formal hasOtherRepresentation property can be used '
                        'when an ontology about the subject exists.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:referencingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'referencingOccurrence',
         'owner': 'Country',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:referencingOccurrence',
         'title': 'referencing occurrence'} })
    hasFolder: Optional[list[str]] = Field(default=None, title="has folder", description="""Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or  suggest the folder for new documents related to the Thing or Class.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nfo#Folder'}},
         'description': 'Folders can be used to store information elements related to '
                        'a Thing or Class. This property can be used to connect a '
                        'Class or Thing to existing Folders. Implementations can '
                        'suggest annotations for documents stored inside these folders '
                        'or  suggest the folder for new documents related to the Thing '
                        'or Class.',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:hasFolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasFolder',
         'owner': 'Country',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasFolder',
         'title': 'has folder'} })
    wikiText: Optional[str] = Field(default=None, title="wiki text", description="""A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format).""", json_schema_extra = { "linkml_meta": {'description': 'A wiki-like free-text description of a Thing or a Class. The '
                        'text can be formatted using a limited set of HTML elements '
                        'and can contain links to other Things. The format is '
                        'described in detail in the WIF specification '
                        '(http://semanticweb.org/wiki/Wiki_Interchange_Format).',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:wikiText'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'wikiText',
         'owner': 'Country',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:wikiText',
         'title': 'wiki text'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'Country',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Country',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class LogicalMediaType(Thing):
    """
    Logical media types represent the content aspect of information elements e.g. a flyer, a contract, a promotional video, a todo list.  The user can create new logical media types dependend on their domain: a salesman will need MarketingFlyer, Offer, Invoice while a student might create Report, Thesis and Homework. This is independent from the information element and data object (NIE/NFO) in which the media type will be stored. The same contract can be stored in a PDF file, a text file, or an HTML website.
    The groundingOccurrence of a LogicalMediaType is the Document that stores the content.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'annotations': {'classRole': {'tag': 'classRole',
                                       'value': 'http://www.semanticdesktop.org/ontologies/2007/11/01/pimo#AbstractClass'},
                         'role': {'tag': 'role', 'value': 'abstract'}},
         'class_uri': 'pimo:LogicalMediaType',
         'description': 'Logical media types represent the content aspect of '
                        'information elements e.g. a flyer, a contract, a promotional '
                        'video, a todo list.  The user can create new logical media '
                        'types dependend on their domain: a salesman will need '
                        'MarketingFlyer, Offer, Invoice while a student might create '
                        'Report, Thesis and Homework. This is independent from the '
                        'information element and data object (NIE/NFO) in which the '
                        'media type will be stored. The same contract can be stored in '
                        'a PDF file, a text file, or an HTML website.\n'
                        'The groundingOccurrence of a LogicalMediaType is the Document '
                        'that stores the content.',
         'exact_mappings': ['legacy_pimo:LogicalMediaType'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['documents'],
         'is_a': 'Thing',
         'name': 'LogicalMediaType',
         'title': 'Logical Media Type'})

    datatypeProperty: Optional[list[str]] = Field(default=None, title="datatype property", description="""The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'description': 'The object of statements is a literal, resource, or datatype '
                        'value describing the subject thing. Users should be able to '
                        'edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:datatypeProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'datatypeProperty',
         'owner': 'LogicalMediaType',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:datatypeProperty',
         'title': 'datatype property'} })
    groundingOccurrence: Optional[list[str]] = Field(default=None, title="grounding occurrence", description="""The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing,  one InformationElement can be the groundingOccurrence of only one Thing.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
         'description': 'The subject Thing represents the entity that is described in '
                        'the object InformationElement. The subject Thing is the '
                        'canonical, unique representation in the personal information '
                        'model for the entity described in the object. Multiple '
                        'InformationElements can be the grounding occurrence of the '
                        'same Thing,  one InformationElement can be the '
                        'groundingOccurrence of only one Thing.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:groundingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'groundingOccurrence',
         'owner': 'LogicalMediaType',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:groundingOccurrence',
         'title': 'grounding occurrence'} })
    hasDeprecatedRepresentation: Optional[list[str]] = Field(default=None, title="has deprecated representation", description="""The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing was represented previously using the object '
                        'resource. This indicates that the object resource was a '
                        'duplicate representation of the subject and merged with the '
                        'subject. Implementations can use this property to resolve '
                        'dangling links in distributed system. When encountering '
                        'resources that are deprecated representations of a Thing, '
                        'they should be replaced with the Thing. The range is not '
                        'declared as we assume all knowledge about the object is gone, '
                        'including its rdf:type.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasDeprecatedRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasDeprecatedRepresentation',
         'owner': 'LogicalMediaType',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasDeprecatedRepresentation',
         'title': 'has deprecated representation'} })
    hasOtherRepresentation: Optional[list[str]] = Field(default=None, title="has other representation", description="""hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. 
This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations).
This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object).
hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive).

For example, the URI of a  foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world.

TODO: rename this to subjectIndicatorRef to resemble topic maps ideas?""", json_schema_extra = { "linkml_meta": {'description': 'hasOtherRepresentation points from a Thing in your PIMO to a '
                        'thing in an ontology that represents the same real world '
                        'thing. \n'
                        'This means that the real world object O represented by an '
                        'instance I1 has additional representations (as instances '
                        'I2-In of different conceptualizations).\n'
                        'This means: IF (I_i represents O_j in Ontology_k) AND (I_m '
                        'represents O_n in Ontology_o) THEN (O_n and O_j are the same '
                        'object).\n'
                        'hasOtherRepresentation is a transitive relation, but not '
                        'equivalent (not symmetric nor reflexive).\n'
                        '\n'
                        'For example, the URI of a  foaf:Person representation '
                        'published on the web is a hasOtherRepresentation for the '
                        'person. This property is inverse functional, two Things from '
                        'two information models having the same hasOtherRepresentation '
                        'are considered to be representations of the same entity from '
                        'the real world.\n'
                        '\n'
                        'TODO: rename this to subjectIndicatorRef to resemble topic '
                        'maps ideas?',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasOtherRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'hasOtherRepresentation',
         'owner': 'LogicalMediaType',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasOtherRepresentation',
         'title': 'has other representation',
         'transitive': True} })
    hasPart: Optional[list[str]] = Field(default=None, title="has part", description="""The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive""", json_schema_extra = { "linkml_meta": {'description': 'The object is part of the subject. Like a page is part of a '
                        'book or an engine is part of a car. You can make '
                        'sub-properties of this to reflect more detailed relations. '
                        'The semantics of this relations is the same as '
                        'skos:narrowerPartitive',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasPart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'partOf',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasPart',
         'owner': 'LogicalMediaType',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:hasPart',
         'title': 'has part'} })
    hasTag: Optional[list[str]] = Field(default=None, title="has tag", description="""The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object.  Similar semantics as skos:subject.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#hasTag'],
         'description': "The subject's contents describes the object. Or the subject "
                        'can be seen as belonging to the thing described by the '
                        'object.  Similar semantics as skos:subject.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasTag'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isTagFor',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasTag',
         'owner': 'LogicalMediaType',
         'range': 'Tag',
         'required': False,
         'slot_uri': 'pimo:hasTag',
         'title': 'has tag'} })
    isRelated: Optional[list[str]] = Field(default=None, title="is related", description="""The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isRelated'],
         'description': 'The thing is related to the other thing. Similar in meaning '
                        'to skos:related. Symmetric but not transitive.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:isRelated'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isRelated',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'isRelated',
         'owner': 'LogicalMediaType',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isRelated',
         'title': 'is related'} })
    objectProperty: Optional[list[str]] = Field(default=None, title="object property", description="""The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'description': 'The object of statements is another Thing. Users should be '
                        'able to edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:objectProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'objectProperty',
         'owner': 'LogicalMediaType',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:objectProperty',
         'title': 'object property'} })
    occurrence: Optional[list[str]] = Field(default=None, title="occurrence", description="""The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing is represented also in the object resource. '
                        'All facts added to the object resource are valid for the '
                        'subject thing. The subject is the canonical represtation of '
                        'the object. In particual, this implies when (?object ?p ?v) '
                        '-> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). '
                        'The class of the object is not defined, but should be '
                        'compatible with the class of the subject. Occurrence '
                        'relations can be inferred through same identifiers or '
                        'referencingOccurrence relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:occurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'occurrence',
         'owner': 'LogicalMediaType',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:occurrence',
         'title': 'occurrence'} })
    partOf: Optional[list[str]] = Field(default=None, title="part of", description="""This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations.""", json_schema_extra = { "linkml_meta": {'description': 'This is part of the object. Like a page is part of a book or '
                        'an engine is part of a car. You can make sub-properties of '
                        'this to reflect more detailed relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:partOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'hasPart',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'partOf',
         'owner': 'LogicalMediaType',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:partOf',
         'title': 'part of'} })
    referencingOccurrence: Optional[list[str]] = Field(default=None, title="referencing occurrence", description="""The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity.  The more formal hasOtherRepresentation property can be used when an ontology about the subject exists.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'The subject thing is described in the object document. '
                        'Ideally, the document is public and its primary topic is the '
                        'thing. Although this property is not inverse-functional '
                        '(because the Occurrences are not canonical elements of a '
                        'formal ontology) this property allows to use public '
                        'documents, such as wikipedia pages, as indicators identity.  '
                        'The more formal hasOtherRepresentation property can be used '
                        'when an ontology about the subject exists.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:referencingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'referencingOccurrence',
         'owner': 'LogicalMediaType',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:referencingOccurrence',
         'title': 'referencing occurrence'} })
    hasFolder: Optional[list[str]] = Field(default=None, title="has folder", description="""Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or  suggest the folder for new documents related to the Thing or Class.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nfo#Folder'}},
         'description': 'Folders can be used to store information elements related to '
                        'a Thing or Class. This property can be used to connect a '
                        'Class or Thing to existing Folders. Implementations can '
                        'suggest annotations for documents stored inside these folders '
                        'or  suggest the folder for new documents related to the Thing '
                        'or Class.',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:hasFolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasFolder',
         'owner': 'LogicalMediaType',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasFolder',
         'title': 'has folder'} })
    wikiText: Optional[str] = Field(default=None, title="wiki text", description="""A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format).""", json_schema_extra = { "linkml_meta": {'description': 'A wiki-like free-text description of a Thing or a Class. The '
                        'text can be formatted using a limited set of HTML elements '
                        'and can contain links to other Things. The format is '
                        'described in detail in the WIF specification '
                        '(http://semanticweb.org/wiki/Wiki_Interchange_Format).',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:wikiText'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'wikiText',
         'owner': 'LogicalMediaType',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:wikiText',
         'title': 'wiki text'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'LogicalMediaType',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'LogicalMediaType',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Document(LogicalMediaType):
    """
    A generic document. This is a placeholder class for document-management domain ontologies to subclass. Create more and specified subclasses of pimo:Document for the document types in your domain. Documents are typically instances of both NFO:Document (modeling the information element used to store the document) and a LogicalMediaType subclass. Two examples are given for what to model here: a contract for a business domain, a BlogPost for an informal domain.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'pimo:Document',
         'description': 'A generic document. This is a placeholder class for '
                        'document-management domain ontologies to subclass. Create '
                        'more and specified subclasses of pimo:Document for the '
                        'document types in your domain. Documents are typically '
                        'instances of both NFO:Document (modeling the information '
                        'element used to store the document) and a LogicalMediaType '
                        'subclass. Two examples are given for what to model here: a '
                        'contract for a business domain, a BlogPost for an informal '
                        'domain.',
         'exact_mappings': ['legacy_pimo:Document'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['documents'],
         'is_a': 'LogicalMediaType',
         'name': 'Document',
         'title': 'Document'})

    datatypeProperty: Optional[list[str]] = Field(default=None, title="datatype property", description="""The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'description': 'The object of statements is a literal, resource, or datatype '
                        'value describing the subject thing. Users should be able to '
                        'edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:datatypeProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'datatypeProperty',
         'owner': 'Document',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:datatypeProperty',
         'title': 'datatype property'} })
    groundingOccurrence: Optional[list[str]] = Field(default=None, title="grounding occurrence", description="""The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing,  one InformationElement can be the groundingOccurrence of only one Thing.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
         'description': 'The subject Thing represents the entity that is described in '
                        'the object InformationElement. The subject Thing is the '
                        'canonical, unique representation in the personal information '
                        'model for the entity described in the object. Multiple '
                        'InformationElements can be the grounding occurrence of the '
                        'same Thing,  one InformationElement can be the '
                        'groundingOccurrence of only one Thing.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:groundingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'groundingOccurrence',
         'owner': 'Document',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:groundingOccurrence',
         'title': 'grounding occurrence'} })
    hasDeprecatedRepresentation: Optional[list[str]] = Field(default=None, title="has deprecated representation", description="""The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing was represented previously using the object '
                        'resource. This indicates that the object resource was a '
                        'duplicate representation of the subject and merged with the '
                        'subject. Implementations can use this property to resolve '
                        'dangling links in distributed system. When encountering '
                        'resources that are deprecated representations of a Thing, '
                        'they should be replaced with the Thing. The range is not '
                        'declared as we assume all knowledge about the object is gone, '
                        'including its rdf:type.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasDeprecatedRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasDeprecatedRepresentation',
         'owner': 'Document',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasDeprecatedRepresentation',
         'title': 'has deprecated representation'} })
    hasOtherRepresentation: Optional[list[str]] = Field(default=None, title="has other representation", description="""hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. 
This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations).
This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object).
hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive).

For example, the URI of a  foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world.

TODO: rename this to subjectIndicatorRef to resemble topic maps ideas?""", json_schema_extra = { "linkml_meta": {'description': 'hasOtherRepresentation points from a Thing in your PIMO to a '
                        'thing in an ontology that represents the same real world '
                        'thing. \n'
                        'This means that the real world object O represented by an '
                        'instance I1 has additional representations (as instances '
                        'I2-In of different conceptualizations).\n'
                        'This means: IF (I_i represents O_j in Ontology_k) AND (I_m '
                        'represents O_n in Ontology_o) THEN (O_n and O_j are the same '
                        'object).\n'
                        'hasOtherRepresentation is a transitive relation, but not '
                        'equivalent (not symmetric nor reflexive).\n'
                        '\n'
                        'For example, the URI of a  foaf:Person representation '
                        'published on the web is a hasOtherRepresentation for the '
                        'person. This property is inverse functional, two Things from '
                        'two information models having the same hasOtherRepresentation '
                        'are considered to be representations of the same entity from '
                        'the real world.\n'
                        '\n'
                        'TODO: rename this to subjectIndicatorRef to resemble topic '
                        'maps ideas?',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasOtherRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'hasOtherRepresentation',
         'owner': 'Document',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasOtherRepresentation',
         'title': 'has other representation',
         'transitive': True} })
    hasPart: Optional[list[str]] = Field(default=None, title="has part", description="""The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive""", json_schema_extra = { "linkml_meta": {'description': 'The object is part of the subject. Like a page is part of a '
                        'book or an engine is part of a car. You can make '
                        'sub-properties of this to reflect more detailed relations. '
                        'The semantics of this relations is the same as '
                        'skos:narrowerPartitive',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasPart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'partOf',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasPart',
         'owner': 'Document',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:hasPart',
         'title': 'has part'} })
    hasTag: Optional[list[str]] = Field(default=None, title="has tag", description="""The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object.  Similar semantics as skos:subject.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#hasTag'],
         'description': "The subject's contents describes the object. Or the subject "
                        'can be seen as belonging to the thing described by the '
                        'object.  Similar semantics as skos:subject.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasTag'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isTagFor',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasTag',
         'owner': 'Document',
         'range': 'Tag',
         'required': False,
         'slot_uri': 'pimo:hasTag',
         'title': 'has tag'} })
    isRelated: Optional[list[str]] = Field(default=None, title="is related", description="""The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isRelated'],
         'description': 'The thing is related to the other thing. Similar in meaning '
                        'to skos:related. Symmetric but not transitive.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:isRelated'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isRelated',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'isRelated',
         'owner': 'Document',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isRelated',
         'title': 'is related'} })
    objectProperty: Optional[list[str]] = Field(default=None, title="object property", description="""The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'description': 'The object of statements is another Thing. Users should be '
                        'able to edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:objectProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'objectProperty',
         'owner': 'Document',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:objectProperty',
         'title': 'object property'} })
    occurrence: Optional[list[str]] = Field(default=None, title="occurrence", description="""The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing is represented also in the object resource. '
                        'All facts added to the object resource are valid for the '
                        'subject thing. The subject is the canonical represtation of '
                        'the object. In particual, this implies when (?object ?p ?v) '
                        '-> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). '
                        'The class of the object is not defined, but should be '
                        'compatible with the class of the subject. Occurrence '
                        'relations can be inferred through same identifiers or '
                        'referencingOccurrence relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:occurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'occurrence',
         'owner': 'Document',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:occurrence',
         'title': 'occurrence'} })
    partOf: Optional[list[str]] = Field(default=None, title="part of", description="""This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations.""", json_schema_extra = { "linkml_meta": {'description': 'This is part of the object. Like a page is part of a book or '
                        'an engine is part of a car. You can make sub-properties of '
                        'this to reflect more detailed relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:partOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'hasPart',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'partOf',
         'owner': 'Document',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:partOf',
         'title': 'part of'} })
    referencingOccurrence: Optional[list[str]] = Field(default=None, title="referencing occurrence", description="""The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity.  The more formal hasOtherRepresentation property can be used when an ontology about the subject exists.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'The subject thing is described in the object document. '
                        'Ideally, the document is public and its primary topic is the '
                        'thing. Although this property is not inverse-functional '
                        '(because the Occurrences are not canonical elements of a '
                        'formal ontology) this property allows to use public '
                        'documents, such as wikipedia pages, as indicators identity.  '
                        'The more formal hasOtherRepresentation property can be used '
                        'when an ontology about the subject exists.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:referencingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'referencingOccurrence',
         'owner': 'Document',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:referencingOccurrence',
         'title': 'referencing occurrence'} })
    hasFolder: Optional[list[str]] = Field(default=None, title="has folder", description="""Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or  suggest the folder for new documents related to the Thing or Class.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nfo#Folder'}},
         'description': 'Folders can be used to store information elements related to '
                        'a Thing or Class. This property can be used to connect a '
                        'Class or Thing to existing Folders. Implementations can '
                        'suggest annotations for documents stored inside these folders '
                        'or  suggest the folder for new documents related to the Thing '
                        'or Class.',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:hasFolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasFolder',
         'owner': 'Document',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasFolder',
         'title': 'has folder'} })
    wikiText: Optional[str] = Field(default=None, title="wiki text", description="""A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format).""", json_schema_extra = { "linkml_meta": {'description': 'A wiki-like free-text description of a Thing or a Class. The '
                        'text can be formatted using a limited set of HTML elements '
                        'and can contain links to other Things. The format is '
                        'described in detail in the WIF specification '
                        '(http://semanticweb.org/wiki/Wiki_Interchange_Format).',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:wikiText'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'wikiText',
         'owner': 'Document',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:wikiText',
         'title': 'wiki text'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'Document',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Document',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class BlogPost(Document):
    """
    A blog note. You just want to write something down right now and need a place to do that. Add a blog-note! This is an example class for a document type, there are more detailled ontologies to model Blog-Posts (like SIOC).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'pimo:BlogPost',
         'description': 'A blog note. You just want to write something down right now '
                        'and need a place to do that. Add a blog-note! This is an '
                        'example class for a document type, there are more detailled '
                        'ontologies to model Blog-Posts (like SIOC).',
         'exact_mappings': ['legacy_pimo:BlogPost'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['documents'],
         'is_a': 'Document',
         'name': 'BlogPost',
         'title': 'Blog Post'})

    datatypeProperty: Optional[list[str]] = Field(default=None, title="datatype property", description="""The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'description': 'The object of statements is a literal, resource, or datatype '
                        'value describing the subject thing. Users should be able to '
                        'edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:datatypeProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'datatypeProperty',
         'owner': 'BlogPost',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:datatypeProperty',
         'title': 'datatype property'} })
    groundingOccurrence: Optional[list[str]] = Field(default=None, title="grounding occurrence", description="""The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing,  one InformationElement can be the groundingOccurrence of only one Thing.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
         'description': 'The subject Thing represents the entity that is described in '
                        'the object InformationElement. The subject Thing is the '
                        'canonical, unique representation in the personal information '
                        'model for the entity described in the object. Multiple '
                        'InformationElements can be the grounding occurrence of the '
                        'same Thing,  one InformationElement can be the '
                        'groundingOccurrence of only one Thing.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:groundingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'groundingOccurrence',
         'owner': 'BlogPost',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:groundingOccurrence',
         'title': 'grounding occurrence'} })
    hasDeprecatedRepresentation: Optional[list[str]] = Field(default=None, title="has deprecated representation", description="""The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing was represented previously using the object '
                        'resource. This indicates that the object resource was a '
                        'duplicate representation of the subject and merged with the '
                        'subject. Implementations can use this property to resolve '
                        'dangling links in distributed system. When encountering '
                        'resources that are deprecated representations of a Thing, '
                        'they should be replaced with the Thing. The range is not '
                        'declared as we assume all knowledge about the object is gone, '
                        'including its rdf:type.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasDeprecatedRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasDeprecatedRepresentation',
         'owner': 'BlogPost',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasDeprecatedRepresentation',
         'title': 'has deprecated representation'} })
    hasOtherRepresentation: Optional[list[str]] = Field(default=None, title="has other representation", description="""hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. 
This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations).
This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object).
hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive).

For example, the URI of a  foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world.

TODO: rename this to subjectIndicatorRef to resemble topic maps ideas?""", json_schema_extra = { "linkml_meta": {'description': 'hasOtherRepresentation points from a Thing in your PIMO to a '
                        'thing in an ontology that represents the same real world '
                        'thing. \n'
                        'This means that the real world object O represented by an '
                        'instance I1 has additional representations (as instances '
                        'I2-In of different conceptualizations).\n'
                        'This means: IF (I_i represents O_j in Ontology_k) AND (I_m '
                        'represents O_n in Ontology_o) THEN (O_n and O_j are the same '
                        'object).\n'
                        'hasOtherRepresentation is a transitive relation, but not '
                        'equivalent (not symmetric nor reflexive).\n'
                        '\n'
                        'For example, the URI of a  foaf:Person representation '
                        'published on the web is a hasOtherRepresentation for the '
                        'person. This property is inverse functional, two Things from '
                        'two information models having the same hasOtherRepresentation '
                        'are considered to be representations of the same entity from '
                        'the real world.\n'
                        '\n'
                        'TODO: rename this to subjectIndicatorRef to resemble topic '
                        'maps ideas?',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasOtherRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'hasOtherRepresentation',
         'owner': 'BlogPost',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasOtherRepresentation',
         'title': 'has other representation',
         'transitive': True} })
    hasPart: Optional[list[str]] = Field(default=None, title="has part", description="""The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive""", json_schema_extra = { "linkml_meta": {'description': 'The object is part of the subject. Like a page is part of a '
                        'book or an engine is part of a car. You can make '
                        'sub-properties of this to reflect more detailed relations. '
                        'The semantics of this relations is the same as '
                        'skos:narrowerPartitive',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasPart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'partOf',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasPart',
         'owner': 'BlogPost',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:hasPart',
         'title': 'has part'} })
    hasTag: Optional[list[str]] = Field(default=None, title="has tag", description="""The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object.  Similar semantics as skos:subject.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#hasTag'],
         'description': "The subject's contents describes the object. Or the subject "
                        'can be seen as belonging to the thing described by the '
                        'object.  Similar semantics as skos:subject.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasTag'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isTagFor',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasTag',
         'owner': 'BlogPost',
         'range': 'Tag',
         'required': False,
         'slot_uri': 'pimo:hasTag',
         'title': 'has tag'} })
    isRelated: Optional[list[str]] = Field(default=None, title="is related", description="""The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isRelated'],
         'description': 'The thing is related to the other thing. Similar in meaning '
                        'to skos:related. Symmetric but not transitive.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:isRelated'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isRelated',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'isRelated',
         'owner': 'BlogPost',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isRelated',
         'title': 'is related'} })
    objectProperty: Optional[list[str]] = Field(default=None, title="object property", description="""The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'description': 'The object of statements is another Thing. Users should be '
                        'able to edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:objectProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'objectProperty',
         'owner': 'BlogPost',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:objectProperty',
         'title': 'object property'} })
    occurrence: Optional[list[str]] = Field(default=None, title="occurrence", description="""The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing is represented also in the object resource. '
                        'All facts added to the object resource are valid for the '
                        'subject thing. The subject is the canonical represtation of '
                        'the object. In particual, this implies when (?object ?p ?v) '
                        '-> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). '
                        'The class of the object is not defined, but should be '
                        'compatible with the class of the subject. Occurrence '
                        'relations can be inferred through same identifiers or '
                        'referencingOccurrence relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:occurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'occurrence',
         'owner': 'BlogPost',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:occurrence',
         'title': 'occurrence'} })
    partOf: Optional[list[str]] = Field(default=None, title="part of", description="""This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations.""", json_schema_extra = { "linkml_meta": {'description': 'This is part of the object. Like a page is part of a book or '
                        'an engine is part of a car. You can make sub-properties of '
                        'this to reflect more detailed relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:partOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'hasPart',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'partOf',
         'owner': 'BlogPost',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:partOf',
         'title': 'part of'} })
    referencingOccurrence: Optional[list[str]] = Field(default=None, title="referencing occurrence", description="""The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity.  The more formal hasOtherRepresentation property can be used when an ontology about the subject exists.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'The subject thing is described in the object document. '
                        'Ideally, the document is public and its primary topic is the '
                        'thing. Although this property is not inverse-functional '
                        '(because the Occurrences are not canonical elements of a '
                        'formal ontology) this property allows to use public '
                        'documents, such as wikipedia pages, as indicators identity.  '
                        'The more formal hasOtherRepresentation property can be used '
                        'when an ontology about the subject exists.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:referencingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'referencingOccurrence',
         'owner': 'BlogPost',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:referencingOccurrence',
         'title': 'referencing occurrence'} })
    hasFolder: Optional[list[str]] = Field(default=None, title="has folder", description="""Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or  suggest the folder for new documents related to the Thing or Class.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nfo#Folder'}},
         'description': 'Folders can be used to store information elements related to '
                        'a Thing or Class. This property can be used to connect a '
                        'Class or Thing to existing Folders. Implementations can '
                        'suggest annotations for documents stored inside these folders '
                        'or  suggest the folder for new documents related to the Thing '
                        'or Class.',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:hasFolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasFolder',
         'owner': 'BlogPost',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasFolder',
         'title': 'has folder'} })
    wikiText: Optional[str] = Field(default=None, title="wiki text", description="""A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format).""", json_schema_extra = { "linkml_meta": {'description': 'A wiki-like free-text description of a Thing or a Class. The '
                        'text can be formatted using a limited set of HTML elements '
                        'and can contain links to other Things. The format is '
                        'described in detail in the WIF specification '
                        '(http://semanticweb.org/wiki/Wiki_Interchange_Format).',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:wikiText'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'wikiText',
         'owner': 'BlogPost',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:wikiText',
         'title': 'wiki text'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'BlogPost',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'BlogPost',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Contract(Document):
    """
    A binding agreement between two or more persons that is enforceable by law. (Definition from SUMO). This is an example class for a document type, there are more detailled ontologies to model Contracts.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'pimo:Contract',
         'description': 'A binding agreement between two or more persons that is '
                        'enforceable by law. (Definition from SUMO). This is an '
                        'example class for a document type, there are more detailled '
                        'ontologies to model Contracts.',
         'exact_mappings': ['legacy_pimo:Contract'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['documents'],
         'is_a': 'Document',
         'name': 'Contract',
         'title': 'Contract'})

    datatypeProperty: Optional[list[str]] = Field(default=None, title="datatype property", description="""The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'description': 'The object of statements is a literal, resource, or datatype '
                        'value describing the subject thing. Users should be able to '
                        'edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:datatypeProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'datatypeProperty',
         'owner': 'Contract',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:datatypeProperty',
         'title': 'datatype property'} })
    groundingOccurrence: Optional[list[str]] = Field(default=None, title="grounding occurrence", description="""The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing,  one InformationElement can be the groundingOccurrence of only one Thing.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
         'description': 'The subject Thing represents the entity that is described in '
                        'the object InformationElement. The subject Thing is the '
                        'canonical, unique representation in the personal information '
                        'model for the entity described in the object. Multiple '
                        'InformationElements can be the grounding occurrence of the '
                        'same Thing,  one InformationElement can be the '
                        'groundingOccurrence of only one Thing.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:groundingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'groundingOccurrence',
         'owner': 'Contract',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:groundingOccurrence',
         'title': 'grounding occurrence'} })
    hasDeprecatedRepresentation: Optional[list[str]] = Field(default=None, title="has deprecated representation", description="""The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing was represented previously using the object '
                        'resource. This indicates that the object resource was a '
                        'duplicate representation of the subject and merged with the '
                        'subject. Implementations can use this property to resolve '
                        'dangling links in distributed system. When encountering '
                        'resources that are deprecated representations of a Thing, '
                        'they should be replaced with the Thing. The range is not '
                        'declared as we assume all knowledge about the object is gone, '
                        'including its rdf:type.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasDeprecatedRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasDeprecatedRepresentation',
         'owner': 'Contract',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasDeprecatedRepresentation',
         'title': 'has deprecated representation'} })
    hasOtherRepresentation: Optional[list[str]] = Field(default=None, title="has other representation", description="""hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. 
This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations).
This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object).
hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive).

For example, the URI of a  foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world.

TODO: rename this to subjectIndicatorRef to resemble topic maps ideas?""", json_schema_extra = { "linkml_meta": {'description': 'hasOtherRepresentation points from a Thing in your PIMO to a '
                        'thing in an ontology that represents the same real world '
                        'thing. \n'
                        'This means that the real world object O represented by an '
                        'instance I1 has additional representations (as instances '
                        'I2-In of different conceptualizations).\n'
                        'This means: IF (I_i represents O_j in Ontology_k) AND (I_m '
                        'represents O_n in Ontology_o) THEN (O_n and O_j are the same '
                        'object).\n'
                        'hasOtherRepresentation is a transitive relation, but not '
                        'equivalent (not symmetric nor reflexive).\n'
                        '\n'
                        'For example, the URI of a  foaf:Person representation '
                        'published on the web is a hasOtherRepresentation for the '
                        'person. This property is inverse functional, two Things from '
                        'two information models having the same hasOtherRepresentation '
                        'are considered to be representations of the same entity from '
                        'the real world.\n'
                        '\n'
                        'TODO: rename this to subjectIndicatorRef to resemble topic '
                        'maps ideas?',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasOtherRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'hasOtherRepresentation',
         'owner': 'Contract',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasOtherRepresentation',
         'title': 'has other representation',
         'transitive': True} })
    hasPart: Optional[list[str]] = Field(default=None, title="has part", description="""The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive""", json_schema_extra = { "linkml_meta": {'description': 'The object is part of the subject. Like a page is part of a '
                        'book or an engine is part of a car. You can make '
                        'sub-properties of this to reflect more detailed relations. '
                        'The semantics of this relations is the same as '
                        'skos:narrowerPartitive',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasPart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'partOf',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasPart',
         'owner': 'Contract',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:hasPart',
         'title': 'has part'} })
    hasTag: Optional[list[str]] = Field(default=None, title="has tag", description="""The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object.  Similar semantics as skos:subject.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#hasTag'],
         'description': "The subject's contents describes the object. Or the subject "
                        'can be seen as belonging to the thing described by the '
                        'object.  Similar semantics as skos:subject.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasTag'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isTagFor',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasTag',
         'owner': 'Contract',
         'range': 'Tag',
         'required': False,
         'slot_uri': 'pimo:hasTag',
         'title': 'has tag'} })
    isRelated: Optional[list[str]] = Field(default=None, title="is related", description="""The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isRelated'],
         'description': 'The thing is related to the other thing. Similar in meaning '
                        'to skos:related. Symmetric but not transitive.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:isRelated'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isRelated',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'isRelated',
         'owner': 'Contract',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isRelated',
         'title': 'is related'} })
    objectProperty: Optional[list[str]] = Field(default=None, title="object property", description="""The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'description': 'The object of statements is another Thing. Users should be '
                        'able to edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:objectProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'objectProperty',
         'owner': 'Contract',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:objectProperty',
         'title': 'object property'} })
    occurrence: Optional[list[str]] = Field(default=None, title="occurrence", description="""The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing is represented also in the object resource. '
                        'All facts added to the object resource are valid for the '
                        'subject thing. The subject is the canonical represtation of '
                        'the object. In particual, this implies when (?object ?p ?v) '
                        '-> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). '
                        'The class of the object is not defined, but should be '
                        'compatible with the class of the subject. Occurrence '
                        'relations can be inferred through same identifiers or '
                        'referencingOccurrence relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:occurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'occurrence',
         'owner': 'Contract',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:occurrence',
         'title': 'occurrence'} })
    partOf: Optional[list[str]] = Field(default=None, title="part of", description="""This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations.""", json_schema_extra = { "linkml_meta": {'description': 'This is part of the object. Like a page is part of a book or '
                        'an engine is part of a car. You can make sub-properties of '
                        'this to reflect more detailed relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:partOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'hasPart',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'partOf',
         'owner': 'Contract',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:partOf',
         'title': 'part of'} })
    referencingOccurrence: Optional[list[str]] = Field(default=None, title="referencing occurrence", description="""The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity.  The more formal hasOtherRepresentation property can be used when an ontology about the subject exists.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'The subject thing is described in the object document. '
                        'Ideally, the document is public and its primary topic is the '
                        'thing. Although this property is not inverse-functional '
                        '(because the Occurrences are not canonical elements of a '
                        'formal ontology) this property allows to use public '
                        'documents, such as wikipedia pages, as indicators identity.  '
                        'The more formal hasOtherRepresentation property can be used '
                        'when an ontology about the subject exists.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:referencingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'referencingOccurrence',
         'owner': 'Contract',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:referencingOccurrence',
         'title': 'referencing occurrence'} })
    hasFolder: Optional[list[str]] = Field(default=None, title="has folder", description="""Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or  suggest the folder for new documents related to the Thing or Class.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nfo#Folder'}},
         'description': 'Folders can be used to store information elements related to '
                        'a Thing or Class. This property can be used to connect a '
                        'Class or Thing to existing Folders. Implementations can '
                        'suggest annotations for documents stored inside these folders '
                        'or  suggest the folder for new documents related to the Thing '
                        'or Class.',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:hasFolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasFolder',
         'owner': 'Contract',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasFolder',
         'title': 'has folder'} })
    wikiText: Optional[str] = Field(default=None, title="wiki text", description="""A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format).""", json_schema_extra = { "linkml_meta": {'description': 'A wiki-like free-text description of a Thing or a Class. The '
                        'text can be formatted using a limited set of HTML elements '
                        'and can contain links to other Things. The format is '
                        'described in detail in the WIF specification '
                        '(http://semanticweb.org/wiki/Wiki_Interchange_Format).',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:wikiText'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'wikiText',
         'owner': 'Contract',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:wikiText',
         'title': 'wiki text'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'Contract',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Contract',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Note(Document):
    """
    A note. The textual contents of the note should be expressed in the nao:description value of the note.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'pimo:Note',
         'description': 'A note. The textual contents of the note should be expressed '
                        'in the nao:description value of the note.',
         'exact_mappings': ['legacy_pimo:Note'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['documents'],
         'is_a': 'Document',
         'name': 'Note',
         'title': 'Note'})

    datatypeProperty: Optional[list[str]] = Field(default=None, title="datatype property", description="""The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'description': 'The object of statements is a literal, resource, or datatype '
                        'value describing the subject thing. Users should be able to '
                        'edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:datatypeProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'datatypeProperty',
         'owner': 'Note',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:datatypeProperty',
         'title': 'datatype property'} })
    groundingOccurrence: Optional[list[str]] = Field(default=None, title="grounding occurrence", description="""The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing,  one InformationElement can be the groundingOccurrence of only one Thing.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
         'description': 'The subject Thing represents the entity that is described in '
                        'the object InformationElement. The subject Thing is the '
                        'canonical, unique representation in the personal information '
                        'model for the entity described in the object. Multiple '
                        'InformationElements can be the grounding occurrence of the '
                        'same Thing,  one InformationElement can be the '
                        'groundingOccurrence of only one Thing.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:groundingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'groundingOccurrence',
         'owner': 'Note',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:groundingOccurrence',
         'title': 'grounding occurrence'} })
    hasDeprecatedRepresentation: Optional[list[str]] = Field(default=None, title="has deprecated representation", description="""The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing was represented previously using the object '
                        'resource. This indicates that the object resource was a '
                        'duplicate representation of the subject and merged with the '
                        'subject. Implementations can use this property to resolve '
                        'dangling links in distributed system. When encountering '
                        'resources that are deprecated representations of a Thing, '
                        'they should be replaced with the Thing. The range is not '
                        'declared as we assume all knowledge about the object is gone, '
                        'including its rdf:type.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasDeprecatedRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasDeprecatedRepresentation',
         'owner': 'Note',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasDeprecatedRepresentation',
         'title': 'has deprecated representation'} })
    hasOtherRepresentation: Optional[list[str]] = Field(default=None, title="has other representation", description="""hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. 
This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations).
This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object).
hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive).

For example, the URI of a  foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world.

TODO: rename this to subjectIndicatorRef to resemble topic maps ideas?""", json_schema_extra = { "linkml_meta": {'description': 'hasOtherRepresentation points from a Thing in your PIMO to a '
                        'thing in an ontology that represents the same real world '
                        'thing. \n'
                        'This means that the real world object O represented by an '
                        'instance I1 has additional representations (as instances '
                        'I2-In of different conceptualizations).\n'
                        'This means: IF (I_i represents O_j in Ontology_k) AND (I_m '
                        'represents O_n in Ontology_o) THEN (O_n and O_j are the same '
                        'object).\n'
                        'hasOtherRepresentation is a transitive relation, but not '
                        'equivalent (not symmetric nor reflexive).\n'
                        '\n'
                        'For example, the URI of a  foaf:Person representation '
                        'published on the web is a hasOtherRepresentation for the '
                        'person. This property is inverse functional, two Things from '
                        'two information models having the same hasOtherRepresentation '
                        'are considered to be representations of the same entity from '
                        'the real world.\n'
                        '\n'
                        'TODO: rename this to subjectIndicatorRef to resemble topic '
                        'maps ideas?',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasOtherRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'hasOtherRepresentation',
         'owner': 'Note',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasOtherRepresentation',
         'title': 'has other representation',
         'transitive': True} })
    hasPart: Optional[list[str]] = Field(default=None, title="has part", description="""The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive""", json_schema_extra = { "linkml_meta": {'description': 'The object is part of the subject. Like a page is part of a '
                        'book or an engine is part of a car. You can make '
                        'sub-properties of this to reflect more detailed relations. '
                        'The semantics of this relations is the same as '
                        'skos:narrowerPartitive',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasPart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'partOf',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasPart',
         'owner': 'Note',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:hasPart',
         'title': 'has part'} })
    hasTag: Optional[list[str]] = Field(default=None, title="has tag", description="""The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object.  Similar semantics as skos:subject.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#hasTag'],
         'description': "The subject's contents describes the object. Or the subject "
                        'can be seen as belonging to the thing described by the '
                        'object.  Similar semantics as skos:subject.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasTag'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isTagFor',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasTag',
         'owner': 'Note',
         'range': 'Tag',
         'required': False,
         'slot_uri': 'pimo:hasTag',
         'title': 'has tag'} })
    isRelated: Optional[list[str]] = Field(default=None, title="is related", description="""The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isRelated'],
         'description': 'The thing is related to the other thing. Similar in meaning '
                        'to skos:related. Symmetric but not transitive.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:isRelated'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isRelated',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'isRelated',
         'owner': 'Note',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isRelated',
         'title': 'is related'} })
    objectProperty: Optional[list[str]] = Field(default=None, title="object property", description="""The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'description': 'The object of statements is another Thing. Users should be '
                        'able to edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:objectProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'objectProperty',
         'owner': 'Note',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:objectProperty',
         'title': 'object property'} })
    occurrence: Optional[list[str]] = Field(default=None, title="occurrence", description="""The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing is represented also in the object resource. '
                        'All facts added to the object resource are valid for the '
                        'subject thing. The subject is the canonical represtation of '
                        'the object. In particual, this implies when (?object ?p ?v) '
                        '-> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). '
                        'The class of the object is not defined, but should be '
                        'compatible with the class of the subject. Occurrence '
                        'relations can be inferred through same identifiers or '
                        'referencingOccurrence relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:occurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'occurrence',
         'owner': 'Note',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:occurrence',
         'title': 'occurrence'} })
    partOf: Optional[list[str]] = Field(default=None, title="part of", description="""This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations.""", json_schema_extra = { "linkml_meta": {'description': 'This is part of the object. Like a page is part of a book or '
                        'an engine is part of a car. You can make sub-properties of '
                        'this to reflect more detailed relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:partOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'hasPart',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'partOf',
         'owner': 'Note',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:partOf',
         'title': 'part of'} })
    referencingOccurrence: Optional[list[str]] = Field(default=None, title="referencing occurrence", description="""The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity.  The more formal hasOtherRepresentation property can be used when an ontology about the subject exists.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'The subject thing is described in the object document. '
                        'Ideally, the document is public and its primary topic is the '
                        'thing. Although this property is not inverse-functional '
                        '(because the Occurrences are not canonical elements of a '
                        'formal ontology) this property allows to use public '
                        'documents, such as wikipedia pages, as indicators identity.  '
                        'The more formal hasOtherRepresentation property can be used '
                        'when an ontology about the subject exists.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:referencingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'referencingOccurrence',
         'owner': 'Note',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:referencingOccurrence',
         'title': 'referencing occurrence'} })
    hasFolder: Optional[list[str]] = Field(default=None, title="has folder", description="""Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or  suggest the folder for new documents related to the Thing or Class.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nfo#Folder'}},
         'description': 'Folders can be used to store information elements related to '
                        'a Thing or Class. This property can be used to connect a '
                        'Class or Thing to existing Folders. Implementations can '
                        'suggest annotations for documents stored inside these folders '
                        'or  suggest the folder for new documents related to the Thing '
                        'or Class.',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:hasFolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasFolder',
         'owner': 'Note',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasFolder',
         'title': 'has folder'} })
    wikiText: Optional[str] = Field(default=None, title="wiki text", description="""A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format).""", json_schema_extra = { "linkml_meta": {'description': 'A wiki-like free-text description of a Thing or a Class. The '
                        'text can be formatted using a limited set of HTML elements '
                        'and can contain links to other Things. The format is '
                        'described in detail in the WIF specification '
                        '(http://semanticweb.org/wiki/Wiki_Interchange_Format).',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:wikiText'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'wikiText',
         'owner': 'Note',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:wikiText',
         'title': 'wiki text'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'Note',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Note',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Organization(Locatable, Agent):
    """
    An administrative and functional structure (as a business or a political party). (Definition from Merriam-Webster)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'pimo:Organization',
         'description': 'An administrative and functional structure (as a business or '
                        'a political party). (Definition from Merriam-Webster)',
         'exact_mappings': ['legacy_pimo:Organization'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['people_and_organisations'],
         'is_a': 'Agent',
         'mixins': ['Locatable'],
         'name': 'Organization',
         'slots': ['hasOrganizationMember'],
         'title': 'Organization'})

    hasOrganizationMember: Optional[list[str]] = Field(default=None, title="organization has member", description="""The subject organization has the object person or organization (Agent) as a member.""", json_schema_extra = { "linkml_meta": {'description': 'The subject organization has the object person or '
                        'organization (Agent) as a member.',
         'domain': 'Organization',
         'domain_of': ['Organization'],
         'exact_mappings': ['legacy_pimo:hasOrganizationMember'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['people_and_organisations'],
         'inverse': 'isOrganizationMemberOf',
         'is_a': 'hasPart',
         'multivalued': True,
         'name': 'hasOrganizationMember',
         'owner': 'Organization',
         'range': 'Agent',
         'required': False,
         'slot_uri': 'pimo:hasOrganizationMember',
         'title': 'organization has member'} })
    hasLocation: Optional[list[str]] = Field(default=None, title="has location", description="""The subject thing is currently located at the object location.""", json_schema_extra = { "linkml_meta": {'description': 'The subject thing is currently located at the object '
                        'location.',
         'domain': 'Locatable',
         'domain_of': ['Locatable'],
         'exact_mappings': ['legacy_pimo:hasLocation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'inverse': 'isLocationOf',
         'is_a': 'isRelated',
         'multivalued': True,
         'name': 'hasLocation',
         'owner': 'Organization',
         'range': 'Location',
         'required': False,
         'slot_uri': 'pimo:hasLocation',
         'title': 'has location'} })
    createdPimo: Optional[list[str]] = Field(default=None, title="created Pimo", description="""The creator of the Personal Information Model. The human being whose mental models are represented in the PIMO.""", json_schema_extra = { "linkml_meta": {'description': 'The creator of the Personal Information Model. The human '
                        'being whose mental models are represented in the PIMO.',
         'domain': 'Agent',
         'domain_of': ['Agent'],
         'exact_mappings': ['legacy_pimo:createdPimo'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['people_and_organisations'],
         'inverse': 'creator',
         'multivalued': True,
         'name': 'createdPimo',
         'owner': 'Organization',
         'range': 'PersonalInformationModel',
         'required': False,
         'slot_uri': 'pimo:createdPimo',
         'title': 'created Pimo'} })
    isOrganizationMemberOf: Optional[list[str]] = Field(default=None, title="is member of organization", description="""The subject person or organozation (Agent) is member of the object organization.""", json_schema_extra = { "linkml_meta": {'description': 'The subject person or organozation (Agent) is member of the '
                        'object organization.',
         'domain': 'Agent',
         'domain_of': ['Agent'],
         'exact_mappings': ['legacy_pimo:isOrganizationMemberOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['people_and_organisations'],
         'inverse': 'hasOrganizationMember',
         'is_a': 'partOf',
         'multivalued': True,
         'name': 'isOrganizationMemberOf',
         'owner': 'Organization',
         'range': 'Organization',
         'required': False,
         'slot_uri': 'pimo:isOrganizationMemberOf',
         'title': 'is member of organization'} })
    datatypeProperty: Optional[list[str]] = Field(default=None, title="datatype property", description="""The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'description': 'The object of statements is a literal, resource, or datatype '
                        'value describing the subject thing. Users should be able to '
                        'edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:datatypeProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'datatypeProperty',
         'owner': 'Organization',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:datatypeProperty',
         'title': 'datatype property'} })
    groundingOccurrence: Optional[list[str]] = Field(default=None, title="grounding occurrence", description="""The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing,  one InformationElement can be the groundingOccurrence of only one Thing.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
         'description': 'The subject Thing represents the entity that is described in '
                        'the object InformationElement. The subject Thing is the '
                        'canonical, unique representation in the personal information '
                        'model for the entity described in the object. Multiple '
                        'InformationElements can be the grounding occurrence of the '
                        'same Thing,  one InformationElement can be the '
                        'groundingOccurrence of only one Thing.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:groundingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'groundingOccurrence',
         'owner': 'Organization',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:groundingOccurrence',
         'title': 'grounding occurrence'} })
    hasDeprecatedRepresentation: Optional[list[str]] = Field(default=None, title="has deprecated representation", description="""The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing was represented previously using the object '
                        'resource. This indicates that the object resource was a '
                        'duplicate representation of the subject and merged with the '
                        'subject. Implementations can use this property to resolve '
                        'dangling links in distributed system. When encountering '
                        'resources that are deprecated representations of a Thing, '
                        'they should be replaced with the Thing. The range is not '
                        'declared as we assume all knowledge about the object is gone, '
                        'including its rdf:type.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasDeprecatedRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasDeprecatedRepresentation',
         'owner': 'Organization',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasDeprecatedRepresentation',
         'title': 'has deprecated representation'} })
    hasOtherRepresentation: Optional[list[str]] = Field(default=None, title="has other representation", description="""hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. 
This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations).
This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object).
hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive).

For example, the URI of a  foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world.

TODO: rename this to subjectIndicatorRef to resemble topic maps ideas?""", json_schema_extra = { "linkml_meta": {'description': 'hasOtherRepresentation points from a Thing in your PIMO to a '
                        'thing in an ontology that represents the same real world '
                        'thing. \n'
                        'This means that the real world object O represented by an '
                        'instance I1 has additional representations (as instances '
                        'I2-In of different conceptualizations).\n'
                        'This means: IF (I_i represents O_j in Ontology_k) AND (I_m '
                        'represents O_n in Ontology_o) THEN (O_n and O_j are the same '
                        'object).\n'
                        'hasOtherRepresentation is a transitive relation, but not '
                        'equivalent (not symmetric nor reflexive).\n'
                        '\n'
                        'For example, the URI of a  foaf:Person representation '
                        'published on the web is a hasOtherRepresentation for the '
                        'person. This property is inverse functional, two Things from '
                        'two information models having the same hasOtherRepresentation '
                        'are considered to be representations of the same entity from '
                        'the real world.\n'
                        '\n'
                        'TODO: rename this to subjectIndicatorRef to resemble topic '
                        'maps ideas?',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasOtherRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'hasOtherRepresentation',
         'owner': 'Organization',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasOtherRepresentation',
         'title': 'has other representation',
         'transitive': True} })
    hasPart: Optional[list[str]] = Field(default=None, title="has part", description="""The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive""", json_schema_extra = { "linkml_meta": {'description': 'The object is part of the subject. Like a page is part of a '
                        'book or an engine is part of a car. You can make '
                        'sub-properties of this to reflect more detailed relations. '
                        'The semantics of this relations is the same as '
                        'skos:narrowerPartitive',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasPart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'partOf',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasPart',
         'owner': 'Organization',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:hasPart',
         'title': 'has part'} })
    hasTag: Optional[list[str]] = Field(default=None, title="has tag", description="""The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object.  Similar semantics as skos:subject.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#hasTag'],
         'description': "The subject's contents describes the object. Or the subject "
                        'can be seen as belonging to the thing described by the '
                        'object.  Similar semantics as skos:subject.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasTag'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isTagFor',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasTag',
         'owner': 'Organization',
         'range': 'Tag',
         'required': False,
         'slot_uri': 'pimo:hasTag',
         'title': 'has tag'} })
    isRelated: Optional[list[str]] = Field(default=None, title="is related", description="""The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isRelated'],
         'description': 'The thing is related to the other thing. Similar in meaning '
                        'to skos:related. Symmetric but not transitive.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:isRelated'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isRelated',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'isRelated',
         'owner': 'Organization',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isRelated',
         'title': 'is related'} })
    objectProperty: Optional[list[str]] = Field(default=None, title="object property", description="""The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'description': 'The object of statements is another Thing. Users should be '
                        'able to edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:objectProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'objectProperty',
         'owner': 'Organization',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:objectProperty',
         'title': 'object property'} })
    occurrence: Optional[list[str]] = Field(default=None, title="occurrence", description="""The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing is represented also in the object resource. '
                        'All facts added to the object resource are valid for the '
                        'subject thing. The subject is the canonical represtation of '
                        'the object. In particual, this implies when (?object ?p ?v) '
                        '-> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). '
                        'The class of the object is not defined, but should be '
                        'compatible with the class of the subject. Occurrence '
                        'relations can be inferred through same identifiers or '
                        'referencingOccurrence relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:occurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'occurrence',
         'owner': 'Organization',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:occurrence',
         'title': 'occurrence'} })
    partOf: Optional[list[str]] = Field(default=None, title="part of", description="""This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations.""", json_schema_extra = { "linkml_meta": {'description': 'This is part of the object. Like a page is part of a book or '
                        'an engine is part of a car. You can make sub-properties of '
                        'this to reflect more detailed relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:partOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'hasPart',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'partOf',
         'owner': 'Organization',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:partOf',
         'title': 'part of'} })
    referencingOccurrence: Optional[list[str]] = Field(default=None, title="referencing occurrence", description="""The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity.  The more formal hasOtherRepresentation property can be used when an ontology about the subject exists.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'The subject thing is described in the object document. '
                        'Ideally, the document is public and its primary topic is the '
                        'thing. Although this property is not inverse-functional '
                        '(because the Occurrences are not canonical elements of a '
                        'formal ontology) this property allows to use public '
                        'documents, such as wikipedia pages, as indicators identity.  '
                        'The more formal hasOtherRepresentation property can be used '
                        'when an ontology about the subject exists.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:referencingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'referencingOccurrence',
         'owner': 'Organization',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:referencingOccurrence',
         'title': 'referencing occurrence'} })
    hasFolder: Optional[list[str]] = Field(default=None, title="has folder", description="""Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or  suggest the folder for new documents related to the Thing or Class.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nfo#Folder'}},
         'description': 'Folders can be used to store information elements related to '
                        'a Thing or Class. This property can be used to connect a '
                        'Class or Thing to existing Folders. Implementations can '
                        'suggest annotations for documents stored inside these folders '
                        'or  suggest the folder for new documents related to the Thing '
                        'or Class.',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:hasFolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasFolder',
         'owner': 'Organization',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasFolder',
         'title': 'has folder'} })
    wikiText: Optional[str] = Field(default=None, title="wiki text", description="""A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format).""", json_schema_extra = { "linkml_meta": {'description': 'A wiki-like free-text description of a Thing or a Class. The '
                        'text can be formatted using a limited set of HTML elements '
                        'and can contain links to other Things. The format is '
                        'described in detail in the WIF specification '
                        '(http://semanticweb.org/wiki/Wiki_Interchange_Format).',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:wikiText'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'wikiText',
         'owner': 'Organization',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:wikiText',
         'title': 'wiki text'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'Organization',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Organization',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Person(Locatable, Agent):
    """
    Represents a person. Either living, dead, real or imaginary. (Definition from foaf:Person)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/nao#Party'],
         'class_uri': 'pimo:Person',
         'description': 'Represents a person. Either living, dead, real or imaginary. '
                        '(Definition from foaf:Person)',
         'exact_mappings': ['legacy_pimo:Person'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['people_and_organisations'],
         'is_a': 'Agent',
         'mixins': ['Locatable'],
         'name': 'Person',
         'slots': ['attends', 'jabberId'],
         'title': 'Person'})

    attends: Optional[list[str]] = Field(default=None, title="attends event", description="""A person attends a social event.""", json_schema_extra = { "linkml_meta": {'description': 'A person attends a social event.',
         'domain': 'Person',
         'domain_of': ['Person'],
         'exact_mappings': ['legacy_pimo:attends'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['people_and_organisations'],
         'inverse': 'attendee',
         'is_a': 'isRelated',
         'multivalued': True,
         'name': 'attends',
         'owner': 'Person',
         'range': 'SocialEvent',
         'required': False,
         'slot_uri': 'pimo:attends',
         'title': 'attends event'} })
    jabberId: Optional[str] = Field(default=None, title="jabber ID of the user", description="""Jabber-ID of the user. Used to communicate amongst peers in the social scenario of the semantic desktop. Use the xmpp node identifier as specified by RFC3920, see http://www.xmpp.org/specs/rfc3920.html#addressing-node. The format is the same as e-mail addresses: username@hostname.""", json_schema_extra = { "linkml_meta": {'description': 'Jabber-ID of the user. Used to communicate amongst peers in '
                        'the social scenario of the semantic desktop. Use the xmpp '
                        'node identifier as specified by RFC3920, see '
                        'http://www.xmpp.org/specs/rfc3920.html#addressing-node. The '
                        'format is the same as e-mail addresses: username@hostname.',
         'domain': 'Person',
         'domain_of': ['Person'],
         'exact_mappings': ['legacy_pimo:jabberId'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['people_and_organisations'],
         'multivalued': False,
         'name': 'jabberId',
         'owner': 'Person',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:jabberId',
         'title': 'jabber ID of the user'} })
    hasLocation: Optional[list[str]] = Field(default=None, title="has location", description="""The subject thing is currently located at the object location.""", json_schema_extra = { "linkml_meta": {'description': 'The subject thing is currently located at the object '
                        'location.',
         'domain': 'Locatable',
         'domain_of': ['Locatable'],
         'exact_mappings': ['legacy_pimo:hasLocation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'inverse': 'isLocationOf',
         'is_a': 'isRelated',
         'multivalued': True,
         'name': 'hasLocation',
         'owner': 'Person',
         'range': 'Location',
         'required': False,
         'slot_uri': 'pimo:hasLocation',
         'title': 'has location'} })
    createdPimo: Optional[list[str]] = Field(default=None, title="created Pimo", description="""The creator of the Personal Information Model. The human being whose mental models are represented in the PIMO.""", json_schema_extra = { "linkml_meta": {'description': 'The creator of the Personal Information Model. The human '
                        'being whose mental models are represented in the PIMO.',
         'domain': 'Agent',
         'domain_of': ['Agent'],
         'exact_mappings': ['legacy_pimo:createdPimo'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['people_and_organisations'],
         'inverse': 'creator',
         'multivalued': True,
         'name': 'createdPimo',
         'owner': 'Person',
         'range': 'PersonalInformationModel',
         'required': False,
         'slot_uri': 'pimo:createdPimo',
         'title': 'created Pimo'} })
    isOrganizationMemberOf: Optional[list[str]] = Field(default=None, title="is member of organization", description="""The subject person or organozation (Agent) is member of the object organization.""", json_schema_extra = { "linkml_meta": {'description': 'The subject person or organozation (Agent) is member of the '
                        'object organization.',
         'domain': 'Agent',
         'domain_of': ['Agent'],
         'exact_mappings': ['legacy_pimo:isOrganizationMemberOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['people_and_organisations'],
         'inverse': 'hasOrganizationMember',
         'is_a': 'partOf',
         'multivalued': True,
         'name': 'isOrganizationMemberOf',
         'owner': 'Person',
         'range': 'Organization',
         'required': False,
         'slot_uri': 'pimo:isOrganizationMemberOf',
         'title': 'is member of organization'} })
    datatypeProperty: Optional[list[str]] = Field(default=None, title="datatype property", description="""The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'description': 'The object of statements is a literal, resource, or datatype '
                        'value describing the subject thing. Users should be able to '
                        'edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:datatypeProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'datatypeProperty',
         'owner': 'Person',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:datatypeProperty',
         'title': 'datatype property'} })
    groundingOccurrence: Optional[list[str]] = Field(default=None, title="grounding occurrence", description="""The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing,  one InformationElement can be the groundingOccurrence of only one Thing.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
         'description': 'The subject Thing represents the entity that is described in '
                        'the object InformationElement. The subject Thing is the '
                        'canonical, unique representation in the personal information '
                        'model for the entity described in the object. Multiple '
                        'InformationElements can be the grounding occurrence of the '
                        'same Thing,  one InformationElement can be the '
                        'groundingOccurrence of only one Thing.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:groundingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'groundingOccurrence',
         'owner': 'Person',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:groundingOccurrence',
         'title': 'grounding occurrence'} })
    hasDeprecatedRepresentation: Optional[list[str]] = Field(default=None, title="has deprecated representation", description="""The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing was represented previously using the object '
                        'resource. This indicates that the object resource was a '
                        'duplicate representation of the subject and merged with the '
                        'subject. Implementations can use this property to resolve '
                        'dangling links in distributed system. When encountering '
                        'resources that are deprecated representations of a Thing, '
                        'they should be replaced with the Thing. The range is not '
                        'declared as we assume all knowledge about the object is gone, '
                        'including its rdf:type.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasDeprecatedRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasDeprecatedRepresentation',
         'owner': 'Person',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasDeprecatedRepresentation',
         'title': 'has deprecated representation'} })
    hasOtherRepresentation: Optional[list[str]] = Field(default=None, title="has other representation", description="""hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. 
This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations).
This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object).
hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive).

For example, the URI of a  foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world.

TODO: rename this to subjectIndicatorRef to resemble topic maps ideas?""", json_schema_extra = { "linkml_meta": {'description': 'hasOtherRepresentation points from a Thing in your PIMO to a '
                        'thing in an ontology that represents the same real world '
                        'thing. \n'
                        'This means that the real world object O represented by an '
                        'instance I1 has additional representations (as instances '
                        'I2-In of different conceptualizations).\n'
                        'This means: IF (I_i represents O_j in Ontology_k) AND (I_m '
                        'represents O_n in Ontology_o) THEN (O_n and O_j are the same '
                        'object).\n'
                        'hasOtherRepresentation is a transitive relation, but not '
                        'equivalent (not symmetric nor reflexive).\n'
                        '\n'
                        'For example, the URI of a  foaf:Person representation '
                        'published on the web is a hasOtherRepresentation for the '
                        'person. This property is inverse functional, two Things from '
                        'two information models having the same hasOtherRepresentation '
                        'are considered to be representations of the same entity from '
                        'the real world.\n'
                        '\n'
                        'TODO: rename this to subjectIndicatorRef to resemble topic '
                        'maps ideas?',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasOtherRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'hasOtherRepresentation',
         'owner': 'Person',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasOtherRepresentation',
         'title': 'has other representation',
         'transitive': True} })
    hasPart: Optional[list[str]] = Field(default=None, title="has part", description="""The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive""", json_schema_extra = { "linkml_meta": {'description': 'The object is part of the subject. Like a page is part of a '
                        'book or an engine is part of a car. You can make '
                        'sub-properties of this to reflect more detailed relations. '
                        'The semantics of this relations is the same as '
                        'skos:narrowerPartitive',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasPart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'partOf',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasPart',
         'owner': 'Person',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:hasPart',
         'title': 'has part'} })
    hasTag: Optional[list[str]] = Field(default=None, title="has tag", description="""The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object.  Similar semantics as skos:subject.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#hasTag'],
         'description': "The subject's contents describes the object. Or the subject "
                        'can be seen as belonging to the thing described by the '
                        'object.  Similar semantics as skos:subject.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasTag'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isTagFor',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasTag',
         'owner': 'Person',
         'range': 'Tag',
         'required': False,
         'slot_uri': 'pimo:hasTag',
         'title': 'has tag'} })
    isRelated: Optional[list[str]] = Field(default=None, title="is related", description="""The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isRelated'],
         'description': 'The thing is related to the other thing. Similar in meaning '
                        'to skos:related. Symmetric but not transitive.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:isRelated'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isRelated',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'isRelated',
         'owner': 'Person',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isRelated',
         'title': 'is related'} })
    objectProperty: Optional[list[str]] = Field(default=None, title="object property", description="""The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'description': 'The object of statements is another Thing. Users should be '
                        'able to edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:objectProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'objectProperty',
         'owner': 'Person',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:objectProperty',
         'title': 'object property'} })
    occurrence: Optional[list[str]] = Field(default=None, title="occurrence", description="""The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing is represented also in the object resource. '
                        'All facts added to the object resource are valid for the '
                        'subject thing. The subject is the canonical represtation of '
                        'the object. In particual, this implies when (?object ?p ?v) '
                        '-> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). '
                        'The class of the object is not defined, but should be '
                        'compatible with the class of the subject. Occurrence '
                        'relations can be inferred through same identifiers or '
                        'referencingOccurrence relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:occurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'occurrence',
         'owner': 'Person',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:occurrence',
         'title': 'occurrence'} })
    partOf: Optional[list[str]] = Field(default=None, title="part of", description="""This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations.""", json_schema_extra = { "linkml_meta": {'description': 'This is part of the object. Like a page is part of a book or '
                        'an engine is part of a car. You can make sub-properties of '
                        'this to reflect more detailed relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:partOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'hasPart',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'partOf',
         'owner': 'Person',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:partOf',
         'title': 'part of'} })
    referencingOccurrence: Optional[list[str]] = Field(default=None, title="referencing occurrence", description="""The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity.  The more formal hasOtherRepresentation property can be used when an ontology about the subject exists.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'The subject thing is described in the object document. '
                        'Ideally, the document is public and its primary topic is the '
                        'thing. Although this property is not inverse-functional '
                        '(because the Occurrences are not canonical elements of a '
                        'formal ontology) this property allows to use public '
                        'documents, such as wikipedia pages, as indicators identity.  '
                        'The more formal hasOtherRepresentation property can be used '
                        'when an ontology about the subject exists.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:referencingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'referencingOccurrence',
         'owner': 'Person',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:referencingOccurrence',
         'title': 'referencing occurrence'} })
    hasFolder: Optional[list[str]] = Field(default=None, title="has folder", description="""Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or  suggest the folder for new documents related to the Thing or Class.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nfo#Folder'}},
         'description': 'Folders can be used to store information elements related to '
                        'a Thing or Class. This property can be used to connect a '
                        'Class or Thing to existing Folders. Implementations can '
                        'suggest annotations for documents stored inside these folders '
                        'or  suggest the folder for new documents related to the Thing '
                        'or Class.',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:hasFolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasFolder',
         'owner': 'Person',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasFolder',
         'title': 'has folder'} })
    wikiText: Optional[str] = Field(default=None, title="wiki text", description="""A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format).""", json_schema_extra = { "linkml_meta": {'description': 'A wiki-like free-text description of a Thing or a Class. The '
                        'text can be formatted using a limited set of HTML elements '
                        'and can contain links to other Things. The format is '
                        'described in detail in the WIF specification '
                        '(http://semanticweb.org/wiki/Wiki_Interchange_Format).',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:wikiText'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'wikiText',
         'owner': 'Person',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:wikiText',
         'title': 'wiki text'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'Person',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Person',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class PersonGroup(Collection, Agent):
    """
    A group of Persons. They are connected to each other by sharing a common attribute, for example they all belong to the same organization or have a common interest. Refer to pimo:Collection for more information about defining collections.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'pimo:PersonGroup',
         'description': 'A group of Persons. They are connected to each other by '
                        'sharing a common attribute, for example they all belong to '
                        'the same organization or have a common interest. Refer to '
                        'pimo:Collection for more information about defining '
                        'collections.',
         'exact_mappings': ['legacy_pimo:PersonGroup'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['people_and_organisations'],
         'is_a': 'Agent',
         'mixins': ['Collection'],
         'name': 'PersonGroup',
         'title': 'Group of Persons'})

    createdPimo: Optional[list[str]] = Field(default=None, title="created Pimo", description="""The creator of the Personal Information Model. The human being whose mental models are represented in the PIMO.""", json_schema_extra = { "linkml_meta": {'description': 'The creator of the Personal Information Model. The human '
                        'being whose mental models are represented in the PIMO.',
         'domain': 'Agent',
         'domain_of': ['Agent'],
         'exact_mappings': ['legacy_pimo:createdPimo'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['people_and_organisations'],
         'inverse': 'creator',
         'multivalued': True,
         'name': 'createdPimo',
         'owner': 'PersonGroup',
         'range': 'PersonalInformationModel',
         'required': False,
         'slot_uri': 'pimo:createdPimo',
         'title': 'created Pimo'} })
    isOrganizationMemberOf: Optional[list[str]] = Field(default=None, title="is member of organization", description="""The subject person or organozation (Agent) is member of the object organization.""", json_schema_extra = { "linkml_meta": {'description': 'The subject person or organozation (Agent) is member of the '
                        'object organization.',
         'domain': 'Agent',
         'domain_of': ['Agent'],
         'exact_mappings': ['legacy_pimo:isOrganizationMemberOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['people_and_organisations'],
         'inverse': 'hasOrganizationMember',
         'is_a': 'partOf',
         'multivalued': True,
         'name': 'isOrganizationMemberOf',
         'owner': 'PersonGroup',
         'range': 'Organization',
         'required': False,
         'slot_uri': 'pimo:isOrganizationMemberOf',
         'title': 'is member of organization'} })
    datatypeProperty: Optional[list[str]] = Field(default=None, title="datatype property", description="""The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'description': 'The object of statements is a literal, resource, or datatype '
                        'value describing the subject thing. Users should be able to '
                        'edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:datatypeProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'datatypeProperty',
         'owner': 'PersonGroup',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:datatypeProperty',
         'title': 'datatype property'} })
    groundingOccurrence: Optional[list[str]] = Field(default=None, title="grounding occurrence", description="""The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing,  one InformationElement can be the groundingOccurrence of only one Thing.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
         'description': 'The subject Thing represents the entity that is described in '
                        'the object InformationElement. The subject Thing is the '
                        'canonical, unique representation in the personal information '
                        'model for the entity described in the object. Multiple '
                        'InformationElements can be the grounding occurrence of the '
                        'same Thing,  one InformationElement can be the '
                        'groundingOccurrence of only one Thing.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:groundingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'groundingOccurrence',
         'owner': 'PersonGroup',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:groundingOccurrence',
         'title': 'grounding occurrence'} })
    hasDeprecatedRepresentation: Optional[list[str]] = Field(default=None, title="has deprecated representation", description="""The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing was represented previously using the object '
                        'resource. This indicates that the object resource was a '
                        'duplicate representation of the subject and merged with the '
                        'subject. Implementations can use this property to resolve '
                        'dangling links in distributed system. When encountering '
                        'resources that are deprecated representations of a Thing, '
                        'they should be replaced with the Thing. The range is not '
                        'declared as we assume all knowledge about the object is gone, '
                        'including its rdf:type.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasDeprecatedRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasDeprecatedRepresentation',
         'owner': 'PersonGroup',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasDeprecatedRepresentation',
         'title': 'has deprecated representation'} })
    hasOtherRepresentation: Optional[list[str]] = Field(default=None, title="has other representation", description="""hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. 
This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations).
This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object).
hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive).

For example, the URI of a  foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world.

TODO: rename this to subjectIndicatorRef to resemble topic maps ideas?""", json_schema_extra = { "linkml_meta": {'description': 'hasOtherRepresentation points from a Thing in your PIMO to a '
                        'thing in an ontology that represents the same real world '
                        'thing. \n'
                        'This means that the real world object O represented by an '
                        'instance I1 has additional representations (as instances '
                        'I2-In of different conceptualizations).\n'
                        'This means: IF (I_i represents O_j in Ontology_k) AND (I_m '
                        'represents O_n in Ontology_o) THEN (O_n and O_j are the same '
                        'object).\n'
                        'hasOtherRepresentation is a transitive relation, but not '
                        'equivalent (not symmetric nor reflexive).\n'
                        '\n'
                        'For example, the URI of a  foaf:Person representation '
                        'published on the web is a hasOtherRepresentation for the '
                        'person. This property is inverse functional, two Things from '
                        'two information models having the same hasOtherRepresentation '
                        'are considered to be representations of the same entity from '
                        'the real world.\n'
                        '\n'
                        'TODO: rename this to subjectIndicatorRef to resemble topic '
                        'maps ideas?',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasOtherRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'hasOtherRepresentation',
         'owner': 'PersonGroup',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasOtherRepresentation',
         'title': 'has other representation',
         'transitive': True} })
    hasPart: Optional[list[str]] = Field(default=None, title="has part", description="""The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive""", json_schema_extra = { "linkml_meta": {'description': 'The object is part of the subject. Like a page is part of a '
                        'book or an engine is part of a car. You can make '
                        'sub-properties of this to reflect more detailed relations. '
                        'The semantics of this relations is the same as '
                        'skos:narrowerPartitive',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasPart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'partOf',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasPart',
         'owner': 'PersonGroup',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:hasPart',
         'title': 'has part'} })
    hasTag: Optional[list[str]] = Field(default=None, title="has tag", description="""The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object.  Similar semantics as skos:subject.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#hasTag'],
         'description': "The subject's contents describes the object. Or the subject "
                        'can be seen as belonging to the thing described by the '
                        'object.  Similar semantics as skos:subject.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasTag'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isTagFor',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasTag',
         'owner': 'PersonGroup',
         'range': 'Tag',
         'required': False,
         'slot_uri': 'pimo:hasTag',
         'title': 'has tag'} })
    isRelated: Optional[list[str]] = Field(default=None, title="is related", description="""The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isRelated'],
         'description': 'The thing is related to the other thing. Similar in meaning '
                        'to skos:related. Symmetric but not transitive.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:isRelated'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isRelated',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'isRelated',
         'owner': 'PersonGroup',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isRelated',
         'title': 'is related'} })
    objectProperty: Optional[list[str]] = Field(default=None, title="object property", description="""The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'description': 'The object of statements is another Thing. Users should be '
                        'able to edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:objectProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'objectProperty',
         'owner': 'PersonGroup',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:objectProperty',
         'title': 'object property'} })
    occurrence: Optional[list[str]] = Field(default=None, title="occurrence", description="""The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing is represented also in the object resource. '
                        'All facts added to the object resource are valid for the '
                        'subject thing. The subject is the canonical represtation of '
                        'the object. In particual, this implies when (?object ?p ?v) '
                        '-> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). '
                        'The class of the object is not defined, but should be '
                        'compatible with the class of the subject. Occurrence '
                        'relations can be inferred through same identifiers or '
                        'referencingOccurrence relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:occurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'occurrence',
         'owner': 'PersonGroup',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:occurrence',
         'title': 'occurrence'} })
    partOf: Optional[list[str]] = Field(default=None, title="part of", description="""This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations.""", json_schema_extra = { "linkml_meta": {'description': 'This is part of the object. Like a page is part of a book or '
                        'an engine is part of a car. You can make sub-properties of '
                        'this to reflect more detailed relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:partOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'hasPart',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'partOf',
         'owner': 'PersonGroup',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:partOf',
         'title': 'part of'} })
    referencingOccurrence: Optional[list[str]] = Field(default=None, title="referencing occurrence", description="""The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity.  The more formal hasOtherRepresentation property can be used when an ontology about the subject exists.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'The subject thing is described in the object document. '
                        'Ideally, the document is public and its primary topic is the '
                        'thing. Although this property is not inverse-functional '
                        '(because the Occurrences are not canonical elements of a '
                        'formal ontology) this property allows to use public '
                        'documents, such as wikipedia pages, as indicators identity.  '
                        'The more formal hasOtherRepresentation property can be used '
                        'when an ontology about the subject exists.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:referencingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'referencingOccurrence',
         'owner': 'PersonGroup',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:referencingOccurrence',
         'title': 'referencing occurrence'} })
    hasFolder: Optional[list[str]] = Field(default=None, title="has folder", description="""Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or  suggest the folder for new documents related to the Thing or Class.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nfo#Folder'}},
         'description': 'Folders can be used to store information elements related to '
                        'a Thing or Class. This property can be used to connect a '
                        'Class or Thing to existing Folders. Implementations can '
                        'suggest annotations for documents stored inside these folders '
                        'or  suggest the folder for new documents related to the Thing '
                        'or Class.',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:hasFolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasFolder',
         'owner': 'PersonGroup',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasFolder',
         'title': 'has folder'} })
    wikiText: Optional[str] = Field(default=None, title="wiki text", description="""A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format).""", json_schema_extra = { "linkml_meta": {'description': 'A wiki-like free-text description of a Thing or a Class. The '
                        'text can be formatted using a limited set of HTML elements '
                        'and can contain links to other Things. The format is '
                        'described in detail in the WIF specification '
                        '(http://semanticweb.org/wiki/Wiki_Interchange_Format).',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:wikiText'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'wikiText',
         'owner': 'PersonGroup',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:wikiText',
         'title': 'wiki text'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'PersonGroup',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'PersonGroup',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class ProcessConcept(Thing):
    """
    Concepts that relate to a series of actions or operations conducing to an end. Abstract class. Defines optional start and endtime properties, names taken from NCAL.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'annotations': {'classRole': {'tag': 'classRole',
                                       'value': 'http://www.semanticdesktop.org/ontologies/2007/11/01/pimo#AbstractClass'},
                         'role': {'tag': 'role', 'value': 'abstract'}},
         'class_uri': 'pimo:ProcessConcept',
         'description': 'Concepts that relate to a series of actions or operations '
                        'conducing to an end. Abstract class. Defines optional start '
                        'and endtime properties, names taken from NCAL.',
         'exact_mappings': ['legacy_pimo:ProcessConcept'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['events_and_work'],
         'is_a': 'Thing',
         'name': 'ProcessConcept',
         'slots': ['dtend', 'dtstart', 'duration'],
         'title': 'Process Concept'})

    dtend: Optional[list[datetime ]] = Field(default=None, title="end date", description="""This property specifies the date and time when a process ends. Inspired by NCAL:dtend.""", json_schema_extra = { "linkml_meta": {'description': 'This property specifies the date and time when a process '
                        'ends. Inspired by NCAL:dtend.',
         'domain': 'ProcessConcept',
         'domain_of': ['ProcessConcept'],
         'exact_mappings': ['legacy_pimo:dtend'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['events_and_work'],
         'is_a': 'datatypeProperty',
         'multivalued': True,
         'name': 'dtend',
         'owner': 'ProcessConcept',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'pimo:dtend',
         'title': 'end date'} })
    dtstart: Optional[list[datetime ]] = Field(default=None, title="start date", description="""This property specifies when the process begins. Inspired by NCAL:dtstart.""", json_schema_extra = { "linkml_meta": {'description': 'This property specifies when the process begins. Inspired by '
                        'NCAL:dtstart.',
         'domain': 'ProcessConcept',
         'domain_of': ['ProcessConcept'],
         'exact_mappings': ['legacy_pimo:dtstart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['events_and_work'],
         'is_a': 'datatypeProperty',
         'multivalued': True,
         'name': 'dtstart',
         'owner': 'ProcessConcept',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'pimo:dtstart',
         'title': 'start date'} })
    duration: Optional[list[str]] = Field(default=None, title="duration", description="""The duration of the process (meeting, event, etc). Difference between start and end time.""", json_schema_extra = { "linkml_meta": {'description': 'The duration of the process (meeting, event, etc). Difference '
                        'between start and end time.',
         'domain': 'ProcessConcept',
         'domain_of': ['ProcessConcept'],
         'exact_mappings': ['legacy_pimo:duration'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['events_and_work'],
         'is_a': 'datatypeProperty',
         'multivalued': True,
         'name': 'duration',
         'owner': 'ProcessConcept',
         'range': 'xsdDuration',
         'required': False,
         'slot_uri': 'pimo:duration',
         'title': 'duration'} })
    datatypeProperty: Optional[list[str]] = Field(default=None, title="datatype property", description="""The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'description': 'The object of statements is a literal, resource, or datatype '
                        'value describing the subject thing. Users should be able to '
                        'edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:datatypeProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'datatypeProperty',
         'owner': 'ProcessConcept',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:datatypeProperty',
         'title': 'datatype property'} })
    groundingOccurrence: Optional[list[str]] = Field(default=None, title="grounding occurrence", description="""The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing,  one InformationElement can be the groundingOccurrence of only one Thing.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
         'description': 'The subject Thing represents the entity that is described in '
                        'the object InformationElement. The subject Thing is the '
                        'canonical, unique representation in the personal information '
                        'model for the entity described in the object. Multiple '
                        'InformationElements can be the grounding occurrence of the '
                        'same Thing,  one InformationElement can be the '
                        'groundingOccurrence of only one Thing.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:groundingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'groundingOccurrence',
         'owner': 'ProcessConcept',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:groundingOccurrence',
         'title': 'grounding occurrence'} })
    hasDeprecatedRepresentation: Optional[list[str]] = Field(default=None, title="has deprecated representation", description="""The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing was represented previously using the object '
                        'resource. This indicates that the object resource was a '
                        'duplicate representation of the subject and merged with the '
                        'subject. Implementations can use this property to resolve '
                        'dangling links in distributed system. When encountering '
                        'resources that are deprecated representations of a Thing, '
                        'they should be replaced with the Thing. The range is not '
                        'declared as we assume all knowledge about the object is gone, '
                        'including its rdf:type.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasDeprecatedRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasDeprecatedRepresentation',
         'owner': 'ProcessConcept',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasDeprecatedRepresentation',
         'title': 'has deprecated representation'} })
    hasOtherRepresentation: Optional[list[str]] = Field(default=None, title="has other representation", description="""hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. 
This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations).
This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object).
hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive).

For example, the URI of a  foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world.

TODO: rename this to subjectIndicatorRef to resemble topic maps ideas?""", json_schema_extra = { "linkml_meta": {'description': 'hasOtherRepresentation points from a Thing in your PIMO to a '
                        'thing in an ontology that represents the same real world '
                        'thing. \n'
                        'This means that the real world object O represented by an '
                        'instance I1 has additional representations (as instances '
                        'I2-In of different conceptualizations).\n'
                        'This means: IF (I_i represents O_j in Ontology_k) AND (I_m '
                        'represents O_n in Ontology_o) THEN (O_n and O_j are the same '
                        'object).\n'
                        'hasOtherRepresentation is a transitive relation, but not '
                        'equivalent (not symmetric nor reflexive).\n'
                        '\n'
                        'For example, the URI of a  foaf:Person representation '
                        'published on the web is a hasOtherRepresentation for the '
                        'person. This property is inverse functional, two Things from '
                        'two information models having the same hasOtherRepresentation '
                        'are considered to be representations of the same entity from '
                        'the real world.\n'
                        '\n'
                        'TODO: rename this to subjectIndicatorRef to resemble topic '
                        'maps ideas?',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasOtherRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'hasOtherRepresentation',
         'owner': 'ProcessConcept',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasOtherRepresentation',
         'title': 'has other representation',
         'transitive': True} })
    hasPart: Optional[list[str]] = Field(default=None, title="has part", description="""The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive""", json_schema_extra = { "linkml_meta": {'description': 'The object is part of the subject. Like a page is part of a '
                        'book or an engine is part of a car. You can make '
                        'sub-properties of this to reflect more detailed relations. '
                        'The semantics of this relations is the same as '
                        'skos:narrowerPartitive',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasPart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'partOf',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasPart',
         'owner': 'ProcessConcept',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:hasPart',
         'title': 'has part'} })
    hasTag: Optional[list[str]] = Field(default=None, title="has tag", description="""The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object.  Similar semantics as skos:subject.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#hasTag'],
         'description': "The subject's contents describes the object. Or the subject "
                        'can be seen as belonging to the thing described by the '
                        'object.  Similar semantics as skos:subject.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasTag'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isTagFor',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasTag',
         'owner': 'ProcessConcept',
         'range': 'Tag',
         'required': False,
         'slot_uri': 'pimo:hasTag',
         'title': 'has tag'} })
    isRelated: Optional[list[str]] = Field(default=None, title="is related", description="""The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isRelated'],
         'description': 'The thing is related to the other thing. Similar in meaning '
                        'to skos:related. Symmetric but not transitive.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:isRelated'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isRelated',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'isRelated',
         'owner': 'ProcessConcept',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isRelated',
         'title': 'is related'} })
    objectProperty: Optional[list[str]] = Field(default=None, title="object property", description="""The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'description': 'The object of statements is another Thing. Users should be '
                        'able to edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:objectProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'objectProperty',
         'owner': 'ProcessConcept',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:objectProperty',
         'title': 'object property'} })
    occurrence: Optional[list[str]] = Field(default=None, title="occurrence", description="""The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing is represented also in the object resource. '
                        'All facts added to the object resource are valid for the '
                        'subject thing. The subject is the canonical represtation of '
                        'the object. In particual, this implies when (?object ?p ?v) '
                        '-> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). '
                        'The class of the object is not defined, but should be '
                        'compatible with the class of the subject. Occurrence '
                        'relations can be inferred through same identifiers or '
                        'referencingOccurrence relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:occurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'occurrence',
         'owner': 'ProcessConcept',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:occurrence',
         'title': 'occurrence'} })
    partOf: Optional[list[str]] = Field(default=None, title="part of", description="""This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations.""", json_schema_extra = { "linkml_meta": {'description': 'This is part of the object. Like a page is part of a book or '
                        'an engine is part of a car. You can make sub-properties of '
                        'this to reflect more detailed relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:partOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'hasPart',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'partOf',
         'owner': 'ProcessConcept',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:partOf',
         'title': 'part of'} })
    referencingOccurrence: Optional[list[str]] = Field(default=None, title="referencing occurrence", description="""The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity.  The more formal hasOtherRepresentation property can be used when an ontology about the subject exists.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'The subject thing is described in the object document. '
                        'Ideally, the document is public and its primary topic is the '
                        'thing. Although this property is not inverse-functional '
                        '(because the Occurrences are not canonical elements of a '
                        'formal ontology) this property allows to use public '
                        'documents, such as wikipedia pages, as indicators identity.  '
                        'The more formal hasOtherRepresentation property can be used '
                        'when an ontology about the subject exists.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:referencingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'referencingOccurrence',
         'owner': 'ProcessConcept',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:referencingOccurrence',
         'title': 'referencing occurrence'} })
    hasFolder: Optional[list[str]] = Field(default=None, title="has folder", description="""Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or  suggest the folder for new documents related to the Thing or Class.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nfo#Folder'}},
         'description': 'Folders can be used to store information elements related to '
                        'a Thing or Class. This property can be used to connect a '
                        'Class or Thing to existing Folders. Implementations can '
                        'suggest annotations for documents stored inside these folders '
                        'or  suggest the folder for new documents related to the Thing '
                        'or Class.',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:hasFolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasFolder',
         'owner': 'ProcessConcept',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasFolder',
         'title': 'has folder'} })
    wikiText: Optional[str] = Field(default=None, title="wiki text", description="""A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format).""", json_schema_extra = { "linkml_meta": {'description': 'A wiki-like free-text description of a Thing or a Class. The '
                        'text can be formatted using a limited set of HTML elements '
                        'and can contain links to other Things. The format is '
                        'described in detail in the WIF specification '
                        '(http://semanticweb.org/wiki/Wiki_Interchange_Format).',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:wikiText'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'wikiText',
         'owner': 'ProcessConcept',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:wikiText',
         'title': 'wiki text'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'ProcessConcept',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'ProcessConcept',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Event(ProcessConcept):
    """
    Something that happens
    An Event is conceived as compact in time. (Definition from Merriam-Webster)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'pimo:Event',
         'description': 'Something that happens\n'
                        'An Event is conceived as compact in time. (Definition from '
                        'Merriam-Webster)',
         'exact_mappings': ['legacy_pimo:Event'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['events_and_work'],
         'is_a': 'ProcessConcept',
         'name': 'Event',
         'title': 'Event'})

    dtend: Optional[list[datetime ]] = Field(default=None, title="end date", description="""This property specifies the date and time when a process ends. Inspired by NCAL:dtend.""", json_schema_extra = { "linkml_meta": {'description': 'This property specifies the date and time when a process '
                        'ends. Inspired by NCAL:dtend.',
         'domain': 'ProcessConcept',
         'domain_of': ['ProcessConcept'],
         'exact_mappings': ['legacy_pimo:dtend'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['events_and_work'],
         'is_a': 'datatypeProperty',
         'multivalued': True,
         'name': 'dtend',
         'owner': 'Event',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'pimo:dtend',
         'title': 'end date'} })
    dtstart: Optional[list[datetime ]] = Field(default=None, title="start date", description="""This property specifies when the process begins. Inspired by NCAL:dtstart.""", json_schema_extra = { "linkml_meta": {'description': 'This property specifies when the process begins. Inspired by '
                        'NCAL:dtstart.',
         'domain': 'ProcessConcept',
         'domain_of': ['ProcessConcept'],
         'exact_mappings': ['legacy_pimo:dtstart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['events_and_work'],
         'is_a': 'datatypeProperty',
         'multivalued': True,
         'name': 'dtstart',
         'owner': 'Event',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'pimo:dtstart',
         'title': 'start date'} })
    duration: Optional[list[str]] = Field(default=None, title="duration", description="""The duration of the process (meeting, event, etc). Difference between start and end time.""", json_schema_extra = { "linkml_meta": {'description': 'The duration of the process (meeting, event, etc). Difference '
                        'between start and end time.',
         'domain': 'ProcessConcept',
         'domain_of': ['ProcessConcept'],
         'exact_mappings': ['legacy_pimo:duration'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['events_and_work'],
         'is_a': 'datatypeProperty',
         'multivalued': True,
         'name': 'duration',
         'owner': 'Event',
         'range': 'xsdDuration',
         'required': False,
         'slot_uri': 'pimo:duration',
         'title': 'duration'} })
    datatypeProperty: Optional[list[str]] = Field(default=None, title="datatype property", description="""The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'description': 'The object of statements is a literal, resource, or datatype '
                        'value describing the subject thing. Users should be able to '
                        'edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:datatypeProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'datatypeProperty',
         'owner': 'Event',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:datatypeProperty',
         'title': 'datatype property'} })
    groundingOccurrence: Optional[list[str]] = Field(default=None, title="grounding occurrence", description="""The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing,  one InformationElement can be the groundingOccurrence of only one Thing.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
         'description': 'The subject Thing represents the entity that is described in '
                        'the object InformationElement. The subject Thing is the '
                        'canonical, unique representation in the personal information '
                        'model for the entity described in the object. Multiple '
                        'InformationElements can be the grounding occurrence of the '
                        'same Thing,  one InformationElement can be the '
                        'groundingOccurrence of only one Thing.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:groundingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'groundingOccurrence',
         'owner': 'Event',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:groundingOccurrence',
         'title': 'grounding occurrence'} })
    hasDeprecatedRepresentation: Optional[list[str]] = Field(default=None, title="has deprecated representation", description="""The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing was represented previously using the object '
                        'resource. This indicates that the object resource was a '
                        'duplicate representation of the subject and merged with the '
                        'subject. Implementations can use this property to resolve '
                        'dangling links in distributed system. When encountering '
                        'resources that are deprecated representations of a Thing, '
                        'they should be replaced with the Thing. The range is not '
                        'declared as we assume all knowledge about the object is gone, '
                        'including its rdf:type.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasDeprecatedRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasDeprecatedRepresentation',
         'owner': 'Event',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasDeprecatedRepresentation',
         'title': 'has deprecated representation'} })
    hasOtherRepresentation: Optional[list[str]] = Field(default=None, title="has other representation", description="""hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. 
This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations).
This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object).
hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive).

For example, the URI of a  foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world.

TODO: rename this to subjectIndicatorRef to resemble topic maps ideas?""", json_schema_extra = { "linkml_meta": {'description': 'hasOtherRepresentation points from a Thing in your PIMO to a '
                        'thing in an ontology that represents the same real world '
                        'thing. \n'
                        'This means that the real world object O represented by an '
                        'instance I1 has additional representations (as instances '
                        'I2-In of different conceptualizations).\n'
                        'This means: IF (I_i represents O_j in Ontology_k) AND (I_m '
                        'represents O_n in Ontology_o) THEN (O_n and O_j are the same '
                        'object).\n'
                        'hasOtherRepresentation is a transitive relation, but not '
                        'equivalent (not symmetric nor reflexive).\n'
                        '\n'
                        'For example, the URI of a  foaf:Person representation '
                        'published on the web is a hasOtherRepresentation for the '
                        'person. This property is inverse functional, two Things from '
                        'two information models having the same hasOtherRepresentation '
                        'are considered to be representations of the same entity from '
                        'the real world.\n'
                        '\n'
                        'TODO: rename this to subjectIndicatorRef to resemble topic '
                        'maps ideas?',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasOtherRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'hasOtherRepresentation',
         'owner': 'Event',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasOtherRepresentation',
         'title': 'has other representation',
         'transitive': True} })
    hasPart: Optional[list[str]] = Field(default=None, title="has part", description="""The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive""", json_schema_extra = { "linkml_meta": {'description': 'The object is part of the subject. Like a page is part of a '
                        'book or an engine is part of a car. You can make '
                        'sub-properties of this to reflect more detailed relations. '
                        'The semantics of this relations is the same as '
                        'skos:narrowerPartitive',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasPart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'partOf',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasPart',
         'owner': 'Event',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:hasPart',
         'title': 'has part'} })
    hasTag: Optional[list[str]] = Field(default=None, title="has tag", description="""The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object.  Similar semantics as skos:subject.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#hasTag'],
         'description': "The subject's contents describes the object. Or the subject "
                        'can be seen as belonging to the thing described by the '
                        'object.  Similar semantics as skos:subject.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasTag'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isTagFor',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasTag',
         'owner': 'Event',
         'range': 'Tag',
         'required': False,
         'slot_uri': 'pimo:hasTag',
         'title': 'has tag'} })
    isRelated: Optional[list[str]] = Field(default=None, title="is related", description="""The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isRelated'],
         'description': 'The thing is related to the other thing. Similar in meaning '
                        'to skos:related. Symmetric but not transitive.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:isRelated'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isRelated',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'isRelated',
         'owner': 'Event',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isRelated',
         'title': 'is related'} })
    objectProperty: Optional[list[str]] = Field(default=None, title="object property", description="""The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'description': 'The object of statements is another Thing. Users should be '
                        'able to edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:objectProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'objectProperty',
         'owner': 'Event',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:objectProperty',
         'title': 'object property'} })
    occurrence: Optional[list[str]] = Field(default=None, title="occurrence", description="""The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing is represented also in the object resource. '
                        'All facts added to the object resource are valid for the '
                        'subject thing. The subject is the canonical represtation of '
                        'the object. In particual, this implies when (?object ?p ?v) '
                        '-> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). '
                        'The class of the object is not defined, but should be '
                        'compatible with the class of the subject. Occurrence '
                        'relations can be inferred through same identifiers or '
                        'referencingOccurrence relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:occurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'occurrence',
         'owner': 'Event',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:occurrence',
         'title': 'occurrence'} })
    partOf: Optional[list[str]] = Field(default=None, title="part of", description="""This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations.""", json_schema_extra = { "linkml_meta": {'description': 'This is part of the object. Like a page is part of a book or '
                        'an engine is part of a car. You can make sub-properties of '
                        'this to reflect more detailed relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:partOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'hasPart',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'partOf',
         'owner': 'Event',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:partOf',
         'title': 'part of'} })
    referencingOccurrence: Optional[list[str]] = Field(default=None, title="referencing occurrence", description="""The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity.  The more formal hasOtherRepresentation property can be used when an ontology about the subject exists.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'The subject thing is described in the object document. '
                        'Ideally, the document is public and its primary topic is the '
                        'thing. Although this property is not inverse-functional '
                        '(because the Occurrences are not canonical elements of a '
                        'formal ontology) this property allows to use public '
                        'documents, such as wikipedia pages, as indicators identity.  '
                        'The more formal hasOtherRepresentation property can be used '
                        'when an ontology about the subject exists.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:referencingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'referencingOccurrence',
         'owner': 'Event',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:referencingOccurrence',
         'title': 'referencing occurrence'} })
    hasFolder: Optional[list[str]] = Field(default=None, title="has folder", description="""Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or  suggest the folder for new documents related to the Thing or Class.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nfo#Folder'}},
         'description': 'Folders can be used to store information elements related to '
                        'a Thing or Class. This property can be used to connect a '
                        'Class or Thing to existing Folders. Implementations can '
                        'suggest annotations for documents stored inside these folders '
                        'or  suggest the folder for new documents related to the Thing '
                        'or Class.',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:hasFolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasFolder',
         'owner': 'Event',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasFolder',
         'title': 'has folder'} })
    wikiText: Optional[str] = Field(default=None, title="wiki text", description="""A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format).""", json_schema_extra = { "linkml_meta": {'description': 'A wiki-like free-text description of a Thing or a Class. The '
                        'text can be formatted using a limited set of HTML elements '
                        'and can contain links to other Things. The format is '
                        'described in detail in the WIF specification '
                        '(http://semanticweb.org/wiki/Wiki_Interchange_Format).',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:wikiText'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'wikiText',
         'owner': 'Event',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:wikiText',
         'title': 'wiki text'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'Event',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Event',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Project(ProcessConcept):
    """
    Any piece of work that is undertaken or attempted (Wordnet). An enterprise carefully planned to achieve a particular aim (Oxford Dictionary).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'pimo:Project',
         'description': 'Any piece of work that is undertaken or attempted (Wordnet). '
                        'An enterprise carefully planned to achieve a particular aim '
                        '(Oxford Dictionary).',
         'exact_mappings': ['legacy_pimo:Project'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['events_and_work'],
         'is_a': 'ProcessConcept',
         'name': 'Project',
         'title': 'Project'})

    dtend: Optional[list[datetime ]] = Field(default=None, title="end date", description="""This property specifies the date and time when a process ends. Inspired by NCAL:dtend.""", json_schema_extra = { "linkml_meta": {'description': 'This property specifies the date and time when a process '
                        'ends. Inspired by NCAL:dtend.',
         'domain': 'ProcessConcept',
         'domain_of': ['ProcessConcept'],
         'exact_mappings': ['legacy_pimo:dtend'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['events_and_work'],
         'is_a': 'datatypeProperty',
         'multivalued': True,
         'name': 'dtend',
         'owner': 'Project',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'pimo:dtend',
         'title': 'end date'} })
    dtstart: Optional[list[datetime ]] = Field(default=None, title="start date", description="""This property specifies when the process begins. Inspired by NCAL:dtstart.""", json_schema_extra = { "linkml_meta": {'description': 'This property specifies when the process begins. Inspired by '
                        'NCAL:dtstart.',
         'domain': 'ProcessConcept',
         'domain_of': ['ProcessConcept'],
         'exact_mappings': ['legacy_pimo:dtstart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['events_and_work'],
         'is_a': 'datatypeProperty',
         'multivalued': True,
         'name': 'dtstart',
         'owner': 'Project',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'pimo:dtstart',
         'title': 'start date'} })
    duration: Optional[list[str]] = Field(default=None, title="duration", description="""The duration of the process (meeting, event, etc). Difference between start and end time.""", json_schema_extra = { "linkml_meta": {'description': 'The duration of the process (meeting, event, etc). Difference '
                        'between start and end time.',
         'domain': 'ProcessConcept',
         'domain_of': ['ProcessConcept'],
         'exact_mappings': ['legacy_pimo:duration'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['events_and_work'],
         'is_a': 'datatypeProperty',
         'multivalued': True,
         'name': 'duration',
         'owner': 'Project',
         'range': 'xsdDuration',
         'required': False,
         'slot_uri': 'pimo:duration',
         'title': 'duration'} })
    datatypeProperty: Optional[list[str]] = Field(default=None, title="datatype property", description="""The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'description': 'The object of statements is a literal, resource, or datatype '
                        'value describing the subject thing. Users should be able to '
                        'edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:datatypeProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'datatypeProperty',
         'owner': 'Project',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:datatypeProperty',
         'title': 'datatype property'} })
    groundingOccurrence: Optional[list[str]] = Field(default=None, title="grounding occurrence", description="""The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing,  one InformationElement can be the groundingOccurrence of only one Thing.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
         'description': 'The subject Thing represents the entity that is described in '
                        'the object InformationElement. The subject Thing is the '
                        'canonical, unique representation in the personal information '
                        'model for the entity described in the object. Multiple '
                        'InformationElements can be the grounding occurrence of the '
                        'same Thing,  one InformationElement can be the '
                        'groundingOccurrence of only one Thing.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:groundingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'groundingOccurrence',
         'owner': 'Project',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:groundingOccurrence',
         'title': 'grounding occurrence'} })
    hasDeprecatedRepresentation: Optional[list[str]] = Field(default=None, title="has deprecated representation", description="""The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing was represented previously using the object '
                        'resource. This indicates that the object resource was a '
                        'duplicate representation of the subject and merged with the '
                        'subject. Implementations can use this property to resolve '
                        'dangling links in distributed system. When encountering '
                        'resources that are deprecated representations of a Thing, '
                        'they should be replaced with the Thing. The range is not '
                        'declared as we assume all knowledge about the object is gone, '
                        'including its rdf:type.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasDeprecatedRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasDeprecatedRepresentation',
         'owner': 'Project',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasDeprecatedRepresentation',
         'title': 'has deprecated representation'} })
    hasOtherRepresentation: Optional[list[str]] = Field(default=None, title="has other representation", description="""hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. 
This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations).
This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object).
hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive).

For example, the URI of a  foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world.

TODO: rename this to subjectIndicatorRef to resemble topic maps ideas?""", json_schema_extra = { "linkml_meta": {'description': 'hasOtherRepresentation points from a Thing in your PIMO to a '
                        'thing in an ontology that represents the same real world '
                        'thing. \n'
                        'This means that the real world object O represented by an '
                        'instance I1 has additional representations (as instances '
                        'I2-In of different conceptualizations).\n'
                        'This means: IF (I_i represents O_j in Ontology_k) AND (I_m '
                        'represents O_n in Ontology_o) THEN (O_n and O_j are the same '
                        'object).\n'
                        'hasOtherRepresentation is a transitive relation, but not '
                        'equivalent (not symmetric nor reflexive).\n'
                        '\n'
                        'For example, the URI of a  foaf:Person representation '
                        'published on the web is a hasOtherRepresentation for the '
                        'person. This property is inverse functional, two Things from '
                        'two information models having the same hasOtherRepresentation '
                        'are considered to be representations of the same entity from '
                        'the real world.\n'
                        '\n'
                        'TODO: rename this to subjectIndicatorRef to resemble topic '
                        'maps ideas?',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasOtherRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'hasOtherRepresentation',
         'owner': 'Project',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasOtherRepresentation',
         'title': 'has other representation',
         'transitive': True} })
    hasPart: Optional[list[str]] = Field(default=None, title="has part", description="""The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive""", json_schema_extra = { "linkml_meta": {'description': 'The object is part of the subject. Like a page is part of a '
                        'book or an engine is part of a car. You can make '
                        'sub-properties of this to reflect more detailed relations. '
                        'The semantics of this relations is the same as '
                        'skos:narrowerPartitive',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasPart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'partOf',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasPart',
         'owner': 'Project',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:hasPart',
         'title': 'has part'} })
    hasTag: Optional[list[str]] = Field(default=None, title="has tag", description="""The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object.  Similar semantics as skos:subject.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#hasTag'],
         'description': "The subject's contents describes the object. Or the subject "
                        'can be seen as belonging to the thing described by the '
                        'object.  Similar semantics as skos:subject.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasTag'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isTagFor',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasTag',
         'owner': 'Project',
         'range': 'Tag',
         'required': False,
         'slot_uri': 'pimo:hasTag',
         'title': 'has tag'} })
    isRelated: Optional[list[str]] = Field(default=None, title="is related", description="""The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isRelated'],
         'description': 'The thing is related to the other thing. Similar in meaning '
                        'to skos:related. Symmetric but not transitive.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:isRelated'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isRelated',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'isRelated',
         'owner': 'Project',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isRelated',
         'title': 'is related'} })
    objectProperty: Optional[list[str]] = Field(default=None, title="object property", description="""The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'description': 'The object of statements is another Thing. Users should be '
                        'able to edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:objectProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'objectProperty',
         'owner': 'Project',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:objectProperty',
         'title': 'object property'} })
    occurrence: Optional[list[str]] = Field(default=None, title="occurrence", description="""The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing is represented also in the object resource. '
                        'All facts added to the object resource are valid for the '
                        'subject thing. The subject is the canonical represtation of '
                        'the object. In particual, this implies when (?object ?p ?v) '
                        '-> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). '
                        'The class of the object is not defined, but should be '
                        'compatible with the class of the subject. Occurrence '
                        'relations can be inferred through same identifiers or '
                        'referencingOccurrence relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:occurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'occurrence',
         'owner': 'Project',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:occurrence',
         'title': 'occurrence'} })
    partOf: Optional[list[str]] = Field(default=None, title="part of", description="""This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations.""", json_schema_extra = { "linkml_meta": {'description': 'This is part of the object. Like a page is part of a book or '
                        'an engine is part of a car. You can make sub-properties of '
                        'this to reflect more detailed relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:partOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'hasPart',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'partOf',
         'owner': 'Project',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:partOf',
         'title': 'part of'} })
    referencingOccurrence: Optional[list[str]] = Field(default=None, title="referencing occurrence", description="""The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity.  The more formal hasOtherRepresentation property can be used when an ontology about the subject exists.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'The subject thing is described in the object document. '
                        'Ideally, the document is public and its primary topic is the '
                        'thing. Although this property is not inverse-functional '
                        '(because the Occurrences are not canonical elements of a '
                        'formal ontology) this property allows to use public '
                        'documents, such as wikipedia pages, as indicators identity.  '
                        'The more formal hasOtherRepresentation property can be used '
                        'when an ontology about the subject exists.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:referencingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'referencingOccurrence',
         'owner': 'Project',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:referencingOccurrence',
         'title': 'referencing occurrence'} })
    hasFolder: Optional[list[str]] = Field(default=None, title="has folder", description="""Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or  suggest the folder for new documents related to the Thing or Class.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nfo#Folder'}},
         'description': 'Folders can be used to store information elements related to '
                        'a Thing or Class. This property can be used to connect a '
                        'Class or Thing to existing Folders. Implementations can '
                        'suggest annotations for documents stored inside these folders '
                        'or  suggest the folder for new documents related to the Thing '
                        'or Class.',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:hasFolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasFolder',
         'owner': 'Project',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasFolder',
         'title': 'has folder'} })
    wikiText: Optional[str] = Field(default=None, title="wiki text", description="""A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format).""", json_schema_extra = { "linkml_meta": {'description': 'A wiki-like free-text description of a Thing or a Class. The '
                        'text can be formatted using a limited set of HTML elements '
                        'and can contain links to other Things. The format is '
                        'described in detail in the WIF specification '
                        '(http://semanticweb.org/wiki/Wiki_Interchange_Format).',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:wikiText'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'wikiText',
         'owner': 'Project',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:wikiText',
         'title': 'wiki text'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'Project',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Project',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Room(Location):
    """
    A properPart of a Building which is separated from the exterior of the Building and/or other Rooms of the Building by walls. Some Rooms may have a specific purpose, e.g. sleeping, bathing, cooking, entertainment, etc. (Definition from SUMO).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'pimo:Room',
         'description': 'A properPart of a Building which is separated from the '
                        'exterior of the Building and/or other Rooms of the Building '
                        'by walls. Some Rooms may have a specific purpose, e.g. '
                        'sleeping, bathing, cooking, entertainment, etc. (Definition '
                        'from SUMO).',
         'exact_mappings': ['legacy_pimo:Room'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'is_a': 'Location',
         'name': 'Room',
         'title': 'Room'})

    containsLocation: Optional[list[str]] = Field(default=None, title="contains location", description="""The subject location contains the object location. For example, a building contains a room or a country contains a city.""", json_schema_extra = { "linkml_meta": {'description': 'The subject location contains the object location. For '
                        'example, a building contains a room or a country contains a '
                        'city.',
         'domain': 'Location',
         'domain_of': ['Location'],
         'exact_mappings': ['legacy_pimo:containsLocation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'inverse': 'locatedWithin',
         'is_a': 'hasPart',
         'multivalued': True,
         'name': 'containsLocation',
         'owner': 'Room',
         'range': 'Location',
         'required': False,
         'slot_uri': 'pimo:containsLocation',
         'title': 'contains location'} })
    isLocationOf: Optional[list[str]] = Field(default=None, title="is location of", description="""The subject location is the current location of the object.""", json_schema_extra = { "linkml_meta": {'description': 'The subject location is the current location of the object.',
         'domain': 'Location',
         'domain_of': ['Location'],
         'exact_mappings': ['legacy_pimo:isLocationOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'inverse': 'hasLocation',
         'is_a': 'isRelated',
         'multivalued': True,
         'name': 'isLocationOf',
         'owner': 'Room',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isLocationOf',
         'title': 'is location of'} })
    locatedWithin: Optional[list[str]] = Field(default=None, title="located within", description="""The subject location is contained within the object location. For example, a room is located within a building or a city is located within a country.""", json_schema_extra = { "linkml_meta": {'description': 'The subject location is contained within the object location. '
                        'For example, a room is located within a building or a city is '
                        'located within a country.',
         'domain': 'Location',
         'domain_of': ['Location'],
         'exact_mappings': ['legacy_pimo:locatedWithin'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'inverse': 'containsLocation',
         'is_a': 'partOf',
         'multivalued': True,
         'name': 'locatedWithin',
         'owner': 'Room',
         'range': 'Location',
         'required': False,
         'slot_uri': 'pimo:locatedWithin',
         'title': 'located within'} })
    datatypeProperty: Optional[list[str]] = Field(default=None, title="datatype property", description="""The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'description': 'The object of statements is a literal, resource, or datatype '
                        'value describing the subject thing. Users should be able to '
                        'edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:datatypeProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'datatypeProperty',
         'owner': 'Room',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:datatypeProperty',
         'title': 'datatype property'} })
    groundingOccurrence: Optional[list[str]] = Field(default=None, title="grounding occurrence", description="""The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing,  one InformationElement can be the groundingOccurrence of only one Thing.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
         'description': 'The subject Thing represents the entity that is described in '
                        'the object InformationElement. The subject Thing is the '
                        'canonical, unique representation in the personal information '
                        'model for the entity described in the object. Multiple '
                        'InformationElements can be the grounding occurrence of the '
                        'same Thing,  one InformationElement can be the '
                        'groundingOccurrence of only one Thing.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:groundingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'groundingOccurrence',
         'owner': 'Room',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:groundingOccurrence',
         'title': 'grounding occurrence'} })
    hasDeprecatedRepresentation: Optional[list[str]] = Field(default=None, title="has deprecated representation", description="""The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing was represented previously using the object '
                        'resource. This indicates that the object resource was a '
                        'duplicate representation of the subject and merged with the '
                        'subject. Implementations can use this property to resolve '
                        'dangling links in distributed system. When encountering '
                        'resources that are deprecated representations of a Thing, '
                        'they should be replaced with the Thing. The range is not '
                        'declared as we assume all knowledge about the object is gone, '
                        'including its rdf:type.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasDeprecatedRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasDeprecatedRepresentation',
         'owner': 'Room',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasDeprecatedRepresentation',
         'title': 'has deprecated representation'} })
    hasOtherRepresentation: Optional[list[str]] = Field(default=None, title="has other representation", description="""hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. 
This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations).
This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object).
hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive).

For example, the URI of a  foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world.

TODO: rename this to subjectIndicatorRef to resemble topic maps ideas?""", json_schema_extra = { "linkml_meta": {'description': 'hasOtherRepresentation points from a Thing in your PIMO to a '
                        'thing in an ontology that represents the same real world '
                        'thing. \n'
                        'This means that the real world object O represented by an '
                        'instance I1 has additional representations (as instances '
                        'I2-In of different conceptualizations).\n'
                        'This means: IF (I_i represents O_j in Ontology_k) AND (I_m '
                        'represents O_n in Ontology_o) THEN (O_n and O_j are the same '
                        'object).\n'
                        'hasOtherRepresentation is a transitive relation, but not '
                        'equivalent (not symmetric nor reflexive).\n'
                        '\n'
                        'For example, the URI of a  foaf:Person representation '
                        'published on the web is a hasOtherRepresentation for the '
                        'person. This property is inverse functional, two Things from '
                        'two information models having the same hasOtherRepresentation '
                        'are considered to be representations of the same entity from '
                        'the real world.\n'
                        '\n'
                        'TODO: rename this to subjectIndicatorRef to resemble topic '
                        'maps ideas?',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasOtherRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'hasOtherRepresentation',
         'owner': 'Room',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasOtherRepresentation',
         'title': 'has other representation',
         'transitive': True} })
    hasPart: Optional[list[str]] = Field(default=None, title="has part", description="""The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive""", json_schema_extra = { "linkml_meta": {'description': 'The object is part of the subject. Like a page is part of a '
                        'book or an engine is part of a car. You can make '
                        'sub-properties of this to reflect more detailed relations. '
                        'The semantics of this relations is the same as '
                        'skos:narrowerPartitive',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasPart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'partOf',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasPart',
         'owner': 'Room',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:hasPart',
         'title': 'has part'} })
    hasTag: Optional[list[str]] = Field(default=None, title="has tag", description="""The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object.  Similar semantics as skos:subject.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#hasTag'],
         'description': "The subject's contents describes the object. Or the subject "
                        'can be seen as belonging to the thing described by the '
                        'object.  Similar semantics as skos:subject.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasTag'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isTagFor',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasTag',
         'owner': 'Room',
         'range': 'Tag',
         'required': False,
         'slot_uri': 'pimo:hasTag',
         'title': 'has tag'} })
    isRelated: Optional[list[str]] = Field(default=None, title="is related", description="""The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isRelated'],
         'description': 'The thing is related to the other thing. Similar in meaning '
                        'to skos:related. Symmetric but not transitive.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:isRelated'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isRelated',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'isRelated',
         'owner': 'Room',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isRelated',
         'title': 'is related'} })
    objectProperty: Optional[list[str]] = Field(default=None, title="object property", description="""The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'description': 'The object of statements is another Thing. Users should be '
                        'able to edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:objectProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'objectProperty',
         'owner': 'Room',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:objectProperty',
         'title': 'object property'} })
    occurrence: Optional[list[str]] = Field(default=None, title="occurrence", description="""The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing is represented also in the object resource. '
                        'All facts added to the object resource are valid for the '
                        'subject thing. The subject is the canonical represtation of '
                        'the object. In particual, this implies when (?object ?p ?v) '
                        '-> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). '
                        'The class of the object is not defined, but should be '
                        'compatible with the class of the subject. Occurrence '
                        'relations can be inferred through same identifiers or '
                        'referencingOccurrence relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:occurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'occurrence',
         'owner': 'Room',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:occurrence',
         'title': 'occurrence'} })
    partOf: Optional[list[str]] = Field(default=None, title="part of", description="""This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations.""", json_schema_extra = { "linkml_meta": {'description': 'This is part of the object. Like a page is part of a book or '
                        'an engine is part of a car. You can make sub-properties of '
                        'this to reflect more detailed relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:partOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'hasPart',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'partOf',
         'owner': 'Room',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:partOf',
         'title': 'part of'} })
    referencingOccurrence: Optional[list[str]] = Field(default=None, title="referencing occurrence", description="""The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity.  The more formal hasOtherRepresentation property can be used when an ontology about the subject exists.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'The subject thing is described in the object document. '
                        'Ideally, the document is public and its primary topic is the '
                        'thing. Although this property is not inverse-functional '
                        '(because the Occurrences are not canonical elements of a '
                        'formal ontology) this property allows to use public '
                        'documents, such as wikipedia pages, as indicators identity.  '
                        'The more formal hasOtherRepresentation property can be used '
                        'when an ontology about the subject exists.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:referencingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'referencingOccurrence',
         'owner': 'Room',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:referencingOccurrence',
         'title': 'referencing occurrence'} })
    hasFolder: Optional[list[str]] = Field(default=None, title="has folder", description="""Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or  suggest the folder for new documents related to the Thing or Class.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nfo#Folder'}},
         'description': 'Folders can be used to store information elements related to '
                        'a Thing or Class. This property can be used to connect a '
                        'Class or Thing to existing Folders. Implementations can '
                        'suggest annotations for documents stored inside these folders '
                        'or  suggest the folder for new documents related to the Thing '
                        'or Class.',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:hasFolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasFolder',
         'owner': 'Room',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasFolder',
         'title': 'has folder'} })
    wikiText: Optional[str] = Field(default=None, title="wiki text", description="""A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format).""", json_schema_extra = { "linkml_meta": {'description': 'A wiki-like free-text description of a Thing or a Class. The '
                        'text can be formatted using a limited set of HTML elements '
                        'and can contain links to other Things. The format is '
                        'described in detail in the WIF specification '
                        '(http://semanticweb.org/wiki/Wiki_Interchange_Format).',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:wikiText'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'wikiText',
         'owner': 'Room',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:wikiText',
         'title': 'wiki text'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'Room',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Room',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class SocialEvent(Event, Locatable):
    """
    A social occasion or activity. (Definition from Merriam-Webster)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'pimo:SocialEvent',
         'description': 'A social occasion or activity. (Definition from '
                        'Merriam-Webster)',
         'exact_mappings': ['legacy_pimo:SocialEvent'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['events_and_work'],
         'is_a': 'Event',
         'mixins': ['Locatable'],
         'name': 'SocialEvent',
         'slots': ['attendee'],
         'title': 'Social Event'})

    attendee: Optional[list[str]] = Field(default=None, title="attendee", description="""A social event is attended by a person.""", json_schema_extra = { "linkml_meta": {'description': 'A social event is attended by a person.',
         'domain': 'SocialEvent',
         'domain_of': ['SocialEvent'],
         'exact_mappings': ['legacy_pimo:attendee'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['events_and_work'],
         'inverse': 'attends',
         'is_a': 'isRelated',
         'multivalued': True,
         'name': 'attendee',
         'owner': 'SocialEvent',
         'range': 'Person',
         'required': False,
         'slot_uri': 'pimo:attendee',
         'title': 'attendee'} })
    hasLocation: Optional[list[str]] = Field(default=None, title="has location", description="""The subject thing is currently located at the object location.""", json_schema_extra = { "linkml_meta": {'description': 'The subject thing is currently located at the object '
                        'location.',
         'domain': 'Locatable',
         'domain_of': ['Locatable'],
         'exact_mappings': ['legacy_pimo:hasLocation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'inverse': 'isLocationOf',
         'is_a': 'isRelated',
         'multivalued': True,
         'name': 'hasLocation',
         'owner': 'SocialEvent',
         'range': 'Location',
         'required': False,
         'slot_uri': 'pimo:hasLocation',
         'title': 'has location'} })
    dtend: Optional[list[datetime ]] = Field(default=None, title="end date", description="""This property specifies the date and time when a process ends. Inspired by NCAL:dtend.""", json_schema_extra = { "linkml_meta": {'description': 'This property specifies the date and time when a process '
                        'ends. Inspired by NCAL:dtend.',
         'domain': 'ProcessConcept',
         'domain_of': ['ProcessConcept'],
         'exact_mappings': ['legacy_pimo:dtend'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['events_and_work'],
         'is_a': 'datatypeProperty',
         'multivalued': True,
         'name': 'dtend',
         'owner': 'SocialEvent',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'pimo:dtend',
         'title': 'end date'} })
    dtstart: Optional[list[datetime ]] = Field(default=None, title="start date", description="""This property specifies when the process begins. Inspired by NCAL:dtstart.""", json_schema_extra = { "linkml_meta": {'description': 'This property specifies when the process begins. Inspired by '
                        'NCAL:dtstart.',
         'domain': 'ProcessConcept',
         'domain_of': ['ProcessConcept'],
         'exact_mappings': ['legacy_pimo:dtstart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['events_and_work'],
         'is_a': 'datatypeProperty',
         'multivalued': True,
         'name': 'dtstart',
         'owner': 'SocialEvent',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'pimo:dtstart',
         'title': 'start date'} })
    duration: Optional[list[str]] = Field(default=None, title="duration", description="""The duration of the process (meeting, event, etc). Difference between start and end time.""", json_schema_extra = { "linkml_meta": {'description': 'The duration of the process (meeting, event, etc). Difference '
                        'between start and end time.',
         'domain': 'ProcessConcept',
         'domain_of': ['ProcessConcept'],
         'exact_mappings': ['legacy_pimo:duration'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['events_and_work'],
         'is_a': 'datatypeProperty',
         'multivalued': True,
         'name': 'duration',
         'owner': 'SocialEvent',
         'range': 'xsdDuration',
         'required': False,
         'slot_uri': 'pimo:duration',
         'title': 'duration'} })
    datatypeProperty: Optional[list[str]] = Field(default=None, title="datatype property", description="""The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'description': 'The object of statements is a literal, resource, or datatype '
                        'value describing the subject thing. Users should be able to '
                        'edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:datatypeProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'datatypeProperty',
         'owner': 'SocialEvent',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:datatypeProperty',
         'title': 'datatype property'} })
    groundingOccurrence: Optional[list[str]] = Field(default=None, title="grounding occurrence", description="""The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing,  one InformationElement can be the groundingOccurrence of only one Thing.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
         'description': 'The subject Thing represents the entity that is described in '
                        'the object InformationElement. The subject Thing is the '
                        'canonical, unique representation in the personal information '
                        'model for the entity described in the object. Multiple '
                        'InformationElements can be the grounding occurrence of the '
                        'same Thing,  one InformationElement can be the '
                        'groundingOccurrence of only one Thing.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:groundingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'groundingOccurrence',
         'owner': 'SocialEvent',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:groundingOccurrence',
         'title': 'grounding occurrence'} })
    hasDeprecatedRepresentation: Optional[list[str]] = Field(default=None, title="has deprecated representation", description="""The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing was represented previously using the object '
                        'resource. This indicates that the object resource was a '
                        'duplicate representation of the subject and merged with the '
                        'subject. Implementations can use this property to resolve '
                        'dangling links in distributed system. When encountering '
                        'resources that are deprecated representations of a Thing, '
                        'they should be replaced with the Thing. The range is not '
                        'declared as we assume all knowledge about the object is gone, '
                        'including its rdf:type.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasDeprecatedRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasDeprecatedRepresentation',
         'owner': 'SocialEvent',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasDeprecatedRepresentation',
         'title': 'has deprecated representation'} })
    hasOtherRepresentation: Optional[list[str]] = Field(default=None, title="has other representation", description="""hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. 
This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations).
This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object).
hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive).

For example, the URI of a  foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world.

TODO: rename this to subjectIndicatorRef to resemble topic maps ideas?""", json_schema_extra = { "linkml_meta": {'description': 'hasOtherRepresentation points from a Thing in your PIMO to a '
                        'thing in an ontology that represents the same real world '
                        'thing. \n'
                        'This means that the real world object O represented by an '
                        'instance I1 has additional representations (as instances '
                        'I2-In of different conceptualizations).\n'
                        'This means: IF (I_i represents O_j in Ontology_k) AND (I_m '
                        'represents O_n in Ontology_o) THEN (O_n and O_j are the same '
                        'object).\n'
                        'hasOtherRepresentation is a transitive relation, but not '
                        'equivalent (not symmetric nor reflexive).\n'
                        '\n'
                        'For example, the URI of a  foaf:Person representation '
                        'published on the web is a hasOtherRepresentation for the '
                        'person. This property is inverse functional, two Things from '
                        'two information models having the same hasOtherRepresentation '
                        'are considered to be representations of the same entity from '
                        'the real world.\n'
                        '\n'
                        'TODO: rename this to subjectIndicatorRef to resemble topic '
                        'maps ideas?',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasOtherRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'hasOtherRepresentation',
         'owner': 'SocialEvent',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasOtherRepresentation',
         'title': 'has other representation',
         'transitive': True} })
    hasPart: Optional[list[str]] = Field(default=None, title="has part", description="""The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive""", json_schema_extra = { "linkml_meta": {'description': 'The object is part of the subject. Like a page is part of a '
                        'book or an engine is part of a car. You can make '
                        'sub-properties of this to reflect more detailed relations. '
                        'The semantics of this relations is the same as '
                        'skos:narrowerPartitive',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasPart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'partOf',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasPart',
         'owner': 'SocialEvent',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:hasPart',
         'title': 'has part'} })
    hasTag: Optional[list[str]] = Field(default=None, title="has tag", description="""The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object.  Similar semantics as skos:subject.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#hasTag'],
         'description': "The subject's contents describes the object. Or the subject "
                        'can be seen as belonging to the thing described by the '
                        'object.  Similar semantics as skos:subject.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasTag'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isTagFor',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasTag',
         'owner': 'SocialEvent',
         'range': 'Tag',
         'required': False,
         'slot_uri': 'pimo:hasTag',
         'title': 'has tag'} })
    isRelated: Optional[list[str]] = Field(default=None, title="is related", description="""The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isRelated'],
         'description': 'The thing is related to the other thing. Similar in meaning '
                        'to skos:related. Symmetric but not transitive.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:isRelated'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isRelated',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'isRelated',
         'owner': 'SocialEvent',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isRelated',
         'title': 'is related'} })
    objectProperty: Optional[list[str]] = Field(default=None, title="object property", description="""The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'description': 'The object of statements is another Thing. Users should be '
                        'able to edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:objectProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'objectProperty',
         'owner': 'SocialEvent',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:objectProperty',
         'title': 'object property'} })
    occurrence: Optional[list[str]] = Field(default=None, title="occurrence", description="""The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing is represented also in the object resource. '
                        'All facts added to the object resource are valid for the '
                        'subject thing. The subject is the canonical represtation of '
                        'the object. In particual, this implies when (?object ?p ?v) '
                        '-> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). '
                        'The class of the object is not defined, but should be '
                        'compatible with the class of the subject. Occurrence '
                        'relations can be inferred through same identifiers or '
                        'referencingOccurrence relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:occurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'occurrence',
         'owner': 'SocialEvent',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:occurrence',
         'title': 'occurrence'} })
    partOf: Optional[list[str]] = Field(default=None, title="part of", description="""This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations.""", json_schema_extra = { "linkml_meta": {'description': 'This is part of the object. Like a page is part of a book or '
                        'an engine is part of a car. You can make sub-properties of '
                        'this to reflect more detailed relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:partOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'hasPart',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'partOf',
         'owner': 'SocialEvent',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:partOf',
         'title': 'part of'} })
    referencingOccurrence: Optional[list[str]] = Field(default=None, title="referencing occurrence", description="""The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity.  The more formal hasOtherRepresentation property can be used when an ontology about the subject exists.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'The subject thing is described in the object document. '
                        'Ideally, the document is public and its primary topic is the '
                        'thing. Although this property is not inverse-functional '
                        '(because the Occurrences are not canonical elements of a '
                        'formal ontology) this property allows to use public '
                        'documents, such as wikipedia pages, as indicators identity.  '
                        'The more formal hasOtherRepresentation property can be used '
                        'when an ontology about the subject exists.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:referencingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'referencingOccurrence',
         'owner': 'SocialEvent',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:referencingOccurrence',
         'title': 'referencing occurrence'} })
    hasFolder: Optional[list[str]] = Field(default=None, title="has folder", description="""Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or  suggest the folder for new documents related to the Thing or Class.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nfo#Folder'}},
         'description': 'Folders can be used to store information elements related to '
                        'a Thing or Class. This property can be used to connect a '
                        'Class or Thing to existing Folders. Implementations can '
                        'suggest annotations for documents stored inside these folders '
                        'or  suggest the folder for new documents related to the Thing '
                        'or Class.',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:hasFolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasFolder',
         'owner': 'SocialEvent',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasFolder',
         'title': 'has folder'} })
    wikiText: Optional[str] = Field(default=None, title="wiki text", description="""A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format).""", json_schema_extra = { "linkml_meta": {'description': 'A wiki-like free-text description of a Thing or a Class. The '
                        'text can be formatted using a limited set of HTML elements '
                        'and can contain links to other Things. The format is '
                        'described in detail in the WIF specification '
                        '(http://semanticweb.org/wiki/Wiki_Interchange_Format).',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:wikiText'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'wikiText',
         'owner': 'SocialEvent',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:wikiText',
         'title': 'wiki text'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'SocialEvent',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'SocialEvent',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Meeting(SocialEvent):
    """
    The social act of assembling for some common purpose; \"his meeting with the salesman was the high point of his day\". (Definition from SUMO)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'pimo:Meeting',
         'description': 'The social act of assembling for some common purpose; "his '
                        'meeting with the salesman was the high point of his day". '
                        '(Definition from SUMO)',
         'exact_mappings': ['legacy_pimo:Meeting'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['events_and_work'],
         'is_a': 'SocialEvent',
         'name': 'Meeting',
         'title': 'Meeting'})

    attendee: Optional[list[str]] = Field(default=None, title="attendee", description="""A social event is attended by a person.""", json_schema_extra = { "linkml_meta": {'description': 'A social event is attended by a person.',
         'domain': 'SocialEvent',
         'domain_of': ['SocialEvent'],
         'exact_mappings': ['legacy_pimo:attendee'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['events_and_work'],
         'inverse': 'attends',
         'is_a': 'isRelated',
         'multivalued': True,
         'name': 'attendee',
         'owner': 'Meeting',
         'range': 'Person',
         'required': False,
         'slot_uri': 'pimo:attendee',
         'title': 'attendee'} })
    hasLocation: Optional[list[str]] = Field(default=None, title="has location", description="""The subject thing is currently located at the object location.""", json_schema_extra = { "linkml_meta": {'description': 'The subject thing is currently located at the object '
                        'location.',
         'domain': 'Locatable',
         'domain_of': ['Locatable'],
         'exact_mappings': ['legacy_pimo:hasLocation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'inverse': 'isLocationOf',
         'is_a': 'isRelated',
         'multivalued': True,
         'name': 'hasLocation',
         'owner': 'Meeting',
         'range': 'Location',
         'required': False,
         'slot_uri': 'pimo:hasLocation',
         'title': 'has location'} })
    dtend: Optional[list[datetime ]] = Field(default=None, title="end date", description="""This property specifies the date and time when a process ends. Inspired by NCAL:dtend.""", json_schema_extra = { "linkml_meta": {'description': 'This property specifies the date and time when a process '
                        'ends. Inspired by NCAL:dtend.',
         'domain': 'ProcessConcept',
         'domain_of': ['ProcessConcept'],
         'exact_mappings': ['legacy_pimo:dtend'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['events_and_work'],
         'is_a': 'datatypeProperty',
         'multivalued': True,
         'name': 'dtend',
         'owner': 'Meeting',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'pimo:dtend',
         'title': 'end date'} })
    dtstart: Optional[list[datetime ]] = Field(default=None, title="start date", description="""This property specifies when the process begins. Inspired by NCAL:dtstart.""", json_schema_extra = { "linkml_meta": {'description': 'This property specifies when the process begins. Inspired by '
                        'NCAL:dtstart.',
         'domain': 'ProcessConcept',
         'domain_of': ['ProcessConcept'],
         'exact_mappings': ['legacy_pimo:dtstart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['events_and_work'],
         'is_a': 'datatypeProperty',
         'multivalued': True,
         'name': 'dtstart',
         'owner': 'Meeting',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'pimo:dtstart',
         'title': 'start date'} })
    duration: Optional[list[str]] = Field(default=None, title="duration", description="""The duration of the process (meeting, event, etc). Difference between start and end time.""", json_schema_extra = { "linkml_meta": {'description': 'The duration of the process (meeting, event, etc). Difference '
                        'between start and end time.',
         'domain': 'ProcessConcept',
         'domain_of': ['ProcessConcept'],
         'exact_mappings': ['legacy_pimo:duration'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['events_and_work'],
         'is_a': 'datatypeProperty',
         'multivalued': True,
         'name': 'duration',
         'owner': 'Meeting',
         'range': 'xsdDuration',
         'required': False,
         'slot_uri': 'pimo:duration',
         'title': 'duration'} })
    datatypeProperty: Optional[list[str]] = Field(default=None, title="datatype property", description="""The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'description': 'The object of statements is a literal, resource, or datatype '
                        'value describing the subject thing. Users should be able to '
                        'edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:datatypeProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'datatypeProperty',
         'owner': 'Meeting',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:datatypeProperty',
         'title': 'datatype property'} })
    groundingOccurrence: Optional[list[str]] = Field(default=None, title="grounding occurrence", description="""The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing,  one InformationElement can be the groundingOccurrence of only one Thing.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
         'description': 'The subject Thing represents the entity that is described in '
                        'the object InformationElement. The subject Thing is the '
                        'canonical, unique representation in the personal information '
                        'model for the entity described in the object. Multiple '
                        'InformationElements can be the grounding occurrence of the '
                        'same Thing,  one InformationElement can be the '
                        'groundingOccurrence of only one Thing.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:groundingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'groundingOccurrence',
         'owner': 'Meeting',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:groundingOccurrence',
         'title': 'grounding occurrence'} })
    hasDeprecatedRepresentation: Optional[list[str]] = Field(default=None, title="has deprecated representation", description="""The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing was represented previously using the object '
                        'resource. This indicates that the object resource was a '
                        'duplicate representation of the subject and merged with the '
                        'subject. Implementations can use this property to resolve '
                        'dangling links in distributed system. When encountering '
                        'resources that are deprecated representations of a Thing, '
                        'they should be replaced with the Thing. The range is not '
                        'declared as we assume all knowledge about the object is gone, '
                        'including its rdf:type.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasDeprecatedRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasDeprecatedRepresentation',
         'owner': 'Meeting',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasDeprecatedRepresentation',
         'title': 'has deprecated representation'} })
    hasOtherRepresentation: Optional[list[str]] = Field(default=None, title="has other representation", description="""hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. 
This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations).
This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object).
hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive).

For example, the URI of a  foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world.

TODO: rename this to subjectIndicatorRef to resemble topic maps ideas?""", json_schema_extra = { "linkml_meta": {'description': 'hasOtherRepresentation points from a Thing in your PIMO to a '
                        'thing in an ontology that represents the same real world '
                        'thing. \n'
                        'This means that the real world object O represented by an '
                        'instance I1 has additional representations (as instances '
                        'I2-In of different conceptualizations).\n'
                        'This means: IF (I_i represents O_j in Ontology_k) AND (I_m '
                        'represents O_n in Ontology_o) THEN (O_n and O_j are the same '
                        'object).\n'
                        'hasOtherRepresentation is a transitive relation, but not '
                        'equivalent (not symmetric nor reflexive).\n'
                        '\n'
                        'For example, the URI of a  foaf:Person representation '
                        'published on the web is a hasOtherRepresentation for the '
                        'person. This property is inverse functional, two Things from '
                        'two information models having the same hasOtherRepresentation '
                        'are considered to be representations of the same entity from '
                        'the real world.\n'
                        '\n'
                        'TODO: rename this to subjectIndicatorRef to resemble topic '
                        'maps ideas?',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasOtherRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'hasOtherRepresentation',
         'owner': 'Meeting',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasOtherRepresentation',
         'title': 'has other representation',
         'transitive': True} })
    hasPart: Optional[list[str]] = Field(default=None, title="has part", description="""The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive""", json_schema_extra = { "linkml_meta": {'description': 'The object is part of the subject. Like a page is part of a '
                        'book or an engine is part of a car. You can make '
                        'sub-properties of this to reflect more detailed relations. '
                        'The semantics of this relations is the same as '
                        'skos:narrowerPartitive',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasPart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'partOf',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasPart',
         'owner': 'Meeting',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:hasPart',
         'title': 'has part'} })
    hasTag: Optional[list[str]] = Field(default=None, title="has tag", description="""The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object.  Similar semantics as skos:subject.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#hasTag'],
         'description': "The subject's contents describes the object. Or the subject "
                        'can be seen as belonging to the thing described by the '
                        'object.  Similar semantics as skos:subject.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasTag'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isTagFor',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasTag',
         'owner': 'Meeting',
         'range': 'Tag',
         'required': False,
         'slot_uri': 'pimo:hasTag',
         'title': 'has tag'} })
    isRelated: Optional[list[str]] = Field(default=None, title="is related", description="""The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isRelated'],
         'description': 'The thing is related to the other thing. Similar in meaning '
                        'to skos:related. Symmetric but not transitive.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:isRelated'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isRelated',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'isRelated',
         'owner': 'Meeting',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isRelated',
         'title': 'is related'} })
    objectProperty: Optional[list[str]] = Field(default=None, title="object property", description="""The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'description': 'The object of statements is another Thing. Users should be '
                        'able to edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:objectProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'objectProperty',
         'owner': 'Meeting',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:objectProperty',
         'title': 'object property'} })
    occurrence: Optional[list[str]] = Field(default=None, title="occurrence", description="""The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing is represented also in the object resource. '
                        'All facts added to the object resource are valid for the '
                        'subject thing. The subject is the canonical represtation of '
                        'the object. In particual, this implies when (?object ?p ?v) '
                        '-> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). '
                        'The class of the object is not defined, but should be '
                        'compatible with the class of the subject. Occurrence '
                        'relations can be inferred through same identifiers or '
                        'referencingOccurrence relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:occurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'occurrence',
         'owner': 'Meeting',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:occurrence',
         'title': 'occurrence'} })
    partOf: Optional[list[str]] = Field(default=None, title="part of", description="""This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations.""", json_schema_extra = { "linkml_meta": {'description': 'This is part of the object. Like a page is part of a book or '
                        'an engine is part of a car. You can make sub-properties of '
                        'this to reflect more detailed relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:partOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'hasPart',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'partOf',
         'owner': 'Meeting',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:partOf',
         'title': 'part of'} })
    referencingOccurrence: Optional[list[str]] = Field(default=None, title="referencing occurrence", description="""The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity.  The more formal hasOtherRepresentation property can be used when an ontology about the subject exists.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'The subject thing is described in the object document. '
                        'Ideally, the document is public and its primary topic is the '
                        'thing. Although this property is not inverse-functional '
                        '(because the Occurrences are not canonical elements of a '
                        'formal ontology) this property allows to use public '
                        'documents, such as wikipedia pages, as indicators identity.  '
                        'The more formal hasOtherRepresentation property can be used '
                        'when an ontology about the subject exists.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:referencingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'referencingOccurrence',
         'owner': 'Meeting',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:referencingOccurrence',
         'title': 'referencing occurrence'} })
    hasFolder: Optional[list[str]] = Field(default=None, title="has folder", description="""Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or  suggest the folder for new documents related to the Thing or Class.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nfo#Folder'}},
         'description': 'Folders can be used to store information elements related to '
                        'a Thing or Class. This property can be used to connect a '
                        'Class or Thing to existing Folders. Implementations can '
                        'suggest annotations for documents stored inside these folders '
                        'or  suggest the folder for new documents related to the Thing '
                        'or Class.',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:hasFolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasFolder',
         'owner': 'Meeting',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasFolder',
         'title': 'has folder'} })
    wikiText: Optional[str] = Field(default=None, title="wiki text", description="""A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format).""", json_schema_extra = { "linkml_meta": {'description': 'A wiki-like free-text description of a Thing or a Class. The '
                        'text can be formatted using a limited set of HTML elements '
                        'and can contain links to other Things. The format is '
                        'described in detail in the WIF specification '
                        '(http://semanticweb.org/wiki/Wiki_Interchange_Format).',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:wikiText'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'wikiText',
         'owner': 'Meeting',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:wikiText',
         'title': 'wiki text'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'Meeting',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Meeting',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class State(Location):
    """
    Administrative subdivisions of a Nation that are broader than any other political subdivisions that may exist. This Class includes the states of the United States, as well as the provinces of Canada and European countries. (Definition from SUMO).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'pimo:State',
         'description': 'Administrative subdivisions of a Nation that are broader than '
                        'any other political subdivisions that may exist. This Class '
                        'includes the states of the United States, as well as the '
                        'provinces of Canada and European countries. (Definition from '
                        'SUMO).',
         'exact_mappings': ['legacy_pimo:State'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'is_a': 'Location',
         'name': 'State',
         'title': 'State'})

    containsLocation: Optional[list[str]] = Field(default=None, title="contains location", description="""The subject location contains the object location. For example, a building contains a room or a country contains a city.""", json_schema_extra = { "linkml_meta": {'description': 'The subject location contains the object location. For '
                        'example, a building contains a room or a country contains a '
                        'city.',
         'domain': 'Location',
         'domain_of': ['Location'],
         'exact_mappings': ['legacy_pimo:containsLocation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'inverse': 'locatedWithin',
         'is_a': 'hasPart',
         'multivalued': True,
         'name': 'containsLocation',
         'owner': 'State',
         'range': 'Location',
         'required': False,
         'slot_uri': 'pimo:containsLocation',
         'title': 'contains location'} })
    isLocationOf: Optional[list[str]] = Field(default=None, title="is location of", description="""The subject location is the current location of the object.""", json_schema_extra = { "linkml_meta": {'description': 'The subject location is the current location of the object.',
         'domain': 'Location',
         'domain_of': ['Location'],
         'exact_mappings': ['legacy_pimo:isLocationOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'inverse': 'hasLocation',
         'is_a': 'isRelated',
         'multivalued': True,
         'name': 'isLocationOf',
         'owner': 'State',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isLocationOf',
         'title': 'is location of'} })
    locatedWithin: Optional[list[str]] = Field(default=None, title="located within", description="""The subject location is contained within the object location. For example, a room is located within a building or a city is located within a country.""", json_schema_extra = { "linkml_meta": {'description': 'The subject location is contained within the object location. '
                        'For example, a room is located within a building or a city is '
                        'located within a country.',
         'domain': 'Location',
         'domain_of': ['Location'],
         'exact_mappings': ['legacy_pimo:locatedWithin'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['places'],
         'inverse': 'containsLocation',
         'is_a': 'partOf',
         'multivalued': True,
         'name': 'locatedWithin',
         'owner': 'State',
         'range': 'Location',
         'required': False,
         'slot_uri': 'pimo:locatedWithin',
         'title': 'located within'} })
    datatypeProperty: Optional[list[str]] = Field(default=None, title="datatype property", description="""The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'description': 'The object of statements is a literal, resource, or datatype '
                        'value describing the subject thing. Users should be able to '
                        'edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:datatypeProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'datatypeProperty',
         'owner': 'State',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:datatypeProperty',
         'title': 'datatype property'} })
    groundingOccurrence: Optional[list[str]] = Field(default=None, title="grounding occurrence", description="""The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing,  one InformationElement can be the groundingOccurrence of only one Thing.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
         'description': 'The subject Thing represents the entity that is described in '
                        'the object InformationElement. The subject Thing is the '
                        'canonical, unique representation in the personal information '
                        'model for the entity described in the object. Multiple '
                        'InformationElements can be the grounding occurrence of the '
                        'same Thing,  one InformationElement can be the '
                        'groundingOccurrence of only one Thing.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:groundingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'groundingOccurrence',
         'owner': 'State',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:groundingOccurrence',
         'title': 'grounding occurrence'} })
    hasDeprecatedRepresentation: Optional[list[str]] = Field(default=None, title="has deprecated representation", description="""The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing was represented previously using the object '
                        'resource. This indicates that the object resource was a '
                        'duplicate representation of the subject and merged with the '
                        'subject. Implementations can use this property to resolve '
                        'dangling links in distributed system. When encountering '
                        'resources that are deprecated representations of a Thing, '
                        'they should be replaced with the Thing. The range is not '
                        'declared as we assume all knowledge about the object is gone, '
                        'including its rdf:type.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasDeprecatedRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasDeprecatedRepresentation',
         'owner': 'State',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasDeprecatedRepresentation',
         'title': 'has deprecated representation'} })
    hasOtherRepresentation: Optional[list[str]] = Field(default=None, title="has other representation", description="""hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. 
This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations).
This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object).
hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive).

For example, the URI of a  foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world.

TODO: rename this to subjectIndicatorRef to resemble topic maps ideas?""", json_schema_extra = { "linkml_meta": {'description': 'hasOtherRepresentation points from a Thing in your PIMO to a '
                        'thing in an ontology that represents the same real world '
                        'thing. \n'
                        'This means that the real world object O represented by an '
                        'instance I1 has additional representations (as instances '
                        'I2-In of different conceptualizations).\n'
                        'This means: IF (I_i represents O_j in Ontology_k) AND (I_m '
                        'represents O_n in Ontology_o) THEN (O_n and O_j are the same '
                        'object).\n'
                        'hasOtherRepresentation is a transitive relation, but not '
                        'equivalent (not symmetric nor reflexive).\n'
                        '\n'
                        'For example, the URI of a  foaf:Person representation '
                        'published on the web is a hasOtherRepresentation for the '
                        'person. This property is inverse functional, two Things from '
                        'two information models having the same hasOtherRepresentation '
                        'are considered to be representations of the same entity from '
                        'the real world.\n'
                        '\n'
                        'TODO: rename this to subjectIndicatorRef to resemble topic '
                        'maps ideas?',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasOtherRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'hasOtherRepresentation',
         'owner': 'State',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasOtherRepresentation',
         'title': 'has other representation',
         'transitive': True} })
    hasPart: Optional[list[str]] = Field(default=None, title="has part", description="""The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive""", json_schema_extra = { "linkml_meta": {'description': 'The object is part of the subject. Like a page is part of a '
                        'book or an engine is part of a car. You can make '
                        'sub-properties of this to reflect more detailed relations. '
                        'The semantics of this relations is the same as '
                        'skos:narrowerPartitive',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasPart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'partOf',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasPart',
         'owner': 'State',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:hasPart',
         'title': 'has part'} })
    hasTag: Optional[list[str]] = Field(default=None, title="has tag", description="""The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object.  Similar semantics as skos:subject.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#hasTag'],
         'description': "The subject's contents describes the object. Or the subject "
                        'can be seen as belonging to the thing described by the '
                        'object.  Similar semantics as skos:subject.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasTag'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isTagFor',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasTag',
         'owner': 'State',
         'range': 'Tag',
         'required': False,
         'slot_uri': 'pimo:hasTag',
         'title': 'has tag'} })
    isRelated: Optional[list[str]] = Field(default=None, title="is related", description="""The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isRelated'],
         'description': 'The thing is related to the other thing. Similar in meaning '
                        'to skos:related. Symmetric but not transitive.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:isRelated'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isRelated',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'isRelated',
         'owner': 'State',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isRelated',
         'title': 'is related'} })
    objectProperty: Optional[list[str]] = Field(default=None, title="object property", description="""The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'description': 'The object of statements is another Thing. Users should be '
                        'able to edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:objectProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'objectProperty',
         'owner': 'State',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:objectProperty',
         'title': 'object property'} })
    occurrence: Optional[list[str]] = Field(default=None, title="occurrence", description="""The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing is represented also in the object resource. '
                        'All facts added to the object resource are valid for the '
                        'subject thing. The subject is the canonical represtation of '
                        'the object. In particual, this implies when (?object ?p ?v) '
                        '-> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). '
                        'The class of the object is not defined, but should be '
                        'compatible with the class of the subject. Occurrence '
                        'relations can be inferred through same identifiers or '
                        'referencingOccurrence relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:occurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'occurrence',
         'owner': 'State',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:occurrence',
         'title': 'occurrence'} })
    partOf: Optional[list[str]] = Field(default=None, title="part of", description="""This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations.""", json_schema_extra = { "linkml_meta": {'description': 'This is part of the object. Like a page is part of a book or '
                        'an engine is part of a car. You can make sub-properties of '
                        'this to reflect more detailed relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:partOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'hasPart',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'partOf',
         'owner': 'State',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:partOf',
         'title': 'part of'} })
    referencingOccurrence: Optional[list[str]] = Field(default=None, title="referencing occurrence", description="""The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity.  The more formal hasOtherRepresentation property can be used when an ontology about the subject exists.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'The subject thing is described in the object document. '
                        'Ideally, the document is public and its primary topic is the '
                        'thing. Although this property is not inverse-functional '
                        '(because the Occurrences are not canonical elements of a '
                        'formal ontology) this property allows to use public '
                        'documents, such as wikipedia pages, as indicators identity.  '
                        'The more formal hasOtherRepresentation property can be used '
                        'when an ontology about the subject exists.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:referencingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'referencingOccurrence',
         'owner': 'State',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:referencingOccurrence',
         'title': 'referencing occurrence'} })
    hasFolder: Optional[list[str]] = Field(default=None, title="has folder", description="""Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or  suggest the folder for new documents related to the Thing or Class.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nfo#Folder'}},
         'description': 'Folders can be used to store information elements related to '
                        'a Thing or Class. This property can be used to connect a '
                        'Class or Thing to existing Folders. Implementations can '
                        'suggest annotations for documents stored inside these folders '
                        'or  suggest the folder for new documents related to the Thing '
                        'or Class.',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:hasFolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasFolder',
         'owner': 'State',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasFolder',
         'title': 'has folder'} })
    wikiText: Optional[str] = Field(default=None, title="wiki text", description="""A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format).""", json_schema_extra = { "linkml_meta": {'description': 'A wiki-like free-text description of a Thing or a Class. The '
                        'text can be formatted using a limited set of HTML elements '
                        'and can contain links to other Things. The format is '
                        'described in detail in the WIF specification '
                        '(http://semanticweb.org/wiki/Wiki_Interchange_Format).',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:wikiText'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'wikiText',
         'owner': 'State',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:wikiText',
         'title': 'wiki text'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'State',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'State',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Tag(Thing):
    """
    Tags in the context of PIMO. A marker class for Things that are used to categorize documents (or other things). Tags must be a kind of Thing and must have a unique label. Documents should not be Tags by default.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'annotations': {'classRole': {'tag': 'classRole',
                                       'value': 'http://www.semanticdesktop.org/ontologies/2007/11/01/pimo#AbstractClass'},
                         'role': {'tag': 'role', 'value': 'abstract'}},
         'broad_mappings': ['https://w3id.org/semanticdesktop/nao#Tag'],
         'class_uri': 'pimo:Tag',
         'description': 'Tags in the context of PIMO. A marker class for Things that '
                        'are used to categorize documents (or other things). Tags must '
                        'be a kind of Thing and must have a unique label. Documents '
                        'should not be Tags by default.',
         'exact_mappings': ['legacy_pimo:Tag'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['organising'],
         'is_a': 'Thing',
         'name': 'Tag',
         'slots': ['isTagFor', 'tagLabel'],
         'title': 'Tag'})

    isTagFor: Optional[list[str]] = Field(default=None, title="is tag for", description="""This thing is described further in the object thing. Similar  semantics as skos:isSubjectOf.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isTagFor'],
         'description': 'This thing is described further in the object thing. Similar  '
                        'semantics as skos:isSubjectOf.',
         'domain': 'Tag',
         'domain_of': ['Tag'],
         'exact_mappings': ['legacy_pimo:isTagFor'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['organising'],
         'inverse': 'hasTag',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'isTagFor',
         'owner': 'Tag',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isTagFor',
         'title': 'is tag for'} })
    tagLabel: str = Field(default=..., title="tag label", description="""The unique label of the tag. The label must be unique within the scope of one PersonalInformationModel. It is required and a subproperty of nao:prefLabel. It clarifies the use of nao:personalIdentifier by restricting the scope to tags. Semantically equivalent to skos:prefLabel, where uniqueness of labels is also recommended.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#personalIdentifier',
                            'https://w3id.org/semanticdesktop/nao#prefLabel'],
         'description': 'The unique label of the tag. The label must be unique within '
                        'the scope of one PersonalInformationModel. It is required and '
                        'a subproperty of nao:prefLabel. It clarifies the use of '
                        'nao:personalIdentifier by restricting the scope to tags. '
                        'Semantically equivalent to skos:prefLabel, where uniqueness '
                        'of labels is also recommended.',
         'domain': 'Tag',
         'domain_of': ['Tag'],
         'exact_mappings': ['legacy_pimo:tagLabel'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['organising'],
         'multivalued': False,
         'name': 'tagLabel',
         'owner': 'Tag',
         'range': 'string',
         'required': True,
         'slot_uri': 'pimo:tagLabel',
         'title': 'tag label'} })
    datatypeProperty: Optional[list[str]] = Field(default=None, title="datatype property", description="""The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'description': 'The object of statements is a literal, resource, or datatype '
                        'value describing the subject thing. Users should be able to '
                        'edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:datatypeProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'datatypeProperty',
         'owner': 'Tag',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:datatypeProperty',
         'title': 'datatype property'} })
    groundingOccurrence: Optional[list[str]] = Field(default=None, title="grounding occurrence", description="""The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing,  one InformationElement can be the groundingOccurrence of only one Thing.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
         'description': 'The subject Thing represents the entity that is described in '
                        'the object InformationElement. The subject Thing is the '
                        'canonical, unique representation in the personal information '
                        'model for the entity described in the object. Multiple '
                        'InformationElements can be the grounding occurrence of the '
                        'same Thing,  one InformationElement can be the '
                        'groundingOccurrence of only one Thing.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:groundingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'groundingOccurrence',
         'owner': 'Tag',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:groundingOccurrence',
         'title': 'grounding occurrence'} })
    hasDeprecatedRepresentation: Optional[list[str]] = Field(default=None, title="has deprecated representation", description="""The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing was represented previously using the object '
                        'resource. This indicates that the object resource was a '
                        'duplicate representation of the subject and merged with the '
                        'subject. Implementations can use this property to resolve '
                        'dangling links in distributed system. When encountering '
                        'resources that are deprecated representations of a Thing, '
                        'they should be replaced with the Thing. The range is not '
                        'declared as we assume all knowledge about the object is gone, '
                        'including its rdf:type.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasDeprecatedRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasDeprecatedRepresentation',
         'owner': 'Tag',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasDeprecatedRepresentation',
         'title': 'has deprecated representation'} })
    hasOtherRepresentation: Optional[list[str]] = Field(default=None, title="has other representation", description="""hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. 
This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations).
This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object).
hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive).

For example, the URI of a  foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world.

TODO: rename this to subjectIndicatorRef to resemble topic maps ideas?""", json_schema_extra = { "linkml_meta": {'description': 'hasOtherRepresentation points from a Thing in your PIMO to a '
                        'thing in an ontology that represents the same real world '
                        'thing. \n'
                        'This means that the real world object O represented by an '
                        'instance I1 has additional representations (as instances '
                        'I2-In of different conceptualizations).\n'
                        'This means: IF (I_i represents O_j in Ontology_k) AND (I_m '
                        'represents O_n in Ontology_o) THEN (O_n and O_j are the same '
                        'object).\n'
                        'hasOtherRepresentation is a transitive relation, but not '
                        'equivalent (not symmetric nor reflexive).\n'
                        '\n'
                        'For example, the URI of a  foaf:Person representation '
                        'published on the web is a hasOtherRepresentation for the '
                        'person. This property is inverse functional, two Things from '
                        'two information models having the same hasOtherRepresentation '
                        'are considered to be representations of the same entity from '
                        'the real world.\n'
                        '\n'
                        'TODO: rename this to subjectIndicatorRef to resemble topic '
                        'maps ideas?',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasOtherRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'hasOtherRepresentation',
         'owner': 'Tag',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasOtherRepresentation',
         'title': 'has other representation',
         'transitive': True} })
    hasPart: Optional[list[str]] = Field(default=None, title="has part", description="""The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive""", json_schema_extra = { "linkml_meta": {'description': 'The object is part of the subject. Like a page is part of a '
                        'book or an engine is part of a car. You can make '
                        'sub-properties of this to reflect more detailed relations. '
                        'The semantics of this relations is the same as '
                        'skos:narrowerPartitive',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasPart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'partOf',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasPart',
         'owner': 'Tag',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:hasPart',
         'title': 'has part'} })
    hasTag: Optional[list[str]] = Field(default=None, title="has tag", description="""The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object.  Similar semantics as skos:subject.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#hasTag'],
         'description': "The subject's contents describes the object. Or the subject "
                        'can be seen as belonging to the thing described by the '
                        'object.  Similar semantics as skos:subject.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasTag'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isTagFor',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasTag',
         'owner': 'Tag',
         'range': 'Tag',
         'required': False,
         'slot_uri': 'pimo:hasTag',
         'title': 'has tag'} })
    isRelated: Optional[list[str]] = Field(default=None, title="is related", description="""The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isRelated'],
         'description': 'The thing is related to the other thing. Similar in meaning '
                        'to skos:related. Symmetric but not transitive.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:isRelated'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isRelated',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'isRelated',
         'owner': 'Tag',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isRelated',
         'title': 'is related'} })
    objectProperty: Optional[list[str]] = Field(default=None, title="object property", description="""The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'description': 'The object of statements is another Thing. Users should be '
                        'able to edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:objectProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'objectProperty',
         'owner': 'Tag',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:objectProperty',
         'title': 'object property'} })
    occurrence: Optional[list[str]] = Field(default=None, title="occurrence", description="""The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing is represented also in the object resource. '
                        'All facts added to the object resource are valid for the '
                        'subject thing. The subject is the canonical represtation of '
                        'the object. In particual, this implies when (?object ?p ?v) '
                        '-> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). '
                        'The class of the object is not defined, but should be '
                        'compatible with the class of the subject. Occurrence '
                        'relations can be inferred through same identifiers or '
                        'referencingOccurrence relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:occurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'occurrence',
         'owner': 'Tag',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:occurrence',
         'title': 'occurrence'} })
    partOf: Optional[list[str]] = Field(default=None, title="part of", description="""This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations.""", json_schema_extra = { "linkml_meta": {'description': 'This is part of the object. Like a page is part of a book or '
                        'an engine is part of a car. You can make sub-properties of '
                        'this to reflect more detailed relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:partOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'hasPart',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'partOf',
         'owner': 'Tag',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:partOf',
         'title': 'part of'} })
    referencingOccurrence: Optional[list[str]] = Field(default=None, title="referencing occurrence", description="""The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity.  The more formal hasOtherRepresentation property can be used when an ontology about the subject exists.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'The subject thing is described in the object document. '
                        'Ideally, the document is public and its primary topic is the '
                        'thing. Although this property is not inverse-functional '
                        '(because the Occurrences are not canonical elements of a '
                        'formal ontology) this property allows to use public '
                        'documents, such as wikipedia pages, as indicators identity.  '
                        'The more formal hasOtherRepresentation property can be used '
                        'when an ontology about the subject exists.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:referencingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'referencingOccurrence',
         'owner': 'Tag',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:referencingOccurrence',
         'title': 'referencing occurrence'} })
    hasFolder: Optional[list[str]] = Field(default=None, title="has folder", description="""Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or  suggest the folder for new documents related to the Thing or Class.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nfo#Folder'}},
         'description': 'Folders can be used to store information elements related to '
                        'a Thing or Class. This property can be used to connect a '
                        'Class or Thing to existing Folders. Implementations can '
                        'suggest annotations for documents stored inside these folders '
                        'or  suggest the folder for new documents related to the Thing '
                        'or Class.',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:hasFolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasFolder',
         'owner': 'Tag',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasFolder',
         'title': 'has folder'} })
    wikiText: Optional[str] = Field(default=None, title="wiki text", description="""A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format).""", json_schema_extra = { "linkml_meta": {'description': 'A wiki-like free-text description of a Thing or a Class. The '
                        'text can be formatted using a limited set of HTML elements '
                        'and can contain links to other Things. The format is '
                        'described in detail in the WIF specification '
                        '(http://semanticweb.org/wiki/Wiki_Interchange_Format).',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:wikiText'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'wikiText',
         'owner': 'Tag',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:wikiText',
         'title': 'wiki text'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'Tag',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Tag',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Task(ProcessConcept):
    """
    A (usually assigned) piece of work (often to be finished within a certain time). (Definition from Merriam-Webster)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'pimo:Task',
         'description': 'A (usually assigned) piece of work (often to be finished '
                        'within a certain time). (Definition from Merriam-Webster)',
         'exact_mappings': ['legacy_pimo:Task'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['events_and_work'],
         'is_a': 'ProcessConcept',
         'name': 'Task',
         'slots': ['taskDueTime'],
         'title': 'Task'})

    taskDueTime: Optional[list[datetime ]] = Field(default=None, title="task due time", description="""when is this task due? Represented in ISO 8601, example: 2003-11-22T17:00:00""", json_schema_extra = { "linkml_meta": {'description': 'when is this task due? Represented in ISO 8601, example: '
                        '2003-11-22T17:00:00',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_pimo:taskDueTime'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['events_and_work'],
         'is_a': 'datatypeProperty',
         'multivalued': True,
         'name': 'taskDueTime',
         'owner': 'Task',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'pimo:taskDueTime',
         'title': 'task due time'} })
    dtend: Optional[list[datetime ]] = Field(default=None, title="end date", description="""This property specifies the date and time when a process ends. Inspired by NCAL:dtend.""", json_schema_extra = { "linkml_meta": {'description': 'This property specifies the date and time when a process '
                        'ends. Inspired by NCAL:dtend.',
         'domain': 'ProcessConcept',
         'domain_of': ['ProcessConcept'],
         'exact_mappings': ['legacy_pimo:dtend'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['events_and_work'],
         'is_a': 'datatypeProperty',
         'multivalued': True,
         'name': 'dtend',
         'owner': 'Task',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'pimo:dtend',
         'title': 'end date'} })
    dtstart: Optional[list[datetime ]] = Field(default=None, title="start date", description="""This property specifies when the process begins. Inspired by NCAL:dtstart.""", json_schema_extra = { "linkml_meta": {'description': 'This property specifies when the process begins. Inspired by '
                        'NCAL:dtstart.',
         'domain': 'ProcessConcept',
         'domain_of': ['ProcessConcept'],
         'exact_mappings': ['legacy_pimo:dtstart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['events_and_work'],
         'is_a': 'datatypeProperty',
         'multivalued': True,
         'name': 'dtstart',
         'owner': 'Task',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'pimo:dtstart',
         'title': 'start date'} })
    duration: Optional[list[str]] = Field(default=None, title="duration", description="""The duration of the process (meeting, event, etc). Difference between start and end time.""", json_schema_extra = { "linkml_meta": {'description': 'The duration of the process (meeting, event, etc). Difference '
                        'between start and end time.',
         'domain': 'ProcessConcept',
         'domain_of': ['ProcessConcept'],
         'exact_mappings': ['legacy_pimo:duration'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['events_and_work'],
         'is_a': 'datatypeProperty',
         'multivalued': True,
         'name': 'duration',
         'owner': 'Task',
         'range': 'xsdDuration',
         'required': False,
         'slot_uri': 'pimo:duration',
         'title': 'duration'} })
    datatypeProperty: Optional[list[str]] = Field(default=None, title="datatype property", description="""The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'description': 'The object of statements is a literal, resource, or datatype '
                        'value describing the subject thing. Users should be able to '
                        'edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:datatypeProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'datatypeProperty',
         'owner': 'Task',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:datatypeProperty',
         'title': 'datatype property'} })
    groundingOccurrence: Optional[list[str]] = Field(default=None, title="grounding occurrence", description="""The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing,  one InformationElement can be the groundingOccurrence of only one Thing.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
         'description': 'The subject Thing represents the entity that is described in '
                        'the object InformationElement. The subject Thing is the '
                        'canonical, unique representation in the personal information '
                        'model for the entity described in the object. Multiple '
                        'InformationElements can be the grounding occurrence of the '
                        'same Thing,  one InformationElement can be the '
                        'groundingOccurrence of only one Thing.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:groundingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'groundingOccurrence',
         'owner': 'Task',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:groundingOccurrence',
         'title': 'grounding occurrence'} })
    hasDeprecatedRepresentation: Optional[list[str]] = Field(default=None, title="has deprecated representation", description="""The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing was represented previously using the object '
                        'resource. This indicates that the object resource was a '
                        'duplicate representation of the subject and merged with the '
                        'subject. Implementations can use this property to resolve '
                        'dangling links in distributed system. When encountering '
                        'resources that are deprecated representations of a Thing, '
                        'they should be replaced with the Thing. The range is not '
                        'declared as we assume all knowledge about the object is gone, '
                        'including its rdf:type.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasDeprecatedRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasDeprecatedRepresentation',
         'owner': 'Task',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasDeprecatedRepresentation',
         'title': 'has deprecated representation'} })
    hasOtherRepresentation: Optional[list[str]] = Field(default=None, title="has other representation", description="""hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. 
This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations).
This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object).
hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive).

For example, the URI of a  foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world.

TODO: rename this to subjectIndicatorRef to resemble topic maps ideas?""", json_schema_extra = { "linkml_meta": {'description': 'hasOtherRepresentation points from a Thing in your PIMO to a '
                        'thing in an ontology that represents the same real world '
                        'thing. \n'
                        'This means that the real world object O represented by an '
                        'instance I1 has additional representations (as instances '
                        'I2-In of different conceptualizations).\n'
                        'This means: IF (I_i represents O_j in Ontology_k) AND (I_m '
                        'represents O_n in Ontology_o) THEN (O_n and O_j are the same '
                        'object).\n'
                        'hasOtherRepresentation is a transitive relation, but not '
                        'equivalent (not symmetric nor reflexive).\n'
                        '\n'
                        'For example, the URI of a  foaf:Person representation '
                        'published on the web is a hasOtherRepresentation for the '
                        'person. This property is inverse functional, two Things from '
                        'two information models having the same hasOtherRepresentation '
                        'are considered to be representations of the same entity from '
                        'the real world.\n'
                        '\n'
                        'TODO: rename this to subjectIndicatorRef to resemble topic '
                        'maps ideas?',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasOtherRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'hasOtherRepresentation',
         'owner': 'Task',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasOtherRepresentation',
         'title': 'has other representation',
         'transitive': True} })
    hasPart: Optional[list[str]] = Field(default=None, title="has part", description="""The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive""", json_schema_extra = { "linkml_meta": {'description': 'The object is part of the subject. Like a page is part of a '
                        'book or an engine is part of a car. You can make '
                        'sub-properties of this to reflect more detailed relations. '
                        'The semantics of this relations is the same as '
                        'skos:narrowerPartitive',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasPart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'partOf',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasPart',
         'owner': 'Task',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:hasPart',
         'title': 'has part'} })
    hasTag: Optional[list[str]] = Field(default=None, title="has tag", description="""The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object.  Similar semantics as skos:subject.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#hasTag'],
         'description': "The subject's contents describes the object. Or the subject "
                        'can be seen as belonging to the thing described by the '
                        'object.  Similar semantics as skos:subject.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasTag'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isTagFor',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasTag',
         'owner': 'Task',
         'range': 'Tag',
         'required': False,
         'slot_uri': 'pimo:hasTag',
         'title': 'has tag'} })
    isRelated: Optional[list[str]] = Field(default=None, title="is related", description="""The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isRelated'],
         'description': 'The thing is related to the other thing. Similar in meaning '
                        'to skos:related. Symmetric but not transitive.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:isRelated'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isRelated',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'isRelated',
         'owner': 'Task',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isRelated',
         'title': 'is related'} })
    objectProperty: Optional[list[str]] = Field(default=None, title="object property", description="""The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'description': 'The object of statements is another Thing. Users should be '
                        'able to edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:objectProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'objectProperty',
         'owner': 'Task',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:objectProperty',
         'title': 'object property'} })
    occurrence: Optional[list[str]] = Field(default=None, title="occurrence", description="""The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing is represented also in the object resource. '
                        'All facts added to the object resource are valid for the '
                        'subject thing. The subject is the canonical represtation of '
                        'the object. In particual, this implies when (?object ?p ?v) '
                        '-> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). '
                        'The class of the object is not defined, but should be '
                        'compatible with the class of the subject. Occurrence '
                        'relations can be inferred through same identifiers or '
                        'referencingOccurrence relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:occurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'occurrence',
         'owner': 'Task',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:occurrence',
         'title': 'occurrence'} })
    partOf: Optional[list[str]] = Field(default=None, title="part of", description="""This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations.""", json_schema_extra = { "linkml_meta": {'description': 'This is part of the object. Like a page is part of a book or '
                        'an engine is part of a car. You can make sub-properties of '
                        'this to reflect more detailed relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:partOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'hasPart',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'partOf',
         'owner': 'Task',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:partOf',
         'title': 'part of'} })
    referencingOccurrence: Optional[list[str]] = Field(default=None, title="referencing occurrence", description="""The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity.  The more formal hasOtherRepresentation property can be used when an ontology about the subject exists.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'The subject thing is described in the object document. '
                        'Ideally, the document is public and its primary topic is the '
                        'thing. Although this property is not inverse-functional '
                        '(because the Occurrences are not canonical elements of a '
                        'formal ontology) this property allows to use public '
                        'documents, such as wikipedia pages, as indicators identity.  '
                        'The more formal hasOtherRepresentation property can be used '
                        'when an ontology about the subject exists.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:referencingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'referencingOccurrence',
         'owner': 'Task',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:referencingOccurrence',
         'title': 'referencing occurrence'} })
    hasFolder: Optional[list[str]] = Field(default=None, title="has folder", description="""Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or  suggest the folder for new documents related to the Thing or Class.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nfo#Folder'}},
         'description': 'Folders can be used to store information elements related to '
                        'a Thing or Class. This property can be used to connect a '
                        'Class or Thing to existing Folders. Implementations can '
                        'suggest annotations for documents stored inside these folders '
                        'or  suggest the folder for new documents related to the Thing '
                        'or Class.',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:hasFolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasFolder',
         'owner': 'Task',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasFolder',
         'title': 'has folder'} })
    wikiText: Optional[str] = Field(default=None, title="wiki text", description="""A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format).""", json_schema_extra = { "linkml_meta": {'description': 'A wiki-like free-text description of a Thing or a Class. The '
                        'text can be formatted using a limited set of HTML elements '
                        'and can contain links to other Things. The format is '
                        'described in detail in the WIF specification '
                        '(http://semanticweb.org/wiki/Wiki_Interchange_Format).',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:wikiText'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'wikiText',
         'owner': 'Task',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:wikiText',
         'title': 'wiki text'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'Task',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Task',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Topic(Tag, Thing):
    """
    A topic is the subject of a discussion or document. Topics are distinguished from Things in their taxonomic nature, examples are scientific areas such as \"Information Science\", \"Biology\", or categories used in content syndication such as \"Sports\", \"Politics\". They are specific to the user's domain.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'pimo:Topic',
         'description': 'A topic is the subject of a discussion or document. Topics '
                        'are distinguished from Things in their taxonomic nature, '
                        'examples are scientific areas such as "Information Science", '
                        '"Biology", or categories used in content syndication such as '
                        '"Sports", "Politics". They are specific to the user\'s '
                        'domain.',
         'exact_mappings': ['legacy_pimo:Topic'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['organising'],
         'is_a': 'Tag',
         'mixins': ['Thing'],
         'name': 'Topic',
         'slots': ['subTopic', 'superTopic'],
         'title': 'Topic'})

    subTopic: Optional[list[str]] = Field(default=None, title="sub topic", description="""The object topic is more specific in meaning than the subject topic. Transitive. Similar in meaning to skos:narrower""", json_schema_extra = { "linkml_meta": {'description': 'The object topic is more specific in meaning than the subject '
                        'topic. Transitive. Similar in meaning to skos:narrower',
         'domain': 'Topic',
         'domain_of': ['Topic'],
         'exact_mappings': ['legacy_pimo:subTopic'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['organising'],
         'inverse': 'superTopic',
         'is_a': 'hasPart',
         'mixins': ['objectProperty'],
         'multivalued': True,
         'name': 'subTopic',
         'owner': 'Topic',
         'range': 'Topic',
         'required': False,
         'slot_uri': 'pimo:subTopic',
         'title': 'sub topic',
         'transitive': True} })
    superTopic: Optional[list[str]] = Field(default=None, title="broader topic", description="""The object topic is more general in meaning than the subject topic. Transitive. Similar to skos:broader.""", json_schema_extra = { "linkml_meta": {'description': 'The object topic is more general in meaning than the subject '
                        'topic. Transitive. Similar to skos:broader.',
         'domain': 'Topic',
         'domain_of': ['Topic'],
         'exact_mappings': ['legacy_pimo:superTopic'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['organising'],
         'inverse': 'subTopic',
         'is_a': 'objectProperty',
         'mixins': ['partOf'],
         'multivalued': True,
         'name': 'superTopic',
         'owner': 'Topic',
         'range': 'Topic',
         'required': False,
         'slot_uri': 'pimo:superTopic',
         'title': 'broader topic',
         'transitive': True} })
    datatypeProperty: Optional[list[str]] = Field(default=None, title="datatype property", description="""The object of statements is a literal, resource, or datatype value describing the subject thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'description': 'The object of statements is a literal, resource, or datatype '
                        'value describing the subject thing. Users should be able to '
                        'edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:datatypeProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'datatypeProperty',
         'owner': 'Topic',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:datatypeProperty',
         'title': 'datatype property'} })
    groundingOccurrence: Optional[list[str]] = Field(default=None, title="grounding occurrence", description="""The subject Thing represents the entity that is described in the object InformationElement. The subject Thing is the canonical, unique representation in the personal information model for the entity described in the object. Multiple InformationElements can be the grounding occurrence of the same Thing,  one InformationElement can be the groundingOccurrence of only one Thing.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#InverseFunctionalProperty'}},
         'description': 'The subject Thing represents the entity that is described in '
                        'the object InformationElement. The subject Thing is the '
                        'canonical, unique representation in the personal information '
                        'model for the entity described in the object. Multiple '
                        'InformationElements can be the grounding occurrence of the '
                        'same Thing,  one InformationElement can be the '
                        'groundingOccurrence of only one Thing.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:groundingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'groundingOccurrence',
         'owner': 'Topic',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:groundingOccurrence',
         'title': 'grounding occurrence'} })
    hasDeprecatedRepresentation: Optional[list[str]] = Field(default=None, title="has deprecated representation", description="""The subject Thing was represented previously using the object resource. This indicates that the object resource was a duplicate representation of the subject and merged with the subject. Implementations can use this property to resolve dangling links in distributed system. When encountering resources that are deprecated representations of a Thing, they should be replaced with the Thing. The range is not declared as we assume all knowledge about the object is gone, including its rdf:type.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing was represented previously using the object '
                        'resource. This indicates that the object resource was a '
                        'duplicate representation of the subject and merged with the '
                        'subject. Implementations can use this property to resolve '
                        'dangling links in distributed system. When encountering '
                        'resources that are deprecated representations of a Thing, '
                        'they should be replaced with the Thing. The range is not '
                        'declared as we assume all knowledge about the object is gone, '
                        'including its rdf:type.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasDeprecatedRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasDeprecatedRepresentation',
         'owner': 'Topic',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasDeprecatedRepresentation',
         'title': 'has deprecated representation'} })
    hasOtherRepresentation: Optional[list[str]] = Field(default=None, title="has other representation", description="""hasOtherRepresentation points from a Thing in your PIMO to a thing in an ontology that represents the same real world thing. 
This means that the real world object O represented by an instance I1 has additional representations (as instances I2-In of different conceptualizations).
This means: IF (I_i represents O_j in Ontology_k) AND (I_m represents O_n in Ontology_o) THEN (O_n and O_j are the same object).
hasOtherRepresentation is a transitive relation, but not equivalent (not symmetric nor reflexive).

For example, the URI of a  foaf:Person representation published on the web is a hasOtherRepresentation for the person. This property is inverse functional, two Things from two information models having the same hasOtherRepresentation are considered to be representations of the same entity from the real world.

TODO: rename this to subjectIndicatorRef to resemble topic maps ideas?""", json_schema_extra = { "linkml_meta": {'description': 'hasOtherRepresentation points from a Thing in your PIMO to a '
                        'thing in an ontology that represents the same real world '
                        'thing. \n'
                        'This means that the real world object O represented by an '
                        'instance I1 has additional representations (as instances '
                        'I2-In of different conceptualizations).\n'
                        'This means: IF (I_i represents O_j in Ontology_k) AND (I_m '
                        'represents O_n in Ontology_o) THEN (O_n and O_j are the same '
                        'object).\n'
                        'hasOtherRepresentation is a transitive relation, but not '
                        'equivalent (not symmetric nor reflexive).\n'
                        '\n'
                        'For example, the URI of a  foaf:Person representation '
                        'published on the web is a hasOtherRepresentation for the '
                        'person. This property is inverse functional, two Things from '
                        'two information models having the same hasOtherRepresentation '
                        'are considered to be representations of the same entity from '
                        'the real world.\n'
                        '\n'
                        'TODO: rename this to subjectIndicatorRef to resemble topic '
                        'maps ideas?',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasOtherRepresentation'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'is_a': 'occurrence',
         'multivalued': True,
         'name': 'hasOtherRepresentation',
         'owner': 'Topic',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasOtherRepresentation',
         'title': 'has other representation',
         'transitive': True} })
    hasPart: Optional[list[str]] = Field(default=None, title="has part", description="""The object is part of the subject. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations. The semantics of this relations is the same as skos:narrowerPartitive""", json_schema_extra = { "linkml_meta": {'description': 'The object is part of the subject. Like a page is part of a '
                        'book or an engine is part of a car. You can make '
                        'sub-properties of this to reflect more detailed relations. '
                        'The semantics of this relations is the same as '
                        'skos:narrowerPartitive',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasPart'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'partOf',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasPart',
         'owner': 'Topic',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:hasPart',
         'title': 'has part'} })
    hasTag: Optional[list[str]] = Field(default=None, title="has tag", description="""The subject's contents describes the object. Or the subject can be seen as belonging to the thing described by the object.  Similar semantics as skos:subject.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#hasTag'],
         'description': "The subject's contents describes the object. Or the subject "
                        'can be seen as belonging to the thing described by the '
                        'object.  Similar semantics as skos:subject.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:hasTag'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isTagFor',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'hasTag',
         'owner': 'Topic',
         'range': 'Tag',
         'required': False,
         'slot_uri': 'pimo:hasTag',
         'title': 'has tag'} })
    isRelated: Optional[list[str]] = Field(default=None, title="is related", description="""The thing is related to the other thing. Similar in meaning to skos:related. Symmetric but not transitive.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isRelated'],
         'description': 'The thing is related to the other thing. Similar in meaning '
                        'to skos:related. Symmetric but not transitive.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:isRelated'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'isRelated',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'isRelated',
         'owner': 'Topic',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isRelated',
         'title': 'is related'} })
    objectProperty: Optional[list[str]] = Field(default=None, title="object property", description="""The object of statements is another Thing. Users should be able to edit statements defined with this property. Abstract super-property.""", json_schema_extra = { "linkml_meta": {'description': 'The object of statements is another Thing. Users should be '
                        'able to edit statements defined with this property. Abstract '
                        'super-property.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:objectProperty'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'objectProperty',
         'owner': 'Topic',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:objectProperty',
         'title': 'object property'} })
    occurrence: Optional[list[str]] = Field(default=None, title="occurrence", description="""The subject Thing is represented also in the object resource. All facts added to the object resource are valid for the subject thing. The subject is the canonical represtation of the object. In particual, this implies when (?object ?p ?v) -> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). The class of the object is not defined, but should be compatible with the class of the subject. Occurrence relations can be inferred through same identifiers or referencingOccurrence relations.""", json_schema_extra = { "linkml_meta": {'description': 'The subject Thing is represented also in the object resource. '
                        'All facts added to the object resource are valid for the '
                        'subject thing. The subject is the canonical represtation of '
                        'the object. In particual, this implies when (?object ?p ?v) '
                        '-> (?subject ?p ?v) and (?s ?p ?object) -> (?s ?p ?subject). '
                        'The class of the object is not defined, but should be '
                        'compatible with the class of the subject. Occurrence '
                        'relations can be inferred through same identifiers or '
                        'referencingOccurrence relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:occurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'occurrence',
         'owner': 'Topic',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:occurrence',
         'title': 'occurrence'} })
    partOf: Optional[list[str]] = Field(default=None, title="part of", description="""This is part of the object. Like a page is part of a book or an engine is part of a car. You can make sub-properties of this to reflect more detailed relations.""", json_schema_extra = { "linkml_meta": {'description': 'This is part of the object. Like a page is part of a book or '
                        'an engine is part of a car. You can make sub-properties of '
                        'this to reflect more detailed relations.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:partOf'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'inverse': 'hasPart',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'partOf',
         'owner': 'Topic',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:partOf',
         'title': 'part of'} })
    referencingOccurrence: Optional[list[str]] = Field(default=None, title="referencing occurrence", description="""The subject thing is described in the object document. Ideally, the document is public and its primary topic is the thing. Although this property is not inverse-functional (because the Occurrences are not canonical elements of a formal ontology) this property allows to use public documents, such as wikipedia pages, as indicators identity.  The more formal hasOtherRepresentation property can be used when an ontology about the subject exists.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'The subject thing is described in the object document. '
                        'Ideally, the document is public and its primary topic is the '
                        'thing. Although this property is not inverse-functional '
                        '(because the Occurrences are not canonical elements of a '
                        'formal ontology) this property allows to use public '
                        'documents, such as wikipedia pages, as indicators identity.  '
                        'The more formal hasOtherRepresentation property can be used '
                        'when an ontology about the subject exists.',
         'domain': 'Thing',
         'domain_of': ['Thing'],
         'exact_mappings': ['legacy_pimo:referencingOccurrence'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'referencingOccurrence',
         'owner': 'Topic',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:referencingOccurrence',
         'title': 'referencing occurrence'} })
    isTagFor: Optional[list[str]] = Field(default=None, title="is tag for", description="""This thing is described further in the object thing. Similar  semantics as skos:isSubjectOf.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#isTagFor'],
         'description': 'This thing is described further in the object thing. Similar  '
                        'semantics as skos:isSubjectOf.',
         'domain': 'Tag',
         'domain_of': ['Tag'],
         'exact_mappings': ['legacy_pimo:isTagFor'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['organising'],
         'inverse': 'hasTag',
         'is_a': 'objectProperty',
         'multivalued': True,
         'name': 'isTagFor',
         'owner': 'Topic',
         'range': 'Thing',
         'required': False,
         'slot_uri': 'pimo:isTagFor',
         'title': 'is tag for'} })
    tagLabel: str = Field(default=..., title="tag label", description="""The unique label of the tag. The label must be unique within the scope of one PersonalInformationModel. It is required and a subproperty of nao:prefLabel. It clarifies the use of nao:personalIdentifier by restricting the scope to tags. Semantically equivalent to skos:prefLabel, where uniqueness of labels is also recommended.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/nao#personalIdentifier',
                            'https://w3id.org/semanticdesktop/nao#prefLabel'],
         'description': 'The unique label of the tag. The label must be unique within '
                        'the scope of one PersonalInformationModel. It is required and '
                        'a subproperty of nao:prefLabel. It clarifies the use of '
                        'nao:personalIdentifier by restricting the scope to tags. '
                        'Semantically equivalent to skos:prefLabel, where uniqueness '
                        'of labels is also recommended.',
         'domain': 'Tag',
         'domain_of': ['Tag'],
         'exact_mappings': ['legacy_pimo:tagLabel'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['organising'],
         'multivalued': False,
         'name': 'tagLabel',
         'owner': 'Topic',
         'range': 'string',
         'required': True,
         'slot_uri': 'pimo:tagLabel',
         'title': 'tag label'} })
    hasFolder: Optional[list[str]] = Field(default=None, title="has folder", description="""Folders can be used to store information elements related to a Thing or Class. This property can be used to connect a Class or Thing to existing Folders. Implementations can suggest annotations for documents stored inside these folders or  suggest the folder for new documents related to the Thing or Class.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nfo#Folder'}},
         'description': 'Folders can be used to store information elements related to '
                        'a Thing or Class. This property can be used to connect a '
                        'Class or Thing to existing Folders. Implementations can '
                        'suggest annotations for documents stored inside these folders '
                        'or  suggest the folder for new documents related to the Thing '
                        'or Class.',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:hasFolder'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': True,
         'name': 'hasFolder',
         'owner': 'Topic',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'pimo:hasFolder',
         'title': 'has folder'} })
    wikiText: Optional[str] = Field(default=None, title="wiki text", description="""A wiki-like free-text description of a Thing or a Class. The text can be formatted using a limited set of HTML elements and can contain links to other Things. The format is described in detail in the WIF specification (http://semanticweb.org/wiki/Wiki_Interchange_Format).""", json_schema_extra = { "linkml_meta": {'description': 'A wiki-like free-text description of a Thing or a Class. The '
                        'text can be formatted using a limited set of HTML elements '
                        'and can contain links to other Things. The format is '
                        'described in detail in the WIF specification '
                        '(http://semanticweb.org/wiki/Wiki_Interchange_Format).',
         'domain': 'ClassOrThing',
         'domain_of': ['ClassOrThing'],
         'exact_mappings': ['legacy_pimo:wikiText'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'wikiText',
         'owner': 'Topic',
         'range': 'string',
         'required': False,
         'slot_uri': 'pimo:wikiText',
         'title': 'wiki text'} })
    isDefinedBy: str = Field(default=..., title="is defined by", description="""Each element in a PIMO must be connected to the PIMO, to be able to track multiple PIMOs in a distributed scenario. Also, this is the way to find the user that this Thing belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Each element in a PIMO must be connected to the PIMO, to be '
                        'able to track multiple PIMOs in a distributed scenario. Also, '
                        'this is the way to find the user that this Thing belongs to.',
         'domain': 'ClassOrThingOrPropertyOrAssociation',
         'domain_of': ['ClassOrThingOrPropertyOrAssociation'],
         'exact_mappings': ['legacy_pimo:isDefinedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/pimo',
         'in_subset': ['core_model'],
         'multivalued': False,
         'name': 'isDefinedBy',
         'owner': 'Topic',
         'range': 'PersonalInformationModel',
         'required': True,
         'slot_uri': 'pimo:isDefinedBy',
         'title': 'is defined by'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Topic',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
Resource.model_rebuild()
ClassOrThingOrPropertyOrAssociation.model_rebuild()
Association.model_rebuild()
ClassOrThing.model_rebuild()
ClassRole.model_rebuild()
PersonRole.model_rebuild()
Attendee.model_rebuild()
OrganizationMember.model_rebuild()
PersonalInformationModel.model_rebuild()
Thing.model_rebuild()
Agent.model_rebuild()
Collection.model_rebuild()
Locatable.model_rebuild()
Location.model_rebuild()
Building.model_rebuild()
City.model_rebuild()
Country.model_rebuild()
LogicalMediaType.model_rebuild()
Document.model_rebuild()
BlogPost.model_rebuild()
Contract.model_rebuild()
Note.model_rebuild()
Organization.model_rebuild()
Person.model_rebuild()
PersonGroup.model_rebuild()
ProcessConcept.model_rebuild()
Event.model_rebuild()
Project.model_rebuild()
Room.model_rebuild()
SocialEvent.model_rebuild()
Meeting.model_rebuild()
State.model_rebuild()
Tag.model_rebuild()
Task.model_rebuild()
Topic.model_rebuild()
