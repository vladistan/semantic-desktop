# Copyright 2007, NEPOMUK Consortium
# Copyright 2007-2009, DFKI
# Copyright 2009-2010, Evgeny Egorochkin <phreedom.stdin@gmail.com>
# Copyright 2009, Leo Sauermann <leo.sauermann@dfki.de>
# Copyright 2009-2012, Sebastian Trueg <trueg@kde.org>
# Copyright 2010, Andrew Lake <jamboarder@yahoo.com>
# Licence: https://semanticdesktop.link/licence/

# id: https://w3id.org/semanticdesktop/nso
# description: The NSO vocabulary, adapted from its upstream source.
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

from linkml_runtime.linkml_model.types import String, Uriorcurie
from linkml_runtime.utils.metamodelcore import URIorCURIE

metamodel_version = "1.12.0"
version = "0.1.0"

# Namespaces
BASE = CurieNamespace('base', 'https://w3id.org/semanticdesktop/base#')
LEGACY_NSO = CurieNamespace('legacy_nso', 'http://www.semanticdesktop.org/ontologies/2009/11/08/nso#')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
NSO = CurieNamespace('nso', 'https://w3id.org/semanticdesktop/nso#')
RDFS = CurieNamespace('rdfs', 'http://www.w3.org/2000/01/rdf-schema#')
XSD = CurieNamespace('xsd', 'http://www.w3.org/2001/XMLSchema#')
DEFAULT_ = NSO


# Types
class XsdDuration(String):
    """ A length of time in the XML Schema duration form. """
    type_class_uri = XSD["duration"]
    type_class_curie = "xsd:duration"
    type_name = "xsdDuration"
    type_model_uri = NSO.XsdDuration


# Class references
class ResourceId(URIorCURIE):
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
    class_model_uri: ClassVar[URIRef] = NSO.Resource

    id: Union[str, ResourceId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ResourceId):
            self.id = ResourceId(self.id)

        super().__post_init__(**kwargs)


# Enumerations


# Slots
class slots:
    pass

slots.sharedWithContact = Slot(uri=NSO.sharedWithContact, name="sharedWithContact", curie=NSO.curie('sharedWithContact'),
                   model_uri=NSO.sharedWithContact, domain=None, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.sharedWithGroup = Slot(uri=NSO.sharedWithGroup, name="sharedWithGroup", curie=NSO.curie('sharedWithGroup'),
                   model_uri=NSO.sharedWithGroup, domain=None, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.id = Slot(uri=BASE.id, name="id", curie=BASE.curie('id'),
                   model_uri=NSO.id, domain=None, range=URIRef)

