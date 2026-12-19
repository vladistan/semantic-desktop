# Copyright 2007, NEPOMUK Consortium
# Copyright 2007-2009, DFKI
# Copyright 2009-2010, Evgeny Egorochkin <phreedom.stdin@gmail.com>
# Copyright 2009, Leo Sauermann <leo.sauermann@dfki.de>
# Copyright 2009-2012, Sebastian Trueg <trueg@kde.org>
# Copyright 2010, Andrew Lake <jamboarder@yahoo.com>
# Licence: https://semanticdesktop.link/licence/

# id: https://w3id.org/semanticdesktop/nrl
# description: The NRL vocabulary, adapted from its upstream source.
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

from linkml_runtime.linkml_model.types import Boolean, String, Uriorcurie
from linkml_runtime.utils.metamodelcore import Bool, URIorCURIE

metamodel_version = "1.12.0"
version = "0.2.1"

# Namespaces
BASE = CurieNamespace('base', 'https://w3id.org/semanticdesktop/base#')
LEGACY_NRL = CurieNamespace('legacy_nrl', 'http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
NRL = CurieNamespace('nrl', 'https://w3id.org/semanticdesktop/nrl#')
RDFS = CurieNamespace('rdfs', 'http://www.w3.org/2000/01/rdf-schema#')
XSD = CurieNamespace('xsd', 'http://www.w3.org/2001/XMLSchema#')
DEFAULT_ = NRL


# Types
class XsdDuration(String):
    """ A length of time in the XML Schema duration form. """
    type_class_uri = XSD["duration"]
    type_class_curie = "xsd:duration"
    type_name = "xsdDuration"
    type_model_uri = NRL.XsdDuration


# Class references
class ResourceId(URIorCURIE):
    pass


class AsymmetricPropertyId(ResourceId):
    pass


class DefiningPropertyId(ResourceId):
    pass


class FunctionalPropertyId(ResourceId):
    pass


class GraphId(ResourceId):
    pass


class DataId(GraphId):
    pass


class ConfigurationId(DataId):
    pass


class DocumentGraphId(GraphId):
    pass


class GraphMetadataId(DataId):
    pass


class GraphViewId(GraphId):
    pass


class InstanceBaseId(DataId):
    pass


class DiscardableInstanceBaseId(InstanceBaseId):
    pass


class InverseFunctionalPropertyId(ResourceId):
    pass


class KnowledgeBaseId(InstanceBaseId):
    pass


class NonDefiningPropertyId(ResourceId):
    pass


class ReflexivePropertyId(ResourceId):
    pass


class SchemaId(DataId):
    pass


class OntologyId(SchemaId):
    pass


class SemanticsId(ResourceId):
    pass


class SymmetricPropertyId(ResourceId):
    pass


class TransitivePropertyId(ResourceId):
    pass


class ViewSpecificationId(ResourceId):
    pass


class ExternalViewSpecificationId(ViewSpecificationId):
    pass


class RuleViewSpecificationId(ViewSpecificationId):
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
    class_model_uri: ClassVar[URIRef] = NRL.Resource

    id: Union[str, ResourceId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ResourceId):
            self.id = ResourceId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AsymmetricProperty(Resource):
    """
    A marker class to identify asymmetric properties. It names an RDF property characteristic and does not constrain
    slots in this model.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NRL["AsymmetricProperty"]
    class_class_curie: ClassVar[str] = "nrl:AsymmetricProperty"
    class_name: ClassVar[str] = "AsymmetricProperty"
    class_model_uri: ClassVar[URIRef] = NRL.AsymmetricProperty

    id: Union[str, AsymmetricPropertyId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, AsymmetricPropertyId):
            self.id = AsymmetricPropertyId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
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
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NRL["DefiningProperty"]
    class_class_curie: ClassVar[str] = "nrl:DefiningProperty"
    class_name: ClassVar[str] = "DefiningProperty"
    class_model_uri: ClassVar[URIRef] = NRL.DefiningProperty

    id: Union[str, DefiningPropertyId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DefiningPropertyId):
            self.id = DefiningPropertyId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class FunctionalProperty(Resource):
    """
    A marker class to identify functional properties. It names an RDF property characteristic and does not constrain
    slots in this model.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NRL["FunctionalProperty"]
    class_class_curie: ClassVar[str] = "nrl:FunctionalProperty"
    class_name: ClassVar[str] = "FunctionalProperty"
    class_model_uri: ClassVar[URIRef] = NRL.FunctionalProperty

    id: Union[str, FunctionalPropertyId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, FunctionalPropertyId):
            self.id = FunctionalPropertyId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Graph(Resource):
    """
    Represents a named graph
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NRL["Graph"]
    class_class_curie: ClassVar[str] = "nrl:Graph"
    class_name: ClassVar[str] = "Graph"
    class_model_uri: ClassVar[URIRef] = NRL.Graph

    id: Union[str, GraphId] = None
    equivalentGraph: Optional[Union[Union[str, GraphId], list[Union[str, GraphId]]]] = empty_list()
    subGraphOf: Optional[Union[Union[str, GraphId], list[Union[str, GraphId]]]] = empty_list()
    superGraphOf: Optional[Union[Union[str, GraphId], list[Union[str, GraphId]]]] = empty_list()
    updatable: Optional[Union[bool, Bool]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, GraphId):
            self.id = GraphId(self.id)

        if not isinstance(self.equivalentGraph, list):
            self.equivalentGraph = [self.equivalentGraph] if self.equivalentGraph is not None else []
        self.equivalentGraph = [v if isinstance(v, GraphId) else GraphId(v) for v in self.equivalentGraph]

        if not isinstance(self.subGraphOf, list):
            self.subGraphOf = [self.subGraphOf] if self.subGraphOf is not None else []
        self.subGraphOf = [v if isinstance(v, GraphId) else GraphId(v) for v in self.subGraphOf]

        if not isinstance(self.superGraphOf, list):
            self.superGraphOf = [self.superGraphOf] if self.superGraphOf is not None else []
        self.superGraphOf = [v if isinstance(v, GraphId) else GraphId(v) for v in self.superGraphOf]

        if self.updatable is not None and not isinstance(self.updatable, Bool):
            self.updatable = Bool(self.updatable)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Data(Graph):
    """
    An abstract class representing all named graph roles
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NRL["Data"]
    class_class_curie: ClassVar[str] = "nrl:Data"
    class_name: ClassVar[str] = "Data"
    class_model_uri: ClassVar[URIRef] = NRL.Data

    id: Union[str, DataId] = None
    hasSemantics: Optional[Union[Union[str, SemanticsId], list[Union[str, SemanticsId]]]] = empty_list()
    imports: Optional[Union[Union[str, DataId], list[Union[str, DataId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DataId):
            self.id = DataId(self.id)

        if not isinstance(self.hasSemantics, list):
            self.hasSemantics = [self.hasSemantics] if self.hasSemantics is not None else []
        self.hasSemantics = [v if isinstance(v, SemanticsId) else SemanticsId(v) for v in self.hasSemantics]

        if not isinstance(self.imports, list):
            self.imports = [self.imports] if self.imports is not None else []
        self.imports = [v if isinstance(v, DataId) else DataId(v) for v in self.imports]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Configuration(Data):
    """
    Represents a named graph containing configuration data
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NRL["Configuration"]
    class_class_curie: ClassVar[str] = "nrl:Configuration"
    class_name: ClassVar[str] = "Configuration"
    class_model_uri: ClassVar[URIRef] = NRL.Configuration

    id: Union[str, ConfigurationId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ConfigurationId):
            self.id = ConfigurationId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DocumentGraph(Graph):
    """
    A marker class to identify named graphs that exist within a physical document
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NRL["DocumentGraph"]
    class_class_curie: ClassVar[str] = "nrl:DocumentGraph"
    class_name: ClassVar[str] = "DocumentGraph"
    class_model_uri: ClassVar[URIRef] = NRL.DocumentGraph

    id: Union[str, DocumentGraphId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DocumentGraphId):
            self.id = DocumentGraphId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class GraphMetadata(Data):
    """
    Represents a special named graph that contains metadata for another graph
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NRL["GraphMetadata"]
    class_class_curie: ClassVar[str] = "nrl:GraphMetadata"
    class_name: ClassVar[str] = "GraphMetadata"
    class_model_uri: ClassVar[URIRef] = NRL.GraphMetadata

    id: Union[str, GraphMetadataId] = None
    graphMetadataFor: Union[Union[str, GraphId], list[Union[str, GraphId]]] = None
    coreGraphMetadataFor: Optional[Union[Union[str, GraphId], list[Union[str, GraphId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, GraphMetadataId):
            self.id = GraphMetadataId(self.id)

        if self._is_empty(self.graphMetadataFor):
            self.MissingRequiredField("graphMetadataFor")
        if not isinstance(self.graphMetadataFor, list):
            self.graphMetadataFor = [self.graphMetadataFor] if self.graphMetadataFor is not None else []
        self.graphMetadataFor = [v if isinstance(v, GraphId) else GraphId(v) for v in self.graphMetadataFor]

        if not isinstance(self.coreGraphMetadataFor, list):
            self.coreGraphMetadataFor = [self.coreGraphMetadataFor] if self.coreGraphMetadataFor is not None else []
        self.coreGraphMetadataFor = [v if isinstance(v, GraphId) else GraphId(v) for v in self.coreGraphMetadataFor]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class GraphView(Graph):
    """
    Identifies a graph which is itself a view of another named graph
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NRL["GraphView"]
    class_class_curie: ClassVar[str] = "nrl:GraphView"
    class_name: ClassVar[str] = "GraphView"
    class_model_uri: ClassVar[URIRef] = NRL.GraphView

    id: Union[str, GraphViewId] = None
    hasSpecification: Optional[Union[Union[str, ViewSpecificationId], list[Union[str, ViewSpecificationId]]]] = empty_list()
    viewOn: Optional[Union[Union[str, GraphId], list[Union[str, GraphId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, GraphViewId):
            self.id = GraphViewId(self.id)

        if not isinstance(self.hasSpecification, list):
            self.hasSpecification = [self.hasSpecification] if self.hasSpecification is not None else []
        self.hasSpecification = [v if isinstance(v, ViewSpecificationId) else ViewSpecificationId(v) for v in self.hasSpecification]

        if not isinstance(self.viewOn, list):
            self.viewOn = [self.viewOn] if self.viewOn is not None else []
        self.viewOn = [v if isinstance(v, GraphId) else GraphId(v) for v in self.viewOn]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class InstanceBase(Data):
    """
    Represents a named graph containing instance data
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NRL["InstanceBase"]
    class_class_curie: ClassVar[str] = "nrl:InstanceBase"
    class_name: ClassVar[str] = "InstanceBase"
    class_model_uri: ClassVar[URIRef] = NRL.InstanceBase

    id: Union[str, InstanceBaseId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, InstanceBaseId):
            self.id = InstanceBaseId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DiscardableInstanceBase(InstanceBase):
    """
    A named graph containing instance data that can be recreated by analyzing the original resources. Intended to be
    used by metadata extractors.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NRL["DiscardableInstanceBase"]
    class_class_curie: ClassVar[str] = "nrl:DiscardableInstanceBase"
    class_name: ClassVar[str] = "DiscardableInstanceBase"
    class_model_uri: ClassVar[URIRef] = NRL.DiscardableInstanceBase

    id: Union[str, DiscardableInstanceBaseId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DiscardableInstanceBaseId):
            self.id = DiscardableInstanceBaseId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class InverseFunctionalProperty(Resource):
    """
    A marker class to identify inverse functional properties. It names an RDF property characteristic and does not
    constrain slots in this model.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NRL["InverseFunctionalProperty"]
    class_class_curie: ClassVar[str] = "nrl:InverseFunctionalProperty"
    class_name: ClassVar[str] = "InverseFunctionalProperty"
    class_model_uri: ClassVar[URIRef] = NRL.InverseFunctionalProperty

    id: Union[str, InverseFunctionalPropertyId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, InverseFunctionalPropertyId):
            self.id = InverseFunctionalPropertyId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class KnowledgeBase(InstanceBase):
    """
    Represents a named graph containing both schematic and instance data
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NRL["KnowledgeBase"]
    class_class_curie: ClassVar[str] = "nrl:KnowledgeBase"
    class_name: ClassVar[str] = "KnowledgeBase"
    class_model_uri: ClassVar[URIRef] = NRL.KnowledgeBase

    id: Union[str, KnowledgeBaseId] = None
    equivalentGraph: Optional[Union[Union[str, GraphId], list[Union[str, GraphId]]]] = empty_list()
    subGraphOf: Optional[Union[Union[str, GraphId], list[Union[str, GraphId]]]] = empty_list()
    superGraphOf: Optional[Union[Union[str, GraphId], list[Union[str, GraphId]]]] = empty_list()
    updatable: Optional[Union[bool, Bool]] = None
    hasSemantics: Optional[Union[Union[str, SemanticsId], list[Union[str, SemanticsId]]]] = empty_list()
    imports: Optional[Union[Union[str, DataId], list[Union[str, DataId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, KnowledgeBaseId):
            self.id = KnowledgeBaseId(self.id)

        if not isinstance(self.equivalentGraph, list):
            self.equivalentGraph = [self.equivalentGraph] if self.equivalentGraph is not None else []
        self.equivalentGraph = [v if isinstance(v, GraphId) else GraphId(v) for v in self.equivalentGraph]

        if not isinstance(self.subGraphOf, list):
            self.subGraphOf = [self.subGraphOf] if self.subGraphOf is not None else []
        self.subGraphOf = [v if isinstance(v, GraphId) else GraphId(v) for v in self.subGraphOf]

        if not isinstance(self.superGraphOf, list):
            self.superGraphOf = [self.superGraphOf] if self.superGraphOf is not None else []
        self.superGraphOf = [v if isinstance(v, GraphId) else GraphId(v) for v in self.superGraphOf]

        if self.updatable is not None and not isinstance(self.updatable, Bool):
            self.updatable = Bool(self.updatable)

        if not isinstance(self.hasSemantics, list):
            self.hasSemantics = [self.hasSemantics] if self.hasSemantics is not None else []
        self.hasSemantics = [v if isinstance(v, SemanticsId) else SemanticsId(v) for v in self.hasSemantics]

        if not isinstance(self.imports, list):
            self.imports = [self.imports] if self.imports is not None else []
        self.imports = [v if isinstance(v, DataId) else DataId(v) for v in self.imports]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class NonDefiningProperty(Resource):
    """
    A non-defining property's value is not part of what defines a resource, it rather
    is part of the resource's state or expresses an opinion about the resource. Whenever
    comparing resources or sharing them the value of this property should not be taken into
    account. By default all properties with a resource range are to be treated as
    non-defining properties unless they are marked as nrl:DefiningProperty.

    It names an RDF property characteristic and does not constrain slots in this model.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NRL["NonDefiningProperty"]
    class_class_curie: ClassVar[str] = "nrl:NonDefiningProperty"
    class_name: ClassVar[str] = "NonDefiningProperty"
    class_model_uri: ClassVar[URIRef] = NRL.NonDefiningProperty

    id: Union[str, NonDefiningPropertyId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, NonDefiningPropertyId):
            self.id = NonDefiningPropertyId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ReflexiveProperty(Resource):
    """
    A marker class to identify reflexive properties. It names an RDF property characteristic and does not constrain
    slots in this model.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NRL["ReflexiveProperty"]
    class_class_curie: ClassVar[str] = "nrl:ReflexiveProperty"
    class_name: ClassVar[str] = "ReflexiveProperty"
    class_model_uri: ClassVar[URIRef] = NRL.ReflexiveProperty

    id: Union[str, ReflexivePropertyId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ReflexivePropertyId):
            self.id = ReflexivePropertyId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Schema(Data):
    """
    Represents a named graph containing schematic data
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NRL["Schema"]
    class_class_curie: ClassVar[str] = "nrl:Schema"
    class_name: ClassVar[str] = "Schema"
    class_model_uri: ClassVar[URIRef] = NRL.Schema

    id: Union[str, SchemaId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SchemaId):
            self.id = SchemaId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Ontology(Schema):
    """
    Represents a named graph having the role of an Ontology
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NRL["Ontology"]
    class_class_curie: ClassVar[str] = "nrl:Ontology"
    class_name: ClassVar[str] = "Ontology"
    class_model_uri: ClassVar[URIRef] = NRL.Ontology

    id: Union[str, OntologyId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, OntologyId):
            self.id = OntologyId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Semantics(Resource):
    """
    Represents some declarative semantics
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NRL["Semantics"]
    class_class_curie: ClassVar[str] = "nrl:Semantics"
    class_name: ClassVar[str] = "Semantics"
    class_model_uri: ClassVar[URIRef] = NRL.Semantics

    id: Union[str, SemanticsId] = None
    semanticsDefinedBy: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SemanticsId):
            self.id = SemanticsId(self.id)

        if not isinstance(self.semanticsDefinedBy, list):
            self.semanticsDefinedBy = [self.semanticsDefinedBy] if self.semanticsDefinedBy is not None else []
        self.semanticsDefinedBy = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.semanticsDefinedBy]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SymmetricProperty(Resource):
    """
    A marker class to identify symmetric properties. It names an RDF property characteristic and does not constrain
    slots in this model.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NRL["SymmetricProperty"]
    class_class_curie: ClassVar[str] = "nrl:SymmetricProperty"
    class_name: ClassVar[str] = "SymmetricProperty"
    class_model_uri: ClassVar[URIRef] = NRL.SymmetricProperty

    id: Union[str, SymmetricPropertyId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SymmetricPropertyId):
            self.id = SymmetricPropertyId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TransitiveProperty(Resource):
    """
    A marker class to identify transitive properties. It names an RDF property characteristic and does not constrain
    slots in this model.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NRL["TransitiveProperty"]
    class_class_curie: ClassVar[str] = "nrl:TransitiveProperty"
    class_name: ClassVar[str] = "TransitiveProperty"
    class_model_uri: ClassVar[URIRef] = NRL.TransitiveProperty

    id: Union[str, TransitivePropertyId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TransitivePropertyId):
            self.id = TransitivePropertyId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ViewSpecification(Resource):
    """
    Represents a specification of the means to achieve a transformation of an input graph into the required graph view
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NRL["ViewSpecification"]
    class_class_curie: ClassVar[str] = "nrl:ViewSpecification"
    class_name: ClassVar[str] = "ViewSpecification"
    class_model_uri: ClassVar[URIRef] = NRL.ViewSpecification

    id: Union[str, ViewSpecificationId] = None
    realizes: Optional[Union[Union[str, SemanticsId], list[Union[str, SemanticsId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ViewSpecificationId):
            self.id = ViewSpecificationId(self.id)

        if not isinstance(self.realizes, list):
            self.realizes = [self.realizes] if self.realizes is not None else []
        self.realizes = [v if isinstance(v, SemanticsId) else SemanticsId(v) for v in self.realizes]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ExternalViewSpecification(ViewSpecification):
    """
    Represents an external view specification, this usually being a program which automatically generates the required
    view for an input graph
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NRL["ExternalViewSpecification"]
    class_class_curie: ClassVar[str] = "nrl:ExternalViewSpecification"
    class_name: ClassVar[str] = "ExternalViewSpecification"
    class_model_uri: ClassVar[URIRef] = NRL.ExternalViewSpecification

    id: Union[str, ExternalViewSpecificationId] = None
    externalRealizer: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ExternalViewSpecificationId):
            self.id = ExternalViewSpecificationId(self.id)

        if not isinstance(self.externalRealizer, list):
            self.externalRealizer = [self.externalRealizer] if self.externalRealizer is not None else []
        self.externalRealizer = [v if isinstance(v, str) else str(v) for v in self.externalRealizer]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class RuleViewSpecification(ViewSpecification):
    """
    Represents a view specification that is composed of a set of rules which generate the required view from the input
    graph upon firing
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NRL["RuleViewSpecification"]
    class_class_curie: ClassVar[str] = "nrl:RuleViewSpecification"
    class_name: ClassVar[str] = "RuleViewSpecification"
    class_model_uri: ClassVar[URIRef] = NRL.RuleViewSpecification

    id: Union[str, RuleViewSpecificationId] = None
    rule: Optional[Union[str, list[str]]] = empty_list()
    ruleLanguage: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, RuleViewSpecificationId):
            self.id = RuleViewSpecificationId(self.id)

        if not isinstance(self.rule, list):
            self.rule = [self.rule] if self.rule is not None else []
        self.rule = [v if isinstance(v, str) else str(v) for v in self.rule]

        if not isinstance(self.ruleLanguage, list):
            self.ruleLanguage = [self.ruleLanguage] if self.ruleLanguage is not None else []
        self.ruleLanguage = [v if isinstance(v, str) else str(v) for v in self.ruleLanguage]

        super().__post_init__(**kwargs)


# Enumerations
class GraphEnum(EnumDefinitionImpl):
    """
    Individuals of the class Graph.
    """
    DefaultGraph = PermissibleValue(
        text="DefaultGraph",
        title="DefaultGraph",
        description="""Represents the default graph, the graph which contains any triple that does not belong to any other named graph""",
        meaning=NRL["DefaultGraph"])

    _defn = EnumDefinition(
        name="GraphEnum",
        description="Individuals of the class Graph.",
    )

# Slots
class slots:
    pass

slots.cardinality = Slot(uri=NRL.cardinality, name="cardinality", curie=NRL.curie('cardinality'),
                   model_uri=NRL.cardinality, domain=None, range=Optional[Union[str, list[str]]])

slots.coreGraphMetadataFor = Slot(uri=NRL.coreGraphMetadataFor, name="coreGraphMetadataFor", curie=NRL.curie('coreGraphMetadataFor'),
                   model_uri=NRL.coreGraphMetadataFor, domain=GraphMetadata, range=Optional[Union[Union[str, GraphId], list[Union[str, GraphId]]]])

slots.equivalentGraph = Slot(uri=NRL.equivalentGraph, name="equivalentGraph", curie=NRL.curie('equivalentGraph'),
                   model_uri=NRL.equivalentGraph, domain=Graph, range=Optional[Union[Union[str, GraphId], list[Union[str, GraphId]]]])

slots.externalRealizer = Slot(uri=NRL.externalRealizer, name="externalRealizer", curie=NRL.curie('externalRealizer'),
                   model_uri=NRL.externalRealizer, domain=ExternalViewSpecification, range=Optional[Union[str, list[str]]])

slots.graphMetadataFor = Slot(uri=NRL.graphMetadataFor, name="graphMetadataFor", curie=NRL.curie('graphMetadataFor'),
                   model_uri=NRL.graphMetadataFor, domain=GraphMetadata, range=Union[Union[str, GraphId], list[Union[str, GraphId]]])

slots.hasSemantics = Slot(uri=NRL.hasSemantics, name="hasSemantics", curie=NRL.curie('hasSemantics'),
                   model_uri=NRL.hasSemantics, domain=Data, range=Optional[Union[Union[str, SemanticsId], list[Union[str, SemanticsId]]]])

slots.hasSpecification = Slot(uri=NRL.hasSpecification, name="hasSpecification", curie=NRL.curie('hasSpecification'),
                   model_uri=NRL.hasSpecification, domain=GraphView, range=Optional[Union[Union[str, ViewSpecificationId], list[Union[str, ViewSpecificationId]]]])

slots.imports = Slot(uri=NRL.imports, name="imports", curie=NRL.curie('imports'),
                   model_uri=NRL.imports, domain=Data, range=Optional[Union[Union[str, DataId], list[Union[str, DataId]]]])

slots.inverseProperty = Slot(uri=NRL.inverseProperty, name="inverseProperty", curie=NRL.curie('inverseProperty'),
                   model_uri=NRL.inverseProperty, domain=None, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.maxCardinality = Slot(uri=NRL.maxCardinality, name="maxCardinality", curie=NRL.curie('maxCardinality'),
                   model_uri=NRL.maxCardinality, domain=None, range=Optional[Union[str, list[str]]])

slots.minCardinality = Slot(uri=NRL.minCardinality, name="minCardinality", curie=NRL.curie('minCardinality'),
                   model_uri=NRL.minCardinality, domain=None, range=Optional[Union[str, list[str]]])

slots.realizes = Slot(uri=NRL.realizes, name="realizes", curie=NRL.curie('realizes'),
                   model_uri=NRL.realizes, domain=ViewSpecification, range=Optional[Union[Union[str, SemanticsId], list[Union[str, SemanticsId]]]])

slots.rule = Slot(uri=NRL.rule, name="rule", curie=NRL.curie('rule'),
                   model_uri=NRL.rule, domain=RuleViewSpecification, range=Optional[Union[str, list[str]]])

slots.ruleLanguage = Slot(uri=NRL.ruleLanguage, name="ruleLanguage", curie=NRL.curie('ruleLanguage'),
                   model_uri=NRL.ruleLanguage, domain=RuleViewSpecification, range=Optional[Union[str, list[str]]])

slots.semanticsDefinedBy = Slot(uri=NRL.semanticsDefinedBy, name="semanticsDefinedBy", curie=NRL.curie('semanticsDefinedBy'),
                   model_uri=NRL.semanticsDefinedBy, domain=Semantics, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.subGraphOf = Slot(uri=NRL.subGraphOf, name="subGraphOf", curie=NRL.curie('subGraphOf'),
                   model_uri=NRL.subGraphOf, domain=Graph, range=Optional[Union[Union[str, GraphId], list[Union[str, GraphId]]]])

slots.superGraphOf = Slot(uri=NRL.superGraphOf, name="superGraphOf", curie=NRL.curie('superGraphOf'),
                   model_uri=NRL.superGraphOf, domain=Graph, range=Optional[Union[Union[str, GraphId], list[Union[str, GraphId]]]])

slots.updatable = Slot(uri=NRL.updatable, name="updatable", curie=NRL.curie('updatable'),
                   model_uri=NRL.updatable, domain=Graph, range=Optional[Union[bool, Bool]])

slots.viewOn = Slot(uri=NRL.viewOn, name="viewOn", curie=NRL.curie('viewOn'),
                   model_uri=NRL.viewOn, domain=GraphView, range=Optional[Union[Union[str, GraphId], list[Union[str, GraphId]]]])

slots.id = Slot(uri=BASE.id, name="id", curie=BASE.curie('id'),
                   model_uri=NRL.id, domain=None, range=URIRef)

