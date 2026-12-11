# Copyright 2007, NEPOMUK Consortium
# Copyright 2007-2009, DFKI
# Copyright 2009-2010, Evgeny Egorochkin <phreedom.stdin@gmail.com>
# Copyright 2009, Leo Sauermann <leo.sauermann@dfki.de>
# Copyright 2009-2012, Sebastian Trueg <trueg@kde.org>
# Copyright 2010, Andrew Lake <jamboarder@yahoo.com>
# Licence: https://semanticdesktop.link/licence/

# id: https://w3id.org/semanticdesktop/tmo
# description: The TMO vocabulary, adapted from its upstream source.
# license: BSD-style terms of the upstream LICENSE (upstream offers BSD-style or CC BY-SA 3.0): https://semanticdesktop.link/licence/

import dataclasses
import re
from dataclasses import dataclass
from datetime import (
    date,
    datetime,
    time
)
from typing import (
    Any,
    ClassVar,
    Dict,
    List,
    Optional,
    Union
)

from jsonasobj2 import (
    JsonObj,
    as_dict
)
from linkml_runtime.linkml_model.meta import (
    EnumDefinition,
    PermissibleValue,
    PvFormulaOptions
)
from linkml_runtime.utils.curienamespace import CurieNamespace
from linkml_runtime.utils.enumerations import EnumDefinitionImpl
from linkml_runtime.utils.formatutils import (
    camelcase,
    sfx,
    underscore
)
from linkml_runtime.utils.metamodelcore import (
    bnode,
    empty_dict,
    empty_list
)
from linkml_runtime.utils.slot import Slot
from linkml_runtime.utils.yamlutils import (
    YAMLRoot,
    extended_float,
    extended_int,
    extended_str
)
from rdflib import (
    Namespace,
    URIRef
)

from linkml_runtime.linkml_model.types import Datetime, Integer, String, Uriorcurie
from linkml_runtime.utils.metamodelcore import URIorCURIE, XSDDateTime

metamodel_version = "1.12.0"
version = "0.1.0"

# Namespaces
BASE = CurieNamespace('base', 'https://w3id.org/semanticdesktop/base#')
LEGACY_TMO = CurieNamespace('legacy_tmo', 'http://www.semanticdesktop.org/ontologies/2008/05/20/tmo#')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
RDFS = CurieNamespace('rdfs', 'http://www.w3.org/2000/01/rdf-schema#')
TMO = CurieNamespace('tmo', 'https://w3id.org/semanticdesktop/tmo#')
XSD = CurieNamespace('xsd', 'http://www.w3.org/2001/XMLSchema#')
DEFAULT_ = TMO


# Types
class XsdDuration(String):
    """ A length of time in the XML Schema duration form. """
    type_class_uri = XSD["duration"]
    type_class_curie = "xsd:duration"
    type_name = "xsdDuration"
    type_model_uri = TMO.XsdDuration


# Class references
class ResourceId(URIorCURIE):
    pass


class AbilityCarrierId(ResourceId):
    pass


class AbilityCarrierInvolvementId(ResourceId):
    pass


class AgentAbilityCarrierId(AbilityCarrierId):
    pass


class AttachmentId(ResourceId):
    pass


class PersonInvolvementId(ResourceId):
    pass


class RoleId(AbilityCarrierId):
    pass


class SkillId(AbilityCarrierId):
    pass


class StateTypeRoleId(ResourceId):
    pass


class AbilityCarrierRoleId(StateTypeRoleId):
    pass


class AttachmentRoleId(StateTypeRoleId):
    pass


class DelegabilityId(StateTypeRoleId):
    pass


class ImportanceId(StateTypeRoleId):
    pass


class PersonInvolvementRoleId(StateTypeRoleId):
    pass


class PriorityId(StateTypeRoleId):
    pass


class TaskId(ResourceId):
    pass


class TaskContainerId(ResourceId):
    pass


class TaskDependencyId(ResourceId):
    pass


class PredecessorSuccessorDependencyId(TaskDependencyId):
    pass


class PredecessorDependencyId(PredecessorSuccessorDependencyId):
    pass


class SuccessorDependencyId(PredecessorSuccessorDependencyId):
    pass


class SuperSubTaskDependencyId(TaskDependencyId):
    pass


class TaskPrivacyStateId(StateTypeRoleId):
    pass


class TaskStateId(StateTypeRoleId):
    pass


class TaskTransmissionId(ResourceId):
    pass


class TransmissionStateId(StateTypeRoleId):
    pass


class TransmissionTypeId(StateTypeRoleId):
    pass


class UndirectedDependencyId(TaskDependencyId):
    pass


class AssociationDependencyId(UndirectedDependencyId):
    pass


class InterdependenceId(UndirectedDependencyId):
    pass


class SimilarityDependenceId(UndirectedDependencyId):
    pass


class UrgencyId(StateTypeRoleId):
    pass


@dataclass(repr=False)
class Resource(YAMLRoot):
    """
    Anything that has an identifier; the root of every module.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = RDFS["Resource"]
    class_class_curie: ClassVar[str] = "rdfs:Resource"
    class_name: ClassVar[str] = "Resource"
    class_model_uri: ClassVar[URIRef] = TMO.Resource

    id: Union[str, ResourceId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ResourceId):
            self.id = ResourceId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AbilityCarrier(Resource):
    """
    AbilityCarrier is an abstract class which circumferences all entities which can take action or which are somehow
    involved in tasks.
    This is in other task conceptualizations rather named "actor". But here it is named AbilityCarrier because it is
    not neccessarily "active".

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
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["AbilityCarrier"]
    class_class_curie: ClassVar[str] = "tmo:AbilityCarrier"
    class_name: ClassVar[str] = "AbilityCarrier"
    class_model_uri: ClassVar[URIRef] = TMO.AbilityCarrier

    id: Union[str, AbilityCarrierId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, AbilityCarrierId):
            self.id = AbilityCarrierId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AbilityCarrierInvolvement(Resource):
    """
    The class AbilityCarrier_Involvement ties together an AbilityCarrier with an AbilityCarrier_Role. This is a role
    based modelling approach. An n-ary relation is realized.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["AbilityCarrierInvolvement"]
    class_class_curie: ClassVar[str] = "tmo:AbilityCarrierInvolvement"
    class_name: ClassVar[str] = "AbilityCarrierInvolvement"
    class_model_uri: ClassVar[URIRef] = TMO.AbilityCarrierInvolvement

    id: Union[str, AbilityCarrierInvolvementId] = None
    abilityCarrier: Union[str, AbilityCarrierId] = None
    abilityCarrierRole: Union[str, AbilityCarrierRoleId] = None
    abilityCarrierTask: Optional[Union[str, TaskId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, AbilityCarrierInvolvementId):
            self.id = AbilityCarrierInvolvementId(self.id)

        if self._is_empty(self.abilityCarrier):
            self.MissingRequiredField("abilityCarrier")
        if not isinstance(self.abilityCarrier, AbilityCarrierId):
            self.abilityCarrier = AbilityCarrierId(self.abilityCarrier)

        if self._is_empty(self.abilityCarrierRole):
            self.MissingRequiredField("abilityCarrierRole")
        if not isinstance(self.abilityCarrierRole, AbilityCarrierRoleId):
            self.abilityCarrierRole = AbilityCarrierRoleId(self.abilityCarrierRole)

        if self.abilityCarrierTask is not None and not isinstance(self.abilityCarrierTask, TaskId):
            self.abilityCarrierTask = TaskId(self.abilityCarrierTask)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AgentAbilityCarrier(AbilityCarrier):
    """
    The source gives no description.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["AgentAbilityCarrier"]
    class_class_curie: ClassVar[str] = "tmo:AgentAbilityCarrier"
    class_name: ClassVar[str] = "AgentAbilityCarrier"
    class_model_uri: ClassVar[URIRef] = TMO.AgentAbilityCarrier

    id: Union[str, AgentAbilityCarrierId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, AgentAbilityCarrierId):
            self.id = AgentAbilityCarrierId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Attachment(Resource):
    """
    By means of attachments, references to other resources can be established. Resources are information objects.
    Every Thing, which can be referenced, on the SSD is an information object. In contrast to the usual SSD
    references/associations, here additionally information can be specified. Further metadata about the role an
    attachment plays can be stated by means of instances of AttachmentRole. It can be expressed what the Role of
    attachment is e.g., regarding "desired/requested" or "required" or "potentially useful / somehow related" or
    "used/produced/achieved". The reference property models the actual link to the attached piece of information.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["Attachment"]
    class_class_curie: ClassVar[str] = "tmo:Attachment"
    class_name: ClassVar[str] = "Attachment"
    class_model_uri: ClassVar[URIRef] = TMO.Attachment

    id: Union[str, AttachmentId] = None
    attachmentReference: Union[str, ResourceId] = None
    attachmentRole: Optional[Union[str, AttachmentRoleId]] = None
    attachmentTask: Optional[Union[str, TaskId]] = None
    createdBy: Optional[Union[str, ResourceId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, AttachmentId):
            self.id = AttachmentId(self.id)

        if self._is_empty(self.attachmentReference):
            self.MissingRequiredField("attachmentReference")
        if not isinstance(self.attachmentReference, ResourceId):
            self.attachmentReference = ResourceId(self.attachmentReference)

        if self.attachmentRole is not None and not isinstance(self.attachmentRole, AttachmentRoleId):
            self.attachmentRole = AttachmentRoleId(self.attachmentRole)

        if self.attachmentTask is not None and not isinstance(self.attachmentTask, TaskId):
            self.attachmentTask = TaskId(self.attachmentTask)

        if self.createdBy is not None and not isinstance(self.createdBy, ResourceId):
            self.createdBy = ResourceId(self.createdBy)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PersonInvolvement(Resource):
    """
    PersonInvolvement realizes n-ary associations to Persons which are realtedd to an task. The involvement is further
    characterized by an PersonTaskRole.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["PersonInvolvement"]
    class_class_curie: ClassVar[str] = "tmo:PersonInvolvement"
    class_name: ClassVar[str] = "PersonInvolvement"
    class_model_uri: ClassVar[URIRef] = TMO.PersonInvolvement

    id: Union[str, PersonInvolvementId] = None
    involvedPerson: Union[str, ResourceId] = None
    involvedPersonRole: Union[str, PersonInvolvementRoleId] = None
    involvedPersonTask: Optional[Union[str, TaskId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, PersonInvolvementId):
            self.id = PersonInvolvementId(self.id)

        if self._is_empty(self.involvedPerson):
            self.MissingRequiredField("involvedPerson")
        if not isinstance(self.involvedPerson, ResourceId):
            self.involvedPerson = ResourceId(self.involvedPerson)

        if self._is_empty(self.involvedPersonRole):
            self.MissingRequiredField("involvedPersonRole")
        if not isinstance(self.involvedPersonRole, PersonInvolvementRoleId):
            self.involvedPersonRole = PersonInvolvementRoleId(self.involvedPersonRole)

        if self.involvedPersonTask is not None and not isinstance(self.involvedPersonTask, TaskId):
            self.involvedPersonTask = TaskId(self.involvedPersonTask)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Role(AbilityCarrier):
    """
    examples: Architect, Developer, ...
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["Role"]
    class_class_curie: ClassVar[str] = "tmo:Role"
    class_name: ClassVar[str] = "Role"
    class_model_uri: ClassVar[URIRef] = TMO.Role

    id: Union[str, RoleId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, RoleId):
            self.id = RoleId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Skill(AbilityCarrier):
    """
    examples are e.g. technologies like Java, XML,  ...
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["Skill"]
    class_class_curie: ClassVar[str] = "tmo:Skill"
    class_name: ClassVar[str] = "Skill"
    class_model_uri: ClassVar[URIRef] = TMO.Skill

    id: Union[str, SkillId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SkillId):
            self.id = SkillId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class StateTypeRole(Resource):
    """
    StateTypeRole is an abstract class which subsumes various other classes which represent "states" or roles e.g. in
    role based modelling conpetualisations.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["StateTypeRole"]
    class_class_curie: ClassVar[str] = "tmo:StateTypeRole"
    class_name: ClassVar[str] = "StateTypeRole"
    class_model_uri: ClassVar[URIRef] = TMO.StateTypeRole

    id: Union[str, StateTypeRoleId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, StateTypeRoleId):
            self.id = StateTypeRoleId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AbilityCarrierRole(StateTypeRole):
    """
    Examples instances of AbilityCarrirRoles are e.g. "requested", "required" and "used" which further specify the
    type a person was involved in.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["AbilityCarrierRole"]
    class_class_curie: ClassVar[str] = "tmo:AbilityCarrierRole"
    class_name: ClassVar[str] = "AbilityCarrierRole"
    class_model_uri: ClassVar[URIRef] = TMO.AbilityCarrierRole

    id: Union[str, AbilityCarrierRoleId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, AbilityCarrierRoleId):
            self.id = AbilityCarrierRoleId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AttachmentRole(StateTypeRole):
    """
    AttachmentRoles further specify the type of how an attachment relates to a task. Example instances of
    AttachmentRoles are e.g. "desired_request", "required" and "used".
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["AttachmentRole"]
    class_class_curie: ClassVar[str] = "tmo:AttachmentRole"
    class_name: ClassVar[str] = "AttachmentRole"
    class_model_uri: ClassVar[URIRef] = TMO.AttachmentRole

    id: Union[str, AttachmentRoleId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, AttachmentRoleId):
            self.id = AttachmentRoleId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Delegability(StateTypeRole):
    """
    The source gives no description.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["Delegability"]
    class_class_curie: ClassVar[str] = "tmo:Delegability"
    class_name: ClassVar[str] = "Delegability"
    class_model_uri: ClassVar[URIRef] = TMO.Delegability

    id: Union[str, DelegabilityId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DelegabilityId):
            self.id = DelegabilityId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Importance(StateTypeRole):
    """
    The source gives no description.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["Importance"]
    class_class_curie: ClassVar[str] = "tmo:Importance"
    class_name: ClassVar[str] = "Importance"
    class_model_uri: ClassVar[URIRef] = TMO.Importance

    id: Union[str, ImportanceId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ImportanceId):
            self.id = ImportanceId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PersonInvolvementRole(StateTypeRole):
    """
    They further specify the type a person was related to an task.
    Examples instances  of AttachmentRoles are e.g.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["PersonInvolvementRole"]
    class_class_curie: ClassVar[str] = "tmo:PersonInvolvementRole"
    class_name: ClassVar[str] = "PersonInvolvementRole"
    class_model_uri: ClassVar[URIRef] = TMO.PersonInvolvementRole

    id: Union[str, PersonInvolvementRoleId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, PersonInvolvementRoleId):
            self.id = PersonInvolvementRoleId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Priority(StateTypeRole):
    """
    The source gives no description.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["Priority"]
    class_class_curie: ClassVar[str] = "tmo:Priority"
    class_name: ClassVar[str] = "Priority"
    class_model_uri: ClassVar[URIRef] = TMO.Priority

    id: Union[str, PriorityId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, PriorityId):
            self.id = PriorityId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Task(Resource):
    """
    The tmo:task is the central entitiey of the tmo. Task can range from vague things to be possibly done in e distant
    future to concrete things to be done in a precise forseeable manner. It is not unrealisitc to assume that
    knowledge worker have hundred or more tasks a day.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["Task"]
    class_class_curie: ClassVar[str] = "tmo:Task"
    class_name: ClassVar[str] = "Task"
    class_model_uri: ClassVar[URIRef] = TMO.Task

    id: Union[str, TaskId] = None
    taskId: str = None
    taskState: Union[str, TaskStateId] = None
    abilityCarrierInvolvement: Optional[Union[Union[str, AbilityCarrierInvolvementId], list[Union[str, AbilityCarrierInvolvementId]]]] = empty_list()
    actualCompletion: Optional[str] = None
    actualEndTime: Optional[Union[str, XSDDateTime]] = None
    actualStartTime: Optional[Union[str, XSDDateTime]] = None
    attachment: Optional[Union[Union[str, AttachmentId], list[Union[str, AttachmentId]]]] = empty_list()
    contextThread: Optional[Union[str, ResourceId]] = None
    delegability: Optional[Union[str, DelegabilityId]] = None
    dependency: Optional[Union[Union[str, TaskDependencyId], list[Union[str, TaskDependencyId]]]] = empty_list()
    dueDate: Optional[Union[str, XSDDateTime]] = None
    importance: Optional[Union[str, ImportanceId]] = None
    indexPosition: Optional[str] = None
    involvedPersons: Optional[Union[Union[str, PersonInvolvementId], list[Union[str, PersonInvolvementId]]]] = empty_list()
    lastReviewDate: Optional[Union[str, XSDDateTime]] = None
    logEntry: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    nextReviewIntervall: Optional[int] = None
    priority: Optional[Union[str, PriorityId]] = None
    subTask: Optional[Union[Union[str, TaskId], list[Union[str, TaskId]]]] = empty_list()
    subTaskOrdering: Optional[Union[str, ResourceId]] = None
    superTask: Optional[Union[str, TaskId]] = None
    targetCompletion: Optional[str] = None
    targetEndTime: Optional[Union[str, XSDDateTime]] = None
    targetStartTime: Optional[Union[str, XSDDateTime]] = None
    taskDescription: Optional[Union[str, ResourceId]] = None
    taskGoal: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    taskName: Optional[str] = None
    taskPrivacyState: Optional[Union[str, TaskPrivacyStateId]] = None
    taskReference: Optional[Union[str, TaskId]] = None
    taskSource: Optional[Union[str, ResourceId]] = None
    taskTransmission: Optional[Union[Union[str, TaskTransmissionId], list[Union[str, TaskTransmissionId]]]] = empty_list()
    urgency: Optional[Union[str, UrgencyId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TaskId):
            self.id = TaskId(self.id)

        if self._is_empty(self.taskId):
            self.MissingRequiredField("taskId")
        if not isinstance(self.taskId, str):
            self.taskId = str(self.taskId)

        if self._is_empty(self.taskState):
            self.MissingRequiredField("taskState")
        if not isinstance(self.taskState, TaskStateId):
            self.taskState = TaskStateId(self.taskState)

        if not isinstance(self.abilityCarrierInvolvement, list):
            self.abilityCarrierInvolvement = [self.abilityCarrierInvolvement] if self.abilityCarrierInvolvement is not None else []
        self.abilityCarrierInvolvement = [v if isinstance(v, AbilityCarrierInvolvementId) else AbilityCarrierInvolvementId(v) for v in self.abilityCarrierInvolvement]

        if self.actualCompletion is not None and not isinstance(self.actualCompletion, str):
            self.actualCompletion = str(self.actualCompletion)

        if self.actualEndTime is not None and not isinstance(self.actualEndTime, XSDDateTime):
            self.actualEndTime = XSDDateTime(self.actualEndTime)

        if self.actualStartTime is not None and not isinstance(self.actualStartTime, XSDDateTime):
            self.actualStartTime = XSDDateTime(self.actualStartTime)

        if not isinstance(self.attachment, list):
            self.attachment = [self.attachment] if self.attachment is not None else []
        self.attachment = [v if isinstance(v, AttachmentId) else AttachmentId(v) for v in self.attachment]

        if self.contextThread is not None and not isinstance(self.contextThread, ResourceId):
            self.contextThread = ResourceId(self.contextThread)

        if self.delegability is not None and not isinstance(self.delegability, DelegabilityId):
            self.delegability = DelegabilityId(self.delegability)

        if not isinstance(self.dependency, list):
            self.dependency = [self.dependency] if self.dependency is not None else []
        self.dependency = [v if isinstance(v, TaskDependencyId) else TaskDependencyId(v) for v in self.dependency]

        if self.dueDate is not None and not isinstance(self.dueDate, XSDDateTime):
            self.dueDate = XSDDateTime(self.dueDate)

        if self.importance is not None and not isinstance(self.importance, ImportanceId):
            self.importance = ImportanceId(self.importance)

        if self.indexPosition is not None and not isinstance(self.indexPosition, str):
            self.indexPosition = str(self.indexPosition)

        if not isinstance(self.involvedPersons, list):
            self.involvedPersons = [self.involvedPersons] if self.involvedPersons is not None else []
        self.involvedPersons = [v if isinstance(v, PersonInvolvementId) else PersonInvolvementId(v) for v in self.involvedPersons]

        if self.lastReviewDate is not None and not isinstance(self.lastReviewDate, XSDDateTime):
            self.lastReviewDate = XSDDateTime(self.lastReviewDate)

        if not isinstance(self.logEntry, list):
            self.logEntry = [self.logEntry] if self.logEntry is not None else []
        self.logEntry = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.logEntry]

        if self.nextReviewIntervall is not None and not isinstance(self.nextReviewIntervall, int):
            self.nextReviewIntervall = int(self.nextReviewIntervall)

        if self.priority is not None and not isinstance(self.priority, PriorityId):
            self.priority = PriorityId(self.priority)

        if not isinstance(self.subTask, list):
            self.subTask = [self.subTask] if self.subTask is not None else []
        self.subTask = [v if isinstance(v, TaskId) else TaskId(v) for v in self.subTask]

        if self.subTaskOrdering is not None and not isinstance(self.subTaskOrdering, ResourceId):
            self.subTaskOrdering = ResourceId(self.subTaskOrdering)

        if self.superTask is not None and not isinstance(self.superTask, TaskId):
            self.superTask = TaskId(self.superTask)

        if self.targetCompletion is not None and not isinstance(self.targetCompletion, str):
            self.targetCompletion = str(self.targetCompletion)

        if self.targetEndTime is not None and not isinstance(self.targetEndTime, XSDDateTime):
            self.targetEndTime = XSDDateTime(self.targetEndTime)

        if self.targetStartTime is not None and not isinstance(self.targetStartTime, XSDDateTime):
            self.targetStartTime = XSDDateTime(self.targetStartTime)

        if self.taskDescription is not None and not isinstance(self.taskDescription, ResourceId):
            self.taskDescription = ResourceId(self.taskDescription)

        if not isinstance(self.taskGoal, list):
            self.taskGoal = [self.taskGoal] if self.taskGoal is not None else []
        self.taskGoal = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.taskGoal]

        if self.taskName is not None and not isinstance(self.taskName, str):
            self.taskName = str(self.taskName)

        if self.taskPrivacyState is not None and not isinstance(self.taskPrivacyState, TaskPrivacyStateId):
            self.taskPrivacyState = TaskPrivacyStateId(self.taskPrivacyState)

        if self.taskReference is not None and not isinstance(self.taskReference, TaskId):
            self.taskReference = TaskId(self.taskReference)

        if self.taskSource is not None and not isinstance(self.taskSource, ResourceId):
            self.taskSource = ResourceId(self.taskSource)

        if not isinstance(self.taskTransmission, list):
            self.taskTransmission = [self.taskTransmission] if self.taskTransmission is not None else []
        self.taskTransmission = [v if isinstance(v, TaskTransmissionId) else TaskTransmissionId(v) for v in self.taskTransmission]

        if self.urgency is not None and not isinstance(self.urgency, UrgencyId):
            self.urgency = UrgencyId(self.urgency)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TaskContainer(Resource):
    """
    The source gives no description.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["TaskContainer"]
    class_class_curie: ClassVar[str] = "tmo:TaskContainer"
    class_name: ClassVar[str] = "TaskContainer"
    class_model_uri: ClassVar[URIRef] = TMO.TaskContainer

    id: Union[str, TaskContainerId] = None
    containsTask: Optional[Union[Union[str, TaskId], list[Union[str, TaskId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TaskContainerId):
            self.id = TaskContainerId(self.id)

        if not isinstance(self.containsTask, list):
            self.containsTask = [self.containsTask] if self.containsTask is not None else []
        self.containsTask = [v if isinstance(v, TaskId) else TaskId(v) for v in self.containsTask]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TaskDependency(Resource):
    """
    Between the tasks, further dependencies may exist. These dependencies allow for a graph network structure. For
    ease of use, dependencies should not be too frequent, otherwise the primarily character of a hierarchy would be
    diminished and a consequent graph representation would become considerable. However, such a graph representation
    has other drawbacks, the user is likely to loose oversight, tree structures are more helpful in structuring the
    work.

    A dependency relation is characterized by the type of the relation and by an additional description. There are
    different possibilities for dependency relations between tasks.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["TaskDependency"]
    class_class_curie: ClassVar[str] = "tmo:TaskDependency"
    class_name: ClassVar[str] = "TaskDependency"
    class_model_uri: ClassVar[URIRef] = TMO.TaskDependency

    id: Union[str, TaskDependencyId] = None
    dependencyMemberA: Union[str, TaskId] = None
    dependencyMemberB: Union[str, TaskId] = None
    dependencyOrderNumber: int = None
    dependencyDescription: Optional[Union[str, ResourceId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TaskDependencyId):
            self.id = TaskDependencyId(self.id)

        if self._is_empty(self.dependencyMemberA):
            self.MissingRequiredField("dependencyMemberA")
        if not isinstance(self.dependencyMemberA, TaskId):
            self.dependencyMemberA = TaskId(self.dependencyMemberA)

        if self._is_empty(self.dependencyMemberB):
            self.MissingRequiredField("dependencyMemberB")
        if not isinstance(self.dependencyMemberB, TaskId):
            self.dependencyMemberB = TaskId(self.dependencyMemberB)

        if self._is_empty(self.dependencyOrderNumber):
            self.MissingRequiredField("dependencyOrderNumber")
        if not isinstance(self.dependencyOrderNumber, int):
            self.dependencyOrderNumber = int(self.dependencyOrderNumber)

        if self.dependencyDescription is not None and not isinstance(self.dependencyDescription, ResourceId):
            self.dependencyDescription = ResourceId(self.dependencyDescription)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PredecessorSuccessorDependency(TaskDependency):
    """
    The PredecessorSuccessorDependency enables a directed relation between task. By means of the concrete sublcasses
    one can further distinguish from which point of view this relation is created.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["PredecessorSuccessorDependency"]
    class_class_curie: ClassVar[str] = "tmo:PredecessorSuccessorDependency"
    class_name: ClassVar[str] = "PredecessorSuccessorDependency"
    class_model_uri: ClassVar[URIRef] = TMO.PredecessorSuccessorDependency

    id: Union[str, PredecessorSuccessorDependencyId] = None
    dependencyMemberA: Union[str, TaskId] = None
    dependencyMemberB: Union[str, TaskId] = None
    dependencyOrderNumber: int = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, PredecessorSuccessorDependencyId):
            self.id = PredecessorSuccessorDependencyId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PredecessorDependency(PredecessorSuccessorDependency):
    """
    In a  PredecessorDependency the dependencyMemberA is the task which is to be executed before dependencyMemberB.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["PredecessorDependency"]
    class_class_curie: ClassVar[str] = "tmo:PredecessorDependency"
    class_name: ClassVar[str] = "PredecessorDependency"
    class_model_uri: ClassVar[URIRef] = TMO.PredecessorDependency

    id: Union[str, PredecessorDependencyId] = None
    dependencyMemberA: Union[str, TaskId] = None
    dependencyMemberB: Union[str, TaskId] = None
    dependencyOrderNumber: int = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, PredecessorDependencyId):
            self.id = PredecessorDependencyId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SuccessorDependency(PredecessorSuccessorDependency):
    """
    In a SuccessorrDependency the dependencyMemberA is the task which is to be executed after dependencyMemberB.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["SuccessorDependency"]
    class_class_curie: ClassVar[str] = "tmo:SuccessorDependency"
    class_name: ClassVar[str] = "SuccessorDependency"
    class_model_uri: ClassVar[URIRef] = TMO.SuccessorDependency

    id: Union[str, SuccessorDependencyId] = None
    dependencyMemberA: Union[str, TaskId] = None
    dependencyMemberB: Union[str, TaskId] = None
    dependencyOrderNumber: int = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SuccessorDependencyId):
            self.id = SuccessorDependencyId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SuperSubTaskDependency(TaskDependency):
    """
    By means of the SuperSubTaskDependency one can further describe the subtask-supertask relation .e.g by an
    descriptin. This enables an n-ary relation between subtask and supertask.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["SuperSubTaskDependency"]
    class_class_curie: ClassVar[str] = "tmo:SuperSubTaskDependency"
    class_name: ClassVar[str] = "SuperSubTaskDependency"
    class_model_uri: ClassVar[URIRef] = TMO.SuperSubTaskDependency

    id: Union[str, SuperSubTaskDependencyId] = None
    dependencyMemberA: Union[str, TaskId] = None
    dependencyMemberB: Union[str, TaskId] = None
    dependencyOrderNumber: int = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SuperSubTaskDependencyId):
            self.id = SuperSubTaskDependencyId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TaskPrivacyState(StateTypeRole):
    """
    Privacy Status serves for the separation between a professional and a private purpose of a task. This attribute
    provides with the values "professional/private" a high-level separation of privacy in terms of setting
    distribution and access
    rights to other users for the task.
    This separation may arise as a general Nepomuk issue and may therefore be handled in conjunction with a privacy
    preserving SSD architecture.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["TaskPrivacyState"]
    class_class_curie: ClassVar[str] = "tmo:TaskPrivacyState"
    class_name: ClassVar[str] = "TaskPrivacyState"
    class_model_uri: ClassVar[URIRef] = TMO.TaskPrivacyState

    id: Union[str, TaskPrivacyStateId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TaskPrivacyStateId):
            self.id = TaskPrivacyStateId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TaskState(StateTypeRole):
    """
    The task state property allows tracking a task during its lifecycle. Initially the state is just "created".
    The TaskState class was modeled so that for each state can be set which the typical prior and posterior states
    are. This has the advantage that e.g. a UI can retrieve the allowed states at runtime from the ontology; rather
    can having this potentially changing knowledge hard coded. But the prior and posterior states are only defaults;
    the human user is always free to change the state.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["TaskState"]
    class_class_curie: ClassVar[str] = "tmo:TaskState"
    class_name: ClassVar[str] = "TaskState"
    class_model_uri: ClassVar[URIRef] = TMO.TaskState

    id: Union[str, TaskStateId] = None
    taskStateChangesFrom: Optional[Union[str, TaskStateId]] = None
    taskStateChangesTo: Optional[Union[str, TaskStateId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TaskStateId):
            self.id = TaskStateId(self.id)

        if self.taskStateChangesFrom is not None and not isinstance(self.taskStateChangesFrom, TaskStateId):
            self.taskStateChangesFrom = TaskStateId(self.taskStateChangesFrom)

        if self.taskStateChangesTo is not None and not isinstance(self.taskStateChangesTo, TaskStateId):
            self.taskStateChangesTo = TaskStateId(self.taskStateChangesTo)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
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
    useful after the process of sending a task was completed. Task Delegation is a process where the sender of the
    task restricts the
    access rights of the receiver. This includes the right to distribute further
    this task and additionally the obligation to give feedback to the sender.
    The person that receives a task by delegation usually has not the full
    control about the task. The attributes described in the following section
    have the purpose to enable such "access rights". The receiver will also
    probably have obligations regarding what to report to whom at which
    time.
    In contrast, the simplest case is that all rights are granted to the receiver
    and there is no feedback desired by the sender. What to do with the task
    may be apparent by the organization context, or it may be left to the
    receiver. This is like sending an email – but with the advantage that the
    information is transferred in the "task space" of the participating persons.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["TaskTransmission"]
    class_class_curie: ClassVar[str] = "tmo:TaskTransmission"
    class_name: ClassVar[str] = "TaskTransmission"
    class_model_uri: ClassVar[URIRef] = TMO.TaskTransmission

    id: Union[str, TaskTransmissionId] = None
    transmissionFrom: Union[str, ResourceId] = None
    transmissionState: Union[str, TransmissionStateId] = None
    transmissionTask: Union[str, TaskId] = None
    transmissionTo: Union[str, ResourceId] = None
    transmissionType: Union[str, TransmissionTypeId] = None
    receiveDateTime: Optional[Union[str, XSDDateTime]] = None
    sendDateTime: Optional[Union[str, XSDDateTime]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TaskTransmissionId):
            self.id = TaskTransmissionId(self.id)

        if self._is_empty(self.transmissionFrom):
            self.MissingRequiredField("transmissionFrom")
        if not isinstance(self.transmissionFrom, ResourceId):
            self.transmissionFrom = ResourceId(self.transmissionFrom)

        if self._is_empty(self.transmissionState):
            self.MissingRequiredField("transmissionState")
        if not isinstance(self.transmissionState, TransmissionStateId):
            self.transmissionState = TransmissionStateId(self.transmissionState)

        if self._is_empty(self.transmissionTask):
            self.MissingRequiredField("transmissionTask")
        if not isinstance(self.transmissionTask, TaskId):
            self.transmissionTask = TaskId(self.transmissionTask)

        if self._is_empty(self.transmissionTo):
            self.MissingRequiredField("transmissionTo")
        if not isinstance(self.transmissionTo, ResourceId):
            self.transmissionTo = ResourceId(self.transmissionTo)

        if self._is_empty(self.transmissionType):
            self.MissingRequiredField("transmissionType")
        if not isinstance(self.transmissionType, TransmissionTypeId):
            self.transmissionType = TransmissionTypeId(self.transmissionType)

        if self.receiveDateTime is not None and not isinstance(self.receiveDateTime, XSDDateTime):
            self.receiveDateTime = XSDDateTime(self.receiveDateTime)

        if self.sendDateTime is not None and not isinstance(self.sendDateTime, XSDDateTime):
            self.sendDateTime = XSDDateTime(self.sendDateTime)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TransmissionState(StateTypeRole):
    """
    States a task can go through during transmission of an task.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["TransmissionState"]
    class_class_curie: ClassVar[str] = "tmo:TransmissionState"
    class_name: ClassVar[str] = "TransmissionState"
    class_model_uri: ClassVar[URIRef] = TMO.TransmissionState

    id: Union[str, TransmissionStateId] = None
    transmissionStateChangesFrom: Optional[Union[str, TransmissionStateId]] = None
    transmissionStateChangesTo: Optional[Union[str, TransmissionStateId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TransmissionStateId):
            self.id = TransmissionStateId(self.id)

        if self.transmissionStateChangesFrom is not None and not isinstance(self.transmissionStateChangesFrom, TransmissionStateId):
            self.transmissionStateChangesFrom = TransmissionStateId(self.transmissionStateChangesFrom)

        if self.transmissionStateChangesTo is not None and not isinstance(self.transmissionStateChangesTo, TransmissionStateId):
            self.transmissionStateChangesTo = TransmissionStateId(self.transmissionStateChangesTo)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TransmissionType(StateTypeRole):
    """
    By means of the TransmissionType one can distinguish several different types which might imply a different
    business logic. e.g. delegation can mean that the results of the task fulfillment care to be reported back to the
    sender of the task.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["TransmissionType"]
    class_class_curie: ClassVar[str] = "tmo:TransmissionType"
    class_name: ClassVar[str] = "TransmissionType"
    class_model_uri: ClassVar[URIRef] = TMO.TransmissionType

    id: Union[str, TransmissionTypeId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TransmissionTypeId):
            self.id = TransmissionTypeId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UndirectedDependency(TaskDependency):
    """
    A symmetric relations between task.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["UndirectedDependency"]
    class_class_curie: ClassVar[str] = "tmo:UndirectedDependency"
    class_name: ClassVar[str] = "UndirectedDependency"
    class_model_uri: ClassVar[URIRef] = TMO.UndirectedDependency

    id: Union[str, UndirectedDependencyId] = None
    dependencyMemberA: Union[str, TaskId] = None
    dependencyMemberB: Union[str, TaskId] = None
    dependencyOrderNumber: int = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, UndirectedDependencyId):
            self.id = UndirectedDependencyId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AssociationDependency(UndirectedDependency):
    """
    The source gives no description.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["AssociationDependency"]
    class_class_curie: ClassVar[str] = "tmo:AssociationDependency"
    class_name: ClassVar[str] = "AssociationDependency"
    class_model_uri: ClassVar[URIRef] = TMO.AssociationDependency

    id: Union[str, AssociationDependencyId] = None
    dependencyMemberA: Union[str, TaskId] = None
    dependencyMemberB: Union[str, TaskId] = None
    dependencyOrderNumber: int = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, AssociationDependencyId):
            self.id = AssociationDependencyId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Interdependence(UndirectedDependency):
    """
    The source gives no description.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["Interdependence"]
    class_class_curie: ClassVar[str] = "tmo:Interdependence"
    class_name: ClassVar[str] = "Interdependence"
    class_model_uri: ClassVar[URIRef] = TMO.Interdependence

    id: Union[str, InterdependenceId] = None
    dependencyMemberA: Union[str, TaskId] = None
    dependencyMemberB: Union[str, TaskId] = None
    dependencyOrderNumber: int = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, InterdependenceId):
            self.id = InterdependenceId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SimilarityDependence(UndirectedDependency):
    """
    The source gives no description.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["SimilarityDependence"]
    class_class_curie: ClassVar[str] = "tmo:SimilarityDependence"
    class_name: ClassVar[str] = "SimilarityDependence"
    class_model_uri: ClassVar[URIRef] = TMO.SimilarityDependence

    id: Union[str, SimilarityDependenceId] = None
    dependencyMemberA: Union[str, TaskId] = None
    dependencyMemberB: Union[str, TaskId] = None
    dependencyOrderNumber: int = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SimilarityDependenceId):
            self.id = SimilarityDependenceId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Urgency(StateTypeRole):
    """
    The source gives no description.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TMO["Urgency"]
    class_class_curie: ClassVar[str] = "tmo:Urgency"
    class_name: ClassVar[str] = "Urgency"
    class_model_uri: ClassVar[URIRef] = TMO.Urgency

    id: Union[str, UrgencyId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, UrgencyId):
            self.id = UrgencyId(self.id)

        super().__post_init__(**kwargs)


# Enumerations
class AbilityCarrierRoleEnum(EnumDefinitionImpl):
    """
    Individuals of the class AbilityCarrierRole.
    """
    TMO_Instance_AbilityCarrierRole_Requested = PermissibleValue(
        text="TMO_Instance_AbilityCarrierRole_Requested",
        title="TMO_Instance_AbilityCarrierRole_Requested",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_AbilityCarrierRole_Requested"])
    TMO_Instance_AbilityCarrierRole_Required = PermissibleValue(
        text="TMO_Instance_AbilityCarrierRole_Required",
        title="TMO_Instance_AbilityCarrierRole_Required",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_AbilityCarrierRole_Required"])
    TMO_Instance_AbilityCarrierRole_Used = PermissibleValue(
        text="TMO_Instance_AbilityCarrierRole_Used",
        title="TMO_Instance_AbilityCarrierRole_Used",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_AbilityCarrierRole_Used"])

    _defn = EnumDefinition(
        name="AbilityCarrierRoleEnum",
        description="Individuals of the class AbilityCarrierRole.",
    )

class AttachmentRoleEnum(EnumDefinitionImpl):
    """
    Individuals of the class AttachmentRole.
    """
    TMO_Instance_AttachmentRole_Desired_Requested = PermissibleValue(
        text="TMO_Instance_AttachmentRole_Desired_Requested",
        title="TMO_Instance_AttachmentRole_Desired_Requested",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_AttachmentRole_Desired_Requested"])
    TMO_Instance_AttachmentRole_Related = PermissibleValue(
        text="TMO_Instance_AttachmentRole_Related",
        title="TMO_Instance_AttachmentRole_Related",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_AttachmentRole_Related"])
    TMO_Instance_AttachmentRole_Required = PermissibleValue(
        text="TMO_Instance_AttachmentRole_Required",
        title="TMO_Instance_AttachmentRole_Required",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_AttachmentRole_Required"])
    TMO_Instance_AttachmentRole_Used = PermissibleValue(
        text="TMO_Instance_AttachmentRole_Used",
        title="TMO_Instance_AttachmentRole_Used",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_AttachmentRole_Used"])

    _defn = EnumDefinition(
        name="AttachmentRoleEnum",
        description="Individuals of the class AttachmentRole.",
    )

class DelegabilityEnum(EnumDefinitionImpl):
    """
    Individuals of the class Delegability.
    """
    TMO_Instance_Delegability_High = PermissibleValue(
        text="TMO_Instance_Delegability_High",
        title="TMO_Instance_Delegability_High",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_Delegability_High"])
    TMO_Instance_Delegability_Low = PermissibleValue(
        text="TMO_Instance_Delegability_Low",
        title="TMO_Instance_Delegability_Low",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_Delegability_Low"])
    TMO_Instance_Delegability_Medium = PermissibleValue(
        text="TMO_Instance_Delegability_Medium",
        title="TMO_Instance_Delegability_Medium",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_Delegability_Medium"])
    TMO_Instance_Delegability_Never = PermissibleValue(
        text="TMO_Instance_Delegability_Never",
        title="TMO_Instance_Delegability_Never",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_Delegability_Never"])
    TMO_Instance_Delegability_Unrestricted = PermissibleValue(
        text="TMO_Instance_Delegability_Unrestricted",
        title="TMO_Instance_Delegability_Unrestricted",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_Delegability_Unrestricted"])

    _defn = EnumDefinition(
        name="DelegabilityEnum",
        description="Individuals of the class Delegability.",
    )

class ImportanceEnum(EnumDefinitionImpl):
    """
    Individuals of the class Importance.
    """
    TMO_Instance_Importance_01 = PermissibleValue(
        text="TMO_Instance_Importance_01",
        title="TMO_Instance_Importance_01",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_Importance_01"])
    TMO_Instance_Importance_02 = PermissibleValue(
        text="TMO_Instance_Importance_02",
        title="TMO_Instance_Importance_02",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_Importance_02"])
    TMO_Instance_Importance_03 = PermissibleValue(
        text="TMO_Instance_Importance_03",
        title="TMO_Instance_Importance_03",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_Importance_03"])
    TMO_Instance_Importance_04 = PermissibleValue(
        text="TMO_Instance_Importance_04",
        title="TMO_Instance_Importance_04",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_Importance_04"])
    TMO_Instance_Importance_05 = PermissibleValue(
        text="TMO_Instance_Importance_05",
        title="TMO_Instance_Importance_05",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_Importance_05"])
    TMO_Instance_Importance_06 = PermissibleValue(
        text="TMO_Instance_Importance_06",
        title="TMO_Instance_Importance_06",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_Importance_06"])
    TMO_Instance_Importance_07 = PermissibleValue(
        text="TMO_Instance_Importance_07",
        title="TMO_Instance_Importance_07",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_Importance_07"])
    TMO_Instance_Importance_08 = PermissibleValue(
        text="TMO_Instance_Importance_08",
        title="TMO_Instance_Importance_08",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_Importance_08"])
    TMO_Instance_Importance_09 = PermissibleValue(
        text="TMO_Instance_Importance_09",
        title="TMO_Instance_Importance_09",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_Importance_09"])
    TMO_Instance_Importance_10 = PermissibleValue(
        text="TMO_Instance_Importance_10",
        title="TMO_Instance_Importance_10",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_Importance_10"])

    _defn = EnumDefinition(
        name="ImportanceEnum",
        description="Individuals of the class Importance.",
    )

class PersonInvolvementRoleEnum(EnumDefinitionImpl):
    """
    Individuals of the class PersonInvolvementRole.
    """
    TMO_Instance_PersonInvolvementRole_Analyst = PermissibleValue(
        text="TMO_Instance_PersonInvolvementRole_Analyst",
        title="TMO_Instance_PersonInvolvementRole_Analyst",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_PersonInvolvementRole_Analyst"])
    TMO_Instance_PersonInvolvementRole_Collaborator = PermissibleValue(
        text="TMO_Instance_PersonInvolvementRole_Collaborator",
        title="TMO_Instance_PersonInvolvementRole_Collaborator",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_PersonInvolvementRole_Collaborator"])
    TMO_Instance_PersonInvolvementRole_Controller = PermissibleValue(
        text="TMO_Instance_PersonInvolvementRole_Controller",
        title="TMO_Instance_PersonInvolvementRole_Controller",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_PersonInvolvementRole_Controller"])
    TMO_Instance_PersonInvolvementRole_Creator = PermissibleValue(
        text="TMO_Instance_PersonInvolvementRole_Creator",
        title="TMO_Instance_PersonInvolvementRole_Creator",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_PersonInvolvementRole_Creator"])
    TMO_Instance_PersonInvolvementRole_Delegate = PermissibleValue(
        text="TMO_Instance_PersonInvolvementRole_Delegate",
        title="TMO_Instance_PersonInvolvementRole_Delegate",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_PersonInvolvementRole_Delegate"])
    TMO_Instance_PersonInvolvementRole_Executor = PermissibleValue(
        text="TMO_Instance_PersonInvolvementRole_Executor",
        title="TMO_Instance_PersonInvolvementRole_Executor",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_PersonInvolvementRole_Executor"])
    TMO_Instance_PersonInvolvementRole_ExternalObserver = PermissibleValue(
        text="TMO_Instance_PersonInvolvementRole_ExternalObserver",
        title="TMO_Instance_PersonInvolvementRole_ExternalObserver",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_PersonInvolvementRole_ExternalObserver"])
    TMO_Instance_PersonInvolvementRole_Initiator = PermissibleValue(
        text="TMO_Instance_PersonInvolvementRole_Initiator",
        title="TMO_Instance_PersonInvolvementRole_Initiator",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_PersonInvolvementRole_Initiator"])
    TMO_Instance_PersonInvolvementRole_InternalObserver = PermissibleValue(
        text="TMO_Instance_PersonInvolvementRole_InternalObserver",
        title="TMO_Instance_PersonInvolvementRole_InternalObserver",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_PersonInvolvementRole_InternalObserver"])
    TMO_Instance_PersonInvolvementRole_Involved = PermissibleValue(
        text="TMO_Instance_PersonInvolvementRole_Involved",
        title="TMO_Instance_PersonInvolvementRole_Involved",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_PersonInvolvementRole_Involved"])
    TMO_Instance_PersonInvolvementRole_Observer = PermissibleValue(
        text="TMO_Instance_PersonInvolvementRole_Observer",
        title="TMO_Instance_PersonInvolvementRole_Observer",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_PersonInvolvementRole_Observer"])
    TMO_Instance_PersonInvolvementRole_Owner = PermissibleValue(
        text="TMO_Instance_PersonInvolvementRole_Owner",
        title="TMO_Instance_PersonInvolvementRole_Owner",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_PersonInvolvementRole_Owner"])
    TMO_Instance_PersonInvolvementRole_Receiver = PermissibleValue(
        text="TMO_Instance_PersonInvolvementRole_Receiver",
        title="TMO_Instance_PersonInvolvementRole_Receiver",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_PersonInvolvementRole_Receiver"])
    TMO_Instance_PersonInvolvementRole_Related = PermissibleValue(
        text="TMO_Instance_PersonInvolvementRole_Related",
        title="TMO_Instance_PersonInvolvementRole_Related",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_PersonInvolvementRole_Related"])
    TMO_Instance_PersonInvolvementRole_Reviewer = PermissibleValue(
        text="TMO_Instance_PersonInvolvementRole_Reviewer",
        title="TMO_Instance_PersonInvolvementRole_Reviewer",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_PersonInvolvementRole_Reviewer"])
    TMO_Instance_PersonInvolvementRole_Suggested = PermissibleValue(
        text="TMO_Instance_PersonInvolvementRole_Suggested",
        title="TMO_Instance_PersonInvolvementRole_Suggested",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_PersonInvolvementRole_Suggested"])

    _defn = EnumDefinition(
        name="PersonInvolvementRoleEnum",
        description="Individuals of the class PersonInvolvementRole.",
    )

    @classmethod
    def _addvals(cls):
        setattr(cls, "TMO_Instance_PersonInvolvementRole_Co-worker",
            PermissibleValue(
                text="TMO_Instance_PersonInvolvementRole_Co-worker",
                title="TMO_Instance_PersonInvolvementRole_Co-worker",
                description="The source gives no description.",
                meaning=TMO["TMO_Instance_PersonInvolvementRole_Co-worker"]))

class PriorityEnum(EnumDefinitionImpl):
    """
    Individuals of the class Priority.
    """
    TMO_Instance_Priority_High = PermissibleValue(
        text="TMO_Instance_Priority_High",
        title="TMO_Instance_Priority_High",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_Priority_High"])
    TMO_Instance_Priority_Low = PermissibleValue(
        text="TMO_Instance_Priority_Low",
        title="TMO_Instance_Priority_Low",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_Priority_Low"])
    TMO_Instance_Priority_Medium = PermissibleValue(
        text="TMO_Instance_Priority_Medium",
        title="TMO_Instance_Priority_Medium",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_Priority_Medium"])

    _defn = EnumDefinition(
        name="PriorityEnum",
        description="Individuals of the class Priority.",
    )

class TaskContainerEnum(EnumDefinitionImpl):
    """
    Individuals of the class TaskContainer.
    """
    TMO_Instance_TaskContainer_activetasks = PermissibleValue(
        text="TMO_Instance_TaskContainer_activetasks",
        title="TMO_Instance_TaskContainer_activetasks",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_TaskContainer_activetasks"])
    TMO_Instance_TaskContainer_archive = PermissibleValue(
        text="TMO_Instance_TaskContainer_archive",
        title="TMO_Instance_TaskContainer_archive",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_TaskContainer_archive"])
    TMO_Instance_TaskContainer_inbox = PermissibleValue(
        text="TMO_Instance_TaskContainer_inbox",
        title="TMO_Instance_TaskContainer_inbox",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_TaskContainer_inbox"])
    TMO_Instance_TaskContainer_outbox = PermissibleValue(
        text="TMO_Instance_TaskContainer_outbox",
        title="TMO_Instance_TaskContainer_outbox",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_TaskContainer_outbox"])
    TMO_Instance_TaskContainer_trashtasks = PermissibleValue(
        text="TMO_Instance_TaskContainer_trashtasks",
        title="TMO_Instance_TaskContainer_trashtasks",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_TaskContainer_trashtasks"])

    _defn = EnumDefinition(
        name="TaskContainerEnum",
        description="Individuals of the class TaskContainer.",
    )

class TaskPrivacyStateEnum(EnumDefinitionImpl):
    """
    Individuals of the class TaskPrivacyState.
    """
    TMO_Instance_TaskPrivacy_Private = PermissibleValue(
        text="TMO_Instance_TaskPrivacy_Private",
        title="TMO_Instance_TaskPrivacy_Private",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_TaskPrivacy_Private"])
    TMO_Instance_TaskPrivacy_Professional = PermissibleValue(
        text="TMO_Instance_TaskPrivacy_Professional",
        title="TMO_Instance_TaskPrivacy_Professional",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_TaskPrivacy_Professional"])

    _defn = EnumDefinition(
        name="TaskPrivacyStateEnum",
        description="Individuals of the class TaskPrivacyState.",
    )

class TaskStateEnum(EnumDefinitionImpl):
    """
    Individuals of the class TaskState.
    """
    TMO_Instance_TaskState_Archived = PermissibleValue(
        text="TMO_Instance_TaskState_Archived",
        title="TMO_Instance_TaskState_Archived",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_TaskState_Archived"])
    TMO_Instance_TaskState_Completed = PermissibleValue(
        text="TMO_Instance_TaskState_Completed",
        title="TMO_Instance_TaskState_Completed",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_TaskState_Completed"])
    TMO_Instance_TaskState_Deleted = PermissibleValue(
        text="TMO_Instance_TaskState_Deleted",
        title="TMO_Instance_TaskState_Deleted",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_TaskState_Deleted"])
    TMO_Instance_TaskState_Finalized = PermissibleValue(
        text="TMO_Instance_TaskState_Finalized",
        title="TMO_Instance_TaskState_Finalized",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_TaskState_Finalized"])
    TMO_Instance_TaskState_New = PermissibleValue(
        text="TMO_Instance_TaskState_New",
        title="TMO_Instance_TaskState_New",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_TaskState_New"])
    TMO_Instance_TaskState_Running = PermissibleValue(
        text="TMO_Instance_TaskState_Running",
        title="TMO_Instance_TaskState_Running",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_TaskState_Running"])
    TMO_Instance_TaskState_Suspended = PermissibleValue(
        text="TMO_Instance_TaskState_Suspended",
        title="TMO_Instance_TaskState_Suspended",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_TaskState_Suspended"])
    TMO_Instance_TaskState_Terminated = PermissibleValue(
        text="TMO_Instance_TaskState_Terminated",
        title="TMO_Instance_TaskState_Terminated",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_TaskState_Terminated"])

    _defn = EnumDefinition(
        name="TaskStateEnum",
        description="Individuals of the class TaskState.",
    )

class TransmissionStateEnum(EnumDefinitionImpl):
    """
    Individuals of the class TransmissionState.
    """
    TMO_Instance_TransmissionState_Accepted_NotTransmitted = PermissibleValue(
        text="TMO_Instance_TransmissionState_Accepted_NotTransmitted",
        title="TMO_Instance_TransmissionState_Accepted_NotTransmitted",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_TransmissionState_Accepted_NotTransmitted"])
    TMO_Instance_TransmissionState_Accepted_Transmitted = PermissibleValue(
        text="TMO_Instance_TransmissionState_Accepted_Transmitted",
        title="TMO_Instance_TransmissionState_Accepted_Transmitted",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_TransmissionState_Accepted_Transmitted"])
    TMO_Instance_TransmissionState_NotTransmitted = PermissibleValue(
        text="TMO_Instance_TransmissionState_NotTransmitted",
        title="TMO_Instance_TransmissionState_NotTransmitted",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_TransmissionState_NotTransmitted"])
    TMO_Instance_TransmissionState_Rejected_NotTransmitted = PermissibleValue(
        text="TMO_Instance_TransmissionState_Rejected_NotTransmitted",
        title="TMO_Instance_TransmissionState_Rejected_NotTransmitted",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_TransmissionState_Rejected_NotTransmitted"])
    TMO_Instance_TransmissionState_Rejected_Transmitted = PermissibleValue(
        text="TMO_Instance_TransmissionState_Rejected_Transmitted",
        title="TMO_Instance_TransmissionState_Rejected_Transmitted",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_TransmissionState_Rejected_Transmitted"])
    TMO_Instance_TransmissionState_Transmitted = PermissibleValue(
        text="TMO_Instance_TransmissionState_Transmitted",
        title="TMO_Instance_TransmissionState_Transmitted",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_TransmissionState_Transmitted"])

    _defn = EnumDefinition(
        name="TransmissionStateEnum",
        description="Individuals of the class TransmissionState.",
    )

class TransmissionTypeEnum(EnumDefinitionImpl):
    """
    Individuals of the class TransmissionType.
    """
    TMO_Instance_TransmissionType_Delegation = PermissibleValue(
        text="TMO_Instance_TransmissionType_Delegation",
        title="TMO_Instance_TransmissionType_Delegation",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_TransmissionType_Delegation"])
    TMO_Instance_TransmissionType_Join = PermissibleValue(
        text="TMO_Instance_TransmissionType_Join",
        title="TMO_Instance_TransmissionType_Join",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_TransmissionType_Join"])
    TMO_Instance_TransmissionType_Transfer = PermissibleValue(
        text="TMO_Instance_TransmissionType_Transfer",
        title="TMO_Instance_TransmissionType_Transfer",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_TransmissionType_Transfer"])

    _defn = EnumDefinition(
        name="TransmissionTypeEnum",
        description="Individuals of the class TransmissionType.",
    )

class UrgencyEnum(EnumDefinitionImpl):
    """
    Individuals of the class Urgency.
    """
    TMO_Instance_Urgency_01 = PermissibleValue(
        text="TMO_Instance_Urgency_01",
        title="TMO_Instance_Urgency_01",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_Urgency_01"])
    TMO_Instance_Urgency_02 = PermissibleValue(
        text="TMO_Instance_Urgency_02",
        title="TMO_Instance_Urgency_02",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_Urgency_02"])
    TMO_Instance_Urgency_03 = PermissibleValue(
        text="TMO_Instance_Urgency_03",
        title="TMO_Instance_Urgency_03",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_Urgency_03"])
    TMO_Instance_Urgency_04 = PermissibleValue(
        text="TMO_Instance_Urgency_04",
        title="TMO_Instance_Urgency_04",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_Urgency_04"])
    TMO_Instance_Urgency_05 = PermissibleValue(
        text="TMO_Instance_Urgency_05",
        title="TMO_Instance_Urgency_05",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_Urgency_05"])
    TMO_Instance_Urgency_06 = PermissibleValue(
        text="TMO_Instance_Urgency_06",
        title="TMO_Instance_Urgency_06",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_Urgency_06"])
    TMO_Instance_Urgency_07 = PermissibleValue(
        text="TMO_Instance_Urgency_07",
        title="TMO_Instance_Urgency_07",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_Urgency_07"])
    TMO_Instance_Urgency_08 = PermissibleValue(
        text="TMO_Instance_Urgency_08",
        title="TMO_Instance_Urgency_08",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_Urgency_08"])
    TMO_Instance_Urgency_09 = PermissibleValue(
        text="TMO_Instance_Urgency_09",
        title="TMO_Instance_Urgency_09",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_Urgency_09"])
    TMO_Instance_Urgency_10 = PermissibleValue(
        text="TMO_Instance_Urgency_10",
        title="TMO_Instance_Urgency_10",
        description="The source gives no description.",
        meaning=TMO["TMO_Instance_Urgency_10"])

    _defn = EnumDefinition(
        name="UrgencyEnum",
        description="Individuals of the class Urgency.",
    )

# Slots
class slots:
    pass

slots.abilityCarrier = Slot(uri=TMO.abilityCarrier, name="abilityCarrier", curie=TMO.curie('abilityCarrier'),
                   model_uri=TMO.abilityCarrier, domain=AbilityCarrierInvolvement, range=Union[str, AbilityCarrierId])

slots.abilityCarrierInvolvement = Slot(uri=TMO.abilityCarrierInvolvement, name="abilityCarrierInvolvement", curie=TMO.curie('abilityCarrierInvolvement'),
                   model_uri=TMO.abilityCarrierInvolvement, domain=Task, range=Optional[Union[Union[str, AbilityCarrierInvolvementId], list[Union[str, AbilityCarrierInvolvementId]]]])

slots.abilityCarrierRole = Slot(uri=TMO.abilityCarrierRole, name="abilityCarrierRole", curie=TMO.curie('abilityCarrierRole'),
                   model_uri=TMO.abilityCarrierRole, domain=AbilityCarrierInvolvement, range=Union[str, AbilityCarrierRoleId])

slots.abilityCarrierTask = Slot(uri=TMO.abilityCarrierTask, name="abilityCarrierTask", curie=TMO.curie('abilityCarrierTask'),
                   model_uri=TMO.abilityCarrierTask, domain=AbilityCarrierInvolvement, range=Optional[Union[str, TaskId]])

slots.actualCompletion = Slot(uri=TMO.actualCompletion, name="actualCompletion", curie=TMO.curie('actualCompletion'),
                   model_uri=TMO.actualCompletion, domain=Task, range=Optional[str])

slots.actualEndTime = Slot(uri=TMO.actualEndTime, name="actualEndTime", curie=TMO.curie('actualEndTime'),
                   model_uri=TMO.actualEndTime, domain=Task, range=Optional[Union[str, XSDDateTime]])

slots.actualStartTime = Slot(uri=TMO.actualStartTime, name="actualStartTime", curie=TMO.curie('actualStartTime'),
                   model_uri=TMO.actualStartTime, domain=Task, range=Optional[Union[str, XSDDateTime]])

slots.actualTime = Slot(uri=TMO.actualTime, name="actualTime", curie=TMO.curie('actualTime'),
                   model_uri=TMO.actualTime, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.attachment = Slot(uri=TMO.attachment, name="attachment", curie=TMO.curie('attachment'),
                   model_uri=TMO.attachment, domain=Task, range=Optional[Union[Union[str, AttachmentId], list[Union[str, AttachmentId]]]])

slots.attachmentReference = Slot(uri=TMO.attachmentReference, name="attachmentReference", curie=TMO.curie('attachmentReference'),
                   model_uri=TMO.attachmentReference, domain=Attachment, range=Union[str, ResourceId])

slots.attachmentRole = Slot(uri=TMO.attachmentRole, name="attachmentRole", curie=TMO.curie('attachmentRole'),
                   model_uri=TMO.attachmentRole, domain=Attachment, range=Optional[Union[str, AttachmentRoleId]])

slots.attachmentTask = Slot(uri=TMO.attachmentTask, name="attachmentTask", curie=TMO.curie('attachmentTask'),
                   model_uri=TMO.attachmentTask, domain=Attachment, range=Optional[Union[str, TaskId]])

slots.containsTask = Slot(uri=TMO.containsTask, name="containsTask", curie=TMO.curie('containsTask'),
                   model_uri=TMO.containsTask, domain=TaskContainer, range=Optional[Union[Union[str, TaskId], list[Union[str, TaskId]]]])

slots.contextTask = Slot(uri=TMO.contextTask, name="contextTask", curie=TMO.curie('contextTask'),
                   model_uri=TMO.contextTask, domain=Resource, range=Optional[Union[str, TaskId]])

slots.contextThread = Slot(uri=TMO.contextThread, name="contextThread", curie=TMO.curie('contextThread'),
                   model_uri=TMO.contextThread, domain=Task, range=Optional[Union[str, ResourceId]])

slots.createdBy = Slot(uri=TMO.createdBy, name="createdBy", curie=TMO.curie('createdBy'),
                   model_uri=TMO.createdBy, domain=Attachment, range=Optional[Union[str, ResourceId]])

slots.dateTime = Slot(uri=TMO.dateTime, name="dateTime", curie=TMO.curie('dateTime'),
                   model_uri=TMO.dateTime, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.delegability = Slot(uri=TMO.delegability, name="delegability", curie=TMO.curie('delegability'),
                   model_uri=TMO.delegability, domain=Task, range=Optional[Union[str, DelegabilityId]])

slots.dependency = Slot(uri=TMO.dependency, name="dependency", curie=TMO.curie('dependency'),
                   model_uri=TMO.dependency, domain=Task, range=Optional[Union[Union[str, TaskDependencyId], list[Union[str, TaskDependencyId]]]])

slots.dependencyDescription = Slot(uri=TMO.dependencyDescription, name="dependencyDescription", curie=TMO.curie('dependencyDescription'),
                   model_uri=TMO.dependencyDescription, domain=TaskDependency, range=Optional[Union[str, ResourceId]])

slots.dependencyMemberA = Slot(uri=TMO.dependencyMemberA, name="dependencyMemberA", curie=TMO.curie('dependencyMemberA'),
                   model_uri=TMO.dependencyMemberA, domain=TaskDependency, range=Union[str, TaskId])

slots.dependencyMemberB = Slot(uri=TMO.dependencyMemberB, name="dependencyMemberB", curie=TMO.curie('dependencyMemberB'),
                   model_uri=TMO.dependencyMemberB, domain=TaskDependency, range=Union[str, TaskId])

slots.dependencyOrderNumber = Slot(uri=TMO.dependencyOrderNumber, name="dependencyOrderNumber", curie=TMO.curie('dependencyOrderNumber'),
                   model_uri=TMO.dependencyOrderNumber, domain=TaskDependency, range=int)

slots.dependencyType = Slot(uri=TMO.dependencyType, name="dependencyType", curie=TMO.curie('dependencyType'),
                   model_uri=TMO.dependencyType, domain=None, range=Union[str, ResourceId])

slots.dueDate = Slot(uri=TMO.dueDate, name="dueDate", curie=TMO.curie('dueDate'),
                   model_uri=TMO.dueDate, domain=Task, range=Optional[Union[str, XSDDateTime]])

slots.endTime = Slot(uri=TMO.endTime, name="endTime", curie=TMO.curie('endTime'),
                   model_uri=TMO.endTime, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.importance = Slot(uri=TMO.importance, name="importance", curie=TMO.curie('importance'),
                   model_uri=TMO.importance, domain=Task, range=Optional[Union[str, ImportanceId]])

slots.indexPosition = Slot(uri=TMO.indexPosition, name="indexPosition", curie=TMO.curie('indexPosition'),
                   model_uri=TMO.indexPosition, domain=Task, range=Optional[str])

slots.involvedPerson = Slot(uri=TMO.involvedPerson, name="involvedPerson", curie=TMO.curie('involvedPerson'),
                   model_uri=TMO.involvedPerson, domain=PersonInvolvement, range=Union[str, ResourceId])

slots.involvedPersonRole = Slot(uri=TMO.involvedPersonRole, name="involvedPersonRole", curie=TMO.curie('involvedPersonRole'),
                   model_uri=TMO.involvedPersonRole, domain=PersonInvolvement, range=Union[str, PersonInvolvementRoleId])

slots.involvedPersonTask = Slot(uri=TMO.involvedPersonTask, name="involvedPersonTask", curie=TMO.curie('involvedPersonTask'),
                   model_uri=TMO.involvedPersonTask, domain=PersonInvolvement, range=Optional[Union[str, TaskId]])

slots.involvedPersons = Slot(uri=TMO.involvedPersons, name="involvedPersons", curie=TMO.curie('involvedPersons'),
                   model_uri=TMO.involvedPersons, domain=Task, range=Optional[Union[Union[str, PersonInvolvementId], list[Union[str, PersonInvolvementId]]]])

slots.lastReviewDate = Slot(uri=TMO.lastReviewDate, name="lastReviewDate", curie=TMO.curie('lastReviewDate'),
                   model_uri=TMO.lastReviewDate, domain=Task, range=Optional[Union[str, XSDDateTime]])

slots.logEntry = Slot(uri=TMO.logEntry, name="logEntry", curie=TMO.curie('logEntry'),
                   model_uri=TMO.logEntry, domain=Task, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.nextReviewIntervall = Slot(uri=TMO.nextReviewIntervall, name="nextReviewIntervall", curie=TMO.curie('nextReviewIntervall'),
                   model_uri=TMO.nextReviewIntervall, domain=Task, range=Optional[int])

slots.priority = Slot(uri=TMO.priority, name="priority", curie=TMO.curie('priority'),
                   model_uri=TMO.priority, domain=Task, range=Optional[Union[str, PriorityId]])

slots.progress = Slot(uri=TMO.progress, name="progress", curie=TMO.curie('progress'),
                   model_uri=TMO.progress, domain=None, range=Optional[str])

slots.receiveDateTime = Slot(uri=TMO.receiveDateTime, name="receiveDateTime", curie=TMO.curie('receiveDateTime'),
                   model_uri=TMO.receiveDateTime, domain=TaskTransmission, range=Optional[Union[str, XSDDateTime]])

slots.sendDateTime = Slot(uri=TMO.sendDateTime, name="sendDateTime", curie=TMO.curie('sendDateTime'),
                   model_uri=TMO.sendDateTime, domain=TaskTransmission, range=Optional[Union[str, XSDDateTime]])

slots.startTime = Slot(uri=TMO.startTime, name="startTime", curie=TMO.curie('startTime'),
                   model_uri=TMO.startTime, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.stateTypeRole = Slot(uri=TMO.stateTypeRole, name="stateTypeRole", curie=TMO.curie('stateTypeRole'),
                   model_uri=TMO.stateTypeRole, domain=None, range=Optional[Union[str, ResourceId]])

slots.subTask = Slot(uri=TMO.subTask, name="subTask", curie=TMO.curie('subTask'),
                   model_uri=TMO.subTask, domain=Task, range=Optional[Union[Union[str, TaskId], list[Union[str, TaskId]]]])

slots.subTaskOrdering = Slot(uri=TMO.subTaskOrdering, name="subTaskOrdering", curie=TMO.curie('subTaskOrdering'),
                   model_uri=TMO.subTaskOrdering, domain=Task, range=Optional[Union[str, ResourceId]])

slots.superTask = Slot(uri=TMO.superTask, name="superTask", curie=TMO.curie('superTask'),
                   model_uri=TMO.superTask, domain=Task, range=Optional[Union[str, TaskId]])

slots.targetCompletion = Slot(uri=TMO.targetCompletion, name="targetCompletion", curie=TMO.curie('targetCompletion'),
                   model_uri=TMO.targetCompletion, domain=Task, range=Optional[str])

slots.targetEndTime = Slot(uri=TMO.targetEndTime, name="targetEndTime", curie=TMO.curie('targetEndTime'),
                   model_uri=TMO.targetEndTime, domain=Task, range=Optional[Union[str, XSDDateTime]])

slots.targetStartTime = Slot(uri=TMO.targetStartTime, name="targetStartTime", curie=TMO.curie('targetStartTime'),
                   model_uri=TMO.targetStartTime, domain=Task, range=Optional[Union[str, XSDDateTime]])

slots.targetTime = Slot(uri=TMO.targetTime, name="targetTime", curie=TMO.curie('targetTime'),
                   model_uri=TMO.targetTime, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.taskDescription = Slot(uri=TMO.taskDescription, name="taskDescription", curie=TMO.curie('taskDescription'),
                   model_uri=TMO.taskDescription, domain=Task, range=Optional[Union[str, ResourceId]])

slots.taskGoal = Slot(uri=TMO.taskGoal, name="taskGoal", curie=TMO.curie('taskGoal'),
                   model_uri=TMO.taskGoal, domain=Task, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.taskId = Slot(uri=TMO.taskId, name="taskId", curie=TMO.curie('taskId'),
                   model_uri=TMO.taskId, domain=Task, range=str)

slots.taskName = Slot(uri=TMO.taskName, name="taskName", curie=TMO.curie('taskName'),
                   model_uri=TMO.taskName, domain=Task, range=Optional[str])

slots.taskPrivacyState = Slot(uri=TMO.taskPrivacyState, name="taskPrivacyState", curie=TMO.curie('taskPrivacyState'),
                   model_uri=TMO.taskPrivacyState, domain=Task, range=Optional[Union[str, TaskPrivacyStateId]])

slots.taskReference = Slot(uri=TMO.taskReference, name="taskReference", curie=TMO.curie('taskReference'),
                   model_uri=TMO.taskReference, domain=Task, range=Optional[Union[str, TaskId]])

slots.taskSource = Slot(uri=TMO.taskSource, name="taskSource", curie=TMO.curie('taskSource'),
                   model_uri=TMO.taskSource, domain=Task, range=Optional[Union[str, ResourceId]])

slots.taskState = Slot(uri=TMO.taskState, name="taskState", curie=TMO.curie('taskState'),
                   model_uri=TMO.taskState, domain=Task, range=Union[str, TaskStateId])

slots.taskStateChangesFrom = Slot(uri=TMO.taskStateChangesFrom, name="taskStateChangesFrom", curie=TMO.curie('taskStateChangesFrom'),
                   model_uri=TMO.taskStateChangesFrom, domain=TaskState, range=Optional[Union[str, TaskStateId]])

slots.taskStateChangesTo = Slot(uri=TMO.taskStateChangesTo, name="taskStateChangesTo", curie=TMO.curie('taskStateChangesTo'),
                   model_uri=TMO.taskStateChangesTo, domain=TaskState, range=Optional[Union[str, TaskStateId]])

slots.taskTransmission = Slot(uri=TMO.taskTransmission, name="taskTransmission", curie=TMO.curie('taskTransmission'),
                   model_uri=TMO.taskTransmission, domain=Task, range=Optional[Union[Union[str, TaskTransmissionId], list[Union[str, TaskTransmissionId]]]])

slots.timemanagement = Slot(uri=TMO.timemanagement, name="timemanagement", curie=TMO.curie('timemanagement'),
                   model_uri=TMO.timemanagement, domain=None, range=Optional[str])

slots.transmissionFrom = Slot(uri=TMO.transmissionFrom, name="transmissionFrom", curie=TMO.curie('transmissionFrom'),
                   model_uri=TMO.transmissionFrom, domain=TaskTransmission, range=Union[str, ResourceId])

slots.transmissionState = Slot(uri=TMO.transmissionState, name="transmissionState", curie=TMO.curie('transmissionState'),
                   model_uri=TMO.transmissionState, domain=TaskTransmission, range=Union[str, TransmissionStateId])

slots.transmissionStateChangesFrom = Slot(uri=TMO.transmissionStateChangesFrom, name="transmissionStateChangesFrom", curie=TMO.curie('transmissionStateChangesFrom'),
                   model_uri=TMO.transmissionStateChangesFrom, domain=TransmissionState, range=Optional[Union[str, TransmissionStateId]])

slots.transmissionStateChangesTo = Slot(uri=TMO.transmissionStateChangesTo, name="transmissionStateChangesTo", curie=TMO.curie('transmissionStateChangesTo'),
                   model_uri=TMO.transmissionStateChangesTo, domain=TransmissionState, range=Optional[Union[str, TransmissionStateId]])

slots.transmissionTask = Slot(uri=TMO.transmissionTask, name="transmissionTask", curie=TMO.curie('transmissionTask'),
                   model_uri=TMO.transmissionTask, domain=TaskTransmission, range=Union[str, TaskId])

slots.transmissionTo = Slot(uri=TMO.transmissionTo, name="transmissionTo", curie=TMO.curie('transmissionTo'),
                   model_uri=TMO.transmissionTo, domain=TaskTransmission, range=Union[str, ResourceId])

slots.transmissionType = Slot(uri=TMO.transmissionType, name="transmissionType", curie=TMO.curie('transmissionType'),
                   model_uri=TMO.transmissionType, domain=TaskTransmission, range=Union[str, TransmissionTypeId])

slots.urgency = Slot(uri=TMO.urgency, name="urgency", curie=TMO.curie('urgency'),
                   model_uri=TMO.urgency, domain=Task, range=Optional[Union[str, UrgencyId]])

slots.id = Slot(uri=BASE.id, name="id", curie=BASE.curie('id'),
                   model_uri=TMO.id, domain=None, range=URIRef)

