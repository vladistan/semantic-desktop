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
                                     'value': 'sources/v011_nso.trig.in'},
                     'upstream_package': {'tag': 'upstream_package',
                                          'value': 'shared-desktop-ontologies'},
                     'upstream_version': {'tag': 'upstream_version',
                                          'value': '0.11.0-1'}},
     'default_prefix': 'nso',
     'default_range': 'string',
     'description': 'The NSO vocabulary, adapted from its upstream source.',
     'id': 'https://w3id.org/semanticdesktop/nso',
     'imports': ['linkml:types', 'base'],
     'license': 'BSD-style terms of the upstream LICENSE (upstream offers '
                'BSD-style or CC BY-SA 3.0): https://semanticdesktop.link/licence/',
     'metamodel_version': '1.12.0',
     'name': 'nso',
     'prefixes': {'legacy_nso': {'prefix_prefix': 'legacy_nso',
                                 'prefix_reference': 'http://www.semanticdesktop.org/ontologies/2009/11/08/nso#'},
                  'linkml': {'prefix_prefix': 'linkml',
                             'prefix_reference': 'https://w3id.org/linkml/'},
                  'nso': {'prefix_prefix': 'nso',
                          'prefix_reference': 'https://w3id.org/semanticdesktop/nso#'}},
     'see_also': ['https://oscaf.sourceforge.net/nso.html',
                  'https://semanticdesktop.link/original/oscaf/nso.html'],
     'slots': {'sharedWithContact': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                                     'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'},
                                                     'range_term': {'tag': 'range_term',
                                                                    'value': 'https://w3id.org/semanticdesktop/nco#Contact'}},
                                     'description': 'The subject resource is '
                                                    'shared with the object '
                                                    'contact. \n'
                                                    'The resource and its '
                                                    'subresources are transferred '
                                                    'to the receiver.\n'
                                                    'An existing sharedWithContact '
                                                    'relation implies that updates '
                                                    'on the resource should be '
                                                    'transferred to the contact. \n'
                                                    'The contact may ask for '
                                                    'updates actively, then the '
                                                    "sharing party's software "
                                                    'should send a new copy of the '
                                                    'shared resource to the '
                                                    'contact.\n'
                                                    'Domain should be either a '
                                                    'nie:InformationElement or a '
                                                    'pimo:Thing but no DataObject. '
                                                    'This includes ncal:Event '
                                                    'instances and other resources '
                                                    'we find on a desktop.\n'
                                                    'DataObjects are the specific '
                                                    'binary stream where an '
                                                    'Information Element is '
                                                    "stored, and can't be shared "
                                                    'because the recipient will '
                                                    'form a new binary stream to '
                                                    'store the data object. \n'
                                                    'As there is no superclass of '
                                                    'both nie:InformationElement '
                                                    'and pimo:Thing, the domain is '
                                                    'rdfs:Resource. \n'
                                                    'One resource can be shared to '
                                                    'multiple contacts, the '
                                                    'cardinality is 0..n. ',
                                     'exact_mappings': ['legacy_nso:sharedWithContact'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/nso',
                                     'multivalued': True,
                                     'name': 'sharedWithContact',
                                     'range': 'Resource',
                                     'required': False,
                                     'slot_uri': 'nso:sharedWithContact',
                                     'title': 'shared with contact'},
               'sharedWithGroup': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                                   'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'},
                                                   'range_term': {'tag': 'range_term',
                                                                  'value': 'https://w3id.org/semanticdesktop/nco#ContactGroup'}},
                                   'description': 'The subject resource is shared '
                                                  'with all contacts belonging to '
                                                  'the object contact group. \n'
                                                  'The resource and its '
                                                  'subresources are transferred to '
                                                  'the receivers.\n'
                                                  'An existing sharedWithGroup '
                                                  'relation implies that updates '
                                                  'on the resource should be '
                                                  'transferred to the members '
                                                  'belonging to the group. \n'
                                                  'The contact may ask for updates '
                                                  'actively, then the sharing '
                                                  "party's software should send a "
                                                  'new copy of the shared resource '
                                                  'to the contact.\n'
                                                  'Domain should be either a '
                                                  'nie:InformationElement or a '
                                                  'pimo:Thing but no DataObject. '
                                                  'This includes ncal:Event '
                                                  'instances and other resources '
                                                  'we find on a desktop.\n'
                                                  'DataObjects are the specific '
                                                  'binary stream where an '
                                                  'Information Element is stored, '
                                                  "and can't be shared because the "
                                                  'recipient will form a new '
                                                  'binary stream to store the data '
                                                  'object. \n'
                                                  'As there is no superclass of '
                                                  'both nie:InformationElement and '
                                                  'pimo:Thing, the domain is '
                                                  'rdfs:Resource. \n'
                                                  'One resource can be shared to '
                                                  'multiple contact groups, the '
                                                  'cardinality is 0..n. ',
                                   'exact_mappings': ['legacy_nso:sharedWithGroup'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nso',
                                   'multivalued': True,
                                   'name': 'sharedWithGroup',
                                   'range': 'Resource',
                                   'required': False,
                                   'slot_uri': 'nso:sharedWithGroup',
                                   'title': 'shared with group'}},
     'source': 'https://sources.debian.org/data/main/s/shared-desktop-ontologies/0.11.0-1/nso/nso.trig.in',
     'source_file': 'src/semanticdesktop/schema/nso.yaml',
     'title': 'NSO vocabulary',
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


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
Resource.model_rebuild()
