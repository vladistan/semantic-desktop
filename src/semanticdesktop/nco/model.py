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





class LinkMLMeta(RootModel):
    root: dict[str, Any] = {}
    model_config = ConfigDict(frozen=True)

    def __getattr__(self, key:str):
        return getattr(self.root, key)

    def __getitem__(self, key:str):
        return self.root[key]

    def __setitem__(self, key:str, value):
        self.root[key] = value

    def __contains__(self, key:str) -> bool:
        return key in self.root


linkml_meta = LinkMLMeta({'annotations': {'source_file': {'tag': 'source_file',
                                     'value': 'sources/v011_nco.trig.in'},
                     'upstream_package': {'tag': 'upstream_package',
                                          'value': 'shared-desktop-ontologies'},
                     'upstream_version': {'tag': 'upstream_version',
                                          'value': '0.11.0-1'}},
     'classes': {'Affiliation': {'class_uri': 'nco:Affiliation',
                                 'description': 'Aggregates three properties '
                                                'defined in RFC2426. Originally '
                                                'all three were attached directly '
                                                'to a person. One person could '
                                                'have only one title and one role '
                                                'within one organization. This '
                                                'class is intended to lift this '
                                                'limitation.',
                                 'exact_mappings': ['legacy_nco:Affiliation'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                 'is_a': 'Role',
                                 'name': 'Affiliation',
                                 'slots': ['department', 'org', 'role', 'title'],
                                 'title': 'Affiliation'},
                 'AudioIMAccount': {'class_uri': 'nco:AudioIMAccount',
                                    'deprecated': 'The source marks this term as '
                                                  'deprecated.',
                                    'description': 'Deprecated in favour of '
                                                   'nco:imCapabilityAudio.',
                                    'exact_mappings': ['legacy_nco:AudioIMAccount'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                    'is_a': 'IMAccount',
                                    'name': 'AudioIMAccount',
                                    'title': 'AudioIMAccount'},
                 'BbsNumber': {'class_uri': 'nco:BbsNumber',
                               'description': 'A Bulletin Board System (BBS) phone '
                                              'number. Inspired by the (TYPE=bbsl) '
                                              'parameter of the TEL property as '
                                              'defined in RFC 2426 sec  3.3.1.',
                               'exact_mappings': ['legacy_nco:BbsNumber'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nco',
                               'is_a': 'ModemNumber',
                               'name': 'BbsNumber',
                               'title': 'BbsNumber'},
                 'CarPhoneNumber': {'class_uri': 'nco:CarPhoneNumber',
                                    'description': 'A car phone number. Inspired '
                                                   'by the (TYPE=car) parameter of '
                                                   'the TEL property as defined in '
                                                   'RFC 2426 sec  3.3.1.',
                                    'exact_mappings': ['legacy_nco:CarPhoneNumber'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                    'is_a': 'VoicePhoneNumber',
                                    'name': 'CarPhoneNumber',
                                    'title': 'CarPhoneNumber'},
                 'CellPhoneNumber': {'class_uri': 'nco:CellPhoneNumber',
                                     'description': 'A cellular phone number. '
                                                    'Inspired by the (TYPE=cell) '
                                                    'parameter of the TEL property '
                                                    'as defined in RFC 2426 sec  '
                                                    '3.3.1. Usually a cellular '
                                                    'phone can accept voice calls '
                                                    'as well as textual messages '
                                                    '(SMS), therefore this class '
                                                    'has two superclasses.',
                                     'exact_mappings': ['legacy_nco:CellPhoneNumber'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                     'is_a': 'MessagingNumber',
                                     'mixins': ['VoicePhoneNumber'],
                                     'name': 'CellPhoneNumber',
                                     'title': 'CellPhoneNumber'},
                 'Contact': {'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#InformationElement',
                                                'http://www.semanticdesktop.org/ontologies/2007/08/15/nao#Party'],
                             'class_uri': 'nco:Contact',
                             'description': 'A Contact. A piece of data that can '
                                            'provide means to identify or '
                                            'communicate with an entity.',
                             'exact_mappings': ['legacy_nco:Contact'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nco',
                             'is_a': 'Role',
                             'name': 'Contact',
                             'slots': ['belongsToGroup',
                                       'birthDate',
                                       'contactUID',
                                       'fullname',
                                       'hasLocation',
                                       'key',
                                       'nickname',
                                       'note',
                                       'photo',
                                       'representative',
                                       'sound'],
                             'title': 'Contact'},
                 'ContactGroup': {'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#InformationElement'],
                                  'class_uri': 'nco:ContactGroup',
                                  'description': 'A group of Contacts. Could be '
                                                 'used to express a group in an '
                                                 'addressbook or on a contact list '
                                                 'of an IM application. One '
                                                 'contact can belong to many '
                                                 'groups.',
                                  'exact_mappings': ['legacy_nco:ContactGroup'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                  'is_a': 'Resource',
                                  'name': 'ContactGroup',
                                  'slots': ['contactGroupName'],
                                  'title': 'ContactGroup'},
                 'ContactList': {'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#InformationElement'],
                                 'class_uri': 'nco:ContactList',
                                 'description': 'A contact list, this class '
                                                'represents an addressbook or a '
                                                'contact list of an IM '
                                                'application. Contacts inside a '
                                                'contact list can belong to '
                                                'contact groups.',
                                 'exact_mappings': ['legacy_nco:ContactList'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                 'is_a': 'Resource',
                                 'name': 'ContactList',
                                 'slots': ['containsContact'],
                                 'title': 'ContactList'},
                 'ContactListDataObject': {'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#DataObject'],
                                           'class_uri': 'nco:ContactListDataObject',
                                           'description': 'An entity occuring on a '
                                                          'contact list (usually '
                                                          'interpreted as an '
                                                          'nco:Contact)',
                                           'exact_mappings': ['legacy_nco:ContactListDataObject'],
                                           'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                           'is_a': 'Resource',
                                           'name': 'ContactListDataObject',
                                           'title': 'ContactListDataObject'},
                 'ContactMedium': {'class_uri': 'nco:ContactMedium',
                                   'description': 'A superclass for all contact '
                                                  'media - ways to contact an '
                                                  'entity represented by a Contact '
                                                  'instance. Some of the '
                                                  'subclasses of this class (the '
                                                  'various kinds of telephone '
                                                  'numbers and postal addresses) '
                                                  'have been inspired by the '
                                                  'values of the TYPE parameter of '
                                                  'ADR and TEL properties defined '
                                                  'in RFC 2426 sec. 3.2.1. and '
                                                  '3.3.1 respectively. Each value '
                                                  'is represented by an '
                                                  'appropriate subclass with two '
                                                  'major exceptions TYPE=home and '
                                                  'TYPE=work. They are to be '
                                                  'expressed by the roles these '
                                                  'contact media are attached to '
                                                  'i.e. contact media with '
                                                  'TYPE=home parameter are to be '
                                                  'attached to the default role '
                                                  '(nco:Contact or '
                                                  'nco:PersonContact), whereas '
                                                  'media with TYPE=work parameter '
                                                  'should be attached to '
                                                  'nco:Affiliation or '
                                                  'nco:OrganizationContact.',
                                   'exact_mappings': ['legacy_nco:ContactMedium'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                   'is_a': 'Resource',
                                   'name': 'ContactMedium',
                                   'slots': ['contactMediumComment'],
                                   'title': 'ContactMedium'},
                 'DomesticDeliveryAddress': {'class_uri': 'nco:DomesticDeliveryAddress',
                                             'description': 'Domestic Delivery '
                                                            'Addresse. Class '
                                                            'inspired by TYPE=dom '
                                                            'parameter of the ADR '
                                                            'property defined in '
                                                            'RFC 2426 sec. 3.2.1',
                                             'exact_mappings': ['legacy_nco:DomesticDeliveryAddress'],
                                             'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                             'is_a': 'PostalAddress',
                                             'name': 'DomesticDeliveryAddress',
                                             'title': 'DomesticDeliveryAddress'},
                 'EmailAddress': {'class_uri': 'nco:EmailAddress',
                                  'description': 'An email address. The '
                                                 'recommended best practice is to '
                                                 'use mailto: uris for instances '
                                                 'of this class.',
                                  'exact_mappings': ['legacy_nco:EmailAddress'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                  'is_a': 'ContactMedium',
                                  'name': 'EmailAddress',
                                  'slots': ['emailAddress'],
                                  'title': 'EmailAddress'},
                 'FaxNumber': {'class_uri': 'nco:FaxNumber',
                               'description': 'A fax number. Inspired by the '
                                              '(TYPE=fax) parameter of the TEL '
                                              'property as defined in RFC 2426 '
                                              'sec  3.3.1.',
                               'exact_mappings': ['legacy_nco:FaxNumber'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nco',
                               'is_a': 'PhoneNumber',
                               'name': 'FaxNumber',
                               'title': 'FaxNumber'},
                 'Gender': {'class_uri': 'nco:Gender',
                            'description': 'Gender. Instances of this class may '
                                           'include male and female.',
                            'exact_mappings': ['legacy_nco:Gender'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nco',
                            'is_a': 'Resource',
                            'name': 'Gender',
                            'title': 'Gender'},
                 'IMAccount': {'class_uri': 'nco:IMAccount',
                               'description': 'An account in an Instant Messaging '
                                              'system.',
                               'exact_mappings': ['legacy_nco:IMAccount'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nco',
                               'is_a': 'ContactMedium',
                               'name': 'IMAccount',
                               'slots': ['hasIMCapability',
                                         'imAccountType',
                                         'imID',
                                         'imNickname',
                                         'imStatus',
                                         'imStatusMessage',
                                         'imStatusType',
                                         'isAccessedBy',
                                         'isBlocked',
                                         'publishesPresenceTo',
                                         'requestedPresenceSubscriptionTo'],
                               'title': 'IMAccount'},
                 'IMCapability': {'class_uri': 'nco:IMCapability',
                                  'description': 'Capabilities of a cetain '
                                                 'IMAccount.',
                                  'exact_mappings': ['legacy_nco:IMCapability'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                  'is_a': 'Resource',
                                  'name': 'IMCapability',
                                  'title': 'imCapability'},
                 'IMStatusType': {'class_uri': 'nco:IMStatusType',
                                  'description': 'The status type of an IMAccount. '
                                                 'Based on the '
                                                 'Connection_Presence_Type '
                                                 'enumeration of the Telepathy '
                                                 'project: '
                                                 'http://telepathy.freedesktop.org/spec/Connection_Interface_Simple_Presence.html#Enum:Connection_Presence_Type',
                                  'exact_mappings': ['legacy_nco:IMStatusType'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                  'is_a': 'Resource',
                                  'name': 'IMStatusType',
                                  'title': 'instant messaging status type'},
                 'InternationalDeliveryAddress': {'class_uri': 'nco:InternationalDeliveryAddress',
                                                  'description': 'International '
                                                                 'Delivery '
                                                                 'Addresse. Class '
                                                                 'inspired by '
                                                                 'TYPE=intl '
                                                                 'parameter of the '
                                                                 'ADR property '
                                                                 'defined in RFC '
                                                                 '2426 sec. 3.2.1',
                                                  'exact_mappings': ['legacy_nco:InternationalDeliveryAddress'],
                                                  'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                                  'is_a': 'PostalAddress',
                                                  'name': 'InternationalDeliveryAddress',
                                                  'title': 'InternationalDeliveryAddress'},
                 'IsdnNumber': {'class_uri': 'nco:IsdnNumber',
                                'description': 'An ISDN phone number. Inspired by '
                                               'the (TYPE=isdn) parameter of the '
                                               'TEL property as defined in RFC '
                                               '2426 sec  3.3.1.',
                                'exact_mappings': ['legacy_nco:IsdnNumber'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                'is_a': 'VoicePhoneNumber',
                                'name': 'IsdnNumber',
                                'title': 'IsdnNumber'},
                 'MessagingNumber': {'class_uri': 'nco:MessagingNumber',
                                     'description': 'A number that can accept '
                                                    'textual messages.',
                                     'exact_mappings': ['legacy_nco:MessagingNumber'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                     'is_a': 'PhoneNumber',
                                     'name': 'MessagingNumber',
                                     'title': 'MessagingNumber'},
                 'ModemNumber': {'class_uri': 'nco:ModemNumber',
                                 'description': 'A modem phone number. Inspired by '
                                                'the (TYPE=modem) parameter of the '
                                                'TEL property as defined in RFC '
                                                '2426 sec  3.3.1.',
                                 'exact_mappings': ['legacy_nco:ModemNumber'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                 'is_a': 'PhoneNumber',
                                 'name': 'ModemNumber',
                                 'title': 'ModemNumber'},
                 'OrganizationContact': {'class_uri': 'nco:OrganizationContact',
                                         'description': 'A Contact that denotes on '
                                                        'Organization.',
                                         'exact_mappings': ['legacy_nco:OrganizationContact'],
                                         'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                         'is_a': 'Contact',
                                         'name': 'OrganizationContact',
                                         'slots': ['logo'],
                                         'title': 'OrganizationContact'},
                 'PagerNumber': {'class_uri': 'nco:PagerNumber',
                                 'description': 'A pager phone number. Inspired by '
                                                'the (TYPE=pager) parameter of the '
                                                'TEL property as defined in RFC '
                                                '2426 sec  3.3.1.',
                                 'exact_mappings': ['legacy_nco:PagerNumber'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                 'is_a': 'MessagingNumber',
                                 'name': 'PagerNumber',
                                 'title': 'PagerNumber'},
                 'ParcelDeliveryAddress': {'class_uri': 'nco:ParcelDeliveryAddress',
                                           'description': 'Parcel Delivery '
                                                          'Addresse. Class '
                                                          'inspired by TYPE=parcel '
                                                          'parameter of the ADR '
                                                          'property defined in RFC '
                                                          '2426 sec. 3.2.1',
                                           'exact_mappings': ['legacy_nco:ParcelDeliveryAddress'],
                                           'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                           'is_a': 'PostalAddress',
                                           'name': 'ParcelDeliveryAddress',
                                           'title': 'ParcelDeliveryAddress'},
                 'PcsNumber': {'class_uri': 'nco:PcsNumber',
                               'description': 'Personal Communication Services '
                                              'Number. A class inspired by the '
                                              'TYPE=pcs parameter of the TEL '
                                              'property defined in RFC 2426 sec. '
                                              '3.3.1',
                               'exact_mappings': ['legacy_nco:PcsNumber'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nco',
                               'is_a': 'VoicePhoneNumber',
                               'name': 'PcsNumber',
                               'title': 'PcsNumber'},
                 'PersonContact': {'class_uri': 'nco:PersonContact',
                                   'description': 'A Contact that denotes a '
                                                  'Person. A person can have '
                                                  'multiple Affiliations.',
                                   'exact_mappings': ['legacy_nco:PersonContact'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                   'is_a': 'Contact',
                                   'name': 'PersonContact',
                                   'slots': ['gender',
                                             'hasAffiliation',
                                             'hobby',
                                             'nameAdditional',
                                             'nameFamily',
                                             'nameGiven',
                                             'nameHonorificPrefix',
                                             'nameHonorificSuffix'],
                                   'title': 'PersonContact'},
                 'PhoneNumber': {'class_uri': 'nco:PhoneNumber',
                                 'description': 'A telephone number.',
                                 'exact_mappings': ['legacy_nco:PhoneNumber'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                 'is_a': 'ContactMedium',
                                 'name': 'PhoneNumber',
                                 'slots': ['phoneNumber'],
                                 'title': 'PhoneNumber'},
                 'PostalAddress': {'class_uri': 'nco:PostalAddress',
                                   'description': 'A postal address. A class '
                                                  'aggregating the various parts '
                                                  "of a value for the 'ADR' "
                                                  'property as defined in RFC 2426 '
                                                  'Sec. 3.2.1.',
                                   'exact_mappings': ['legacy_nco:PostalAddress'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                   'is_a': 'ContactMedium',
                                   'name': 'PostalAddress',
                                   'slots': ['addressLocation',
                                             'country',
                                             'extendedAddress',
                                             'locality',
                                             'pobox',
                                             'postalcode',
                                             'region',
                                             'streetAddress'],
                                   'title': 'PostalAddress'},
                 'Role': {'class_uri': 'nco:Role',
                          'description': 'A role played by a contact. Contacts '
                                         'that denote people, can have many roles '
                                         '(e.g. see the hasAffiliation property '
                                         'and Affiliation class). Contacts that '
                                         'denote Organizations or other Agents '
                                         'usually have one role.  Each role can '
                                         'introduce additional contact media.',
                          'exact_mappings': ['legacy_nco:Role'],
                          'from_schema': 'https://w3id.org/semanticdesktop/nco',
                          'is_a': 'Resource',
                          'name': 'Role',
                          'slots': ['blogUrl',
                                    'end',
                                    'foafUrl',
                                    'hasContactMedium',
                                    'hasEmailAddress',
                                    'hasIMAccount',
                                    'hasPhoneNumber',
                                    'hasPostalAddress',
                                    'start',
                                    'url',
                                    'websiteUrl'],
                          'title': 'Role'},
                 'VideoIMAccount': {'class_uri': 'nco:VideoIMAccount',
                                    'deprecated': 'The source marks this term as '
                                                  'deprecated.',
                                    'description': 'Deprecated in favour of '
                                                   'nco:imCapabilityVideo.',
                                    'exact_mappings': ['legacy_nco:VideoIMAccount'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                    'is_a': 'AudioIMAccount',
                                    'name': 'VideoIMAccount',
                                    'title': 'VideoIMAccount'},
                 'VideoTelephoneNumber': {'class_uri': 'nco:VideoTelephoneNumber',
                                          'description': 'A Video telephone '
                                                         'number. A class inspired '
                                                         'by the TYPE=video '
                                                         'parameter of the TEL '
                                                         'property defined in RFC '
                                                         '2426 sec. 3.3.1',
                                          'exact_mappings': ['legacy_nco:VideoTelephoneNumber'],
                                          'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                          'is_a': 'VoicePhoneNumber',
                                          'name': 'VideoTelephoneNumber',
                                          'title': 'VideoTelephoneNumber'},
                 'VoicePhoneNumber': {'class_uri': 'nco:VoicePhoneNumber',
                                      'description': 'A telephone number with '
                                                     'voice communication '
                                                     'capabilities. Class inspired '
                                                     'by the TYPE=voice parameter '
                                                     'of the TEL property defined '
                                                     'in RFC 2426 sec. 3.3.1',
                                      'exact_mappings': ['legacy_nco:VoicePhoneNumber'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                      'is_a': 'PhoneNumber',
                                      'name': 'VoicePhoneNumber',
                                      'slots': ['voiceMail'],
                                      'title': 'VoicePhoneNumber'}},
     'default_prefix': 'nco',
     'default_range': 'string',
     'description': 'The NCO vocabulary, adapted from its upstream source.',
     'enums': {'GenderEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                               'value': 'https://w3id.org/semanticdesktop/nco#Gender'}},
                              'description': 'Individuals of the class Gender.',
                              'from_schema': 'https://w3id.org/semanticdesktop/nco',
                              'name': 'GenderEnum',
                              'permissible_values': {'female': {'description': 'A '
                                                                               'Female',
                                                                'exact_mappings': ['legacy_nco:female'],
                                                                'meaning': 'nco:female',
                                                                'text': 'female',
                                                                'title': 'female'},
                                                     'male': {'description': 'A '
                                                                             'Male',
                                                              'exact_mappings': ['legacy_nco:male'],
                                                              'meaning': 'nco:male',
                                                              'text': 'male',
                                                              'title': 'male'}}},
               'IMCapabilityEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                     'value': 'https://w3id.org/semanticdesktop/nco#IMCapability'}},
                                    'description': 'Individuals of the class '
                                                   'IMCapability.',
                                    'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                    'name': 'IMCapabilityEnum',
                                    'permissible_values': {'imCapabilityAudio': {'description': 'The '
                                                                                                'source '
                                                                                                'gives '
                                                                                                'no '
                                                                                                'description.',
                                                                                 'exact_mappings': ['legacy_nco:imCapabilityAudio'],
                                                                                 'meaning': 'nco:imCapabilityAudio',
                                                                                 'text': 'imCapabilityAudio'},
                                                           'imCapabilityText': {'description': 'The '
                                                                                               'source '
                                                                                               'gives '
                                                                                               'no '
                                                                                               'description.',
                                                                                'exact_mappings': ['legacy_nco:imCapabilityText'],
                                                                                'meaning': 'nco:imCapabilityText',
                                                                                'text': 'imCapabilityText'},
                                                           'imCapabilityVideo': {'description': 'The '
                                                                                                'source '
                                                                                                'gives '
                                                                                                'no '
                                                                                                'description.',
                                                                                 'exact_mappings': ['legacy_nco:imCapabilityVideo'],
                                                                                 'meaning': 'nco:imCapabilityVideo',
                                                                                 'text': 'imCapabilityVideo'}}},
               'IMStatusTypeEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                     'value': 'https://w3id.org/semanticdesktop/nco#IMStatusType'}},
                                    'description': 'Individuals of the class '
                                                   'IMStatusType.',
                                    'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                    'name': 'IMStatusTypeEnum',
                                    'permissible_values': {'IMStatusTypeAvailable': {'description': 'The '
                                                                                                    'source '
                                                                                                    'gives '
                                                                                                    'no '
                                                                                                    'description.',
                                                                                     'exact_mappings': ['legacy_nco:IMStatusTypeAvailable'],
                                                                                     'meaning': 'nco:IMStatusTypeAvailable',
                                                                                     'text': 'IMStatusTypeAvailable',
                                                                                     'title': 'available'},
                                                           'IMStatusTypeAway': {'description': 'The '
                                                                                               'source '
                                                                                               'gives '
                                                                                               'no '
                                                                                               'description.',
                                                                                'exact_mappings': ['legacy_nco:IMStatusTypeAway'],
                                                                                'meaning': 'nco:IMStatusTypeAway',
                                                                                'text': 'IMStatusTypeAway',
                                                                                'title': 'away'},
                                                           'IMStatusTypeBusy': {'description': 'The '
                                                                                               'source '
                                                                                               'gives '
                                                                                               'no '
                                                                                               'description.',
                                                                                'exact_mappings': ['legacy_nco:IMStatusTypeBusy'],
                                                                                'meaning': 'nco:IMStatusTypeBusy',
                                                                                'text': 'IMStatusTypeBusy',
                                                                                'title': 'busy'},
                                                           'IMStatusTypeExtendedAway': {'description': 'The '
                                                                                                       'source '
                                                                                                       'gives '
                                                                                                       'no '
                                                                                                       'description.',
                                                                                        'exact_mappings': ['legacy_nco:IMStatusTypeExtendedAway'],
                                                                                        'meaning': 'nco:IMStatusTypeExtendedAway',
                                                                                        'text': 'IMStatusTypeExtendedAway',
                                                                                        'title': 'extended '
                                                                                                 'away'},
                                                           'IMStatusTypeHidden': {'description': 'The '
                                                                                                 'source '
                                                                                                 'gives '
                                                                                                 'no '
                                                                                                 'description.',
                                                                                  'exact_mappings': ['legacy_nco:IMStatusTypeHidden'],
                                                                                  'meaning': 'nco:IMStatusTypeHidden',
                                                                                  'text': 'IMStatusTypeHidden',
                                                                                  'title': 'hidden'},
                                                           'IMStatusTypeOffline': {'description': 'The '
                                                                                                  'source '
                                                                                                  'gives '
                                                                                                  'no '
                                                                                                  'description.',
                                                                                   'exact_mappings': ['legacy_nco:IMStatusTypeOffline'],
                                                                                   'meaning': 'nco:IMStatusTypeOffline',
                                                                                   'text': 'IMStatusTypeOffline',
                                                                                   'title': 'offline'},
                                                           'IMStatusTypeUnknown': {'description': 'The '
                                                                                                  'source '
                                                                                                  'gives '
                                                                                                  'no '
                                                                                                  'description.',
                                                                                   'exact_mappings': ['legacy_nco:IMStatusTypeUnknown'],
                                                                                   'meaning': 'nco:IMStatusTypeUnknown',
                                                                                   'text': 'IMStatusTypeUnknown',
                                                                                   'title': 'unknown'}}}},
     'id': 'https://w3id.org/semanticdesktop/nco',
     'imports': ['linkml:types', 'base'],
     'license': 'BSD-style terms of the upstream LICENSE (upstream offers '
                'BSD-style or CC BY-SA 3.0): https://semanticdesktop.link/licence/',
     'metamodel_version': '1.12.0',
     'name': 'nco',
     'prefixes': {'legacy_nco': {'prefix_prefix': 'legacy_nco',
                                 'prefix_reference': 'http://www.semanticdesktop.org/ontologies/2007/03/22/nco#'},
                  'linkml': {'prefix_prefix': 'linkml',
                             'prefix_reference': 'https://w3id.org/linkml/'},
                  'nco': {'prefix_prefix': 'nco',
                          'prefix_reference': 'https://w3id.org/semanticdesktop/nco#'}},
     'see_also': ['https://oscaf.sourceforge.net/nco.html',
                  'https://semanticdesktop.link/original/oscaf/nco.html'],
     'slots': {'addressLocation': {'annotations': {'range_term': {'tag': 'range_term',
                                                                  'value': 'http://www.w3.org/2003/01/geo/wgs84_pos#Point'},
                                                   'source_property_type': {'tag': 'source_property_type',
                                                                            'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
                                   'description': 'The geographical location of a '
                                                  'postal address.',
                                   'domain': 'PostalAddress',
                                   'domain_of': ['PostalAddress'],
                                   'exact_mappings': ['legacy_nco:addressLocation'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                   'multivalued': False,
                                   'name': 'addressLocation',
                                   'range': 'Resource',
                                   'required': False,
                                   'slot_uri': 'nco:addressLocation',
                                   'title': 'addressLocation'},
               'belongsToGroup': {'description': 'Links a Contact with a '
                                                 'ContactGroup it belongs to.',
                                  'domain': 'Contact',
                                  'domain_of': ['Contact'],
                                  'exact_mappings': ['legacy_nco:belongsToGroup'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                  'multivalued': True,
                                  'name': 'belongsToGroup',
                                  'range': 'ContactGroup',
                                  'required': False,
                                  'slot_uri': 'nco:belongsToGroup',
                                  'title': 'belongsToGroup'},
               'birthDate': {'broad_mappings': ['http://purl.org/dc/elements/1.1/date'],
                             'description': 'Birth date of the object represented '
                                            'by this Contact. An equivalent of the '
                                            "'BDAY' property as defined in RFC "
                                            '2426 Sec. 3.1.5.',
                             'domain': 'Contact',
                             'domain_of': ['Contact'],
                             'exact_mappings': ['legacy_nco:birthDate'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nco',
                             'multivalued': False,
                             'name': 'birthDate',
                             'range': 'date',
                             'required': False,
                             'slot_uri': 'nco:birthDate',
                             'title': 'birthDate'},
               'blogUrl': {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                                    'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
                           'description': 'A Blog url.',
                           'domain': 'Role',
                           'domain_of': ['Role'],
                           'exact_mappings': ['legacy_nco:blogUrl'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nco',
                           'is_a': 'url',
                           'multivalued': True,
                           'name': 'blogUrl',
                           'range': 'Resource',
                           'required': False,
                           'slot_uri': 'nco:blogUrl',
                           'title': 'blogUrl'},
               'contactGroupName': {'broad_mappings': ['http://purl.org/dc/elements/1.1/title'],
                                    'description': 'The name of the contact group. '
                                                   'This property was NOT '
                                                   'defined \n'
                                                   '    in the VCARD standard. See '
                                                   'documentation of the '
                                                   "'ContactGroup' class for \n"
                                                   '    details',
                                    'domain': 'ContactGroup',
                                    'domain_of': ['ContactGroup'],
                                    'exact_mappings': ['legacy_nco:contactGroupName'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                    'multivalued': False,
                                    'name': 'contactGroupName',
                                    'range': 'string',
                                    'required': False,
                                    'slot_uri': 'nco:contactGroupName',
                                    'title': 'contactGroupName'},
               'contactMediumComment': {'deprecated': 'The source marks this term '
                                                      'as deprecated.',
                                        'description': 'A comment about the '
                                                       'contact medium. '
                                                       '(Deprecated in favor of '
                                                       'nie:comment or '
                                                       'nao:description - based on '
                                                       'the context)',
                                        'domain': 'ContactMedium',
                                        'domain_of': ['ContactMedium'],
                                        'exact_mappings': ['legacy_nco:contactMediumComment'],
                                        'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                        'multivalued': True,
                                        'name': 'contactMediumComment',
                                        'range': 'string',
                                        'required': False,
                                        'slot_uri': 'nco:contactMediumComment',
                                        'title': 'contactMediumComment'},
               'contactUID': {'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#identifier'],
                              'description': 'A value that represents a globally '
                                             'unique  identifier corresponding to '
                                             'the individual or resource '
                                             'associated with the Contact. An '
                                             "equivalent of the 'UID' property "
                                             'defined in RFC 2426 Sec. 3.6.7',
                              'domain': 'Contact',
                              'domain_of': ['Contact'],
                              'exact_mappings': ['legacy_nco:contactUID'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nco',
                              'multivalued': False,
                              'name': 'contactUID',
                              'range': 'string',
                              'required': False,
                              'slot_uri': 'nco:contactUID',
                              'title': 'contactUID'},
               'containsContact': {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                                            'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
                                   'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#hasPart'],
                                   'description': 'A property used to group '
                                                  'contacts into contact groups. '
                                                  'This \n'
                                                  '    property was NOT defined in '
                                                  'the VCARD standard. See '
                                                  'documentation for the \n'
                                                  "    'ContactList' class for "
                                                  'details',
                                   'domain': 'ContactList',
                                   'domain_of': ['ContactList'],
                                   'exact_mappings': ['legacy_nco:containsContact'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                   'multivalued': True,
                                   'name': 'containsContact',
                                   'range': 'ContactListDataObject',
                                   'required': False,
                                   'slot_uri': 'nco:containsContact',
                                   'title': 'containsContact'},
               'contributor': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                               'value': 'http://www.semanticdesktop.org/ontologies/2007/01/19/nie#InformationElement'},
                                               'source_property_type': {'tag': 'source_property_type',
                                                                        'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
                               'broad_mappings': ['http://purl.org/dc/elements/1.1/contributor',
                                                  'http://www.semanticdesktop.org/ontologies/2007/08/15/nao#contributor'],
                               'description': 'An entity responsible for making '
                                              'contributions to the content of the '
                                              'InformationElement.',
                               'exact_mappings': ['legacy_nco:contributor'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nco',
                               'multivalued': True,
                               'name': 'contributor',
                               'range': 'Contact',
                               'required': False,
                               'slot_uri': 'nco:contributor',
                               'title': 'contributor'},
               'country': {'description': 'A part of an address specyfing the '
                                          'country. Inspired by the seventh part '
                                          "of the value of the 'ADR' property as "
                                          'defined in RFC 2426, sec. 3.2.1',
                           'domain': 'PostalAddress',
                           'domain_of': ['PostalAddress'],
                           'exact_mappings': ['legacy_nco:country'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nco',
                           'multivalued': False,
                           'name': 'country',
                           'range': 'string',
                           'required': False,
                           'slot_uri': 'nco:country',
                           'title': 'country'},
               'creator': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                           'value': 'http://www.semanticdesktop.org/ontologies/2007/01/19/nie#InformationElement'},
                                           'source_property_type': {'tag': 'source_property_type',
                                                                    'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
                           'broad_mappings': ['http://purl.org/dc/elements/1.1/creator',
                                              'http://www.semanticdesktop.org/ontologies/2007/08/15/nao#creator'],
                           'description': 'Creator of an information element, an '
                                          'entity primarily responsible for the '
                                          'creation of the content of the data '
                                          'object.',
                           'exact_mappings': ['legacy_nco:creator'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nco',
                           'is_a': 'contributor',
                           'multivalued': True,
                           'name': 'creator',
                           'range': 'Contact',
                           'required': False,
                           'slot_uri': 'nco:creator',
                           'title': 'creator'},
               'department': {'description': 'Department. The organizational unit '
                                             'within the organization.',
                              'domain': 'Affiliation',
                              'domain_of': ['Affiliation'],
                              'exact_mappings': ['legacy_nco:department'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nco',
                              'multivalued': True,
                              'name': 'department',
                              'range': 'string',
                              'required': False,
                              'slot_uri': 'nco:department',
                              'title': 'department'},
               'emailAddress': {'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/08/15/nao#identifier'],
                                'description': 'The source gives no description.',
                                'domain': 'EmailAddress',
                                'domain_of': ['EmailAddress'],
                                'exact_mappings': ['legacy_nco:emailAddress'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                'multivalued': False,
                                'name': 'emailAddress',
                                'range': 'string',
                                'required': False,
                                'slot_uri': 'nco:emailAddress',
                                'title': 'emailAddress'},
               'end': {'description': 'End datetime for the role, such as: the '
                                      'datetime of leaving a project or '
                                      'organization, datetime of ending '
                                      'employment, datetime of divorce. If absent '
                                      'or set to a date in the future, the role is '
                                      'currently active.',
                       'domain': 'Role',
                       'domain_of': ['Role'],
                       'exact_mappings': ['legacy_nco:end'],
                       'from_schema': 'https://w3id.org/semanticdesktop/nco',
                       'multivalued': False,
                       'name': 'end',
                       'range': 'datetime',
                       'required': False,
                       'slot_uri': 'nco:end',
                       'title': 'end'},
               'extendedAddress': {'description': 'An extended part of an address. '
                                                  'This field might be used to '
                                                  'express parts of an address '
                                                  "that aren't include in the name "
                                                  "of the Contact but also aren't "
                                                  'part of the actual location. '
                                                  'Usually the streed address and '
                                                  'following fields are enough for '
                                                  'a postal letter to arrive. '
                                                  'Examples may include '
                                                  "('University of California "
                                                  "Campus building 45', 'Sears "
                                                  "Tower 34th floor' etc.) "
                                                  'Inspired by the second part of '
                                                  "the value of the 'ADR' property "
                                                  'as defined in RFC 2426, sec. '
                                                  '3.2.1',
                                   'domain': 'PostalAddress',
                                   'domain_of': ['PostalAddress'],
                                   'exact_mappings': ['legacy_nco:extendedAddress'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                   'multivalued': False,
                                   'name': 'extendedAddress',
                                   'range': 'string',
                                   'required': False,
                                   'slot_uri': 'nco:extendedAddress',
                                   'title': 'extendedAddress'},
               'foafUrl': {'description': 'The URL of the FOAF file.',
                           'domain': 'Role',
                           'domain_of': ['Role'],
                           'exact_mappings': ['legacy_nco:foafUrl'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nco',
                           'is_a': 'url',
                           'multivalued': True,
                           'name': 'foafUrl',
                           'range': 'Resource',
                           'required': False,
                           'slot_uri': 'nco:foafUrl',
                           'title': 'foafUrl'},
               'fullname': {'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#title'],
                            'description': 'To specify the formatted text '
                                           'corresponding to the name of the '
                                           'object the Contact represents. An '
                                           'equivalent of the FN property as '
                                           'defined in RFC 2426 Sec. 3.1.1.',
                            'domain': 'Contact',
                            'domain_of': ['Contact'],
                            'exact_mappings': ['legacy_nco:fullname'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nco',
                            'multivalued': False,
                            'name': 'fullname',
                            'range': 'string',
                            'required': False,
                            'slot_uri': 'nco:fullname',
                            'title': 'fullname'},
               'gender': {'description': 'Gender of the given contact.',
                          'domain': 'PersonContact',
                          'domain_of': ['PersonContact'],
                          'exact_mappings': ['legacy_nco:gender'],
                          'from_schema': 'https://w3id.org/semanticdesktop/nco',
                          'multivalued': False,
                          'name': 'gender',
                          'range': 'Gender',
                          'required': False,
                          'slot_uri': 'nco:gender',
                          'title': 'gender'},
               'hasAffiliation': {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                                           'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
                                  'description': 'Links a PersonContact with an '
                                                 'Affiliation.',
                                  'domain': 'PersonContact',
                                  'domain_of': ['PersonContact'],
                                  'exact_mappings': ['legacy_nco:hasAffiliation'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                  'multivalued': True,
                                  'name': 'hasAffiliation',
                                  'range': 'Affiliation',
                                  'required': False,
                                  'slot_uri': 'nco:hasAffiliation',
                                  'title': 'hasAffiliation'},
               'hasContactMedium': {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                                             'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
                                    'description': 'A superProperty for all '
                                                   'properties linking a Contact '
                                                   'to an instance of a contact '
                                                   'medium.',
                                    'domain': 'Role',
                                    'domain_of': ['Role'],
                                    'exact_mappings': ['legacy_nco:hasContactMedium'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                    'multivalued': True,
                                    'name': 'hasContactMedium',
                                    'range': 'ContactMedium',
                                    'required': False,
                                    'slot_uri': 'nco:hasContactMedium',
                                    'title': 'hasContactMedium'},
               'hasEmailAddress': {'description': 'An address for electronic mail '
                                                  'communication with the object '
                                                  'specified by this contact. An '
                                                  "equivalent of the 'EMAIL' "
                                                  'property as defined in RFC 2426 '
                                                  'Sec. 3.3.1.',
                                   'domain': 'Role',
                                   'domain_of': ['Role'],
                                   'exact_mappings': ['legacy_nco:hasEmailAddress'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                   'is_a': 'hasContactMedium',
                                   'multivalued': True,
                                   'name': 'hasEmailAddress',
                                   'range': 'EmailAddress',
                                   'required': False,
                                   'slot_uri': 'nco:hasEmailAddress',
                                   'title': 'hasEmailAddress'},
               'hasIMAccount': {'description': 'Indicates that an Instant '
                                               'Messaging account owned by an '
                                               'entity represented by this '
                                               'contact.',
                                'domain': 'Role',
                                'domain_of': ['Role'],
                                'exact_mappings': ['legacy_nco:hasIMAccount'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                'is_a': 'hasContactMedium',
                                'multivalued': True,
                                'name': 'hasIMAccount',
                                'range': 'IMAccount',
                                'required': False,
                                'slot_uri': 'nco:hasIMAccount',
                                'title': 'hasIMAccount'},
               'hasIMCapability': {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                                            'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
                                   'description': 'Indicates that an IMAccount has '
                                                  'a certain capability.',
                                   'domain': 'IMAccount',
                                   'domain_of': ['IMAccount'],
                                   'exact_mappings': ['legacy_nco:hasIMCapability'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                   'multivalued': True,
                                   'name': 'hasIMCapability',
                                   'range': 'IMCapability',
                                   'required': False,
                                   'slot_uri': 'nco:hasIMCapability',
                                   'title': 'hasIMCapability'},
               'hasLocation': {'annotations': {'range_term': {'tag': 'range_term',
                                                              'value': 'http://www.w3.org/2003/01/geo/wgs84_pos#Point'}},
                               'description': 'Geographical location of the '
                                              "contact. Inspired by the 'GEO' "
                                              'property specified in RFC 2426 Sec. '
                                              '3.4.2',
                               'domain': 'Contact',
                               'domain_of': ['Contact'],
                               'exact_mappings': ['legacy_nco:hasLocation'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nco',
                               'multivalued': False,
                               'name': 'hasLocation',
                               'range': 'Resource',
                               'required': False,
                               'slot_uri': 'nco:hasLocation',
                               'title': 'hasLocation'},
               'hasPhoneNumber': {'description': 'A number for telephony '
                                                 'communication with the object '
                                                 'represented by this Contact. An '
                                                 "equivalent of the 'TEL' property "
                                                 'defined in RFC 2426 Sec. 3.3.1',
                                  'domain': 'Role',
                                  'domain_of': ['Role'],
                                  'exact_mappings': ['legacy_nco:hasPhoneNumber'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                  'is_a': 'hasContactMedium',
                                  'multivalued': True,
                                  'name': 'hasPhoneNumber',
                                  'range': 'PhoneNumber',
                                  'required': False,
                                  'slot_uri': 'nco:hasPhoneNumber',
                                  'title': 'hasPhoneNumber'},
               'hasPostalAddress': {'description': 'The default Address for a '
                                                   'Contact. An equivalent of the '
                                                   "'ADR' property as defined in "
                                                   'RFC 2426 Sec. 3.2.1.',
                                    'domain': 'Role',
                                    'domain_of': ['Role'],
                                    'exact_mappings': ['legacy_nco:hasPostalAddress'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                    'is_a': 'hasContactMedium',
                                    'multivalued': True,
                                    'name': 'hasPostalAddress',
                                    'range': 'PostalAddress',
                                    'required': False,
                                    'slot_uri': 'nco:hasPostalAddress',
                                    'title': 'hasPostalAddress'},
               'hobby': {'description': 'A hobby associated with a PersonContact. '
                                        'This property can be used to express '
                                        'hobbies and interests.',
                         'domain': 'PersonContact',
                         'domain_of': ['PersonContact'],
                         'exact_mappings': ['legacy_nco:hobby'],
                         'from_schema': 'https://w3id.org/semanticdesktop/nco',
                         'multivalued': True,
                         'name': 'hobby',
                         'range': 'string',
                         'required': False,
                         'slot_uri': 'nco:hobby',
                         'title': 'hobby'},
               'imAccountType': {'description': 'Type of the IM account. This may '
                                                'be the name of the service that '
                                                'provides the IM functionality. '
                                                'Examples might include Jabber, '
                                                'ICQ, MSN etc',
                                 'domain': 'IMAccount',
                                 'domain_of': ['IMAccount'],
                                 'exact_mappings': ['legacy_nco:imAccountType'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                 'multivalued': False,
                                 'name': 'imAccountType',
                                 'range': 'string',
                                 'required': False,
                                 'slot_uri': 'nco:imAccountType',
                                 'title': 'imAccountType'},
               'imID': {'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/08/15/nao#identifier'],
                        'description': 'Identifier of the IM account. Examples of '
                                       'such identifier might include ICQ UINs, '
                                       'Jabber IDs, Skype names etc.',
                        'domain': 'IMAccount',
                        'domain_of': ['IMAccount'],
                        'exact_mappings': ['legacy_nco:imID'],
                        'from_schema': 'https://w3id.org/semanticdesktop/nco',
                        'multivalued': True,
                        'name': 'imID',
                        'range': 'string',
                        'required': False,
                        'slot_uri': 'nco:imID',
                        'title': 'imID'},
               'imNickname': {'description': 'A nickname attached to a particular '
                                             'IM Account.',
                              'domain': 'IMAccount',
                              'domain_of': ['IMAccount'],
                              'exact_mappings': ['legacy_nco:imNickname'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nco',
                              'multivalued': True,
                              'name': 'imNickname',
                              'range': 'string',
                              'required': False,
                              'slot_uri': 'nco:imNickname',
                              'title': 'imNickname'},
               'imStatus': {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                                     'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#NonDefiningProperty'}},
                            'description': 'Current status of the given IM '
                                           'account. When this property is set, '
                                           'the nco:imStatusType should also '
                                           'always be set. Applications should '
                                           'attempt to parse this property to '
                                           'determine the presence, only falling '
                                           'back to the nco:imStatusType property '
                                           "in the case that this property's value "
                                           'is unrecognised. Values for this '
                                           "property may include 'available', "
                                           "'offline', 'busy' etc. The exact "
                                           'choice of them is unspecified, '
                                           'although it is recommended to follow '
                                           'the guidance of the Telepathy project '
                                           'when choosing a string identifier '
                                           'http://telepathy.freedesktop.org/spec/Connection_Interface_Simple_Presence.html#description',
                            'domain': 'IMAccount',
                            'domain_of': ['IMAccount'],
                            'exact_mappings': ['legacy_nco:imStatus'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nco',
                            'multivalued': False,
                            'name': 'imStatus',
                            'range': 'string',
                            'required': False,
                            'slot_uri': 'nco:imStatus',
                            'title': 'imStatus'},
               'imStatusMessage': {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                                            'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#NonDefiningProperty'}},
                                   'description': 'A feature common in most IM '
                                                  'systems. A message left by the '
                                                  'user for all his/her contacts '
                                                  'to see.',
                                   'domain': 'IMAccount',
                                   'domain_of': ['IMAccount'],
                                   'exact_mappings': ['legacy_nco:imStatusMessage'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                   'multivalued': False,
                                   'name': 'imStatusMessage',
                                   'range': 'string',
                                   'required': False,
                                   'slot_uri': 'nco:imStatusMessage',
                                   'title': 'imStatusMessage'},
               'imStatusType': {'description': 'Current status type of the given '
                                               'IM account. When this property is '
                                               'set, the nco:imStatus property '
                                               'should also always be set. '
                                               'Applications should attempt to '
                                               'parse the nco:imStatus property to '
                                               'determine the presence, only '
                                               'falling back to this property in '
                                               'the case that the nco:imStatus '
                                               "property's value is unrecognised.",
                                'domain': 'IMAccount',
                                'domain_of': ['IMAccount'],
                                'exact_mappings': ['legacy_nco:imStatusType'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                'multivalued': False,
                                'name': 'imStatusType',
                                'range': 'IMStatusType',
                                'required': False,
                                'slot_uri': 'nco:imStatusType',
                                'title': 'instant messaging status type'},
               'isAccessedBy': {'description': 'Indicates the local IMAccount by '
                                               'which this IMAccount is accessed. '
                                               'This does not imply membership of '
                                               'a contact list.',
                                'domain': 'IMAccount',
                                'domain_of': ['IMAccount'],
                                'exact_mappings': ['legacy_nco:isAccessedBy'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                'multivalued': True,
                                'name': 'isAccessedBy',
                                'range': 'IMAccount',
                                'required': False,
                                'slot_uri': 'nco:isAccessedBy',
                                'title': 'isKnownBy'},
               'isBlocked': {'description': 'Indicates that this IMAccount has '
                                            'been blocked.',
                             'domain': 'IMAccount',
                             'domain_of': ['IMAccount'],
                             'exact_mappings': ['legacy_nco:isBlocked'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nco',
                             'multivalued': False,
                             'name': 'isBlocked',
                             'range': 'boolean',
                             'required': False,
                             'slot_uri': 'nco:isBlocked',
                             'title': 'isBlocked'},
               'key': {'annotations': {'range_term': {'tag': 'range_term',
                                                      'value': 'http://www.semanticdesktop.org/ontologies/2007/01/19/nie#DataObject'}},
                       'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#hasPart'],
                       'description': 'An encryption key attached to a contact. '
                                      'Inspired by the KEY property defined in RFC '
                                      '2426 sec. 3.7.2',
                       'domain': 'Contact',
                       'domain_of': ['Contact'],
                       'exact_mappings': ['legacy_nco:key'],
                       'from_schema': 'https://w3id.org/semanticdesktop/nco',
                       'multivalued': True,
                       'name': 'key',
                       'range': 'Resource',
                       'required': False,
                       'slot_uri': 'nco:key',
                       'title': 'key'},
               'locality': {'description': 'Locality or City. Inspired by the '
                                           "fourth part of the value of the 'ADR' "
                                           'property as defined in RFC 2426, sec. '
                                           '3.2.1',
                            'domain': 'PostalAddress',
                            'domain_of': ['PostalAddress'],
                            'exact_mappings': ['legacy_nco:locality'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nco',
                            'multivalued': False,
                            'name': 'locality',
                            'range': 'string',
                            'required': False,
                            'slot_uri': 'nco:locality',
                            'title': 'locality'},
               'logo': {'annotations': {'range_term': {'tag': 'range_term',
                                                       'value': 'http://www.semanticdesktop.org/ontologies/2007/01/19/nie#DataObject'}},
                        'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#hasPart'],
                        'description': 'Logo of a company. Inspired by the LOGO '
                                       'property defined in RFC 2426 sec. 3.5.3',
                        'domain': 'OrganizationContact',
                        'domain_of': ['OrganizationContact'],
                        'exact_mappings': ['legacy_nco:logo'],
                        'from_schema': 'https://w3id.org/semanticdesktop/nco',
                        'multivalued': True,
                        'name': 'logo',
                        'range': 'Resource',
                        'required': False,
                        'slot_uri': 'nco:logo',
                        'title': 'logo'},
               'nameAdditional': {'description': 'Additional given name of an '
                                                 'object represented by this '
                                                 'contact. See documentation for '
                                                 "'nameFamily' property for "
                                                 'details.',
                                  'domain': 'PersonContact',
                                  'domain_of': ['PersonContact'],
                                  'exact_mappings': ['legacy_nco:nameAdditional'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                  'multivalued': True,
                                  'name': 'nameAdditional',
                                  'range': 'string',
                                  'required': False,
                                  'slot_uri': 'nco:nameAdditional',
                                  'title': 'nameAdditional'},
               'nameFamily': {'description': 'The family name of an Object '
                                             'represented by this Contact. These '
                                             'applies to people that have more '
                                             "than one given name. The 'first' one "
                                             "is considered 'the' given name (see "
                                             'nameGiven) property. All additional '
                                             "ones are considered 'additional' "
                                             'names. The name inherited from '
                                             "parents is the 'family name'. e.g. "
                                             'For Dr. John Phil Paul Stevenson Jr. '
                                             'M.D. A.C.P. we have contact with: '
                                             "honorificPrefix: 'Dr.', nameGiven: "
                                             "'John', nameAdditional: 'Phil', "
                                             "nameAdditional: 'Paul', nameFamily: "
                                             "'Stevenson', honorificSuffix: 'Jr.', "
                                             "honorificSuffix: 'M.D.', "
                                             "honorificSuffix: 'A.C.P.'. These "
                                             'properties form an equivalent of the '
                                             "compound 'N' property as defined in "
                                             'RFC 2426 Sec. 3.1.2',
                              'domain': 'PersonContact',
                              'domain_of': ['PersonContact'],
                              'exact_mappings': ['legacy_nco:nameFamily'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nco',
                              'multivalued': False,
                              'name': 'nameFamily',
                              'range': 'string',
                              'required': False,
                              'slot_uri': 'nco:nameFamily',
                              'title': 'nameFamily'},
               'nameGiven': {'description': 'The given name for the object '
                                            'represented by this Contact. See '
                                            "documentation for 'nameFamily' "
                                            'property for details.',
                             'domain': 'PersonContact',
                             'domain_of': ['PersonContact'],
                             'exact_mappings': ['legacy_nco:nameGiven'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nco',
                             'multivalued': False,
                             'name': 'nameGiven',
                             'range': 'string',
                             'required': False,
                             'slot_uri': 'nco:nameGiven',
                             'title': 'nameGiven'},
               'nameHonorificPrefix': {'description': 'A prefix for the name of '
                                                      'the object represented by '
                                                      'this Contact. See '
                                                      'documentation for the '
                                                      "'nameFamily' property for "
                                                      'details.',
                                       'domain': 'PersonContact',
                                       'domain_of': ['PersonContact'],
                                       'exact_mappings': ['legacy_nco:nameHonorificPrefix'],
                                       'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                       'multivalued': True,
                                       'name': 'nameHonorificPrefix',
                                       'range': 'string',
                                       'required': False,
                                       'slot_uri': 'nco:nameHonorificPrefix',
                                       'title': 'nameHonorificPrefix'},
               'nameHonorificSuffix': {'description': 'A suffix for the name of '
                                                      'the Object represented by '
                                                      'the given object. See '
                                                      'documentation for the '
                                                      "'nameFamily' for details.",
                                       'domain': 'PersonContact',
                                       'domain_of': ['PersonContact'],
                                       'exact_mappings': ['legacy_nco:nameHonorificSuffix'],
                                       'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                       'multivalued': True,
                                       'name': 'nameHonorificSuffix',
                                       'range': 'string',
                                       'required': False,
                                       'slot_uri': 'nco:nameHonorificSuffix',
                                       'title': 'nameHonorificSuffix'},
               'nickname': {'description': 'A nickname of the Object represented '
                                           'by this Contact. This is an equivalent '
                                           "of the 'NICKNAME' property as defined "
                                           'in RFC 2426 Sec. 3.1.3.',
                            'domain': 'Contact',
                            'domain_of': ['Contact'],
                            'exact_mappings': ['legacy_nco:nickname'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nco',
                            'multivalued': True,
                            'name': 'nickname',
                            'range': 'string',
                            'required': False,
                            'slot_uri': 'nco:nickname',
                            'title': 'nickname'},
               'note': {'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#description'],
                        'description': 'A note about the object represented by '
                                       "this Contact. An equivalent for the 'NOTE' "
                                       'property defined in RFC 2426 Sec. 3.6.2',
                        'domain': 'Contact',
                        'domain_of': ['Contact'],
                        'exact_mappings': ['legacy_nco:note'],
                        'from_schema': 'https://w3id.org/semanticdesktop/nco',
                        'multivalued': True,
                        'name': 'note',
                        'range': 'string',
                        'required': False,
                        'slot_uri': 'nco:note',
                        'title': 'note'},
               'org': {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                                'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
                       'description': 'Name of an organization or a unit within an '
                                      'organization the object represented by a '
                                      'Contact is associated with. An equivalent '
                                      "of the 'ORG' property defined in RFC 2426 "
                                      'Sec. 3.5.5',
                       'domain': 'Affiliation',
                       'domain_of': ['Affiliation'],
                       'exact_mappings': ['legacy_nco:org'],
                       'from_schema': 'https://w3id.org/semanticdesktop/nco',
                       'multivalued': False,
                       'name': 'org',
                       'range': 'OrganizationContact',
                       'required': False,
                       'slot_uri': 'nco:org',
                       'title': 'org'},
               'phoneNumber': {'description': 'The source gives no description.',
                               'domain': 'PhoneNumber',
                               'domain_of': ['PhoneNumber'],
                               'exact_mappings': ['legacy_nco:phoneNumber'],
                               'from_schema': 'https://w3id.org/semanticdesktop/nco',
                               'multivalued': False,
                               'name': 'phoneNumber',
                               'range': 'string',
                               'required': False,
                               'slot_uri': 'nco:phoneNumber',
                               'title': 'phoneNumber'},
               'photo': {'annotations': {'range_term': {'tag': 'range_term',
                                                        'value': 'http://www.semanticdesktop.org/ontologies/2007/01/19/nie#DataObject'}},
                         'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#hasPart'],
                         'description': 'Photograph attached to a Contact. The '
                                        'DataObject referred to by this property '
                                        'is usually interpreted as an nfo:Image. '
                                        'Inspired by the PHOTO property defined in '
                                        'RFC 2426 sec. 3.1.4',
                         'domain': 'Contact',
                         'domain_of': ['Contact'],
                         'exact_mappings': ['legacy_nco:photo'],
                         'from_schema': 'https://w3id.org/semanticdesktop/nco',
                         'multivalued': True,
                         'name': 'photo',
                         'range': 'Resource',
                         'required': False,
                         'slot_uri': 'nco:photo',
                         'title': 'photo'},
               'pobox': {'description': 'Post office box. This is the first part '
                                        "of the value of the 'ADR' property as "
                                        'defined in RFC 2426, sec. 3.2.1',
                         'domain': 'PostalAddress',
                         'domain_of': ['PostalAddress'],
                         'exact_mappings': ['legacy_nco:pobox'],
                         'from_schema': 'https://w3id.org/semanticdesktop/nco',
                         'multivalued': False,
                         'name': 'pobox',
                         'range': 'string',
                         'required': False,
                         'slot_uri': 'nco:pobox',
                         'title': 'pobox'},
               'postalcode': {'description': 'Postal Code. Inspired by the sixth '
                                             "part of the value of the 'ADR' "
                                             'property as defined in RFC 2426, '
                                             'sec. 3.2.1',
                              'domain': 'PostalAddress',
                              'domain_of': ['PostalAddress'],
                              'exact_mappings': ['legacy_nco:postalcode'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nco',
                              'multivalued': False,
                              'name': 'postalcode',
                              'range': 'string',
                              'required': False,
                              'slot_uri': 'nco:postalcode',
                              'title': 'postalcode'},
               'publisher': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                             'value': 'http://www.semanticdesktop.org/ontologies/2007/01/19/nie#InformationElement'},
                                             'source_property_type': {'tag': 'source_property_type',
                                                                      'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
                             'broad_mappings': ['http://purl.org/dc/elements/1.1/publisher'],
                             'description': 'An entity responsible for making the '
                                            'InformationElement available.',
                             'exact_mappings': ['legacy_nco:publisher'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nco',
                             'multivalued': True,
                             'name': 'publisher',
                             'range': 'Contact',
                             'required': False,
                             'slot_uri': 'nco:publisher',
                             'title': 'publisher'},
               'publishesPresenceTo': {'description': 'Indicates that this '
                                                      'IMAccount publishes its '
                                                      'presence information to the '
                                                      'other IMAccount.',
                                       'domain': 'IMAccount',
                                       'domain_of': ['IMAccount'],
                                       'exact_mappings': ['legacy_nco:publishesPresenceTo'],
                                       'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                       'multivalued': True,
                                       'name': 'publishesPresenceTo',
                                       'range': 'IMAccount',
                                       'required': False,
                                       'slot_uri': 'nco:publishesPresenceTo',
                                       'title': 'publishesPresenceTo'},
               'region': {'description': 'Region. Inspired by the fifth part of '
                                         "the value of the 'ADR' property as "
                                         'defined in RFC 2426, sec. 3.2.1',
                          'domain': 'PostalAddress',
                          'domain_of': ['PostalAddress'],
                          'exact_mappings': ['legacy_nco:region'],
                          'from_schema': 'https://w3id.org/semanticdesktop/nco',
                          'multivalued': False,
                          'name': 'region',
                          'range': 'string',
                          'required': False,
                          'slot_uri': 'nco:region',
                          'title': 'region'},
               'representative': {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                                           'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
                                  'description': 'An object that represent an '
                                                 'object represented by this '
                                                 'Contact. Usually this property '
                                                 'is used to link a Contact to an '
                                                 'organization, to a contact to '
                                                 'the representative of this '
                                                 'organization the user directly '
                                                 'interacts with. An equivalent '
                                                 "for the 'AGENT' property defined "
                                                 'in RFC 2426 Sec. 3.5.4',
                                  'domain': 'Contact',
                                  'domain_of': ['Contact'],
                                  'exact_mappings': ['legacy_nco:representative'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                  'multivalued': True,
                                  'name': 'representative',
                                  'range': 'Contact',
                                  'required': False,
                                  'slot_uri': 'nco:representative',
                                  'title': 'representative'},
               'requestedPresenceSubscriptionTo': {'description': 'Indicates that '
                                                                  'this IMAccount '
                                                                  'has requested a '
                                                                  'subscription to '
                                                                  'the presence '
                                                                  'information of '
                                                                  'the other '
                                                                  'IMAccount.',
                                                   'domain': 'IMAccount',
                                                   'domain_of': ['IMAccount'],
                                                   'exact_mappings': ['legacy_nco:requestedPresenceSubscriptionTo'],
                                                   'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                                   'multivalued': True,
                                                   'name': 'requestedPresenceSubscriptionTo',
                                                   'range': 'IMAccount',
                                                   'required': False,
                                                   'slot_uri': 'nco:requestedPresenceSubscriptionTo',
                                                   'title': 'requestedPresenceSubscriptionTo'},
               'role': {'description': 'Role an object represented by this contact '
                                       'represents in the organization. This might '
                                       "include 'Programmer', 'Manager', 'Sales "
                                       "Representative'. Be careful to avoid "
                                       'confusion with the title property. An '
                                       "equivalent of the 'ROLE' property as "
                                       'defined in RFC 2426. Sec. 3.5.2. Note the '
                                       'difference between nco:Role class and '
                                       'nco:role property.',
                        'domain': 'Affiliation',
                        'domain_of': ['Affiliation'],
                        'exact_mappings': ['legacy_nco:role'],
                        'from_schema': 'https://w3id.org/semanticdesktop/nco',
                        'multivalued': True,
                        'name': 'role',
                        'range': 'string',
                        'required': False,
                        'slot_uri': 'nco:role',
                        'title': 'role'},
               'sound': {'annotations': {'range_term': {'tag': 'range_term',
                                                        'value': 'http://www.semanticdesktop.org/ontologies/2007/01/19/nie#DataObject'}},
                         'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#hasPart'],
                         'description': 'Sound clip attached to a Contact. The '
                                        'DataObject referred to by this property '
                                        'is usually interpreted as an nfo:Audio. '
                                        'Inspired by the SOUND property defined in '
                                        'RFC 2425 sec. 3.6.6.',
                         'domain': 'Contact',
                         'domain_of': ['Contact'],
                         'exact_mappings': ['legacy_nco:sound'],
                         'from_schema': 'https://w3id.org/semanticdesktop/nco',
                         'multivalued': True,
                         'name': 'sound',
                         'range': 'Resource',
                         'required': False,
                         'slot_uri': 'nco:sound',
                         'title': 'sound'},
               'start': {'description': 'Start datetime for the role, such as: the '
                                        'datetime of joining a project or '
                                        'organization, datetime of starting '
                                        'employment, datetime of marriage',
                         'domain': 'Role',
                         'domain_of': ['Role'],
                         'exact_mappings': ['legacy_nco:start'],
                         'from_schema': 'https://w3id.org/semanticdesktop/nco',
                         'multivalued': False,
                         'name': 'start',
                         'range': 'datetime',
                         'required': False,
                         'slot_uri': 'nco:start',
                         'title': 'start'},
               'streetAddress': {'description': 'The streed address. Inspired by '
                                                'the third part of the value of '
                                                "the 'ADR' property as defined in "
                                                'RFC 2426, sec. 3.2.1',
                                 'domain': 'PostalAddress',
                                 'domain_of': ['PostalAddress'],
                                 'exact_mappings': ['legacy_nco:streetAddress'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/nco',
                                 'multivalued': False,
                                 'name': 'streetAddress',
                                 'range': 'string',
                                 'required': False,
                                 'slot_uri': 'nco:streetAddress',
                                 'title': 'streetAddress'},
               'title': {'description': 'The official title  the object '
                                        'represented by this contact in an '
                                        "organization. E.g. 'CEO', 'Director, "
                                        "Research and Development', 'Junior "
                                        "Software Developer/Analyst' etc. An "
                                        "equivalent of the 'TITLE' property "
                                        'defined in RFC 2426 Sec. 3.5.1',
                         'domain': 'Affiliation',
                         'domain_of': ['Affiliation'],
                         'exact_mappings': ['legacy_nco:title'],
                         'from_schema': 'https://w3id.org/semanticdesktop/nco',
                         'multivalued': False,
                         'name': 'title',
                         'range': 'string',
                         'required': False,
                         'slot_uri': 'nco:title',
                         'title': 'title'},
               'url': {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                                'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
                       'description': 'A uniform resource locator associated with '
                                      'the given role of a Contact. Inspired by '
                                      "the 'URL' property defined in RFC 2426 Sec. "
                                      '3.6.8.',
                       'domain': 'Role',
                       'domain_of': ['Role'],
                       'exact_mappings': ['legacy_nco:url'],
                       'from_schema': 'https://w3id.org/semanticdesktop/nco',
                       'multivalued': True,
                       'name': 'url',
                       'range': 'Resource',
                       'required': False,
                       'slot_uri': 'nco:url',
                       'title': 'url'},
               'voiceMail': {'description': 'Indicates if the given number accepts '
                                            'voice mail. (e.g. there is an '
                                            'answering machine). Inspired by '
                                            'TYPE=msg parameter of the TEL '
                                            'property defined in RFC 2426 sec. '
                                            '3.3.1',
                             'domain': 'VoicePhoneNumber',
                             'domain_of': ['VoicePhoneNumber'],
                             'exact_mappings': ['legacy_nco:voiceMail'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nco',
                             'multivalued': False,
                             'name': 'voiceMail',
                             'range': 'boolean',
                             'required': False,
                             'slot_uri': 'nco:voiceMail',
                             'title': 'voiceMail'},
               'websiteUrl': {'description': 'A url of a website.',
                              'domain': 'Role',
                              'domain_of': ['Role'],
                              'exact_mappings': ['legacy_nco:websiteUrl'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nco',
                              'is_a': 'url',
                              'multivalued': True,
                              'name': 'websiteUrl',
                              'range': 'Resource',
                              'required': False,
                              'slot_uri': 'nco:websiteUrl',
                              'title': 'websiteUrl'}},
     'source': 'https://sources.debian.org/data/main/s/shared-desktop-ontologies/0.11.0-1/nco/nco.trig.in',
     'source_file': 'src/semanticdesktop/schema/nco.yaml',
     'title': 'NCO vocabulary',
     'version': '0.1.0'} )

class GenderEnum(str, Enum):
    """
    Individuals of the class Gender.
    """
    female = "female"
    """
    A Female
    """
    male = "male"
    """
    A Male
    """


class IMCapabilityEnum(str, Enum):
    """
    Individuals of the class IMCapability.
    """
    imCapabilityAudio = "imCapabilityAudio"
    """
    The source gives no description.
    """
    imCapabilityText = "imCapabilityText"
    """
    The source gives no description.
    """
    imCapabilityVideo = "imCapabilityVideo"
    """
    The source gives no description.
    """


class IMStatusTypeEnum(str, Enum):
    """
    Individuals of the class IMStatusType.
    """
    available = "IMStatusTypeAvailable"
    """
    The source gives no description.
    """
    away = "IMStatusTypeAway"
    """
    The source gives no description.
    """
    busy = "IMStatusTypeBusy"
    """
    The source gives no description.
    """
    extended_away = "IMStatusTypeExtendedAway"
    """
    The source gives no description.
    """
    hidden = "IMStatusTypeHidden"
    """
    The source gives no description.
    """
    offline = "IMStatusTypeOffline"
    """
    The source gives no description.
    """
    unknown = "IMStatusTypeUnknown"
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


class ContactGroup(Resource):
    """
    A group of Contacts. Could be used to express a group in an addressbook or on a contact list of an IM application. One contact can belong to many groups.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#InformationElement'],
         'class_uri': 'nco:ContactGroup',
         'description': 'A group of Contacts. Could be used to express a group in an '
                        'addressbook or on a contact list of an IM application. One '
                        'contact can belong to many groups.',
         'exact_mappings': ['legacy_nco:ContactGroup'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'Resource',
         'name': 'ContactGroup',
         'slots': ['contactGroupName'],
         'title': 'ContactGroup'})

    contactGroupName: Optional[str] = Field(default=None, title="contactGroupName", description="""The name of the contact group. This property was NOT defined 
    in the VCARD standard. See documentation of the 'ContactGroup' class for 
    details""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/title'],
         'description': 'The name of the contact group. This property was NOT '
                        'defined \n'
                        '    in the VCARD standard. See documentation of the '
                        "'ContactGroup' class for \n"
                        '    details',
         'domain': 'ContactGroup',
         'domain_of': ['ContactGroup'],
         'exact_mappings': ['legacy_nco:contactGroupName'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'contactGroupName',
         'owner': 'ContactGroup',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:contactGroupName',
         'title': 'contactGroupName'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'ContactGroup',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class ContactList(Resource):
    """
    A contact list, this class represents an addressbook or a contact list of an IM application. Contacts inside a contact list can belong to contact groups.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#InformationElement'],
         'class_uri': 'nco:ContactList',
         'description': 'A contact list, this class represents an addressbook or a '
                        'contact list of an IM application. Contacts inside a contact '
                        'list can belong to contact groups.',
         'exact_mappings': ['legacy_nco:ContactList'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'Resource',
         'name': 'ContactList',
         'slots': ['containsContact'],
         'title': 'ContactList'})

    containsContact: Optional[list[str]] = Field(default=None, title="containsContact", description="""A property used to group contacts into contact groups. This 
    property was NOT defined in the VCARD standard. See documentation for the 
    'ContactList' class for details""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#hasPart'],
         'description': 'A property used to group contacts into contact groups. This \n'
                        '    property was NOT defined in the VCARD standard. See '
                        'documentation for the \n'
                        "    'ContactList' class for details",
         'domain': 'ContactList',
         'domain_of': ['ContactList'],
         'exact_mappings': ['legacy_nco:containsContact'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'containsContact',
         'owner': 'ContactList',
         'range': 'ContactListDataObject',
         'required': False,
         'slot_uri': 'nco:containsContact',
         'title': 'containsContact'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'ContactList',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class ContactListDataObject(Resource):
    """
    An entity occuring on a contact list (usually interpreted as an nco:Contact)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#DataObject'],
         'class_uri': 'nco:ContactListDataObject',
         'description': 'An entity occuring on a contact list (usually interpreted as '
                        'an nco:Contact)',
         'exact_mappings': ['legacy_nco:ContactListDataObject'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'Resource',
         'name': 'ContactListDataObject',
         'title': 'ContactListDataObject'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'ContactListDataObject',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class ContactMedium(Resource):
    """
    A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter should be attached to nco:Affiliation or nco:OrganizationContact.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nco:ContactMedium',
         'description': 'A superclass for all contact media - ways to contact an '
                        'entity represented by a Contact instance. Some of the '
                        'subclasses of this class (the various kinds of telephone '
                        'numbers and postal addresses) have been inspired by the '
                        'values of the TYPE parameter of ADR and TEL properties '
                        'defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each '
                        'value is represented by an appropriate subclass with two '
                        'major exceptions TYPE=home and TYPE=work. They are to be '
                        'expressed by the roles these contact media are attached to '
                        'i.e. contact media with TYPE=home parameter are to be '
                        'attached to the default role (nco:Contact or '
                        'nco:PersonContact), whereas media with TYPE=work parameter '
                        'should be attached to nco:Affiliation or '
                        'nco:OrganizationContact.',
         'exact_mappings': ['legacy_nco:ContactMedium'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'Resource',
         'name': 'ContactMedium',
         'slots': ['contactMediumComment'],
         'title': 'ContactMedium'})

    contactMediumComment: Optional[list[str]] = Field(default=None, title="contactMediumComment", description="""A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context)""", json_schema_extra = { "linkml_meta": {'deprecated': 'The source marks this term as deprecated.',
         'description': 'A comment about the contact medium. (Deprecated in favor of '
                        'nie:comment or nao:description - based on the context)',
         'domain': 'ContactMedium',
         'domain_of': ['ContactMedium'],
         'exact_mappings': ['legacy_nco:contactMediumComment'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'contactMediumComment',
         'owner': 'ContactMedium',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:contactMediumComment',
         'title': 'contactMediumComment'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'ContactMedium',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class EmailAddress(ContactMedium):
    """
    An email address. The recommended best practice is to use mailto: uris for instances of this class.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nco:EmailAddress',
         'description': 'An email address. The recommended best practice is to use '
                        'mailto: uris for instances of this class.',
         'exact_mappings': ['legacy_nco:EmailAddress'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'ContactMedium',
         'name': 'EmailAddress',
         'slots': ['emailAddress'],
         'title': 'EmailAddress'})

    emailAddress: Optional[str] = Field(default=None, title="emailAddress", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/08/15/nao#identifier'],
         'description': 'The source gives no description.',
         'domain': 'EmailAddress',
         'domain_of': ['EmailAddress'],
         'exact_mappings': ['legacy_nco:emailAddress'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'emailAddress',
         'owner': 'EmailAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:emailAddress',
         'title': 'emailAddress'} })
    contactMediumComment: Optional[list[str]] = Field(default=None, title="contactMediumComment", description="""A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context)""", json_schema_extra = { "linkml_meta": {'deprecated': 'The source marks this term as deprecated.',
         'description': 'A comment about the contact medium. (Deprecated in favor of '
                        'nie:comment or nao:description - based on the context)',
         'domain': 'ContactMedium',
         'domain_of': ['ContactMedium'],
         'exact_mappings': ['legacy_nco:contactMediumComment'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'contactMediumComment',
         'owner': 'EmailAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:contactMediumComment',
         'title': 'contactMediumComment'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'EmailAddress',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Gender(Resource):
    """
    Gender. Instances of this class may include male and female.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nco:Gender',
         'description': 'Gender. Instances of this class may include male and female.',
         'exact_mappings': ['legacy_nco:Gender'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'Resource',
         'name': 'Gender',
         'title': 'Gender'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Gender',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class IMAccount(ContactMedium):
    """
    An account in an Instant Messaging system.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nco:IMAccount',
         'description': 'An account in an Instant Messaging system.',
         'exact_mappings': ['legacy_nco:IMAccount'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'ContactMedium',
         'name': 'IMAccount',
         'slots': ['hasIMCapability',
                   'imAccountType',
                   'imID',
                   'imNickname',
                   'imStatus',
                   'imStatusMessage',
                   'imStatusType',
                   'isAccessedBy',
                   'isBlocked',
                   'publishesPresenceTo',
                   'requestedPresenceSubscriptionTo'],
         'title': 'IMAccount'})

    hasIMCapability: Optional[list[str]] = Field(default=None, title="hasIMCapability", description="""Indicates that an IMAccount has a certain capability.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'description': 'Indicates that an IMAccount has a certain capability.',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:hasIMCapability'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'hasIMCapability',
         'owner': 'IMAccount',
         'range': 'IMCapability',
         'required': False,
         'slot_uri': 'nco:hasIMCapability',
         'title': 'hasIMCapability'} })
    imAccountType: Optional[str] = Field(default=None, title="imAccountType", description="""Type of the IM account. This may be the name of the service that provides the IM functionality. Examples might include Jabber, ICQ, MSN etc""", json_schema_extra = { "linkml_meta": {'description': 'Type of the IM account. This may be the name of the service '
                        'that provides the IM functionality. Examples might include '
                        'Jabber, ICQ, MSN etc',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:imAccountType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'imAccountType',
         'owner': 'IMAccount',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:imAccountType',
         'title': 'imAccountType'} })
    imID: Optional[list[str]] = Field(default=None, title="imID", description="""Identifier of the IM account. Examples of such identifier might include ICQ UINs, Jabber IDs, Skype names etc.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/08/15/nao#identifier'],
         'description': 'Identifier of the IM account. Examples of such identifier '
                        'might include ICQ UINs, Jabber IDs, Skype names etc.',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:imID'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'imID',
         'owner': 'IMAccount',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:imID',
         'title': 'imID'} })
    imNickname: Optional[list[str]] = Field(default=None, title="imNickname", description="""A nickname attached to a particular IM Account.""", json_schema_extra = { "linkml_meta": {'description': 'A nickname attached to a particular IM Account.',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:imNickname'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'imNickname',
         'owner': 'IMAccount',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:imNickname',
         'title': 'imNickname'} })
    imStatus: Optional[str] = Field(default=None, title="imStatus", description="""Current status of the given IM account. When this property is set, the nco:imStatusType should also always be set. Applications should attempt to parse this property to determine the presence, only falling back to the nco:imStatusType property in the case that this property's value is unrecognised. Values for this property may include 'available', 'offline', 'busy' etc. The exact choice of them is unspecified, although it is recommended to follow the guidance of the Telepathy project when choosing a string identifier http://telepathy.freedesktop.org/spec/Connection_Interface_Simple_Presence.html#description""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#NonDefiningProperty'}},
         'description': 'Current status of the given IM account. When this property is '
                        'set, the nco:imStatusType should also always be set. '
                        'Applications should attempt to parse this property to '
                        'determine the presence, only falling back to the '
                        "nco:imStatusType property in the case that this property's "
                        'value is unrecognised. Values for this property may include '
                        "'available', 'offline', 'busy' etc. The exact choice of them "
                        'is unspecified, although it is recommended to follow the '
                        'guidance of the Telepathy project when choosing a string '
                        'identifier '
                        'http://telepathy.freedesktop.org/spec/Connection_Interface_Simple_Presence.html#description',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:imStatus'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'imStatus',
         'owner': 'IMAccount',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:imStatus',
         'title': 'imStatus'} })
    imStatusMessage: Optional[str] = Field(default=None, title="imStatusMessage", description="""A feature common in most IM systems. A message left by the user for all his/her contacts to see.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#NonDefiningProperty'}},
         'description': 'A feature common in most IM systems. A message left by the '
                        'user for all his/her contacts to see.',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:imStatusMessage'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'imStatusMessage',
         'owner': 'IMAccount',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:imStatusMessage',
         'title': 'imStatusMessage'} })
    imStatusType: Optional[str] = Field(default=None, title="instant messaging status type", description="""Current status type of the given IM account. When this property is set, the nco:imStatus property should also always be set. Applications should attempt to parse the nco:imStatus property to determine the presence, only falling back to this property in the case that the nco:imStatus property's value is unrecognised.""", json_schema_extra = { "linkml_meta": {'description': 'Current status type of the given IM account. When this '
                        'property is set, the nco:imStatus property should also always '
                        'be set. Applications should attempt to parse the nco:imStatus '
                        'property to determine the presence, only falling back to this '
                        "property in the case that the nco:imStatus property's value "
                        'is unrecognised.',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:imStatusType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'imStatusType',
         'owner': 'IMAccount',
         'range': 'IMStatusType',
         'required': False,
         'slot_uri': 'nco:imStatusType',
         'title': 'instant messaging status type'} })
    isAccessedBy: Optional[list[str]] = Field(default=None, title="isKnownBy", description="""Indicates the local IMAccount by which this IMAccount is accessed. This does not imply membership of a contact list.""", json_schema_extra = { "linkml_meta": {'description': 'Indicates the local IMAccount by which this IMAccount is '
                        'accessed. This does not imply membership of a contact list.',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:isAccessedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'isAccessedBy',
         'owner': 'IMAccount',
         'range': 'IMAccount',
         'required': False,
         'slot_uri': 'nco:isAccessedBy',
         'title': 'isKnownBy'} })
    isBlocked: Optional[bool] = Field(default=None, title="isBlocked", description="""Indicates that this IMAccount has been blocked.""", json_schema_extra = { "linkml_meta": {'description': 'Indicates that this IMAccount has been blocked.',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:isBlocked'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'isBlocked',
         'owner': 'IMAccount',
         'range': 'boolean',
         'required': False,
         'slot_uri': 'nco:isBlocked',
         'title': 'isBlocked'} })
    publishesPresenceTo: Optional[list[str]] = Field(default=None, title="publishesPresenceTo", description="""Indicates that this IMAccount publishes its presence information to the other IMAccount.""", json_schema_extra = { "linkml_meta": {'description': 'Indicates that this IMAccount publishes its presence '
                        'information to the other IMAccount.',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:publishesPresenceTo'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'publishesPresenceTo',
         'owner': 'IMAccount',
         'range': 'IMAccount',
         'required': False,
         'slot_uri': 'nco:publishesPresenceTo',
         'title': 'publishesPresenceTo'} })
    requestedPresenceSubscriptionTo: Optional[list[str]] = Field(default=None, title="requestedPresenceSubscriptionTo", description="""Indicates that this IMAccount has requested a subscription to the presence information of the other IMAccount.""", json_schema_extra = { "linkml_meta": {'description': 'Indicates that this IMAccount has requested a subscription to '
                        'the presence information of the other IMAccount.',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:requestedPresenceSubscriptionTo'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'requestedPresenceSubscriptionTo',
         'owner': 'IMAccount',
         'range': 'IMAccount',
         'required': False,
         'slot_uri': 'nco:requestedPresenceSubscriptionTo',
         'title': 'requestedPresenceSubscriptionTo'} })
    contactMediumComment: Optional[list[str]] = Field(default=None, title="contactMediumComment", description="""A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context)""", json_schema_extra = { "linkml_meta": {'deprecated': 'The source marks this term as deprecated.',
         'description': 'A comment about the contact medium. (Deprecated in favor of '
                        'nie:comment or nao:description - based on the context)',
         'domain': 'ContactMedium',
         'domain_of': ['ContactMedium'],
         'exact_mappings': ['legacy_nco:contactMediumComment'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'contactMediumComment',
         'owner': 'IMAccount',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:contactMediumComment',
         'title': 'contactMediumComment'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'IMAccount',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class AudioIMAccount(IMAccount):
    """
    Deprecated in favour of nco:imCapabilityAudio.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nco:AudioIMAccount',
         'deprecated': 'The source marks this term as deprecated.',
         'description': 'Deprecated in favour of nco:imCapabilityAudio.',
         'exact_mappings': ['legacy_nco:AudioIMAccount'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'IMAccount',
         'name': 'AudioIMAccount',
         'title': 'AudioIMAccount'})

    hasIMCapability: Optional[list[str]] = Field(default=None, title="hasIMCapability", description="""Indicates that an IMAccount has a certain capability.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'description': 'Indicates that an IMAccount has a certain capability.',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:hasIMCapability'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'hasIMCapability',
         'owner': 'AudioIMAccount',
         'range': 'IMCapability',
         'required': False,
         'slot_uri': 'nco:hasIMCapability',
         'title': 'hasIMCapability'} })
    imAccountType: Optional[str] = Field(default=None, title="imAccountType", description="""Type of the IM account. This may be the name of the service that provides the IM functionality. Examples might include Jabber, ICQ, MSN etc""", json_schema_extra = { "linkml_meta": {'description': 'Type of the IM account. This may be the name of the service '
                        'that provides the IM functionality. Examples might include '
                        'Jabber, ICQ, MSN etc',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:imAccountType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'imAccountType',
         'owner': 'AudioIMAccount',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:imAccountType',
         'title': 'imAccountType'} })
    imID: Optional[list[str]] = Field(default=None, title="imID", description="""Identifier of the IM account. Examples of such identifier might include ICQ UINs, Jabber IDs, Skype names etc.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/08/15/nao#identifier'],
         'description': 'Identifier of the IM account. Examples of such identifier '
                        'might include ICQ UINs, Jabber IDs, Skype names etc.',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:imID'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'imID',
         'owner': 'AudioIMAccount',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:imID',
         'title': 'imID'} })
    imNickname: Optional[list[str]] = Field(default=None, title="imNickname", description="""A nickname attached to a particular IM Account.""", json_schema_extra = { "linkml_meta": {'description': 'A nickname attached to a particular IM Account.',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:imNickname'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'imNickname',
         'owner': 'AudioIMAccount',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:imNickname',
         'title': 'imNickname'} })
    imStatus: Optional[str] = Field(default=None, title="imStatus", description="""Current status of the given IM account. When this property is set, the nco:imStatusType should also always be set. Applications should attempt to parse this property to determine the presence, only falling back to the nco:imStatusType property in the case that this property's value is unrecognised. Values for this property may include 'available', 'offline', 'busy' etc. The exact choice of them is unspecified, although it is recommended to follow the guidance of the Telepathy project when choosing a string identifier http://telepathy.freedesktop.org/spec/Connection_Interface_Simple_Presence.html#description""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#NonDefiningProperty'}},
         'description': 'Current status of the given IM account. When this property is '
                        'set, the nco:imStatusType should also always be set. '
                        'Applications should attempt to parse this property to '
                        'determine the presence, only falling back to the '
                        "nco:imStatusType property in the case that this property's "
                        'value is unrecognised. Values for this property may include '
                        "'available', 'offline', 'busy' etc. The exact choice of them "
                        'is unspecified, although it is recommended to follow the '
                        'guidance of the Telepathy project when choosing a string '
                        'identifier '
                        'http://telepathy.freedesktop.org/spec/Connection_Interface_Simple_Presence.html#description',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:imStatus'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'imStatus',
         'owner': 'AudioIMAccount',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:imStatus',
         'title': 'imStatus'} })
    imStatusMessage: Optional[str] = Field(default=None, title="imStatusMessage", description="""A feature common in most IM systems. A message left by the user for all his/her contacts to see.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#NonDefiningProperty'}},
         'description': 'A feature common in most IM systems. A message left by the '
                        'user for all his/her contacts to see.',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:imStatusMessage'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'imStatusMessage',
         'owner': 'AudioIMAccount',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:imStatusMessage',
         'title': 'imStatusMessage'} })
    imStatusType: Optional[str] = Field(default=None, title="instant messaging status type", description="""Current status type of the given IM account. When this property is set, the nco:imStatus property should also always be set. Applications should attempt to parse the nco:imStatus property to determine the presence, only falling back to this property in the case that the nco:imStatus property's value is unrecognised.""", json_schema_extra = { "linkml_meta": {'description': 'Current status type of the given IM account. When this '
                        'property is set, the nco:imStatus property should also always '
                        'be set. Applications should attempt to parse the nco:imStatus '
                        'property to determine the presence, only falling back to this '
                        "property in the case that the nco:imStatus property's value "
                        'is unrecognised.',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:imStatusType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'imStatusType',
         'owner': 'AudioIMAccount',
         'range': 'IMStatusType',
         'required': False,
         'slot_uri': 'nco:imStatusType',
         'title': 'instant messaging status type'} })
    isAccessedBy: Optional[list[str]] = Field(default=None, title="isKnownBy", description="""Indicates the local IMAccount by which this IMAccount is accessed. This does not imply membership of a contact list.""", json_schema_extra = { "linkml_meta": {'description': 'Indicates the local IMAccount by which this IMAccount is '
                        'accessed. This does not imply membership of a contact list.',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:isAccessedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'isAccessedBy',
         'owner': 'AudioIMAccount',
         'range': 'IMAccount',
         'required': False,
         'slot_uri': 'nco:isAccessedBy',
         'title': 'isKnownBy'} })
    isBlocked: Optional[bool] = Field(default=None, title="isBlocked", description="""Indicates that this IMAccount has been blocked.""", json_schema_extra = { "linkml_meta": {'description': 'Indicates that this IMAccount has been blocked.',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:isBlocked'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'isBlocked',
         'owner': 'AudioIMAccount',
         'range': 'boolean',
         'required': False,
         'slot_uri': 'nco:isBlocked',
         'title': 'isBlocked'} })
    publishesPresenceTo: Optional[list[str]] = Field(default=None, title="publishesPresenceTo", description="""Indicates that this IMAccount publishes its presence information to the other IMAccount.""", json_schema_extra = { "linkml_meta": {'description': 'Indicates that this IMAccount publishes its presence '
                        'information to the other IMAccount.',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:publishesPresenceTo'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'publishesPresenceTo',
         'owner': 'AudioIMAccount',
         'range': 'IMAccount',
         'required': False,
         'slot_uri': 'nco:publishesPresenceTo',
         'title': 'publishesPresenceTo'} })
    requestedPresenceSubscriptionTo: Optional[list[str]] = Field(default=None, title="requestedPresenceSubscriptionTo", description="""Indicates that this IMAccount has requested a subscription to the presence information of the other IMAccount.""", json_schema_extra = { "linkml_meta": {'description': 'Indicates that this IMAccount has requested a subscription to '
                        'the presence information of the other IMAccount.',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:requestedPresenceSubscriptionTo'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'requestedPresenceSubscriptionTo',
         'owner': 'AudioIMAccount',
         'range': 'IMAccount',
         'required': False,
         'slot_uri': 'nco:requestedPresenceSubscriptionTo',
         'title': 'requestedPresenceSubscriptionTo'} })
    contactMediumComment: Optional[list[str]] = Field(default=None, title="contactMediumComment", description="""A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context)""", json_schema_extra = { "linkml_meta": {'deprecated': 'The source marks this term as deprecated.',
         'description': 'A comment about the contact medium. (Deprecated in favor of '
                        'nie:comment or nao:description - based on the context)',
         'domain': 'ContactMedium',
         'domain_of': ['ContactMedium'],
         'exact_mappings': ['legacy_nco:contactMediumComment'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'contactMediumComment',
         'owner': 'AudioIMAccount',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:contactMediumComment',
         'title': 'contactMediumComment'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'AudioIMAccount',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class IMCapability(Resource):
    """
    Capabilities of a cetain IMAccount.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nco:IMCapability',
         'description': 'Capabilities of a cetain IMAccount.',
         'exact_mappings': ['legacy_nco:IMCapability'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'Resource',
         'name': 'IMCapability',
         'title': 'imCapability'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'IMCapability',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class IMStatusType(Resource):
    """
    The status type of an IMAccount. Based on the Connection_Presence_Type enumeration of the Telepathy project: http://telepathy.freedesktop.org/spec/Connection_Interface_Simple_Presence.html#Enum:Connection_Presence_Type
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nco:IMStatusType',
         'description': 'The status type of an IMAccount. Based on the '
                        'Connection_Presence_Type enumeration of the Telepathy '
                        'project: '
                        'http://telepathy.freedesktop.org/spec/Connection_Interface_Simple_Presence.html#Enum:Connection_Presence_Type',
         'exact_mappings': ['legacy_nco:IMStatusType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'Resource',
         'name': 'IMStatusType',
         'title': 'instant messaging status type'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'IMStatusType',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class PhoneNumber(ContactMedium):
    """
    A telephone number.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nco:PhoneNumber',
         'description': 'A telephone number.',
         'exact_mappings': ['legacy_nco:PhoneNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'ContactMedium',
         'name': 'PhoneNumber',
         'slots': ['phoneNumber'],
         'title': 'PhoneNumber'})

    phoneNumber: Optional[str] = Field(default=None, title="phoneNumber", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'PhoneNumber',
         'domain_of': ['PhoneNumber'],
         'exact_mappings': ['legacy_nco:phoneNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'phoneNumber',
         'owner': 'PhoneNumber',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:phoneNumber',
         'title': 'phoneNumber'} })
    contactMediumComment: Optional[list[str]] = Field(default=None, title="contactMediumComment", description="""A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context)""", json_schema_extra = { "linkml_meta": {'deprecated': 'The source marks this term as deprecated.',
         'description': 'A comment about the contact medium. (Deprecated in favor of '
                        'nie:comment or nao:description - based on the context)',
         'domain': 'ContactMedium',
         'domain_of': ['ContactMedium'],
         'exact_mappings': ['legacy_nco:contactMediumComment'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'contactMediumComment',
         'owner': 'PhoneNumber',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:contactMediumComment',
         'title': 'contactMediumComment'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'PhoneNumber',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class FaxNumber(PhoneNumber):
    """
    A fax number. Inspired by the (TYPE=fax) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nco:FaxNumber',
         'description': 'A fax number. Inspired by the (TYPE=fax) parameter of the TEL '
                        'property as defined in RFC 2426 sec  3.3.1.',
         'exact_mappings': ['legacy_nco:FaxNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'PhoneNumber',
         'name': 'FaxNumber',
         'title': 'FaxNumber'})

    phoneNumber: Optional[str] = Field(default=None, title="phoneNumber", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'PhoneNumber',
         'domain_of': ['PhoneNumber'],
         'exact_mappings': ['legacy_nco:phoneNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'phoneNumber',
         'owner': 'FaxNumber',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:phoneNumber',
         'title': 'phoneNumber'} })
    contactMediumComment: Optional[list[str]] = Field(default=None, title="contactMediumComment", description="""A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context)""", json_schema_extra = { "linkml_meta": {'deprecated': 'The source marks this term as deprecated.',
         'description': 'A comment about the contact medium. (Deprecated in favor of '
                        'nie:comment or nao:description - based on the context)',
         'domain': 'ContactMedium',
         'domain_of': ['ContactMedium'],
         'exact_mappings': ['legacy_nco:contactMediumComment'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'contactMediumComment',
         'owner': 'FaxNumber',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:contactMediumComment',
         'title': 'contactMediumComment'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'FaxNumber',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class MessagingNumber(PhoneNumber):
    """
    A number that can accept textual messages.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nco:MessagingNumber',
         'description': 'A number that can accept textual messages.',
         'exact_mappings': ['legacy_nco:MessagingNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'PhoneNumber',
         'name': 'MessagingNumber',
         'title': 'MessagingNumber'})

    phoneNumber: Optional[str] = Field(default=None, title="phoneNumber", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'PhoneNumber',
         'domain_of': ['PhoneNumber'],
         'exact_mappings': ['legacy_nco:phoneNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'phoneNumber',
         'owner': 'MessagingNumber',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:phoneNumber',
         'title': 'phoneNumber'} })
    contactMediumComment: Optional[list[str]] = Field(default=None, title="contactMediumComment", description="""A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context)""", json_schema_extra = { "linkml_meta": {'deprecated': 'The source marks this term as deprecated.',
         'description': 'A comment about the contact medium. (Deprecated in favor of '
                        'nie:comment or nao:description - based on the context)',
         'domain': 'ContactMedium',
         'domain_of': ['ContactMedium'],
         'exact_mappings': ['legacy_nco:contactMediumComment'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'contactMediumComment',
         'owner': 'MessagingNumber',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:contactMediumComment',
         'title': 'contactMediumComment'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'MessagingNumber',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class ModemNumber(PhoneNumber):
    """
    A modem phone number. Inspired by the (TYPE=modem) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nco:ModemNumber',
         'description': 'A modem phone number. Inspired by the (TYPE=modem) parameter '
                        'of the TEL property as defined in RFC 2426 sec  3.3.1.',
         'exact_mappings': ['legacy_nco:ModemNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'PhoneNumber',
         'name': 'ModemNumber',
         'title': 'ModemNumber'})

    phoneNumber: Optional[str] = Field(default=None, title="phoneNumber", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'PhoneNumber',
         'domain_of': ['PhoneNumber'],
         'exact_mappings': ['legacy_nco:phoneNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'phoneNumber',
         'owner': 'ModemNumber',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:phoneNumber',
         'title': 'phoneNumber'} })
    contactMediumComment: Optional[list[str]] = Field(default=None, title="contactMediumComment", description="""A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context)""", json_schema_extra = { "linkml_meta": {'deprecated': 'The source marks this term as deprecated.',
         'description': 'A comment about the contact medium. (Deprecated in favor of '
                        'nie:comment or nao:description - based on the context)',
         'domain': 'ContactMedium',
         'domain_of': ['ContactMedium'],
         'exact_mappings': ['legacy_nco:contactMediumComment'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'contactMediumComment',
         'owner': 'ModemNumber',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:contactMediumComment',
         'title': 'contactMediumComment'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'ModemNumber',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class BbsNumber(ModemNumber):
    """
    A Bulletin Board System (BBS) phone number. Inspired by the (TYPE=bbsl) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nco:BbsNumber',
         'description': 'A Bulletin Board System (BBS) phone number. Inspired by the '
                        '(TYPE=bbsl) parameter of the TEL property as defined in RFC '
                        '2426 sec  3.3.1.',
         'exact_mappings': ['legacy_nco:BbsNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'ModemNumber',
         'name': 'BbsNumber',
         'title': 'BbsNumber'})

    phoneNumber: Optional[str] = Field(default=None, title="phoneNumber", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'PhoneNumber',
         'domain_of': ['PhoneNumber'],
         'exact_mappings': ['legacy_nco:phoneNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'phoneNumber',
         'owner': 'BbsNumber',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:phoneNumber',
         'title': 'phoneNumber'} })
    contactMediumComment: Optional[list[str]] = Field(default=None, title="contactMediumComment", description="""A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context)""", json_schema_extra = { "linkml_meta": {'deprecated': 'The source marks this term as deprecated.',
         'description': 'A comment about the contact medium. (Deprecated in favor of '
                        'nie:comment or nao:description - based on the context)',
         'domain': 'ContactMedium',
         'domain_of': ['ContactMedium'],
         'exact_mappings': ['legacy_nco:contactMediumComment'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'contactMediumComment',
         'owner': 'BbsNumber',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:contactMediumComment',
         'title': 'contactMediumComment'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'BbsNumber',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class PagerNumber(MessagingNumber):
    """
    A pager phone number. Inspired by the (TYPE=pager) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nco:PagerNumber',
         'description': 'A pager phone number. Inspired by the (TYPE=pager) parameter '
                        'of the TEL property as defined in RFC 2426 sec  3.3.1.',
         'exact_mappings': ['legacy_nco:PagerNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'MessagingNumber',
         'name': 'PagerNumber',
         'title': 'PagerNumber'})

    phoneNumber: Optional[str] = Field(default=None, title="phoneNumber", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'PhoneNumber',
         'domain_of': ['PhoneNumber'],
         'exact_mappings': ['legacy_nco:phoneNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'phoneNumber',
         'owner': 'PagerNumber',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:phoneNumber',
         'title': 'phoneNumber'} })
    contactMediumComment: Optional[list[str]] = Field(default=None, title="contactMediumComment", description="""A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context)""", json_schema_extra = { "linkml_meta": {'deprecated': 'The source marks this term as deprecated.',
         'description': 'A comment about the contact medium. (Deprecated in favor of '
                        'nie:comment or nao:description - based on the context)',
         'domain': 'ContactMedium',
         'domain_of': ['ContactMedium'],
         'exact_mappings': ['legacy_nco:contactMediumComment'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'contactMediumComment',
         'owner': 'PagerNumber',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:contactMediumComment',
         'title': 'contactMediumComment'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'PagerNumber',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class PostalAddress(ContactMedium):
    """
    A postal address. A class aggregating the various parts of a value for the 'ADR' property as defined in RFC 2426 Sec. 3.2.1.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nco:PostalAddress',
         'description': 'A postal address. A class aggregating the various parts of a '
                        "value for the 'ADR' property as defined in RFC 2426 Sec. "
                        '3.2.1.',
         'exact_mappings': ['legacy_nco:PostalAddress'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'ContactMedium',
         'name': 'PostalAddress',
         'slots': ['addressLocation',
                   'country',
                   'extendedAddress',
                   'locality',
                   'pobox',
                   'postalcode',
                   'region',
                   'streetAddress'],
         'title': 'PostalAddress'})

    addressLocation: Optional[str] = Field(default=None, title="addressLocation", description="""The geographical location of a postal address.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'http://www.w3.org/2003/01/geo/wgs84_pos#Point'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'description': 'The geographical location of a postal address.',
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:addressLocation'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'addressLocation',
         'owner': 'PostalAddress',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:addressLocation',
         'title': 'addressLocation'} })
    country: Optional[str] = Field(default=None, title="country", description="""A part of an address specyfing the country. Inspired by the seventh part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1""", json_schema_extra = { "linkml_meta": {'description': 'A part of an address specyfing the country. Inspired by the '
                        "seventh part of the value of the 'ADR' property as defined in "
                        'RFC 2426, sec. 3.2.1',
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:country'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'country',
         'owner': 'PostalAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:country',
         'title': 'country'} })
    extendedAddress: Optional[str] = Field(default=None, title="extendedAddress", description="""An extended part of an address. This field might be used to express parts of an address that aren't include in the name of the Contact but also aren't part of the actual location. Usually the streed address and following fields are enough for a postal letter to arrive. Examples may include ('University of California Campus building 45', 'Sears Tower 34th floor' etc.) Inspired by the second part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1""", json_schema_extra = { "linkml_meta": {'description': 'An extended part of an address. This field might be used to '
                        "express parts of an address that aren't include in the name "
                        "of the Contact but also aren't part of the actual location. "
                        'Usually the streed address and following fields are enough '
                        'for a postal letter to arrive. Examples may include '
                        "('University of California Campus building 45', 'Sears Tower "
                        "34th floor' etc.) Inspired by the second part of the value of "
                        "the 'ADR' property as defined in RFC 2426, sec. 3.2.1",
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:extendedAddress'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'extendedAddress',
         'owner': 'PostalAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:extendedAddress',
         'title': 'extendedAddress'} })
    locality: Optional[str] = Field(default=None, title="locality", description="""Locality or City. Inspired by the fourth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1""", json_schema_extra = { "linkml_meta": {'description': 'Locality or City. Inspired by the fourth part of the value of '
                        "the 'ADR' property as defined in RFC 2426, sec. 3.2.1",
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:locality'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'locality',
         'owner': 'PostalAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:locality',
         'title': 'locality'} })
    pobox: Optional[str] = Field(default=None, title="pobox", description="""Post office box. This is the first part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1""", json_schema_extra = { "linkml_meta": {'description': 'Post office box. This is the first part of the value of the '
                        "'ADR' property as defined in RFC 2426, sec. 3.2.1",
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:pobox'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'pobox',
         'owner': 'PostalAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:pobox',
         'title': 'pobox'} })
    postalcode: Optional[str] = Field(default=None, title="postalcode", description="""Postal Code. Inspired by the sixth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1""", json_schema_extra = { "linkml_meta": {'description': 'Postal Code. Inspired by the sixth part of the value of the '
                        "'ADR' property as defined in RFC 2426, sec. 3.2.1",
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:postalcode'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'postalcode',
         'owner': 'PostalAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:postalcode',
         'title': 'postalcode'} })
    region: Optional[str] = Field(default=None, title="region", description="""Region. Inspired by the fifth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1""", json_schema_extra = { "linkml_meta": {'description': "Region. Inspired by the fifth part of the value of the 'ADR' "
                        'property as defined in RFC 2426, sec. 3.2.1',
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:region'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'region',
         'owner': 'PostalAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:region',
         'title': 'region'} })
    streetAddress: Optional[str] = Field(default=None, title="streetAddress", description="""The streed address. Inspired by the third part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1""", json_schema_extra = { "linkml_meta": {'description': 'The streed address. Inspired by the third part of the value '
                        "of the 'ADR' property as defined in RFC 2426, sec. 3.2.1",
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:streetAddress'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'streetAddress',
         'owner': 'PostalAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:streetAddress',
         'title': 'streetAddress'} })
    contactMediumComment: Optional[list[str]] = Field(default=None, title="contactMediumComment", description="""A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context)""", json_schema_extra = { "linkml_meta": {'deprecated': 'The source marks this term as deprecated.',
         'description': 'A comment about the contact medium. (Deprecated in favor of '
                        'nie:comment or nao:description - based on the context)',
         'domain': 'ContactMedium',
         'domain_of': ['ContactMedium'],
         'exact_mappings': ['legacy_nco:contactMediumComment'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'contactMediumComment',
         'owner': 'PostalAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:contactMediumComment',
         'title': 'contactMediumComment'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'PostalAddress',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class DomesticDeliveryAddress(PostalAddress):
    """
    Domestic Delivery Addresse. Class inspired by TYPE=dom parameter of the ADR property defined in RFC 2426 sec. 3.2.1
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nco:DomesticDeliveryAddress',
         'description': 'Domestic Delivery Addresse. Class inspired by TYPE=dom '
                        'parameter of the ADR property defined in RFC 2426 sec. 3.2.1',
         'exact_mappings': ['legacy_nco:DomesticDeliveryAddress'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'PostalAddress',
         'name': 'DomesticDeliveryAddress',
         'title': 'DomesticDeliveryAddress'})

    addressLocation: Optional[str] = Field(default=None, title="addressLocation", description="""The geographical location of a postal address.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'http://www.w3.org/2003/01/geo/wgs84_pos#Point'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'description': 'The geographical location of a postal address.',
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:addressLocation'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'addressLocation',
         'owner': 'DomesticDeliveryAddress',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:addressLocation',
         'title': 'addressLocation'} })
    country: Optional[str] = Field(default=None, title="country", description="""A part of an address specyfing the country. Inspired by the seventh part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1""", json_schema_extra = { "linkml_meta": {'description': 'A part of an address specyfing the country. Inspired by the '
                        "seventh part of the value of the 'ADR' property as defined in "
                        'RFC 2426, sec. 3.2.1',
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:country'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'country',
         'owner': 'DomesticDeliveryAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:country',
         'title': 'country'} })
    extendedAddress: Optional[str] = Field(default=None, title="extendedAddress", description="""An extended part of an address. This field might be used to express parts of an address that aren't include in the name of the Contact but also aren't part of the actual location. Usually the streed address and following fields are enough for a postal letter to arrive. Examples may include ('University of California Campus building 45', 'Sears Tower 34th floor' etc.) Inspired by the second part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1""", json_schema_extra = { "linkml_meta": {'description': 'An extended part of an address. This field might be used to '
                        "express parts of an address that aren't include in the name "
                        "of the Contact but also aren't part of the actual location. "
                        'Usually the streed address and following fields are enough '
                        'for a postal letter to arrive. Examples may include '
                        "('University of California Campus building 45', 'Sears Tower "
                        "34th floor' etc.) Inspired by the second part of the value of "
                        "the 'ADR' property as defined in RFC 2426, sec. 3.2.1",
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:extendedAddress'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'extendedAddress',
         'owner': 'DomesticDeliveryAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:extendedAddress',
         'title': 'extendedAddress'} })
    locality: Optional[str] = Field(default=None, title="locality", description="""Locality or City. Inspired by the fourth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1""", json_schema_extra = { "linkml_meta": {'description': 'Locality or City. Inspired by the fourth part of the value of '
                        "the 'ADR' property as defined in RFC 2426, sec. 3.2.1",
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:locality'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'locality',
         'owner': 'DomesticDeliveryAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:locality',
         'title': 'locality'} })
    pobox: Optional[str] = Field(default=None, title="pobox", description="""Post office box. This is the first part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1""", json_schema_extra = { "linkml_meta": {'description': 'Post office box. This is the first part of the value of the '
                        "'ADR' property as defined in RFC 2426, sec. 3.2.1",
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:pobox'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'pobox',
         'owner': 'DomesticDeliveryAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:pobox',
         'title': 'pobox'} })
    postalcode: Optional[str] = Field(default=None, title="postalcode", description="""Postal Code. Inspired by the sixth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1""", json_schema_extra = { "linkml_meta": {'description': 'Postal Code. Inspired by the sixth part of the value of the '
                        "'ADR' property as defined in RFC 2426, sec. 3.2.1",
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:postalcode'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'postalcode',
         'owner': 'DomesticDeliveryAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:postalcode',
         'title': 'postalcode'} })
    region: Optional[str] = Field(default=None, title="region", description="""Region. Inspired by the fifth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1""", json_schema_extra = { "linkml_meta": {'description': "Region. Inspired by the fifth part of the value of the 'ADR' "
                        'property as defined in RFC 2426, sec. 3.2.1',
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:region'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'region',
         'owner': 'DomesticDeliveryAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:region',
         'title': 'region'} })
    streetAddress: Optional[str] = Field(default=None, title="streetAddress", description="""The streed address. Inspired by the third part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1""", json_schema_extra = { "linkml_meta": {'description': 'The streed address. Inspired by the third part of the value '
                        "of the 'ADR' property as defined in RFC 2426, sec. 3.2.1",
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:streetAddress'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'streetAddress',
         'owner': 'DomesticDeliveryAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:streetAddress',
         'title': 'streetAddress'} })
    contactMediumComment: Optional[list[str]] = Field(default=None, title="contactMediumComment", description="""A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context)""", json_schema_extra = { "linkml_meta": {'deprecated': 'The source marks this term as deprecated.',
         'description': 'A comment about the contact medium. (Deprecated in favor of '
                        'nie:comment or nao:description - based on the context)',
         'domain': 'ContactMedium',
         'domain_of': ['ContactMedium'],
         'exact_mappings': ['legacy_nco:contactMediumComment'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'contactMediumComment',
         'owner': 'DomesticDeliveryAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:contactMediumComment',
         'title': 'contactMediumComment'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'DomesticDeliveryAddress',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class InternationalDeliveryAddress(PostalAddress):
    """
    International Delivery Addresse. Class inspired by TYPE=intl parameter of the ADR property defined in RFC 2426 sec. 3.2.1
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nco:InternationalDeliveryAddress',
         'description': 'International Delivery Addresse. Class inspired by TYPE=intl '
                        'parameter of the ADR property defined in RFC 2426 sec. 3.2.1',
         'exact_mappings': ['legacy_nco:InternationalDeliveryAddress'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'PostalAddress',
         'name': 'InternationalDeliveryAddress',
         'title': 'InternationalDeliveryAddress'})

    addressLocation: Optional[str] = Field(default=None, title="addressLocation", description="""The geographical location of a postal address.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'http://www.w3.org/2003/01/geo/wgs84_pos#Point'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'description': 'The geographical location of a postal address.',
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:addressLocation'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'addressLocation',
         'owner': 'InternationalDeliveryAddress',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:addressLocation',
         'title': 'addressLocation'} })
    country: Optional[str] = Field(default=None, title="country", description="""A part of an address specyfing the country. Inspired by the seventh part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1""", json_schema_extra = { "linkml_meta": {'description': 'A part of an address specyfing the country. Inspired by the '
                        "seventh part of the value of the 'ADR' property as defined in "
                        'RFC 2426, sec. 3.2.1',
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:country'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'country',
         'owner': 'InternationalDeliveryAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:country',
         'title': 'country'} })
    extendedAddress: Optional[str] = Field(default=None, title="extendedAddress", description="""An extended part of an address. This field might be used to express parts of an address that aren't include in the name of the Contact but also aren't part of the actual location. Usually the streed address and following fields are enough for a postal letter to arrive. Examples may include ('University of California Campus building 45', 'Sears Tower 34th floor' etc.) Inspired by the second part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1""", json_schema_extra = { "linkml_meta": {'description': 'An extended part of an address. This field might be used to '
                        "express parts of an address that aren't include in the name "
                        "of the Contact but also aren't part of the actual location. "
                        'Usually the streed address and following fields are enough '
                        'for a postal letter to arrive. Examples may include '
                        "('University of California Campus building 45', 'Sears Tower "
                        "34th floor' etc.) Inspired by the second part of the value of "
                        "the 'ADR' property as defined in RFC 2426, sec. 3.2.1",
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:extendedAddress'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'extendedAddress',
         'owner': 'InternationalDeliveryAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:extendedAddress',
         'title': 'extendedAddress'} })
    locality: Optional[str] = Field(default=None, title="locality", description="""Locality or City. Inspired by the fourth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1""", json_schema_extra = { "linkml_meta": {'description': 'Locality or City. Inspired by the fourth part of the value of '
                        "the 'ADR' property as defined in RFC 2426, sec. 3.2.1",
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:locality'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'locality',
         'owner': 'InternationalDeliveryAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:locality',
         'title': 'locality'} })
    pobox: Optional[str] = Field(default=None, title="pobox", description="""Post office box. This is the first part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1""", json_schema_extra = { "linkml_meta": {'description': 'Post office box. This is the first part of the value of the '
                        "'ADR' property as defined in RFC 2426, sec. 3.2.1",
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:pobox'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'pobox',
         'owner': 'InternationalDeliveryAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:pobox',
         'title': 'pobox'} })
    postalcode: Optional[str] = Field(default=None, title="postalcode", description="""Postal Code. Inspired by the sixth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1""", json_schema_extra = { "linkml_meta": {'description': 'Postal Code. Inspired by the sixth part of the value of the '
                        "'ADR' property as defined in RFC 2426, sec. 3.2.1",
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:postalcode'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'postalcode',
         'owner': 'InternationalDeliveryAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:postalcode',
         'title': 'postalcode'} })
    region: Optional[str] = Field(default=None, title="region", description="""Region. Inspired by the fifth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1""", json_schema_extra = { "linkml_meta": {'description': "Region. Inspired by the fifth part of the value of the 'ADR' "
                        'property as defined in RFC 2426, sec. 3.2.1',
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:region'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'region',
         'owner': 'InternationalDeliveryAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:region',
         'title': 'region'} })
    streetAddress: Optional[str] = Field(default=None, title="streetAddress", description="""The streed address. Inspired by the third part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1""", json_schema_extra = { "linkml_meta": {'description': 'The streed address. Inspired by the third part of the value '
                        "of the 'ADR' property as defined in RFC 2426, sec. 3.2.1",
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:streetAddress'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'streetAddress',
         'owner': 'InternationalDeliveryAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:streetAddress',
         'title': 'streetAddress'} })
    contactMediumComment: Optional[list[str]] = Field(default=None, title="contactMediumComment", description="""A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context)""", json_schema_extra = { "linkml_meta": {'deprecated': 'The source marks this term as deprecated.',
         'description': 'A comment about the contact medium. (Deprecated in favor of '
                        'nie:comment or nao:description - based on the context)',
         'domain': 'ContactMedium',
         'domain_of': ['ContactMedium'],
         'exact_mappings': ['legacy_nco:contactMediumComment'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'contactMediumComment',
         'owner': 'InternationalDeliveryAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:contactMediumComment',
         'title': 'contactMediumComment'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'InternationalDeliveryAddress',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class ParcelDeliveryAddress(PostalAddress):
    """
    Parcel Delivery Addresse. Class inspired by TYPE=parcel parameter of the ADR property defined in RFC 2426 sec. 3.2.1
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nco:ParcelDeliveryAddress',
         'description': 'Parcel Delivery Addresse. Class inspired by TYPE=parcel '
                        'parameter of the ADR property defined in RFC 2426 sec. 3.2.1',
         'exact_mappings': ['legacy_nco:ParcelDeliveryAddress'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'PostalAddress',
         'name': 'ParcelDeliveryAddress',
         'title': 'ParcelDeliveryAddress'})

    addressLocation: Optional[str] = Field(default=None, title="addressLocation", description="""The geographical location of a postal address.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'http://www.w3.org/2003/01/geo/wgs84_pos#Point'},
                         'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'description': 'The geographical location of a postal address.',
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:addressLocation'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'addressLocation',
         'owner': 'ParcelDeliveryAddress',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:addressLocation',
         'title': 'addressLocation'} })
    country: Optional[str] = Field(default=None, title="country", description="""A part of an address specyfing the country. Inspired by the seventh part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1""", json_schema_extra = { "linkml_meta": {'description': 'A part of an address specyfing the country. Inspired by the '
                        "seventh part of the value of the 'ADR' property as defined in "
                        'RFC 2426, sec. 3.2.1',
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:country'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'country',
         'owner': 'ParcelDeliveryAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:country',
         'title': 'country'} })
    extendedAddress: Optional[str] = Field(default=None, title="extendedAddress", description="""An extended part of an address. This field might be used to express parts of an address that aren't include in the name of the Contact but also aren't part of the actual location. Usually the streed address and following fields are enough for a postal letter to arrive. Examples may include ('University of California Campus building 45', 'Sears Tower 34th floor' etc.) Inspired by the second part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1""", json_schema_extra = { "linkml_meta": {'description': 'An extended part of an address. This field might be used to '
                        "express parts of an address that aren't include in the name "
                        "of the Contact but also aren't part of the actual location. "
                        'Usually the streed address and following fields are enough '
                        'for a postal letter to arrive. Examples may include '
                        "('University of California Campus building 45', 'Sears Tower "
                        "34th floor' etc.) Inspired by the second part of the value of "
                        "the 'ADR' property as defined in RFC 2426, sec. 3.2.1",
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:extendedAddress'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'extendedAddress',
         'owner': 'ParcelDeliveryAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:extendedAddress',
         'title': 'extendedAddress'} })
    locality: Optional[str] = Field(default=None, title="locality", description="""Locality or City. Inspired by the fourth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1""", json_schema_extra = { "linkml_meta": {'description': 'Locality or City. Inspired by the fourth part of the value of '
                        "the 'ADR' property as defined in RFC 2426, sec. 3.2.1",
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:locality'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'locality',
         'owner': 'ParcelDeliveryAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:locality',
         'title': 'locality'} })
    pobox: Optional[str] = Field(default=None, title="pobox", description="""Post office box. This is the first part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1""", json_schema_extra = { "linkml_meta": {'description': 'Post office box. This is the first part of the value of the '
                        "'ADR' property as defined in RFC 2426, sec. 3.2.1",
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:pobox'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'pobox',
         'owner': 'ParcelDeliveryAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:pobox',
         'title': 'pobox'} })
    postalcode: Optional[str] = Field(default=None, title="postalcode", description="""Postal Code. Inspired by the sixth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1""", json_schema_extra = { "linkml_meta": {'description': 'Postal Code. Inspired by the sixth part of the value of the '
                        "'ADR' property as defined in RFC 2426, sec. 3.2.1",
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:postalcode'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'postalcode',
         'owner': 'ParcelDeliveryAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:postalcode',
         'title': 'postalcode'} })
    region: Optional[str] = Field(default=None, title="region", description="""Region. Inspired by the fifth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1""", json_schema_extra = { "linkml_meta": {'description': "Region. Inspired by the fifth part of the value of the 'ADR' "
                        'property as defined in RFC 2426, sec. 3.2.1',
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:region'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'region',
         'owner': 'ParcelDeliveryAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:region',
         'title': 'region'} })
    streetAddress: Optional[str] = Field(default=None, title="streetAddress", description="""The streed address. Inspired by the third part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1""", json_schema_extra = { "linkml_meta": {'description': 'The streed address. Inspired by the third part of the value '
                        "of the 'ADR' property as defined in RFC 2426, sec. 3.2.1",
         'domain': 'PostalAddress',
         'domain_of': ['PostalAddress'],
         'exact_mappings': ['legacy_nco:streetAddress'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'streetAddress',
         'owner': 'ParcelDeliveryAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:streetAddress',
         'title': 'streetAddress'} })
    contactMediumComment: Optional[list[str]] = Field(default=None, title="contactMediumComment", description="""A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context)""", json_schema_extra = { "linkml_meta": {'deprecated': 'The source marks this term as deprecated.',
         'description': 'A comment about the contact medium. (Deprecated in favor of '
                        'nie:comment or nao:description - based on the context)',
         'domain': 'ContactMedium',
         'domain_of': ['ContactMedium'],
         'exact_mappings': ['legacy_nco:contactMediumComment'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'contactMediumComment',
         'owner': 'ParcelDeliveryAddress',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:contactMediumComment',
         'title': 'contactMediumComment'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'ParcelDeliveryAddress',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Role(Resource):
    """
    A role played by a contact. Contacts that denote people, can have many roles (e.g. see the hasAffiliation property and Affiliation class). Contacts that denote Organizations or other Agents usually have one role.  Each role can introduce additional contact media.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nco:Role',
         'description': 'A role played by a contact. Contacts that denote people, can '
                        'have many roles (e.g. see the hasAffiliation property and '
                        'Affiliation class). Contacts that denote Organizations or '
                        'other Agents usually have one role.  Each role can introduce '
                        'additional contact media.',
         'exact_mappings': ['legacy_nco:Role'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'Resource',
         'name': 'Role',
         'slots': ['blogUrl',
                   'end',
                   'foafUrl',
                   'hasContactMedium',
                   'hasEmailAddress',
                   'hasIMAccount',
                   'hasPhoneNumber',
                   'hasPostalAddress',
                   'start',
                   'url',
                   'websiteUrl'],
         'title': 'Role'})

    blogUrl: Optional[list[str]] = Field(default=None, title="blogUrl", description="""A Blog url.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'description': 'A Blog url.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:blogUrl'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'url',
         'multivalued': True,
         'name': 'blogUrl',
         'owner': 'Role',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:blogUrl',
         'title': 'blogUrl'} })
    end: Optional[datetime ] = Field(default=None, title="end", description="""End datetime for the role, such as: the datetime of leaving a project or organization, datetime of ending employment, datetime of divorce. If absent or set to a date in the future, the role is currently active.""", json_schema_extra = { "linkml_meta": {'description': 'End datetime for the role, such as: the datetime of leaving a '
                        'project or organization, datetime of ending employment, '
                        'datetime of divorce. If absent or set to a date in the '
                        'future, the role is currently active.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:end'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'end',
         'owner': 'Role',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nco:end',
         'title': 'end'} })
    foafUrl: Optional[list[str]] = Field(default=None, title="foafUrl", description="""The URL of the FOAF file.""", json_schema_extra = { "linkml_meta": {'description': 'The URL of the FOAF file.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:foafUrl'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'url',
         'multivalued': True,
         'name': 'foafUrl',
         'owner': 'Role',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:foafUrl',
         'title': 'foafUrl'} })
    hasContactMedium: Optional[list[str]] = Field(default=None, title="hasContactMedium", description="""A superProperty for all properties linking a Contact to an instance of a contact medium.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'description': 'A superProperty for all properties linking a Contact to an '
                        'instance of a contact medium.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:hasContactMedium'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'hasContactMedium',
         'owner': 'Role',
         'range': 'ContactMedium',
         'required': False,
         'slot_uri': 'nco:hasContactMedium',
         'title': 'hasContactMedium'} })
    hasEmailAddress: Optional[list[str]] = Field(default=None, title="hasEmailAddress", description="""An address for electronic mail communication with the object specified by this contact. An equivalent of the 'EMAIL' property as defined in RFC 2426 Sec. 3.3.1.""", json_schema_extra = { "linkml_meta": {'description': 'An address for electronic mail communication with the object '
                        "specified by this contact. An equivalent of the 'EMAIL' "
                        'property as defined in RFC 2426 Sec. 3.3.1.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:hasEmailAddress'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'hasContactMedium',
         'multivalued': True,
         'name': 'hasEmailAddress',
         'owner': 'Role',
         'range': 'EmailAddress',
         'required': False,
         'slot_uri': 'nco:hasEmailAddress',
         'title': 'hasEmailAddress'} })
    hasIMAccount: Optional[list[str]] = Field(default=None, title="hasIMAccount", description="""Indicates that an Instant Messaging account owned by an entity represented by this contact.""", json_schema_extra = { "linkml_meta": {'description': 'Indicates that an Instant Messaging account owned by an '
                        'entity represented by this contact.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:hasIMAccount'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'hasContactMedium',
         'multivalued': True,
         'name': 'hasIMAccount',
         'owner': 'Role',
         'range': 'IMAccount',
         'required': False,
         'slot_uri': 'nco:hasIMAccount',
         'title': 'hasIMAccount'} })
    hasPhoneNumber: Optional[list[str]] = Field(default=None, title="hasPhoneNumber", description="""A number for telephony communication with the object represented by this Contact. An equivalent of the 'TEL' property defined in RFC 2426 Sec. 3.3.1""", json_schema_extra = { "linkml_meta": {'description': 'A number for telephony communication with the object '
                        "represented by this Contact. An equivalent of the 'TEL' "
                        'property defined in RFC 2426 Sec. 3.3.1',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:hasPhoneNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'hasContactMedium',
         'multivalued': True,
         'name': 'hasPhoneNumber',
         'owner': 'Role',
         'range': 'PhoneNumber',
         'required': False,
         'slot_uri': 'nco:hasPhoneNumber',
         'title': 'hasPhoneNumber'} })
    hasPostalAddress: Optional[list[str]] = Field(default=None, title="hasPostalAddress", description="""The default Address for a Contact. An equivalent of the 'ADR' property as defined in RFC 2426 Sec. 3.2.1.""", json_schema_extra = { "linkml_meta": {'description': "The default Address for a Contact. An equivalent of the 'ADR' "
                        'property as defined in RFC 2426 Sec. 3.2.1.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:hasPostalAddress'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'hasContactMedium',
         'multivalued': True,
         'name': 'hasPostalAddress',
         'owner': 'Role',
         'range': 'PostalAddress',
         'required': False,
         'slot_uri': 'nco:hasPostalAddress',
         'title': 'hasPostalAddress'} })
    start: Optional[datetime ] = Field(default=None, title="start", description="""Start datetime for the role, such as: the datetime of joining a project or organization, datetime of starting employment, datetime of marriage""", json_schema_extra = { "linkml_meta": {'description': 'Start datetime for the role, such as: the datetime of joining '
                        'a project or organization, datetime of starting employment, '
                        'datetime of marriage',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:start'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'start',
         'owner': 'Role',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nco:start',
         'title': 'start'} })
    url: Optional[list[str]] = Field(default=None, title="url", description="""A uniform resource locator associated with the given role of a Contact. Inspired by the 'URL' property defined in RFC 2426 Sec. 3.6.8.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'description': 'A uniform resource locator associated with the given role of '
                        "a Contact. Inspired by the 'URL' property defined in RFC 2426 "
                        'Sec. 3.6.8.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:url'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'url',
         'owner': 'Role',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:url',
         'title': 'url'} })
    websiteUrl: Optional[list[str]] = Field(default=None, title="websiteUrl", description="""A url of a website.""", json_schema_extra = { "linkml_meta": {'description': 'A url of a website.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:websiteUrl'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'url',
         'multivalued': True,
         'name': 'websiteUrl',
         'owner': 'Role',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:websiteUrl',
         'title': 'websiteUrl'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Role',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Affiliation(Role):
    """
    Aggregates three properties defined in RFC2426. Originally all three were attached directly to a person. One person could have only one title and one role within one organization. This class is intended to lift this limitation.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nco:Affiliation',
         'description': 'Aggregates three properties defined in RFC2426. Originally '
                        'all three were attached directly to a person. One person '
                        'could have only one title and one role within one '
                        'organization. This class is intended to lift this limitation.',
         'exact_mappings': ['legacy_nco:Affiliation'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'Role',
         'name': 'Affiliation',
         'slots': ['department', 'org', 'role', 'title'],
         'title': 'Affiliation'})

    department: Optional[list[str]] = Field(default=None, title="department", description="""Department. The organizational unit within the organization.""", json_schema_extra = { "linkml_meta": {'description': 'Department. The organizational unit within the organization.',
         'domain': 'Affiliation',
         'domain_of': ['Affiliation'],
         'exact_mappings': ['legacy_nco:department'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'department',
         'owner': 'Affiliation',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:department',
         'title': 'department'} })
    org: Optional[str] = Field(default=None, title="org", description="""Name of an organization or a unit within an organization the object represented by a Contact is associated with. An equivalent of the 'ORG' property defined in RFC 2426 Sec. 3.5.5""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'description': 'Name of an organization or a unit within an organization the '
                        'object represented by a Contact is associated with. An '
                        "equivalent of the 'ORG' property defined in RFC 2426 Sec. "
                        '3.5.5',
         'domain': 'Affiliation',
         'domain_of': ['Affiliation'],
         'exact_mappings': ['legacy_nco:org'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'org',
         'owner': 'Affiliation',
         'range': 'OrganizationContact',
         'required': False,
         'slot_uri': 'nco:org',
         'title': 'org'} })
    role: Optional[list[str]] = Field(default=None, title="role", description="""Role an object represented by this contact represents in the organization. This might include 'Programmer', 'Manager', 'Sales Representative'. Be careful to avoid confusion with the title property. An equivalent of the 'ROLE' property as defined in RFC 2426. Sec. 3.5.2. Note the difference between nco:Role class and nco:role property.""", json_schema_extra = { "linkml_meta": {'description': 'Role an object represented by this contact represents in the '
                        "organization. This might include 'Programmer', 'Manager', "
                        "'Sales Representative'. Be careful to avoid confusion with "
                        "the title property. An equivalent of the 'ROLE' property as "
                        'defined in RFC 2426. Sec. 3.5.2. Note the difference between '
                        'nco:Role class and nco:role property.',
         'domain': 'Affiliation',
         'domain_of': ['Affiliation'],
         'exact_mappings': ['legacy_nco:role'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'role',
         'owner': 'Affiliation',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:role',
         'title': 'role'} })
    title: Optional[str] = Field(default=None, title="title", description="""The official title  the object represented by this contact in an organization. E.g. 'CEO', 'Director, Research and Development', 'Junior Software Developer/Analyst' etc. An equivalent of the 'TITLE' property defined in RFC 2426 Sec. 3.5.1""", json_schema_extra = { "linkml_meta": {'description': 'The official title  the object represented by this contact in '
                        "an organization. E.g. 'CEO', 'Director, Research and "
                        "Development', 'Junior Software Developer/Analyst' etc. An "
                        "equivalent of the 'TITLE' property defined in RFC 2426 Sec. "
                        '3.5.1',
         'domain': 'Affiliation',
         'domain_of': ['Affiliation'],
         'exact_mappings': ['legacy_nco:title'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'title',
         'owner': 'Affiliation',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:title',
         'title': 'title'} })
    blogUrl: Optional[list[str]] = Field(default=None, title="blogUrl", description="""A Blog url.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'description': 'A Blog url.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:blogUrl'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'url',
         'multivalued': True,
         'name': 'blogUrl',
         'owner': 'Affiliation',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:blogUrl',
         'title': 'blogUrl'} })
    end: Optional[datetime ] = Field(default=None, title="end", description="""End datetime for the role, such as: the datetime of leaving a project or organization, datetime of ending employment, datetime of divorce. If absent or set to a date in the future, the role is currently active.""", json_schema_extra = { "linkml_meta": {'description': 'End datetime for the role, such as: the datetime of leaving a '
                        'project or organization, datetime of ending employment, '
                        'datetime of divorce. If absent or set to a date in the '
                        'future, the role is currently active.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:end'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'end',
         'owner': 'Affiliation',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nco:end',
         'title': 'end'} })
    foafUrl: Optional[list[str]] = Field(default=None, title="foafUrl", description="""The URL of the FOAF file.""", json_schema_extra = { "linkml_meta": {'description': 'The URL of the FOAF file.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:foafUrl'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'url',
         'multivalued': True,
         'name': 'foafUrl',
         'owner': 'Affiliation',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:foafUrl',
         'title': 'foafUrl'} })
    hasContactMedium: Optional[list[str]] = Field(default=None, title="hasContactMedium", description="""A superProperty for all properties linking a Contact to an instance of a contact medium.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'description': 'A superProperty for all properties linking a Contact to an '
                        'instance of a contact medium.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:hasContactMedium'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'hasContactMedium',
         'owner': 'Affiliation',
         'range': 'ContactMedium',
         'required': False,
         'slot_uri': 'nco:hasContactMedium',
         'title': 'hasContactMedium'} })
    hasEmailAddress: Optional[list[str]] = Field(default=None, title="hasEmailAddress", description="""An address for electronic mail communication with the object specified by this contact. An equivalent of the 'EMAIL' property as defined in RFC 2426 Sec. 3.3.1.""", json_schema_extra = { "linkml_meta": {'description': 'An address for electronic mail communication with the object '
                        "specified by this contact. An equivalent of the 'EMAIL' "
                        'property as defined in RFC 2426 Sec. 3.3.1.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:hasEmailAddress'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'hasContactMedium',
         'multivalued': True,
         'name': 'hasEmailAddress',
         'owner': 'Affiliation',
         'range': 'EmailAddress',
         'required': False,
         'slot_uri': 'nco:hasEmailAddress',
         'title': 'hasEmailAddress'} })
    hasIMAccount: Optional[list[str]] = Field(default=None, title="hasIMAccount", description="""Indicates that an Instant Messaging account owned by an entity represented by this contact.""", json_schema_extra = { "linkml_meta": {'description': 'Indicates that an Instant Messaging account owned by an '
                        'entity represented by this contact.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:hasIMAccount'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'hasContactMedium',
         'multivalued': True,
         'name': 'hasIMAccount',
         'owner': 'Affiliation',
         'range': 'IMAccount',
         'required': False,
         'slot_uri': 'nco:hasIMAccount',
         'title': 'hasIMAccount'} })
    hasPhoneNumber: Optional[list[str]] = Field(default=None, title="hasPhoneNumber", description="""A number for telephony communication with the object represented by this Contact. An equivalent of the 'TEL' property defined in RFC 2426 Sec. 3.3.1""", json_schema_extra = { "linkml_meta": {'description': 'A number for telephony communication with the object '
                        "represented by this Contact. An equivalent of the 'TEL' "
                        'property defined in RFC 2426 Sec. 3.3.1',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:hasPhoneNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'hasContactMedium',
         'multivalued': True,
         'name': 'hasPhoneNumber',
         'owner': 'Affiliation',
         'range': 'PhoneNumber',
         'required': False,
         'slot_uri': 'nco:hasPhoneNumber',
         'title': 'hasPhoneNumber'} })
    hasPostalAddress: Optional[list[str]] = Field(default=None, title="hasPostalAddress", description="""The default Address for a Contact. An equivalent of the 'ADR' property as defined in RFC 2426 Sec. 3.2.1.""", json_schema_extra = { "linkml_meta": {'description': "The default Address for a Contact. An equivalent of the 'ADR' "
                        'property as defined in RFC 2426 Sec. 3.2.1.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:hasPostalAddress'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'hasContactMedium',
         'multivalued': True,
         'name': 'hasPostalAddress',
         'owner': 'Affiliation',
         'range': 'PostalAddress',
         'required': False,
         'slot_uri': 'nco:hasPostalAddress',
         'title': 'hasPostalAddress'} })
    start: Optional[datetime ] = Field(default=None, title="start", description="""Start datetime for the role, such as: the datetime of joining a project or organization, datetime of starting employment, datetime of marriage""", json_schema_extra = { "linkml_meta": {'description': 'Start datetime for the role, such as: the datetime of joining '
                        'a project or organization, datetime of starting employment, '
                        'datetime of marriage',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:start'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'start',
         'owner': 'Affiliation',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nco:start',
         'title': 'start'} })
    url: Optional[list[str]] = Field(default=None, title="url", description="""A uniform resource locator associated with the given role of a Contact. Inspired by the 'URL' property defined in RFC 2426 Sec. 3.6.8.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'description': 'A uniform resource locator associated with the given role of '
                        "a Contact. Inspired by the 'URL' property defined in RFC 2426 "
                        'Sec. 3.6.8.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:url'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'url',
         'owner': 'Affiliation',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:url',
         'title': 'url'} })
    websiteUrl: Optional[list[str]] = Field(default=None, title="websiteUrl", description="""A url of a website.""", json_schema_extra = { "linkml_meta": {'description': 'A url of a website.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:websiteUrl'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'url',
         'multivalued': True,
         'name': 'websiteUrl',
         'owner': 'Affiliation',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:websiteUrl',
         'title': 'websiteUrl'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Affiliation',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Contact(Role):
    """
    A Contact. A piece of data that can provide means to identify or communicate with an entity.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#InformationElement',
                            'http://www.semanticdesktop.org/ontologies/2007/08/15/nao#Party'],
         'class_uri': 'nco:Contact',
         'description': 'A Contact. A piece of data that can provide means to identify '
                        'or communicate with an entity.',
         'exact_mappings': ['legacy_nco:Contact'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'Role',
         'name': 'Contact',
         'slots': ['belongsToGroup',
                   'birthDate',
                   'contactUID',
                   'fullname',
                   'hasLocation',
                   'key',
                   'nickname',
                   'note',
                   'photo',
                   'representative',
                   'sound'],
         'title': 'Contact'})

    belongsToGroup: Optional[list[str]] = Field(default=None, title="belongsToGroup", description="""Links a Contact with a ContactGroup it belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Links a Contact with a ContactGroup it belongs to.',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:belongsToGroup'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'belongsToGroup',
         'owner': 'Contact',
         'range': 'ContactGroup',
         'required': False,
         'slot_uri': 'nco:belongsToGroup',
         'title': 'belongsToGroup'} })
    birthDate: Optional[date] = Field(default=None, title="birthDate", description="""Birth date of the object represented by this Contact. An equivalent of the 'BDAY' property as defined in RFC 2426 Sec. 3.1.5.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/date'],
         'description': 'Birth date of the object represented by this Contact. An '
                        "equivalent of the 'BDAY' property as defined in RFC 2426 Sec. "
                        '3.1.5.',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:birthDate'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'birthDate',
         'owner': 'Contact',
         'range': 'date',
         'required': False,
         'slot_uri': 'nco:birthDate',
         'title': 'birthDate'} })
    contactUID: Optional[str] = Field(default=None, title="contactUID", description="""A value that represents a globally unique  identifier corresponding to the individual or resource associated with the Contact. An equivalent of the 'UID' property defined in RFC 2426 Sec. 3.6.7""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#identifier'],
         'description': 'A value that represents a globally unique  identifier '
                        'corresponding to the individual or resource associated with '
                        "the Contact. An equivalent of the 'UID' property defined in "
                        'RFC 2426 Sec. 3.6.7',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:contactUID'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'contactUID',
         'owner': 'Contact',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:contactUID',
         'title': 'contactUID'} })
    fullname: Optional[str] = Field(default=None, title="fullname", description="""To specify the formatted text corresponding to the name of the object the Contact represents. An equivalent of the FN property as defined in RFC 2426 Sec. 3.1.1.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#title'],
         'description': 'To specify the formatted text corresponding to the name of '
                        'the object the Contact represents. An equivalent of the FN '
                        'property as defined in RFC 2426 Sec. 3.1.1.',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:fullname'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'fullname',
         'owner': 'Contact',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:fullname',
         'title': 'fullname'} })
    hasLocation: Optional[str] = Field(default=None, title="hasLocation", description="""Geographical location of the contact. Inspired by the 'GEO' property specified in RFC 2426 Sec. 3.4.2""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'http://www.w3.org/2003/01/geo/wgs84_pos#Point'}},
         'description': "Geographical location of the contact. Inspired by the 'GEO' "
                        'property specified in RFC 2426 Sec. 3.4.2',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:hasLocation'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'hasLocation',
         'owner': 'Contact',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:hasLocation',
         'title': 'hasLocation'} })
    key: Optional[list[str]] = Field(default=None, title="key", description="""An encryption key attached to a contact. Inspired by the KEY property defined in RFC 2426 sec. 3.7.2""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'http://www.semanticdesktop.org/ontologies/2007/01/19/nie#DataObject'}},
         'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#hasPart'],
         'description': 'An encryption key attached to a contact. Inspired by the KEY '
                        'property defined in RFC 2426 sec. 3.7.2',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:key'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'key',
         'owner': 'Contact',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:key',
         'title': 'key'} })
    nickname: Optional[list[str]] = Field(default=None, title="nickname", description="""A nickname of the Object represented by this Contact. This is an equivalent of the 'NICKNAME' property as defined in RFC 2426 Sec. 3.1.3.""", json_schema_extra = { "linkml_meta": {'description': 'A nickname of the Object represented by this Contact. This is '
                        "an equivalent of the 'NICKNAME' property as defined in RFC "
                        '2426 Sec. 3.1.3.',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:nickname'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'nickname',
         'owner': 'Contact',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:nickname',
         'title': 'nickname'} })
    note: Optional[list[str]] = Field(default=None, title="note", description="""A note about the object represented by this Contact. An equivalent for the 'NOTE' property defined in RFC 2426 Sec. 3.6.2""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#description'],
         'description': 'A note about the object represented by this Contact. An '
                        "equivalent for the 'NOTE' property defined in RFC 2426 Sec. "
                        '3.6.2',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:note'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'note',
         'owner': 'Contact',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:note',
         'title': 'note'} })
    photo: Optional[list[str]] = Field(default=None, title="photo", description="""Photograph attached to a Contact. The DataObject referred to by this property is usually interpreted as an nfo:Image. Inspired by the PHOTO property defined in RFC 2426 sec. 3.1.4""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'http://www.semanticdesktop.org/ontologies/2007/01/19/nie#DataObject'}},
         'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#hasPart'],
         'description': 'Photograph attached to a Contact. The DataObject referred to '
                        'by this property is usually interpreted as an nfo:Image. '
                        'Inspired by the PHOTO property defined in RFC 2426 sec. 3.1.4',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:photo'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'photo',
         'owner': 'Contact',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:photo',
         'title': 'photo'} })
    representative: Optional[list[str]] = Field(default=None, title="representative", description="""An object that represent an object represented by this Contact. Usually this property is used to link a Contact to an organization, to a contact to the representative of this organization the user directly interacts with. An equivalent for the 'AGENT' property defined in RFC 2426 Sec. 3.5.4""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'description': 'An object that represent an object represented by this '
                        'Contact. Usually this property is used to link a Contact to '
                        'an organization, to a contact to the representative of this '
                        'organization the user directly interacts with. An equivalent '
                        "for the 'AGENT' property defined in RFC 2426 Sec. 3.5.4",
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:representative'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'representative',
         'owner': 'Contact',
         'range': 'Contact',
         'required': False,
         'slot_uri': 'nco:representative',
         'title': 'representative'} })
    sound: Optional[list[str]] = Field(default=None, title="sound", description="""Sound clip attached to a Contact. The DataObject referred to by this property is usually interpreted as an nfo:Audio. Inspired by the SOUND property defined in RFC 2425 sec. 3.6.6.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'http://www.semanticdesktop.org/ontologies/2007/01/19/nie#DataObject'}},
         'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#hasPart'],
         'description': 'Sound clip attached to a Contact. The DataObject referred to '
                        'by this property is usually interpreted as an nfo:Audio. '
                        'Inspired by the SOUND property defined in RFC 2425 sec. '
                        '3.6.6.',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:sound'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'sound',
         'owner': 'Contact',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:sound',
         'title': 'sound'} })
    blogUrl: Optional[list[str]] = Field(default=None, title="blogUrl", description="""A Blog url.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'description': 'A Blog url.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:blogUrl'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'url',
         'multivalued': True,
         'name': 'blogUrl',
         'owner': 'Contact',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:blogUrl',
         'title': 'blogUrl'} })
    end: Optional[datetime ] = Field(default=None, title="end", description="""End datetime for the role, such as: the datetime of leaving a project or organization, datetime of ending employment, datetime of divorce. If absent or set to a date in the future, the role is currently active.""", json_schema_extra = { "linkml_meta": {'description': 'End datetime for the role, such as: the datetime of leaving a '
                        'project or organization, datetime of ending employment, '
                        'datetime of divorce. If absent or set to a date in the '
                        'future, the role is currently active.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:end'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'end',
         'owner': 'Contact',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nco:end',
         'title': 'end'} })
    foafUrl: Optional[list[str]] = Field(default=None, title="foafUrl", description="""The URL of the FOAF file.""", json_schema_extra = { "linkml_meta": {'description': 'The URL of the FOAF file.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:foafUrl'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'url',
         'multivalued': True,
         'name': 'foafUrl',
         'owner': 'Contact',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:foafUrl',
         'title': 'foafUrl'} })
    hasContactMedium: Optional[list[str]] = Field(default=None, title="hasContactMedium", description="""A superProperty for all properties linking a Contact to an instance of a contact medium.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'description': 'A superProperty for all properties linking a Contact to an '
                        'instance of a contact medium.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:hasContactMedium'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'hasContactMedium',
         'owner': 'Contact',
         'range': 'ContactMedium',
         'required': False,
         'slot_uri': 'nco:hasContactMedium',
         'title': 'hasContactMedium'} })
    hasEmailAddress: Optional[list[str]] = Field(default=None, title="hasEmailAddress", description="""An address for electronic mail communication with the object specified by this contact. An equivalent of the 'EMAIL' property as defined in RFC 2426 Sec. 3.3.1.""", json_schema_extra = { "linkml_meta": {'description': 'An address for electronic mail communication with the object '
                        "specified by this contact. An equivalent of the 'EMAIL' "
                        'property as defined in RFC 2426 Sec. 3.3.1.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:hasEmailAddress'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'hasContactMedium',
         'multivalued': True,
         'name': 'hasEmailAddress',
         'owner': 'Contact',
         'range': 'EmailAddress',
         'required': False,
         'slot_uri': 'nco:hasEmailAddress',
         'title': 'hasEmailAddress'} })
    hasIMAccount: Optional[list[str]] = Field(default=None, title="hasIMAccount", description="""Indicates that an Instant Messaging account owned by an entity represented by this contact.""", json_schema_extra = { "linkml_meta": {'description': 'Indicates that an Instant Messaging account owned by an '
                        'entity represented by this contact.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:hasIMAccount'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'hasContactMedium',
         'multivalued': True,
         'name': 'hasIMAccount',
         'owner': 'Contact',
         'range': 'IMAccount',
         'required': False,
         'slot_uri': 'nco:hasIMAccount',
         'title': 'hasIMAccount'} })
    hasPhoneNumber: Optional[list[str]] = Field(default=None, title="hasPhoneNumber", description="""A number for telephony communication with the object represented by this Contact. An equivalent of the 'TEL' property defined in RFC 2426 Sec. 3.3.1""", json_schema_extra = { "linkml_meta": {'description': 'A number for telephony communication with the object '
                        "represented by this Contact. An equivalent of the 'TEL' "
                        'property defined in RFC 2426 Sec. 3.3.1',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:hasPhoneNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'hasContactMedium',
         'multivalued': True,
         'name': 'hasPhoneNumber',
         'owner': 'Contact',
         'range': 'PhoneNumber',
         'required': False,
         'slot_uri': 'nco:hasPhoneNumber',
         'title': 'hasPhoneNumber'} })
    hasPostalAddress: Optional[list[str]] = Field(default=None, title="hasPostalAddress", description="""The default Address for a Contact. An equivalent of the 'ADR' property as defined in RFC 2426 Sec. 3.2.1.""", json_schema_extra = { "linkml_meta": {'description': "The default Address for a Contact. An equivalent of the 'ADR' "
                        'property as defined in RFC 2426 Sec. 3.2.1.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:hasPostalAddress'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'hasContactMedium',
         'multivalued': True,
         'name': 'hasPostalAddress',
         'owner': 'Contact',
         'range': 'PostalAddress',
         'required': False,
         'slot_uri': 'nco:hasPostalAddress',
         'title': 'hasPostalAddress'} })
    start: Optional[datetime ] = Field(default=None, title="start", description="""Start datetime for the role, such as: the datetime of joining a project or organization, datetime of starting employment, datetime of marriage""", json_schema_extra = { "linkml_meta": {'description': 'Start datetime for the role, such as: the datetime of joining '
                        'a project or organization, datetime of starting employment, '
                        'datetime of marriage',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:start'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'start',
         'owner': 'Contact',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nco:start',
         'title': 'start'} })
    url: Optional[list[str]] = Field(default=None, title="url", description="""A uniform resource locator associated with the given role of a Contact. Inspired by the 'URL' property defined in RFC 2426 Sec. 3.6.8.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'description': 'A uniform resource locator associated with the given role of '
                        "a Contact. Inspired by the 'URL' property defined in RFC 2426 "
                        'Sec. 3.6.8.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:url'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'url',
         'owner': 'Contact',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:url',
         'title': 'url'} })
    websiteUrl: Optional[list[str]] = Field(default=None, title="websiteUrl", description="""A url of a website.""", json_schema_extra = { "linkml_meta": {'description': 'A url of a website.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:websiteUrl'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'url',
         'multivalued': True,
         'name': 'websiteUrl',
         'owner': 'Contact',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:websiteUrl',
         'title': 'websiteUrl'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Contact',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class OrganizationContact(Contact):
    """
    A Contact that denotes on Organization.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nco:OrganizationContact',
         'description': 'A Contact that denotes on Organization.',
         'exact_mappings': ['legacy_nco:OrganizationContact'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'Contact',
         'name': 'OrganizationContact',
         'slots': ['logo'],
         'title': 'OrganizationContact'})

    logo: Optional[list[str]] = Field(default=None, title="logo", description="""Logo of a company. Inspired by the LOGO property defined in RFC 2426 sec. 3.5.3""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'http://www.semanticdesktop.org/ontologies/2007/01/19/nie#DataObject'}},
         'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#hasPart'],
         'description': 'Logo of a company. Inspired by the LOGO property defined in '
                        'RFC 2426 sec. 3.5.3',
         'domain': 'OrganizationContact',
         'domain_of': ['OrganizationContact'],
         'exact_mappings': ['legacy_nco:logo'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'logo',
         'owner': 'OrganizationContact',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:logo',
         'title': 'logo'} })
    belongsToGroup: Optional[list[str]] = Field(default=None, title="belongsToGroup", description="""Links a Contact with a ContactGroup it belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Links a Contact with a ContactGroup it belongs to.',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:belongsToGroup'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'belongsToGroup',
         'owner': 'OrganizationContact',
         'range': 'ContactGroup',
         'required': False,
         'slot_uri': 'nco:belongsToGroup',
         'title': 'belongsToGroup'} })
    birthDate: Optional[date] = Field(default=None, title="birthDate", description="""Birth date of the object represented by this Contact. An equivalent of the 'BDAY' property as defined in RFC 2426 Sec. 3.1.5.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/date'],
         'description': 'Birth date of the object represented by this Contact. An '
                        "equivalent of the 'BDAY' property as defined in RFC 2426 Sec. "
                        '3.1.5.',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:birthDate'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'birthDate',
         'owner': 'OrganizationContact',
         'range': 'date',
         'required': False,
         'slot_uri': 'nco:birthDate',
         'title': 'birthDate'} })
    contactUID: Optional[str] = Field(default=None, title="contactUID", description="""A value that represents a globally unique  identifier corresponding to the individual or resource associated with the Contact. An equivalent of the 'UID' property defined in RFC 2426 Sec. 3.6.7""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#identifier'],
         'description': 'A value that represents a globally unique  identifier '
                        'corresponding to the individual or resource associated with '
                        "the Contact. An equivalent of the 'UID' property defined in "
                        'RFC 2426 Sec. 3.6.7',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:contactUID'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'contactUID',
         'owner': 'OrganizationContact',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:contactUID',
         'title': 'contactUID'} })
    fullname: Optional[str] = Field(default=None, title="fullname", description="""To specify the formatted text corresponding to the name of the object the Contact represents. An equivalent of the FN property as defined in RFC 2426 Sec. 3.1.1.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#title'],
         'description': 'To specify the formatted text corresponding to the name of '
                        'the object the Contact represents. An equivalent of the FN '
                        'property as defined in RFC 2426 Sec. 3.1.1.',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:fullname'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'fullname',
         'owner': 'OrganizationContact',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:fullname',
         'title': 'fullname'} })
    hasLocation: Optional[str] = Field(default=None, title="hasLocation", description="""Geographical location of the contact. Inspired by the 'GEO' property specified in RFC 2426 Sec. 3.4.2""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'http://www.w3.org/2003/01/geo/wgs84_pos#Point'}},
         'description': "Geographical location of the contact. Inspired by the 'GEO' "
                        'property specified in RFC 2426 Sec. 3.4.2',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:hasLocation'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'hasLocation',
         'owner': 'OrganizationContact',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:hasLocation',
         'title': 'hasLocation'} })
    key: Optional[list[str]] = Field(default=None, title="key", description="""An encryption key attached to a contact. Inspired by the KEY property defined in RFC 2426 sec. 3.7.2""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'http://www.semanticdesktop.org/ontologies/2007/01/19/nie#DataObject'}},
         'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#hasPart'],
         'description': 'An encryption key attached to a contact. Inspired by the KEY '
                        'property defined in RFC 2426 sec. 3.7.2',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:key'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'key',
         'owner': 'OrganizationContact',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:key',
         'title': 'key'} })
    nickname: Optional[list[str]] = Field(default=None, title="nickname", description="""A nickname of the Object represented by this Contact. This is an equivalent of the 'NICKNAME' property as defined in RFC 2426 Sec. 3.1.3.""", json_schema_extra = { "linkml_meta": {'description': 'A nickname of the Object represented by this Contact. This is '
                        "an equivalent of the 'NICKNAME' property as defined in RFC "
                        '2426 Sec. 3.1.3.',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:nickname'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'nickname',
         'owner': 'OrganizationContact',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:nickname',
         'title': 'nickname'} })
    note: Optional[list[str]] = Field(default=None, title="note", description="""A note about the object represented by this Contact. An equivalent for the 'NOTE' property defined in RFC 2426 Sec. 3.6.2""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#description'],
         'description': 'A note about the object represented by this Contact. An '
                        "equivalent for the 'NOTE' property defined in RFC 2426 Sec. "
                        '3.6.2',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:note'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'note',
         'owner': 'OrganizationContact',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:note',
         'title': 'note'} })
    photo: Optional[list[str]] = Field(default=None, title="photo", description="""Photograph attached to a Contact. The DataObject referred to by this property is usually interpreted as an nfo:Image. Inspired by the PHOTO property defined in RFC 2426 sec. 3.1.4""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'http://www.semanticdesktop.org/ontologies/2007/01/19/nie#DataObject'}},
         'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#hasPart'],
         'description': 'Photograph attached to a Contact. The DataObject referred to '
                        'by this property is usually interpreted as an nfo:Image. '
                        'Inspired by the PHOTO property defined in RFC 2426 sec. 3.1.4',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:photo'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'photo',
         'owner': 'OrganizationContact',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:photo',
         'title': 'photo'} })
    representative: Optional[list[str]] = Field(default=None, title="representative", description="""An object that represent an object represented by this Contact. Usually this property is used to link a Contact to an organization, to a contact to the representative of this organization the user directly interacts with. An equivalent for the 'AGENT' property defined in RFC 2426 Sec. 3.5.4""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'description': 'An object that represent an object represented by this '
                        'Contact. Usually this property is used to link a Contact to '
                        'an organization, to a contact to the representative of this '
                        'organization the user directly interacts with. An equivalent '
                        "for the 'AGENT' property defined in RFC 2426 Sec. 3.5.4",
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:representative'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'representative',
         'owner': 'OrganizationContact',
         'range': 'Contact',
         'required': False,
         'slot_uri': 'nco:representative',
         'title': 'representative'} })
    sound: Optional[list[str]] = Field(default=None, title="sound", description="""Sound clip attached to a Contact. The DataObject referred to by this property is usually interpreted as an nfo:Audio. Inspired by the SOUND property defined in RFC 2425 sec. 3.6.6.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'http://www.semanticdesktop.org/ontologies/2007/01/19/nie#DataObject'}},
         'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#hasPart'],
         'description': 'Sound clip attached to a Contact. The DataObject referred to '
                        'by this property is usually interpreted as an nfo:Audio. '
                        'Inspired by the SOUND property defined in RFC 2425 sec. '
                        '3.6.6.',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:sound'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'sound',
         'owner': 'OrganizationContact',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:sound',
         'title': 'sound'} })
    blogUrl: Optional[list[str]] = Field(default=None, title="blogUrl", description="""A Blog url.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'description': 'A Blog url.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:blogUrl'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'url',
         'multivalued': True,
         'name': 'blogUrl',
         'owner': 'OrganizationContact',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:blogUrl',
         'title': 'blogUrl'} })
    end: Optional[datetime ] = Field(default=None, title="end", description="""End datetime for the role, such as: the datetime of leaving a project or organization, datetime of ending employment, datetime of divorce. If absent or set to a date in the future, the role is currently active.""", json_schema_extra = { "linkml_meta": {'description': 'End datetime for the role, such as: the datetime of leaving a '
                        'project or organization, datetime of ending employment, '
                        'datetime of divorce. If absent or set to a date in the '
                        'future, the role is currently active.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:end'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'end',
         'owner': 'OrganizationContact',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nco:end',
         'title': 'end'} })
    foafUrl: Optional[list[str]] = Field(default=None, title="foafUrl", description="""The URL of the FOAF file.""", json_schema_extra = { "linkml_meta": {'description': 'The URL of the FOAF file.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:foafUrl'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'url',
         'multivalued': True,
         'name': 'foafUrl',
         'owner': 'OrganizationContact',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:foafUrl',
         'title': 'foafUrl'} })
    hasContactMedium: Optional[list[str]] = Field(default=None, title="hasContactMedium", description="""A superProperty for all properties linking a Contact to an instance of a contact medium.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'description': 'A superProperty for all properties linking a Contact to an '
                        'instance of a contact medium.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:hasContactMedium'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'hasContactMedium',
         'owner': 'OrganizationContact',
         'range': 'ContactMedium',
         'required': False,
         'slot_uri': 'nco:hasContactMedium',
         'title': 'hasContactMedium'} })
    hasEmailAddress: Optional[list[str]] = Field(default=None, title="hasEmailAddress", description="""An address for electronic mail communication with the object specified by this contact. An equivalent of the 'EMAIL' property as defined in RFC 2426 Sec. 3.3.1.""", json_schema_extra = { "linkml_meta": {'description': 'An address for electronic mail communication with the object '
                        "specified by this contact. An equivalent of the 'EMAIL' "
                        'property as defined in RFC 2426 Sec. 3.3.1.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:hasEmailAddress'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'hasContactMedium',
         'multivalued': True,
         'name': 'hasEmailAddress',
         'owner': 'OrganizationContact',
         'range': 'EmailAddress',
         'required': False,
         'slot_uri': 'nco:hasEmailAddress',
         'title': 'hasEmailAddress'} })
    hasIMAccount: Optional[list[str]] = Field(default=None, title="hasIMAccount", description="""Indicates that an Instant Messaging account owned by an entity represented by this contact.""", json_schema_extra = { "linkml_meta": {'description': 'Indicates that an Instant Messaging account owned by an '
                        'entity represented by this contact.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:hasIMAccount'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'hasContactMedium',
         'multivalued': True,
         'name': 'hasIMAccount',
         'owner': 'OrganizationContact',
         'range': 'IMAccount',
         'required': False,
         'slot_uri': 'nco:hasIMAccount',
         'title': 'hasIMAccount'} })
    hasPhoneNumber: Optional[list[str]] = Field(default=None, title="hasPhoneNumber", description="""A number for telephony communication with the object represented by this Contact. An equivalent of the 'TEL' property defined in RFC 2426 Sec. 3.3.1""", json_schema_extra = { "linkml_meta": {'description': 'A number for telephony communication with the object '
                        "represented by this Contact. An equivalent of the 'TEL' "
                        'property defined in RFC 2426 Sec. 3.3.1',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:hasPhoneNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'hasContactMedium',
         'multivalued': True,
         'name': 'hasPhoneNumber',
         'owner': 'OrganizationContact',
         'range': 'PhoneNumber',
         'required': False,
         'slot_uri': 'nco:hasPhoneNumber',
         'title': 'hasPhoneNumber'} })
    hasPostalAddress: Optional[list[str]] = Field(default=None, title="hasPostalAddress", description="""The default Address for a Contact. An equivalent of the 'ADR' property as defined in RFC 2426 Sec. 3.2.1.""", json_schema_extra = { "linkml_meta": {'description': "The default Address for a Contact. An equivalent of the 'ADR' "
                        'property as defined in RFC 2426 Sec. 3.2.1.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:hasPostalAddress'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'hasContactMedium',
         'multivalued': True,
         'name': 'hasPostalAddress',
         'owner': 'OrganizationContact',
         'range': 'PostalAddress',
         'required': False,
         'slot_uri': 'nco:hasPostalAddress',
         'title': 'hasPostalAddress'} })
    start: Optional[datetime ] = Field(default=None, title="start", description="""Start datetime for the role, such as: the datetime of joining a project or organization, datetime of starting employment, datetime of marriage""", json_schema_extra = { "linkml_meta": {'description': 'Start datetime for the role, such as: the datetime of joining '
                        'a project or organization, datetime of starting employment, '
                        'datetime of marriage',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:start'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'start',
         'owner': 'OrganizationContact',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nco:start',
         'title': 'start'} })
    url: Optional[list[str]] = Field(default=None, title="url", description="""A uniform resource locator associated with the given role of a Contact. Inspired by the 'URL' property defined in RFC 2426 Sec. 3.6.8.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'description': 'A uniform resource locator associated with the given role of '
                        "a Contact. Inspired by the 'URL' property defined in RFC 2426 "
                        'Sec. 3.6.8.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:url'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'url',
         'owner': 'OrganizationContact',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:url',
         'title': 'url'} })
    websiteUrl: Optional[list[str]] = Field(default=None, title="websiteUrl", description="""A url of a website.""", json_schema_extra = { "linkml_meta": {'description': 'A url of a website.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:websiteUrl'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'url',
         'multivalued': True,
         'name': 'websiteUrl',
         'owner': 'OrganizationContact',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:websiteUrl',
         'title': 'websiteUrl'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'OrganizationContact',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class PersonContact(Contact):
    """
    A Contact that denotes a Person. A person can have multiple Affiliations.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nco:PersonContact',
         'description': 'A Contact that denotes a Person. A person can have multiple '
                        'Affiliations.',
         'exact_mappings': ['legacy_nco:PersonContact'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'Contact',
         'name': 'PersonContact',
         'slots': ['gender',
                   'hasAffiliation',
                   'hobby',
                   'nameAdditional',
                   'nameFamily',
                   'nameGiven',
                   'nameHonorificPrefix',
                   'nameHonorificSuffix'],
         'title': 'PersonContact'})

    gender: Optional[str] = Field(default=None, title="gender", description="""Gender of the given contact.""", json_schema_extra = { "linkml_meta": {'description': 'Gender of the given contact.',
         'domain': 'PersonContact',
         'domain_of': ['PersonContact'],
         'exact_mappings': ['legacy_nco:gender'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'gender',
         'owner': 'PersonContact',
         'range': 'Gender',
         'required': False,
         'slot_uri': 'nco:gender',
         'title': 'gender'} })
    hasAffiliation: Optional[list[str]] = Field(default=None, title="hasAffiliation", description="""Links a PersonContact with an Affiliation.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'description': 'Links a PersonContact with an Affiliation.',
         'domain': 'PersonContact',
         'domain_of': ['PersonContact'],
         'exact_mappings': ['legacy_nco:hasAffiliation'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'hasAffiliation',
         'owner': 'PersonContact',
         'range': 'Affiliation',
         'required': False,
         'slot_uri': 'nco:hasAffiliation',
         'title': 'hasAffiliation'} })
    hobby: Optional[list[str]] = Field(default=None, title="hobby", description="""A hobby associated with a PersonContact. This property can be used to express hobbies and interests.""", json_schema_extra = { "linkml_meta": {'description': 'A hobby associated with a PersonContact. This property can be '
                        'used to express hobbies and interests.',
         'domain': 'PersonContact',
         'domain_of': ['PersonContact'],
         'exact_mappings': ['legacy_nco:hobby'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'hobby',
         'owner': 'PersonContact',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:hobby',
         'title': 'hobby'} })
    nameAdditional: Optional[list[str]] = Field(default=None, title="nameAdditional", description="""Additional given name of an object represented by this contact. See documentation for 'nameFamily' property for details.""", json_schema_extra = { "linkml_meta": {'description': 'Additional given name of an object represented by this '
                        "contact. See documentation for 'nameFamily' property for "
                        'details.',
         'domain': 'PersonContact',
         'domain_of': ['PersonContact'],
         'exact_mappings': ['legacy_nco:nameAdditional'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'nameAdditional',
         'owner': 'PersonContact',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:nameAdditional',
         'title': 'nameAdditional'} })
    nameFamily: Optional[str] = Field(default=None, title="nameFamily", description="""The family name of an Object represented by this Contact. These applies to people that have more than one given name. The 'first' one is considered 'the' given name (see nameGiven) property. All additional ones are considered 'additional' names. The name inherited from parents is the 'family name'. e.g. For Dr. John Phil Paul Stevenson Jr. M.D. A.C.P. we have contact with: honorificPrefix: 'Dr.', nameGiven: 'John', nameAdditional: 'Phil', nameAdditional: 'Paul', nameFamily: 'Stevenson', honorificSuffix: 'Jr.', honorificSuffix: 'M.D.', honorificSuffix: 'A.C.P.'. These properties form an equivalent of the compound 'N' property as defined in RFC 2426 Sec. 3.1.2""", json_schema_extra = { "linkml_meta": {'description': 'The family name of an Object represented by this Contact. '
                        'These applies to people that have more than one given name. '
                        "The 'first' one is considered 'the' given name (see "
                        'nameGiven) property. All additional ones are considered '
                        "'additional' names. The name inherited from parents is the "
                        "'family name'. e.g. For Dr. John Phil Paul Stevenson Jr. M.D. "
                        "A.C.P. we have contact with: honorificPrefix: 'Dr.', "
                        "nameGiven: 'John', nameAdditional: 'Phil', nameAdditional: "
                        "'Paul', nameFamily: 'Stevenson', honorificSuffix: 'Jr.', "
                        "honorificSuffix: 'M.D.', honorificSuffix: 'A.C.P.'. These "
                        "properties form an equivalent of the compound 'N' property as "
                        'defined in RFC 2426 Sec. 3.1.2',
         'domain': 'PersonContact',
         'domain_of': ['PersonContact'],
         'exact_mappings': ['legacy_nco:nameFamily'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'nameFamily',
         'owner': 'PersonContact',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:nameFamily',
         'title': 'nameFamily'} })
    nameGiven: Optional[str] = Field(default=None, title="nameGiven", description="""The given name for the object represented by this Contact. See documentation for 'nameFamily' property for details.""", json_schema_extra = { "linkml_meta": {'description': 'The given name for the object represented by this Contact. '
                        "See documentation for 'nameFamily' property for details.",
         'domain': 'PersonContact',
         'domain_of': ['PersonContact'],
         'exact_mappings': ['legacy_nco:nameGiven'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'nameGiven',
         'owner': 'PersonContact',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:nameGiven',
         'title': 'nameGiven'} })
    nameHonorificPrefix: Optional[list[str]] = Field(default=None, title="nameHonorificPrefix", description="""A prefix for the name of the object represented by this Contact. See documentation for the 'nameFamily' property for details.""", json_schema_extra = { "linkml_meta": {'description': 'A prefix for the name of the object represented by this '
                        "Contact. See documentation for the 'nameFamily' property for "
                        'details.',
         'domain': 'PersonContact',
         'domain_of': ['PersonContact'],
         'exact_mappings': ['legacy_nco:nameHonorificPrefix'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'nameHonorificPrefix',
         'owner': 'PersonContact',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:nameHonorificPrefix',
         'title': 'nameHonorificPrefix'} })
    nameHonorificSuffix: Optional[list[str]] = Field(default=None, title="nameHonorificSuffix", description="""A suffix for the name of the Object represented by the given object. See documentation for the 'nameFamily' for details.""", json_schema_extra = { "linkml_meta": {'description': 'A suffix for the name of the Object represented by the given '
                        "object. See documentation for the 'nameFamily' for details.",
         'domain': 'PersonContact',
         'domain_of': ['PersonContact'],
         'exact_mappings': ['legacy_nco:nameHonorificSuffix'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'nameHonorificSuffix',
         'owner': 'PersonContact',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:nameHonorificSuffix',
         'title': 'nameHonorificSuffix'} })
    belongsToGroup: Optional[list[str]] = Field(default=None, title="belongsToGroup", description="""Links a Contact with a ContactGroup it belongs to.""", json_schema_extra = { "linkml_meta": {'description': 'Links a Contact with a ContactGroup it belongs to.',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:belongsToGroup'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'belongsToGroup',
         'owner': 'PersonContact',
         'range': 'ContactGroup',
         'required': False,
         'slot_uri': 'nco:belongsToGroup',
         'title': 'belongsToGroup'} })
    birthDate: Optional[date] = Field(default=None, title="birthDate", description="""Birth date of the object represented by this Contact. An equivalent of the 'BDAY' property as defined in RFC 2426 Sec. 3.1.5.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://purl.org/dc/elements/1.1/date'],
         'description': 'Birth date of the object represented by this Contact. An '
                        "equivalent of the 'BDAY' property as defined in RFC 2426 Sec. "
                        '3.1.5.',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:birthDate'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'birthDate',
         'owner': 'PersonContact',
         'range': 'date',
         'required': False,
         'slot_uri': 'nco:birthDate',
         'title': 'birthDate'} })
    contactUID: Optional[str] = Field(default=None, title="contactUID", description="""A value that represents a globally unique  identifier corresponding to the individual or resource associated with the Contact. An equivalent of the 'UID' property defined in RFC 2426 Sec. 3.6.7""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#identifier'],
         'description': 'A value that represents a globally unique  identifier '
                        'corresponding to the individual or resource associated with '
                        "the Contact. An equivalent of the 'UID' property defined in "
                        'RFC 2426 Sec. 3.6.7',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:contactUID'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'contactUID',
         'owner': 'PersonContact',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:contactUID',
         'title': 'contactUID'} })
    fullname: Optional[str] = Field(default=None, title="fullname", description="""To specify the formatted text corresponding to the name of the object the Contact represents. An equivalent of the FN property as defined in RFC 2426 Sec. 3.1.1.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#title'],
         'description': 'To specify the formatted text corresponding to the name of '
                        'the object the Contact represents. An equivalent of the FN '
                        'property as defined in RFC 2426 Sec. 3.1.1.',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:fullname'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'fullname',
         'owner': 'PersonContact',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:fullname',
         'title': 'fullname'} })
    hasLocation: Optional[str] = Field(default=None, title="hasLocation", description="""Geographical location of the contact. Inspired by the 'GEO' property specified in RFC 2426 Sec. 3.4.2""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'http://www.w3.org/2003/01/geo/wgs84_pos#Point'}},
         'description': "Geographical location of the contact. Inspired by the 'GEO' "
                        'property specified in RFC 2426 Sec. 3.4.2',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:hasLocation'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'hasLocation',
         'owner': 'PersonContact',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:hasLocation',
         'title': 'hasLocation'} })
    key: Optional[list[str]] = Field(default=None, title="key", description="""An encryption key attached to a contact. Inspired by the KEY property defined in RFC 2426 sec. 3.7.2""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'http://www.semanticdesktop.org/ontologies/2007/01/19/nie#DataObject'}},
         'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#hasPart'],
         'description': 'An encryption key attached to a contact. Inspired by the KEY '
                        'property defined in RFC 2426 sec. 3.7.2',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:key'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'key',
         'owner': 'PersonContact',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:key',
         'title': 'key'} })
    nickname: Optional[list[str]] = Field(default=None, title="nickname", description="""A nickname of the Object represented by this Contact. This is an equivalent of the 'NICKNAME' property as defined in RFC 2426 Sec. 3.1.3.""", json_schema_extra = { "linkml_meta": {'description': 'A nickname of the Object represented by this Contact. This is '
                        "an equivalent of the 'NICKNAME' property as defined in RFC "
                        '2426 Sec. 3.1.3.',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:nickname'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'nickname',
         'owner': 'PersonContact',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:nickname',
         'title': 'nickname'} })
    note: Optional[list[str]] = Field(default=None, title="note", description="""A note about the object represented by this Contact. An equivalent for the 'NOTE' property defined in RFC 2426 Sec. 3.6.2""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#description'],
         'description': 'A note about the object represented by this Contact. An '
                        "equivalent for the 'NOTE' property defined in RFC 2426 Sec. "
                        '3.6.2',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:note'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'note',
         'owner': 'PersonContact',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:note',
         'title': 'note'} })
    photo: Optional[list[str]] = Field(default=None, title="photo", description="""Photograph attached to a Contact. The DataObject referred to by this property is usually interpreted as an nfo:Image. Inspired by the PHOTO property defined in RFC 2426 sec. 3.1.4""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'http://www.semanticdesktop.org/ontologies/2007/01/19/nie#DataObject'}},
         'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#hasPart'],
         'description': 'Photograph attached to a Contact. The DataObject referred to '
                        'by this property is usually interpreted as an nfo:Image. '
                        'Inspired by the PHOTO property defined in RFC 2426 sec. 3.1.4',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:photo'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'photo',
         'owner': 'PersonContact',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:photo',
         'title': 'photo'} })
    representative: Optional[list[str]] = Field(default=None, title="representative", description="""An object that represent an object represented by this Contact. Usually this property is used to link a Contact to an organization, to a contact to the representative of this organization the user directly interacts with. An equivalent for the 'AGENT' property defined in RFC 2426 Sec. 3.5.4""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'description': 'An object that represent an object represented by this '
                        'Contact. Usually this property is used to link a Contact to '
                        'an organization, to a contact to the representative of this '
                        'organization the user directly interacts with. An equivalent '
                        "for the 'AGENT' property defined in RFC 2426 Sec. 3.5.4",
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:representative'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'representative',
         'owner': 'PersonContact',
         'range': 'Contact',
         'required': False,
         'slot_uri': 'nco:representative',
         'title': 'representative'} })
    sound: Optional[list[str]] = Field(default=None, title="sound", description="""Sound clip attached to a Contact. The DataObject referred to by this property is usually interpreted as an nfo:Audio. Inspired by the SOUND property defined in RFC 2425 sec. 3.6.6.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'http://www.semanticdesktop.org/ontologies/2007/01/19/nie#DataObject'}},
         'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/01/19/nie#hasPart'],
         'description': 'Sound clip attached to a Contact. The DataObject referred to '
                        'by this property is usually interpreted as an nfo:Audio. '
                        'Inspired by the SOUND property defined in RFC 2425 sec. '
                        '3.6.6.',
         'domain': 'Contact',
         'domain_of': ['Contact'],
         'exact_mappings': ['legacy_nco:sound'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'sound',
         'owner': 'PersonContact',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:sound',
         'title': 'sound'} })
    blogUrl: Optional[list[str]] = Field(default=None, title="blogUrl", description="""A Blog url.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'description': 'A Blog url.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:blogUrl'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'url',
         'multivalued': True,
         'name': 'blogUrl',
         'owner': 'PersonContact',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:blogUrl',
         'title': 'blogUrl'} })
    end: Optional[datetime ] = Field(default=None, title="end", description="""End datetime for the role, such as: the datetime of leaving a project or organization, datetime of ending employment, datetime of divorce. If absent or set to a date in the future, the role is currently active.""", json_schema_extra = { "linkml_meta": {'description': 'End datetime for the role, such as: the datetime of leaving a '
                        'project or organization, datetime of ending employment, '
                        'datetime of divorce. If absent or set to a date in the '
                        'future, the role is currently active.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:end'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'end',
         'owner': 'PersonContact',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nco:end',
         'title': 'end'} })
    foafUrl: Optional[list[str]] = Field(default=None, title="foafUrl", description="""The URL of the FOAF file.""", json_schema_extra = { "linkml_meta": {'description': 'The URL of the FOAF file.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:foafUrl'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'url',
         'multivalued': True,
         'name': 'foafUrl',
         'owner': 'PersonContact',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:foafUrl',
         'title': 'foafUrl'} })
    hasContactMedium: Optional[list[str]] = Field(default=None, title="hasContactMedium", description="""A superProperty for all properties linking a Contact to an instance of a contact medium.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'description': 'A superProperty for all properties linking a Contact to an '
                        'instance of a contact medium.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:hasContactMedium'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'hasContactMedium',
         'owner': 'PersonContact',
         'range': 'ContactMedium',
         'required': False,
         'slot_uri': 'nco:hasContactMedium',
         'title': 'hasContactMedium'} })
    hasEmailAddress: Optional[list[str]] = Field(default=None, title="hasEmailAddress", description="""An address for electronic mail communication with the object specified by this contact. An equivalent of the 'EMAIL' property as defined in RFC 2426 Sec. 3.3.1.""", json_schema_extra = { "linkml_meta": {'description': 'An address for electronic mail communication with the object '
                        "specified by this contact. An equivalent of the 'EMAIL' "
                        'property as defined in RFC 2426 Sec. 3.3.1.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:hasEmailAddress'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'hasContactMedium',
         'multivalued': True,
         'name': 'hasEmailAddress',
         'owner': 'PersonContact',
         'range': 'EmailAddress',
         'required': False,
         'slot_uri': 'nco:hasEmailAddress',
         'title': 'hasEmailAddress'} })
    hasIMAccount: Optional[list[str]] = Field(default=None, title="hasIMAccount", description="""Indicates that an Instant Messaging account owned by an entity represented by this contact.""", json_schema_extra = { "linkml_meta": {'description': 'Indicates that an Instant Messaging account owned by an '
                        'entity represented by this contact.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:hasIMAccount'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'hasContactMedium',
         'multivalued': True,
         'name': 'hasIMAccount',
         'owner': 'PersonContact',
         'range': 'IMAccount',
         'required': False,
         'slot_uri': 'nco:hasIMAccount',
         'title': 'hasIMAccount'} })
    hasPhoneNumber: Optional[list[str]] = Field(default=None, title="hasPhoneNumber", description="""A number for telephony communication with the object represented by this Contact. An equivalent of the 'TEL' property defined in RFC 2426 Sec. 3.3.1""", json_schema_extra = { "linkml_meta": {'description': 'A number for telephony communication with the object '
                        "represented by this Contact. An equivalent of the 'TEL' "
                        'property defined in RFC 2426 Sec. 3.3.1',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:hasPhoneNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'hasContactMedium',
         'multivalued': True,
         'name': 'hasPhoneNumber',
         'owner': 'PersonContact',
         'range': 'PhoneNumber',
         'required': False,
         'slot_uri': 'nco:hasPhoneNumber',
         'title': 'hasPhoneNumber'} })
    hasPostalAddress: Optional[list[str]] = Field(default=None, title="hasPostalAddress", description="""The default Address for a Contact. An equivalent of the 'ADR' property as defined in RFC 2426 Sec. 3.2.1.""", json_schema_extra = { "linkml_meta": {'description': "The default Address for a Contact. An equivalent of the 'ADR' "
                        'property as defined in RFC 2426 Sec. 3.2.1.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:hasPostalAddress'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'hasContactMedium',
         'multivalued': True,
         'name': 'hasPostalAddress',
         'owner': 'PersonContact',
         'range': 'PostalAddress',
         'required': False,
         'slot_uri': 'nco:hasPostalAddress',
         'title': 'hasPostalAddress'} })
    start: Optional[datetime ] = Field(default=None, title="start", description="""Start datetime for the role, such as: the datetime of joining a project or organization, datetime of starting employment, datetime of marriage""", json_schema_extra = { "linkml_meta": {'description': 'Start datetime for the role, such as: the datetime of joining '
                        'a project or organization, datetime of starting employment, '
                        'datetime of marriage',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:start'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'start',
         'owner': 'PersonContact',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nco:start',
         'title': 'start'} })
    url: Optional[list[str]] = Field(default=None, title="url", description="""A uniform resource locator associated with the given role of a Contact. Inspired by the 'URL' property defined in RFC 2426 Sec. 3.6.8.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'description': 'A uniform resource locator associated with the given role of '
                        "a Contact. Inspired by the 'URL' property defined in RFC 2426 "
                        'Sec. 3.6.8.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:url'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'url',
         'owner': 'PersonContact',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:url',
         'title': 'url'} })
    websiteUrl: Optional[list[str]] = Field(default=None, title="websiteUrl", description="""A url of a website.""", json_schema_extra = { "linkml_meta": {'description': 'A url of a website.',
         'domain': 'Role',
         'domain_of': ['Role'],
         'exact_mappings': ['legacy_nco:websiteUrl'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'url',
         'multivalued': True,
         'name': 'websiteUrl',
         'owner': 'PersonContact',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nco:websiteUrl',
         'title': 'websiteUrl'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'PersonContact',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class VideoIMAccount(AudioIMAccount):
    """
    Deprecated in favour of nco:imCapabilityVideo.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nco:VideoIMAccount',
         'deprecated': 'The source marks this term as deprecated.',
         'description': 'Deprecated in favour of nco:imCapabilityVideo.',
         'exact_mappings': ['legacy_nco:VideoIMAccount'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'AudioIMAccount',
         'name': 'VideoIMAccount',
         'title': 'VideoIMAccount'})

    hasIMCapability: Optional[list[str]] = Field(default=None, title="hasIMCapability", description="""Indicates that an IMAccount has a certain capability.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#DefiningProperty'}},
         'description': 'Indicates that an IMAccount has a certain capability.',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:hasIMCapability'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'hasIMCapability',
         'owner': 'VideoIMAccount',
         'range': 'IMCapability',
         'required': False,
         'slot_uri': 'nco:hasIMCapability',
         'title': 'hasIMCapability'} })
    imAccountType: Optional[str] = Field(default=None, title="imAccountType", description="""Type of the IM account. This may be the name of the service that provides the IM functionality. Examples might include Jabber, ICQ, MSN etc""", json_schema_extra = { "linkml_meta": {'description': 'Type of the IM account. This may be the name of the service '
                        'that provides the IM functionality. Examples might include '
                        'Jabber, ICQ, MSN etc',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:imAccountType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'imAccountType',
         'owner': 'VideoIMAccount',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:imAccountType',
         'title': 'imAccountType'} })
    imID: Optional[list[str]] = Field(default=None, title="imID", description="""Identifier of the IM account. Examples of such identifier might include ICQ UINs, Jabber IDs, Skype names etc.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/08/15/nao#identifier'],
         'description': 'Identifier of the IM account. Examples of such identifier '
                        'might include ICQ UINs, Jabber IDs, Skype names etc.',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:imID'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'imID',
         'owner': 'VideoIMAccount',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:imID',
         'title': 'imID'} })
    imNickname: Optional[list[str]] = Field(default=None, title="imNickname", description="""A nickname attached to a particular IM Account.""", json_schema_extra = { "linkml_meta": {'description': 'A nickname attached to a particular IM Account.',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:imNickname'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'imNickname',
         'owner': 'VideoIMAccount',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:imNickname',
         'title': 'imNickname'} })
    imStatus: Optional[str] = Field(default=None, title="imStatus", description="""Current status of the given IM account. When this property is set, the nco:imStatusType should also always be set. Applications should attempt to parse this property to determine the presence, only falling back to the nco:imStatusType property in the case that this property's value is unrecognised. Values for this property may include 'available', 'offline', 'busy' etc. The exact choice of them is unspecified, although it is recommended to follow the guidance of the Telepathy project when choosing a string identifier http://telepathy.freedesktop.org/spec/Connection_Interface_Simple_Presence.html#description""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#NonDefiningProperty'}},
         'description': 'Current status of the given IM account. When this property is '
                        'set, the nco:imStatusType should also always be set. '
                        'Applications should attempt to parse this property to '
                        'determine the presence, only falling back to the '
                        "nco:imStatusType property in the case that this property's "
                        'value is unrecognised. Values for this property may include '
                        "'available', 'offline', 'busy' etc. The exact choice of them "
                        'is unspecified, although it is recommended to follow the '
                        'guidance of the Telepathy project when choosing a string '
                        'identifier '
                        'http://telepathy.freedesktop.org/spec/Connection_Interface_Simple_Presence.html#description',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:imStatus'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'imStatus',
         'owner': 'VideoIMAccount',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:imStatus',
         'title': 'imStatus'} })
    imStatusMessage: Optional[str] = Field(default=None, title="imStatusMessage", description="""A feature common in most IM systems. A message left by the user for all his/her contacts to see.""", json_schema_extra = { "linkml_meta": {'annotations': {'source_property_type': {'tag': 'source_property_type',
                                                  'value': 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#NonDefiningProperty'}},
         'description': 'A feature common in most IM systems. A message left by the '
                        'user for all his/her contacts to see.',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:imStatusMessage'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'imStatusMessage',
         'owner': 'VideoIMAccount',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:imStatusMessage',
         'title': 'imStatusMessage'} })
    imStatusType: Optional[str] = Field(default=None, title="instant messaging status type", description="""Current status type of the given IM account. When this property is set, the nco:imStatus property should also always be set. Applications should attempt to parse the nco:imStatus property to determine the presence, only falling back to this property in the case that the nco:imStatus property's value is unrecognised.""", json_schema_extra = { "linkml_meta": {'description': 'Current status type of the given IM account. When this '
                        'property is set, the nco:imStatus property should also always '
                        'be set. Applications should attempt to parse the nco:imStatus '
                        'property to determine the presence, only falling back to this '
                        "property in the case that the nco:imStatus property's value "
                        'is unrecognised.',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:imStatusType'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'imStatusType',
         'owner': 'VideoIMAccount',
         'range': 'IMStatusType',
         'required': False,
         'slot_uri': 'nco:imStatusType',
         'title': 'instant messaging status type'} })
    isAccessedBy: Optional[list[str]] = Field(default=None, title="isKnownBy", description="""Indicates the local IMAccount by which this IMAccount is accessed. This does not imply membership of a contact list.""", json_schema_extra = { "linkml_meta": {'description': 'Indicates the local IMAccount by which this IMAccount is '
                        'accessed. This does not imply membership of a contact list.',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:isAccessedBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'isAccessedBy',
         'owner': 'VideoIMAccount',
         'range': 'IMAccount',
         'required': False,
         'slot_uri': 'nco:isAccessedBy',
         'title': 'isKnownBy'} })
    isBlocked: Optional[bool] = Field(default=None, title="isBlocked", description="""Indicates that this IMAccount has been blocked.""", json_schema_extra = { "linkml_meta": {'description': 'Indicates that this IMAccount has been blocked.',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:isBlocked'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'isBlocked',
         'owner': 'VideoIMAccount',
         'range': 'boolean',
         'required': False,
         'slot_uri': 'nco:isBlocked',
         'title': 'isBlocked'} })
    publishesPresenceTo: Optional[list[str]] = Field(default=None, title="publishesPresenceTo", description="""Indicates that this IMAccount publishes its presence information to the other IMAccount.""", json_schema_extra = { "linkml_meta": {'description': 'Indicates that this IMAccount publishes its presence '
                        'information to the other IMAccount.',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:publishesPresenceTo'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'publishesPresenceTo',
         'owner': 'VideoIMAccount',
         'range': 'IMAccount',
         'required': False,
         'slot_uri': 'nco:publishesPresenceTo',
         'title': 'publishesPresenceTo'} })
    requestedPresenceSubscriptionTo: Optional[list[str]] = Field(default=None, title="requestedPresenceSubscriptionTo", description="""Indicates that this IMAccount has requested a subscription to the presence information of the other IMAccount.""", json_schema_extra = { "linkml_meta": {'description': 'Indicates that this IMAccount has requested a subscription to '
                        'the presence information of the other IMAccount.',
         'domain': 'IMAccount',
         'domain_of': ['IMAccount'],
         'exact_mappings': ['legacy_nco:requestedPresenceSubscriptionTo'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'requestedPresenceSubscriptionTo',
         'owner': 'VideoIMAccount',
         'range': 'IMAccount',
         'required': False,
         'slot_uri': 'nco:requestedPresenceSubscriptionTo',
         'title': 'requestedPresenceSubscriptionTo'} })
    contactMediumComment: Optional[list[str]] = Field(default=None, title="contactMediumComment", description="""A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context)""", json_schema_extra = { "linkml_meta": {'deprecated': 'The source marks this term as deprecated.',
         'description': 'A comment about the contact medium. (Deprecated in favor of '
                        'nie:comment or nao:description - based on the context)',
         'domain': 'ContactMedium',
         'domain_of': ['ContactMedium'],
         'exact_mappings': ['legacy_nco:contactMediumComment'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'contactMediumComment',
         'owner': 'VideoIMAccount',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:contactMediumComment',
         'title': 'contactMediumComment'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'VideoIMAccount',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class VoicePhoneNumber(PhoneNumber):
    """
    A telephone number with voice communication capabilities. Class inspired by the TYPE=voice parameter of the TEL property defined in RFC 2426 sec. 3.3.1
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nco:VoicePhoneNumber',
         'description': 'A telephone number with voice communication capabilities. '
                        'Class inspired by the TYPE=voice parameter of the TEL '
                        'property defined in RFC 2426 sec. 3.3.1',
         'exact_mappings': ['legacy_nco:VoicePhoneNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'PhoneNumber',
         'name': 'VoicePhoneNumber',
         'slots': ['voiceMail'],
         'title': 'VoicePhoneNumber'})

    voiceMail: Optional[bool] = Field(default=None, title="voiceMail", description="""Indicates if the given number accepts voice mail. (e.g. there is an answering machine). Inspired by TYPE=msg parameter of the TEL property defined in RFC 2426 sec. 3.3.1""", json_schema_extra = { "linkml_meta": {'description': 'Indicates if the given number accepts voice mail. (e.g. there '
                        'is an answering machine). Inspired by TYPE=msg parameter of '
                        'the TEL property defined in RFC 2426 sec. 3.3.1',
         'domain': 'VoicePhoneNumber',
         'domain_of': ['VoicePhoneNumber'],
         'exact_mappings': ['legacy_nco:voiceMail'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'voiceMail',
         'owner': 'VoicePhoneNumber',
         'range': 'boolean',
         'required': False,
         'slot_uri': 'nco:voiceMail',
         'title': 'voiceMail'} })
    phoneNumber: Optional[str] = Field(default=None, title="phoneNumber", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'PhoneNumber',
         'domain_of': ['PhoneNumber'],
         'exact_mappings': ['legacy_nco:phoneNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'phoneNumber',
         'owner': 'VoicePhoneNumber',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:phoneNumber',
         'title': 'phoneNumber'} })
    contactMediumComment: Optional[list[str]] = Field(default=None, title="contactMediumComment", description="""A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context)""", json_schema_extra = { "linkml_meta": {'deprecated': 'The source marks this term as deprecated.',
         'description': 'A comment about the contact medium. (Deprecated in favor of '
                        'nie:comment or nao:description - based on the context)',
         'domain': 'ContactMedium',
         'domain_of': ['ContactMedium'],
         'exact_mappings': ['legacy_nco:contactMediumComment'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'contactMediumComment',
         'owner': 'VoicePhoneNumber',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:contactMediumComment',
         'title': 'contactMediumComment'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'VoicePhoneNumber',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class CarPhoneNumber(VoicePhoneNumber):
    """
    A car phone number. Inspired by the (TYPE=car) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nco:CarPhoneNumber',
         'description': 'A car phone number. Inspired by the (TYPE=car) parameter of '
                        'the TEL property as defined in RFC 2426 sec  3.3.1.',
         'exact_mappings': ['legacy_nco:CarPhoneNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'VoicePhoneNumber',
         'name': 'CarPhoneNumber',
         'title': 'CarPhoneNumber'})

    voiceMail: Optional[bool] = Field(default=None, title="voiceMail", description="""Indicates if the given number accepts voice mail. (e.g. there is an answering machine). Inspired by TYPE=msg parameter of the TEL property defined in RFC 2426 sec. 3.3.1""", json_schema_extra = { "linkml_meta": {'description': 'Indicates if the given number accepts voice mail. (e.g. there '
                        'is an answering machine). Inspired by TYPE=msg parameter of '
                        'the TEL property defined in RFC 2426 sec. 3.3.1',
         'domain': 'VoicePhoneNumber',
         'domain_of': ['VoicePhoneNumber'],
         'exact_mappings': ['legacy_nco:voiceMail'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'voiceMail',
         'owner': 'CarPhoneNumber',
         'range': 'boolean',
         'required': False,
         'slot_uri': 'nco:voiceMail',
         'title': 'voiceMail'} })
    phoneNumber: Optional[str] = Field(default=None, title="phoneNumber", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'PhoneNumber',
         'domain_of': ['PhoneNumber'],
         'exact_mappings': ['legacy_nco:phoneNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'phoneNumber',
         'owner': 'CarPhoneNumber',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:phoneNumber',
         'title': 'phoneNumber'} })
    contactMediumComment: Optional[list[str]] = Field(default=None, title="contactMediumComment", description="""A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context)""", json_schema_extra = { "linkml_meta": {'deprecated': 'The source marks this term as deprecated.',
         'description': 'A comment about the contact medium. (Deprecated in favor of '
                        'nie:comment or nao:description - based on the context)',
         'domain': 'ContactMedium',
         'domain_of': ['ContactMedium'],
         'exact_mappings': ['legacy_nco:contactMediumComment'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'contactMediumComment',
         'owner': 'CarPhoneNumber',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:contactMediumComment',
         'title': 'contactMediumComment'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'CarPhoneNumber',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class CellPhoneNumber(VoicePhoneNumber, MessagingNumber):
    """
    A cellular phone number. Inspired by the (TYPE=cell) parameter of the TEL property as defined in RFC 2426 sec  3.3.1. Usually a cellular phone can accept voice calls as well as textual messages (SMS), therefore this class has two superclasses.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nco:CellPhoneNumber',
         'description': 'A cellular phone number. Inspired by the (TYPE=cell) '
                        'parameter of the TEL property as defined in RFC 2426 sec  '
                        '3.3.1. Usually a cellular phone can accept voice calls as '
                        'well as textual messages (SMS), therefore this class has two '
                        'superclasses.',
         'exact_mappings': ['legacy_nco:CellPhoneNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'MessagingNumber',
         'mixins': ['VoicePhoneNumber'],
         'name': 'CellPhoneNumber',
         'title': 'CellPhoneNumber'})

    voiceMail: Optional[bool] = Field(default=None, title="voiceMail", description="""Indicates if the given number accepts voice mail. (e.g. there is an answering machine). Inspired by TYPE=msg parameter of the TEL property defined in RFC 2426 sec. 3.3.1""", json_schema_extra = { "linkml_meta": {'description': 'Indicates if the given number accepts voice mail. (e.g. there '
                        'is an answering machine). Inspired by TYPE=msg parameter of '
                        'the TEL property defined in RFC 2426 sec. 3.3.1',
         'domain': 'VoicePhoneNumber',
         'domain_of': ['VoicePhoneNumber'],
         'exact_mappings': ['legacy_nco:voiceMail'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'voiceMail',
         'owner': 'CellPhoneNumber',
         'range': 'boolean',
         'required': False,
         'slot_uri': 'nco:voiceMail',
         'title': 'voiceMail'} })
    phoneNumber: Optional[str] = Field(default=None, title="phoneNumber", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'PhoneNumber',
         'domain_of': ['PhoneNumber'],
         'exact_mappings': ['legacy_nco:phoneNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'phoneNumber',
         'owner': 'CellPhoneNumber',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:phoneNumber',
         'title': 'phoneNumber'} })
    contactMediumComment: Optional[list[str]] = Field(default=None, title="contactMediumComment", description="""A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context)""", json_schema_extra = { "linkml_meta": {'deprecated': 'The source marks this term as deprecated.',
         'description': 'A comment about the contact medium. (Deprecated in favor of '
                        'nie:comment or nao:description - based on the context)',
         'domain': 'ContactMedium',
         'domain_of': ['ContactMedium'],
         'exact_mappings': ['legacy_nco:contactMediumComment'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'contactMediumComment',
         'owner': 'CellPhoneNumber',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:contactMediumComment',
         'title': 'contactMediumComment'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'CellPhoneNumber',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class IsdnNumber(VoicePhoneNumber):
    """
    An ISDN phone number. Inspired by the (TYPE=isdn) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nco:IsdnNumber',
         'description': 'An ISDN phone number. Inspired by the (TYPE=isdn) parameter '
                        'of the TEL property as defined in RFC 2426 sec  3.3.1.',
         'exact_mappings': ['legacy_nco:IsdnNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'VoicePhoneNumber',
         'name': 'IsdnNumber',
         'title': 'IsdnNumber'})

    voiceMail: Optional[bool] = Field(default=None, title="voiceMail", description="""Indicates if the given number accepts voice mail. (e.g. there is an answering machine). Inspired by TYPE=msg parameter of the TEL property defined in RFC 2426 sec. 3.3.1""", json_schema_extra = { "linkml_meta": {'description': 'Indicates if the given number accepts voice mail. (e.g. there '
                        'is an answering machine). Inspired by TYPE=msg parameter of '
                        'the TEL property defined in RFC 2426 sec. 3.3.1',
         'domain': 'VoicePhoneNumber',
         'domain_of': ['VoicePhoneNumber'],
         'exact_mappings': ['legacy_nco:voiceMail'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'voiceMail',
         'owner': 'IsdnNumber',
         'range': 'boolean',
         'required': False,
         'slot_uri': 'nco:voiceMail',
         'title': 'voiceMail'} })
    phoneNumber: Optional[str] = Field(default=None, title="phoneNumber", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'PhoneNumber',
         'domain_of': ['PhoneNumber'],
         'exact_mappings': ['legacy_nco:phoneNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'phoneNumber',
         'owner': 'IsdnNumber',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:phoneNumber',
         'title': 'phoneNumber'} })
    contactMediumComment: Optional[list[str]] = Field(default=None, title="contactMediumComment", description="""A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context)""", json_schema_extra = { "linkml_meta": {'deprecated': 'The source marks this term as deprecated.',
         'description': 'A comment about the contact medium. (Deprecated in favor of '
                        'nie:comment or nao:description - based on the context)',
         'domain': 'ContactMedium',
         'domain_of': ['ContactMedium'],
         'exact_mappings': ['legacy_nco:contactMediumComment'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'contactMediumComment',
         'owner': 'IsdnNumber',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:contactMediumComment',
         'title': 'contactMediumComment'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'IsdnNumber',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class PcsNumber(VoicePhoneNumber):
    """
    Personal Communication Services Number. A class inspired by the TYPE=pcs parameter of the TEL property defined in RFC 2426 sec. 3.3.1
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nco:PcsNumber',
         'description': 'Personal Communication Services Number. A class inspired by '
                        'the TYPE=pcs parameter of the TEL property defined in RFC '
                        '2426 sec. 3.3.1',
         'exact_mappings': ['legacy_nco:PcsNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'VoicePhoneNumber',
         'name': 'PcsNumber',
         'title': 'PcsNumber'})

    voiceMail: Optional[bool] = Field(default=None, title="voiceMail", description="""Indicates if the given number accepts voice mail. (e.g. there is an answering machine). Inspired by TYPE=msg parameter of the TEL property defined in RFC 2426 sec. 3.3.1""", json_schema_extra = { "linkml_meta": {'description': 'Indicates if the given number accepts voice mail. (e.g. there '
                        'is an answering machine). Inspired by TYPE=msg parameter of '
                        'the TEL property defined in RFC 2426 sec. 3.3.1',
         'domain': 'VoicePhoneNumber',
         'domain_of': ['VoicePhoneNumber'],
         'exact_mappings': ['legacy_nco:voiceMail'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'voiceMail',
         'owner': 'PcsNumber',
         'range': 'boolean',
         'required': False,
         'slot_uri': 'nco:voiceMail',
         'title': 'voiceMail'} })
    phoneNumber: Optional[str] = Field(default=None, title="phoneNumber", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'PhoneNumber',
         'domain_of': ['PhoneNumber'],
         'exact_mappings': ['legacy_nco:phoneNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'phoneNumber',
         'owner': 'PcsNumber',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:phoneNumber',
         'title': 'phoneNumber'} })
    contactMediumComment: Optional[list[str]] = Field(default=None, title="contactMediumComment", description="""A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context)""", json_schema_extra = { "linkml_meta": {'deprecated': 'The source marks this term as deprecated.',
         'description': 'A comment about the contact medium. (Deprecated in favor of '
                        'nie:comment or nao:description - based on the context)',
         'domain': 'ContactMedium',
         'domain_of': ['ContactMedium'],
         'exact_mappings': ['legacy_nco:contactMediumComment'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'contactMediumComment',
         'owner': 'PcsNumber',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:contactMediumComment',
         'title': 'contactMediumComment'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'PcsNumber',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class VideoTelephoneNumber(VoicePhoneNumber):
    """
    A Video telephone number. A class inspired by the TYPE=video parameter of the TEL property defined in RFC 2426 sec. 3.3.1
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nco:VideoTelephoneNumber',
         'description': 'A Video telephone number. A class inspired by the TYPE=video '
                        'parameter of the TEL property defined in RFC 2426 sec. 3.3.1',
         'exact_mappings': ['legacy_nco:VideoTelephoneNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'is_a': 'VoicePhoneNumber',
         'name': 'VideoTelephoneNumber',
         'title': 'VideoTelephoneNumber'})

    voiceMail: Optional[bool] = Field(default=None, title="voiceMail", description="""Indicates if the given number accepts voice mail. (e.g. there is an answering machine). Inspired by TYPE=msg parameter of the TEL property defined in RFC 2426 sec. 3.3.1""", json_schema_extra = { "linkml_meta": {'description': 'Indicates if the given number accepts voice mail. (e.g. there '
                        'is an answering machine). Inspired by TYPE=msg parameter of '
                        'the TEL property defined in RFC 2426 sec. 3.3.1',
         'domain': 'VoicePhoneNumber',
         'domain_of': ['VoicePhoneNumber'],
         'exact_mappings': ['legacy_nco:voiceMail'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'voiceMail',
         'owner': 'VideoTelephoneNumber',
         'range': 'boolean',
         'required': False,
         'slot_uri': 'nco:voiceMail',
         'title': 'voiceMail'} })
    phoneNumber: Optional[str] = Field(default=None, title="phoneNumber", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'PhoneNumber',
         'domain_of': ['PhoneNumber'],
         'exact_mappings': ['legacy_nco:phoneNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': False,
         'name': 'phoneNumber',
         'owner': 'VideoTelephoneNumber',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:phoneNumber',
         'title': 'phoneNumber'} })
    contactMediumComment: Optional[list[str]] = Field(default=None, title="contactMediumComment", description="""A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context)""", json_schema_extra = { "linkml_meta": {'deprecated': 'The source marks this term as deprecated.',
         'description': 'A comment about the contact medium. (Deprecated in favor of '
                        'nie:comment or nao:description - based on the context)',
         'domain': 'ContactMedium',
         'domain_of': ['ContactMedium'],
         'exact_mappings': ['legacy_nco:contactMediumComment'],
         'from_schema': 'https://w3id.org/semanticdesktop/nco',
         'multivalued': True,
         'name': 'contactMediumComment',
         'owner': 'VideoTelephoneNumber',
         'range': 'string',
         'required': False,
         'slot_uri': 'nco:contactMediumComment',
         'title': 'contactMediumComment'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'VideoTelephoneNumber',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
Resource.model_rebuild()
ContactGroup.model_rebuild()
ContactList.model_rebuild()
ContactListDataObject.model_rebuild()
ContactMedium.model_rebuild()
EmailAddress.model_rebuild()
Gender.model_rebuild()
IMAccount.model_rebuild()
AudioIMAccount.model_rebuild()
IMCapability.model_rebuild()
IMStatusType.model_rebuild()
PhoneNumber.model_rebuild()
FaxNumber.model_rebuild()
MessagingNumber.model_rebuild()
ModemNumber.model_rebuild()
BbsNumber.model_rebuild()
PagerNumber.model_rebuild()
PostalAddress.model_rebuild()
DomesticDeliveryAddress.model_rebuild()
InternationalDeliveryAddress.model_rebuild()
ParcelDeliveryAddress.model_rebuild()
Role.model_rebuild()
Affiliation.model_rebuild()
Contact.model_rebuild()
OrganizationContact.model_rebuild()
PersonContact.model_rebuild()
VideoIMAccount.model_rebuild()
VoicePhoneNumber.model_rebuild()
CarPhoneNumber.model_rebuild()
CellPhoneNumber.model_rebuild()
IsdnNumber.model_rebuild()
PcsNumber.model_rebuild()
VideoTelephoneNumber.model_rebuild()
