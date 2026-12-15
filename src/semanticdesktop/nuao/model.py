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
                                     'value': 'sources/v011_nuao.trig.in'},
                     'upstream_package': {'tag': 'upstream_package',
                                          'value': 'shared-desktop-ontologies'},
                     'upstream_version': {'tag': 'upstream_version',
                                          'value': '0.11.0-1'}},
     'classes': {'DesktopEvent': {'class_uri': 'nuao:DesktopEvent',
                                  'description': 'A desktop event: activity '
                                                 'performed by an user. A "hook" '
                                                 'class that should be extended by '
                                                 'other ontologies such as desktop '
                                                 'service ontology to specify '
                                                 'which application or service was '
                                                 'involved in the desktop event.',
                                  'exact_mappings': ['legacy_nuao:DesktopEvent'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/nuao',
                                  'is_a': 'Event',
                                  'name': 'DesktopEvent',
                                  'title': 'desktop event'},
                 'Event': {'annotations': {'userVisible': {'tag': 'userVisible',
                                                           'value': 'false'}},
                           'class_uri': 'nuao:Event',
                           'description': 'An event: activity that have a specific '
                                          'start datetime and possibly a duration',
                           'exact_mappings': ['legacy_nuao:Event'],
                           'from_schema': 'https://w3id.org/semanticdesktop/nuao',
                           'is_a': 'Resource',
                           'name': 'Event',
                           'slots': ['duration',
                                     'end',
                                     'initiatingAgent',
                                     'involves',
                                     'start',
                                     'targettedResource'],
                           'title': 'event'},
                 'FocusEvent': {'class_uri': 'nuao:FocusEvent',
                                'description': 'An event which refers to the '
                                               'timespan in which a resource was '
                                               'in the focus of the user.',
                                'exact_mappings': ['legacy_nuao:FocusEvent'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nuao',
                                'is_a': 'DesktopEvent',
                                'name': 'FocusEvent',
                                'title': 'focus event'},
                 'ModificationEvent': {'class_uri': 'nuao:ModificationEvent',
                                       'description': 'An event that lead to '
                                                      'changes of the resource '
                                                      'that are meaningful to the '
                                                      'user',
                                       'exact_mappings': ['legacy_nuao:ModificationEvent'],
                                       'from_schema': 'https://w3id.org/semanticdesktop/nuao',
                                       'is_a': 'DesktopEvent',
                                       'name': 'ModificationEvent',
                                       'title': 'desktop event'},
                 'UsageEvent': {'class_uri': 'nuao:UsageEvent',
                                'description': 'An event of primary or intended '
                                               'use of the resource by the user. '
                                               'Primary or intended use is defined '
                                               'as the use by the consumer of the '
                                               'resource, such as watching a movie '
                                               'or listening to a song. Not to be '
                                               'confused with a low-level read on '
                                               'a file.',
                                'exact_mappings': ['legacy_nuao:UsageEvent'],
                                'from_schema': 'https://w3id.org/semanticdesktop/nuao',
                                'is_a': 'DesktopEvent',
                                'name': 'UsageEvent',
                                'title': 'desktop event'}},
     'default_prefix': 'nuao',
     'default_range': 'string',
     'description': 'The NUAO vocabulary, adapted from its upstream source.',
     'id': 'https://w3id.org/semanticdesktop/nuao',
     'imports': ['linkml:types', 'base'],
     'license': 'BSD-style terms of the upstream LICENSE (upstream offers '
                'BSD-style or CC BY-SA 3.0): https://semanticdesktop.link/licence/',
     'metamodel_version': '1.12.0',
     'name': 'nuao',
     'prefixes': {'legacy_nuao': {'prefix_prefix': 'legacy_nuao',
                                  'prefix_reference': 'http://www.semanticdesktop.org/ontologies/2010/01/25/nuao#'},
                  'linkml': {'prefix_prefix': 'linkml',
                             'prefix_reference': 'https://w3id.org/linkml/'},
                  'nuao': {'prefix_prefix': 'nuao',
                           'prefix_reference': 'https://w3id.org/semanticdesktop/nuao#'}},
     'see_also': ['https://oscaf.sourceforge.net/nuao.html',
                  'https://semanticdesktop.link/original/oscaf/nuao.html'],
     'slots': {'duration': {'deprecated': 'The source marks this term as '
                                          'deprecated.',
                            'description': 'Duration of the event. Deprecated in '
                                           'favor of nuao:end.',
                            'domain': 'Event',
                            'domain_of': ['Event'],
                            'exact_mappings': ['legacy_nuao:duration'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nuao',
                            'multivalued': False,
                            'name': 'duration',
                            'range': 'xsdDuration',
                            'required': False,
                            'slot_uri': 'nuao:duration',
                            'title': 'duration'},
               'end': {'description': 'The time the event finished',
                       'domain': 'Event',
                       'domain_of': ['Event'],
                       'exact_mappings': ['legacy_nuao:end'],
                       'from_schema': 'https://w3id.org/semanticdesktop/nuao',
                       'multivalued': False,
                       'name': 'end',
                       'range': 'datetime',
                       'required': False,
                       'slot_uri': 'nuao:end',
                       'title': 'end time'},
               'eventCount': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                              'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'}},
                              'description': 'The total number of events',
                              'exact_mappings': ['legacy_nuao:eventCount'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nuao',
                              'multivalued': False,
                              'name': 'eventCount',
                              'range': 'integer',
                              'required': False,
                              'slot_uri': 'nuao:eventCount',
                              'title': 'event count'},
               'firstEvent': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                              'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'}},
                              'description': 'The start time of the first event',
                              'exact_mappings': ['legacy_nuao:firstEvent'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nuao',
                              'multivalued': False,
                              'name': 'firstEvent',
                              'range': 'datetime',
                              'required': False,
                              'slot_uri': 'nuao:firstEvent',
                              'title': 'first event'},
               'firstModification': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                                     'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'}},
                                     'description': 'The start time of the first '
                                                    'modification',
                                     'exact_mappings': ['legacy_nuao:firstModification'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/nuao',
                                     'multivalued': False,
                                     'name': 'firstModification',
                                     'range': 'datetime',
                                     'required': False,
                                     'slot_uri': 'nuao:firstModification',
                                     'title': 'first modification event'},
               'firstUsage': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                              'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'}},
                              'description': 'The start time of the first usage',
                              'exact_mappings': ['legacy_nuao:firstUsage'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nuao',
                              'is_a': 'firstEvent',
                              'multivalued': False,
                              'name': 'firstUsage',
                              'range': 'datetime',
                              'required': False,
                              'slot_uri': 'nuao:firstUsage',
                              'title': 'first usage'},
               'initiatingAgent': {'annotations': {'range_term': {'tag': 'range_term',
                                                                  'value': 'https://w3id.org/semanticdesktop/nao#Agent'}},
                                   'description': 'Relates an event to the agent '
                                                  'initiating the event.',
                                   'domain': 'Event',
                                   'domain_of': ['Event'],
                                   'exact_mappings': ['legacy_nuao:initiatingAgent'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/nuao',
                                   'is_a': 'involves',
                                   'multivalued': False,
                                   'name': 'initiatingAgent',
                                   'range': 'Resource',
                                   'required': True,
                                   'slot_uri': 'nuao:initiatingAgent',
                                   'title': 'initiating agent'},
               'involves': {'description': 'Relates an event to the resources that '
                                           'are involved in the event.',
                            'domain': 'Event',
                            'domain_of': ['Event'],
                            'exact_mappings': ['legacy_nuao:involves'],
                            'from_schema': 'https://w3id.org/semanticdesktop/nuao',
                            'multivalued': True,
                            'name': 'involves',
                            'range': 'Resource',
                            'required': False,
                            'slot_uri': 'nuao:involves',
                            'title': 'involves'},
               'lastEvent': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                             'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'}},
                             'description': 'The start time of the last event',
                             'exact_mappings': ['legacy_nuao:lastEvent'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nuao',
                             'multivalued': False,
                             'name': 'lastEvent',
                             'range': 'datetime',
                             'required': False,
                             'slot_uri': 'nuao:lastEvent',
                             'title': 'last event'},
               'lastModification': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                                    'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'}},
                                    'description': 'The start time of the last '
                                                   'modification',
                                    'exact_mappings': ['legacy_nuao:lastModification'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/nuao',
                                    'multivalued': False,
                                    'name': 'lastModification',
                                    'range': 'datetime',
                                    'required': False,
                                    'slot_uri': 'nuao:lastModification',
                                    'title': 'last modification'},
               'lastUsage': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                             'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'}},
                             'description': 'The start time of the last usage',
                             'exact_mappings': ['legacy_nuao:lastUsage'],
                             'from_schema': 'https://w3id.org/semanticdesktop/nuao',
                             'is_a': 'lastEvent',
                             'multivalued': False,
                             'name': 'lastUsage',
                             'range': 'datetime',
                             'required': False,
                             'slot_uri': 'nuao:lastUsage',
                             'title': 'last usage'},
               'modificationCount': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                                     'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'}},
                                     'description': 'The total number of '
                                                    'modifications',
                                     'exact_mappings': ['legacy_nuao:modificationCount'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/nuao',
                                     'multivalued': False,
                                     'name': 'modificationCount',
                                     'range': 'integer',
                                     'required': False,
                                     'slot_uri': 'nuao:modificationCount',
                                     'title': 'modification count'},
               'start': {'description': 'The time of the start of the event',
                         'domain': 'Event',
                         'domain_of': ['Event'],
                         'exact_mappings': ['legacy_nuao:start'],
                         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
                         'multivalued': False,
                         'name': 'start',
                         'range': 'datetime',
                         'required': False,
                         'slot_uri': 'nuao:start',
                         'title': 'start time'},
               'targettedResource': {'annotations': {'range_term': {'tag': 'range_term',
                                                                    'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
                                     'description': 'Relates an event to the '
                                                    'resource that was targetted '
                                                    'in the event.',
                                     'domain': 'Event',
                                     'domain_of': ['Event'],
                                     'exact_mappings': ['legacy_nuao:targettedResource'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/nuao',
                                     'is_a': 'involves',
                                     'multivalued': True,
                                     'name': 'targettedResource',
                                     'range': 'Resource',
                                     'required': True,
                                     'slot_uri': 'nuao:targettedResource',
                                     'title': 'targetted resource'},
               'totalEventDuration': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                                      'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'}},
                                      'description': 'The total duration of all '
                                                     'events',
                                      'exact_mappings': ['legacy_nuao:totalEventDuration'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/nuao',
                                      'multivalued': False,
                                      'name': 'totalEventDuration',
                                      'range': 'xsdDuration',
                                      'required': False,
                                      'slot_uri': 'nuao:totalEventDuration',
                                      'title': 'event count'},
               'totalFocusDuration': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                                      'value': 'http://www.w3.org/2000/01/rdf-schema#UsageEvent'}},
                                      'description': 'The total amount of time a '
                                                     'resource was in focus during '
                                                     'a UsageEvent. This property '
                                                     "should be used to 'compress' "
                                                     'several FocusEvent instances '
                                                     'into the essential '
                                                     'information.',
                                      'exact_mappings': ['legacy_nuao:totalFocusDuration'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/nuao',
                                      'multivalued': False,
                                      'name': 'totalFocusDuration',
                                      'range': 'xsdDuration',
                                      'required': False,
                                      'slot_uri': 'nuao:totalFocusDuration',
                                      'title': 'total focus duration'},
               'totalModificationDuration': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                                             'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'}},
                                             'description': 'The total duration of '
                                                            'all modifications',
                                             'exact_mappings': ['legacy_nuao:totalModificationDuration'],
                                             'from_schema': 'https://w3id.org/semanticdesktop/nuao',
                                             'multivalued': False,
                                             'name': 'totalModificationDuration',
                                             'range': 'xsdDuration',
                                             'required': False,
                                             'slot_uri': 'nuao:totalModificationDuration',
                                             'title': 'modification count'},
               'totalUsageDuration': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                                      'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'}},
                                      'description': 'The total duration of all '
                                                     'usages',
                                      'exact_mappings': ['legacy_nuao:totalUsageDuration'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/nuao',
                                      'is_a': 'totalEventDuration',
                                      'multivalued': False,
                                      'name': 'totalUsageDuration',
                                      'range': 'xsdDuration',
                                      'required': False,
                                      'slot_uri': 'nuao:totalUsageDuration',
                                      'title': 'usage count'},
               'usageCount': {'annotations': {'domain_term': {'tag': 'domain_term',
                                                              'value': 'http://www.w3.org/2000/01/rdf-schema#Resource'}},
                              'description': 'The total number of usages',
                              'exact_mappings': ['legacy_nuao:usageCount'],
                              'from_schema': 'https://w3id.org/semanticdesktop/nuao',
                              'is_a': 'eventCount',
                              'multivalued': False,
                              'name': 'usageCount',
                              'range': 'integer',
                              'required': False,
                              'slot_uri': 'nuao:usageCount',
                              'title': 'usage count'}},
     'source': 'https://sources.debian.org/data/main/s/shared-desktop-ontologies/0.11.0-1/nuao/nuao.trig.in',
     'source_file': 'src/semanticdesktop/schema/nuao.yaml',
     'title': 'NUAO vocabulary',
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


class Event(Resource):
    """
    An event: activity that have a specific start datetime and possibly a duration
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'annotations': {'userVisible': {'tag': 'userVisible', 'value': 'false'}},
         'class_uri': 'nuao:Event',
         'description': 'An event: activity that have a specific start datetime and '
                        'possibly a duration',
         'exact_mappings': ['legacy_nuao:Event'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'is_a': 'Resource',
         'name': 'Event',
         'slots': ['duration',
                   'end',
                   'initiatingAgent',
                   'involves',
                   'start',
                   'targettedResource'],
         'title': 'event'})

    duration: Optional[str] = Field(default=None, title="duration", description="""Duration of the event. Deprecated in favor of nuao:end.""", json_schema_extra = { "linkml_meta": {'deprecated': 'The source marks this term as deprecated.',
         'description': 'Duration of the event. Deprecated in favor of nuao:end.',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:duration'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'multivalued': False,
         'name': 'duration',
         'owner': 'Event',
         'range': 'xsdDuration',
         'required': False,
         'slot_uri': 'nuao:duration',
         'title': 'duration'} })
    end: Optional[datetime ] = Field(default=None, title="end time", description="""The time the event finished""", json_schema_extra = { "linkml_meta": {'description': 'The time the event finished',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:end'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'multivalued': False,
         'name': 'end',
         'owner': 'Event',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nuao:end',
         'title': 'end time'} })
    initiatingAgent: list[str] = Field(default=..., title="initiating agent", description="""Relates an event to the agent initiating the event.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nao#Agent'}},
         'description': 'Relates an event to the agent initiating the event.',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:initiatingAgent'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'is_a': 'involves',
         'multivalued': True,
         'name': 'initiatingAgent',
         'owner': 'Event',
         'range': 'Resource',
         'required': True,
         'slot_uri': 'nuao:initiatingAgent',
         'title': 'initiating agent'} })
    involves: Optional[list[str]] = Field(default=None, title="involves", description="""Relates an event to the resources that are involved in the event.""", json_schema_extra = { "linkml_meta": {'description': 'Relates an event to the resources that are involved in the '
                        'event.',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:involves'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'multivalued': True,
         'name': 'involves',
         'owner': 'Event',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nuao:involves',
         'title': 'involves'} })
    start: Optional[datetime ] = Field(default=None, title="start time", description="""The time of the start of the event""", json_schema_extra = { "linkml_meta": {'description': 'The time of the start of the event',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:start'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'multivalued': False,
         'name': 'start',
         'owner': 'Event',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nuao:start',
         'title': 'start time'} })
    targettedResource: list[str] = Field(default=..., title="targetted resource", description="""Relates an event to the resource that was targetted in the event.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'Relates an event to the resource that was targetted in the '
                        'event.',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:targettedResource'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'is_a': 'involves',
         'multivalued': True,
         'name': 'targettedResource',
         'owner': 'Event',
         'range': 'Resource',
         'required': True,
         'slot_uri': 'nuao:targettedResource',
         'title': 'targetted resource'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Event',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class DesktopEvent(Event):
    """
    A desktop event: activity performed by an user. A \"hook\" class that should be extended by other ontologies such as desktop service ontology to specify which application or service was involved in the desktop event.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nuao:DesktopEvent',
         'description': 'A desktop event: activity performed by an user. A "hook" '
                        'class that should be extended by other ontologies such as '
                        'desktop service ontology to specify which application or '
                        'service was involved in the desktop event.',
         'exact_mappings': ['legacy_nuao:DesktopEvent'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'is_a': 'Event',
         'name': 'DesktopEvent',
         'title': 'desktop event'})

    duration: Optional[str] = Field(default=None, title="duration", description="""Duration of the event. Deprecated in favor of nuao:end.""", json_schema_extra = { "linkml_meta": {'deprecated': 'The source marks this term as deprecated.',
         'description': 'Duration of the event. Deprecated in favor of nuao:end.',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:duration'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'multivalued': False,
         'name': 'duration',
         'owner': 'DesktopEvent',
         'range': 'xsdDuration',
         'required': False,
         'slot_uri': 'nuao:duration',
         'title': 'duration'} })
    end: Optional[datetime ] = Field(default=None, title="end time", description="""The time the event finished""", json_schema_extra = { "linkml_meta": {'description': 'The time the event finished',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:end'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'multivalued': False,
         'name': 'end',
         'owner': 'DesktopEvent',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nuao:end',
         'title': 'end time'} })
    initiatingAgent: list[str] = Field(default=..., title="initiating agent", description="""Relates an event to the agent initiating the event.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nao#Agent'}},
         'description': 'Relates an event to the agent initiating the event.',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:initiatingAgent'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'is_a': 'involves',
         'multivalued': True,
         'name': 'initiatingAgent',
         'owner': 'DesktopEvent',
         'range': 'Resource',
         'required': True,
         'slot_uri': 'nuao:initiatingAgent',
         'title': 'initiating agent'} })
    involves: Optional[list[str]] = Field(default=None, title="involves", description="""Relates an event to the resources that are involved in the event.""", json_schema_extra = { "linkml_meta": {'description': 'Relates an event to the resources that are involved in the '
                        'event.',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:involves'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'multivalued': True,
         'name': 'involves',
         'owner': 'DesktopEvent',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nuao:involves',
         'title': 'involves'} })
    start: Optional[datetime ] = Field(default=None, title="start time", description="""The time of the start of the event""", json_schema_extra = { "linkml_meta": {'description': 'The time of the start of the event',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:start'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'multivalued': False,
         'name': 'start',
         'owner': 'DesktopEvent',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nuao:start',
         'title': 'start time'} })
    targettedResource: list[str] = Field(default=..., title="targetted resource", description="""Relates an event to the resource that was targetted in the event.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'Relates an event to the resource that was targetted in the '
                        'event.',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:targettedResource'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'is_a': 'involves',
         'multivalued': True,
         'name': 'targettedResource',
         'owner': 'DesktopEvent',
         'range': 'Resource',
         'required': True,
         'slot_uri': 'nuao:targettedResource',
         'title': 'targetted resource'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'DesktopEvent',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class FocusEvent(DesktopEvent):
    """
    An event which refers to the timespan in which a resource was in the focus of the user.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nuao:FocusEvent',
         'description': 'An event which refers to the timespan in which a resource was '
                        'in the focus of the user.',
         'exact_mappings': ['legacy_nuao:FocusEvent'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'is_a': 'DesktopEvent',
         'name': 'FocusEvent',
         'title': 'focus event'})

    duration: Optional[str] = Field(default=None, title="duration", description="""Duration of the event. Deprecated in favor of nuao:end.""", json_schema_extra = { "linkml_meta": {'deprecated': 'The source marks this term as deprecated.',
         'description': 'Duration of the event. Deprecated in favor of nuao:end.',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:duration'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'multivalued': False,
         'name': 'duration',
         'owner': 'FocusEvent',
         'range': 'xsdDuration',
         'required': False,
         'slot_uri': 'nuao:duration',
         'title': 'duration'} })
    end: Optional[datetime ] = Field(default=None, title="end time", description="""The time the event finished""", json_schema_extra = { "linkml_meta": {'description': 'The time the event finished',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:end'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'multivalued': False,
         'name': 'end',
         'owner': 'FocusEvent',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nuao:end',
         'title': 'end time'} })
    initiatingAgent: list[str] = Field(default=..., title="initiating agent", description="""Relates an event to the agent initiating the event.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nao#Agent'}},
         'description': 'Relates an event to the agent initiating the event.',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:initiatingAgent'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'is_a': 'involves',
         'multivalued': True,
         'name': 'initiatingAgent',
         'owner': 'FocusEvent',
         'range': 'Resource',
         'required': True,
         'slot_uri': 'nuao:initiatingAgent',
         'title': 'initiating agent'} })
    involves: Optional[list[str]] = Field(default=None, title="involves", description="""Relates an event to the resources that are involved in the event.""", json_schema_extra = { "linkml_meta": {'description': 'Relates an event to the resources that are involved in the '
                        'event.',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:involves'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'multivalued': True,
         'name': 'involves',
         'owner': 'FocusEvent',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nuao:involves',
         'title': 'involves'} })
    start: Optional[datetime ] = Field(default=None, title="start time", description="""The time of the start of the event""", json_schema_extra = { "linkml_meta": {'description': 'The time of the start of the event',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:start'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'multivalued': False,
         'name': 'start',
         'owner': 'FocusEvent',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nuao:start',
         'title': 'start time'} })
    targettedResource: list[str] = Field(default=..., title="targetted resource", description="""Relates an event to the resource that was targetted in the event.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'Relates an event to the resource that was targetted in the '
                        'event.',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:targettedResource'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'is_a': 'involves',
         'multivalued': True,
         'name': 'targettedResource',
         'owner': 'FocusEvent',
         'range': 'Resource',
         'required': True,
         'slot_uri': 'nuao:targettedResource',
         'title': 'targetted resource'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'FocusEvent',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class ModificationEvent(DesktopEvent):
    """
    An event that lead to changes of the resource that are meaningful to the user
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nuao:ModificationEvent',
         'description': 'An event that lead to changes of the resource that are '
                        'meaningful to the user',
         'exact_mappings': ['legacy_nuao:ModificationEvent'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'is_a': 'DesktopEvent',
         'name': 'ModificationEvent',
         'title': 'desktop event'})

    duration: Optional[str] = Field(default=None, title="duration", description="""Duration of the event. Deprecated in favor of nuao:end.""", json_schema_extra = { "linkml_meta": {'deprecated': 'The source marks this term as deprecated.',
         'description': 'Duration of the event. Deprecated in favor of nuao:end.',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:duration'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'multivalued': False,
         'name': 'duration',
         'owner': 'ModificationEvent',
         'range': 'xsdDuration',
         'required': False,
         'slot_uri': 'nuao:duration',
         'title': 'duration'} })
    end: Optional[datetime ] = Field(default=None, title="end time", description="""The time the event finished""", json_schema_extra = { "linkml_meta": {'description': 'The time the event finished',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:end'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'multivalued': False,
         'name': 'end',
         'owner': 'ModificationEvent',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nuao:end',
         'title': 'end time'} })
    initiatingAgent: list[str] = Field(default=..., title="initiating agent", description="""Relates an event to the agent initiating the event.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nao#Agent'}},
         'description': 'Relates an event to the agent initiating the event.',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:initiatingAgent'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'is_a': 'involves',
         'multivalued': True,
         'name': 'initiatingAgent',
         'owner': 'ModificationEvent',
         'range': 'Resource',
         'required': True,
         'slot_uri': 'nuao:initiatingAgent',
         'title': 'initiating agent'} })
    involves: Optional[list[str]] = Field(default=None, title="involves", description="""Relates an event to the resources that are involved in the event.""", json_schema_extra = { "linkml_meta": {'description': 'Relates an event to the resources that are involved in the '
                        'event.',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:involves'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'multivalued': True,
         'name': 'involves',
         'owner': 'ModificationEvent',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nuao:involves',
         'title': 'involves'} })
    start: Optional[datetime ] = Field(default=None, title="start time", description="""The time of the start of the event""", json_schema_extra = { "linkml_meta": {'description': 'The time of the start of the event',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:start'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'multivalued': False,
         'name': 'start',
         'owner': 'ModificationEvent',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nuao:start',
         'title': 'start time'} })
    targettedResource: list[str] = Field(default=..., title="targetted resource", description="""Relates an event to the resource that was targetted in the event.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'Relates an event to the resource that was targetted in the '
                        'event.',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:targettedResource'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'is_a': 'involves',
         'multivalued': True,
         'name': 'targettedResource',
         'owner': 'ModificationEvent',
         'range': 'Resource',
         'required': True,
         'slot_uri': 'nuao:targettedResource',
         'title': 'targetted resource'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'ModificationEvent',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class UsageEvent(DesktopEvent):
    """
    An event of primary or intended use of the resource by the user. Primary or intended use is defined as the use by the consumer of the resource, such as watching a movie or listening to a song. Not to be confused with a low-level read on a file.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nuao:UsageEvent',
         'description': 'An event of primary or intended use of the resource by the '
                        'user. Primary or intended use is defined as the use by the '
                        'consumer of the resource, such as watching a movie or '
                        'listening to a song. Not to be confused with a low-level read '
                        'on a file.',
         'exact_mappings': ['legacy_nuao:UsageEvent'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'is_a': 'DesktopEvent',
         'name': 'UsageEvent',
         'title': 'desktop event'})

    duration: Optional[str] = Field(default=None, title="duration", description="""Duration of the event. Deprecated in favor of nuao:end.""", json_schema_extra = { "linkml_meta": {'deprecated': 'The source marks this term as deprecated.',
         'description': 'Duration of the event. Deprecated in favor of nuao:end.',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:duration'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'multivalued': False,
         'name': 'duration',
         'owner': 'UsageEvent',
         'range': 'xsdDuration',
         'required': False,
         'slot_uri': 'nuao:duration',
         'title': 'duration'} })
    end: Optional[datetime ] = Field(default=None, title="end time", description="""The time the event finished""", json_schema_extra = { "linkml_meta": {'description': 'The time the event finished',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:end'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'multivalued': False,
         'name': 'end',
         'owner': 'UsageEvent',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nuao:end',
         'title': 'end time'} })
    initiatingAgent: list[str] = Field(default=..., title="initiating agent", description="""Relates an event to the agent initiating the event.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nao#Agent'}},
         'description': 'Relates an event to the agent initiating the event.',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:initiatingAgent'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'is_a': 'involves',
         'multivalued': True,
         'name': 'initiatingAgent',
         'owner': 'UsageEvent',
         'range': 'Resource',
         'required': True,
         'slot_uri': 'nuao:initiatingAgent',
         'title': 'initiating agent'} })
    involves: Optional[list[str]] = Field(default=None, title="involves", description="""Relates an event to the resources that are involved in the event.""", json_schema_extra = { "linkml_meta": {'description': 'Relates an event to the resources that are involved in the '
                        'event.',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:involves'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'multivalued': True,
         'name': 'involves',
         'owner': 'UsageEvent',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'nuao:involves',
         'title': 'involves'} })
    start: Optional[datetime ] = Field(default=None, title="start time", description="""The time of the start of the event""", json_schema_extra = { "linkml_meta": {'description': 'The time of the start of the event',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:start'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'multivalued': False,
         'name': 'start',
         'owner': 'UsageEvent',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'nuao:start',
         'title': 'start time'} })
    targettedResource: list[str] = Field(default=..., title="targetted resource", description="""Relates an event to the resource that was targetted in the event.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/nie#InformationElement'}},
         'description': 'Relates an event to the resource that was targetted in the '
                        'event.',
         'domain': 'Event',
         'domain_of': ['Event'],
         'exact_mappings': ['legacy_nuao:targettedResource'],
         'from_schema': 'https://w3id.org/semanticdesktop/nuao',
         'is_a': 'involves',
         'multivalued': True,
         'name': 'targettedResource',
         'owner': 'UsageEvent',
         'range': 'Resource',
         'required': True,
         'slot_uri': 'nuao:targettedResource',
         'title': 'targetted resource'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'UsageEvent',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
Resource.model_rebuild()
Event.model_rebuild()
DesktopEvent.model_rebuild()
FocusEvent.model_rebuild()
ModificationEvent.model_rebuild()
UsageEvent.model_rebuild()
