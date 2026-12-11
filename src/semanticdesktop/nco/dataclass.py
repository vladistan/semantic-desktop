# Copyright 2007, NEPOMUK Consortium
# Copyright 2007-2009, DFKI
# Copyright 2009-2010, Evgeny Egorochkin <phreedom.stdin@gmail.com>
# Copyright 2009, Leo Sauermann <leo.sauermann@dfki.de>
# Copyright 2009-2012, Sebastian Trueg <trueg@kde.org>
# Copyright 2010, Andrew Lake <jamboarder@yahoo.com>
# Licence: https://semanticdesktop.link/licence/

# id: https://w3id.org/semanticdesktop/nco
# description: The NCO vocabulary, adapted from its upstream source.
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

from linkml_runtime.linkml_model.types import Boolean, Date, Datetime, String, Uriorcurie
from linkml_runtime.utils.metamodelcore import Bool, URIorCURIE, XSDDate, XSDDateTime

metamodel_version = "1.12.0"
version = "0.1.0"

# Namespaces
BASE = CurieNamespace('base', 'https://w3id.org/semanticdesktop/base#')
LEGACY_NCO = CurieNamespace('legacy_nco', 'http://www.semanticdesktop.org/ontologies/2007/03/22/nco#')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
NCO = CurieNamespace('nco', 'https://w3id.org/semanticdesktop/nco#')
RDFS = CurieNamespace('rdfs', 'http://www.w3.org/2000/01/rdf-schema#')
XSD = CurieNamespace('xsd', 'http://www.w3.org/2001/XMLSchema#')
DEFAULT_ = NCO


# Types
class XsdDuration(String):
    """ A length of time in the XML Schema duration form. """
    type_class_uri = XSD["duration"]
    type_class_curie = "xsd:duration"
    type_name = "xsdDuration"
    type_model_uri = NCO.XsdDuration


# Class references
class ResourceId(URIorCURIE):
    pass


class ContactGroupId(ResourceId):
    pass


class ContactListId(ResourceId):
    pass


class ContactListDataObjectId(ResourceId):
    pass


class ContactMediumId(ResourceId):
    pass


class EmailAddressId(ContactMediumId):
    pass


class GenderId(ResourceId):
    pass


class IMAccountId(ContactMediumId):
    pass


class AudioIMAccountId(IMAccountId):
    pass


class IMCapabilityId(ResourceId):
    pass


class IMStatusTypeId(ResourceId):
    pass


class PhoneNumberId(ContactMediumId):
    pass


class FaxNumberId(PhoneNumberId):
    pass


class MessagingNumberId(PhoneNumberId):
    pass


class CellPhoneNumberId(MessagingNumberId):
    pass


class ModemNumberId(PhoneNumberId):
    pass


class BbsNumberId(ModemNumberId):
    pass


class PagerNumberId(MessagingNumberId):
    pass


class PostalAddressId(ContactMediumId):
    pass


class DomesticDeliveryAddressId(PostalAddressId):
    pass


class InternationalDeliveryAddressId(PostalAddressId):
    pass


class ParcelDeliveryAddressId(PostalAddressId):
    pass


class RoleId(ResourceId):
    pass


class AffiliationId(RoleId):
    pass


class ContactId(RoleId):
    pass


class OrganizationContactId(ContactId):
    pass


class PersonContactId(ContactId):
    pass


class VideoIMAccountId(AudioIMAccountId):
    pass


class VoicePhoneNumberId(PhoneNumberId):
    pass


class CarPhoneNumberId(VoicePhoneNumberId):
    pass


class IsdnNumberId(VoicePhoneNumberId):
    pass


class PcsNumberId(VoicePhoneNumberId):
    pass


class VideoTelephoneNumberId(VoicePhoneNumberId):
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
    class_model_uri: ClassVar[URIRef] = NCO.Resource

    id: Union[str, ResourceId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ResourceId):
            self.id = ResourceId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ContactGroup(Resource):
    """
    A group of Contacts. Could be used to express a group in an addressbook or on a contact list of an IM application.
    One contact can belong to many groups.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["ContactGroup"]
    class_class_curie: ClassVar[str] = "nco:ContactGroup"
    class_name: ClassVar[str] = "ContactGroup"
    class_model_uri: ClassVar[URIRef] = NCO.ContactGroup

    id: Union[str, ContactGroupId] = None
    contactGroupName: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ContactGroupId):
            self.id = ContactGroupId(self.id)

        if self.contactGroupName is not None and not isinstance(self.contactGroupName, str):
            self.contactGroupName = str(self.contactGroupName)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ContactList(Resource):
    """
    A contact list, this class represents an addressbook or a contact list of an IM application. Contacts inside a
    contact list can belong to contact groups.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["ContactList"]
    class_class_curie: ClassVar[str] = "nco:ContactList"
    class_name: ClassVar[str] = "ContactList"
    class_model_uri: ClassVar[URIRef] = NCO.ContactList

    id: Union[str, ContactListId] = None
    containsContact: Optional[Union[Union[str, ContactListDataObjectId], list[Union[str, ContactListDataObjectId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ContactListId):
            self.id = ContactListId(self.id)

        if not isinstance(self.containsContact, list):
            self.containsContact = [self.containsContact] if self.containsContact is not None else []
        self.containsContact = [v if isinstance(v, ContactListDataObjectId) else ContactListDataObjectId(v) for v in self.containsContact]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ContactListDataObject(Resource):
    """
    An entity occuring on a contact list (usually interpreted as an nco:Contact)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["ContactListDataObject"]
    class_class_curie: ClassVar[str] = "nco:ContactListDataObject"
    class_name: ClassVar[str] = "ContactListDataObject"
    class_model_uri: ClassVar[URIRef] = NCO.ContactListDataObject

    id: Union[str, ContactListDataObjectId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ContactListDataObjectId):
            self.id = ContactListDataObjectId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ContactMedium(Resource):
    """
    A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the
    subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the
    values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively.
    Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are
    to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are
    to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter
    should be attached to nco:Affiliation or nco:OrganizationContact.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["ContactMedium"]
    class_class_curie: ClassVar[str] = "nco:ContactMedium"
    class_name: ClassVar[str] = "ContactMedium"
    class_model_uri: ClassVar[URIRef] = NCO.ContactMedium

    id: Union[str, ContactMediumId] = None
    contactMediumComment: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ContactMediumId):
            self.id = ContactMediumId(self.id)

        if not isinstance(self.contactMediumComment, list):
            self.contactMediumComment = [self.contactMediumComment] if self.contactMediumComment is not None else []
        self.contactMediumComment = [v if isinstance(v, str) else str(v) for v in self.contactMediumComment]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class EmailAddress(ContactMedium):
    """
    An email address. The recommended best practice is to use mailto: uris for instances of this class.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["EmailAddress"]
    class_class_curie: ClassVar[str] = "nco:EmailAddress"
    class_name: ClassVar[str] = "EmailAddress"
    class_model_uri: ClassVar[URIRef] = NCO.EmailAddress

    id: Union[str, EmailAddressId] = None
    emailAddress: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, EmailAddressId):
            self.id = EmailAddressId(self.id)

        if self.emailAddress is not None and not isinstance(self.emailAddress, str):
            self.emailAddress = str(self.emailAddress)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Gender(Resource):
    """
    Gender. Instances of this class may include male and female.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["Gender"]
    class_class_curie: ClassVar[str] = "nco:Gender"
    class_name: ClassVar[str] = "Gender"
    class_model_uri: ClassVar[URIRef] = NCO.Gender

    id: Union[str, GenderId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, GenderId):
            self.id = GenderId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class IMAccount(ContactMedium):
    """
    An account in an Instant Messaging system.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["IMAccount"]
    class_class_curie: ClassVar[str] = "nco:IMAccount"
    class_name: ClassVar[str] = "IMAccount"
    class_model_uri: ClassVar[URIRef] = NCO.IMAccount

    id: Union[str, IMAccountId] = None
    hasIMCapability: Optional[Union[Union[str, IMCapabilityId], list[Union[str, IMCapabilityId]]]] = empty_list()
    imAccountType: Optional[str] = None
    imID: Optional[Union[str, list[str]]] = empty_list()
    imNickname: Optional[Union[str, list[str]]] = empty_list()
    imStatus: Optional[str] = None
    imStatusMessage: Optional[str] = None
    imStatusType: Optional[Union[str, IMStatusTypeId]] = None
    isAccessedBy: Optional[Union[Union[str, IMAccountId], list[Union[str, IMAccountId]]]] = empty_list()
    isBlocked: Optional[Union[bool, Bool]] = None
    publishesPresenceTo: Optional[Union[Union[str, IMAccountId], list[Union[str, IMAccountId]]]] = empty_list()
    requestedPresenceSubscriptionTo: Optional[Union[Union[str, IMAccountId], list[Union[str, IMAccountId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, IMAccountId):
            self.id = IMAccountId(self.id)

        if not isinstance(self.hasIMCapability, list):
            self.hasIMCapability = [self.hasIMCapability] if self.hasIMCapability is not None else []
        self.hasIMCapability = [v if isinstance(v, IMCapabilityId) else IMCapabilityId(v) for v in self.hasIMCapability]

        if self.imAccountType is not None and not isinstance(self.imAccountType, str):
            self.imAccountType = str(self.imAccountType)

        if not isinstance(self.imID, list):
            self.imID = [self.imID] if self.imID is not None else []
        self.imID = [v if isinstance(v, str) else str(v) for v in self.imID]

        if not isinstance(self.imNickname, list):
            self.imNickname = [self.imNickname] if self.imNickname is not None else []
        self.imNickname = [v if isinstance(v, str) else str(v) for v in self.imNickname]

        if self.imStatus is not None and not isinstance(self.imStatus, str):
            self.imStatus = str(self.imStatus)

        if self.imStatusMessage is not None and not isinstance(self.imStatusMessage, str):
            self.imStatusMessage = str(self.imStatusMessage)

        if self.imStatusType is not None and not isinstance(self.imStatusType, IMStatusTypeId):
            self.imStatusType = IMStatusTypeId(self.imStatusType)

        if not isinstance(self.isAccessedBy, list):
            self.isAccessedBy = [self.isAccessedBy] if self.isAccessedBy is not None else []
        self.isAccessedBy = [v if isinstance(v, IMAccountId) else IMAccountId(v) for v in self.isAccessedBy]

        if self.isBlocked is not None and not isinstance(self.isBlocked, Bool):
            self.isBlocked = Bool(self.isBlocked)

        if not isinstance(self.publishesPresenceTo, list):
            self.publishesPresenceTo = [self.publishesPresenceTo] if self.publishesPresenceTo is not None else []
        self.publishesPresenceTo = [v if isinstance(v, IMAccountId) else IMAccountId(v) for v in self.publishesPresenceTo]

        if not isinstance(self.requestedPresenceSubscriptionTo, list):
            self.requestedPresenceSubscriptionTo = [self.requestedPresenceSubscriptionTo] if self.requestedPresenceSubscriptionTo is not None else []
        self.requestedPresenceSubscriptionTo = [v if isinstance(v, IMAccountId) else IMAccountId(v) for v in self.requestedPresenceSubscriptionTo]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AudioIMAccount(IMAccount):
    """
    Deprecated in favour of nco:imCapabilityAudio.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["AudioIMAccount"]
    class_class_curie: ClassVar[str] = "nco:AudioIMAccount"
    class_name: ClassVar[str] = "AudioIMAccount"
    class_model_uri: ClassVar[URIRef] = NCO.AudioIMAccount

    id: Union[str, AudioIMAccountId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, AudioIMAccountId):
            self.id = AudioIMAccountId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class IMCapability(Resource):
    """
    Capabilities of a cetain IMAccount.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["IMCapability"]
    class_class_curie: ClassVar[str] = "nco:IMCapability"
    class_name: ClassVar[str] = "IMCapability"
    class_model_uri: ClassVar[URIRef] = NCO.IMCapability

    id: Union[str, IMCapabilityId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, IMCapabilityId):
            self.id = IMCapabilityId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class IMStatusType(Resource):
    """
    The status type of an IMAccount. Based on the Connection_Presence_Type enumeration of the Telepathy project:
    http://telepathy.freedesktop.org/spec/Connection_Interface_Simple_Presence.html#Enum:Connection_Presence_Type
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["IMStatusType"]
    class_class_curie: ClassVar[str] = "nco:IMStatusType"
    class_name: ClassVar[str] = "IMStatusType"
    class_model_uri: ClassVar[URIRef] = NCO.IMStatusType

    id: Union[str, IMStatusTypeId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, IMStatusTypeId):
            self.id = IMStatusTypeId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PhoneNumber(ContactMedium):
    """
    A telephone number.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["PhoneNumber"]
    class_class_curie: ClassVar[str] = "nco:PhoneNumber"
    class_name: ClassVar[str] = "PhoneNumber"
    class_model_uri: ClassVar[URIRef] = NCO.PhoneNumber

    id: Union[str, PhoneNumberId] = None
    phoneNumber: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, PhoneNumberId):
            self.id = PhoneNumberId(self.id)

        if self.phoneNumber is not None and not isinstance(self.phoneNumber, str):
            self.phoneNumber = str(self.phoneNumber)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class FaxNumber(PhoneNumber):
    """
    A fax number. Inspired by the (TYPE=fax) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["FaxNumber"]
    class_class_curie: ClassVar[str] = "nco:FaxNumber"
    class_name: ClassVar[str] = "FaxNumber"
    class_model_uri: ClassVar[URIRef] = NCO.FaxNumber

    id: Union[str, FaxNumberId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, FaxNumberId):
            self.id = FaxNumberId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MessagingNumber(PhoneNumber):
    """
    A number that can accept textual messages.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["MessagingNumber"]
    class_class_curie: ClassVar[str] = "nco:MessagingNumber"
    class_name: ClassVar[str] = "MessagingNumber"
    class_model_uri: ClassVar[URIRef] = NCO.MessagingNumber

    id: Union[str, MessagingNumberId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MessagingNumberId):
            self.id = MessagingNumberId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CellPhoneNumber(MessagingNumber):
    """
    A cellular phone number. Inspired by the (TYPE=cell) parameter of the TEL property as defined in RFC 2426 sec
    3.3.1. Usually a cellular phone can accept voice calls as well as textual messages (SMS), therefore this class has
    two superclasses.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["CellPhoneNumber"]
    class_class_curie: ClassVar[str] = "nco:CellPhoneNumber"
    class_name: ClassVar[str] = "CellPhoneNumber"
    class_model_uri: ClassVar[URIRef] = NCO.CellPhoneNumber

    id: Union[str, CellPhoneNumberId] = None
    contactMediumComment: Optional[Union[str, list[str]]] = empty_list()
    phoneNumber: Optional[str] = None
    voiceMail: Optional[Union[bool, Bool]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, CellPhoneNumberId):
            self.id = CellPhoneNumberId(self.id)

        if not isinstance(self.contactMediumComment, list):
            self.contactMediumComment = [self.contactMediumComment] if self.contactMediumComment is not None else []
        self.contactMediumComment = [v if isinstance(v, str) else str(v) for v in self.contactMediumComment]

        if self.phoneNumber is not None and not isinstance(self.phoneNumber, str):
            self.phoneNumber = str(self.phoneNumber)

        if self.voiceMail is not None and not isinstance(self.voiceMail, Bool):
            self.voiceMail = Bool(self.voiceMail)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ModemNumber(PhoneNumber):
    """
    A modem phone number. Inspired by the (TYPE=modem) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["ModemNumber"]
    class_class_curie: ClassVar[str] = "nco:ModemNumber"
    class_name: ClassVar[str] = "ModemNumber"
    class_model_uri: ClassVar[URIRef] = NCO.ModemNumber

    id: Union[str, ModemNumberId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ModemNumberId):
            self.id = ModemNumberId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class BbsNumber(ModemNumber):
    """
    A Bulletin Board System (BBS) phone number. Inspired by the (TYPE=bbsl) parameter of the TEL property as defined
    in RFC 2426 sec 3.3.1.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["BbsNumber"]
    class_class_curie: ClassVar[str] = "nco:BbsNumber"
    class_name: ClassVar[str] = "BbsNumber"
    class_model_uri: ClassVar[URIRef] = NCO.BbsNumber

    id: Union[str, BbsNumberId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, BbsNumberId):
            self.id = BbsNumberId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PagerNumber(MessagingNumber):
    """
    A pager phone number. Inspired by the (TYPE=pager) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["PagerNumber"]
    class_class_curie: ClassVar[str] = "nco:PagerNumber"
    class_name: ClassVar[str] = "PagerNumber"
    class_model_uri: ClassVar[URIRef] = NCO.PagerNumber

    id: Union[str, PagerNumberId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, PagerNumberId):
            self.id = PagerNumberId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PostalAddress(ContactMedium):
    """
    A postal address. A class aggregating the various parts of a value for the 'ADR' property as defined in RFC 2426
    Sec. 3.2.1.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["PostalAddress"]
    class_class_curie: ClassVar[str] = "nco:PostalAddress"
    class_name: ClassVar[str] = "PostalAddress"
    class_model_uri: ClassVar[URIRef] = NCO.PostalAddress

    id: Union[str, PostalAddressId] = None
    addressLocation: Optional[Union[str, ResourceId]] = None
    country: Optional[str] = None
    extendedAddress: Optional[str] = None
    locality: Optional[str] = None
    pobox: Optional[str] = None
    postalcode: Optional[str] = None
    region: Optional[str] = None
    streetAddress: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, PostalAddressId):
            self.id = PostalAddressId(self.id)

        if self.addressLocation is not None and not isinstance(self.addressLocation, ResourceId):
            self.addressLocation = ResourceId(self.addressLocation)

        if self.country is not None and not isinstance(self.country, str):
            self.country = str(self.country)

        if self.extendedAddress is not None and not isinstance(self.extendedAddress, str):
            self.extendedAddress = str(self.extendedAddress)

        if self.locality is not None and not isinstance(self.locality, str):
            self.locality = str(self.locality)

        if self.pobox is not None and not isinstance(self.pobox, str):
            self.pobox = str(self.pobox)

        if self.postalcode is not None and not isinstance(self.postalcode, str):
            self.postalcode = str(self.postalcode)

        if self.region is not None and not isinstance(self.region, str):
            self.region = str(self.region)

        if self.streetAddress is not None and not isinstance(self.streetAddress, str):
            self.streetAddress = str(self.streetAddress)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DomesticDeliveryAddress(PostalAddress):
    """
    Domestic Delivery Addresse. Class inspired by TYPE=dom parameter of the ADR property defined in RFC 2426 sec. 3.2.1
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["DomesticDeliveryAddress"]
    class_class_curie: ClassVar[str] = "nco:DomesticDeliveryAddress"
    class_name: ClassVar[str] = "DomesticDeliveryAddress"
    class_model_uri: ClassVar[URIRef] = NCO.DomesticDeliveryAddress

    id: Union[str, DomesticDeliveryAddressId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DomesticDeliveryAddressId):
            self.id = DomesticDeliveryAddressId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class InternationalDeliveryAddress(PostalAddress):
    """
    International Delivery Addresse. Class inspired by TYPE=intl parameter of the ADR property defined in RFC 2426
    sec. 3.2.1
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["InternationalDeliveryAddress"]
    class_class_curie: ClassVar[str] = "nco:InternationalDeliveryAddress"
    class_name: ClassVar[str] = "InternationalDeliveryAddress"
    class_model_uri: ClassVar[URIRef] = NCO.InternationalDeliveryAddress

    id: Union[str, InternationalDeliveryAddressId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, InternationalDeliveryAddressId):
            self.id = InternationalDeliveryAddressId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ParcelDeliveryAddress(PostalAddress):
    """
    Parcel Delivery Addresse. Class inspired by TYPE=parcel parameter of the ADR property defined in RFC 2426 sec.
    3.2.1
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["ParcelDeliveryAddress"]
    class_class_curie: ClassVar[str] = "nco:ParcelDeliveryAddress"
    class_name: ClassVar[str] = "ParcelDeliveryAddress"
    class_model_uri: ClassVar[URIRef] = NCO.ParcelDeliveryAddress

    id: Union[str, ParcelDeliveryAddressId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ParcelDeliveryAddressId):
            self.id = ParcelDeliveryAddressId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Role(Resource):
    """
    A role played by a contact. Contacts that denote people, can have many roles (e.g. see the hasAffiliation property
    and Affiliation class). Contacts that denote Organizations or other Agents usually have one role. Each role can
    introduce additional contact media.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["Role"]
    class_class_curie: ClassVar[str] = "nco:Role"
    class_name: ClassVar[str] = "Role"
    class_model_uri: ClassVar[URIRef] = NCO.Role

    id: Union[str, RoleId] = None
    blogUrl: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    end: Optional[Union[str, XSDDateTime]] = None
    foafUrl: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    hasContactMedium: Optional[Union[Union[str, ContactMediumId], list[Union[str, ContactMediumId]]]] = empty_list()
    hasEmailAddress: Optional[Union[Union[str, EmailAddressId], list[Union[str, EmailAddressId]]]] = empty_list()
    hasIMAccount: Optional[Union[Union[str, IMAccountId], list[Union[str, IMAccountId]]]] = empty_list()
    hasPhoneNumber: Optional[Union[Union[str, PhoneNumberId], list[Union[str, PhoneNumberId]]]] = empty_list()
    hasPostalAddress: Optional[Union[Union[str, PostalAddressId], list[Union[str, PostalAddressId]]]] = empty_list()
    start: Optional[Union[str, XSDDateTime]] = None
    url: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    websiteUrl: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, RoleId):
            self.id = RoleId(self.id)

        if not isinstance(self.blogUrl, list):
            self.blogUrl = [self.blogUrl] if self.blogUrl is not None else []
        self.blogUrl = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.blogUrl]

        if self.end is not None and not isinstance(self.end, XSDDateTime):
            self.end = XSDDateTime(self.end)

        if not isinstance(self.foafUrl, list):
            self.foafUrl = [self.foafUrl] if self.foafUrl is not None else []
        self.foafUrl = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.foafUrl]

        if not isinstance(self.hasContactMedium, list):
            self.hasContactMedium = [self.hasContactMedium] if self.hasContactMedium is not None else []
        self.hasContactMedium = [v if isinstance(v, ContactMediumId) else ContactMediumId(v) for v in self.hasContactMedium]

        if not isinstance(self.hasEmailAddress, list):
            self.hasEmailAddress = [self.hasEmailAddress] if self.hasEmailAddress is not None else []
        self.hasEmailAddress = [v if isinstance(v, EmailAddressId) else EmailAddressId(v) for v in self.hasEmailAddress]

        if not isinstance(self.hasIMAccount, list):
            self.hasIMAccount = [self.hasIMAccount] if self.hasIMAccount is not None else []
        self.hasIMAccount = [v if isinstance(v, IMAccountId) else IMAccountId(v) for v in self.hasIMAccount]

        if not isinstance(self.hasPhoneNumber, list):
            self.hasPhoneNumber = [self.hasPhoneNumber] if self.hasPhoneNumber is not None else []
        self.hasPhoneNumber = [v if isinstance(v, PhoneNumberId) else PhoneNumberId(v) for v in self.hasPhoneNumber]

        if not isinstance(self.hasPostalAddress, list):
            self.hasPostalAddress = [self.hasPostalAddress] if self.hasPostalAddress is not None else []
        self.hasPostalAddress = [v if isinstance(v, PostalAddressId) else PostalAddressId(v) for v in self.hasPostalAddress]

        if self.start is not None and not isinstance(self.start, XSDDateTime):
            self.start = XSDDateTime(self.start)

        if not isinstance(self.url, list):
            self.url = [self.url] if self.url is not None else []
        self.url = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.url]

        if not isinstance(self.websiteUrl, list):
            self.websiteUrl = [self.websiteUrl] if self.websiteUrl is not None else []
        self.websiteUrl = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.websiteUrl]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Affiliation(Role):
    """
    Aggregates three properties defined in RFC2426. Originally all three were attached directly to a person. One
    person could have only one title and one role within one organization. This class is intended to lift this
    limitation.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["Affiliation"]
    class_class_curie: ClassVar[str] = "nco:Affiliation"
    class_name: ClassVar[str] = "Affiliation"
    class_model_uri: ClassVar[URIRef] = NCO.Affiliation

    id: Union[str, AffiliationId] = None
    department: Optional[Union[str, list[str]]] = empty_list()
    org: Optional[Union[str, OrganizationContactId]] = None
    role: Optional[Union[str, list[str]]] = empty_list()
    title: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, AffiliationId):
            self.id = AffiliationId(self.id)

        if not isinstance(self.department, list):
            self.department = [self.department] if self.department is not None else []
        self.department = [v if isinstance(v, str) else str(v) for v in self.department]

        if self.org is not None and not isinstance(self.org, OrganizationContactId):
            self.org = OrganizationContactId(self.org)

        if not isinstance(self.role, list):
            self.role = [self.role] if self.role is not None else []
        self.role = [v if isinstance(v, str) else str(v) for v in self.role]

        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Contact(Role):
    """
    A Contact. A piece of data that can provide means to identify or communicate with an entity.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["Contact"]
    class_class_curie: ClassVar[str] = "nco:Contact"
    class_name: ClassVar[str] = "Contact"
    class_model_uri: ClassVar[URIRef] = NCO.Contact

    id: Union[str, ContactId] = None
    belongsToGroup: Optional[Union[Union[str, ContactGroupId], list[Union[str, ContactGroupId]]]] = empty_list()
    birthDate: Optional[Union[str, XSDDate]] = None
    contactUID: Optional[str] = None
    fullname: Optional[str] = None
    hasLocation: Optional[Union[str, ResourceId]] = None
    key: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    nickname: Optional[Union[str, list[str]]] = empty_list()
    note: Optional[Union[str, list[str]]] = empty_list()
    photo: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()
    representative: Optional[Union[Union[str, ContactId], list[Union[str, ContactId]]]] = empty_list()
    sound: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ContactId):
            self.id = ContactId(self.id)

        if not isinstance(self.belongsToGroup, list):
            self.belongsToGroup = [self.belongsToGroup] if self.belongsToGroup is not None else []
        self.belongsToGroup = [v if isinstance(v, ContactGroupId) else ContactGroupId(v) for v in self.belongsToGroup]

        if self.birthDate is not None and not isinstance(self.birthDate, XSDDate):
            self.birthDate = XSDDate(self.birthDate)

        if self.contactUID is not None and not isinstance(self.contactUID, str):
            self.contactUID = str(self.contactUID)

        if self.fullname is not None and not isinstance(self.fullname, str):
            self.fullname = str(self.fullname)

        if self.hasLocation is not None and not isinstance(self.hasLocation, ResourceId):
            self.hasLocation = ResourceId(self.hasLocation)

        if not isinstance(self.key, list):
            self.key = [self.key] if self.key is not None else []
        self.key = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.key]

        if not isinstance(self.nickname, list):
            self.nickname = [self.nickname] if self.nickname is not None else []
        self.nickname = [v if isinstance(v, str) else str(v) for v in self.nickname]

        if not isinstance(self.note, list):
            self.note = [self.note] if self.note is not None else []
        self.note = [v if isinstance(v, str) else str(v) for v in self.note]

        if not isinstance(self.photo, list):
            self.photo = [self.photo] if self.photo is not None else []
        self.photo = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.photo]

        if not isinstance(self.representative, list):
            self.representative = [self.representative] if self.representative is not None else []
        self.representative = [v if isinstance(v, ContactId) else ContactId(v) for v in self.representative]

        if not isinstance(self.sound, list):
            self.sound = [self.sound] if self.sound is not None else []
        self.sound = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.sound]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class OrganizationContact(Contact):
    """
    A Contact that denotes on Organization.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["OrganizationContact"]
    class_class_curie: ClassVar[str] = "nco:OrganizationContact"
    class_name: ClassVar[str] = "OrganizationContact"
    class_model_uri: ClassVar[URIRef] = NCO.OrganizationContact

    id: Union[str, OrganizationContactId] = None
    logo: Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, OrganizationContactId):
            self.id = OrganizationContactId(self.id)

        if not isinstance(self.logo, list):
            self.logo = [self.logo] if self.logo is not None else []
        self.logo = [v if isinstance(v, ResourceId) else ResourceId(v) for v in self.logo]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PersonContact(Contact):
    """
    A Contact that denotes a Person. A person can have multiple Affiliations.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["PersonContact"]
    class_class_curie: ClassVar[str] = "nco:PersonContact"
    class_name: ClassVar[str] = "PersonContact"
    class_model_uri: ClassVar[URIRef] = NCO.PersonContact

    id: Union[str, PersonContactId] = None
    gender: Optional[Union[str, GenderId]] = None
    hasAffiliation: Optional[Union[Union[str, AffiliationId], list[Union[str, AffiliationId]]]] = empty_list()
    hobby: Optional[Union[str, list[str]]] = empty_list()
    nameAdditional: Optional[Union[str, list[str]]] = empty_list()
    nameFamily: Optional[str] = None
    nameGiven: Optional[str] = None
    nameHonorificPrefix: Optional[Union[str, list[str]]] = empty_list()
    nameHonorificSuffix: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, PersonContactId):
            self.id = PersonContactId(self.id)

        if self.gender is not None and not isinstance(self.gender, GenderId):
            self.gender = GenderId(self.gender)

        if not isinstance(self.hasAffiliation, list):
            self.hasAffiliation = [self.hasAffiliation] if self.hasAffiliation is not None else []
        self.hasAffiliation = [v if isinstance(v, AffiliationId) else AffiliationId(v) for v in self.hasAffiliation]

        if not isinstance(self.hobby, list):
            self.hobby = [self.hobby] if self.hobby is not None else []
        self.hobby = [v if isinstance(v, str) else str(v) for v in self.hobby]

        if not isinstance(self.nameAdditional, list):
            self.nameAdditional = [self.nameAdditional] if self.nameAdditional is not None else []
        self.nameAdditional = [v if isinstance(v, str) else str(v) for v in self.nameAdditional]

        if self.nameFamily is not None and not isinstance(self.nameFamily, str):
            self.nameFamily = str(self.nameFamily)

        if self.nameGiven is not None and not isinstance(self.nameGiven, str):
            self.nameGiven = str(self.nameGiven)

        if not isinstance(self.nameHonorificPrefix, list):
            self.nameHonorificPrefix = [self.nameHonorificPrefix] if self.nameHonorificPrefix is not None else []
        self.nameHonorificPrefix = [v if isinstance(v, str) else str(v) for v in self.nameHonorificPrefix]

        if not isinstance(self.nameHonorificSuffix, list):
            self.nameHonorificSuffix = [self.nameHonorificSuffix] if self.nameHonorificSuffix is not None else []
        self.nameHonorificSuffix = [v if isinstance(v, str) else str(v) for v in self.nameHonorificSuffix]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class VideoIMAccount(AudioIMAccount):
    """
    Deprecated in favour of nco:imCapabilityVideo.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["VideoIMAccount"]
    class_class_curie: ClassVar[str] = "nco:VideoIMAccount"
    class_name: ClassVar[str] = "VideoIMAccount"
    class_model_uri: ClassVar[URIRef] = NCO.VideoIMAccount

    id: Union[str, VideoIMAccountId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, VideoIMAccountId):
            self.id = VideoIMAccountId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class VoicePhoneNumber(PhoneNumber):
    """
    A telephone number with voice communication capabilities. Class inspired by the TYPE=voice parameter of the TEL
    property defined in RFC 2426 sec. 3.3.1
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["VoicePhoneNumber"]
    class_class_curie: ClassVar[str] = "nco:VoicePhoneNumber"
    class_name: ClassVar[str] = "VoicePhoneNumber"
    class_model_uri: ClassVar[URIRef] = NCO.VoicePhoneNumber

    id: Union[str, VoicePhoneNumberId] = None
    voiceMail: Optional[Union[bool, Bool]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, VoicePhoneNumberId):
            self.id = VoicePhoneNumberId(self.id)

        if self.voiceMail is not None and not isinstance(self.voiceMail, Bool):
            self.voiceMail = Bool(self.voiceMail)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CarPhoneNumber(VoicePhoneNumber):
    """
    A car phone number. Inspired by the (TYPE=car) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["CarPhoneNumber"]
    class_class_curie: ClassVar[str] = "nco:CarPhoneNumber"
    class_name: ClassVar[str] = "CarPhoneNumber"
    class_model_uri: ClassVar[URIRef] = NCO.CarPhoneNumber

    id: Union[str, CarPhoneNumberId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, CarPhoneNumberId):
            self.id = CarPhoneNumberId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class IsdnNumber(VoicePhoneNumber):
    """
    An ISDN phone number. Inspired by the (TYPE=isdn) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["IsdnNumber"]
    class_class_curie: ClassVar[str] = "nco:IsdnNumber"
    class_name: ClassVar[str] = "IsdnNumber"
    class_model_uri: ClassVar[URIRef] = NCO.IsdnNumber

    id: Union[str, IsdnNumberId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, IsdnNumberId):
            self.id = IsdnNumberId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PcsNumber(VoicePhoneNumber):
    """
    Personal Communication Services Number. A class inspired by the TYPE=pcs parameter of the TEL property defined in
    RFC 2426 sec. 3.3.1
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["PcsNumber"]
    class_class_curie: ClassVar[str] = "nco:PcsNumber"
    class_name: ClassVar[str] = "PcsNumber"
    class_model_uri: ClassVar[URIRef] = NCO.PcsNumber

    id: Union[str, PcsNumberId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, PcsNumberId):
            self.id = PcsNumberId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class VideoTelephoneNumber(VoicePhoneNumber):
    """
    A Video telephone number. A class inspired by the TYPE=video parameter of the TEL property defined in RFC 2426
    sec. 3.3.1
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NCO["VideoTelephoneNumber"]
    class_class_curie: ClassVar[str] = "nco:VideoTelephoneNumber"
    class_name: ClassVar[str] = "VideoTelephoneNumber"
    class_model_uri: ClassVar[URIRef] = NCO.VideoTelephoneNumber

    id: Union[str, VideoTelephoneNumberId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, VideoTelephoneNumberId):
            self.id = VideoTelephoneNumberId(self.id)

        super().__post_init__(**kwargs)


# Enumerations
class GenderEnum(EnumDefinitionImpl):
    """
    Individuals of the class Gender.
    """
    female = PermissibleValue(
        text="female",
        title="female",
        description="A Female",
        meaning=NCO["female"])
    male = PermissibleValue(
        text="male",
        title="male",
        description="A Male",
        meaning=NCO["male"])

    _defn = EnumDefinition(
        name="GenderEnum",
        description="Individuals of the class Gender.",
    )

class IMCapabilityEnum(EnumDefinitionImpl):
    """
    Individuals of the class IMCapability.
    """
    imCapabilityAudio = PermissibleValue(
        text="imCapabilityAudio",
        description="The source gives no description.",
        meaning=NCO["imCapabilityAudio"])
    imCapabilityText = PermissibleValue(
        text="imCapabilityText",
        description="The source gives no description.",
        meaning=NCO["imCapabilityText"])
    imCapabilityVideo = PermissibleValue(
        text="imCapabilityVideo",
        description="The source gives no description.",
        meaning=NCO["imCapabilityVideo"])

    _defn = EnumDefinition(
        name="IMCapabilityEnum",
        description="Individuals of the class IMCapability.",
    )

class IMStatusTypeEnum(EnumDefinitionImpl):
    """
    Individuals of the class IMStatusType.
    """
    IMStatusTypeAvailable = PermissibleValue(
        text="IMStatusTypeAvailable",
        title="available",
        description="The source gives no description.",
        meaning=NCO["IMStatusTypeAvailable"])
    IMStatusTypeAway = PermissibleValue(
        text="IMStatusTypeAway",
        title="away",
        description="The source gives no description.",
        meaning=NCO["IMStatusTypeAway"])
    IMStatusTypeBusy = PermissibleValue(
        text="IMStatusTypeBusy",
        title="busy",
        description="The source gives no description.",
        meaning=NCO["IMStatusTypeBusy"])
    IMStatusTypeExtendedAway = PermissibleValue(
        text="IMStatusTypeExtendedAway",
        title="extended away",
        description="The source gives no description.",
        meaning=NCO["IMStatusTypeExtendedAway"])
    IMStatusTypeHidden = PermissibleValue(
        text="IMStatusTypeHidden",
        title="hidden",
        description="The source gives no description.",
        meaning=NCO["IMStatusTypeHidden"])
    IMStatusTypeOffline = PermissibleValue(
        text="IMStatusTypeOffline",
        title="offline",
        description="The source gives no description.",
        meaning=NCO["IMStatusTypeOffline"])
    IMStatusTypeUnknown = PermissibleValue(
        text="IMStatusTypeUnknown",
        title="unknown",
        description="The source gives no description.",
        meaning=NCO["IMStatusTypeUnknown"])

    _defn = EnumDefinition(
        name="IMStatusTypeEnum",
        description="Individuals of the class IMStatusType.",
    )

# Slots
class slots:
    pass

slots.addressLocation = Slot(uri=NCO.addressLocation, name="addressLocation", curie=NCO.curie('addressLocation'),
                   model_uri=NCO.addressLocation, domain=PostalAddress, range=Optional[Union[str, ResourceId]])

slots.belongsToGroup = Slot(uri=NCO.belongsToGroup, name="belongsToGroup", curie=NCO.curie('belongsToGroup'),
                   model_uri=NCO.belongsToGroup, domain=Contact, range=Optional[Union[Union[str, ContactGroupId], list[Union[str, ContactGroupId]]]])

slots.birthDate = Slot(uri=NCO.birthDate, name="birthDate", curie=NCO.curie('birthDate'),
                   model_uri=NCO.birthDate, domain=Contact, range=Optional[Union[str, XSDDate]])

slots.blogUrl = Slot(uri=NCO.blogUrl, name="blogUrl", curie=NCO.curie('blogUrl'),
                   model_uri=NCO.blogUrl, domain=Role, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.contactGroupName = Slot(uri=NCO.contactGroupName, name="contactGroupName", curie=NCO.curie('contactGroupName'),
                   model_uri=NCO.contactGroupName, domain=ContactGroup, range=Optional[str])

slots.contactMediumComment = Slot(uri=NCO.contactMediumComment, name="contactMediumComment", curie=NCO.curie('contactMediumComment'),
                   model_uri=NCO.contactMediumComment, domain=ContactMedium, range=Optional[Union[str, list[str]]])

slots.contactUID = Slot(uri=NCO.contactUID, name="contactUID", curie=NCO.curie('contactUID'),
                   model_uri=NCO.contactUID, domain=Contact, range=Optional[str])

slots.containsContact = Slot(uri=NCO.containsContact, name="containsContact", curie=NCO.curie('containsContact'),
                   model_uri=NCO.containsContact, domain=ContactList, range=Optional[Union[Union[str, ContactListDataObjectId], list[Union[str, ContactListDataObjectId]]]])

slots.contributor = Slot(uri=NCO.contributor, name="contributor", curie=NCO.curie('contributor'),
                   model_uri=NCO.contributor, domain=None, range=Optional[Union[Union[str, ContactId], list[Union[str, ContactId]]]])

slots.country = Slot(uri=NCO.country, name="country", curie=NCO.curie('country'),
                   model_uri=NCO.country, domain=PostalAddress, range=Optional[str])

slots.creator = Slot(uri=NCO.creator, name="creator", curie=NCO.curie('creator'),
                   model_uri=NCO.creator, domain=None, range=Optional[Union[Union[str, ContactId], list[Union[str, ContactId]]]])

slots.department = Slot(uri=NCO.department, name="department", curie=NCO.curie('department'),
                   model_uri=NCO.department, domain=Affiliation, range=Optional[Union[str, list[str]]])

slots.emailAddress = Slot(uri=NCO.emailAddress, name="emailAddress", curie=NCO.curie('emailAddress'),
                   model_uri=NCO.emailAddress, domain=EmailAddress, range=Optional[str])

slots.end = Slot(uri=NCO.end, name="end", curie=NCO.curie('end'),
                   model_uri=NCO.end, domain=Role, range=Optional[Union[str, XSDDateTime]])

slots.extendedAddress = Slot(uri=NCO.extendedAddress, name="extendedAddress", curie=NCO.curie('extendedAddress'),
                   model_uri=NCO.extendedAddress, domain=PostalAddress, range=Optional[str])

slots.foafUrl = Slot(uri=NCO.foafUrl, name="foafUrl", curie=NCO.curie('foafUrl'),
                   model_uri=NCO.foafUrl, domain=Role, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.fullname = Slot(uri=NCO.fullname, name="fullname", curie=NCO.curie('fullname'),
                   model_uri=NCO.fullname, domain=Contact, range=Optional[str])

slots.gender = Slot(uri=NCO.gender, name="gender", curie=NCO.curie('gender'),
                   model_uri=NCO.gender, domain=PersonContact, range=Optional[Union[str, GenderId]])

slots.hasAffiliation = Slot(uri=NCO.hasAffiliation, name="hasAffiliation", curie=NCO.curie('hasAffiliation'),
                   model_uri=NCO.hasAffiliation, domain=PersonContact, range=Optional[Union[Union[str, AffiliationId], list[Union[str, AffiliationId]]]])

slots.hasContactMedium = Slot(uri=NCO.hasContactMedium, name="hasContactMedium", curie=NCO.curie('hasContactMedium'),
                   model_uri=NCO.hasContactMedium, domain=Role, range=Optional[Union[Union[str, ContactMediumId], list[Union[str, ContactMediumId]]]])

slots.hasEmailAddress = Slot(uri=NCO.hasEmailAddress, name="hasEmailAddress", curie=NCO.curie('hasEmailAddress'),
                   model_uri=NCO.hasEmailAddress, domain=Role, range=Optional[Union[Union[str, EmailAddressId], list[Union[str, EmailAddressId]]]])

slots.hasIMAccount = Slot(uri=NCO.hasIMAccount, name="hasIMAccount", curie=NCO.curie('hasIMAccount'),
                   model_uri=NCO.hasIMAccount, domain=Role, range=Optional[Union[Union[str, IMAccountId], list[Union[str, IMAccountId]]]])

slots.hasIMCapability = Slot(uri=NCO.hasIMCapability, name="hasIMCapability", curie=NCO.curie('hasIMCapability'),
                   model_uri=NCO.hasIMCapability, domain=IMAccount, range=Optional[Union[Union[str, IMCapabilityId], list[Union[str, IMCapabilityId]]]])

slots.hasLocation = Slot(uri=NCO.hasLocation, name="hasLocation", curie=NCO.curie('hasLocation'),
                   model_uri=NCO.hasLocation, domain=Contact, range=Optional[Union[str, ResourceId]])

slots.hasPhoneNumber = Slot(uri=NCO.hasPhoneNumber, name="hasPhoneNumber", curie=NCO.curie('hasPhoneNumber'),
                   model_uri=NCO.hasPhoneNumber, domain=Role, range=Optional[Union[Union[str, PhoneNumberId], list[Union[str, PhoneNumberId]]]])

slots.hasPostalAddress = Slot(uri=NCO.hasPostalAddress, name="hasPostalAddress", curie=NCO.curie('hasPostalAddress'),
                   model_uri=NCO.hasPostalAddress, domain=Role, range=Optional[Union[Union[str, PostalAddressId], list[Union[str, PostalAddressId]]]])

slots.hobby = Slot(uri=NCO.hobby, name="hobby", curie=NCO.curie('hobby'),
                   model_uri=NCO.hobby, domain=PersonContact, range=Optional[Union[str, list[str]]])

slots.imAccountType = Slot(uri=NCO.imAccountType, name="imAccountType", curie=NCO.curie('imAccountType'),
                   model_uri=NCO.imAccountType, domain=IMAccount, range=Optional[str])

slots.imID = Slot(uri=NCO.imID, name="imID", curie=NCO.curie('imID'),
                   model_uri=NCO.imID, domain=IMAccount, range=Optional[Union[str, list[str]]])

slots.imNickname = Slot(uri=NCO.imNickname, name="imNickname", curie=NCO.curie('imNickname'),
                   model_uri=NCO.imNickname, domain=IMAccount, range=Optional[Union[str, list[str]]])

slots.imStatus = Slot(uri=NCO.imStatus, name="imStatus", curie=NCO.curie('imStatus'),
                   model_uri=NCO.imStatus, domain=IMAccount, range=Optional[str])

slots.imStatusMessage = Slot(uri=NCO.imStatusMessage, name="imStatusMessage", curie=NCO.curie('imStatusMessage'),
                   model_uri=NCO.imStatusMessage, domain=IMAccount, range=Optional[str])

slots.imStatusType = Slot(uri=NCO.imStatusType, name="imStatusType", curie=NCO.curie('imStatusType'),
                   model_uri=NCO.imStatusType, domain=IMAccount, range=Optional[Union[str, IMStatusTypeId]])

slots.isAccessedBy = Slot(uri=NCO.isAccessedBy, name="isAccessedBy", curie=NCO.curie('isAccessedBy'),
                   model_uri=NCO.isAccessedBy, domain=IMAccount, range=Optional[Union[Union[str, IMAccountId], list[Union[str, IMAccountId]]]])

slots.isBlocked = Slot(uri=NCO.isBlocked, name="isBlocked", curie=NCO.curie('isBlocked'),
                   model_uri=NCO.isBlocked, domain=IMAccount, range=Optional[Union[bool, Bool]])

slots.key = Slot(uri=NCO.key, name="key", curie=NCO.curie('key'),
                   model_uri=NCO.key, domain=Contact, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.locality = Slot(uri=NCO.locality, name="locality", curie=NCO.curie('locality'),
                   model_uri=NCO.locality, domain=PostalAddress, range=Optional[str])

slots.logo = Slot(uri=NCO.logo, name="logo", curie=NCO.curie('logo'),
                   model_uri=NCO.logo, domain=OrganizationContact, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.nameAdditional = Slot(uri=NCO.nameAdditional, name="nameAdditional", curie=NCO.curie('nameAdditional'),
                   model_uri=NCO.nameAdditional, domain=PersonContact, range=Optional[Union[str, list[str]]])

slots.nameFamily = Slot(uri=NCO.nameFamily, name="nameFamily", curie=NCO.curie('nameFamily'),
                   model_uri=NCO.nameFamily, domain=PersonContact, range=Optional[str])

slots.nameGiven = Slot(uri=NCO.nameGiven, name="nameGiven", curie=NCO.curie('nameGiven'),
                   model_uri=NCO.nameGiven, domain=PersonContact, range=Optional[str])

slots.nameHonorificPrefix = Slot(uri=NCO.nameHonorificPrefix, name="nameHonorificPrefix", curie=NCO.curie('nameHonorificPrefix'),
                   model_uri=NCO.nameHonorificPrefix, domain=PersonContact, range=Optional[Union[str, list[str]]])

slots.nameHonorificSuffix = Slot(uri=NCO.nameHonorificSuffix, name="nameHonorificSuffix", curie=NCO.curie('nameHonorificSuffix'),
                   model_uri=NCO.nameHonorificSuffix, domain=PersonContact, range=Optional[Union[str, list[str]]])

slots.nickname = Slot(uri=NCO.nickname, name="nickname", curie=NCO.curie('nickname'),
                   model_uri=NCO.nickname, domain=Contact, range=Optional[Union[str, list[str]]])

slots.note = Slot(uri=NCO.note, name="note", curie=NCO.curie('note'),
                   model_uri=NCO.note, domain=Contact, range=Optional[Union[str, list[str]]])

slots.org = Slot(uri=NCO.org, name="org", curie=NCO.curie('org'),
                   model_uri=NCO.org, domain=Affiliation, range=Optional[Union[str, OrganizationContactId]])

slots.phoneNumber = Slot(uri=NCO.phoneNumber, name="phoneNumber", curie=NCO.curie('phoneNumber'),
                   model_uri=NCO.phoneNumber, domain=PhoneNumber, range=Optional[str])

slots.photo = Slot(uri=NCO.photo, name="photo", curie=NCO.curie('photo'),
                   model_uri=NCO.photo, domain=Contact, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.pobox = Slot(uri=NCO.pobox, name="pobox", curie=NCO.curie('pobox'),
                   model_uri=NCO.pobox, domain=PostalAddress, range=Optional[str])

slots.postalcode = Slot(uri=NCO.postalcode, name="postalcode", curie=NCO.curie('postalcode'),
                   model_uri=NCO.postalcode, domain=PostalAddress, range=Optional[str])

slots.publisher = Slot(uri=NCO.publisher, name="publisher", curie=NCO.curie('publisher'),
                   model_uri=NCO.publisher, domain=None, range=Optional[Union[Union[str, ContactId], list[Union[str, ContactId]]]])

slots.publishesPresenceTo = Slot(uri=NCO.publishesPresenceTo, name="publishesPresenceTo", curie=NCO.curie('publishesPresenceTo'),
                   model_uri=NCO.publishesPresenceTo, domain=IMAccount, range=Optional[Union[Union[str, IMAccountId], list[Union[str, IMAccountId]]]])

slots.region = Slot(uri=NCO.region, name="region", curie=NCO.curie('region'),
                   model_uri=NCO.region, domain=PostalAddress, range=Optional[str])

slots.representative = Slot(uri=NCO.representative, name="representative", curie=NCO.curie('representative'),
                   model_uri=NCO.representative, domain=Contact, range=Optional[Union[Union[str, ContactId], list[Union[str, ContactId]]]])

slots.requestedPresenceSubscriptionTo = Slot(uri=NCO.requestedPresenceSubscriptionTo, name="requestedPresenceSubscriptionTo", curie=NCO.curie('requestedPresenceSubscriptionTo'),
                   model_uri=NCO.requestedPresenceSubscriptionTo, domain=IMAccount, range=Optional[Union[Union[str, IMAccountId], list[Union[str, IMAccountId]]]])

slots.role = Slot(uri=NCO.role, name="role", curie=NCO.curie('role'),
                   model_uri=NCO.role, domain=Affiliation, range=Optional[Union[str, list[str]]])

slots.sound = Slot(uri=NCO.sound, name="sound", curie=NCO.curie('sound'),
                   model_uri=NCO.sound, domain=Contact, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.start = Slot(uri=NCO.start, name="start", curie=NCO.curie('start'),
                   model_uri=NCO.start, domain=Role, range=Optional[Union[str, XSDDateTime]])

slots.streetAddress = Slot(uri=NCO.streetAddress, name="streetAddress", curie=NCO.curie('streetAddress'),
                   model_uri=NCO.streetAddress, domain=PostalAddress, range=Optional[str])

slots.title = Slot(uri=NCO.title, name="title", curie=NCO.curie('title'),
                   model_uri=NCO.title, domain=Affiliation, range=Optional[str])

slots.url = Slot(uri=NCO.url, name="url", curie=NCO.curie('url'),
                   model_uri=NCO.url, domain=Role, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.voiceMail = Slot(uri=NCO.voiceMail, name="voiceMail", curie=NCO.curie('voiceMail'),
                   model_uri=NCO.voiceMail, domain=VoicePhoneNumber, range=Optional[Union[bool, Bool]])

slots.websiteUrl = Slot(uri=NCO.websiteUrl, name="websiteUrl", curie=NCO.curie('websiteUrl'),
                   model_uri=NCO.websiteUrl, domain=Role, range=Optional[Union[Union[str, ResourceId], list[Union[str, ResourceId]]]])

slots.id = Slot(uri=BASE.id, name="id", curie=BASE.curie('id'),
                   model_uri=NCO.id, domain=None, range=URIRef)

