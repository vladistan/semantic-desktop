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
                                     'value': 'sources/v011_tmo.trig.in'},
                     'upstream_package': {'tag': 'upstream_package',
                                          'value': 'shared-desktop-ontologies'},
                     'upstream_version': {'tag': 'upstream_version',
                                          'value': '0.11.0-1'}},
     'classes': {'AbilityCarrier': {'annotations': {'role': {'tag': 'role',
                                                             'value': 'abstract'}},
                                    'class_uri': 'tmo:AbilityCarrier',
                                    'description': 'AbilityCarrier is an abstract '
                                                   'class which circumferences all '
                                                   'entities which can take action '
                                                   'or which are somehow involved '
                                                   'in tasks.\n'
                                                   'This is in other task '
                                                   'conceptualizations rather '
                                                   'named "actor". But here it is '
                                                   'named AbilityCarrier because '
                                                   'it is not neccessarily '
                                                   '"active".\n'
                                                   '\n'
                                                   'The execution of a task relies '
                                                   'on certain abilities. The '
                                                   'abstract concept of\n'
                                                   'Abilitiy_Carriers '
                                                   'circumference all those more '
                                                   'concrete concepts\n'
                                                   'of which one can think of '
                                                   'while working on tasks. Using '
                                                   'this abstract\n'
                                                   'class enables to substitute '
                                                   "such Ability Carrier's in the "
                                                   'process of\n'
                                                   'generating patterns from task '
                                                   'instances and vice versa in '
                                                   'the process of\n'
                                                   'instantiating task instances '
                                                   'from patterns without '
                                                   'violating the schema.\n'
                                                   'With this attribute, a series '
                                                   'of ability carrying entities '
                                                   '(Person, Role,\n'
                                                   'Skill, OrganizationalUnit, '
                                                   'InformalDescribedAbility)\n'
                                                   'and the role of involvement '
                                                   '(required, request, used) is '
                                                   'enabled. The role\n'
                                                   'hereby allows specifying how '
                                                   'the ability carrying entity is '
                                                   'or was\n'
                                                   'involved.',
                                    'exact_mappings': ['legacy_tmo:AbilityCarrier'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                    'is_a': 'Resource',
                                    'name': 'AbilityCarrier',
                                    'title': 'AbilityCarrier'},
                 'AbilityCarrierInvolvement': {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#Association'],
                                               'class_uri': 'tmo:AbilityCarrierInvolvement',
                                               'description': 'The class '
                                                              'AbilityCarrier_Involvement '
                                                              'ties together an '
                                                              'AbilityCarrier with '
                                                              'an '
                                                              'AbilityCarrier_Role. '
                                                              'This is a role '
                                                              'based modelling '
                                                              'approach. An n-ary '
                                                              'relation is '
                                                              'realized.',
                                               'exact_mappings': ['legacy_tmo:AbilityCarrierInvolvement'],
                                               'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                               'is_a': 'Resource',
                                               'name': 'AbilityCarrierInvolvement',
                                               'slots': ['abilityCarrier',
                                                         'abilityCarrierRole',
                                                         'abilityCarrierTask'],
                                               'title': 'AbilityCarrierInvolvement'},
                 'AbilityCarrierRole': {'class_uri': 'tmo:AbilityCarrierRole',
                                        'description': 'Examples instances  of '
                                                       'AbilityCarrirRoles are '
                                                       'e.g. "requested", '
                                                       '"required" and "used" '
                                                       'which further specify the '
                                                       'type a person was involved '
                                                       'in.',
                                        'exact_mappings': ['legacy_tmo:AbilityCarrierRole'],
                                        'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                        'is_a': 'StateTypeRole',
                                        'name': 'AbilityCarrierRole',
                                        'title': 'AbilityCarrierRole'},
                 'AgentAbilityCarrier': {'annotations': {'role': {'tag': 'role',
                                                                  'value': 'abstract'}},
                                         'class_uri': 'tmo:AgentAbilityCarrier',
                                         'description': 'The source gives no '
                                                        'description.',
                                         'exact_mappings': ['legacy_tmo:AgentAbilityCarrier'],
                                         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                         'is_a': 'AbilityCarrier',
                                         'name': 'AgentAbilityCarrier',
                                         'title': 'AgentAbilityCarrier'},
                 'AssociationDependency': {'class_uri': 'tmo:AssociationDependency',
                                           'description': 'The source gives no '
                                                          'description.',
                                           'exact_mappings': ['legacy_tmo:AssociationDependency'],
                                           'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                           'is_a': 'UndirectedDependency',
                                           'name': 'AssociationDependency',
                                           'title': 'AssociationDependency'},
                 'Attachment': {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#Association'],
                                'class_uri': 'tmo:Attachment',
                                'description': 'By means of attachments, '
                                               'references to other resources can '
                                               'be established. Resources are '
                                               'information objects. Every Thing, '
                                               'which can be referenced, on the '
                                               'SSD is an information object. In '
                                               'contrast to the usual SSD '
                                               'references/associations, here '
                                               'additionally information can be '
                                               'specified. Further metadata about '
                                               'the role an attachment plays can '
                                               'be stated by means of instances of '
                                               'AttachmentRole. It can be '
                                               'expressed what the Role of '
                                               'attachment is e.g., regarding '
                                               '"desired/requested" or "required" '
                                               'or "potentially useful / somehow '
                                               'related" or '
                                               '"used/produced/achieved". The '
                                               'reference property models the '
                                               'actual link to the attached piece '
                                               'of information.',
                                'exact_mappings': ['legacy_tmo:Attachment'],
                                'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                'is_a': 'Resource',
                                'name': 'Attachment',
                                'slots': ['attachmentReference',
                                          'attachmentRole',
                                          'attachmentTask',
                                          'createdBy'],
                                'title': 'Attachment'},
                 'AttachmentRole': {'class_uri': 'tmo:AttachmentRole',
                                    'description': 'AttachmentRoles further '
                                                   'specify the type of how an '
                                                   'attachment relates to a task. '
                                                   'Example instances  of '
                                                   'AttachmentRoles are e.g. '
                                                   '"desired_request", "required" '
                                                   'and "used".',
                                    'exact_mappings': ['legacy_tmo:AttachmentRole'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                    'is_a': 'StateTypeRole',
                                    'name': 'AttachmentRole',
                                    'title': 'AttachmentRole'},
                 'Delegability': {'class_uri': 'tmo:Delegability',
                                  'description': 'The source gives no description.',
                                  'exact_mappings': ['legacy_tmo:Delegability'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                  'is_a': 'StateTypeRole',
                                  'name': 'Delegability',
                                  'title': 'Delegability'},
                 'Importance': {'class_uri': 'tmo:Importance',
                                'description': 'The source gives no description.',
                                'exact_mappings': ['legacy_tmo:Importance'],
                                'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                'is_a': 'StateTypeRole',
                                'name': 'Importance',
                                'title': 'Importance'},
                 'Interdependence': {'class_uri': 'tmo:Interdependence',
                                     'description': 'The source gives no '
                                                    'description.',
                                     'exact_mappings': ['legacy_tmo:Interdependence'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                     'is_a': 'UndirectedDependency',
                                     'name': 'Interdependence',
                                     'title': 'Interdependence'},
                 'PersonInvolvement': {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#Association'],
                                       'class_uri': 'tmo:PersonInvolvement',
                                       'description': 'PersonInvolvement  realizes '
                                                      'n-ary associations to '
                                                      'Persons which are realtedd '
                                                      'to an task. The involvement '
                                                      'is further characterized by '
                                                      'an PersonTaskRole.',
                                       'exact_mappings': ['legacy_tmo:PersonInvolvement'],
                                       'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                       'is_a': 'Resource',
                                       'name': 'PersonInvolvement',
                                       'slots': ['involvedPerson',
                                                 'involvedPersonRole',
                                                 'involvedPersonTask'],
                                       'title': 'PersonInvolvement'},
                 'PersonInvolvementRole': {'class_uri': 'tmo:PersonInvolvementRole',
                                           'description': 'They further specify '
                                                          'the type a person was '
                                                          'related to an task.\n'
                                                          'Examples instances  of '
                                                          'AttachmentRoles are '
                                                          'e.g.',
                                           'exact_mappings': ['legacy_tmo:PersonInvolvementRole'],
                                           'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                           'is_a': 'StateTypeRole',
                                           'name': 'PersonInvolvementRole',
                                           'title': 'PersonInvolvementRole'},
                 'PredecessorDependency': {'class_uri': 'tmo:PredecessorDependency',
                                           'description': 'In a  '
                                                          'PredecessorDependency '
                                                          'the dependencyMemberA '
                                                          'is the task which is to '
                                                          'be executed before '
                                                          'dependencyMemberB.',
                                           'exact_mappings': ['legacy_tmo:PredecessorDependency'],
                                           'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                           'is_a': 'PredecessorSuccessorDependency',
                                           'name': 'PredecessorDependency',
                                           'title': 'PredecessorDependency'},
                 'PredecessorSuccessorDependency': {'annotations': {'role': {'tag': 'role',
                                                                             'value': 'abstract'}},
                                                    'class_uri': 'tmo:PredecessorSuccessorDependency',
                                                    'description': 'The '
                                                                   'PredecessorSuccessorDependency '
                                                                   'enables a '
                                                                   'directed '
                                                                   'relation '
                                                                   'between task. '
                                                                   'By means of '
                                                                   'the concrete '
                                                                   'sublcasses one '
                                                                   'can further '
                                                                   'distinguish '
                                                                   'from which '
                                                                   'point of view '
                                                                   'this relation '
                                                                   'is created.',
                                                    'exact_mappings': ['legacy_tmo:PredecessorSuccessorDependency'],
                                                    'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                                    'is_a': 'TaskDependency',
                                                    'name': 'PredecessorSuccessorDependency',
                                                    'title': 'PredecessorSuccessorDependency'},
                 'Priority': {'class_uri': 'tmo:Priority',
                              'description': 'The source gives no description.',
                              'exact_mappings': ['legacy_tmo:Priority'],
                              'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                              'is_a': 'StateTypeRole',
                              'name': 'Priority',
                              'title': 'Priority'},
                 'Role': {'class_uri': 'tmo:Role',
                          'description': 'examples: Architect, Developer, ...',
                          'exact_mappings': ['legacy_tmo:Role'],
                          'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                          'is_a': 'AbilityCarrier',
                          'name': 'Role',
                          'title': 'Role'},
                 'SimilarityDependence': {'class_uri': 'tmo:SimilarityDependence',
                                          'description': 'The source gives no '
                                                         'description.',
                                          'exact_mappings': ['legacy_tmo:SimilarityDependence'],
                                          'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                          'is_a': 'UndirectedDependency',
                                          'name': 'SimilarityDependence',
                                          'title': 'SimilarityDependence'},
                 'Skill': {'class_uri': 'tmo:Skill',
                           'description': 'examples are e.g. technologies like '
                                          'Java, XML,  ...',
                           'exact_mappings': ['legacy_tmo:Skill'],
                           'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                           'is_a': 'AbilityCarrier',
                           'name': 'Skill',
                           'title': 'Skill'},
                 'StateTypeRole': {'class_uri': 'tmo:StateTypeRole',
                                   'description': 'StateTypeRole is an abstract '
                                                  'class which subsumes various '
                                                  'other classes which represent '
                                                  '"states" or roles e.g. in role '
                                                  'based modelling '
                                                  'conpetualisations.',
                                   'exact_mappings': ['legacy_tmo:StateTypeRole'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                   'is_a': 'Resource',
                                   'name': 'StateTypeRole',
                                   'title': 'StateTypeRole'},
                 'SuccessorDependency': {'class_uri': 'tmo:SuccessorDependency',
                                         'description': 'In a SuccessorrDependency '
                                                        'the dependencyMemberA is '
                                                        'the task which is to be '
                                                        'executed after '
                                                        'dependencyMemberB.',
                                         'exact_mappings': ['legacy_tmo:SuccessorDependency'],
                                         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                         'is_a': 'PredecessorSuccessorDependency',
                                         'name': 'SuccessorDependency',
                                         'title': 'SuccessorDependency'},
                 'SuperSubTaskDependency': {'class_uri': 'tmo:SuperSubTaskDependency',
                                            'description': 'By means of the '
                                                           'SuperSubTaskDependency '
                                                           'one can further '
                                                           'describe the '
                                                           'subtask-supertask '
                                                           'relation .e.g by an '
                                                           'descriptin. This '
                                                           'enables an n-ary '
                                                           'relation between '
                                                           'subtask and supertask.',
                                            'exact_mappings': ['legacy_tmo:SuperSubTaskDependency'],
                                            'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                            'is_a': 'TaskDependency',
                                            'name': 'SuperSubTaskDependency',
                                            'title': 'SuperSubTaskDependency'},
                 'Task': {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#Task'],
                          'class_uri': 'tmo:Task',
                          'description': 'The tmo:task is the central entitiey of '
                                         'the tmo. Task can range from vague '
                                         'things to be possibly done in e distant '
                                         'future to concrete things to be done in '
                                         'a precise forseeable manner. It is not '
                                         'unrealisitc to assume that knowledge '
                                         'worker have hundred or more tasks a day.',
                          'exact_mappings': ['legacy_tmo:Task'],
                          'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                          'is_a': 'Resource',
                          'name': 'Task',
                          'slots': ['abilityCarrierInvolvement',
                                    'actualCompletion',
                                    'actualEndTime',
                                    'actualStartTime',
                                    'attachment',
                                    'contextThread',
                                    'delegability',
                                    'dependency',
                                    'dueDate',
                                    'importance',
                                    'indexPosition',
                                    'involvedPersons',
                                    'lastReviewDate',
                                    'logEntry',
                                    'nextReviewIntervall',
                                    'priority',
                                    'subTask',
                                    'subTaskOrdering',
                                    'superTask',
                                    'targetCompletion',
                                    'targetEndTime',
                                    'targetStartTime',
                                    'taskDescription',
                                    'taskGoal',
                                    'taskId',
                                    'taskName',
                                    'taskPrivacyState',
                                    'taskReference',
                                    'taskSource',
                                    'taskState',
                                    'taskTransmission',
                                    'urgency'],
                          'title': 'Task'},
                 'TaskContainer': {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#Collection'],
                                   'class_uri': 'tmo:TaskContainer',
                                   'description': 'The source gives no '
                                                  'description.',
                                   'exact_mappings': ['legacy_tmo:TaskContainer'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                   'is_a': 'Resource',
                                   'name': 'TaskContainer',
                                   'slots': ['containsTask'],
                                   'title': 'TaskContainer'},
                 'TaskDependency': {'annotations': {'role': {'tag': 'role',
                                                             'value': 'abstract'}},
                                    'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#Association'],
                                    'class_uri': 'tmo:TaskDependency',
                                    'description': 'Between the tasks, further '
                                                   'dependencies may exist. These '
                                                   'dependencies allow for a graph '
                                                   'network structure. For ease of '
                                                   'use, dependencies should not '
                                                   'be too frequent, otherwise the '
                                                   'primarily character of a '
                                                   'hierarchy would be diminished '
                                                   'and a consequent graph '
                                                   'representation would become '
                                                   'considerable. However, such a '
                                                   'graph representation has other '
                                                   'drawbacks, the user is likely '
                                                   'to loose oversight, tree '
                                                   'structures are more helpful in '
                                                   'structuring the work.\n'
                                                   '\n'
                                                   'A dependency relation is '
                                                   'characterized by the type of '
                                                   'the relation and by an '
                                                   'additional description. There '
                                                   'are different possibilities '
                                                   'for dependency relations '
                                                   'between tasks.',
                                    'exact_mappings': ['legacy_tmo:TaskDependency'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                    'is_a': 'Resource',
                                    'name': 'TaskDependency',
                                    'slots': ['dependencyDescription',
                                              'dependencyMemberA',
                                              'dependencyMemberB',
                                              'dependencyOrderNumber'],
                                    'title': 'TaskDependency'},
                 'TaskPrivacyState': {'class_uri': 'tmo:TaskPrivacyState',
                                      'description': 'Privacy Status serves for '
                                                     'the separation between a '
                                                     'professional and a private '
                                                     'purpose of a task. This '
                                                     'attribute provides with the '
                                                     'values '
                                                     '"professional/private" a '
                                                     'high-level separation of '
                                                     'privacy in terms of setting '
                                                     'distribution and access\n'
                                                     'rights to other users for '
                                                     'the task.\n'
                                                     'This separation may arise as '
                                                     'a general Nepomuk issue and '
                                                     'may therefore be handled in '
                                                     'conjunction with a privacy '
                                                     'preserving SSD architecture.',
                                      'exact_mappings': ['legacy_tmo:TaskPrivacyState'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                      'is_a': 'StateTypeRole',
                                      'name': 'TaskPrivacyState',
                                      'title': 'TaskPrivacyState'},
                 'TaskState': {'class_uri': 'tmo:TaskState',
                               'description': 'The task state property allows '
                                              'tracking a task during its '
                                              'lifecycle. Initially the state is '
                                              'just "created". \n'
                                              'The TaskState class was modeled so '
                                              'that for each state can be set '
                                              'which the typical prior and '
                                              'posterior states are. This has the '
                                              'advantage that e.g. a UI can '
                                              'retrieve the allowed states at '
                                              'runtime from the ontology; rather '
                                              'can having this potentially '
                                              'changing knowledge hard coded. But '
                                              'the prior and posterior states are '
                                              'only defaults; the human user is '
                                              'always free to change the state.',
                               'exact_mappings': ['legacy_tmo:TaskState'],
                               'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                               'is_a': 'StateTypeRole',
                               'name': 'TaskState',
                               'slots': ['taskStateChangesFrom',
                                         'taskStateChangesTo'],
                               'title': 'TaskState'},
                 'TaskTransmission': {'class_uri': 'tmo:TaskTransmission',
                                      'description': 'On the SSD, tasks are not '
                                                     'restricted to one person and '
                                                     'may cross from\n'
                                                     'the PTM of one person to the '
                                                     'PTM of another. With '
                                                     'transmission, we\n'
                                                     'refer to the process of '
                                                     'sending a task – from one '
                                                     'person (sender) to one\n'
                                                     'or more other persons '
                                                     '(receiver(s)) (see Section '
                                                     '5.2.1.3 Task\n'
                                                     'Transmission). Task '
                                                     'delegation and task transfer '
                                                     'are two special kinds of\n'
                                                     'task transmission which are '
                                                     'described at the end of this '
                                                     'section. In\n'
                                                     'addition, the collaborative '
                                                     'task is realized by task '
                                                     'transmission.\n'
                                                     'For the process of sending a '
                                                     'task, some information is '
                                                     'required. This\n'
                                                     'information is also modelled '
                                                     'in the task ontology. This '
                                                     'information is still\n'
                                                     'useful after the process of '
                                                     'sending a task was '
                                                     'completed. Task Delegation '
                                                     'is a process where the '
                                                     'sender of the task restricts '
                                                     'the\n'
                                                     'access rights of the '
                                                     'receiver. This includes the '
                                                     'right to distribute further\n'
                                                     'this task and additionally '
                                                     'the obligation to give '
                                                     'feedback to the sender.\n'
                                                     'The person that receives a '
                                                     'task by delegation usually '
                                                     'has not the full\n'
                                                     'control about the task. The '
                                                     'attributes described in the '
                                                     'following section\n'
                                                     'have the purpose to enable '
                                                     'such "access rights". The '
                                                     'receiver will also\n'
                                                     'probably have obligations '
                                                     'regarding what to report to '
                                                     'whom at which\n'
                                                     'time.\n'
                                                     'In contrast, the simplest '
                                                     'case is that all rights are '
                                                     'granted to the receiver\n'
                                                     'and there is no feedback '
                                                     'desired by the sender. What '
                                                     'to do with the task\n'
                                                     'may be apparent by the '
                                                     'organization context, or it '
                                                     'may be left to the\n'
                                                     'receiver. This is like '
                                                     'sending an email – but with '
                                                     'the advantage that the\n'
                                                     'information is transferred '
                                                     'in the "task space" of the '
                                                     'participating persons.',
                                      'exact_mappings': ['legacy_tmo:TaskTransmission'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                      'is_a': 'Resource',
                                      'name': 'TaskTransmission',
                                      'slots': ['receiveDateTime',
                                                'sendDateTime',
                                                'transmissionFrom',
                                                'transmissionState',
                                                'transmissionTask',
                                                'transmissionTo',
                                                'transmissionType'],
                                      'title': 'TaskTransmission'},
                 'TransmissionState': {'class_uri': 'tmo:TransmissionState',
                                       'description': 'States a task can go '
                                                      'through during transmission '
                                                      'of an task.',
                                       'exact_mappings': ['legacy_tmo:TransmissionState'],
                                       'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                       'is_a': 'StateTypeRole',
                                       'name': 'TransmissionState',
                                       'slots': ['transmissionStateChangesFrom',
                                                 'transmissionStateChangesTo'],
                                       'title': 'TransmissionState'},
                 'TransmissionType': {'class_uri': 'tmo:TransmissionType',
                                      'description': 'By means of the '
                                                     'TransmissionType one can '
                                                     'distinguish several '
                                                     'different types which might '
                                                     'imply a different business '
                                                     'logic. e.g. delegation can '
                                                     'mean that the results of the '
                                                     'task fulfillment care to be '
                                                     'reported back to the sender '
                                                     'of the task.',
                                      'exact_mappings': ['legacy_tmo:TransmissionType'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                      'is_a': 'StateTypeRole',
                                      'name': 'TransmissionType',
                                      'title': 'TransmissionType'},
                 'UndirectedDependency': {'class_uri': 'tmo:UndirectedDependency',
                                          'description': 'A symmetric relations '
                                                         'between task.',
                                          'exact_mappings': ['legacy_tmo:UndirectedDependency'],
                                          'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                          'is_a': 'TaskDependency',
                                          'name': 'UndirectedDependency',
                                          'title': 'UndirectedDependency'},
                 'Urgency': {'class_uri': 'tmo:Urgency',
                             'description': 'The source gives no description.',
                             'exact_mappings': ['legacy_tmo:Urgency'],
                             'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                             'is_a': 'StateTypeRole',
                             'name': 'Urgency',
                             'title': 'Urgency'}},
     'default_prefix': 'tmo',
     'default_range': 'string',
     'description': 'The TMO vocabulary, adapted from its upstream source.',
     'enums': {'AbilityCarrierRoleEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                           'value': 'https://w3id.org/semanticdesktop/tmo#AbilityCarrierRole'}},
                                          'description': 'Individuals of the class '
                                                         'AbilityCarrierRole.',
                                          'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                          'name': 'AbilityCarrierRoleEnum',
                                          'permissible_values': {'TMO_Instance_AbilityCarrierRole_Requested': {'description': 'The '
                                                                                                                              'source '
                                                                                                                              'gives '
                                                                                                                              'no '
                                                                                                                              'description.',
                                                                                                               'exact_mappings': ['legacy_tmo:TMO_Instance_AbilityCarrierRole_Requested'],
                                                                                                               'meaning': 'tmo:TMO_Instance_AbilityCarrierRole_Requested',
                                                                                                               'text': 'TMO_Instance_AbilityCarrierRole_Requested',
                                                                                                               'title': 'TMO_Instance_AbilityCarrierRole_Requested'},
                                                                 'TMO_Instance_AbilityCarrierRole_Required': {'description': 'The '
                                                                                                                             'source '
                                                                                                                             'gives '
                                                                                                                             'no '
                                                                                                                             'description.',
                                                                                                              'exact_mappings': ['legacy_tmo:TMO_Instance_AbilityCarrierRole_Required'],
                                                                                                              'meaning': 'tmo:TMO_Instance_AbilityCarrierRole_Required',
                                                                                                              'text': 'TMO_Instance_AbilityCarrierRole_Required',
                                                                                                              'title': 'TMO_Instance_AbilityCarrierRole_Required'},
                                                                 'TMO_Instance_AbilityCarrierRole_Used': {'description': 'The '
                                                                                                                         'source '
                                                                                                                         'gives '
                                                                                                                         'no '
                                                                                                                         'description.',
                                                                                                          'exact_mappings': ['legacy_tmo:TMO_Instance_AbilityCarrierRole_Used'],
                                                                                                          'meaning': 'tmo:TMO_Instance_AbilityCarrierRole_Used',
                                                                                                          'text': 'TMO_Instance_AbilityCarrierRole_Used',
                                                                                                          'title': 'TMO_Instance_AbilityCarrierRole_Used'}}},
               'AttachmentRoleEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                       'value': 'https://w3id.org/semanticdesktop/tmo#AttachmentRole'}},
                                      'description': 'Individuals of the class '
                                                     'AttachmentRole.',
                                      'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                      'name': 'AttachmentRoleEnum',
                                      'permissible_values': {'TMO_Instance_AttachmentRole_Desired_Requested': {'description': 'The '
                                                                                                                              'source '
                                                                                                                              'gives '
                                                                                                                              'no '
                                                                                                                              'description.',
                                                                                                               'exact_mappings': ['legacy_tmo:TMO_Instance_AttachmentRole_Desired_Requested'],
                                                                                                               'meaning': 'tmo:TMO_Instance_AttachmentRole_Desired_Requested',
                                                                                                               'text': 'TMO_Instance_AttachmentRole_Desired_Requested',
                                                                                                               'title': 'TMO_Instance_AttachmentRole_Desired_Requested'},
                                                             'TMO_Instance_AttachmentRole_Related': {'description': 'The '
                                                                                                                    'source '
                                                                                                                    'gives '
                                                                                                                    'no '
                                                                                                                    'description.',
                                                                                                     'exact_mappings': ['legacy_tmo:TMO_Instance_AttachmentRole_Related'],
                                                                                                     'meaning': 'tmo:TMO_Instance_AttachmentRole_Related',
                                                                                                     'text': 'TMO_Instance_AttachmentRole_Related',
                                                                                                     'title': 'TMO_Instance_AttachmentRole_Related'},
                                                             'TMO_Instance_AttachmentRole_Required': {'description': 'The '
                                                                                                                     'source '
                                                                                                                     'gives '
                                                                                                                     'no '
                                                                                                                     'description.',
                                                                                                      'exact_mappings': ['legacy_tmo:TMO_Instance_AttachmentRole_Required'],
                                                                                                      'meaning': 'tmo:TMO_Instance_AttachmentRole_Required',
                                                                                                      'text': 'TMO_Instance_AttachmentRole_Required',
                                                                                                      'title': 'TMO_Instance_AttachmentRole_Required'},
                                                             'TMO_Instance_AttachmentRole_Used': {'description': 'The '
                                                                                                                 'source '
                                                                                                                 'gives '
                                                                                                                 'no '
                                                                                                                 'description.',
                                                                                                  'exact_mappings': ['legacy_tmo:TMO_Instance_AttachmentRole_Used'],
                                                                                                  'meaning': 'tmo:TMO_Instance_AttachmentRole_Used',
                                                                                                  'text': 'TMO_Instance_AttachmentRole_Used',
                                                                                                  'title': 'TMO_Instance_AttachmentRole_Used'}}},
               'DelegabilityEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                     'value': 'https://w3id.org/semanticdesktop/tmo#Delegability'}},
                                    'description': 'Individuals of the class '
                                                   'Delegability.',
                                    'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                    'name': 'DelegabilityEnum',
                                    'permissible_values': {'TMO_Instance_Delegability_High': {'description': 'The '
                                                                                                             'source '
                                                                                                             'gives '
                                                                                                             'no '
                                                                                                             'description.',
                                                                                              'exact_mappings': ['legacy_tmo:TMO_Instance_Delegability_High'],
                                                                                              'meaning': 'tmo:TMO_Instance_Delegability_High',
                                                                                              'text': 'TMO_Instance_Delegability_High',
                                                                                              'title': 'TMO_Instance_Delegability_High'},
                                                           'TMO_Instance_Delegability_Low': {'description': 'The '
                                                                                                            'source '
                                                                                                            'gives '
                                                                                                            'no '
                                                                                                            'description.',
                                                                                             'exact_mappings': ['legacy_tmo:TMO_Instance_Delegability_Low'],
                                                                                             'meaning': 'tmo:TMO_Instance_Delegability_Low',
                                                                                             'text': 'TMO_Instance_Delegability_Low',
                                                                                             'title': 'TMO_Instance_Delegability_Low'},
                                                           'TMO_Instance_Delegability_Medium': {'description': 'The '
                                                                                                               'source '
                                                                                                               'gives '
                                                                                                               'no '
                                                                                                               'description.',
                                                                                                'exact_mappings': ['legacy_tmo:TMO_Instance_Delegability_Medium'],
                                                                                                'meaning': 'tmo:TMO_Instance_Delegability_Medium',
                                                                                                'text': 'TMO_Instance_Delegability_Medium',
                                                                                                'title': 'TMO_Instance_Delegability_Medium'},
                                                           'TMO_Instance_Delegability_Never': {'description': 'The '
                                                                                                              'source '
                                                                                                              'gives '
                                                                                                              'no '
                                                                                                              'description.',
                                                                                               'exact_mappings': ['legacy_tmo:TMO_Instance_Delegability_Never'],
                                                                                               'meaning': 'tmo:TMO_Instance_Delegability_Never',
                                                                                               'text': 'TMO_Instance_Delegability_Never',
                                                                                               'title': 'TMO_Instance_Delegability_Never'},
                                                           'TMO_Instance_Delegability_Unrestricted': {'description': 'The '
                                                                                                                     'source '
                                                                                                                     'gives '
                                                                                                                     'no '
                                                                                                                     'description.',
                                                                                                      'exact_mappings': ['legacy_tmo:TMO_Instance_Delegability_Unrestricted'],
                                                                                                      'meaning': 'tmo:TMO_Instance_Delegability_Unrestricted',
                                                                                                      'text': 'TMO_Instance_Delegability_Unrestricted',
                                                                                                      'title': 'TMO_Instance_Delegability_Unrestricted'}}},
               'ImportanceEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                   'value': 'https://w3id.org/semanticdesktop/tmo#Importance'}},
                                  'description': 'Individuals of the class '
                                                 'Importance.',
                                  'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                  'name': 'ImportanceEnum',
                                  'permissible_values': {'TMO_Instance_Importance_01': {'description': 'The '
                                                                                                       'source '
                                                                                                       'gives '
                                                                                                       'no '
                                                                                                       'description.',
                                                                                        'exact_mappings': ['legacy_tmo:TMO_Instance_Importance_01'],
                                                                                        'meaning': 'tmo:TMO_Instance_Importance_01',
                                                                                        'text': 'TMO_Instance_Importance_01',
                                                                                        'title': 'TMO_Instance_Importance_01'},
                                                         'TMO_Instance_Importance_02': {'description': 'The '
                                                                                                       'source '
                                                                                                       'gives '
                                                                                                       'no '
                                                                                                       'description.',
                                                                                        'exact_mappings': ['legacy_tmo:TMO_Instance_Importance_02'],
                                                                                        'meaning': 'tmo:TMO_Instance_Importance_02',
                                                                                        'text': 'TMO_Instance_Importance_02',
                                                                                        'title': 'TMO_Instance_Importance_02'},
                                                         'TMO_Instance_Importance_03': {'description': 'The '
                                                                                                       'source '
                                                                                                       'gives '
                                                                                                       'no '
                                                                                                       'description.',
                                                                                        'exact_mappings': ['legacy_tmo:TMO_Instance_Importance_03'],
                                                                                        'meaning': 'tmo:TMO_Instance_Importance_03',
                                                                                        'text': 'TMO_Instance_Importance_03',
                                                                                        'title': 'TMO_Instance_Importance_03'},
                                                         'TMO_Instance_Importance_04': {'description': 'The '
                                                                                                       'source '
                                                                                                       'gives '
                                                                                                       'no '
                                                                                                       'description.',
                                                                                        'exact_mappings': ['legacy_tmo:TMO_Instance_Importance_04'],
                                                                                        'meaning': 'tmo:TMO_Instance_Importance_04',
                                                                                        'text': 'TMO_Instance_Importance_04',
                                                                                        'title': 'TMO_Instance_Importance_04'},
                                                         'TMO_Instance_Importance_05': {'description': 'The '
                                                                                                       'source '
                                                                                                       'gives '
                                                                                                       'no '
                                                                                                       'description.',
                                                                                        'exact_mappings': ['legacy_tmo:TMO_Instance_Importance_05'],
                                                                                        'meaning': 'tmo:TMO_Instance_Importance_05',
                                                                                        'text': 'TMO_Instance_Importance_05',
                                                                                        'title': 'TMO_Instance_Importance_05'},
                                                         'TMO_Instance_Importance_06': {'description': 'The '
                                                                                                       'source '
                                                                                                       'gives '
                                                                                                       'no '
                                                                                                       'description.',
                                                                                        'exact_mappings': ['legacy_tmo:TMO_Instance_Importance_06'],
                                                                                        'meaning': 'tmo:TMO_Instance_Importance_06',
                                                                                        'text': 'TMO_Instance_Importance_06',
                                                                                        'title': 'TMO_Instance_Importance_06'},
                                                         'TMO_Instance_Importance_07': {'description': 'The '
                                                                                                       'source '
                                                                                                       'gives '
                                                                                                       'no '
                                                                                                       'description.',
                                                                                        'exact_mappings': ['legacy_tmo:TMO_Instance_Importance_07'],
                                                                                        'meaning': 'tmo:TMO_Instance_Importance_07',
                                                                                        'text': 'TMO_Instance_Importance_07',
                                                                                        'title': 'TMO_Instance_Importance_07'},
                                                         'TMO_Instance_Importance_08': {'description': 'The '
                                                                                                       'source '
                                                                                                       'gives '
                                                                                                       'no '
                                                                                                       'description.',
                                                                                        'exact_mappings': ['legacy_tmo:TMO_Instance_Importance_08'],
                                                                                        'meaning': 'tmo:TMO_Instance_Importance_08',
                                                                                        'text': 'TMO_Instance_Importance_08',
                                                                                        'title': 'TMO_Instance_Importance_08'},
                                                         'TMO_Instance_Importance_09': {'description': 'The '
                                                                                                       'source '
                                                                                                       'gives '
                                                                                                       'no '
                                                                                                       'description.',
                                                                                        'exact_mappings': ['legacy_tmo:TMO_Instance_Importance_09'],
                                                                                        'meaning': 'tmo:TMO_Instance_Importance_09',
                                                                                        'text': 'TMO_Instance_Importance_09',
                                                                                        'title': 'TMO_Instance_Importance_09'},
                                                         'TMO_Instance_Importance_10': {'description': 'The '
                                                                                                       'source '
                                                                                                       'gives '
                                                                                                       'no '
                                                                                                       'description.',
                                                                                        'exact_mappings': ['legacy_tmo:TMO_Instance_Importance_10'],
                                                                                        'meaning': 'tmo:TMO_Instance_Importance_10',
                                                                                        'text': 'TMO_Instance_Importance_10',
                                                                                        'title': 'TMO_Instance_Importance_10'}}},
               'PersonInvolvementRoleEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                              'value': 'https://w3id.org/semanticdesktop/tmo#PersonInvolvementRole'}},
                                             'description': 'Individuals of the '
                                                            'class '
                                                            'PersonInvolvementRole.',
                                             'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                             'name': 'PersonInvolvementRoleEnum',
                                             'permissible_values': {'TMO_Instance_PersonInvolvementRole_Analyst': {'description': 'The '
                                                                                                                                  'source '
                                                                                                                                  'gives '
                                                                                                                                  'no '
                                                                                                                                  'description.',
                                                                                                                   'exact_mappings': ['legacy_tmo:TMO_Instance_PersonInvolvementRole_Analyst'],
                                                                                                                   'meaning': 'tmo:TMO_Instance_PersonInvolvementRole_Analyst',
                                                                                                                   'text': 'TMO_Instance_PersonInvolvementRole_Analyst',
                                                                                                                   'title': 'TMO_Instance_PersonInvolvementRole_Analyst'},
                                                                    'TMO_Instance_PersonInvolvementRole_Co-worker': {'description': 'The '
                                                                                                                                    'source '
                                                                                                                                    'gives '
                                                                                                                                    'no '
                                                                                                                                    'description.',
                                                                                                                     'exact_mappings': ['legacy_tmo:TMO_Instance_PersonInvolvementRole_Co-worker'],
                                                                                                                     'meaning': 'tmo:TMO_Instance_PersonInvolvementRole_Co-worker',
                                                                                                                     'text': 'TMO_Instance_PersonInvolvementRole_Co-worker',
                                                                                                                     'title': 'TMO_Instance_PersonInvolvementRole_Co-worker'},
                                                                    'TMO_Instance_PersonInvolvementRole_Collaborator': {'description': 'The '
                                                                                                                                       'source '
                                                                                                                                       'gives '
                                                                                                                                       'no '
                                                                                                                                       'description.',
                                                                                                                        'exact_mappings': ['legacy_tmo:TMO_Instance_PersonInvolvementRole_Collaborator'],
                                                                                                                        'meaning': 'tmo:TMO_Instance_PersonInvolvementRole_Collaborator',
                                                                                                                        'text': 'TMO_Instance_PersonInvolvementRole_Collaborator',
                                                                                                                        'title': 'TMO_Instance_PersonInvolvementRole_Collaborator'},
                                                                    'TMO_Instance_PersonInvolvementRole_Controller': {'description': 'The '
                                                                                                                                     'source '
                                                                                                                                     'gives '
                                                                                                                                     'no '
                                                                                                                                     'description.',
                                                                                                                      'exact_mappings': ['legacy_tmo:TMO_Instance_PersonInvolvementRole_Controller'],
                                                                                                                      'meaning': 'tmo:TMO_Instance_PersonInvolvementRole_Controller',
                                                                                                                      'text': 'TMO_Instance_PersonInvolvementRole_Controller',
                                                                                                                      'title': 'TMO_Instance_PersonInvolvementRole_Controller'},
                                                                    'TMO_Instance_PersonInvolvementRole_Creator': {'description': 'The '
                                                                                                                                  'source '
                                                                                                                                  'gives '
                                                                                                                                  'no '
                                                                                                                                  'description.',
                                                                                                                   'exact_mappings': ['legacy_tmo:TMO_Instance_PersonInvolvementRole_Creator'],
                                                                                                                   'meaning': 'tmo:TMO_Instance_PersonInvolvementRole_Creator',
                                                                                                                   'text': 'TMO_Instance_PersonInvolvementRole_Creator',
                                                                                                                   'title': 'TMO_Instance_PersonInvolvementRole_Creator'},
                                                                    'TMO_Instance_PersonInvolvementRole_Delegate': {'description': 'The '
                                                                                                                                   'source '
                                                                                                                                   'gives '
                                                                                                                                   'no '
                                                                                                                                   'description.',
                                                                                                                    'exact_mappings': ['legacy_tmo:TMO_Instance_PersonInvolvementRole_Delegate'],
                                                                                                                    'meaning': 'tmo:TMO_Instance_PersonInvolvementRole_Delegate',
                                                                                                                    'text': 'TMO_Instance_PersonInvolvementRole_Delegate',
                                                                                                                    'title': 'TMO_Instance_PersonInvolvementRole_Delegate'},
                                                                    'TMO_Instance_PersonInvolvementRole_Executor': {'description': 'The '
                                                                                                                                   'source '
                                                                                                                                   'gives '
                                                                                                                                   'no '
                                                                                                                                   'description.',
                                                                                                                    'exact_mappings': ['legacy_tmo:TMO_Instance_PersonInvolvementRole_Executor'],
                                                                                                                    'meaning': 'tmo:TMO_Instance_PersonInvolvementRole_Executor',
                                                                                                                    'text': 'TMO_Instance_PersonInvolvementRole_Executor',
                                                                                                                    'title': 'TMO_Instance_PersonInvolvementRole_Executor'},
                                                                    'TMO_Instance_PersonInvolvementRole_ExternalObserver': {'description': 'The '
                                                                                                                                           'source '
                                                                                                                                           'gives '
                                                                                                                                           'no '
                                                                                                                                           'description.',
                                                                                                                            'exact_mappings': ['legacy_tmo:TMO_Instance_PersonInvolvementRole_ExternalObserver'],
                                                                                                                            'meaning': 'tmo:TMO_Instance_PersonInvolvementRole_ExternalObserver',
                                                                                                                            'text': 'TMO_Instance_PersonInvolvementRole_ExternalObserver',
                                                                                                                            'title': 'TMO_Instance_PersonInvolvementRole_ExternalObserver'},
                                                                    'TMO_Instance_PersonInvolvementRole_Initiator': {'description': 'The '
                                                                                                                                    'source '
                                                                                                                                    'gives '
                                                                                                                                    'no '
                                                                                                                                    'description.',
                                                                                                                     'exact_mappings': ['legacy_tmo:TMO_Instance_PersonInvolvementRole_Initiator'],
                                                                                                                     'meaning': 'tmo:TMO_Instance_PersonInvolvementRole_Initiator',
                                                                                                                     'text': 'TMO_Instance_PersonInvolvementRole_Initiator',
                                                                                                                     'title': 'TMO_Instance_PersonInvolvementRole_Initiator'},
                                                                    'TMO_Instance_PersonInvolvementRole_InternalObserver': {'description': 'The '
                                                                                                                                           'source '
                                                                                                                                           'gives '
                                                                                                                                           'no '
                                                                                                                                           'description.',
                                                                                                                            'exact_mappings': ['legacy_tmo:TMO_Instance_PersonInvolvementRole_InternalObserver'],
                                                                                                                            'meaning': 'tmo:TMO_Instance_PersonInvolvementRole_InternalObserver',
                                                                                                                            'text': 'TMO_Instance_PersonInvolvementRole_InternalObserver',
                                                                                                                            'title': 'TMO_Instance_PersonInvolvementRole_InternalObserver'},
                                                                    'TMO_Instance_PersonInvolvementRole_Involved': {'description': 'The '
                                                                                                                                   'source '
                                                                                                                                   'gives '
                                                                                                                                   'no '
                                                                                                                                   'description.',
                                                                                                                    'exact_mappings': ['legacy_tmo:TMO_Instance_PersonInvolvementRole_Involved'],
                                                                                                                    'meaning': 'tmo:TMO_Instance_PersonInvolvementRole_Involved',
                                                                                                                    'text': 'TMO_Instance_PersonInvolvementRole_Involved',
                                                                                                                    'title': 'TMO_Instance_PersonInvolvementRole_Involved'},
                                                                    'TMO_Instance_PersonInvolvementRole_Observer': {'description': 'The '
                                                                                                                                   'source '
                                                                                                                                   'gives '
                                                                                                                                   'no '
                                                                                                                                   'description.',
                                                                                                                    'exact_mappings': ['legacy_tmo:TMO_Instance_PersonInvolvementRole_Observer'],
                                                                                                                    'meaning': 'tmo:TMO_Instance_PersonInvolvementRole_Observer',
                                                                                                                    'text': 'TMO_Instance_PersonInvolvementRole_Observer',
                                                                                                                    'title': 'TMO_Instance_PersonInvolvementRole_Observer'},
                                                                    'TMO_Instance_PersonInvolvementRole_Owner': {'description': 'The '
                                                                                                                                'source '
                                                                                                                                'gives '
                                                                                                                                'no '
                                                                                                                                'description.',
                                                                                                                 'exact_mappings': ['legacy_tmo:TMO_Instance_PersonInvolvementRole_Owner'],
                                                                                                                 'meaning': 'tmo:TMO_Instance_PersonInvolvementRole_Owner',
                                                                                                                 'text': 'TMO_Instance_PersonInvolvementRole_Owner',
                                                                                                                 'title': 'TMO_Instance_PersonInvolvementRole_Owner'},
                                                                    'TMO_Instance_PersonInvolvementRole_Receiver': {'description': 'The '
                                                                                                                                   'source '
                                                                                                                                   'gives '
                                                                                                                                   'no '
                                                                                                                                   'description.',
                                                                                                                    'exact_mappings': ['legacy_tmo:TMO_Instance_PersonInvolvementRole_Receiver'],
                                                                                                                    'meaning': 'tmo:TMO_Instance_PersonInvolvementRole_Receiver',
                                                                                                                    'text': 'TMO_Instance_PersonInvolvementRole_Receiver',
                                                                                                                    'title': 'TMO_Instance_PersonInvolvementRole_Receiver'},
                                                                    'TMO_Instance_PersonInvolvementRole_Related': {'description': 'The '
                                                                                                                                  'source '
                                                                                                                                  'gives '
                                                                                                                                  'no '
                                                                                                                                  'description.',
                                                                                                                   'exact_mappings': ['legacy_tmo:TMO_Instance_PersonInvolvementRole_Related'],
                                                                                                                   'meaning': 'tmo:TMO_Instance_PersonInvolvementRole_Related',
                                                                                                                   'text': 'TMO_Instance_PersonInvolvementRole_Related',
                                                                                                                   'title': 'TMO_Instance_PersonInvolvementRole_Related'},
                                                                    'TMO_Instance_PersonInvolvementRole_Reviewer': {'description': 'The '
                                                                                                                                   'source '
                                                                                                                                   'gives '
                                                                                                                                   'no '
                                                                                                                                   'description.',
                                                                                                                    'exact_mappings': ['legacy_tmo:TMO_Instance_PersonInvolvementRole_Reviewer'],
                                                                                                                    'meaning': 'tmo:TMO_Instance_PersonInvolvementRole_Reviewer',
                                                                                                                    'text': 'TMO_Instance_PersonInvolvementRole_Reviewer',
                                                                                                                    'title': 'TMO_Instance_PersonInvolvementRole_Reviewer'},
                                                                    'TMO_Instance_PersonInvolvementRole_Suggested': {'description': 'The '
                                                                                                                                    'source '
                                                                                                                                    'gives '
                                                                                                                                    'no '
                                                                                                                                    'description.',
                                                                                                                     'exact_mappings': ['legacy_tmo:TMO_Instance_PersonInvolvementRole_Suggested'],
                                                                                                                     'meaning': 'tmo:TMO_Instance_PersonInvolvementRole_Suggested',
                                                                                                                     'text': 'TMO_Instance_PersonInvolvementRole_Suggested',
                                                                                                                     'title': 'TMO_Instance_PersonInvolvementRole_Suggested'}}},
               'PriorityEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                 'value': 'https://w3id.org/semanticdesktop/tmo#Priority'}},
                                'description': 'Individuals of the class Priority.',
                                'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                'name': 'PriorityEnum',
                                'permissible_values': {'TMO_Instance_Priority_High': {'description': 'The '
                                                                                                     'source '
                                                                                                     'gives '
                                                                                                     'no '
                                                                                                     'description.',
                                                                                      'exact_mappings': ['legacy_tmo:TMO_Instance_Priority_High'],
                                                                                      'meaning': 'tmo:TMO_Instance_Priority_High',
                                                                                      'text': 'TMO_Instance_Priority_High',
                                                                                      'title': 'TMO_Instance_Priority_High'},
                                                       'TMO_Instance_Priority_Low': {'description': 'The '
                                                                                                    'source '
                                                                                                    'gives '
                                                                                                    'no '
                                                                                                    'description.',
                                                                                     'exact_mappings': ['legacy_tmo:TMO_Instance_Priority_Low'],
                                                                                     'meaning': 'tmo:TMO_Instance_Priority_Low',
                                                                                     'text': 'TMO_Instance_Priority_Low',
                                                                                     'title': 'TMO_Instance_Priority_Low'},
                                                       'TMO_Instance_Priority_Medium': {'description': 'The '
                                                                                                       'source '
                                                                                                       'gives '
                                                                                                       'no '
                                                                                                       'description.',
                                                                                        'exact_mappings': ['legacy_tmo:TMO_Instance_Priority_Medium'],
                                                                                        'meaning': 'tmo:TMO_Instance_Priority_Medium',
                                                                                        'text': 'TMO_Instance_Priority_Medium',
                                                                                        'title': 'TMO_Instance_Priority_Medium'}}},
               'TaskContainerEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                      'value': 'https://w3id.org/semanticdesktop/tmo#TaskContainer'}},
                                     'description': 'Individuals of the class '
                                                    'TaskContainer.',
                                     'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                     'name': 'TaskContainerEnum',
                                     'permissible_values': {'TMO_Instance_TaskContainer_activetasks': {'description': 'The '
                                                                                                                      'source '
                                                                                                                      'gives '
                                                                                                                      'no '
                                                                                                                      'description.',
                                                                                                       'exact_mappings': ['legacy_tmo:TMO_Instance_TaskContainer_activetasks'],
                                                                                                       'meaning': 'tmo:TMO_Instance_TaskContainer_activetasks',
                                                                                                       'text': 'TMO_Instance_TaskContainer_activetasks',
                                                                                                       'title': 'TMO_Instance_TaskContainer_activetasks'},
                                                            'TMO_Instance_TaskContainer_archive': {'description': 'The '
                                                                                                                  'source '
                                                                                                                  'gives '
                                                                                                                  'no '
                                                                                                                  'description.',
                                                                                                   'exact_mappings': ['legacy_tmo:TMO_Instance_TaskContainer_archive'],
                                                                                                   'meaning': 'tmo:TMO_Instance_TaskContainer_archive',
                                                                                                   'text': 'TMO_Instance_TaskContainer_archive',
                                                                                                   'title': 'TMO_Instance_TaskContainer_archive'},
                                                            'TMO_Instance_TaskContainer_inbox': {'description': 'The '
                                                                                                                'source '
                                                                                                                'gives '
                                                                                                                'no '
                                                                                                                'description.',
                                                                                                 'exact_mappings': ['legacy_tmo:TMO_Instance_TaskContainer_inbox'],
                                                                                                 'meaning': 'tmo:TMO_Instance_TaskContainer_inbox',
                                                                                                 'text': 'TMO_Instance_TaskContainer_inbox',
                                                                                                 'title': 'TMO_Instance_TaskContainer_inbox'},
                                                            'TMO_Instance_TaskContainer_outbox': {'description': 'The '
                                                                                                                 'source '
                                                                                                                 'gives '
                                                                                                                 'no '
                                                                                                                 'description.',
                                                                                                  'exact_mappings': ['legacy_tmo:TMO_Instance_TaskContainer_outbox'],
                                                                                                  'meaning': 'tmo:TMO_Instance_TaskContainer_outbox',
                                                                                                  'text': 'TMO_Instance_TaskContainer_outbox',
                                                                                                  'title': 'TMO_Instance_TaskContainer_outbox'},
                                                            'TMO_Instance_TaskContainer_trashtasks': {'description': 'The '
                                                                                                                     'source '
                                                                                                                     'gives '
                                                                                                                     'no '
                                                                                                                     'description.',
                                                                                                      'exact_mappings': ['legacy_tmo:TMO_Instance_TaskContainer_trashtasks'],
                                                                                                      'meaning': 'tmo:TMO_Instance_TaskContainer_trashtasks',
                                                                                                      'text': 'TMO_Instance_TaskContainer_trashtasks',
                                                                                                      'title': 'TMO_Instance_TaskContainer_trashtasks'}}},
               'TaskPrivacyStateEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                         'value': 'https://w3id.org/semanticdesktop/tmo#TaskPrivacyState'}},
                                        'description': 'Individuals of the class '
                                                       'TaskPrivacyState.',
                                        'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                        'name': 'TaskPrivacyStateEnum',
                                        'permissible_values': {'TMO_Instance_TaskPrivacy_Private': {'description': 'The '
                                                                                                                   'source '
                                                                                                                   'gives '
                                                                                                                   'no '
                                                                                                                   'description.',
                                                                                                    'exact_mappings': ['legacy_tmo:TMO_Instance_TaskPrivacy_Private'],
                                                                                                    'meaning': 'tmo:TMO_Instance_TaskPrivacy_Private',
                                                                                                    'text': 'TMO_Instance_TaskPrivacy_Private',
                                                                                                    'title': 'TMO_Instance_TaskPrivacy_Private'},
                                                               'TMO_Instance_TaskPrivacy_Professional': {'description': 'The '
                                                                                                                        'source '
                                                                                                                        'gives '
                                                                                                                        'no '
                                                                                                                        'description.',
                                                                                                         'exact_mappings': ['legacy_tmo:TMO_Instance_TaskPrivacy_Professional'],
                                                                                                         'meaning': 'tmo:TMO_Instance_TaskPrivacy_Professional',
                                                                                                         'text': 'TMO_Instance_TaskPrivacy_Professional',
                                                                                                         'title': 'TMO_Instance_TaskPrivacy_Professional'}}},
               'TaskStateEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                  'value': 'https://w3id.org/semanticdesktop/tmo#TaskState'}},
                                 'description': 'Individuals of the class '
                                                'TaskState.',
                                 'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                 'name': 'TaskStateEnum',
                                 'permissible_values': {'TMO_Instance_TaskState_Archived': {'description': 'The '
                                                                                                           'source '
                                                                                                           'gives '
                                                                                                           'no '
                                                                                                           'description.',
                                                                                            'exact_mappings': ['legacy_tmo:TMO_Instance_TaskState_Archived'],
                                                                                            'meaning': 'tmo:TMO_Instance_TaskState_Archived',
                                                                                            'text': 'TMO_Instance_TaskState_Archived',
                                                                                            'title': 'TMO_Instance_TaskState_Archived'},
                                                        'TMO_Instance_TaskState_Completed': {'description': 'The '
                                                                                                            'source '
                                                                                                            'gives '
                                                                                                            'no '
                                                                                                            'description.',
                                                                                             'exact_mappings': ['legacy_tmo:TMO_Instance_TaskState_Completed'],
                                                                                             'meaning': 'tmo:TMO_Instance_TaskState_Completed',
                                                                                             'text': 'TMO_Instance_TaskState_Completed',
                                                                                             'title': 'TMO_Instance_TaskState_Completed'},
                                                        'TMO_Instance_TaskState_Deleted': {'description': 'The '
                                                                                                          'source '
                                                                                                          'gives '
                                                                                                          'no '
                                                                                                          'description.',
                                                                                           'exact_mappings': ['legacy_tmo:TMO_Instance_TaskState_Deleted'],
                                                                                           'meaning': 'tmo:TMO_Instance_TaskState_Deleted',
                                                                                           'text': 'TMO_Instance_TaskState_Deleted',
                                                                                           'title': 'TMO_Instance_TaskState_Deleted'},
                                                        'TMO_Instance_TaskState_Finalized': {'description': 'The '
                                                                                                            'source '
                                                                                                            'gives '
                                                                                                            'no '
                                                                                                            'description.',
                                                                                             'exact_mappings': ['legacy_tmo:TMO_Instance_TaskState_Finalized'],
                                                                                             'meaning': 'tmo:TMO_Instance_TaskState_Finalized',
                                                                                             'text': 'TMO_Instance_TaskState_Finalized',
                                                                                             'title': 'TMO_Instance_TaskState_Finalized'},
                                                        'TMO_Instance_TaskState_New': {'description': 'The '
                                                                                                      'source '
                                                                                                      'gives '
                                                                                                      'no '
                                                                                                      'description.',
                                                                                       'exact_mappings': ['legacy_tmo:TMO_Instance_TaskState_New'],
                                                                                       'meaning': 'tmo:TMO_Instance_TaskState_New',
                                                                                       'text': 'TMO_Instance_TaskState_New',
                                                                                       'title': 'TMO_Instance_TaskState_New'},
                                                        'TMO_Instance_TaskState_Running': {'description': 'The '
                                                                                                          'source '
                                                                                                          'gives '
                                                                                                          'no '
                                                                                                          'description.',
                                                                                           'exact_mappings': ['legacy_tmo:TMO_Instance_TaskState_Running'],
                                                                                           'meaning': 'tmo:TMO_Instance_TaskState_Running',
                                                                                           'text': 'TMO_Instance_TaskState_Running',
                                                                                           'title': 'TMO_Instance_TaskState_Running'},
                                                        'TMO_Instance_TaskState_Suspended': {'description': 'The '
                                                                                                            'source '
                                                                                                            'gives '
                                                                                                            'no '
                                                                                                            'description.',
                                                                                             'exact_mappings': ['legacy_tmo:TMO_Instance_TaskState_Suspended'],
                                                                                             'meaning': 'tmo:TMO_Instance_TaskState_Suspended',
                                                                                             'text': 'TMO_Instance_TaskState_Suspended',
                                                                                             'title': 'TMO_Instance_TaskState_Suspended'},
                                                        'TMO_Instance_TaskState_Terminated': {'description': 'The '
                                                                                                             'source '
                                                                                                             'gives '
                                                                                                             'no '
                                                                                                             'description.',
                                                                                              'exact_mappings': ['legacy_tmo:TMO_Instance_TaskState_Terminated'],
                                                                                              'meaning': 'tmo:TMO_Instance_TaskState_Terminated',
                                                                                              'text': 'TMO_Instance_TaskState_Terminated',
                                                                                              'title': 'TMO_Instance_TaskState_Terminated'}}},
               'TransmissionStateEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                          'value': 'https://w3id.org/semanticdesktop/tmo#TransmissionState'}},
                                         'description': 'Individuals of the class '
                                                        'TransmissionState.',
                                         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                         'name': 'TransmissionStateEnum',
                                         'permissible_values': {'TMO_Instance_TransmissionState_Accepted_NotTransmitted': {'description': 'The '
                                                                                                                                          'source '
                                                                                                                                          'gives '
                                                                                                                                          'no '
                                                                                                                                          'description.',
                                                                                                                           'exact_mappings': ['legacy_tmo:TMO_Instance_TransmissionState_Accepted_NotTransmitted'],
                                                                                                                           'meaning': 'tmo:TMO_Instance_TransmissionState_Accepted_NotTransmitted',
                                                                                                                           'text': 'TMO_Instance_TransmissionState_Accepted_NotTransmitted',
                                                                                                                           'title': 'TMO_Instance_TransmissionState_Accepted_NotTransmitted'},
                                                                'TMO_Instance_TransmissionState_Accepted_Transmitted': {'description': 'The '
                                                                                                                                       'source '
                                                                                                                                       'gives '
                                                                                                                                       'no '
                                                                                                                                       'description.',
                                                                                                                        'exact_mappings': ['legacy_tmo:TMO_Instance_TransmissionState_Accepted_Transmitted'],
                                                                                                                        'meaning': 'tmo:TMO_Instance_TransmissionState_Accepted_Transmitted',
                                                                                                                        'text': 'TMO_Instance_TransmissionState_Accepted_Transmitted',
                                                                                                                        'title': 'TMO_Instance_TransmissionState_Accepted_Transmitted'},
                                                                'TMO_Instance_TransmissionState_NotTransmitted': {'description': 'The '
                                                                                                                                 'source '
                                                                                                                                 'gives '
                                                                                                                                 'no '
                                                                                                                                 'description.',
                                                                                                                  'exact_mappings': ['legacy_tmo:TMO_Instance_TransmissionState_NotTransmitted'],
                                                                                                                  'meaning': 'tmo:TMO_Instance_TransmissionState_NotTransmitted',
                                                                                                                  'text': 'TMO_Instance_TransmissionState_NotTransmitted',
                                                                                                                  'title': 'TMO_Instance_TransmissionState_NotTransmitted'},
                                                                'TMO_Instance_TransmissionState_Rejected_NotTransmitted': {'description': 'The '
                                                                                                                                          'source '
                                                                                                                                          'gives '
                                                                                                                                          'no '
                                                                                                                                          'description.',
                                                                                                                           'exact_mappings': ['legacy_tmo:TMO_Instance_TransmissionState_Rejected_NotTransmitted'],
                                                                                                                           'meaning': 'tmo:TMO_Instance_TransmissionState_Rejected_NotTransmitted',
                                                                                                                           'text': 'TMO_Instance_TransmissionState_Rejected_NotTransmitted',
                                                                                                                           'title': 'TMO_Instance_TransmissionState_Rejected_NotTransmitted'},
                                                                'TMO_Instance_TransmissionState_Rejected_Transmitted': {'description': 'The '
                                                                                                                                       'source '
                                                                                                                                       'gives '
                                                                                                                                       'no '
                                                                                                                                       'description.',
                                                                                                                        'exact_mappings': ['legacy_tmo:TMO_Instance_TransmissionState_Rejected_Transmitted'],
                                                                                                                        'meaning': 'tmo:TMO_Instance_TransmissionState_Rejected_Transmitted',
                                                                                                                        'text': 'TMO_Instance_TransmissionState_Rejected_Transmitted',
                                                                                                                        'title': 'TMO_Instance_TransmissionState_Rejected_Transmitted'},
                                                                'TMO_Instance_TransmissionState_Transmitted': {'description': 'The '
                                                                                                                              'source '
                                                                                                                              'gives '
                                                                                                                              'no '
                                                                                                                              'description.',
                                                                                                               'exact_mappings': ['legacy_tmo:TMO_Instance_TransmissionState_Transmitted'],
                                                                                                               'meaning': 'tmo:TMO_Instance_TransmissionState_Transmitted',
                                                                                                               'text': 'TMO_Instance_TransmissionState_Transmitted',
                                                                                                               'title': 'TMO_Instance_TransmissionState_Transmitted'}}},
               'TransmissionTypeEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                         'value': 'https://w3id.org/semanticdesktop/tmo#TransmissionType'}},
                                        'description': 'Individuals of the class '
                                                       'TransmissionType.',
                                        'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                        'name': 'TransmissionTypeEnum',
                                        'permissible_values': {'TMO_Instance_TransmissionType_Delegation': {'description': 'The '
                                                                                                                           'source '
                                                                                                                           'gives '
                                                                                                                           'no '
                                                                                                                           'description.',
                                                                                                            'exact_mappings': ['legacy_tmo:TMO_Instance_TransmissionType_Delegation'],
                                                                                                            'meaning': 'tmo:TMO_Instance_TransmissionType_Delegation',
                                                                                                            'text': 'TMO_Instance_TransmissionType_Delegation',
                                                                                                            'title': 'TMO_Instance_TransmissionType_Delegation'},
                                                               'TMO_Instance_TransmissionType_Join': {'description': 'The '
                                                                                                                     'source '
                                                                                                                     'gives '
                                                                                                                     'no '
                                                                                                                     'description.',
                                                                                                      'exact_mappings': ['legacy_tmo:TMO_Instance_TransmissionType_Join'],
                                                                                                      'meaning': 'tmo:TMO_Instance_TransmissionType_Join',
                                                                                                      'text': 'TMO_Instance_TransmissionType_Join',
                                                                                                      'title': 'TMO_Instance_TransmissionType_Join'},
                                                               'TMO_Instance_TransmissionType_Transfer': {'description': 'The '
                                                                                                                         'source '
                                                                                                                         'gives '
                                                                                                                         'no '
                                                                                                                         'description.',
                                                                                                          'exact_mappings': ['legacy_tmo:TMO_Instance_TransmissionType_Transfer'],
                                                                                                          'meaning': 'tmo:TMO_Instance_TransmissionType_Transfer',
                                                                                                          'text': 'TMO_Instance_TransmissionType_Transfer',
                                                                                                          'title': 'TMO_Instance_TransmissionType_Transfer'}}},
               'UrgencyEnum': {'annotations': {'instances_of': {'tag': 'instances_of',
                                                                'value': 'https://w3id.org/semanticdesktop/tmo#Urgency'}},
                               'description': 'Individuals of the class Urgency.',
                               'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                               'name': 'UrgencyEnum',
                               'permissible_values': {'TMO_Instance_Urgency_01': {'description': 'The '
                                                                                                 'source '
                                                                                                 'gives '
                                                                                                 'no '
                                                                                                 'description.',
                                                                                  'exact_mappings': ['legacy_tmo:TMO_Instance_Urgency_01'],
                                                                                  'meaning': 'tmo:TMO_Instance_Urgency_01',
                                                                                  'text': 'TMO_Instance_Urgency_01',
                                                                                  'title': 'TMO_Instance_Urgency_01'},
                                                      'TMO_Instance_Urgency_02': {'description': 'The '
                                                                                                 'source '
                                                                                                 'gives '
                                                                                                 'no '
                                                                                                 'description.',
                                                                                  'exact_mappings': ['legacy_tmo:TMO_Instance_Urgency_02'],
                                                                                  'meaning': 'tmo:TMO_Instance_Urgency_02',
                                                                                  'text': 'TMO_Instance_Urgency_02',
                                                                                  'title': 'TMO_Instance_Urgency_02'},
                                                      'TMO_Instance_Urgency_03': {'description': 'The '
                                                                                                 'source '
                                                                                                 'gives '
                                                                                                 'no '
                                                                                                 'description.',
                                                                                  'exact_mappings': ['legacy_tmo:TMO_Instance_Urgency_03'],
                                                                                  'meaning': 'tmo:TMO_Instance_Urgency_03',
                                                                                  'text': 'TMO_Instance_Urgency_03',
                                                                                  'title': 'TMO_Instance_Urgency_03'},
                                                      'TMO_Instance_Urgency_04': {'description': 'The '
                                                                                                 'source '
                                                                                                 'gives '
                                                                                                 'no '
                                                                                                 'description.',
                                                                                  'exact_mappings': ['legacy_tmo:TMO_Instance_Urgency_04'],
                                                                                  'meaning': 'tmo:TMO_Instance_Urgency_04',
                                                                                  'text': 'TMO_Instance_Urgency_04',
                                                                                  'title': 'TMO_Instance_Urgency_04'},
                                                      'TMO_Instance_Urgency_05': {'description': 'The '
                                                                                                 'source '
                                                                                                 'gives '
                                                                                                 'no '
                                                                                                 'description.',
                                                                                  'exact_mappings': ['legacy_tmo:TMO_Instance_Urgency_05'],
                                                                                  'meaning': 'tmo:TMO_Instance_Urgency_05',
                                                                                  'text': 'TMO_Instance_Urgency_05',
                                                                                  'title': 'TMO_Instance_Urgency_05'},
                                                      'TMO_Instance_Urgency_06': {'description': 'The '
                                                                                                 'source '
                                                                                                 'gives '
                                                                                                 'no '
                                                                                                 'description.',
                                                                                  'exact_mappings': ['legacy_tmo:TMO_Instance_Urgency_06'],
                                                                                  'meaning': 'tmo:TMO_Instance_Urgency_06',
                                                                                  'text': 'TMO_Instance_Urgency_06',
                                                                                  'title': 'TMO_Instance_Urgency_06'},
                                                      'TMO_Instance_Urgency_07': {'description': 'The '
                                                                                                 'source '
                                                                                                 'gives '
                                                                                                 'no '
                                                                                                 'description.',
                                                                                  'exact_mappings': ['legacy_tmo:TMO_Instance_Urgency_07'],
                                                                                  'meaning': 'tmo:TMO_Instance_Urgency_07',
                                                                                  'text': 'TMO_Instance_Urgency_07',
                                                                                  'title': 'TMO_Instance_Urgency_07'},
                                                      'TMO_Instance_Urgency_08': {'description': 'The '
                                                                                                 'source '
                                                                                                 'gives '
                                                                                                 'no '
                                                                                                 'description.',
                                                                                  'exact_mappings': ['legacy_tmo:TMO_Instance_Urgency_08'],
                                                                                  'meaning': 'tmo:TMO_Instance_Urgency_08',
                                                                                  'text': 'TMO_Instance_Urgency_08',
                                                                                  'title': 'TMO_Instance_Urgency_08'},
                                                      'TMO_Instance_Urgency_09': {'description': 'The '
                                                                                                 'source '
                                                                                                 'gives '
                                                                                                 'no '
                                                                                                 'description.',
                                                                                  'exact_mappings': ['legacy_tmo:TMO_Instance_Urgency_09'],
                                                                                  'meaning': 'tmo:TMO_Instance_Urgency_09',
                                                                                  'text': 'TMO_Instance_Urgency_09',
                                                                                  'title': 'TMO_Instance_Urgency_09'},
                                                      'TMO_Instance_Urgency_10': {'description': 'The '
                                                                                                 'source '
                                                                                                 'gives '
                                                                                                 'no '
                                                                                                 'description.',
                                                                                  'exact_mappings': ['legacy_tmo:TMO_Instance_Urgency_10'],
                                                                                  'meaning': 'tmo:TMO_Instance_Urgency_10',
                                                                                  'text': 'TMO_Instance_Urgency_10',
                                                                                  'title': 'TMO_Instance_Urgency_10'}}}},
     'id': 'https://w3id.org/semanticdesktop/tmo',
     'imports': ['linkml:types', 'base'],
     'license': 'BSD-style terms of the upstream LICENSE (upstream offers '
                'BSD-style or CC BY-SA 3.0): https://semanticdesktop.link/licence/',
     'metamodel_version': '1.12.0',
     'name': 'tmo',
     'prefixes': {'legacy_tmo': {'prefix_prefix': 'legacy_tmo',
                                 'prefix_reference': 'http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#'},
                  'linkml': {'prefix_prefix': 'linkml',
                             'prefix_reference': 'https://w3id.org/linkml/'},
                  'tmo': {'prefix_prefix': 'tmo',
                          'prefix_reference': 'https://w3id.org/semanticdesktop/tmo#'}},
     'see_also': ['https://oscaf.sourceforge.net/tmo.html',
                  'https://semanticdesktop.link/original/oscaf/tmo.html'],
     'slots': {'abilityCarrier': {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
                                  'description': 'The source gives no description.',
                                  'domain': 'AbilityCarrierInvolvement',
                                  'domain_of': ['AbilityCarrierInvolvement'],
                                  'exact_mappings': ['legacy_tmo:abilityCarrier'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                  'multivalued': False,
                                  'name': 'abilityCarrier',
                                  'range': 'AbilityCarrier',
                                  'required': True,
                                  'slot_uri': 'tmo:abilityCarrier',
                                  'title': 'abilityCarrier'},
               'abilityCarrierInvolvement': {'description': 'The source gives no '
                                                            'description.',
                                             'domain': 'Task',
                                             'domain_of': ['Task'],
                                             'exact_mappings': ['legacy_tmo:abilityCarrierInvolvement'],
                                             'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                             'inverse': 'abilityCarrierTask',
                                             'multivalued': True,
                                             'name': 'abilityCarrierInvolvement',
                                             'range': 'AbilityCarrierInvolvement',
                                             'required': False,
                                             'slot_uri': 'tmo:abilityCarrierInvolvement',
                                             'title': 'abilityCarrierInvolvement'},
               'abilityCarrierRole': {'description': 'The source gives no '
                                                     'description.',
                                      'domain': 'AbilityCarrierInvolvement',
                                      'domain_of': ['AbilityCarrierInvolvement'],
                                      'exact_mappings': ['legacy_tmo:abilityCarrierRole'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                      'is_a': 'stateTypeRole',
                                      'multivalued': False,
                                      'name': 'abilityCarrierRole',
                                      'range': 'AbilityCarrierRole',
                                      'required': True,
                                      'slot_uri': 'tmo:abilityCarrierRole',
                                      'title': 'abilityCarrierRole'},
               'abilityCarrierTask': {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
                                      'description': 'The source gives no '
                                                     'description.',
                                      'domain': 'AbilityCarrierInvolvement',
                                      'domain_of': ['AbilityCarrierInvolvement'],
                                      'exact_mappings': ['legacy_tmo:abilityCarrierTask'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                      'inverse': 'abilityCarrierInvolvement',
                                      'multivalued': False,
                                      'name': 'abilityCarrierTask',
                                      'range': 'Task',
                                      'required': False,
                                      'slot_uri': 'tmo:abilityCarrierTask',
                                      'title': 'abilityCarrierTask'},
               'actualCompletion': {'description': 'The source gives no '
                                                   'description.',
                                    'domain': 'Task',
                                    'domain_of': ['Task'],
                                    'exact_mappings': ['legacy_tmo:actualCompletion'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                    'is_a': 'progress',
                                    'multivalued': False,
                                    'name': 'actualCompletion',
                                    'range': 'string',
                                    'required': False,
                                    'slot_uri': 'tmo:actualCompletion',
                                    'title': 'actualCompletion'},
               'actualEndTime': {'description': 'The source gives no description.',
                                 'domain': 'Task',
                                 'domain_of': ['Task'],
                                 'exact_mappings': ['legacy_tmo:actualEndTime'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                 'is_a': 'actualTime',
                                 'mixins': ['endTime'],
                                 'multivalued': False,
                                 'name': 'actualEndTime',
                                 'range': 'datetime',
                                 'required': False,
                                 'slot_uri': 'tmo:actualEndTime',
                                 'title': 'actualEndTime'},
               'actualStartTime': {'description': 'The source gives no '
                                                  'description.',
                                   'domain': 'Task',
                                   'domain_of': ['Task'],
                                   'exact_mappings': ['legacy_tmo:actualStartTime'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                   'is_a': 'actualTime',
                                   'mixins': ['startTime'],
                                   'multivalued': False,
                                   'name': 'actualStartTime',
                                   'range': 'datetime',
                                   'required': False,
                                   'slot_uri': 'tmo:actualStartTime',
                                   'title': 'actualStartTime'},
               'actualTime': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                  'value': 'false'}},
                              'description': 'The source gives no description.',
                              'exact_mappings': ['legacy_tmo:actualTime'],
                              'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                              'is_a': 'dateTime',
                              'multivalued': False,
                              'name': 'actualTime',
                              'range': 'datetime',
                              'required': False,
                              'slot_uri': 'tmo:actualTime',
                              'title': 'actualTime'},
               'attachment': {'description': 'connects a Task with an Attachment '
                                             'object. Attachments are associations '
                                             'of Things.',
                              'domain': 'Task',
                              'domain_of': ['Task'],
                              'exact_mappings': ['legacy_tmo:attachment'],
                              'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                              'inverse': 'attachmentTask',
                              'multivalued': True,
                              'name': 'attachment',
                              'range': 'Attachment',
                              'required': False,
                              'slot_uri': 'tmo:attachment',
                              'title': 'attachment'},
               'attachmentReference': {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
                                       'description': 'The source gives no '
                                                      'description.',
                                       'domain': 'Attachment',
                                       'domain_of': ['Attachment'],
                                       'exact_mappings': ['legacy_tmo:attachmentReference'],
                                       'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                       'multivalued': False,
                                       'name': 'attachmentReference',
                                       'range': 'Resource',
                                       'required': True,
                                       'slot_uri': 'tmo:attachmentReference',
                                       'title': 'attachmentReference'},
               'attachmentRole': {'description': 'The source gives no description.',
                                  'domain': 'Attachment',
                                  'domain_of': ['Attachment'],
                                  'exact_mappings': ['legacy_tmo:attachmentRole'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                  'is_a': 'stateTypeRole',
                                  'multivalued': False,
                                  'name': 'attachmentRole',
                                  'range': 'AttachmentRole',
                                  'required': False,
                                  'slot_uri': 'tmo:attachmentRole',
                                  'title': 'attachmentRole'},
               'attachmentTask': {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
                                  'description': 'Inverse of attachment, connects '
                                                 'an Attachment Association to the '
                                                 'associated Task. Is required for '
                                                 'every instance of Attachment.',
                                  'domain': 'Attachment',
                                  'domain_of': ['Attachment'],
                                  'exact_mappings': ['legacy_tmo:attachmentTask'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                  'inverse': 'attachment',
                                  'multivalued': False,
                                  'name': 'attachmentTask',
                                  'range': 'Task',
                                  'required': False,
                                  'slot_uri': 'tmo:attachmentTask',
                                  'title': 'attachmentTask'},
               'containsTask': {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#hasPart'],
                                'description': 'The source gives no description.',
                                'domain': 'TaskContainer',
                                'domain_of': ['TaskContainer'],
                                'exact_mappings': ['legacy_tmo:containsTask'],
                                'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                'multivalued': True,
                                'name': 'containsTask',
                                'range': 'Task',
                                'required': False,
                                'slot_uri': 'tmo:containsTask',
                                'title': 'containsTask'},
               'contextTask': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                   'value': 'false'}},
                               'description': 'The source gives no description.',
                               'exact_mappings': ['legacy_tmo:contextTask'],
                               'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                               'inverse': 'contextThread',
                               'multivalued': False,
                               'name': 'contextTask',
                               'range': 'Task',
                               'required': False,
                               'slot_uri': 'tmo:contextTask',
                               'title': 'contextTask'},
               'contextThread': {'annotations': {'range_term': {'tag': 'range_term',
                                                                'value': 'http://ontologies.opendfki.de/repos/ontologies/wcon/workcontext#MediumTermContextThread'}},
                                 'description': 'The source gives no description.',
                                 'domain': 'Task',
                                 'domain_of': ['Task'],
                                 'exact_mappings': ['legacy_tmo:contextThread'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                 'inverse': 'contextTask',
                                 'multivalued': False,
                                 'name': 'contextThread',
                                 'range': 'Resource',
                                 'required': False,
                                 'slot_uri': 'tmo:contextThread',
                                 'title': 'contextThread'},
               'createdBy': {'annotations': {'range_term': {'tag': 'range_term',
                                                            'value': 'https://w3id.org/semanticdesktop/pimo#Person'}},
                             'description': 'The source gives no description.',
                             'domain': 'Attachment',
                             'domain_of': ['Attachment'],
                             'exact_mappings': ['legacy_tmo:createdBy'],
                             'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                             'multivalued': False,
                             'name': 'createdBy',
                             'range': 'Resource',
                             'required': False,
                             'slot_uri': 'tmo:createdBy',
                             'title': 'createdBy'},
               'dateTime': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                'value': 'false'}},
                            'description': 'dateTime subsumes various properties '
                                           'with Range XMLSchema:dateTime. If '
                                           'possible they are further grouped by '
                                           '"abstract" properties.',
                            'exact_mappings': ['legacy_tmo:dateTime'],
                            'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                            'multivalued': False,
                            'name': 'dateTime',
                            'range': 'datetime',
                            'required': False,
                            'slot_uri': 'tmo:dateTime',
                            'title': 'dateTime'},
               'delegability': {'description': 'The source gives no description.',
                                'domain': 'Task',
                                'domain_of': ['Task'],
                                'exact_mappings': ['legacy_tmo:delegability'],
                                'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                'is_a': 'timemanagement',
                                'multivalued': False,
                                'name': 'delegability',
                                'range': 'Delegability',
                                'required': False,
                                'slot_uri': 'tmo:delegability',
                                'title': 'delegability'},
               'dependency': {'description': 'The source gives no description.',
                              'domain': 'Task',
                              'domain_of': ['Task'],
                              'exact_mappings': ['legacy_tmo:dependency'],
                              'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                              'multivalued': True,
                              'name': 'dependency',
                              'range': 'TaskDependency',
                              'required': False,
                              'slot_uri': 'tmo:dependency',
                              'title': 'dependency'},
               'dependencyDescription': {'annotations': {'range_declared': {'tag': 'range_declared',
                                                                            'value': 'false'}},
                                         'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/08/15/nao#description'],
                                         'description': 'Endusers can clarify why '
                                                        'they created a depedency.',
                                         'domain': 'TaskDependency',
                                         'domain_of': ['TaskDependency'],
                                         'exact_mappings': ['legacy_tmo:dependencyDescription'],
                                         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                         'multivalued': False,
                                         'name': 'dependencyDescription',
                                         'range': 'Resource',
                                         'required': False,
                                         'slot_uri': 'tmo:dependencyDescription',
                                         'title': 'dependencyDescription'},
               'dependencyMemberA': {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
                                     'description': 'The semantic of this relation '
                                                    'is defined in the sublclass '
                                                    'of undirected Dependency on '
                                                    'which this property is '
                                                    'stated. (The subject of the '
                                                    'statment where this property '
                                                    'is expressed)',
                                     'domain': 'TaskDependency',
                                     'domain_of': ['TaskDependency'],
                                     'exact_mappings': ['legacy_tmo:dependencyMemberA'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                     'is_a': 'taskReference',
                                     'multivalued': False,
                                     'name': 'dependencyMemberA',
                                     'range': 'Task',
                                     'required': True,
                                     'slot_uri': 'tmo:dependencyMemberA',
                                     'title': 'dependencyMemberA'},
               'dependencyMemberB': {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
                                     'description': 'The semantic of this relation '
                                                    'is defined in the sublclass '
                                                    'of undirected Dependency on '
                                                    'which this property is '
                                                    'stated. (The subject of the '
                                                    'statment where this property '
                                                    'is expressed)',
                                     'domain': 'TaskDependency',
                                     'domain_of': ['TaskDependency'],
                                     'exact_mappings': ['legacy_tmo:dependencyMemberB'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                     'is_a': 'taskReference',
                                     'multivalued': False,
                                     'name': 'dependencyMemberB',
                                     'range': 'Task',
                                     'required': True,
                                     'slot_uri': 'tmo:dependencyMemberB',
                                     'title': 'dependencyMemberB'},
               'dependencyOrderNumber': {'description': 'The source gives no '
                                                        'description.',
                                         'domain': 'TaskDependency',
                                         'domain_of': ['TaskDependency'],
                                         'exact_mappings': ['legacy_tmo:dependencyOrderNumber'],
                                         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                         'multivalued': False,
                                         'name': 'dependencyOrderNumber',
                                         'range': 'integer',
                                         'required': True,
                                         'slot_uri': 'tmo:dependencyOrderNumber',
                                         'title': 'dependencyOrderNumber'},
               'dependencyType': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                      'value': 'false'}},
                                  'description': 'The source gives no description.',
                                  'exact_mappings': ['legacy_tmo:dependencyType'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                  'multivalued': False,
                                  'name': 'dependencyType',
                                  'range': 'Resource',
                                  'required': True,
                                  'slot_uri': 'tmo:dependencyType',
                                  'title': 'dependencyType'},
               'dueDate': {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#taskDueTime'],
                           'description': 'The source gives no description.',
                           'domain': 'Task',
                           'domain_of': ['Task'],
                           'exact_mappings': ['legacy_tmo:dueDate'],
                           'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                           'is_a': 'dateTime',
                           'multivalued': False,
                           'name': 'dueDate',
                           'range': 'datetime',
                           'required': False,
                           'slot_uri': 'tmo:dueDate',
                           'title': 'dueDate'},
               'endTime': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                               'value': 'false'}},
                           'description': 'The source gives no description.',
                           'exact_mappings': ['legacy_tmo:endTime'],
                           'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                           'is_a': 'dateTime',
                           'multivalued': False,
                           'name': 'endTime',
                           'range': 'datetime',
                           'required': False,
                           'slot_uri': 'tmo:endTime',
                           'title': 'endTime'},
               'importance': {'description': 'The source gives no description.',
                              'domain': 'Task',
                              'domain_of': ['Task'],
                              'exact_mappings': ['legacy_tmo:importance'],
                              'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                              'is_a': 'timemanagement',
                              'multivalued': False,
                              'name': 'importance',
                              'range': 'Importance',
                              'required': False,
                              'slot_uri': 'tmo:importance',
                              'title': 'importance'},
               'indexPosition': {'description': 'The source gives no description.',
                                 'domain': 'Task',
                                 'domain_of': ['Task'],
                                 'exact_mappings': ['legacy_tmo:indexPosition'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                 'multivalued': False,
                                 'name': 'indexPosition',
                                 'range': 'string',
                                 'required': False,
                                 'slot_uri': 'tmo:indexPosition',
                                 'title': 'indexPosition'},
               'involvedPerson': {'annotations': {'range_term': {'tag': 'range_term',
                                                                 'value': 'https://w3id.org/semanticdesktop/pimo#Person'}},
                                  'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
                                  'description': 'The source gives no description.',
                                  'domain': 'PersonInvolvement',
                                  'domain_of': ['PersonInvolvement'],
                                  'exact_mappings': ['legacy_tmo:involvedPerson'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                  'multivalued': False,
                                  'name': 'involvedPerson',
                                  'range': 'Resource',
                                  'required': True,
                                  'slot_uri': 'tmo:involvedPerson',
                                  'title': 'involvedPerson'},
               'involvedPersonRole': {'description': 'The source gives no '
                                                     'description.',
                                      'domain': 'PersonInvolvement',
                                      'domain_of': ['PersonInvolvement'],
                                      'exact_mappings': ['legacy_tmo:involvedPersonRole'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                      'is_a': 'stateTypeRole',
                                      'multivalued': False,
                                      'name': 'involvedPersonRole',
                                      'range': 'PersonInvolvementRole',
                                      'required': True,
                                      'slot_uri': 'tmo:involvedPersonRole',
                                      'title': 'involvedPersonRole'},
               'involvedPersonTask': {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
                                      'description': 'The source gives no '
                                                     'description.',
                                      'domain': 'PersonInvolvement',
                                      'domain_of': ['PersonInvolvement'],
                                      'exact_mappings': ['legacy_tmo:involvedPersonTask'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                      'inverse': 'involvedPersons',
                                      'multivalued': False,
                                      'name': 'involvedPersonTask',
                                      'range': 'Task',
                                      'required': False,
                                      'slot_uri': 'tmo:involvedPersonTask',
                                      'title': 'involvedPersonTask'},
               'involvedPersons': {'description': 'The source gives no '
                                                  'description.',
                                   'domain': 'Task',
                                   'domain_of': ['Task'],
                                   'exact_mappings': ['legacy_tmo:involvedPersons'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                   'inverse': 'involvedPersonTask',
                                   'multivalued': True,
                                   'name': 'involvedPersons',
                                   'range': 'PersonInvolvement',
                                   'required': False,
                                   'slot_uri': 'tmo:involvedPersons',
                                   'title': 'involvedPersons'},
               'lastReviewDate': {'description': 'The source gives no description.',
                                  'domain': 'Task',
                                  'domain_of': ['Task'],
                                  'exact_mappings': ['legacy_tmo:lastReviewDate'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                  'is_a': 'dateTime',
                                  'multivalued': False,
                                  'name': 'lastReviewDate',
                                  'range': 'datetime',
                                  'required': False,
                                  'slot_uri': 'tmo:lastReviewDate',
                                  'title': 'lastReviewDate'},
               'logEntry': {'description': 'The source gives no description.',
                            'domain': 'Task',
                            'domain_of': ['Task'],
                            'exact_mappings': ['legacy_tmo:logEntry'],
                            'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                            'multivalued': True,
                            'name': 'logEntry',
                            'range': 'Resource',
                            'required': False,
                            'slot_uri': 'tmo:logEntry',
                            'title': 'logEntry'},
               'nextReviewIntervall': {'description': 'The source gives no '
                                                      'description.',
                                       'domain': 'Task',
                                       'domain_of': ['Task'],
                                       'exact_mappings': ['legacy_tmo:nextReviewIntervall'],
                                       'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                       'multivalued': False,
                                       'name': 'nextReviewIntervall',
                                       'range': 'integer',
                                       'required': False,
                                       'slot_uri': 'tmo:nextReviewIntervall',
                                       'title': 'nextReviewIntervall'},
               'priority': {'description': 'The source gives no description.',
                            'domain': 'Task',
                            'domain_of': ['Task'],
                            'exact_mappings': ['legacy_tmo:priority'],
                            'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                            'is_a': 'timemanagement',
                            'multivalued': False,
                            'name': 'priority',
                            'range': 'Priority',
                            'required': False,
                            'slot_uri': 'tmo:priority',
                            'title': 'priority'},
               'progress': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                'value': 'false'}},
                            'description': 'The source gives no description.',
                            'exact_mappings': ['legacy_tmo:progress'],
                            'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                            'multivalued': False,
                            'name': 'progress',
                            'range': 'string',
                            'required': False,
                            'slot_uri': 'tmo:progress',
                            'title': 'progress'},
               'receiveDateTime': {'description': 'The source gives no '
                                                  'description.',
                                   'domain': 'TaskTransmission',
                                   'domain_of': ['TaskTransmission'],
                                   'exact_mappings': ['legacy_tmo:receiveDateTime'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                   'is_a': 'dateTime',
                                   'multivalued': False,
                                   'name': 'receiveDateTime',
                                   'range': 'datetime',
                                   'required': False,
                                   'slot_uri': 'tmo:receiveDateTime',
                                   'title': 'receiveDateTime'},
               'sendDateTime': {'description': 'The source gives no description.',
                                'domain': 'TaskTransmission',
                                'domain_of': ['TaskTransmission'],
                                'exact_mappings': ['legacy_tmo:sendDateTime'],
                                'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                'is_a': 'dateTime',
                                'multivalued': False,
                                'name': 'sendDateTime',
                                'range': 'datetime',
                                'required': False,
                                'slot_uri': 'tmo:sendDateTime',
                                'title': 'sendDateTime'},
               'startTime': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                 'value': 'false'}},
                             'description': 'The source gives no description.',
                             'exact_mappings': ['legacy_tmo:startTime'],
                             'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                             'is_a': 'dateTime',
                             'multivalued': False,
                             'name': 'startTime',
                             'range': 'datetime',
                             'required': False,
                             'slot_uri': 'tmo:startTime',
                             'title': 'startTime'},
               'stateTypeRole': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                     'value': 'false'}},
                                 'description': 'The source gives no description.',
                                 'exact_mappings': ['legacy_tmo:stateTypeRole'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                 'multivalued': False,
                                 'name': 'stateTypeRole',
                                 'range': 'Resource',
                                 'required': False,
                                 'slot_uri': 'tmo:stateTypeRole',
                                 'title': 'stateTypeRole'},
               'subTask': {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#hasPart'],
                           'description': 'The source gives no description.',
                           'domain': 'Task',
                           'domain_of': ['Task'],
                           'exact_mappings': ['legacy_tmo:subTask'],
                           'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                           'inverse': 'superTask',
                           'multivalued': True,
                           'name': 'subTask',
                           'range': 'Task',
                           'required': False,
                           'slot_uri': 'tmo:subTask',
                           'title': 'subTask'},
               'subTaskOrdering': {'annotations': {'range_term': {'tag': 'range_term',
                                                                  'value': 'http://www.w3.org/1999/02/22-rdf-syntax-ns#List'}},
                                   'description': 'Ordering of the subtasks listed '
                                                  'in the tmo:subTasks property of '
                                                  'this Task. This is only for '
                                                  'ordering/sorting in GUIs, the '
                                                  'semantic relation is defined in '
                                                  'subTasks, and if this and '
                                                  'subTasks differ, subTasks is '
                                                  'the correct list.',
                                   'domain': 'Task',
                                   'domain_of': ['Task'],
                                   'exact_mappings': ['legacy_tmo:subTaskOrdering'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                   'multivalued': False,
                                   'name': 'subTaskOrdering',
                                   'range': 'Resource',
                                   'required': False,
                                   'slot_uri': 'tmo:subTaskOrdering',
                                   'title': 'subTaskOrdering'},
               'superTask': {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#partOf'],
                             'description': 'The source gives no description.',
                             'domain': 'Task',
                             'domain_of': ['Task'],
                             'exact_mappings': ['legacy_tmo:superTask'],
                             'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                             'inverse': 'subTask',
                             'is_a': 'taskReference',
                             'multivalued': False,
                             'name': 'superTask',
                             'range': 'Task',
                             'required': False,
                             'slot_uri': 'tmo:superTask',
                             'title': 'superTask'},
               'targetCompletion': {'description': 'The source gives no '
                                                   'description.',
                                    'domain': 'Task',
                                    'domain_of': ['Task'],
                                    'exact_mappings': ['legacy_tmo:targetCompletion'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                    'is_a': 'progress',
                                    'multivalued': False,
                                    'name': 'targetCompletion',
                                    'range': 'string',
                                    'required': False,
                                    'slot_uri': 'tmo:targetCompletion',
                                    'title': 'targetCompletion'},
               'targetEndTime': {'description': 'The source gives no description.',
                                 'domain': 'Task',
                                 'domain_of': ['Task'],
                                 'exact_mappings': ['legacy_tmo:targetEndTime'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                 'is_a': 'endTime',
                                 'mixins': ['targetTime'],
                                 'multivalued': False,
                                 'name': 'targetEndTime',
                                 'range': 'datetime',
                                 'required': False,
                                 'slot_uri': 'tmo:targetEndTime',
                                 'title': 'targetEndTime'},
               'targetStartTime': {'description': 'The source gives no '
                                                  'description.',
                                   'domain': 'Task',
                                   'domain_of': ['Task'],
                                   'exact_mappings': ['legacy_tmo:targetStartTime'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                   'is_a': 'startTime',
                                   'mixins': ['targetTime'],
                                   'multivalued': False,
                                   'name': 'targetStartTime',
                                   'range': 'datetime',
                                   'required': False,
                                   'slot_uri': 'tmo:targetStartTime',
                                   'title': 'targetStartTime'},
               'targetTime': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                  'value': 'false'}},
                              'description': 'The source gives no description.',
                              'exact_mappings': ['legacy_tmo:targetTime'],
                              'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                              'is_a': 'dateTime',
                              'multivalued': False,
                              'name': 'targetTime',
                              'range': 'datetime',
                              'required': False,
                              'slot_uri': 'tmo:targetTime',
                              'title': 'targetTime'},
               'taskDescription': {'annotations': {'range_declared': {'tag': 'range_declared',
                                                                      'value': 'false'}},
                                   'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/08/15/nao#description'],
                                   'description': 'The task description helps '
                                                  'users to understand the goal '
                                                  'and the proceeding of a task. '
                                                  'It can also describe the '
                                                  'context of a task. The task '
                                                  'description is composed at '
                                                  'minimum of a summary of what is '
                                                  'done to reach the goal. The '
                                                  'task description is the main '
                                                  'source for identifying related '
                                                  'information, e.g., suitable '
                                                  'patterns.\n'
                                                  'A Task Description can be '
                                                  'either an informal, described '
                                                  'textual content '
                                                  '(?TextualDescription) or it can '
                                                  'be a more formally structured '
                                                  'representation '
                                                  '(àFormalDescription).\n'
                                                  'Technology considerations: '
                                                  'Informal descriptions allow for '
                                                  'text similarity processing, a '
                                                  'formal description allows for '
                                                  'applying case based similarity '
                                                  'measures.',
                                   'domain': 'Task',
                                   'domain_of': ['Task'],
                                   'exact_mappings': ['legacy_tmo:taskDescription'],
                                   'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                   'multivalued': False,
                                   'name': 'taskDescription',
                                   'range': 'Resource',
                                   'required': False,
                                   'slot_uri': 'tmo:taskDescription',
                                   'title': 'taskDescription'},
               'taskGoal': {'description': 'The source gives no description.',
                            'domain': 'Task',
                            'domain_of': ['Task'],
                            'exact_mappings': ['legacy_tmo:taskGoal'],
                            'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                            'multivalued': True,
                            'name': 'taskGoal',
                            'range': 'Resource',
                            'required': False,
                            'slot_uri': 'tmo:taskGoal',
                            'title': 'taskGoal'},
               'taskId': {'description': 'The Task Identifier allows a unique '
                                         'identification of a task object within '
                                         'the range of all Nepomuk objects.\n'
                                         'The Task Identifier is automatically '
                                         'generated during the creation of a task. '
                                         'The generation of identifiers (IDs) is a '
                                         'Nepomuk architecture issue '
                                         '(Wp2000/WP6000).',
                          'domain': 'Task',
                          'domain_of': ['Task'],
                          'exact_mappings': ['legacy_tmo:taskId'],
                          'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                          'multivalued': False,
                          'name': 'taskId',
                          'range': 'string',
                          'required': True,
                          'slot_uri': 'tmo:taskId',
                          'title': 'taskId'},
               'taskName': {'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/08/15/nao#prefLabel'],
                            'description': 'The Task Name helps the user to '
                                           'identify a task in a list. It should '
                                           'be expressive enough to give a '
                                           'meaningful recognition. Details should '
                                           'be written in the description '
                                           'attribute instead. A name attribute is '
                                           'not allowed to contain line breaks.',
                            'domain': 'Task',
                            'domain_of': ['Task'],
                            'exact_mappings': ['legacy_tmo:taskName'],
                            'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                            'multivalued': False,
                            'name': 'taskName',
                            'range': 'string',
                            'required': False,
                            'slot_uri': 'tmo:taskName',
                            'title': 'taskName'},
               'taskPrivacyState': {'description': 'For the separation between '
                                                   'professional and private '
                                                   'purpose of a task, this '
                                                   'attribute provides with the '
                                                   'values "professional/private" '
                                                   'a high level separation of '
                                                   'privacy in terms of setting '
                                                   'distribution rights to other '
                                                   'users for the task.\n'
                                                   'This separation may arise as a '
                                                   'general Nepomuk issue and may '
                                                   'therefore be handled in '
                                                   'conjunction with a privacy '
                                                   'preserving SSD architecture.',
                                    'domain': 'Task',
                                    'domain_of': ['Task'],
                                    'exact_mappings': ['legacy_tmo:taskPrivacyState'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                    'is_a': 'stateTypeRole',
                                    'multivalued': False,
                                    'name': 'taskPrivacyState',
                                    'range': 'TaskPrivacyState',
                                    'required': False,
                                    'slot_uri': 'tmo:taskPrivacyState',
                                    'title': 'taskPrivacyState'},
               'taskReference': {'description': 'The source gives no description.',
                                 'domain': 'Task',
                                 'domain_of': ['Task'],
                                 'exact_mappings': ['legacy_tmo:taskReference'],
                                 'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                 'multivalued': False,
                                 'name': 'taskReference',
                                 'range': 'Task',
                                 'required': False,
                                 'slot_uri': 'tmo:taskReference',
                                 'title': 'taskReference'},
               'taskSource': {'description': 'here can be stated from which '
                                             'sources a task was derived. e.g from '
                                             'another task or from an task pattern',
                              'domain': 'Task',
                              'domain_of': ['Task'],
                              'exact_mappings': ['legacy_tmo:taskSource'],
                              'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                              'is_a': 'taskReference',
                              'multivalued': False,
                              'name': 'taskSource',
                              'range': 'Resource',
                              'required': False,
                              'slot_uri': 'tmo:taskSource',
                              'title': 'taskSource'},
               'taskState': {'description': 'The task state describes the current '
                                            'state of the task as described in '
                                            'Section 5.2.7.',
                             'domain': 'Task',
                             'domain_of': ['Task'],
                             'exact_mappings': ['legacy_tmo:taskState'],
                             'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                             'is_a': 'stateTypeRole',
                             'multivalued': False,
                             'name': 'taskState',
                             'range': 'TaskState',
                             'required': True,
                             'slot_uri': 'tmo:taskState',
                             'title': 'taskState'},
               'taskStateChangesFrom': {'description': 'The source gives no '
                                                       'description.',
                                        'domain': 'TaskState',
                                        'domain_of': ['TaskState'],
                                        'exact_mappings': ['legacy_tmo:taskStateChangesFrom'],
                                        'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                        'is_a': 'stateTypeRole',
                                        'multivalued': False,
                                        'name': 'taskStateChangesFrom',
                                        'range': 'TaskState',
                                        'required': False,
                                        'slot_uri': 'tmo:taskStateChangesFrom',
                                        'title': 'taskStateChangesFrom'},
               'taskStateChangesTo': {'description': 'The source gives no '
                                                     'description.',
                                      'domain': 'TaskState',
                                      'domain_of': ['TaskState'],
                                      'exact_mappings': ['legacy_tmo:taskStateChangesTo'],
                                      'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                      'is_a': 'stateTypeRole',
                                      'multivalued': False,
                                      'name': 'taskStateChangesTo',
                                      'range': 'TaskState',
                                      'required': False,
                                      'slot_uri': 'tmo:taskStateChangesTo',
                                      'title': 'taskStateChangesTo'},
               'taskTransmission': {'description': 'The source gives no '
                                                   'description.',
                                    'domain': 'Task',
                                    'domain_of': ['Task'],
                                    'exact_mappings': ['legacy_tmo:taskTransmission'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                    'inverse': 'transmissionTask',
                                    'multivalued': True,
                                    'name': 'taskTransmission',
                                    'range': 'TaskTransmission',
                                    'required': False,
                                    'slot_uri': 'tmo:taskTransmission',
                                    'title': 'taskTransmission'},
               'timemanagement': {'annotations': {'domain_declared': {'tag': 'domain_declared',
                                                                      'value': 'false'}},
                                  'description': 'The source gives no description.',
                                  'exact_mappings': ['legacy_tmo:timemanagement'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                  'multivalued': False,
                                  'name': 'timemanagement',
                                  'range': 'string',
                                  'required': False,
                                  'slot_uri': 'tmo:timemanagement',
                                  'title': 'timemanagement'},
               'transmissionFrom': {'annotations': {'range_term': {'tag': 'range_term',
                                                                   'value': 'https://w3id.org/semanticdesktop/pimo#Person'}},
                                    'description': 'The source gives no '
                                                   'description.',
                                    'domain': 'TaskTransmission',
                                    'domain_of': ['TaskTransmission'],
                                    'exact_mappings': ['legacy_tmo:transmissionFrom'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                    'multivalued': False,
                                    'name': 'transmissionFrom',
                                    'range': 'Resource',
                                    'required': True,
                                    'slot_uri': 'tmo:transmissionFrom',
                                    'title': 'transmissionFrom'},
               'transmissionState': {'description': 'The source gives no '
                                                    'description.',
                                     'domain': 'TaskTransmission',
                                     'domain_of': ['TaskTransmission'],
                                     'exact_mappings': ['legacy_tmo:transmissionState'],
                                     'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                     'is_a': 'stateTypeRole',
                                     'multivalued': False,
                                     'name': 'transmissionState',
                                     'range': 'TransmissionState',
                                     'required': True,
                                     'slot_uri': 'tmo:transmissionState',
                                     'title': 'transmissionState'},
               'transmissionStateChangesFrom': {'description': 'The source gives '
                                                               'no description.',
                                                'domain': 'TransmissionState',
                                                'domain_of': ['TransmissionState'],
                                                'exact_mappings': ['legacy_tmo:transmissionStateChangesFrom'],
                                                'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                                'is_a': 'stateTypeRole',
                                                'multivalued': False,
                                                'name': 'transmissionStateChangesFrom',
                                                'range': 'TransmissionState',
                                                'required': False,
                                                'slot_uri': 'tmo:transmissionStateChangesFrom',
                                                'title': 'transmissionStateChangesFrom'},
               'transmissionStateChangesTo': {'description': 'The source gives no '
                                                             'description.',
                                              'domain': 'TransmissionState',
                                              'domain_of': ['TransmissionState'],
                                              'exact_mappings': ['legacy_tmo:transmissionStateChangesTo'],
                                              'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                              'is_a': 'stateTypeRole',
                                              'multivalued': False,
                                              'name': 'transmissionStateChangesTo',
                                              'range': 'TransmissionState',
                                              'required': False,
                                              'slot_uri': 'tmo:transmissionStateChangesTo',
                                              'title': 'transmissionStateChangesTo'},
               'transmissionTask': {'description': 'The source gives no '
                                                   'description.',
                                    'domain': 'TaskTransmission',
                                    'domain_of': ['TaskTransmission'],
                                    'exact_mappings': ['legacy_tmo:transmissionTask'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                    'inverse': 'taskTransmission',
                                    'is_a': 'taskReference',
                                    'multivalued': False,
                                    'name': 'transmissionTask',
                                    'range': 'Task',
                                    'required': True,
                                    'slot_uri': 'tmo:transmissionTask',
                                    'title': 'transmissionTask'},
               'transmissionTo': {'annotations': {'range_term': {'tag': 'range_term',
                                                                 'value': 'https://w3id.org/semanticdesktop/pimo#Person'}},
                                  'description': 'The source gives no description.',
                                  'domain': 'TaskTransmission',
                                  'domain_of': ['TaskTransmission'],
                                  'exact_mappings': ['legacy_tmo:transmissionTo'],
                                  'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                  'multivalued': False,
                                  'name': 'transmissionTo',
                                  'range': 'Resource',
                                  'required': True,
                                  'slot_uri': 'tmo:transmissionTo',
                                  'title': 'transmissionTo'},
               'transmissionType': {'description': 'The source gives no '
                                                   'description.',
                                    'domain': 'TaskTransmission',
                                    'domain_of': ['TaskTransmission'],
                                    'exact_mappings': ['legacy_tmo:transmissionType'],
                                    'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                                    'is_a': 'stateTypeRole',
                                    'multivalued': False,
                                    'name': 'transmissionType',
                                    'range': 'TransmissionType',
                                    'required': True,
                                    'slot_uri': 'tmo:transmissionType',
                                    'title': 'transmissionType'},
               'urgency': {'description': 'The source gives no description.',
                           'domain': 'Task',
                           'domain_of': ['Task'],
                           'exact_mappings': ['legacy_tmo:urgency'],
                           'from_schema': 'https://w3id.org/semanticdesktop/tmo',
                           'is_a': 'timemanagement',
                           'multivalued': False,
                           'name': 'urgency',
                           'range': 'Urgency',
                           'required': False,
                           'slot_uri': 'tmo:urgency',
                           'title': 'urgency'}},
     'source': 'https://sources.debian.org/data/main/s/shared-desktop-ontologies/0.11.0-1/tmo/tmo.trig.in',
     'source_file': 'src/semanticdesktop/schema/tmo.yaml',
     'title': 'TMO vocabulary',
     'version': '0.1.0'} )

class AbilityCarrierRoleEnum(str, Enum):
    """
    Individuals of the class AbilityCarrierRole.
    """
    TMO_Instance_AbilityCarrierRole_Requested = "TMO_Instance_AbilityCarrierRole_Requested"
    """
    The source gives no description.
    """
    TMO_Instance_AbilityCarrierRole_Required = "TMO_Instance_AbilityCarrierRole_Required"
    """
    The source gives no description.
    """
    TMO_Instance_AbilityCarrierRole_Used = "TMO_Instance_AbilityCarrierRole_Used"
    """
    The source gives no description.
    """


class AttachmentRoleEnum(str, Enum):
    """
    Individuals of the class AttachmentRole.
    """
    TMO_Instance_AttachmentRole_Desired_Requested = "TMO_Instance_AttachmentRole_Desired_Requested"
    """
    The source gives no description.
    """
    TMO_Instance_AttachmentRole_Related = "TMO_Instance_AttachmentRole_Related"
    """
    The source gives no description.
    """
    TMO_Instance_AttachmentRole_Required = "TMO_Instance_AttachmentRole_Required"
    """
    The source gives no description.
    """
    TMO_Instance_AttachmentRole_Used = "TMO_Instance_AttachmentRole_Used"
    """
    The source gives no description.
    """


class DelegabilityEnum(str, Enum):
    """
    Individuals of the class Delegability.
    """
    TMO_Instance_Delegability_High = "TMO_Instance_Delegability_High"
    """
    The source gives no description.
    """
    TMO_Instance_Delegability_Low = "TMO_Instance_Delegability_Low"
    """
    The source gives no description.
    """
    TMO_Instance_Delegability_Medium = "TMO_Instance_Delegability_Medium"
    """
    The source gives no description.
    """
    TMO_Instance_Delegability_Never = "TMO_Instance_Delegability_Never"
    """
    The source gives no description.
    """
    TMO_Instance_Delegability_Unrestricted = "TMO_Instance_Delegability_Unrestricted"
    """
    The source gives no description.
    """


class ImportanceEnum(str, Enum):
    """
    Individuals of the class Importance.
    """
    TMO_Instance_Importance_01 = "TMO_Instance_Importance_01"
    """
    The source gives no description.
    """
    TMO_Instance_Importance_02 = "TMO_Instance_Importance_02"
    """
    The source gives no description.
    """
    TMO_Instance_Importance_03 = "TMO_Instance_Importance_03"
    """
    The source gives no description.
    """
    TMO_Instance_Importance_04 = "TMO_Instance_Importance_04"
    """
    The source gives no description.
    """
    TMO_Instance_Importance_05 = "TMO_Instance_Importance_05"
    """
    The source gives no description.
    """
    TMO_Instance_Importance_06 = "TMO_Instance_Importance_06"
    """
    The source gives no description.
    """
    TMO_Instance_Importance_07 = "TMO_Instance_Importance_07"
    """
    The source gives no description.
    """
    TMO_Instance_Importance_08 = "TMO_Instance_Importance_08"
    """
    The source gives no description.
    """
    TMO_Instance_Importance_09 = "TMO_Instance_Importance_09"
    """
    The source gives no description.
    """
    TMO_Instance_Importance_10 = "TMO_Instance_Importance_10"
    """
    The source gives no description.
    """


class PersonInvolvementRoleEnum(str, Enum):
    """
    Individuals of the class PersonInvolvementRole.
    """
    TMO_Instance_PersonInvolvementRole_Analyst = "TMO_Instance_PersonInvolvementRole_Analyst"
    """
    The source gives no description.
    """
    TMO_Instance_PersonInvolvementRole_Co_worker = "TMO_Instance_PersonInvolvementRole_Co-worker"
    """
    The source gives no description.
    """
    TMO_Instance_PersonInvolvementRole_Collaborator = "TMO_Instance_PersonInvolvementRole_Collaborator"
    """
    The source gives no description.
    """
    TMO_Instance_PersonInvolvementRole_Controller = "TMO_Instance_PersonInvolvementRole_Controller"
    """
    The source gives no description.
    """
    TMO_Instance_PersonInvolvementRole_Creator = "TMO_Instance_PersonInvolvementRole_Creator"
    """
    The source gives no description.
    """
    TMO_Instance_PersonInvolvementRole_Delegate = "TMO_Instance_PersonInvolvementRole_Delegate"
    """
    The source gives no description.
    """
    TMO_Instance_PersonInvolvementRole_Executor = "TMO_Instance_PersonInvolvementRole_Executor"
    """
    The source gives no description.
    """
    TMO_Instance_PersonInvolvementRole_ExternalObserver = "TMO_Instance_PersonInvolvementRole_ExternalObserver"
    """
    The source gives no description.
    """
    TMO_Instance_PersonInvolvementRole_Initiator = "TMO_Instance_PersonInvolvementRole_Initiator"
    """
    The source gives no description.
    """
    TMO_Instance_PersonInvolvementRole_InternalObserver = "TMO_Instance_PersonInvolvementRole_InternalObserver"
    """
    The source gives no description.
    """
    TMO_Instance_PersonInvolvementRole_Involved = "TMO_Instance_PersonInvolvementRole_Involved"
    """
    The source gives no description.
    """
    TMO_Instance_PersonInvolvementRole_Observer = "TMO_Instance_PersonInvolvementRole_Observer"
    """
    The source gives no description.
    """
    TMO_Instance_PersonInvolvementRole_Owner = "TMO_Instance_PersonInvolvementRole_Owner"
    """
    The source gives no description.
    """
    TMO_Instance_PersonInvolvementRole_Receiver = "TMO_Instance_PersonInvolvementRole_Receiver"
    """
    The source gives no description.
    """
    TMO_Instance_PersonInvolvementRole_Related = "TMO_Instance_PersonInvolvementRole_Related"
    """
    The source gives no description.
    """
    TMO_Instance_PersonInvolvementRole_Reviewer = "TMO_Instance_PersonInvolvementRole_Reviewer"
    """
    The source gives no description.
    """
    TMO_Instance_PersonInvolvementRole_Suggested = "TMO_Instance_PersonInvolvementRole_Suggested"
    """
    The source gives no description.
    """


class PriorityEnum(str, Enum):
    """
    Individuals of the class Priority.
    """
    TMO_Instance_Priority_High = "TMO_Instance_Priority_High"
    """
    The source gives no description.
    """
    TMO_Instance_Priority_Low = "TMO_Instance_Priority_Low"
    """
    The source gives no description.
    """
    TMO_Instance_Priority_Medium = "TMO_Instance_Priority_Medium"
    """
    The source gives no description.
    """


class TaskContainerEnum(str, Enum):
    """
    Individuals of the class TaskContainer.
    """
    TMO_Instance_TaskContainer_activetasks = "TMO_Instance_TaskContainer_activetasks"
    """
    The source gives no description.
    """
    TMO_Instance_TaskContainer_archive = "TMO_Instance_TaskContainer_archive"
    """
    The source gives no description.
    """
    TMO_Instance_TaskContainer_inbox = "TMO_Instance_TaskContainer_inbox"
    """
    The source gives no description.
    """
    TMO_Instance_TaskContainer_outbox = "TMO_Instance_TaskContainer_outbox"
    """
    The source gives no description.
    """
    TMO_Instance_TaskContainer_trashtasks = "TMO_Instance_TaskContainer_trashtasks"
    """
    The source gives no description.
    """


class TaskPrivacyStateEnum(str, Enum):
    """
    Individuals of the class TaskPrivacyState.
    """
    TMO_Instance_TaskPrivacy_Private = "TMO_Instance_TaskPrivacy_Private"
    """
    The source gives no description.
    """
    TMO_Instance_TaskPrivacy_Professional = "TMO_Instance_TaskPrivacy_Professional"
    """
    The source gives no description.
    """


class TaskStateEnum(str, Enum):
    """
    Individuals of the class TaskState.
    """
    TMO_Instance_TaskState_Archived = "TMO_Instance_TaskState_Archived"
    """
    The source gives no description.
    """
    TMO_Instance_TaskState_Completed = "TMO_Instance_TaskState_Completed"
    """
    The source gives no description.
    """
    TMO_Instance_TaskState_Deleted = "TMO_Instance_TaskState_Deleted"
    """
    The source gives no description.
    """
    TMO_Instance_TaskState_Finalized = "TMO_Instance_TaskState_Finalized"
    """
    The source gives no description.
    """
    TMO_Instance_TaskState_New = "TMO_Instance_TaskState_New"
    """
    The source gives no description.
    """
    TMO_Instance_TaskState_Running = "TMO_Instance_TaskState_Running"
    """
    The source gives no description.
    """
    TMO_Instance_TaskState_Suspended = "TMO_Instance_TaskState_Suspended"
    """
    The source gives no description.
    """
    TMO_Instance_TaskState_Terminated = "TMO_Instance_TaskState_Terminated"
    """
    The source gives no description.
    """


class TransmissionStateEnum(str, Enum):
    """
    Individuals of the class TransmissionState.
    """
    TMO_Instance_TransmissionState_Accepted_NotTransmitted = "TMO_Instance_TransmissionState_Accepted_NotTransmitted"
    """
    The source gives no description.
    """
    TMO_Instance_TransmissionState_Accepted_Transmitted = "TMO_Instance_TransmissionState_Accepted_Transmitted"
    """
    The source gives no description.
    """
    TMO_Instance_TransmissionState_NotTransmitted = "TMO_Instance_TransmissionState_NotTransmitted"
    """
    The source gives no description.
    """
    TMO_Instance_TransmissionState_Rejected_NotTransmitted = "TMO_Instance_TransmissionState_Rejected_NotTransmitted"
    """
    The source gives no description.
    """
    TMO_Instance_TransmissionState_Rejected_Transmitted = "TMO_Instance_TransmissionState_Rejected_Transmitted"
    """
    The source gives no description.
    """
    TMO_Instance_TransmissionState_Transmitted = "TMO_Instance_TransmissionState_Transmitted"
    """
    The source gives no description.
    """


class TransmissionTypeEnum(str, Enum):
    """
    Individuals of the class TransmissionType.
    """
    TMO_Instance_TransmissionType_Delegation = "TMO_Instance_TransmissionType_Delegation"
    """
    The source gives no description.
    """
    TMO_Instance_TransmissionType_Join = "TMO_Instance_TransmissionType_Join"
    """
    The source gives no description.
    """
    TMO_Instance_TransmissionType_Transfer = "TMO_Instance_TransmissionType_Transfer"
    """
    The source gives no description.
    """


class UrgencyEnum(str, Enum):
    """
    Individuals of the class Urgency.
    """
    TMO_Instance_Urgency_01 = "TMO_Instance_Urgency_01"
    """
    The source gives no description.
    """
    TMO_Instance_Urgency_02 = "TMO_Instance_Urgency_02"
    """
    The source gives no description.
    """
    TMO_Instance_Urgency_03 = "TMO_Instance_Urgency_03"
    """
    The source gives no description.
    """
    TMO_Instance_Urgency_04 = "TMO_Instance_Urgency_04"
    """
    The source gives no description.
    """
    TMO_Instance_Urgency_05 = "TMO_Instance_Urgency_05"
    """
    The source gives no description.
    """
    TMO_Instance_Urgency_06 = "TMO_Instance_Urgency_06"
    """
    The source gives no description.
    """
    TMO_Instance_Urgency_07 = "TMO_Instance_Urgency_07"
    """
    The source gives no description.
    """
    TMO_Instance_Urgency_08 = "TMO_Instance_Urgency_08"
    """
    The source gives no description.
    """
    TMO_Instance_Urgency_09 = "TMO_Instance_Urgency_09"
    """
    The source gives no description.
    """
    TMO_Instance_Urgency_10 = "TMO_Instance_Urgency_10"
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


class AbilityCarrier(Resource):
    """
    AbilityCarrier is an abstract class which circumferences all entities which can take action or which are somehow involved in tasks.
    This is in other task conceptualizations rather named \"actor\". But here it is named AbilityCarrier because it is not neccessarily \"active\".

    The execution of a task relies on certain abilities. The abstract concept of
    Abilitiy_Carriers circumference all those more concrete concepts
    of which one can think of while working on tasks. Using this abstract
    class enables to substitute such Ability Carrier's in the process of
    generating patterns from task instances and vice versa in the process of
    instantiating task instances from patterns without violating the schema.
    With this attribute, a series of ability carrying entities (Person, Role,
    Skill, OrganizationalUnit, InformalDescribedAbility)
    and the role of involvement (required, request, used) is enabled. The role
    hereby allows specifying how the ability carrying entity is or was
    involved.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'annotations': {'role': {'tag': 'role', 'value': 'abstract'}},
         'class_uri': 'tmo:AbilityCarrier',
         'description': 'AbilityCarrier is an abstract class which circumferences all '
                        'entities which can take action or which are somehow involved '
                        'in tasks.\n'
                        'This is in other task conceptualizations rather named '
                        '"actor". But here it is named AbilityCarrier because it is '
                        'not neccessarily "active".\n'
                        '\n'
                        'The execution of a task relies on certain abilities. The '
                        'abstract concept of\n'
                        'Abilitiy_Carriers circumference all those more concrete '
                        'concepts\n'
                        'of which one can think of while working on tasks. Using this '
                        'abstract\n'
                        "class enables to substitute such Ability Carrier's in the "
                        'process of\n'
                        'generating patterns from task instances and vice versa in the '
                        'process of\n'
                        'instantiating task instances from patterns without violating '
                        'the schema.\n'
                        'With this attribute, a series of ability carrying entities '
                        '(Person, Role,\n'
                        'Skill, OrganizationalUnit, InformalDescribedAbility)\n'
                        'and the role of involvement (required, request, used) is '
                        'enabled. The role\n'
                        'hereby allows specifying how the ability carrying entity is '
                        'or was\n'
                        'involved.',
         'exact_mappings': ['legacy_tmo:AbilityCarrier'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'Resource',
         'name': 'AbilityCarrier',
         'title': 'AbilityCarrier'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'AbilityCarrier',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class AbilityCarrierInvolvement(Resource):
    """
    The class AbilityCarrier_Involvement ties together an AbilityCarrier with an AbilityCarrier_Role. This is a role based modelling approach. An n-ary relation is realized.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#Association'],
         'class_uri': 'tmo:AbilityCarrierInvolvement',
         'description': 'The class AbilityCarrier_Involvement ties together an '
                        'AbilityCarrier with an AbilityCarrier_Role. This is a role '
                        'based modelling approach. An n-ary relation is realized.',
         'exact_mappings': ['legacy_tmo:AbilityCarrierInvolvement'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'Resource',
         'name': 'AbilityCarrierInvolvement',
         'slots': ['abilityCarrier', 'abilityCarrierRole', 'abilityCarrierTask'],
         'title': 'AbilityCarrierInvolvement'})

    abilityCarrier: str = Field(default=..., title="abilityCarrier", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
         'description': 'The source gives no description.',
         'domain': 'AbilityCarrierInvolvement',
         'domain_of': ['AbilityCarrierInvolvement'],
         'exact_mappings': ['legacy_tmo:abilityCarrier'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'abilityCarrier',
         'owner': 'AbilityCarrierInvolvement',
         'range': 'AbilityCarrier',
         'required': True,
         'slot_uri': 'tmo:abilityCarrier',
         'title': 'abilityCarrier'} })
    abilityCarrierRole: str = Field(default=..., title="abilityCarrierRole", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'AbilityCarrierInvolvement',
         'domain_of': ['AbilityCarrierInvolvement'],
         'exact_mappings': ['legacy_tmo:abilityCarrierRole'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'stateTypeRole',
         'multivalued': False,
         'name': 'abilityCarrierRole',
         'owner': 'AbilityCarrierInvolvement',
         'range': 'AbilityCarrierRole',
         'required': True,
         'slot_uri': 'tmo:abilityCarrierRole',
         'title': 'abilityCarrierRole'} })
    abilityCarrierTask: Optional[str] = Field(default=None, title="abilityCarrierTask", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
         'description': 'The source gives no description.',
         'domain': 'AbilityCarrierInvolvement',
         'domain_of': ['AbilityCarrierInvolvement'],
         'exact_mappings': ['legacy_tmo:abilityCarrierTask'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'inverse': 'abilityCarrierInvolvement',
         'multivalued': False,
         'name': 'abilityCarrierTask',
         'owner': 'AbilityCarrierInvolvement',
         'range': 'Task',
         'required': False,
         'slot_uri': 'tmo:abilityCarrierTask',
         'title': 'abilityCarrierTask'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'AbilityCarrierInvolvement',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class AgentAbilityCarrier(AbilityCarrier):
    """
    The source gives no description.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'annotations': {'role': {'tag': 'role', 'value': 'abstract'}},
         'class_uri': 'tmo:AgentAbilityCarrier',
         'description': 'The source gives no description.',
         'exact_mappings': ['legacy_tmo:AgentAbilityCarrier'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'AbilityCarrier',
         'name': 'AgentAbilityCarrier',
         'title': 'AgentAbilityCarrier'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'AgentAbilityCarrier',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Attachment(Resource):
    """
    By means of attachments, references to other resources can be established. Resources are information objects. Every Thing, which can be referenced, on the SSD is an information object. In contrast to the usual SSD references/associations, here additionally information can be specified. Further metadata about the role an attachment plays can be stated by means of instances of AttachmentRole. It can be expressed what the Role of attachment is e.g., regarding \"desired/requested\" or \"required\" or \"potentially useful / somehow related\" or \"used/produced/achieved\". The reference property models the actual link to the attached piece of information.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#Association'],
         'class_uri': 'tmo:Attachment',
         'description': 'By means of attachments, references to other resources can be '
                        'established. Resources are information objects. Every Thing, '
                        'which can be referenced, on the SSD is an information object. '
                        'In contrast to the usual SSD references/associations, here '
                        'additionally information can be specified. Further metadata '
                        'about the role an attachment plays can be stated by means of '
                        'instances of AttachmentRole. It can be expressed what the '
                        'Role of attachment is e.g., regarding "desired/requested" or '
                        '"required" or "potentially useful / somehow related" or '
                        '"used/produced/achieved". The reference property models the '
                        'actual link to the attached piece of information.',
         'exact_mappings': ['legacy_tmo:Attachment'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'Resource',
         'name': 'Attachment',
         'slots': ['attachmentReference',
                   'attachmentRole',
                   'attachmentTask',
                   'createdBy'],
         'title': 'Attachment'})

    attachmentReference: str = Field(default=..., title="attachmentReference", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
         'description': 'The source gives no description.',
         'domain': 'Attachment',
         'domain_of': ['Attachment'],
         'exact_mappings': ['legacy_tmo:attachmentReference'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'attachmentReference',
         'owner': 'Attachment',
         'range': 'Resource',
         'required': True,
         'slot_uri': 'tmo:attachmentReference',
         'title': 'attachmentReference'} })
    attachmentRole: Optional[str] = Field(default=None, title="attachmentRole", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'Attachment',
         'domain_of': ['Attachment'],
         'exact_mappings': ['legacy_tmo:attachmentRole'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'stateTypeRole',
         'multivalued': False,
         'name': 'attachmentRole',
         'owner': 'Attachment',
         'range': 'AttachmentRole',
         'required': False,
         'slot_uri': 'tmo:attachmentRole',
         'title': 'attachmentRole'} })
    attachmentTask: Optional[str] = Field(default=None, title="attachmentTask", description="""Inverse of attachment, connects an Attachment Association to the associated Task. Is required for every instance of Attachment.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
         'description': 'Inverse of attachment, connects an Attachment Association to '
                        'the associated Task. Is required for every instance of '
                        'Attachment.',
         'domain': 'Attachment',
         'domain_of': ['Attachment'],
         'exact_mappings': ['legacy_tmo:attachmentTask'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'inverse': 'attachment',
         'multivalued': False,
         'name': 'attachmentTask',
         'owner': 'Attachment',
         'range': 'Task',
         'required': False,
         'slot_uri': 'tmo:attachmentTask',
         'title': 'attachmentTask'} })
    createdBy: Optional[str] = Field(default=None, title="createdBy", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/pimo#Person'}},
         'description': 'The source gives no description.',
         'domain': 'Attachment',
         'domain_of': ['Attachment'],
         'exact_mappings': ['legacy_tmo:createdBy'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'createdBy',
         'owner': 'Attachment',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'tmo:createdBy',
         'title': 'createdBy'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Attachment',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class PersonInvolvement(Resource):
    """
    PersonInvolvement  realizes n-ary associations to Persons which are realtedd to an task. The involvement is further characterized by an PersonTaskRole.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#Association'],
         'class_uri': 'tmo:PersonInvolvement',
         'description': 'PersonInvolvement  realizes n-ary associations to Persons '
                        'which are realtedd to an task. The involvement is further '
                        'characterized by an PersonTaskRole.',
         'exact_mappings': ['legacy_tmo:PersonInvolvement'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'Resource',
         'name': 'PersonInvolvement',
         'slots': ['involvedPerson', 'involvedPersonRole', 'involvedPersonTask'],
         'title': 'PersonInvolvement'})

    involvedPerson: str = Field(default=..., title="involvedPerson", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/pimo#Person'}},
         'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
         'description': 'The source gives no description.',
         'domain': 'PersonInvolvement',
         'domain_of': ['PersonInvolvement'],
         'exact_mappings': ['legacy_tmo:involvedPerson'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'involvedPerson',
         'owner': 'PersonInvolvement',
         'range': 'Resource',
         'required': True,
         'slot_uri': 'tmo:involvedPerson',
         'title': 'involvedPerson'} })
    involvedPersonRole: str = Field(default=..., title="involvedPersonRole", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'PersonInvolvement',
         'domain_of': ['PersonInvolvement'],
         'exact_mappings': ['legacy_tmo:involvedPersonRole'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'stateTypeRole',
         'multivalued': False,
         'name': 'involvedPersonRole',
         'owner': 'PersonInvolvement',
         'range': 'PersonInvolvementRole',
         'required': True,
         'slot_uri': 'tmo:involvedPersonRole',
         'title': 'involvedPersonRole'} })
    involvedPersonTask: Optional[str] = Field(default=None, title="involvedPersonTask", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
         'description': 'The source gives no description.',
         'domain': 'PersonInvolvement',
         'domain_of': ['PersonInvolvement'],
         'exact_mappings': ['legacy_tmo:involvedPersonTask'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'inverse': 'involvedPersons',
         'multivalued': False,
         'name': 'involvedPersonTask',
         'owner': 'PersonInvolvement',
         'range': 'Task',
         'required': False,
         'slot_uri': 'tmo:involvedPersonTask',
         'title': 'involvedPersonTask'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'PersonInvolvement',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Role(AbilityCarrier):
    """
    examples: Architect, Developer, ...
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'tmo:Role',
         'description': 'examples: Architect, Developer, ...',
         'exact_mappings': ['legacy_tmo:Role'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'AbilityCarrier',
         'name': 'Role',
         'title': 'Role'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Role',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Skill(AbilityCarrier):
    """
    examples are e.g. technologies like Java, XML,  ...
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'tmo:Skill',
         'description': 'examples are e.g. technologies like Java, XML,  ...',
         'exact_mappings': ['legacy_tmo:Skill'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'AbilityCarrier',
         'name': 'Skill',
         'title': 'Skill'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Skill',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class StateTypeRole(Resource):
    """
    StateTypeRole is an abstract class which subsumes various other classes which represent \"states\" or roles e.g. in role based modelling conpetualisations.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'tmo:StateTypeRole',
         'description': 'StateTypeRole is an abstract class which subsumes various '
                        'other classes which represent "states" or roles e.g. in role '
                        'based modelling conpetualisations.',
         'exact_mappings': ['legacy_tmo:StateTypeRole'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'Resource',
         'name': 'StateTypeRole',
         'title': 'StateTypeRole'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'StateTypeRole',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class AbilityCarrierRole(StateTypeRole):
    """
    Examples instances  of AbilityCarrirRoles are e.g. \"requested\", \"required\" and \"used\" which further specify the type a person was involved in.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'tmo:AbilityCarrierRole',
         'description': 'Examples instances  of AbilityCarrirRoles are e.g. '
                        '"requested", "required" and "used" which further specify the '
                        'type a person was involved in.',
         'exact_mappings': ['legacy_tmo:AbilityCarrierRole'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'StateTypeRole',
         'name': 'AbilityCarrierRole',
         'title': 'AbilityCarrierRole'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'AbilityCarrierRole',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class AttachmentRole(StateTypeRole):
    """
    AttachmentRoles further specify the type of how an attachment relates to a task. Example instances  of AttachmentRoles are e.g. \"desired_request\", \"required\" and \"used\".
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'tmo:AttachmentRole',
         'description': 'AttachmentRoles further specify the type of how an attachment '
                        'relates to a task. Example instances  of AttachmentRoles are '
                        'e.g. "desired_request", "required" and "used".',
         'exact_mappings': ['legacy_tmo:AttachmentRole'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'StateTypeRole',
         'name': 'AttachmentRole',
         'title': 'AttachmentRole'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'AttachmentRole',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Delegability(StateTypeRole):
    """
    The source gives no description.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'tmo:Delegability',
         'description': 'The source gives no description.',
         'exact_mappings': ['legacy_tmo:Delegability'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'StateTypeRole',
         'name': 'Delegability',
         'title': 'Delegability'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Delegability',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Importance(StateTypeRole):
    """
    The source gives no description.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'tmo:Importance',
         'description': 'The source gives no description.',
         'exact_mappings': ['legacy_tmo:Importance'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'StateTypeRole',
         'name': 'Importance',
         'title': 'Importance'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Importance',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class PersonInvolvementRole(StateTypeRole):
    """
    They further specify the type a person was related to an task.
    Examples instances  of AttachmentRoles are e.g.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'tmo:PersonInvolvementRole',
         'description': 'They further specify the type a person was related to an '
                        'task.\n'
                        'Examples instances  of AttachmentRoles are e.g.',
         'exact_mappings': ['legacy_tmo:PersonInvolvementRole'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'StateTypeRole',
         'name': 'PersonInvolvementRole',
         'title': 'PersonInvolvementRole'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'PersonInvolvementRole',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Priority(StateTypeRole):
    """
    The source gives no description.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'tmo:Priority',
         'description': 'The source gives no description.',
         'exact_mappings': ['legacy_tmo:Priority'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'StateTypeRole',
         'name': 'Priority',
         'title': 'Priority'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Priority',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Task(Resource):
    """
    The tmo:task is the central entitiey of the tmo. Task can range from vague things to be possibly done in e distant future to concrete things to be done in a precise forseeable manner. It is not unrealisitc to assume that knowledge worker have hundred or more tasks a day.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#Task'],
         'class_uri': 'tmo:Task',
         'description': 'The tmo:task is the central entitiey of the tmo. Task can '
                        'range from vague things to be possibly done in e distant '
                        'future to concrete things to be done in a precise forseeable '
                        'manner. It is not unrealisitc to assume that knowledge worker '
                        'have hundred or more tasks a day.',
         'exact_mappings': ['legacy_tmo:Task'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'Resource',
         'name': 'Task',
         'slots': ['abilityCarrierInvolvement',
                   'actualCompletion',
                   'actualEndTime',
                   'actualStartTime',
                   'attachment',
                   'contextThread',
                   'delegability',
                   'dependency',
                   'dueDate',
                   'importance',
                   'indexPosition',
                   'involvedPersons',
                   'lastReviewDate',
                   'logEntry',
                   'nextReviewIntervall',
                   'priority',
                   'subTask',
                   'subTaskOrdering',
                   'superTask',
                   'targetCompletion',
                   'targetEndTime',
                   'targetStartTime',
                   'taskDescription',
                   'taskGoal',
                   'taskId',
                   'taskName',
                   'taskPrivacyState',
                   'taskReference',
                   'taskSource',
                   'taskState',
                   'taskTransmission',
                   'urgency'],
         'title': 'Task'})

    abilityCarrierInvolvement: Optional[list[str]] = Field(default=None, title="abilityCarrierInvolvement", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:abilityCarrierInvolvement'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'inverse': 'abilityCarrierTask',
         'multivalued': True,
         'name': 'abilityCarrierInvolvement',
         'owner': 'Task',
         'range': 'AbilityCarrierInvolvement',
         'required': False,
         'slot_uri': 'tmo:abilityCarrierInvolvement',
         'title': 'abilityCarrierInvolvement'} })
    actualCompletion: Optional[str] = Field(default=None, title="actualCompletion", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:actualCompletion'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'progress',
         'multivalued': False,
         'name': 'actualCompletion',
         'owner': 'Task',
         'range': 'string',
         'required': False,
         'slot_uri': 'tmo:actualCompletion',
         'title': 'actualCompletion'} })
    actualEndTime: Optional[datetime ] = Field(default=None, title="actualEndTime", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:actualEndTime'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'actualTime',
         'mixins': ['endTime'],
         'multivalued': False,
         'name': 'actualEndTime',
         'owner': 'Task',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'tmo:actualEndTime',
         'title': 'actualEndTime'} })
    actualStartTime: Optional[datetime ] = Field(default=None, title="actualStartTime", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:actualStartTime'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'actualTime',
         'mixins': ['startTime'],
         'multivalued': False,
         'name': 'actualStartTime',
         'owner': 'Task',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'tmo:actualStartTime',
         'title': 'actualStartTime'} })
    attachment: Optional[list[str]] = Field(default=None, title="attachment", description="""connects a Task with an Attachment object. Attachments are associations of Things.""", json_schema_extra = { "linkml_meta": {'description': 'connects a Task with an Attachment object. Attachments are '
                        'associations of Things.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:attachment'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'inverse': 'attachmentTask',
         'multivalued': True,
         'name': 'attachment',
         'owner': 'Task',
         'range': 'Attachment',
         'required': False,
         'slot_uri': 'tmo:attachment',
         'title': 'attachment'} })
    contextThread: Optional[str] = Field(default=None, title="contextThread", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'http://ontologies.opendfki.de/repos/ontologies/wcon/workcontext#MediumTermContextThread'}},
         'description': 'The source gives no description.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:contextThread'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'inverse': 'contextTask',
         'multivalued': False,
         'name': 'contextThread',
         'owner': 'Task',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'tmo:contextThread',
         'title': 'contextThread'} })
    delegability: Optional[str] = Field(default=None, title="delegability", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:delegability'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'timemanagement',
         'multivalued': False,
         'name': 'delegability',
         'owner': 'Task',
         'range': 'Delegability',
         'required': False,
         'slot_uri': 'tmo:delegability',
         'title': 'delegability'} })
    dependency: Optional[list[str]] = Field(default=None, title="dependency", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:dependency'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': True,
         'name': 'dependency',
         'owner': 'Task',
         'range': 'TaskDependency',
         'required': False,
         'slot_uri': 'tmo:dependency',
         'title': 'dependency'} })
    dueDate: Optional[datetime ] = Field(default=None, title="dueDate", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#taskDueTime'],
         'description': 'The source gives no description.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:dueDate'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'dateTime',
         'multivalued': False,
         'name': 'dueDate',
         'owner': 'Task',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'tmo:dueDate',
         'title': 'dueDate'} })
    importance: Optional[str] = Field(default=None, title="importance", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:importance'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'timemanagement',
         'multivalued': False,
         'name': 'importance',
         'owner': 'Task',
         'range': 'Importance',
         'required': False,
         'slot_uri': 'tmo:importance',
         'title': 'importance'} })
    indexPosition: Optional[str] = Field(default=None, title="indexPosition", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:indexPosition'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'indexPosition',
         'owner': 'Task',
         'range': 'string',
         'required': False,
         'slot_uri': 'tmo:indexPosition',
         'title': 'indexPosition'} })
    involvedPersons: Optional[list[str]] = Field(default=None, title="involvedPersons", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:involvedPersons'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'inverse': 'involvedPersonTask',
         'multivalued': True,
         'name': 'involvedPersons',
         'owner': 'Task',
         'range': 'PersonInvolvement',
         'required': False,
         'slot_uri': 'tmo:involvedPersons',
         'title': 'involvedPersons'} })
    lastReviewDate: Optional[datetime ] = Field(default=None, title="lastReviewDate", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:lastReviewDate'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'dateTime',
         'multivalued': False,
         'name': 'lastReviewDate',
         'owner': 'Task',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'tmo:lastReviewDate',
         'title': 'lastReviewDate'} })
    logEntry: Optional[list[str]] = Field(default=None, title="logEntry", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:logEntry'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': True,
         'name': 'logEntry',
         'owner': 'Task',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'tmo:logEntry',
         'title': 'logEntry'} })
    nextReviewIntervall: Optional[int] = Field(default=None, title="nextReviewIntervall", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:nextReviewIntervall'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'nextReviewIntervall',
         'owner': 'Task',
         'range': 'integer',
         'required': False,
         'slot_uri': 'tmo:nextReviewIntervall',
         'title': 'nextReviewIntervall'} })
    priority: Optional[str] = Field(default=None, title="priority", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:priority'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'timemanagement',
         'multivalued': False,
         'name': 'priority',
         'owner': 'Task',
         'range': 'Priority',
         'required': False,
         'slot_uri': 'tmo:priority',
         'title': 'priority'} })
    subTask: Optional[list[str]] = Field(default=None, title="subTask", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#hasPart'],
         'description': 'The source gives no description.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:subTask'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'inverse': 'superTask',
         'multivalued': True,
         'name': 'subTask',
         'owner': 'Task',
         'range': 'Task',
         'required': False,
         'slot_uri': 'tmo:subTask',
         'title': 'subTask'} })
    subTaskOrdering: Optional[str] = Field(default=None, title="subTaskOrdering", description="""Ordering of the subtasks listed in the tmo:subTasks property of this Task. This is only for ordering/sorting in GUIs, the semantic relation is defined in subTasks, and if this and subTasks differ, subTasks is the correct list.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'http://www.w3.org/1999/02/22-rdf-syntax-ns#List'}},
         'description': 'Ordering of the subtasks listed in the tmo:subTasks property '
                        'of this Task. This is only for ordering/sorting in GUIs, the '
                        'semantic relation is defined in subTasks, and if this and '
                        'subTasks differ, subTasks is the correct list.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:subTaskOrdering'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'subTaskOrdering',
         'owner': 'Task',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'tmo:subTaskOrdering',
         'title': 'subTaskOrdering'} })
    superTask: Optional[str] = Field(default=None, title="superTask", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#partOf'],
         'description': 'The source gives no description.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:superTask'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'inverse': 'subTask',
         'is_a': 'taskReference',
         'multivalued': False,
         'name': 'superTask',
         'owner': 'Task',
         'range': 'Task',
         'required': False,
         'slot_uri': 'tmo:superTask',
         'title': 'superTask'} })
    targetCompletion: Optional[str] = Field(default=None, title="targetCompletion", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:targetCompletion'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'progress',
         'multivalued': False,
         'name': 'targetCompletion',
         'owner': 'Task',
         'range': 'string',
         'required': False,
         'slot_uri': 'tmo:targetCompletion',
         'title': 'targetCompletion'} })
    targetEndTime: Optional[datetime ] = Field(default=None, title="targetEndTime", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:targetEndTime'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'endTime',
         'mixins': ['targetTime'],
         'multivalued': False,
         'name': 'targetEndTime',
         'owner': 'Task',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'tmo:targetEndTime',
         'title': 'targetEndTime'} })
    targetStartTime: Optional[datetime ] = Field(default=None, title="targetStartTime", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:targetStartTime'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'startTime',
         'mixins': ['targetTime'],
         'multivalued': False,
         'name': 'targetStartTime',
         'owner': 'Task',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'tmo:targetStartTime',
         'title': 'targetStartTime'} })
    taskDescription: Optional[str] = Field(default=None, title="taskDescription", description="""The task description helps users to understand the goal and the proceeding of a task. It can also describe the context of a task. The task description is composed at minimum of a summary of what is done to reach the goal. The task description is the main source for identifying related information, e.g., suitable patterns.
A Task Description can be either an informal, described textual content (?TextualDescription) or it can be a more formally structured representation (àFormalDescription).
Technology considerations: Informal descriptions allow for text similarity processing, a formal description allows for applying case based similarity measures.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/08/15/nao#description'],
         'description': 'The task description helps users to understand the goal and '
                        'the proceeding of a task. It can also describe the context of '
                        'a task. The task description is composed at minimum of a '
                        'summary of what is done to reach the goal. The task '
                        'description is the main source for identifying related '
                        'information, e.g., suitable patterns.\n'
                        'A Task Description can be either an informal, described '
                        'textual content (?TextualDescription) or it can be a more '
                        'formally structured representation (àFormalDescription).\n'
                        'Technology considerations: Informal descriptions allow for '
                        'text similarity processing, a formal description allows for '
                        'applying case based similarity measures.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:taskDescription'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'taskDescription',
         'owner': 'Task',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'tmo:taskDescription',
         'title': 'taskDescription'} })
    taskGoal: Optional[list[str]] = Field(default=None, title="taskGoal", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:taskGoal'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': True,
         'name': 'taskGoal',
         'owner': 'Task',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'tmo:taskGoal',
         'title': 'taskGoal'} })
    taskId: str = Field(default=..., title="taskId", description="""The Task Identifier allows a unique identification of a task object within the range of all Nepomuk objects.
The Task Identifier is automatically generated during the creation of a task. The generation of identifiers (IDs) is a Nepomuk architecture issue (Wp2000/WP6000).""", json_schema_extra = { "linkml_meta": {'description': 'The Task Identifier allows a unique identification of a task '
                        'object within the range of all Nepomuk objects.\n'
                        'The Task Identifier is automatically generated during the '
                        'creation of a task. The generation of identifiers (IDs) is a '
                        'Nepomuk architecture issue (Wp2000/WP6000).',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:taskId'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'taskId',
         'owner': 'Task',
         'range': 'string',
         'required': True,
         'slot_uri': 'tmo:taskId',
         'title': 'taskId'} })
    taskName: Optional[str] = Field(default=None, title="taskName", description="""The Task Name helps the user to identify a task in a list. It should be expressive enough to give a meaningful recognition. Details should be written in the description attribute instead. A name attribute is not allowed to contain line breaks.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/08/15/nao#prefLabel'],
         'description': 'The Task Name helps the user to identify a task in a list. It '
                        'should be expressive enough to give a meaningful recognition. '
                        'Details should be written in the description attribute '
                        'instead. A name attribute is not allowed to contain line '
                        'breaks.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:taskName'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'taskName',
         'owner': 'Task',
         'range': 'string',
         'required': False,
         'slot_uri': 'tmo:taskName',
         'title': 'taskName'} })
    taskPrivacyState: Optional[str] = Field(default=None, title="taskPrivacyState", description="""For the separation between professional and private purpose of a task, this attribute provides with the values \"professional/private\" a high level separation of privacy in terms of setting distribution rights to other users for the task.
This separation may arise as a general Nepomuk issue and may therefore be handled in conjunction with a privacy preserving SSD architecture.""", json_schema_extra = { "linkml_meta": {'description': 'For the separation between professional and private purpose '
                        'of a task, this attribute provides with the values '
                        '"professional/private" a high level separation of privacy in '
                        'terms of setting distribution rights to other users for the '
                        'task.\n'
                        'This separation may arise as a general Nepomuk issue and may '
                        'therefore be handled in conjunction with a privacy preserving '
                        'SSD architecture.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:taskPrivacyState'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'stateTypeRole',
         'multivalued': False,
         'name': 'taskPrivacyState',
         'owner': 'Task',
         'range': 'TaskPrivacyState',
         'required': False,
         'slot_uri': 'tmo:taskPrivacyState',
         'title': 'taskPrivacyState'} })
    taskReference: Optional[str] = Field(default=None, title="taskReference", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:taskReference'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'taskReference',
         'owner': 'Task',
         'range': 'Task',
         'required': False,
         'slot_uri': 'tmo:taskReference',
         'title': 'taskReference'} })
    taskSource: Optional[str] = Field(default=None, title="taskSource", description="""here can be stated from which sources a task was derived. e.g from another task or from an task pattern""", json_schema_extra = { "linkml_meta": {'description': 'here can be stated from which sources a task was derived. e.g '
                        'from another task or from an task pattern',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:taskSource'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'taskReference',
         'multivalued': False,
         'name': 'taskSource',
         'owner': 'Task',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'tmo:taskSource',
         'title': 'taskSource'} })
    taskState: str = Field(default=..., title="taskState", description="""The task state describes the current state of the task as described in Section 5.2.7.""", json_schema_extra = { "linkml_meta": {'description': 'The task state describes the current state of the task as '
                        'described in Section 5.2.7.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:taskState'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'stateTypeRole',
         'multivalued': False,
         'name': 'taskState',
         'owner': 'Task',
         'range': 'TaskState',
         'required': True,
         'slot_uri': 'tmo:taskState',
         'title': 'taskState'} })
    taskTransmission: Optional[list[str]] = Field(default=None, title="taskTransmission", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:taskTransmission'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'inverse': 'transmissionTask',
         'multivalued': True,
         'name': 'taskTransmission',
         'owner': 'Task',
         'range': 'TaskTransmission',
         'required': False,
         'slot_uri': 'tmo:taskTransmission',
         'title': 'taskTransmission'} })
    urgency: Optional[str] = Field(default=None, title="urgency", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'Task',
         'domain_of': ['Task'],
         'exact_mappings': ['legacy_tmo:urgency'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'timemanagement',
         'multivalued': False,
         'name': 'urgency',
         'owner': 'Task',
         'range': 'Urgency',
         'required': False,
         'slot_uri': 'tmo:urgency',
         'title': 'urgency'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Task',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class TaskContainer(Resource):
    """
    The source gives no description.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#Collection'],
         'class_uri': 'tmo:TaskContainer',
         'description': 'The source gives no description.',
         'exact_mappings': ['legacy_tmo:TaskContainer'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'Resource',
         'name': 'TaskContainer',
         'slots': ['containsTask'],
         'title': 'TaskContainer'})

    containsTask: Optional[list[str]] = Field(default=None, title="containsTask", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#hasPart'],
         'description': 'The source gives no description.',
         'domain': 'TaskContainer',
         'domain_of': ['TaskContainer'],
         'exact_mappings': ['legacy_tmo:containsTask'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': True,
         'name': 'containsTask',
         'owner': 'TaskContainer',
         'range': 'Task',
         'required': False,
         'slot_uri': 'tmo:containsTask',
         'title': 'containsTask'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'TaskContainer',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class TaskDependency(Resource):
    """
    Between the tasks, further dependencies may exist. These dependencies allow for a graph network structure. For ease of use, dependencies should not be too frequent, otherwise the primarily character of a hierarchy would be diminished and a consequent graph representation would become considerable. However, such a graph representation has other drawbacks, the user is likely to loose oversight, tree structures are more helpful in structuring the work.

    A dependency relation is characterized by the type of the relation and by an additional description. There are different possibilities for dependency relations between tasks.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'annotations': {'role': {'tag': 'role', 'value': 'abstract'}},
         'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#Association'],
         'class_uri': 'tmo:TaskDependency',
         'description': 'Between the tasks, further dependencies may exist. These '
                        'dependencies allow for a graph network structure. For ease of '
                        'use, dependencies should not be too frequent, otherwise the '
                        'primarily character of a hierarchy would be diminished and a '
                        'consequent graph representation would become considerable. '
                        'However, such a graph representation has other drawbacks, the '
                        'user is likely to loose oversight, tree structures are more '
                        'helpful in structuring the work.\n'
                        '\n'
                        'A dependency relation is characterized by the type of the '
                        'relation and by an additional description. There are '
                        'different possibilities for dependency relations between '
                        'tasks.',
         'exact_mappings': ['legacy_tmo:TaskDependency'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'Resource',
         'name': 'TaskDependency',
         'slots': ['dependencyDescription',
                   'dependencyMemberA',
                   'dependencyMemberB',
                   'dependencyOrderNumber'],
         'title': 'TaskDependency'})

    dependencyDescription: Optional[str] = Field(default=None, title="dependencyDescription", description="""Endusers can clarify why they created a depedency.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/08/15/nao#description'],
         'description': 'Endusers can clarify why they created a depedency.',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyDescription'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'dependencyDescription',
         'owner': 'TaskDependency',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'tmo:dependencyDescription',
         'title': 'dependencyDescription'} })
    dependencyMemberA: str = Field(default=..., title="dependencyMemberA", description="""The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed)""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
         'description': 'The semantic of this relation is defined in the sublclass of '
                        'undirected Dependency on which this property is stated. (The '
                        'subject of the statment where this property is expressed)',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyMemberA'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'taskReference',
         'multivalued': False,
         'name': 'dependencyMemberA',
         'owner': 'TaskDependency',
         'range': 'Task',
         'required': True,
         'slot_uri': 'tmo:dependencyMemberA',
         'title': 'dependencyMemberA'} })
    dependencyMemberB: str = Field(default=..., title="dependencyMemberB", description="""The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed)""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
         'description': 'The semantic of this relation is defined in the sublclass of '
                        'undirected Dependency on which this property is stated. (The '
                        'subject of the statment where this property is expressed)',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyMemberB'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'taskReference',
         'multivalued': False,
         'name': 'dependencyMemberB',
         'owner': 'TaskDependency',
         'range': 'Task',
         'required': True,
         'slot_uri': 'tmo:dependencyMemberB',
         'title': 'dependencyMemberB'} })
    dependencyOrderNumber: int = Field(default=..., title="dependencyOrderNumber", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyOrderNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'dependencyOrderNumber',
         'owner': 'TaskDependency',
         'range': 'integer',
         'required': True,
         'slot_uri': 'tmo:dependencyOrderNumber',
         'title': 'dependencyOrderNumber'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'TaskDependency',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class PredecessorSuccessorDependency(TaskDependency):
    """
    The PredecessorSuccessorDependency enables a directed relation between task. By means of the concrete sublcasses one can further distinguish from which point of view this relation is created.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'annotations': {'role': {'tag': 'role', 'value': 'abstract'}},
         'class_uri': 'tmo:PredecessorSuccessorDependency',
         'description': 'The PredecessorSuccessorDependency enables a directed '
                        'relation between task. By means of the concrete sublcasses '
                        'one can further distinguish from which point of view this '
                        'relation is created.',
         'exact_mappings': ['legacy_tmo:PredecessorSuccessorDependency'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'TaskDependency',
         'name': 'PredecessorSuccessorDependency',
         'title': 'PredecessorSuccessorDependency'})

    dependencyDescription: Optional[str] = Field(default=None, title="dependencyDescription", description="""Endusers can clarify why they created a depedency.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/08/15/nao#description'],
         'description': 'Endusers can clarify why they created a depedency.',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyDescription'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'dependencyDescription',
         'owner': 'PredecessorSuccessorDependency',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'tmo:dependencyDescription',
         'title': 'dependencyDescription'} })
    dependencyMemberA: str = Field(default=..., title="dependencyMemberA", description="""The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed)""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
         'description': 'The semantic of this relation is defined in the sublclass of '
                        'undirected Dependency on which this property is stated. (The '
                        'subject of the statment where this property is expressed)',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyMemberA'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'taskReference',
         'multivalued': False,
         'name': 'dependencyMemberA',
         'owner': 'PredecessorSuccessorDependency',
         'range': 'Task',
         'required': True,
         'slot_uri': 'tmo:dependencyMemberA',
         'title': 'dependencyMemberA'} })
    dependencyMemberB: str = Field(default=..., title="dependencyMemberB", description="""The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed)""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
         'description': 'The semantic of this relation is defined in the sublclass of '
                        'undirected Dependency on which this property is stated. (The '
                        'subject of the statment where this property is expressed)',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyMemberB'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'taskReference',
         'multivalued': False,
         'name': 'dependencyMemberB',
         'owner': 'PredecessorSuccessorDependency',
         'range': 'Task',
         'required': True,
         'slot_uri': 'tmo:dependencyMemberB',
         'title': 'dependencyMemberB'} })
    dependencyOrderNumber: int = Field(default=..., title="dependencyOrderNumber", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyOrderNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'dependencyOrderNumber',
         'owner': 'PredecessorSuccessorDependency',
         'range': 'integer',
         'required': True,
         'slot_uri': 'tmo:dependencyOrderNumber',
         'title': 'dependencyOrderNumber'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'PredecessorSuccessorDependency',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class PredecessorDependency(PredecessorSuccessorDependency):
    """
    In a  PredecessorDependency the dependencyMemberA is the task which is to be executed before dependencyMemberB.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'tmo:PredecessorDependency',
         'description': 'In a  PredecessorDependency the dependencyMemberA is the task '
                        'which is to be executed before dependencyMemberB.',
         'exact_mappings': ['legacy_tmo:PredecessorDependency'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'PredecessorSuccessorDependency',
         'name': 'PredecessorDependency',
         'title': 'PredecessorDependency'})

    dependencyDescription: Optional[str] = Field(default=None, title="dependencyDescription", description="""Endusers can clarify why they created a depedency.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/08/15/nao#description'],
         'description': 'Endusers can clarify why they created a depedency.',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyDescription'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'dependencyDescription',
         'owner': 'PredecessorDependency',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'tmo:dependencyDescription',
         'title': 'dependencyDescription'} })
    dependencyMemberA: str = Field(default=..., title="dependencyMemberA", description="""The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed)""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
         'description': 'The semantic of this relation is defined in the sublclass of '
                        'undirected Dependency on which this property is stated. (The '
                        'subject of the statment where this property is expressed)',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyMemberA'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'taskReference',
         'multivalued': False,
         'name': 'dependencyMemberA',
         'owner': 'PredecessorDependency',
         'range': 'Task',
         'required': True,
         'slot_uri': 'tmo:dependencyMemberA',
         'title': 'dependencyMemberA'} })
    dependencyMemberB: str = Field(default=..., title="dependencyMemberB", description="""The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed)""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
         'description': 'The semantic of this relation is defined in the sublclass of '
                        'undirected Dependency on which this property is stated. (The '
                        'subject of the statment where this property is expressed)',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyMemberB'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'taskReference',
         'multivalued': False,
         'name': 'dependencyMemberB',
         'owner': 'PredecessorDependency',
         'range': 'Task',
         'required': True,
         'slot_uri': 'tmo:dependencyMemberB',
         'title': 'dependencyMemberB'} })
    dependencyOrderNumber: int = Field(default=..., title="dependencyOrderNumber", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyOrderNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'dependencyOrderNumber',
         'owner': 'PredecessorDependency',
         'range': 'integer',
         'required': True,
         'slot_uri': 'tmo:dependencyOrderNumber',
         'title': 'dependencyOrderNumber'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'PredecessorDependency',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class SuccessorDependency(PredecessorSuccessorDependency):
    """
    In a SuccessorrDependency the dependencyMemberA is the task which is to be executed after dependencyMemberB.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'tmo:SuccessorDependency',
         'description': 'In a SuccessorrDependency the dependencyMemberA is the task '
                        'which is to be executed after dependencyMemberB.',
         'exact_mappings': ['legacy_tmo:SuccessorDependency'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'PredecessorSuccessorDependency',
         'name': 'SuccessorDependency',
         'title': 'SuccessorDependency'})

    dependencyDescription: Optional[str] = Field(default=None, title="dependencyDescription", description="""Endusers can clarify why they created a depedency.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/08/15/nao#description'],
         'description': 'Endusers can clarify why they created a depedency.',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyDescription'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'dependencyDescription',
         'owner': 'SuccessorDependency',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'tmo:dependencyDescription',
         'title': 'dependencyDescription'} })
    dependencyMemberA: str = Field(default=..., title="dependencyMemberA", description="""The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed)""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
         'description': 'The semantic of this relation is defined in the sublclass of '
                        'undirected Dependency on which this property is stated. (The '
                        'subject of the statment where this property is expressed)',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyMemberA'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'taskReference',
         'multivalued': False,
         'name': 'dependencyMemberA',
         'owner': 'SuccessorDependency',
         'range': 'Task',
         'required': True,
         'slot_uri': 'tmo:dependencyMemberA',
         'title': 'dependencyMemberA'} })
    dependencyMemberB: str = Field(default=..., title="dependencyMemberB", description="""The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed)""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
         'description': 'The semantic of this relation is defined in the sublclass of '
                        'undirected Dependency on which this property is stated. (The '
                        'subject of the statment where this property is expressed)',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyMemberB'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'taskReference',
         'multivalued': False,
         'name': 'dependencyMemberB',
         'owner': 'SuccessorDependency',
         'range': 'Task',
         'required': True,
         'slot_uri': 'tmo:dependencyMemberB',
         'title': 'dependencyMemberB'} })
    dependencyOrderNumber: int = Field(default=..., title="dependencyOrderNumber", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyOrderNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'dependencyOrderNumber',
         'owner': 'SuccessorDependency',
         'range': 'integer',
         'required': True,
         'slot_uri': 'tmo:dependencyOrderNumber',
         'title': 'dependencyOrderNumber'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'SuccessorDependency',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class SuperSubTaskDependency(TaskDependency):
    """
    By means of the SuperSubTaskDependency one can further describe the subtask-supertask relation .e.g by an descriptin. This enables an n-ary relation between subtask and supertask.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'tmo:SuperSubTaskDependency',
         'description': 'By means of the SuperSubTaskDependency one can further '
                        'describe the subtask-supertask relation .e.g by an '
                        'descriptin. This enables an n-ary relation between subtask '
                        'and supertask.',
         'exact_mappings': ['legacy_tmo:SuperSubTaskDependency'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'TaskDependency',
         'name': 'SuperSubTaskDependency',
         'title': 'SuperSubTaskDependency'})

    dependencyDescription: Optional[str] = Field(default=None, title="dependencyDescription", description="""Endusers can clarify why they created a depedency.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/08/15/nao#description'],
         'description': 'Endusers can clarify why they created a depedency.',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyDescription'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'dependencyDescription',
         'owner': 'SuperSubTaskDependency',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'tmo:dependencyDescription',
         'title': 'dependencyDescription'} })
    dependencyMemberA: str = Field(default=..., title="dependencyMemberA", description="""The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed)""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
         'description': 'The semantic of this relation is defined in the sublclass of '
                        'undirected Dependency on which this property is stated. (The '
                        'subject of the statment where this property is expressed)',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyMemberA'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'taskReference',
         'multivalued': False,
         'name': 'dependencyMemberA',
         'owner': 'SuperSubTaskDependency',
         'range': 'Task',
         'required': True,
         'slot_uri': 'tmo:dependencyMemberA',
         'title': 'dependencyMemberA'} })
    dependencyMemberB: str = Field(default=..., title="dependencyMemberB", description="""The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed)""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
         'description': 'The semantic of this relation is defined in the sublclass of '
                        'undirected Dependency on which this property is stated. (The '
                        'subject of the statment where this property is expressed)',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyMemberB'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'taskReference',
         'multivalued': False,
         'name': 'dependencyMemberB',
         'owner': 'SuperSubTaskDependency',
         'range': 'Task',
         'required': True,
         'slot_uri': 'tmo:dependencyMemberB',
         'title': 'dependencyMemberB'} })
    dependencyOrderNumber: int = Field(default=..., title="dependencyOrderNumber", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyOrderNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'dependencyOrderNumber',
         'owner': 'SuperSubTaskDependency',
         'range': 'integer',
         'required': True,
         'slot_uri': 'tmo:dependencyOrderNumber',
         'title': 'dependencyOrderNumber'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'SuperSubTaskDependency',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class TaskPrivacyState(StateTypeRole):
    """
    Privacy Status serves for the separation between a professional and a private purpose of a task. This attribute provides with the values \"professional/private\" a high-level separation of privacy in terms of setting distribution and access
    rights to other users for the task.
    This separation may arise as a general Nepomuk issue and may therefore be handled in conjunction with a privacy preserving SSD architecture.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'tmo:TaskPrivacyState',
         'description': 'Privacy Status serves for the separation between a '
                        'professional and a private purpose of a task. This attribute '
                        'provides with the values "professional/private" a high-level '
                        'separation of privacy in terms of setting distribution and '
                        'access\n'
                        'rights to other users for the task.\n'
                        'This separation may arise as a general Nepomuk issue and may '
                        'therefore be handled in conjunction with a privacy preserving '
                        'SSD architecture.',
         'exact_mappings': ['legacy_tmo:TaskPrivacyState'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'StateTypeRole',
         'name': 'TaskPrivacyState',
         'title': 'TaskPrivacyState'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'TaskPrivacyState',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class TaskState(StateTypeRole):
    """
    The task state property allows tracking a task during its lifecycle. Initially the state is just \"created\". 
    The TaskState class was modeled so that for each state can be set which the typical prior and posterior states are. This has the advantage that e.g. a UI can retrieve the allowed states at runtime from the ontology; rather can having this potentially changing knowledge hard coded. But the prior and posterior states are only defaults; the human user is always free to change the state.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'tmo:TaskState',
         'description': 'The task state property allows tracking a task during its '
                        'lifecycle. Initially the state is just "created". \n'
                        'The TaskState class was modeled so that for each state can be '
                        'set which the typical prior and posterior states are. This '
                        'has the advantage that e.g. a UI can retrieve the allowed '
                        'states at runtime from the ontology; rather can having this '
                        'potentially changing knowledge hard coded. But the prior and '
                        'posterior states are only defaults; the human user is always '
                        'free to change the state.',
         'exact_mappings': ['legacy_tmo:TaskState'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'StateTypeRole',
         'name': 'TaskState',
         'slots': ['taskStateChangesFrom', 'taskStateChangesTo'],
         'title': 'TaskState'})

    taskStateChangesFrom: Optional[str] = Field(default=None, title="taskStateChangesFrom", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'TaskState',
         'domain_of': ['TaskState'],
         'exact_mappings': ['legacy_tmo:taskStateChangesFrom'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'stateTypeRole',
         'multivalued': False,
         'name': 'taskStateChangesFrom',
         'owner': 'TaskState',
         'range': 'TaskState',
         'required': False,
         'slot_uri': 'tmo:taskStateChangesFrom',
         'title': 'taskStateChangesFrom'} })
    taskStateChangesTo: Optional[str] = Field(default=None, title="taskStateChangesTo", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'TaskState',
         'domain_of': ['TaskState'],
         'exact_mappings': ['legacy_tmo:taskStateChangesTo'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'stateTypeRole',
         'multivalued': False,
         'name': 'taskStateChangesTo',
         'owner': 'TaskState',
         'range': 'TaskState',
         'required': False,
         'slot_uri': 'tmo:taskStateChangesTo',
         'title': 'taskStateChangesTo'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'TaskState',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class TaskTransmission(Resource):
    """
    On the SSD, tasks are not restricted to one person and may cross from
    the PTM of one person to the PTM of another. With transmission, we
    refer to the process of sending a task – from one person (sender) to one
    or more other persons (receiver(s)) (see Section 5.2.1.3 Task
    Transmission). Task delegation and task transfer are two special kinds of
    task transmission which are described at the end of this section. In
    addition, the collaborative task is realized by task transmission.
    For the process of sending a task, some information is required. This
    information is also modelled in the task ontology. This information is still
    useful after the process of sending a task was completed. Task Delegation is a process where the sender of the task restricts the
    access rights of the receiver. This includes the right to distribute further
    this task and additionally the obligation to give feedback to the sender.
    The person that receives a task by delegation usually has not the full
    control about the task. The attributes described in the following section
    have the purpose to enable such \"access rights\". The receiver will also
    probably have obligations regarding what to report to whom at which
    time.
    In contrast, the simplest case is that all rights are granted to the receiver
    and there is no feedback desired by the sender. What to do with the task
    may be apparent by the organization context, or it may be left to the
    receiver. This is like sending an email – but with the advantage that the
    information is transferred in the \"task space\" of the participating persons.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'tmo:TaskTransmission',
         'description': 'On the SSD, tasks are not restricted to one person and may '
                        'cross from\n'
                        'the PTM of one person to the PTM of another. With '
                        'transmission, we\n'
                        'refer to the process of sending a task – from one person '
                        '(sender) to one\n'
                        'or more other persons (receiver(s)) (see Section 5.2.1.3 '
                        'Task\n'
                        'Transmission). Task delegation and task transfer are two '
                        'special kinds of\n'
                        'task transmission which are described at the end of this '
                        'section. In\n'
                        'addition, the collaborative task is realized by task '
                        'transmission.\n'
                        'For the process of sending a task, some information is '
                        'required. This\n'
                        'information is also modelled in the task ontology. This '
                        'information is still\n'
                        'useful after the process of sending a task was completed. '
                        'Task Delegation is a process where the sender of the task '
                        'restricts the\n'
                        'access rights of the receiver. This includes the right to '
                        'distribute further\n'
                        'this task and additionally the obligation to give feedback to '
                        'the sender.\n'
                        'The person that receives a task by delegation usually has not '
                        'the full\n'
                        'control about the task. The attributes described in the '
                        'following section\n'
                        'have the purpose to enable such "access rights". The receiver '
                        'will also\n'
                        'probably have obligations regarding what to report to whom at '
                        'which\n'
                        'time.\n'
                        'In contrast, the simplest case is that all rights are granted '
                        'to the receiver\n'
                        'and there is no feedback desired by the sender. What to do '
                        'with the task\n'
                        'may be apparent by the organization context, or it may be '
                        'left to the\n'
                        'receiver. This is like sending an email – but with the '
                        'advantage that the\n'
                        'information is transferred in the "task space" of the '
                        'participating persons.',
         'exact_mappings': ['legacy_tmo:TaskTransmission'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'Resource',
         'name': 'TaskTransmission',
         'slots': ['receiveDateTime',
                   'sendDateTime',
                   'transmissionFrom',
                   'transmissionState',
                   'transmissionTask',
                   'transmissionTo',
                   'transmissionType'],
         'title': 'TaskTransmission'})

    receiveDateTime: Optional[datetime ] = Field(default=None, title="receiveDateTime", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'TaskTransmission',
         'domain_of': ['TaskTransmission'],
         'exact_mappings': ['legacy_tmo:receiveDateTime'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'dateTime',
         'multivalued': False,
         'name': 'receiveDateTime',
         'owner': 'TaskTransmission',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'tmo:receiveDateTime',
         'title': 'receiveDateTime'} })
    sendDateTime: Optional[datetime ] = Field(default=None, title="sendDateTime", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'TaskTransmission',
         'domain_of': ['TaskTransmission'],
         'exact_mappings': ['legacy_tmo:sendDateTime'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'dateTime',
         'multivalued': False,
         'name': 'sendDateTime',
         'owner': 'TaskTransmission',
         'range': 'datetime',
         'required': False,
         'slot_uri': 'tmo:sendDateTime',
         'title': 'sendDateTime'} })
    transmissionFrom: str = Field(default=..., title="transmissionFrom", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/pimo#Person'}},
         'description': 'The source gives no description.',
         'domain': 'TaskTransmission',
         'domain_of': ['TaskTransmission'],
         'exact_mappings': ['legacy_tmo:transmissionFrom'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'transmissionFrom',
         'owner': 'TaskTransmission',
         'range': 'Resource',
         'required': True,
         'slot_uri': 'tmo:transmissionFrom',
         'title': 'transmissionFrom'} })
    transmissionState: str = Field(default=..., title="transmissionState", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'TaskTransmission',
         'domain_of': ['TaskTransmission'],
         'exact_mappings': ['legacy_tmo:transmissionState'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'stateTypeRole',
         'multivalued': False,
         'name': 'transmissionState',
         'owner': 'TaskTransmission',
         'range': 'TransmissionState',
         'required': True,
         'slot_uri': 'tmo:transmissionState',
         'title': 'transmissionState'} })
    transmissionTask: str = Field(default=..., title="transmissionTask", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'TaskTransmission',
         'domain_of': ['TaskTransmission'],
         'exact_mappings': ['legacy_tmo:transmissionTask'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'inverse': 'taskTransmission',
         'is_a': 'taskReference',
         'multivalued': False,
         'name': 'transmissionTask',
         'owner': 'TaskTransmission',
         'range': 'Task',
         'required': True,
         'slot_uri': 'tmo:transmissionTask',
         'title': 'transmissionTask'} })
    transmissionTo: str = Field(default=..., title="transmissionTo", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_term': {'tag': 'range_term',
                                        'value': 'https://w3id.org/semanticdesktop/pimo#Person'}},
         'description': 'The source gives no description.',
         'domain': 'TaskTransmission',
         'domain_of': ['TaskTransmission'],
         'exact_mappings': ['legacy_tmo:transmissionTo'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'transmissionTo',
         'owner': 'TaskTransmission',
         'range': 'Resource',
         'required': True,
         'slot_uri': 'tmo:transmissionTo',
         'title': 'transmissionTo'} })
    transmissionType: str = Field(default=..., title="transmissionType", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'TaskTransmission',
         'domain_of': ['TaskTransmission'],
         'exact_mappings': ['legacy_tmo:transmissionType'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'stateTypeRole',
         'multivalued': False,
         'name': 'transmissionType',
         'owner': 'TaskTransmission',
         'range': 'TransmissionType',
         'required': True,
         'slot_uri': 'tmo:transmissionType',
         'title': 'transmissionType'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'TaskTransmission',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class TransmissionState(StateTypeRole):
    """
    States a task can go through during transmission of an task.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'tmo:TransmissionState',
         'description': 'States a task can go through during transmission of an task.',
         'exact_mappings': ['legacy_tmo:TransmissionState'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'StateTypeRole',
         'name': 'TransmissionState',
         'slots': ['transmissionStateChangesFrom', 'transmissionStateChangesTo'],
         'title': 'TransmissionState'})

    transmissionStateChangesFrom: Optional[str] = Field(default=None, title="transmissionStateChangesFrom", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'TransmissionState',
         'domain_of': ['TransmissionState'],
         'exact_mappings': ['legacy_tmo:transmissionStateChangesFrom'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'stateTypeRole',
         'multivalued': False,
         'name': 'transmissionStateChangesFrom',
         'owner': 'TransmissionState',
         'range': 'TransmissionState',
         'required': False,
         'slot_uri': 'tmo:transmissionStateChangesFrom',
         'title': 'transmissionStateChangesFrom'} })
    transmissionStateChangesTo: Optional[str] = Field(default=None, title="transmissionStateChangesTo", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'TransmissionState',
         'domain_of': ['TransmissionState'],
         'exact_mappings': ['legacy_tmo:transmissionStateChangesTo'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'stateTypeRole',
         'multivalued': False,
         'name': 'transmissionStateChangesTo',
         'owner': 'TransmissionState',
         'range': 'TransmissionState',
         'required': False,
         'slot_uri': 'tmo:transmissionStateChangesTo',
         'title': 'transmissionStateChangesTo'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'TransmissionState',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class TransmissionType(StateTypeRole):
    """
    By means of the TransmissionType one can distinguish several different types which might imply a different business logic. e.g. delegation can mean that the results of the task fulfillment care to be reported back to the sender of the task.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'tmo:TransmissionType',
         'description': 'By means of the TransmissionType one can distinguish several '
                        'different types which might imply a different business logic. '
                        'e.g. delegation can mean that the results of the task '
                        'fulfillment care to be reported back to the sender of the '
                        'task.',
         'exact_mappings': ['legacy_tmo:TransmissionType'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'StateTypeRole',
         'name': 'TransmissionType',
         'title': 'TransmissionType'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'TransmissionType',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class UndirectedDependency(TaskDependency):
    """
    A symmetric relations between task.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'tmo:UndirectedDependency',
         'description': 'A symmetric relations between task.',
         'exact_mappings': ['legacy_tmo:UndirectedDependency'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'TaskDependency',
         'name': 'UndirectedDependency',
         'title': 'UndirectedDependency'})

    dependencyDescription: Optional[str] = Field(default=None, title="dependencyDescription", description="""Endusers can clarify why they created a depedency.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/08/15/nao#description'],
         'description': 'Endusers can clarify why they created a depedency.',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyDescription'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'dependencyDescription',
         'owner': 'UndirectedDependency',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'tmo:dependencyDescription',
         'title': 'dependencyDescription'} })
    dependencyMemberA: str = Field(default=..., title="dependencyMemberA", description="""The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed)""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
         'description': 'The semantic of this relation is defined in the sublclass of '
                        'undirected Dependency on which this property is stated. (The '
                        'subject of the statment where this property is expressed)',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyMemberA'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'taskReference',
         'multivalued': False,
         'name': 'dependencyMemberA',
         'owner': 'UndirectedDependency',
         'range': 'Task',
         'required': True,
         'slot_uri': 'tmo:dependencyMemberA',
         'title': 'dependencyMemberA'} })
    dependencyMemberB: str = Field(default=..., title="dependencyMemberB", description="""The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed)""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
         'description': 'The semantic of this relation is defined in the sublclass of '
                        'undirected Dependency on which this property is stated. (The '
                        'subject of the statment where this property is expressed)',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyMemberB'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'taskReference',
         'multivalued': False,
         'name': 'dependencyMemberB',
         'owner': 'UndirectedDependency',
         'range': 'Task',
         'required': True,
         'slot_uri': 'tmo:dependencyMemberB',
         'title': 'dependencyMemberB'} })
    dependencyOrderNumber: int = Field(default=..., title="dependencyOrderNumber", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyOrderNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'dependencyOrderNumber',
         'owner': 'UndirectedDependency',
         'range': 'integer',
         'required': True,
         'slot_uri': 'tmo:dependencyOrderNumber',
         'title': 'dependencyOrderNumber'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'UndirectedDependency',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class AssociationDependency(UndirectedDependency):
    """
    The source gives no description.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'tmo:AssociationDependency',
         'description': 'The source gives no description.',
         'exact_mappings': ['legacy_tmo:AssociationDependency'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'UndirectedDependency',
         'name': 'AssociationDependency',
         'title': 'AssociationDependency'})

    dependencyDescription: Optional[str] = Field(default=None, title="dependencyDescription", description="""Endusers can clarify why they created a depedency.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/08/15/nao#description'],
         'description': 'Endusers can clarify why they created a depedency.',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyDescription'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'dependencyDescription',
         'owner': 'AssociationDependency',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'tmo:dependencyDescription',
         'title': 'dependencyDescription'} })
    dependencyMemberA: str = Field(default=..., title="dependencyMemberA", description="""The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed)""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
         'description': 'The semantic of this relation is defined in the sublclass of '
                        'undirected Dependency on which this property is stated. (The '
                        'subject of the statment where this property is expressed)',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyMemberA'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'taskReference',
         'multivalued': False,
         'name': 'dependencyMemberA',
         'owner': 'AssociationDependency',
         'range': 'Task',
         'required': True,
         'slot_uri': 'tmo:dependencyMemberA',
         'title': 'dependencyMemberA'} })
    dependencyMemberB: str = Field(default=..., title="dependencyMemberB", description="""The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed)""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
         'description': 'The semantic of this relation is defined in the sublclass of '
                        'undirected Dependency on which this property is stated. (The '
                        'subject of the statment where this property is expressed)',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyMemberB'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'taskReference',
         'multivalued': False,
         'name': 'dependencyMemberB',
         'owner': 'AssociationDependency',
         'range': 'Task',
         'required': True,
         'slot_uri': 'tmo:dependencyMemberB',
         'title': 'dependencyMemberB'} })
    dependencyOrderNumber: int = Field(default=..., title="dependencyOrderNumber", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyOrderNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'dependencyOrderNumber',
         'owner': 'AssociationDependency',
         'range': 'integer',
         'required': True,
         'slot_uri': 'tmo:dependencyOrderNumber',
         'title': 'dependencyOrderNumber'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'AssociationDependency',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Interdependence(UndirectedDependency):
    """
    The source gives no description.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'tmo:Interdependence',
         'description': 'The source gives no description.',
         'exact_mappings': ['legacy_tmo:Interdependence'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'UndirectedDependency',
         'name': 'Interdependence',
         'title': 'Interdependence'})

    dependencyDescription: Optional[str] = Field(default=None, title="dependencyDescription", description="""Endusers can clarify why they created a depedency.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/08/15/nao#description'],
         'description': 'Endusers can clarify why they created a depedency.',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyDescription'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'dependencyDescription',
         'owner': 'Interdependence',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'tmo:dependencyDescription',
         'title': 'dependencyDescription'} })
    dependencyMemberA: str = Field(default=..., title="dependencyMemberA", description="""The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed)""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
         'description': 'The semantic of this relation is defined in the sublclass of '
                        'undirected Dependency on which this property is stated. (The '
                        'subject of the statment where this property is expressed)',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyMemberA'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'taskReference',
         'multivalued': False,
         'name': 'dependencyMemberA',
         'owner': 'Interdependence',
         'range': 'Task',
         'required': True,
         'slot_uri': 'tmo:dependencyMemberA',
         'title': 'dependencyMemberA'} })
    dependencyMemberB: str = Field(default=..., title="dependencyMemberB", description="""The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed)""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
         'description': 'The semantic of this relation is defined in the sublclass of '
                        'undirected Dependency on which this property is stated. (The '
                        'subject of the statment where this property is expressed)',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyMemberB'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'taskReference',
         'multivalued': False,
         'name': 'dependencyMemberB',
         'owner': 'Interdependence',
         'range': 'Task',
         'required': True,
         'slot_uri': 'tmo:dependencyMemberB',
         'title': 'dependencyMemberB'} })
    dependencyOrderNumber: int = Field(default=..., title="dependencyOrderNumber", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyOrderNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'dependencyOrderNumber',
         'owner': 'Interdependence',
         'range': 'integer',
         'required': True,
         'slot_uri': 'tmo:dependencyOrderNumber',
         'title': 'dependencyOrderNumber'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Interdependence',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class SimilarityDependence(UndirectedDependency):
    """
    The source gives no description.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'tmo:SimilarityDependence',
         'description': 'The source gives no description.',
         'exact_mappings': ['legacy_tmo:SimilarityDependence'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'UndirectedDependency',
         'name': 'SimilarityDependence',
         'title': 'SimilarityDependence'})

    dependencyDescription: Optional[str] = Field(default=None, title="dependencyDescription", description="""Endusers can clarify why they created a depedency.""", json_schema_extra = { "linkml_meta": {'annotations': {'range_declared': {'tag': 'range_declared', 'value': 'false'}},
         'broad_mappings': ['http://www.semanticdesktop.org/ontologies/2007/08/15/nao#description'],
         'description': 'Endusers can clarify why they created a depedency.',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyDescription'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'dependencyDescription',
         'owner': 'SimilarityDependence',
         'range': 'Resource',
         'required': False,
         'slot_uri': 'tmo:dependencyDescription',
         'title': 'dependencyDescription'} })
    dependencyMemberA: str = Field(default=..., title="dependencyMemberA", description="""The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed)""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
         'description': 'The semantic of this relation is defined in the sublclass of '
                        'undirected Dependency on which this property is stated. (The '
                        'subject of the statment where this property is expressed)',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyMemberA'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'taskReference',
         'multivalued': False,
         'name': 'dependencyMemberA',
         'owner': 'SimilarityDependence',
         'range': 'Task',
         'required': True,
         'slot_uri': 'tmo:dependencyMemberA',
         'title': 'dependencyMemberA'} })
    dependencyMemberB: str = Field(default=..., title="dependencyMemberB", description="""The semantic of this relation is defined in the sublclass of undirected Dependency on which this property is stated. (The subject of the statment where this property is expressed)""", json_schema_extra = { "linkml_meta": {'broad_mappings': ['https://w3id.org/semanticdesktop/pimo#associationMember'],
         'description': 'The semantic of this relation is defined in the sublclass of '
                        'undirected Dependency on which this property is stated. (The '
                        'subject of the statment where this property is expressed)',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyMemberB'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'taskReference',
         'multivalued': False,
         'name': 'dependencyMemberB',
         'owner': 'SimilarityDependence',
         'range': 'Task',
         'required': True,
         'slot_uri': 'tmo:dependencyMemberB',
         'title': 'dependencyMemberB'} })
    dependencyOrderNumber: int = Field(default=..., title="dependencyOrderNumber", description="""The source gives no description.""", json_schema_extra = { "linkml_meta": {'description': 'The source gives no description.',
         'domain': 'TaskDependency',
         'domain_of': ['TaskDependency'],
         'exact_mappings': ['legacy_tmo:dependencyOrderNumber'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'multivalued': False,
         'name': 'dependencyOrderNumber',
         'owner': 'SimilarityDependence',
         'range': 'integer',
         'required': True,
         'slot_uri': 'tmo:dependencyOrderNumber',
         'title': 'dependencyOrderNumber'} })
    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'SimilarityDependence',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


class Urgency(StateTypeRole):
    """
    The source gives no description.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'tmo:Urgency',
         'description': 'The source gives no description.',
         'exact_mappings': ['legacy_tmo:Urgency'],
         'from_schema': 'https://w3id.org/semanticdesktop/tmo',
         'is_a': 'StateTypeRole',
         'name': 'Urgency',
         'title': 'Urgency'})

    id: str = Field(default=..., description="""Identifier of a resource.""", json_schema_extra = { "linkml_meta": {'description': 'Identifier of a resource.',
         'domain_of': ['Resource'],
         'from_schema': 'https://w3id.org/semanticdesktop/base',
         'identifier': True,
         'name': 'id',
         'owner': 'Urgency',
         'range': 'uriorcurie',
         'required': True,
         'slot_uri': 'base:id'} })


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
Resource.model_rebuild()
AbilityCarrier.model_rebuild()
AbilityCarrierInvolvement.model_rebuild()
AgentAbilityCarrier.model_rebuild()
Attachment.model_rebuild()
PersonInvolvement.model_rebuild()
Role.model_rebuild()
Skill.model_rebuild()
StateTypeRole.model_rebuild()
AbilityCarrierRole.model_rebuild()
AttachmentRole.model_rebuild()
Delegability.model_rebuild()
Importance.model_rebuild()
PersonInvolvementRole.model_rebuild()
Priority.model_rebuild()
Task.model_rebuild()
TaskContainer.model_rebuild()
TaskDependency.model_rebuild()
PredecessorSuccessorDependency.model_rebuild()
PredecessorDependency.model_rebuild()
SuccessorDependency.model_rebuild()
SuperSubTaskDependency.model_rebuild()
TaskPrivacyState.model_rebuild()
TaskState.model_rebuild()
TaskTransmission.model_rebuild()
TransmissionState.model_rebuild()
TransmissionType.model_rebuild()
UndirectedDependency.model_rebuild()
AssociationDependency.model_rebuild()
Interdependence.model_rebuild()
SimilarityDependence.model_rebuild()
Urgency.model_rebuild()
