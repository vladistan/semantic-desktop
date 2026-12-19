# Copyright 2007, NEPOMUK Consortium
# Copyright 2007-2009, DFKI
# Copyright 2009-2010, Evgeny Egorochkin <phreedom.stdin@gmail.com>
# Copyright 2009, Leo Sauermann <leo.sauermann@dfki.de>
# Copyright 2009-2012, Sebastian Trueg <trueg@kde.org>
# Copyright 2010, Andrew Lake <jamboarder@yahoo.com>
# Licence: https://semanticdesktop.link/licence/

# id: https://w3id.org/semanticdesktop/nmo
# description: The NMO vocabulary, adapted from its upstream source.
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

from linkml_runtime.linkml_model.types import Boolean, Datetime, String, Uriorcurie
from linkml_runtime.utils.metamodelcore import Bool, URIorCURIE, XSDDateTime

metamodel_version = "1.12.0"
version = "0.2.1"

# Namespaces
BASE = CurieNamespace('base', 'https://w3id.org/semanticdesktop/base#')
LEGACY_NMO = CurieNamespace('legacy_nmo', 'http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
NMO = CurieNamespace('nmo', 'https://w3id.org/semanticdesktop/nmo#')
RDFS = CurieNamespace('rdfs', 'http://www.w3.org/2000/01/rdf-schema#')
XSD = CurieNamespace('xsd', 'http://www.w3.org/2001/XMLSchema#')
DEFAULT_ = NMO


# Types
class XsdDuration(String):
    """ A length of time in the XML Schema duration form. """
    type_class_uri = XSD["duration"]
    type_class_curie = "xsd:duration"
    type_name = "xsdDuration"
    type_model_uri = NMO.XsdDuration


# Class references
class ResourceId(URIorCURIE):
    pass


class MailboxId(ResourceId):
    pass


class MailboxDataObjectId(ResourceId):
    pass


class MessageId(ResourceId):
    pass


class EmailId(MessageId):
    pass


class IMMessageId(MessageId):
    pass


class MessageHeaderId(ResourceId):
    pass


class MimeEntityId(ResourceId):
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
    class_model_uri: ClassVar[URIRef] = NMO.Resource

    id: Union[str, ResourceId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ResourceId):
            self.id = ResourceId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Mailbox(Resource):
    """
    A mailbox - container for MailboxDataObjects.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NMO["Mailbox"]
    class_class_curie: ClassVar[str] = "nmo:Mailbox"
    class_name: ClassVar[str] = "Mailbox"
    class_model_uri: ClassVar[URIRef] = NMO.Mailbox

    id: Union[str, MailboxId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MailboxId):
            self.id = MailboxId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MailboxDataObject(Resource):
    """
    An entity encountered in a mailbox. Most common interpretations for such an entity include Message or Folder
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NMO["MailboxDataObject"]
    class_class_curie: ClassVar[str] = "nmo:MailboxDataObject"
    class_name: ClassVar[str] = "MailboxDataObject"
    class_model_uri: ClassVar[URIRef] = NMO.MailboxDataObject

    id: Union[str, MailboxDataObjectId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MailboxDataObjectId):
            self.id = MailboxDataObjectId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Message(Resource):
    """
    A message. Could be an email, instant messanging message, SMS message etc.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NMO["Message"]
    class_class_curie: ClassVar[str] = "nmo:Message"
    class_name: ClassVar[str] = "Message"
    class_model_uri: ClassVar[URIRef] = NMO.Message

    id: Union[str, MessageId] = None
    from_: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    hasAttachment: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    htmlMessageContent: Optional[Union[str, list[str]]] = empty_list()
    inReplyTo: Optional[Union[str, MessageId]] = None
    isRead: Optional[Union[bool, Bool]] = None
    messageFrom: Optional[Union[str, ResourceId]] = None
    messageHeader: Optional[Union[Union[str, MessageHeaderId], list[Union[str, MessageHeaderId]]]] = empty_list()
    messageId: Optional[Union[str, list[str]]] = empty_list()
    messageRecipient: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    messageReplyTo: Optional[Union[str, ResourceId]] = None
    messageSender: Optional[Union[str, ResourceId]] = None
    messageSubject: Optional[str] = None
    plainTextMessageContent: Optional[Union[str, list[str]]] = empty_list()
    primaryMessageRecipient: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    primaryRecipient: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    receivedDate: Optional[Union[str, XSDDateTime]] = None
    recipient: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    references: Optional[Union[Union[str, MessageId], list[Union[str, MessageId]]]] = empty_list()
    replyTo: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    secondaryMessageRecipient: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    secondaryRecipient: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    sender: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    sentDate: Optional[Union[str, XSDDateTime]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MessageId):
            self.id = MessageId(self.id)

        if not isinstance(self.from_, list):
            self.from_ = [self.from_] if self.from_ is not None else []
        self.from_ = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.from_]

        if not isinstance(self.hasAttachment, list):
            self.hasAttachment = [self.hasAttachment] if self.hasAttachment is not None else []
        self.hasAttachment = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.hasAttachment]

        if not isinstance(self.htmlMessageContent, list):
            self.htmlMessageContent = [self.htmlMessageContent] if self.htmlMessageContent is not None else []
        self.htmlMessageContent = [v if isinstance(v, str) else str(v) for v in self.htmlMessageContent]

        if self.inReplyTo is not None and not isinstance(self.inReplyTo, MessageId):
            self.inReplyTo = MessageId(self.inReplyTo)

        if self.isRead is not None and not isinstance(self.isRead, Bool):
            self.isRead = Bool(self.isRead)

        if self.messageFrom is not None and not isinstance(self.messageFrom, ResourceId):
            self.messageFrom = ResourceId(self.messageFrom)

        if not isinstance(self.messageHeader, list):
            self.messageHeader = [self.messageHeader] if self.messageHeader is not None else []
        self.messageHeader = [v if isinstance(v, MessageHeaderId) else MessageHeaderId(v) for v in self.messageHeader]

        if not isinstance(self.messageId, list):
            self.messageId = [self.messageId] if self.messageId is not None else []
        self.messageId = [v if isinstance(v, str) else str(v) for v in self.messageId]

        if not isinstance(self.messageRecipient, list):
            self.messageRecipient = [self.messageRecipient] if self.messageRecipient is not None else []
        self.messageRecipient = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.messageRecipient]

        if self.messageReplyTo is not None and not isinstance(self.messageReplyTo, ResourceId):
            self.messageReplyTo = ResourceId(self.messageReplyTo)

        if self.messageSender is not None and not isinstance(self.messageSender, ResourceId):
            self.messageSender = ResourceId(self.messageSender)

        if self.messageSubject is not None and not isinstance(self.messageSubject, str):
            self.messageSubject = str(self.messageSubject)

        if not isinstance(self.plainTextMessageContent, list):
            self.plainTextMessageContent = [self.plainTextMessageContent] if self.plainTextMessageContent is not None else []
        self.plainTextMessageContent = [v if isinstance(v, str) else str(v) for v in self.plainTextMessageContent]

        if not isinstance(self.primaryMessageRecipient, list):
            self.primaryMessageRecipient = [self.primaryMessageRecipient] if self.primaryMessageRecipient is not None else []
        self.primaryMessageRecipient = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.primaryMessageRecipient]

        if not isinstance(self.primaryRecipient, list):
            self.primaryRecipient = [self.primaryRecipient] if self.primaryRecipient is not None else []
        self.primaryRecipient = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.primaryRecipient]

        if self.receivedDate is not None and not isinstance(self.receivedDate, XSDDateTime):
            self.receivedDate = XSDDateTime(self.receivedDate)

        if not isinstance(self.recipient, list):
            self.recipient = [self.recipient] if self.recipient is not None else []
        self.recipient = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.recipient]

        if not isinstance(self.references, list):
            self.references = [self.references] if self.references is not None else []
        self.references = [v if isinstance(v, MessageId) else MessageId(v) for v in self.references]

        if not isinstance(self.replyTo, list):
            self.replyTo = [self.replyTo] if self.replyTo is not None else []
        self.replyTo = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.replyTo]

        if not isinstance(self.secondaryMessageRecipient, list):
            self.secondaryMessageRecipient = [self.secondaryMessageRecipient] if self.secondaryMessageRecipient is not None else []
        self.secondaryMessageRecipient = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.secondaryMessageRecipient]

        if not isinstance(self.secondaryRecipient, list):
            self.secondaryRecipient = [self.secondaryRecipient] if self.secondaryRecipient is not None else []
        self.secondaryRecipient = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.secondaryRecipient]

        if not isinstance(self.sender, list):
            self.sender = [self.sender] if self.sender is not None else []
        self.sender = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.sender]

        if self.sentDate is not None and not isinstance(self.sentDate, XSDDateTime):
            self.sentDate = XSDDateTime(self.sentDate)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Email(Message):
    """
    An email.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NMO["Email"]
    class_class_curie: ClassVar[str] = "nmo:Email"
    class_name: ClassVar[str] = "Email"
    class_model_uri: ClassVar[URIRef] = NMO.Email

    id: Union[str, EmailId] = None
    bcc: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    cc: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    contentMimeType: Optional[str] = None
    emailBcc: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    emailCc: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    emailTo: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    to: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, EmailId):
            self.id = EmailId(self.id)

        if not isinstance(self.bcc, list):
            self.bcc = [self.bcc] if self.bcc is not None else []
        self.bcc = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.bcc]

        if not isinstance(self.cc, list):
            self.cc = [self.cc] if self.cc is not None else []
        self.cc = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.cc]

        if self.contentMimeType is not None and not isinstance(self.contentMimeType, str):
            self.contentMimeType = str(self.contentMimeType)

        if not isinstance(self.emailBcc, list):
            self.emailBcc = [self.emailBcc] if self.emailBcc is not None else []
        self.emailBcc = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.emailBcc]

        if not isinstance(self.emailCc, list):
            self.emailCc = [self.emailCc] if self.emailCc is not None else []
        self.emailCc = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.emailCc]

        if not isinstance(self.emailTo, list):
            self.emailTo = [self.emailTo] if self.emailTo is not None else []
        self.emailTo = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.emailTo]

        if not isinstance(self.to, list):
            self.to = [self.to] if self.to is not None else []
        self.to = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.to]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class IMMessage(Message):
    """
    A message sent with Instant Messaging software.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NMO["IMMessage"]
    class_class_curie: ClassVar[str] = "nmo:IMMessage"
    class_name: ClassVar[str] = "IMMessage"
    class_model_uri: ClassVar[URIRef] = NMO.IMMessage

    id: Union[str, IMMessageId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, IMMessageId):
            self.id = IMMessageId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MessageHeader(Resource):
    """
    An arbitrary message header.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NMO["MessageHeader"]
    class_class_curie: ClassVar[str] = "nmo:MessageHeader"
    class_name: ClassVar[str] = "MessageHeader"
    class_model_uri: ClassVar[URIRef] = NMO.MessageHeader

    id: Union[str, MessageHeaderId] = None
    headerName: Optional[str] = None
    headerValue: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MessageHeaderId):
            self.id = MessageHeaderId(self.id)

        if self.headerName is not None and not isinstance(self.headerName, str):
            self.headerName = str(self.headerName)

        if self.headerValue is not None and not isinstance(self.headerValue, str):
            self.headerValue = str(self.headerValue)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MimeEntity(Resource):
    """
    A MIME entity, as defined in RFC2045, Section 2.4.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NMO["MimeEntity"]
    class_class_curie: ClassVar[str] = "nmo:MimeEntity"
    class_name: ClassVar[str] = "MimeEntity"
    class_model_uri: ClassVar[URIRef] = NMO.MimeEntity

    id: Union[str, MimeEntityId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MimeEntityId):
            self.id = MimeEntityId(self.id)

        super().__post_init__(**kwargs)


# Enumerations


# Slots
class slots:
    pass

slots.bcc = Slot(uri=NMO.bcc, name="bcc", curie=NMO.curie('bcc'),
                   model_uri=NMO.bcc, domain=Email, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.cc = Slot(uri=NMO.cc, name="cc", curie=NMO.curie('cc'),
                   model_uri=NMO.cc, domain=Email, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.contentMimeType = Slot(uri=NMO.contentMimeType, name="contentMimeType", curie=NMO.curie('contentMimeType'),
                   model_uri=NMO.contentMimeType, domain=Email, range=Optional[str])

slots.emailBcc = Slot(uri=NMO.emailBcc, name="emailBcc", curie=NMO.curie('emailBcc'),
                   model_uri=NMO.emailBcc, domain=Email, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.emailCc = Slot(uri=NMO.emailCc, name="emailCc", curie=NMO.curie('emailCc'),
                   model_uri=NMO.emailCc, domain=Email, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.emailTo = Slot(uri=NMO.emailTo, name="emailTo", curie=NMO.curie('emailTo'),
                   model_uri=NMO.emailTo, domain=Email, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.from_ = Slot(uri=NMO['from'], name="from", curie=NMO.curie('from'),
                   model_uri=NMO.from_, domain=Message, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.hasAttachment = Slot(uri=NMO.hasAttachment, name="hasAttachment", curie=NMO.curie('hasAttachment'),
                   model_uri=NMO.hasAttachment, domain=Message, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.headerName = Slot(uri=NMO.headerName, name="headerName", curie=NMO.curie('headerName'),
                   model_uri=NMO.headerName, domain=MessageHeader, range=Optional[str])

slots.headerValue = Slot(uri=NMO.headerValue, name="headerValue", curie=NMO.curie('headerValue'),
                   model_uri=NMO.headerValue, domain=MessageHeader, range=Optional[str])

slots.htmlMessageContent = Slot(uri=NMO.htmlMessageContent, name="htmlMessageContent", curie=NMO.curie('htmlMessageContent'),
                   model_uri=NMO.htmlMessageContent, domain=Message, range=Optional[Union[str, list[str]]])

slots.inReplyTo = Slot(uri=NMO.inReplyTo, name="inReplyTo", curie=NMO.curie('inReplyTo'),
                   model_uri=NMO.inReplyTo, domain=Message, range=Optional[Union[str, MessageId]])

slots.isRead = Slot(uri=NMO.isRead, name="isRead", curie=NMO.curie('isRead'),
                   model_uri=NMO.isRead, domain=Message, range=Optional[Union[bool, Bool]])

slots.messageFrom = Slot(uri=NMO.messageFrom, name="messageFrom", curie=NMO.curie('messageFrom'),
                   model_uri=NMO.messageFrom, domain=Message, range=Optional[Union[str, ResourceId]])

slots.messageHeader = Slot(uri=NMO.messageHeader, name="messageHeader", curie=NMO.curie('messageHeader'),
                   model_uri=NMO.messageHeader, domain=Message, range=Optional[Union[Union[str, MessageHeaderId], list[Union[str, MessageHeaderId]]]])

slots.messageId = Slot(uri=NMO.messageId, name="messageId", curie=NMO.curie('messageId'),
                   model_uri=NMO.messageId, domain=Message, range=Optional[Union[str, list[str]]])

slots.messageRecipient = Slot(uri=NMO.messageRecipient, name="messageRecipient", curie=NMO.curie('messageRecipient'),
                   model_uri=NMO.messageRecipient, domain=Message, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.messageReplyTo = Slot(uri=NMO.messageReplyTo, name="messageReplyTo", curie=NMO.curie('messageReplyTo'),
                   model_uri=NMO.messageReplyTo, domain=Message, range=Optional[Union[str, ResourceId]])

slots.messageSender = Slot(uri=NMO.messageSender, name="messageSender", curie=NMO.curie('messageSender'),
                   model_uri=NMO.messageSender, domain=Message, range=Optional[Union[str, ResourceId]])

slots.messageSubject = Slot(uri=NMO.messageSubject, name="messageSubject", curie=NMO.curie('messageSubject'),
                   model_uri=NMO.messageSubject, domain=Message, range=Optional[str])

slots.plainTextMessageContent = Slot(uri=NMO.plainTextMessageContent, name="plainTextMessageContent", curie=NMO.curie('plainTextMessageContent'),
                   model_uri=NMO.plainTextMessageContent, domain=Message, range=Optional[Union[str, list[str]]])

slots.primaryMessageRecipient = Slot(uri=NMO.primaryMessageRecipient, name="primaryMessageRecipient", curie=NMO.curie('primaryMessageRecipient'),
                   model_uri=NMO.primaryMessageRecipient, domain=Message, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.primaryRecipient = Slot(uri=NMO.primaryRecipient, name="primaryRecipient", curie=NMO.curie('primaryRecipient'),
                   model_uri=NMO.primaryRecipient, domain=Message, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.receivedDate = Slot(uri=NMO.receivedDate, name="receivedDate", curie=NMO.curie('receivedDate'),
                   model_uri=NMO.receivedDate, domain=Message, range=Optional[Union[str, XSDDateTime]])

slots.recipient = Slot(uri=NMO.recipient, name="recipient", curie=NMO.curie('recipient'),
                   model_uri=NMO.recipient, domain=Message, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.references = Slot(uri=NMO.references, name="references", curie=NMO.curie('references'),
                   model_uri=NMO.references, domain=Message, range=Optional[Union[Union[str, MessageId], list[Union[str, MessageId]]]])

slots.replyTo = Slot(uri=NMO.replyTo, name="replyTo", curie=NMO.curie('replyTo'),
                   model_uri=NMO.replyTo, domain=Message, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.secondaryMessageRecipient = Slot(uri=NMO.secondaryMessageRecipient, name="secondaryMessageRecipient", curie=NMO.curie('secondaryMessageRecipient'),
                   model_uri=NMO.secondaryMessageRecipient, domain=Message, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.secondaryRecipient = Slot(uri=NMO.secondaryRecipient, name="secondaryRecipient", curie=NMO.curie('secondaryRecipient'),
                   model_uri=NMO.secondaryRecipient, domain=Message, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.sender = Slot(uri=NMO.sender, name="sender", curie=NMO.curie('sender'),
                   model_uri=NMO.sender, domain=Message, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.sentDate = Slot(uri=NMO.sentDate, name="sentDate", curie=NMO.curie('sentDate'),
                   model_uri=NMO.sentDate, domain=Message, range=Optional[Union[str, XSDDateTime]])

slots.to = Slot(uri=NMO.to, name="to", curie=NMO.curie('to'),
                   model_uri=NMO.to, domain=Email, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.id = Slot(uri=BASE.id, name="id", curie=BASE.curie('id'),
                   model_uri=NMO.id, domain=None, range=URIRef)

