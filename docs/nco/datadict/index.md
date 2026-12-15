
# NCO


**metamodel version:** 1.12.0

**version:** 0.1.0


The NCO vocabulary, adapted from its upstream source.


## Diagram Legend


An ERD line runs from the class that owns a slot to the class that is the range of the slot. The label is the slot name. The owner end is always exactly one. The shape at the range end shows the cardinality of the slot.

| Cardinality | Shape at the range end | Meaning | Slot |
| --- | --- | --- | --- |
| 1..1 | ![two bars](images/erd_legend_exactly_one.svg#only-light)![two bars](images/erd_legend_exactly_one_dark.svg#only-dark) | Exactly one | Required |
| 0..1 | ![circle and bar](images/erd_legend_zero_or_one.svg#only-light)![circle and bar](images/erd_legend_zero_or_one_dark.svg#only-dark) | Zero or one | Optional |
| 1..\* | ![crow's foot and bar](images/erd_legend_one_or_more.svg#only-light)![crow's foot and bar](images/erd_legend_one_or_more_dark.svg#only-dark) | One or more | Required, multivalued |
| 0..\* | ![crow's foot and circle](images/erd_legend_zero_or_more.svg#only-light)![crow's foot and circle](images/erd_legend_zero_or_more_dark.svg#only-dark) | Zero or more | Optional, multivalued |


A many-to-many link appears as two one-to-many lines that meet at an association class. In the class diagram, a solid line with a hollow triangle joins a parent class to a class that inherits from it (`is_a`). A dashed arrow joins a class to a mixin that it uses. In the diagram of a class section, the class itself has a yellow fill.

![class_diagram_legend](images/class_diagram_legend.svg#only-light)![class_diagram_legend_dark](images/class_diagram_legend_dark.svg#only-dark)

## Class Diagram

![class_diagram](images/class_diagram.svg#only-light)![class_diagram_dark](images/class_diagram_dark.svg#only-dark)

## ERD Diagram

![erd_diagram](images/erd_diagram.svg#only-light)![erd_diagram_dark](images/erd_diagram_dark.svg#only-dark)

## Sources

| Section | Schema | Classes | Enums |
| --- | --- | --- | --- |
| [Semantic Desktop base](#semantic-desktop-base) | `https://w3id.org/semanticdesktop/base` | 1 | 0 |
| [NCO vocabulary](#nco-vocabulary) | `https://w3id.org/semanticdesktop/nco` | 32 | 3 |

## Semantic Desktop base

Schema `https://w3id.org/semanticdesktop/base`

The root of the class hierarchy that every vocabulary module imports.

| Name | Kind | Description |
| --- | --- | --- |
| [Resource](#resource) | Class | Anything that has an identifier; the root of every module. |

### Resource

Anything that has an identifier; the root of every module.

URI: [rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource)

![class_resource_erd](images/class_resource_erd.svg#only-light)![class_resource_erd_dark](images/class_resource_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Children

 * [ContactGroup](#contactgroup) - A group of Contacts. Could be used to express a group in an addressbook or on a contact list of an IM application. One contact can belong to many groups.
 * [ContactList](#contactlist) - A contact list, this class represents an addressbook or a contact list of an IM application. Contacts inside a contact list can belong to contact groups.
 * [ContactListDataObject](#contactlistdataobject) - An entity occuring on a contact list (usually interpreted as an nco:Contact)
 * [ContactMedium](#contactmedium) - A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter should be attached to nco:Affiliation or nco:OrganizationContact.
 * [Gender](#gender) - Gender. Instances of this class may include male and female.
 * [IMCapability](#imcapability) - Capabilities of a cetain IMAccount.
 * [IMStatusType](#imstatustype) - The status type of an IMAccount. Based on the Connection_Presence_Type enumeration of the Telepathy project: http://telepathy.freedesktop.org/spec/Connection_Interface_Simple_Presence.html#Enum:Connection_Presence_Type
 * [Role](#role) - A role played by a contact. Contacts that denote people, can have many roles (e.g. see the hasAffiliation property and Affiliation class). Contacts that denote Organizations or other Agents usually have one role.  Each role can introduce additional contact media.

#### Referenced by:

 *  **[PostalAddress](#postaladdress)** : addressLocation  <sub>0..1</sub> 
 *  **[Role](#role)** : blogUrl  <sub>0..\*</sub> 
 *  **[Role](#role)** : foafUrl  <sub>0..\*</sub> 
 *  **[Contact](#contact)** : hasLocation  <sub>0..1</sub> 
 *  **[Contact](#contact)** : key  <sub>0..\*</sub> 
 *  **[OrganizationContact](#organizationcontact)** : logo  <sub>0..\*</sub> 
 *  **[Contact](#contact)** : photo  <sub>0..\*</sub> 
 *  **[Contact](#contact)** : sound  <sub>0..\*</sub> 
 *  **[Role](#role)** : url  <sub>0..\*</sub> 
 *  **[Role](#role)** : websiteUrl  <sub>0..\*</sub> 




## NCO vocabulary

Schema `https://w3id.org/semanticdesktop/nco`

The NCO vocabulary, adapted from its upstream source.

| Name | Kind | Description |
| --- | --- | --- |
| [Affiliation](#affiliation) | Class | Aggregates three properties defined in RFC2426. Originally all three were attached directly to a person. One person could have only one title and one role within one organization. This class is intended to lift this limitation. |
| [AudioIMAccount](#audioimaccount) | Class | Deprecated in favour of nco:imCapabilityAudio. |
| [BbsNumber](#bbsnumber) | Class | A Bulletin Board System (BBS) phone number. Inspired by the (TYPE=bbsl) parameter of the TEL property as defined in RFC 2426 sec 3.3.1. |
| [CarPhoneNumber](#carphonenumber) | Class | A car phone number. Inspired by the (TYPE=car) parameter of the TEL property as defined in RFC 2426 sec 3.3.1. |
| [CellPhoneNumber](#cellphonenumber) | Class | A cellular phone number. Inspired by the (TYPE=cell) parameter of the TEL property as defined in RFC 2426 sec 3.3.1. Usually a cellular phone can accept voice calls as well as textual messages (SMS), therefore this class has two superclasses. |
| [Contact](#contact) | Class | A Contact. A piece of data that can provide means to identify or communicate with an entity. |
| [ContactGroup](#contactgroup) | Class | A group of Contacts. Could be used to express a group in an addressbook or on a contact list of an IM application. One contact can belong to many groups. |
| [ContactList](#contactlist) | Class | A contact list, this class represents an addressbook or a contact list of an IM application. Contacts inside a contact list can belong to contact groups. |
| [ContactListDataObject](#contactlistdataobject) | Class | An entity occuring on a contact list (usually interpreted as an nco:Contact) |
| [ContactMedium](#contactmedium) | Class | A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter should be attached to nco:Affiliation or nco:OrganizationContact. |
| [DomesticDeliveryAddress](#domesticdeliveryaddress) | Class | Domestic Delivery Addresse. Class inspired by TYPE=dom parameter of the ADR property defined in RFC 2426 sec. 3.2.1 |
| [EmailAddress](#emailaddress) | Class | An email address. The recommended best practice is to use mailto: uris for instances of this class. |
| [FaxNumber](#faxnumber) | Class | A fax number. Inspired by the (TYPE=fax) parameter of the TEL property as defined in RFC 2426 sec 3.3.1. |
| [Gender](#gender) | Class | Gender. Instances of this class may include male and female. |
| [IMAccount](#imaccount) | Class | An account in an Instant Messaging system. |
| [IMCapability](#imcapability) | Class | Capabilities of a cetain IMAccount. |
| [IMStatusType](#imstatustype) | Class | The status type of an IMAccount. Based on the Connection_Presence_Type enumeration of the Telepathy project: http://telepathy.freedesktop.org/spec/Connection_Interface_Simple_Presence.html#Enum:Connection_Presence_Type |
| [InternationalDeliveryAddress](#internationaldeliveryaddress) | Class | International Delivery Addresse. Class inspired by TYPE=intl parameter of the ADR property defined in RFC 2426 sec. 3.2.1 |
| [IsdnNumber](#isdnnumber) | Class | An ISDN phone number. Inspired by the (TYPE=isdn) parameter of the TEL property as defined in RFC 2426 sec 3.3.1. |
| [MessagingNumber](#messagingnumber) | Class | A number that can accept textual messages. |
| [ModemNumber](#modemnumber) | Class | A modem phone number. Inspired by the (TYPE=modem) parameter of the TEL property as defined in RFC 2426 sec 3.3.1. |
| [OrganizationContact](#organizationcontact) | Class | A Contact that denotes on Organization. |
| [PagerNumber](#pagernumber) | Class | A pager phone number. Inspired by the (TYPE=pager) parameter of the TEL property as defined in RFC 2426 sec 3.3.1. |
| [ParcelDeliveryAddress](#parceldeliveryaddress) | Class | Parcel Delivery Addresse. Class inspired by TYPE=parcel parameter of the ADR property defined in RFC 2426 sec. 3.2.1 |
| [PcsNumber](#pcsnumber) | Class | Personal Communication Services Number. A class inspired by the TYPE=pcs parameter of the TEL property defined in RFC 2426 sec. 3.3.1 |
| [PersonContact](#personcontact) | Class | A Contact that denotes a Person. A person can have multiple Affiliations. |
| [PhoneNumber](#phonenumber) | Class | A telephone number. |
| [PostalAddress](#postaladdress) | Class | A postal address. A class aggregating the various parts of a value for the 'ADR' property as defined in RFC 2426 Sec. 3.2.1. |
| [Role](#role) | Class | A role played by a contact. Contacts that denote people, can have many roles (e.g. see the hasAffiliation property and Affiliation class). Contacts that denote Organizations or other Agents usually have one role. Each role can introduce additional contact media. |
| [VideoIMAccount](#videoimaccount) | Class | Deprecated in favour of nco:imCapabilityVideo. |
| [VideoTelephoneNumber](#videotelephonenumber) | Class | A Video telephone number. A class inspired by the TYPE=video parameter of the TEL property defined in RFC 2426 sec. 3.3.1 |
| [VoicePhoneNumber](#voicephonenumber) | Class | A telephone number with voice communication capabilities. Class inspired by the TYPE=voice parameter of the TEL property defined in RFC 2426 sec. 3.3.1 |
| [GenderEnum](#genderenum) | Enum | Individuals of the class Gender. |
| [IMCapabilityEnum](#imcapabilityenum) | Enum | Individuals of the class IMCapability. |
| [IMStatusTypeEnum](#imstatustypeenum) | Enum | Individuals of the class IMStatusType. |
![section_nco_vocabulary_erd](images/section_nco_vocabulary_erd.svg#only-light)![section_nco_vocabulary_erd_dark](images/section_nco_vocabulary_erd_dark.svg#only-dark)

### Affiliation

Aggregates three properties defined in RFC2426. Originally all three were attached directly to a person. One person could have only one title and one role within one organization. This class is intended to lift this limitation.

URI: [nco:Affiliation](https://w3id.org/semanticdesktop/nco#Affiliation)

Exact mappings: [legacy_nco:Affiliation](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#Affiliation)

![class_affiliation_erd](images/class_affiliation_erd.svg#only-light)![class_affiliation_erd_dark](images/class_affiliation_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[department](#slot-department)** | <sub>0..\*</sub> | string | Department. The organizational unit within the organization. |
| **[org](#slot-org)** | <sub>0..1</sub> | [OrganizationContact](#organizationcontact) | Name of an organization or a unit within an organization the object represented by a Contact is associated with. An equivalent of the 'ORG' property defined in RFC 2426 Sec. 3.5.5 |
| **[role](#slot-role)** | <sub>0..\*</sub> | string | Role an object represented by this contact represents in the organization. This might include 'Programmer', 'Manager', 'Sales Representative'. Be careful to avoid confusion with the title property. An equivalent of the 'ROLE' property as defined in RFC 2426. Sec. 3.5.2. Note the difference between nco:Role class and nco:role property. |
| **[title](#slot-title)** | <sub>0..1</sub> | string | The official title the object represented by this contact in an organization. E.g. 'CEO', 'Director, Research and Development', 'Junior Software Developer/Analyst' etc. An equivalent of the 'TITLE' property defined in RFC 2426 Sec. 3.5.1 |
| **Inherited from:&nbsp;[Role](#role)** |  |  |  |
| **[blogUrl](#slot-blogurl)** | <sub>0..\*</sub> | [Resource](#resource) | A Blog url. |
| **[end](#slot-end)** | <sub>0..1</sub> | datetime | End datetime for the role, such as: the datetime of leaving a project or organization, datetime of ending employment, datetime of divorce. If absent or set to a date in the future, the role is currently active. |
| **[foafUrl](#slot-foafurl)** | <sub>0..\*</sub> | [Resource](#resource) | The URL of the FOAF file. |
| **[hasContactMedium](#slot-hascontactmedium)** | <sub>0..\*</sub> | [ContactMedium](#contactmedium) | A superProperty for all properties linking a Contact to an instance of a contact medium. |
| **[hasEmailAddress](#slot-hasemailaddress)** | <sub>0..\*</sub> | [EmailAddress](#emailaddress) | An address for electronic mail communication with the object specified by this contact. An equivalent of the 'EMAIL' property as defined in RFC 2426 Sec. 3.3.1. |
| **[hasIMAccount](#slot-hasimaccount)** | <sub>0..\*</sub> | [IMAccount](#imaccount) | Indicates that an Instant Messaging account owned by an entity represented by this contact. |
| **[hasPhoneNumber](#slot-hasphonenumber)** | <sub>0..\*</sub> | [PhoneNumber](#phonenumber) | A number for telephony communication with the object represented by this Contact. An equivalent of the 'TEL' property defined in RFC 2426 Sec. 3.3.1 |
| **[hasPostalAddress](#slot-haspostaladdress)** | <sub>0..\*</sub> | [PostalAddress](#postaladdress) | The default Address for a Contact. An equivalent of the 'ADR' property as defined in RFC 2426 Sec. 3.2.1. |
| **[start](#slot-start)** | <sub>0..1</sub> | datetime | Start datetime for the role, such as: the datetime of joining a project or organization, datetime of starting employment, datetime of marriage |
| **[url](#slot-url)** | <sub>0..\*</sub> | [Resource](#resource) | A uniform resource locator associated with the given role of a Contact. Inspired by the 'URL' property defined in RFC 2426 Sec. 3.6.8. |
| **[websiteUrl](#slot-websiteurl)** | <sub>0..\*</sub> | [Resource](#resource) | A url of a website. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Role](#role) - A role played by a contact. Contacts that denote people, can have many roles (e.g. see the hasAffiliation property and Affiliation class). Contacts that denote Organizations or other Agents usually have one role.  Each role can introduce additional contact media. ([nco:Role](https://w3id.org/semanticdesktop/nco#Role))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[PersonContact](#personcontact)** : hasAffiliation  <sub>0..\*</sub> 




### ~~AudioIMAccount~~ _(deprecated)_ { #audioimaccount }

Deprecated in favour of nco:imCapabilityAudio.

URI: [nco:AudioIMAccount](https://w3id.org/semanticdesktop/nco#AudioIMAccount)

Exact mappings: [legacy_nco:AudioIMAccount](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#AudioIMAccount)

![class_audioimaccount_erd](images/class_audioimaccount_erd.svg#only-light)![class_audioimaccount_erd_dark](images/class_audioimaccount_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[IMAccount](#imaccount)** |  |  |  |
| **[hasIMCapability](#slot-hasimcapability)** | <sub>0..\*</sub> | [IMCapability](#imcapability) | Indicates that an IMAccount has a certain capability. |
| **[imAccountType](#slot-imaccounttype)** | <sub>0..1</sub> | string | Type of the IM account. This may be the name of the service that provides the IM functionality. Examples might include Jabber, ICQ, MSN etc |
| **[imID](#slot-imid)** | <sub>0..\*</sub> | string | Identifier of the IM account. Examples of such identifier might include ICQ UINs, Jabber IDs, Skype names etc. |
| **[imNickname](#slot-imnickname)** | <sub>0..\*</sub> | string | A nickname attached to a particular IM Account. |
| **[imStatus](#slot-imstatus)** | <sub>0..1</sub> | string | Current status of the given IM account. When this property is set, the nco:imStatusType should also always be set. Applications should attempt to parse this property to determine the presence, only falling back to the nco:imStatusType property in the case that this property's value is unrecognised. Values for this property may include 'available', 'offline', 'busy' etc. The exact choice of them is unspecified, although it is recommended to follow the guidance of the Telepathy project when choosing a string identifier http://telepathy.freedesktop.org/spec/Connection_Interface_Simple_Presence.html#description |
| **[imStatusMessage](#slot-imstatusmessage)** | <sub>0..1</sub> | string | A feature common in most IM systems. A message left by the user for all his/her contacts to see. |
| **[imStatusType](#slot-imstatustype)** | <sub>0..1</sub> | [IMStatusType](#imstatustype) | Current status type of the given IM account. When this property is set, the nco:imStatus property should also always be set. Applications should attempt to parse the nco:imStatus property to determine the presence, only falling back to this property in the case that the nco:imStatus property's value is unrecognised. |
| **[isAccessedBy](#slot-isaccessedby)** | <sub>0..\*</sub> | [IMAccount](#imaccount) | Indicates the local IMAccount by which this IMAccount is accessed. This does not imply membership of a contact list. |
| **[isBlocked](#slot-isblocked)** | <sub>0..1</sub> | boolean | Indicates that this IMAccount has been blocked. |
| **[publishesPresenceTo](#slot-publishespresenceto)** | <sub>0..\*</sub> | [IMAccount](#imaccount) | Indicates that this IMAccount publishes its presence information to the other IMAccount. |
| **[requestedPresenceSubscriptionTo](#slot-requestedpresencesubscriptionto)** | <sub>0..\*</sub> | [IMAccount](#imaccount) | Indicates that this IMAccount has requested a subscription to the presence information of the other IMAccount. |
| **Inherited from:&nbsp;[ContactMedium](#contactmedium)** |  |  |  |
| **[contactMediumComment](#slot-contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [IMAccount](#imaccount) - An account in an Instant Messaging system. ([nco:IMAccount](https://w3id.org/semanticdesktop/nco#IMAccount))
     * [ContactMedium](#contactmedium) - A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter should be attached to nco:Affiliation or nco:OrganizationContact. ([nco:ContactMedium](https://w3id.org/semanticdesktop/nco#ContactMedium))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [VideoIMAccount](#videoimaccount) - Deprecated in favour of nco:imCapabilityVideo.




### BbsNumber

A Bulletin Board System (BBS) phone number. Inspired by the (TYPE=bbsl) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.

URI: [nco:BbsNumber](https://w3id.org/semanticdesktop/nco#BbsNumber)

Exact mappings: [legacy_nco:BbsNumber](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#BbsNumber)


#### Local class diagram

![class_bbsnumber_local](images/class_bbsnumber_local.svg#only-light)![class_bbsnumber_local_dark](images/class_bbsnumber_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[PhoneNumber](#phonenumber)** |  |  |  |
| **[phoneNumber](#slot-phonenumber)** | <sub>0..1</sub> | string | The source gives no description. |
| **Inherited from:&nbsp;[ContactMedium](#contactmedium)** |  |  |  |
| **[contactMediumComment](#slot-contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [ModemNumber](#modemnumber) - A modem phone number. Inspired by the (TYPE=modem) parameter of the TEL property as defined in RFC 2426 sec  3.3.1. ([nco:ModemNumber](https://w3id.org/semanticdesktop/nco#ModemNumber))
     * [PhoneNumber](#phonenumber) - A telephone number. ([nco:PhoneNumber](https://w3id.org/semanticdesktop/nco#PhoneNumber))
         * [ContactMedium](#contactmedium) - A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter should be attached to nco:Affiliation or nco:OrganizationContact. ([nco:ContactMedium](https://w3id.org/semanticdesktop/nco#ContactMedium))
             * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### CarPhoneNumber

A car phone number. Inspired by the (TYPE=car) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.

URI: [nco:CarPhoneNumber](https://w3id.org/semanticdesktop/nco#CarPhoneNumber)

Exact mappings: [legacy_nco:CarPhoneNumber](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#CarPhoneNumber)


#### Local class diagram

![class_carphonenumber_local](images/class_carphonenumber_local.svg#only-light)![class_carphonenumber_local_dark](images/class_carphonenumber_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[VoicePhoneNumber](#voicephonenumber)** |  |  |  |
| **[voiceMail](#slot-voicemail)** | <sub>0..1</sub> | boolean | Indicates if the given number accepts voice mail. (e.g. there is an answering machine). Inspired by TYPE=msg parameter of the TEL property defined in RFC 2426 sec. 3.3.1 |
| **Inherited from:&nbsp;[PhoneNumber](#phonenumber)** |  |  |  |
| **[phoneNumber](#slot-phonenumber)** | <sub>0..1</sub> | string | The source gives no description. |
| **Inherited from:&nbsp;[ContactMedium](#contactmedium)** |  |  |  |
| **[contactMediumComment](#slot-contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [VoicePhoneNumber](#voicephonenumber) - A telephone number with voice communication capabilities. Class inspired by the TYPE=voice parameter of the TEL property defined in RFC 2426 sec. 3.3.1 ([nco:VoicePhoneNumber](https://w3id.org/semanticdesktop/nco#VoicePhoneNumber))
     * [PhoneNumber](#phonenumber) - A telephone number. ([nco:PhoneNumber](https://w3id.org/semanticdesktop/nco#PhoneNumber))
         * [ContactMedium](#contactmedium) - A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter should be attached to nco:Affiliation or nco:OrganizationContact. ([nco:ContactMedium](https://w3id.org/semanticdesktop/nco#ContactMedium))
             * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### CellPhoneNumber

A cellular phone number. Inspired by the (TYPE=cell) parameter of the TEL property as defined in RFC 2426 sec  3.3.1. Usually a cellular phone can accept voice calls as well as textual messages (SMS), therefore this class has two superclasses.

URI: [nco:CellPhoneNumber](https://w3id.org/semanticdesktop/nco#CellPhoneNumber)

Exact mappings: [legacy_nco:CellPhoneNumber](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#CellPhoneNumber)


#### Local class diagram

![class_cellphonenumber_local](images/class_cellphonenumber_local.svg#only-light)![class_cellphonenumber_local_dark](images/class_cellphonenumber_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[VoicePhoneNumber](#voicephonenumber)** |  |  |  |
| **[voiceMail](#slot-voicemail)** | <sub>0..1</sub> | boolean | Indicates if the given number accepts voice mail. (e.g. there is an answering machine). Inspired by TYPE=msg parameter of the TEL property defined in RFC 2426 sec. 3.3.1 |
| **Inherited from:&nbsp;[PhoneNumber](#phonenumber)** |  |  |  |
| **[phoneNumber](#slot-phonenumber)** | <sub>0..1</sub> | string | The source gives no description. |
| **Inherited from:&nbsp;[ContactMedium](#contactmedium)** |  |  |  |
| **[contactMediumComment](#slot-contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [MessagingNumber](#messagingnumber) - A number that can accept textual messages. ([nco:MessagingNumber](https://w3id.org/semanticdesktop/nco#MessagingNumber))
     * [PhoneNumber](#phonenumber) - A telephone number. ([nco:PhoneNumber](https://w3id.org/semanticdesktop/nco#PhoneNumber))
         * [ContactMedium](#contactmedium) - A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter should be attached to nco:Affiliation or nco:OrganizationContact. ([nco:ContactMedium](https://w3id.org/semanticdesktop/nco#ContactMedium))
             * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Uses

 *  mixin: [VoicePhoneNumber](#voicephonenumber) - A telephone number with voice communication capabilities. Class inspired by the TYPE=voice parameter of the TEL property defined in RFC 2426 sec. 3.3.1




### Contact

A Contact. A piece of data that can provide means to identify or communicate with an entity.

URI: [nco:Contact](https://w3id.org/semanticdesktop/nco#Contact)

Exact mappings: [legacy_nco:Contact](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#Contact)

Broad mappings: [https://w3id.org/semanticdesktop/nao#Party](https://w3id.org/semanticdesktop/nao#Party), [https://w3id.org/semanticdesktop/nie#InformationElement](https://w3id.org/semanticdesktop/nie#InformationElement)

![class_contact_erd](images/class_contact_erd.svg#only-light)![class_contact_erd_dark](images/class_contact_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[belongsToGroup](#slot-belongstogroup)** | <sub>0..\*</sub> | [ContactGroup](#contactgroup) | Links a Contact with a ContactGroup it belongs to. |
| **[birthDate](#slot-birthdate)** | <sub>0..1</sub> | date | Birth date of the object represented by this Contact. An equivalent of the 'BDAY' property as defined in RFC 2426 Sec. 3.1.5. |
| **[contactUID](#slot-contactuid)** | <sub>0..1</sub> | string | A value that represents a globally unique identifier corresponding to the individual or resource associated with the Contact. An equivalent of the 'UID' property defined in RFC 2426 Sec. 3.6.7 |
| **[fullname](#slot-fullname)** | <sub>0..1</sub> | string | To specify the formatted text corresponding to the name of the object the Contact represents. An equivalent of the FN property as defined in RFC 2426 Sec. 3.1.1. |
| **[hasLocation](#slot-haslocation)** | <sub>0..1</sub> | [Resource](#resource) | Geographical location of the contact. Inspired by the 'GEO' property specified in RFC 2426 Sec. 3.4.2 |
| **[key](#slot-key)** | <sub>0..\*</sub> | [Resource](#resource) | An encryption key attached to a contact. Inspired by the KEY property defined in RFC 2426 sec. 3.7.2 |
| **[nickname](#slot-nickname)** | <sub>0..\*</sub> | string | A nickname of the Object represented by this Contact. This is an equivalent of the 'NICKNAME' property as defined in RFC 2426 Sec. 3.1.3. |
| **[note](#slot-note)** | <sub>0..\*</sub> | string | A note about the object represented by this Contact. An equivalent for the 'NOTE' property defined in RFC 2426 Sec. 3.6.2 |
| **[photo](#slot-photo)** | <sub>0..\*</sub> | [Resource](#resource) | Photograph attached to a Contact. The DataObject referred to by this property is usually interpreted as an nfo:Image. Inspired by the PHOTO property defined in RFC 2426 sec. 3.1.4 |
| **[representative](#slot-representative)** | <sub>0..\*</sub> | [Contact](#contact) | An object that represent an object represented by this Contact. Usually this property is used to link a Contact to an organization, to a contact to the representative of this organization the user directly interacts with. An equivalent for the 'AGENT' property defined in RFC 2426 Sec. 3.5.4 |
| **[sound](#slot-sound)** | <sub>0..\*</sub> | [Resource](#resource) | Sound clip attached to a Contact. The DataObject referred to by this property is usually interpreted as an nfo:Audio. Inspired by the SOUND property defined in RFC 2425 sec. 3.6.6. |
| **Inherited from:&nbsp;[Role](#role)** |  |  |  |
| **[blogUrl](#slot-blogurl)** | <sub>0..\*</sub> | [Resource](#resource) | A Blog url. |
| **[end](#slot-end)** | <sub>0..1</sub> | datetime | End datetime for the role, such as: the datetime of leaving a project or organization, datetime of ending employment, datetime of divorce. If absent or set to a date in the future, the role is currently active. |
| **[foafUrl](#slot-foafurl)** | <sub>0..\*</sub> | [Resource](#resource) | The URL of the FOAF file. |
| **[hasContactMedium](#slot-hascontactmedium)** | <sub>0..\*</sub> | [ContactMedium](#contactmedium) | A superProperty for all properties linking a Contact to an instance of a contact medium. |
| **[hasEmailAddress](#slot-hasemailaddress)** | <sub>0..\*</sub> | [EmailAddress](#emailaddress) | An address for electronic mail communication with the object specified by this contact. An equivalent of the 'EMAIL' property as defined in RFC 2426 Sec. 3.3.1. |
| **[hasIMAccount](#slot-hasimaccount)** | <sub>0..\*</sub> | [IMAccount](#imaccount) | Indicates that an Instant Messaging account owned by an entity represented by this contact. |
| **[hasPhoneNumber](#slot-hasphonenumber)** | <sub>0..\*</sub> | [PhoneNumber](#phonenumber) | A number for telephony communication with the object represented by this Contact. An equivalent of the 'TEL' property defined in RFC 2426 Sec. 3.3.1 |
| **[hasPostalAddress](#slot-haspostaladdress)** | <sub>0..\*</sub> | [PostalAddress](#postaladdress) | The default Address for a Contact. An equivalent of the 'ADR' property as defined in RFC 2426 Sec. 3.2.1. |
| **[start](#slot-start)** | <sub>0..1</sub> | datetime | Start datetime for the role, such as: the datetime of joining a project or organization, datetime of starting employment, datetime of marriage |
| **[url](#slot-url)** | <sub>0..\*</sub> | [Resource](#resource) | A uniform resource locator associated with the given role of a Contact. Inspired by the 'URL' property defined in RFC 2426 Sec. 3.6.8. |
| **[websiteUrl](#slot-websiteurl)** | <sub>0..\*</sub> | [Resource](#resource) | A url of a website. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Role](#role) - A role played by a contact. Contacts that denote people, can have many roles (e.g. see the hasAffiliation property and Affiliation class). Contacts that denote Organizations or other Agents usually have one role.  Each role can introduce additional contact media. ([nco:Role](https://w3id.org/semanticdesktop/nco#Role))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [OrganizationContact](#organizationcontact) - A Contact that denotes on Organization.
 * [PersonContact](#personcontact) - A Contact that denotes a Person. A person can have multiple Affiliations.

#### Referenced by:

 *  **[Contact](#contact)** : representative  <sub>0..\*</sub> 




### ContactGroup

A group of Contacts. Could be used to express a group in an addressbook or on a contact list of an IM application. One contact can belong to many groups.

URI: [nco:ContactGroup](https://w3id.org/semanticdesktop/nco#ContactGroup)

Exact mappings: [legacy_nco:ContactGroup](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#ContactGroup)

Broad mappings: [https://w3id.org/semanticdesktop/nie#InformationElement](https://w3id.org/semanticdesktop/nie#InformationElement)

![class_contactgroup_erd](images/class_contactgroup_erd.svg#only-light)![class_contactgroup_erd_dark](images/class_contactgroup_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[contactGroupName](#slot-contactgroupname)** | <sub>0..1</sub> | string | The name of the contact group. This property was NOT defined in the VCARD standard. See documentation of the 'ContactGroup' class for details |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[Contact](#contact)** : belongsToGroup  <sub>0..\*</sub> 




### ContactList

A contact list, this class represents an addressbook or a contact list of an IM application. Contacts inside a contact list can belong to contact groups.

URI: [nco:ContactList](https://w3id.org/semanticdesktop/nco#ContactList)

Exact mappings: [legacy_nco:ContactList](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#ContactList)

Broad mappings: [https://w3id.org/semanticdesktop/nie#InformationElement](https://w3id.org/semanticdesktop/nie#InformationElement)

![class_contactlist_erd](images/class_contactlist_erd.svg#only-light)![class_contactlist_erd_dark](images/class_contactlist_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[containsContact](#slot-containscontact)** | <sub>0..\*</sub> | [ContactListDataObject](#contactlistdataobject) | A property used to group contacts into contact groups. This property was NOT defined in the VCARD standard. See documentation for the 'ContactList' class for details |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### ContactListDataObject

An entity occuring on a contact list (usually interpreted as an nco:Contact)

URI: [nco:ContactListDataObject](https://w3id.org/semanticdesktop/nco#ContactListDataObject)

Exact mappings: [legacy_nco:ContactListDataObject](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#ContactListDataObject)

Broad mappings: [https://w3id.org/semanticdesktop/nie#DataObject](https://w3id.org/semanticdesktop/nie#DataObject)

![class_contactlistdataobject_erd](images/class_contactlistdataobject_erd.svg#only-light)![class_contactlistdataobject_erd_dark](images/class_contactlistdataobject_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[ContactList](#contactlist)** : containsContact  <sub>0..\*</sub> 




### ContactMedium

A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter should be attached to nco:Affiliation or nco:OrganizationContact.

URI: [nco:ContactMedium](https://w3id.org/semanticdesktop/nco#ContactMedium)

Exact mappings: [legacy_nco:ContactMedium](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#ContactMedium)

![class_contactmedium_erd](images/class_contactmedium_erd.svg#only-light)![class_contactmedium_erd_dark](images/class_contactmedium_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[contactMediumComment](#slot-contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [EmailAddress](#emailaddress) - An email address. The recommended best practice is to use mailto: uris for instances of this class.
 * [IMAccount](#imaccount) - An account in an Instant Messaging system.
 * [PhoneNumber](#phonenumber) - A telephone number.
 * [PostalAddress](#postaladdress) - A postal address. A class aggregating the various parts of a value for the 'ADR' property as defined in RFC 2426 Sec. 3.2.1.

#### Referenced by:

 *  **[Role](#role)** : hasContactMedium  <sub>0..\*</sub> 




### DomesticDeliveryAddress

Domestic Delivery Addresse. Class inspired by TYPE=dom parameter of the ADR property defined in RFC 2426 sec. 3.2.1

URI: [nco:DomesticDeliveryAddress](https://w3id.org/semanticdesktop/nco#DomesticDeliveryAddress)

Exact mappings: [legacy_nco:DomesticDeliveryAddress](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#DomesticDeliveryAddress)

![class_domesticdeliveryaddress_erd](images/class_domesticdeliveryaddress_erd.svg#only-light)![class_domesticdeliveryaddress_erd_dark](images/class_domesticdeliveryaddress_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[PostalAddress](#postaladdress)** |  |  |  |
| **[addressLocation](#slot-addresslocation)** | <sub>0..1</sub> | [Resource](#resource) | The geographical location of a postal address. |
| **[country](#slot-country)** | <sub>0..1</sub> | string | A part of an address specyfing the country. Inspired by the seventh part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[extendedAddress](#slot-extendedaddress)** | <sub>0..1</sub> | string | An extended part of an address. This field might be used to express parts of an address that aren't include in the name of the Contact but also aren't part of the actual location. Usually the streed address and following fields are enough for a postal letter to arrive. Examples may include ('University of California Campus building 45', 'Sears Tower 34th floor' etc.) Inspired by the second part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[locality](#slot-locality)** | <sub>0..1</sub> | string | Locality or City. Inspired by the fourth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[pobox](#slot-pobox)** | <sub>0..1</sub> | string | Post office box. This is the first part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[postalcode](#slot-postalcode)** | <sub>0..1</sub> | string | Postal Code. Inspired by the sixth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[region](#slot-region)** | <sub>0..1</sub> | string | Region. Inspired by the fifth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[streetAddress](#slot-streetaddress)** | <sub>0..1</sub> | string | The streed address. Inspired by the third part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **Inherited from:&nbsp;[ContactMedium](#contactmedium)** |  |  |  |
| **[contactMediumComment](#slot-contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [PostalAddress](#postaladdress) - A postal address. A class aggregating the various parts of a value for the 'ADR' property as defined in RFC 2426 Sec. 3.2.1. ([nco:PostalAddress](https://w3id.org/semanticdesktop/nco#PostalAddress))
     * [ContactMedium](#contactmedium) - A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter should be attached to nco:Affiliation or nco:OrganizationContact. ([nco:ContactMedium](https://w3id.org/semanticdesktop/nco#ContactMedium))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### EmailAddress

An email address. The recommended best practice is to use mailto: uris for instances of this class.

URI: [nco:EmailAddress](https://w3id.org/semanticdesktop/nco#EmailAddress)

Exact mappings: [legacy_nco:EmailAddress](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#EmailAddress)

![class_emailaddress_erd](images/class_emailaddress_erd.svg#only-light)![class_emailaddress_erd_dark](images/class_emailaddress_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[emailAddress](#slot-emailaddress)** | <sub>0..1</sub> | string | The source gives no description. |
| **Inherited from:&nbsp;[ContactMedium](#contactmedium)** |  |  |  |
| **[contactMediumComment](#slot-contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [ContactMedium](#contactmedium) - A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter should be attached to nco:Affiliation or nco:OrganizationContact. ([nco:ContactMedium](https://w3id.org/semanticdesktop/nco#ContactMedium))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[Role](#role)** : hasEmailAddress  <sub>0..\*</sub> 




### FaxNumber

A fax number. Inspired by the (TYPE=fax) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.

URI: [nco:FaxNumber](https://w3id.org/semanticdesktop/nco#FaxNumber)

Exact mappings: [legacy_nco:FaxNumber](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#FaxNumber)


#### Local class diagram

![class_faxnumber_local](images/class_faxnumber_local.svg#only-light)![class_faxnumber_local_dark](images/class_faxnumber_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[PhoneNumber](#phonenumber)** |  |  |  |
| **[phoneNumber](#slot-phonenumber)** | <sub>0..1</sub> | string | The source gives no description. |
| **Inherited from:&nbsp;[ContactMedium](#contactmedium)** |  |  |  |
| **[contactMediumComment](#slot-contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [PhoneNumber](#phonenumber) - A telephone number. ([nco:PhoneNumber](https://w3id.org/semanticdesktop/nco#PhoneNumber))
     * [ContactMedium](#contactmedium) - A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter should be attached to nco:Affiliation or nco:OrganizationContact. ([nco:ContactMedium](https://w3id.org/semanticdesktop/nco#ContactMedium))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### Gender

Gender. Instances of this class may include male and female.

URI: [nco:Gender](https://w3id.org/semanticdesktop/nco#Gender)

Exact mappings: [legacy_nco:Gender](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#Gender)

![class_gender_erd](images/class_gender_erd.svg#only-light)![class_gender_erd_dark](images/class_gender_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[PersonContact](#personcontact)** : gender  <sub>0..1</sub> 




### IMAccount

An account in an Instant Messaging system.

URI: [nco:IMAccount](https://w3id.org/semanticdesktop/nco#IMAccount)

Exact mappings: [legacy_nco:IMAccount](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#IMAccount)

![class_imaccount_erd](images/class_imaccount_erd.svg#only-light)![class_imaccount_erd_dark](images/class_imaccount_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[hasIMCapability](#slot-hasimcapability)** | <sub>0..\*</sub> | [IMCapability](#imcapability) | Indicates that an IMAccount has a certain capability. |
| **[imAccountType](#slot-imaccounttype)** | <sub>0..1</sub> | string | Type of the IM account. This may be the name of the service that provides the IM functionality. Examples might include Jabber, ICQ, MSN etc |
| **[imID](#slot-imid)** | <sub>0..\*</sub> | string | Identifier of the IM account. Examples of such identifier might include ICQ UINs, Jabber IDs, Skype names etc. |
| **[imNickname](#slot-imnickname)** | <sub>0..\*</sub> | string | A nickname attached to a particular IM Account. |
| **[imStatus](#slot-imstatus)** | <sub>0..1</sub> | string | Current status of the given IM account. When this property is set, the nco:imStatusType should also always be set. Applications should attempt to parse this property to determine the presence, only falling back to the nco:imStatusType property in the case that this property's value is unrecognised. Values for this property may include 'available', 'offline', 'busy' etc. The exact choice of them is unspecified, although it is recommended to follow the guidance of the Telepathy project when choosing a string identifier http://telepathy.freedesktop.org/spec/Connection_Interface_Simple_Presence.html#description |
| **[imStatusMessage](#slot-imstatusmessage)** | <sub>0..1</sub> | string | A feature common in most IM systems. A message left by the user for all his/her contacts to see. |
| **[imStatusType](#slot-imstatustype)** | <sub>0..1</sub> | [IMStatusType](#imstatustype) | Current status type of the given IM account. When this property is set, the nco:imStatus property should also always be set. Applications should attempt to parse the nco:imStatus property to determine the presence, only falling back to this property in the case that the nco:imStatus property's value is unrecognised. |
| **[isAccessedBy](#slot-isaccessedby)** | <sub>0..\*</sub> | [IMAccount](#imaccount) | Indicates the local IMAccount by which this IMAccount is accessed. This does not imply membership of a contact list. |
| **[isBlocked](#slot-isblocked)** | <sub>0..1</sub> | boolean | Indicates that this IMAccount has been blocked. |
| **[publishesPresenceTo](#slot-publishespresenceto)** | <sub>0..\*</sub> | [IMAccount](#imaccount) | Indicates that this IMAccount publishes its presence information to the other IMAccount. |
| **[requestedPresenceSubscriptionTo](#slot-requestedpresencesubscriptionto)** | <sub>0..\*</sub> | [IMAccount](#imaccount) | Indicates that this IMAccount has requested a subscription to the presence information of the other IMAccount. |
| **Inherited from:&nbsp;[ContactMedium](#contactmedium)** |  |  |  |
| **[contactMediumComment](#slot-contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [ContactMedium](#contactmedium) - A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter should be attached to nco:Affiliation or nco:OrganizationContact. ([nco:ContactMedium](https://w3id.org/semanticdesktop/nco#ContactMedium))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [AudioIMAccount](#audioimaccount) - Deprecated in favour of nco:imCapabilityAudio.

#### Referenced by:

 *  **[Role](#role)** : hasIMAccount  <sub>0..\*</sub> 
 *  **[IMAccount](#imaccount)** : isAccessedBy  <sub>0..\*</sub> 
 *  **[IMAccount](#imaccount)** : publishesPresenceTo  <sub>0..\*</sub> 
 *  **[IMAccount](#imaccount)** : requestedPresenceSubscriptionTo  <sub>0..\*</sub> 




### IMCapability

Capabilities of a cetain IMAccount.

URI: [nco:IMCapability](https://w3id.org/semanticdesktop/nco#IMCapability)

Exact mappings: [legacy_nco:IMCapability](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#IMCapability)

![class_imcapability_erd](images/class_imcapability_erd.svg#only-light)![class_imcapability_erd_dark](images/class_imcapability_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[IMAccount](#imaccount)** : hasIMCapability  <sub>0..\*</sub> 




### IMStatusType

The status type of an IMAccount. Based on the Connection_Presence_Type enumeration of the Telepathy project: http://telepathy.freedesktop.org/spec/Connection_Interface_Simple_Presence.html#Enum:Connection_Presence_Type

URI: [nco:IMStatusType](https://w3id.org/semanticdesktop/nco#IMStatusType)

Exact mappings: [legacy_nco:IMStatusType](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#IMStatusType)

![class_imstatustype_erd](images/class_imstatustype_erd.svg#only-light)![class_imstatustype_erd_dark](images/class_imstatustype_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[IMAccount](#imaccount)** : imStatusType  <sub>0..1</sub> 




### InternationalDeliveryAddress

International Delivery Addresse. Class inspired by TYPE=intl parameter of the ADR property defined in RFC 2426 sec. 3.2.1

URI: [nco:InternationalDeliveryAddress](https://w3id.org/semanticdesktop/nco#InternationalDeliveryAddress)

Exact mappings: [legacy_nco:InternationalDeliveryAddress](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#InternationalDeliveryAddress)

![class_internationaldeliveryaddress_erd](images/class_internationaldeliveryaddress_erd.svg#only-light)![class_internationaldeliveryaddress_erd_dark](images/class_internationaldeliveryaddress_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[PostalAddress](#postaladdress)** |  |  |  |
| **[addressLocation](#slot-addresslocation)** | <sub>0..1</sub> | [Resource](#resource) | The geographical location of a postal address. |
| **[country](#slot-country)** | <sub>0..1</sub> | string | A part of an address specyfing the country. Inspired by the seventh part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[extendedAddress](#slot-extendedaddress)** | <sub>0..1</sub> | string | An extended part of an address. This field might be used to express parts of an address that aren't include in the name of the Contact but also aren't part of the actual location. Usually the streed address and following fields are enough for a postal letter to arrive. Examples may include ('University of California Campus building 45', 'Sears Tower 34th floor' etc.) Inspired by the second part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[locality](#slot-locality)** | <sub>0..1</sub> | string | Locality or City. Inspired by the fourth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[pobox](#slot-pobox)** | <sub>0..1</sub> | string | Post office box. This is the first part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[postalcode](#slot-postalcode)** | <sub>0..1</sub> | string | Postal Code. Inspired by the sixth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[region](#slot-region)** | <sub>0..1</sub> | string | Region. Inspired by the fifth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[streetAddress](#slot-streetaddress)** | <sub>0..1</sub> | string | The streed address. Inspired by the third part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **Inherited from:&nbsp;[ContactMedium](#contactmedium)** |  |  |  |
| **[contactMediumComment](#slot-contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [PostalAddress](#postaladdress) - A postal address. A class aggregating the various parts of a value for the 'ADR' property as defined in RFC 2426 Sec. 3.2.1. ([nco:PostalAddress](https://w3id.org/semanticdesktop/nco#PostalAddress))
     * [ContactMedium](#contactmedium) - A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter should be attached to nco:Affiliation or nco:OrganizationContact. ([nco:ContactMedium](https://w3id.org/semanticdesktop/nco#ContactMedium))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### IsdnNumber

An ISDN phone number. Inspired by the (TYPE=isdn) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.

URI: [nco:IsdnNumber](https://w3id.org/semanticdesktop/nco#IsdnNumber)

Exact mappings: [legacy_nco:IsdnNumber](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#IsdnNumber)


#### Local class diagram

![class_isdnnumber_local](images/class_isdnnumber_local.svg#only-light)![class_isdnnumber_local_dark](images/class_isdnnumber_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[VoicePhoneNumber](#voicephonenumber)** |  |  |  |
| **[voiceMail](#slot-voicemail)** | <sub>0..1</sub> | boolean | Indicates if the given number accepts voice mail. (e.g. there is an answering machine). Inspired by TYPE=msg parameter of the TEL property defined in RFC 2426 sec. 3.3.1 |
| **Inherited from:&nbsp;[PhoneNumber](#phonenumber)** |  |  |  |
| **[phoneNumber](#slot-phonenumber)** | <sub>0..1</sub> | string | The source gives no description. |
| **Inherited from:&nbsp;[ContactMedium](#contactmedium)** |  |  |  |
| **[contactMediumComment](#slot-contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [VoicePhoneNumber](#voicephonenumber) - A telephone number with voice communication capabilities. Class inspired by the TYPE=voice parameter of the TEL property defined in RFC 2426 sec. 3.3.1 ([nco:VoicePhoneNumber](https://w3id.org/semanticdesktop/nco#VoicePhoneNumber))
     * [PhoneNumber](#phonenumber) - A telephone number. ([nco:PhoneNumber](https://w3id.org/semanticdesktop/nco#PhoneNumber))
         * [ContactMedium](#contactmedium) - A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter should be attached to nco:Affiliation or nco:OrganizationContact. ([nco:ContactMedium](https://w3id.org/semanticdesktop/nco#ContactMedium))
             * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### MessagingNumber

A number that can accept textual messages.

URI: [nco:MessagingNumber](https://w3id.org/semanticdesktop/nco#MessagingNumber)

Exact mappings: [legacy_nco:MessagingNumber](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#MessagingNumber)


#### Local class diagram

![class_messagingnumber_local](images/class_messagingnumber_local.svg#only-light)![class_messagingnumber_local_dark](images/class_messagingnumber_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[PhoneNumber](#phonenumber)** |  |  |  |
| **[phoneNumber](#slot-phonenumber)** | <sub>0..1</sub> | string | The source gives no description. |
| **Inherited from:&nbsp;[ContactMedium](#contactmedium)** |  |  |  |
| **[contactMediumComment](#slot-contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [PhoneNumber](#phonenumber) - A telephone number. ([nco:PhoneNumber](https://w3id.org/semanticdesktop/nco#PhoneNumber))
     * [ContactMedium](#contactmedium) - A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter should be attached to nco:Affiliation or nco:OrganizationContact. ([nco:ContactMedium](https://w3id.org/semanticdesktop/nco#ContactMedium))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [CellPhoneNumber](#cellphonenumber) - A cellular phone number. Inspired by the (TYPE=cell) parameter of the TEL property as defined in RFC 2426 sec  3.3.1. Usually a cellular phone can accept voice calls as well as textual messages (SMS), therefore this class has two superclasses.
 * [PagerNumber](#pagernumber) - A pager phone number. Inspired by the (TYPE=pager) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.




### ModemNumber

A modem phone number. Inspired by the (TYPE=modem) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.

URI: [nco:ModemNumber](https://w3id.org/semanticdesktop/nco#ModemNumber)

Exact mappings: [legacy_nco:ModemNumber](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#ModemNumber)


#### Local class diagram

![class_modemnumber_local](images/class_modemnumber_local.svg#only-light)![class_modemnumber_local_dark](images/class_modemnumber_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[PhoneNumber](#phonenumber)** |  |  |  |
| **[phoneNumber](#slot-phonenumber)** | <sub>0..1</sub> | string | The source gives no description. |
| **Inherited from:&nbsp;[ContactMedium](#contactmedium)** |  |  |  |
| **[contactMediumComment](#slot-contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [PhoneNumber](#phonenumber) - A telephone number. ([nco:PhoneNumber](https://w3id.org/semanticdesktop/nco#PhoneNumber))
     * [ContactMedium](#contactmedium) - A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter should be attached to nco:Affiliation or nco:OrganizationContact. ([nco:ContactMedium](https://w3id.org/semanticdesktop/nco#ContactMedium))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [BbsNumber](#bbsnumber) - A Bulletin Board System (BBS) phone number. Inspired by the (TYPE=bbsl) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.




### OrganizationContact

A Contact that denotes on Organization.

URI: [nco:OrganizationContact](https://w3id.org/semanticdesktop/nco#OrganizationContact)

Exact mappings: [legacy_nco:OrganizationContact](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#OrganizationContact)

![class_organizationcontact_erd](images/class_organizationcontact_erd.svg#only-light)![class_organizationcontact_erd_dark](images/class_organizationcontact_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[logo](#slot-logo)** | <sub>0..\*</sub> | [Resource](#resource) | Logo of a company. Inspired by the LOGO property defined in RFC 2426 sec. 3.5.3 |
| **Inherited from:&nbsp;[Contact](#contact)** |  |  |  |
| **[belongsToGroup](#slot-belongstogroup)** | <sub>0..\*</sub> | [ContactGroup](#contactgroup) | Links a Contact with a ContactGroup it belongs to. |
| **[birthDate](#slot-birthdate)** | <sub>0..1</sub> | date | Birth date of the object represented by this Contact. An equivalent of the 'BDAY' property as defined in RFC 2426 Sec. 3.1.5. |
| **[contactUID](#slot-contactuid)** | <sub>0..1</sub> | string | A value that represents a globally unique identifier corresponding to the individual or resource associated with the Contact. An equivalent of the 'UID' property defined in RFC 2426 Sec. 3.6.7 |
| **[fullname](#slot-fullname)** | <sub>0..1</sub> | string | To specify the formatted text corresponding to the name of the object the Contact represents. An equivalent of the FN property as defined in RFC 2426 Sec. 3.1.1. |
| **[hasLocation](#slot-haslocation)** | <sub>0..1</sub> | [Resource](#resource) | Geographical location of the contact. Inspired by the 'GEO' property specified in RFC 2426 Sec. 3.4.2 |
| **[key](#slot-key)** | <sub>0..\*</sub> | [Resource](#resource) | An encryption key attached to a contact. Inspired by the KEY property defined in RFC 2426 sec. 3.7.2 |
| **[nickname](#slot-nickname)** | <sub>0..\*</sub> | string | A nickname of the Object represented by this Contact. This is an equivalent of the 'NICKNAME' property as defined in RFC 2426 Sec. 3.1.3. |
| **[note](#slot-note)** | <sub>0..\*</sub> | string | A note about the object represented by this Contact. An equivalent for the 'NOTE' property defined in RFC 2426 Sec. 3.6.2 |
| **[photo](#slot-photo)** | <sub>0..\*</sub> | [Resource](#resource) | Photograph attached to a Contact. The DataObject referred to by this property is usually interpreted as an nfo:Image. Inspired by the PHOTO property defined in RFC 2426 sec. 3.1.4 |
| **[representative](#slot-representative)** | <sub>0..\*</sub> | [Contact](#contact) | An object that represent an object represented by this Contact. Usually this property is used to link a Contact to an organization, to a contact to the representative of this organization the user directly interacts with. An equivalent for the 'AGENT' property defined in RFC 2426 Sec. 3.5.4 |
| **[sound](#slot-sound)** | <sub>0..\*</sub> | [Resource](#resource) | Sound clip attached to a Contact. The DataObject referred to by this property is usually interpreted as an nfo:Audio. Inspired by the SOUND property defined in RFC 2425 sec. 3.6.6. |
| **Inherited from:&nbsp;[Role](#role)** |  |  |  |
| **[blogUrl](#slot-blogurl)** | <sub>0..\*</sub> | [Resource](#resource) | A Blog url. |
| **[end](#slot-end)** | <sub>0..1</sub> | datetime | End datetime for the role, such as: the datetime of leaving a project or organization, datetime of ending employment, datetime of divorce. If absent or set to a date in the future, the role is currently active. |
| **[foafUrl](#slot-foafurl)** | <sub>0..\*</sub> | [Resource](#resource) | The URL of the FOAF file. |
| **[hasContactMedium](#slot-hascontactmedium)** | <sub>0..\*</sub> | [ContactMedium](#contactmedium) | A superProperty for all properties linking a Contact to an instance of a contact medium. |
| **[hasEmailAddress](#slot-hasemailaddress)** | <sub>0..\*</sub> | [EmailAddress](#emailaddress) | An address for electronic mail communication with the object specified by this contact. An equivalent of the 'EMAIL' property as defined in RFC 2426 Sec. 3.3.1. |
| **[hasIMAccount](#slot-hasimaccount)** | <sub>0..\*</sub> | [IMAccount](#imaccount) | Indicates that an Instant Messaging account owned by an entity represented by this contact. |
| **[hasPhoneNumber](#slot-hasphonenumber)** | <sub>0..\*</sub> | [PhoneNumber](#phonenumber) | A number for telephony communication with the object represented by this Contact. An equivalent of the 'TEL' property defined in RFC 2426 Sec. 3.3.1 |
| **[hasPostalAddress](#slot-haspostaladdress)** | <sub>0..\*</sub> | [PostalAddress](#postaladdress) | The default Address for a Contact. An equivalent of the 'ADR' property as defined in RFC 2426 Sec. 3.2.1. |
| **[start](#slot-start)** | <sub>0..1</sub> | datetime | Start datetime for the role, such as: the datetime of joining a project or organization, datetime of starting employment, datetime of marriage |
| **[url](#slot-url)** | <sub>0..\*</sub> | [Resource](#resource) | A uniform resource locator associated with the given role of a Contact. Inspired by the 'URL' property defined in RFC 2426 Sec. 3.6.8. |
| **[websiteUrl](#slot-websiteurl)** | <sub>0..\*</sub> | [Resource](#resource) | A url of a website. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Contact](#contact) - A Contact. A piece of data that can provide means to identify or communicate with an entity. ([nco:Contact](https://w3id.org/semanticdesktop/nco#Contact))
     * [Role](#role) - A role played by a contact. Contacts that denote people, can have many roles (e.g. see the hasAffiliation property and Affiliation class). Contacts that denote Organizations or other Agents usually have one role.  Each role can introduce additional contact media. ([nco:Role](https://w3id.org/semanticdesktop/nco#Role))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[Affiliation](#affiliation)** : org  <sub>0..1</sub> 




### PagerNumber

A pager phone number. Inspired by the (TYPE=pager) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.

URI: [nco:PagerNumber](https://w3id.org/semanticdesktop/nco#PagerNumber)

Exact mappings: [legacy_nco:PagerNumber](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#PagerNumber)


#### Local class diagram

![class_pagernumber_local](images/class_pagernumber_local.svg#only-light)![class_pagernumber_local_dark](images/class_pagernumber_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[PhoneNumber](#phonenumber)** |  |  |  |
| **[phoneNumber](#slot-phonenumber)** | <sub>0..1</sub> | string | The source gives no description. |
| **Inherited from:&nbsp;[ContactMedium](#contactmedium)** |  |  |  |
| **[contactMediumComment](#slot-contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [MessagingNumber](#messagingnumber) - A number that can accept textual messages. ([nco:MessagingNumber](https://w3id.org/semanticdesktop/nco#MessagingNumber))
     * [PhoneNumber](#phonenumber) - A telephone number. ([nco:PhoneNumber](https://w3id.org/semanticdesktop/nco#PhoneNumber))
         * [ContactMedium](#contactmedium) - A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter should be attached to nco:Affiliation or nco:OrganizationContact. ([nco:ContactMedium](https://w3id.org/semanticdesktop/nco#ContactMedium))
             * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### ParcelDeliveryAddress

Parcel Delivery Addresse. Class inspired by TYPE=parcel parameter of the ADR property defined in RFC 2426 sec. 3.2.1

URI: [nco:ParcelDeliveryAddress](https://w3id.org/semanticdesktop/nco#ParcelDeliveryAddress)

Exact mappings: [legacy_nco:ParcelDeliveryAddress](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#ParcelDeliveryAddress)

![class_parceldeliveryaddress_erd](images/class_parceldeliveryaddress_erd.svg#only-light)![class_parceldeliveryaddress_erd_dark](images/class_parceldeliveryaddress_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[PostalAddress](#postaladdress)** |  |  |  |
| **[addressLocation](#slot-addresslocation)** | <sub>0..1</sub> | [Resource](#resource) | The geographical location of a postal address. |
| **[country](#slot-country)** | <sub>0..1</sub> | string | A part of an address specyfing the country. Inspired by the seventh part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[extendedAddress](#slot-extendedaddress)** | <sub>0..1</sub> | string | An extended part of an address. This field might be used to express parts of an address that aren't include in the name of the Contact but also aren't part of the actual location. Usually the streed address and following fields are enough for a postal letter to arrive. Examples may include ('University of California Campus building 45', 'Sears Tower 34th floor' etc.) Inspired by the second part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[locality](#slot-locality)** | <sub>0..1</sub> | string | Locality or City. Inspired by the fourth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[pobox](#slot-pobox)** | <sub>0..1</sub> | string | Post office box. This is the first part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[postalcode](#slot-postalcode)** | <sub>0..1</sub> | string | Postal Code. Inspired by the sixth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[region](#slot-region)** | <sub>0..1</sub> | string | Region. Inspired by the fifth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[streetAddress](#slot-streetaddress)** | <sub>0..1</sub> | string | The streed address. Inspired by the third part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **Inherited from:&nbsp;[ContactMedium](#contactmedium)** |  |  |  |
| **[contactMediumComment](#slot-contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [PostalAddress](#postaladdress) - A postal address. A class aggregating the various parts of a value for the 'ADR' property as defined in RFC 2426 Sec. 3.2.1. ([nco:PostalAddress](https://w3id.org/semanticdesktop/nco#PostalAddress))
     * [ContactMedium](#contactmedium) - A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter should be attached to nco:Affiliation or nco:OrganizationContact. ([nco:ContactMedium](https://w3id.org/semanticdesktop/nco#ContactMedium))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### PcsNumber

Personal Communication Services Number. A class inspired by the TYPE=pcs parameter of the TEL property defined in RFC 2426 sec. 3.3.1

URI: [nco:PcsNumber](https://w3id.org/semanticdesktop/nco#PcsNumber)

Exact mappings: [legacy_nco:PcsNumber](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#PcsNumber)


#### Local class diagram

![class_pcsnumber_local](images/class_pcsnumber_local.svg#only-light)![class_pcsnumber_local_dark](images/class_pcsnumber_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[VoicePhoneNumber](#voicephonenumber)** |  |  |  |
| **[voiceMail](#slot-voicemail)** | <sub>0..1</sub> | boolean | Indicates if the given number accepts voice mail. (e.g. there is an answering machine). Inspired by TYPE=msg parameter of the TEL property defined in RFC 2426 sec. 3.3.1 |
| **Inherited from:&nbsp;[PhoneNumber](#phonenumber)** |  |  |  |
| **[phoneNumber](#slot-phonenumber)** | <sub>0..1</sub> | string | The source gives no description. |
| **Inherited from:&nbsp;[ContactMedium](#contactmedium)** |  |  |  |
| **[contactMediumComment](#slot-contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [VoicePhoneNumber](#voicephonenumber) - A telephone number with voice communication capabilities. Class inspired by the TYPE=voice parameter of the TEL property defined in RFC 2426 sec. 3.3.1 ([nco:VoicePhoneNumber](https://w3id.org/semanticdesktop/nco#VoicePhoneNumber))
     * [PhoneNumber](#phonenumber) - A telephone number. ([nco:PhoneNumber](https://w3id.org/semanticdesktop/nco#PhoneNumber))
         * [ContactMedium](#contactmedium) - A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter should be attached to nco:Affiliation or nco:OrganizationContact. ([nco:ContactMedium](https://w3id.org/semanticdesktop/nco#ContactMedium))
             * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### PersonContact

A Contact that denotes a Person. A person can have multiple Affiliations.

URI: [nco:PersonContact](https://w3id.org/semanticdesktop/nco#PersonContact)

Exact mappings: [legacy_nco:PersonContact](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#PersonContact)

![class_personcontact_erd](images/class_personcontact_erd.svg#only-light)![class_personcontact_erd_dark](images/class_personcontact_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[gender](#slot-gender)** | <sub>0..1</sub> | [Gender](#gender) | Gender of the given contact. |
| **[hasAffiliation](#slot-hasaffiliation)** | <sub>0..\*</sub> | [Affiliation](#affiliation) | Links a PersonContact with an Affiliation. |
| **[hobby](#slot-hobby)** | <sub>0..\*</sub> | string | A hobby associated with a PersonContact. This property can be used to express hobbies and interests. |
| **[nameAdditional](#slot-nameadditional)** | <sub>0..\*</sub> | string | Additional given name of an object represented by this contact. See documentation for 'nameFamily' property for details. |
| **[nameFamily](#slot-namefamily)** | <sub>0..1</sub> | string | The family name of an Object represented by this Contact. These applies to people that have more than one given name. The 'first' one is considered 'the' given name (see nameGiven) property. All additional ones are considered 'additional' names. The name inherited from parents is the 'family name'. e.g. For Dr. John Phil Paul Stevenson Jr. M.D. A.C.P. we have contact with: honorificPrefix: 'Dr.', nameGiven: 'John', nameAdditional: 'Phil', nameAdditional: 'Paul', nameFamily: 'Stevenson', honorificSuffix: 'Jr.', honorificSuffix: 'M.D.', honorificSuffix: 'A.C.P.'. These properties form an equivalent of the compound 'N' property as defined in RFC 2426 Sec. 3.1.2 |
| **[nameGiven](#slot-namegiven)** | <sub>0..1</sub> | string | The given name for the object represented by this Contact. See documentation for 'nameFamily' property for details. |
| **[nameHonorificPrefix](#slot-namehonorificprefix)** | <sub>0..\*</sub> | string | A prefix for the name of the object represented by this Contact. See documentation for the 'nameFamily' property for details. |
| **[nameHonorificSuffix](#slot-namehonorificsuffix)** | <sub>0..\*</sub> | string | A suffix for the name of the Object represented by the given object. See documentation for the 'nameFamily' for details. |
| **Inherited from:&nbsp;[Contact](#contact)** |  |  |  |
| **[belongsToGroup](#slot-belongstogroup)** | <sub>0..\*</sub> | [ContactGroup](#contactgroup) | Links a Contact with a ContactGroup it belongs to. |
| **[birthDate](#slot-birthdate)** | <sub>0..1</sub> | date | Birth date of the object represented by this Contact. An equivalent of the 'BDAY' property as defined in RFC 2426 Sec. 3.1.5. |
| **[contactUID](#slot-contactuid)** | <sub>0..1</sub> | string | A value that represents a globally unique identifier corresponding to the individual or resource associated with the Contact. An equivalent of the 'UID' property defined in RFC 2426 Sec. 3.6.7 |
| **[fullname](#slot-fullname)** | <sub>0..1</sub> | string | To specify the formatted text corresponding to the name of the object the Contact represents. An equivalent of the FN property as defined in RFC 2426 Sec. 3.1.1. |
| **[hasLocation](#slot-haslocation)** | <sub>0..1</sub> | [Resource](#resource) | Geographical location of the contact. Inspired by the 'GEO' property specified in RFC 2426 Sec. 3.4.2 |
| **[key](#slot-key)** | <sub>0..\*</sub> | [Resource](#resource) | An encryption key attached to a contact. Inspired by the KEY property defined in RFC 2426 sec. 3.7.2 |
| **[nickname](#slot-nickname)** | <sub>0..\*</sub> | string | A nickname of the Object represented by this Contact. This is an equivalent of the 'NICKNAME' property as defined in RFC 2426 Sec. 3.1.3. |
| **[note](#slot-note)** | <sub>0..\*</sub> | string | A note about the object represented by this Contact. An equivalent for the 'NOTE' property defined in RFC 2426 Sec. 3.6.2 |
| **[photo](#slot-photo)** | <sub>0..\*</sub> | [Resource](#resource) | Photograph attached to a Contact. The DataObject referred to by this property is usually interpreted as an nfo:Image. Inspired by the PHOTO property defined in RFC 2426 sec. 3.1.4 |
| **[representative](#slot-representative)** | <sub>0..\*</sub> | [Contact](#contact) | An object that represent an object represented by this Contact. Usually this property is used to link a Contact to an organization, to a contact to the representative of this organization the user directly interacts with. An equivalent for the 'AGENT' property defined in RFC 2426 Sec. 3.5.4 |
| **[sound](#slot-sound)** | <sub>0..\*</sub> | [Resource](#resource) | Sound clip attached to a Contact. The DataObject referred to by this property is usually interpreted as an nfo:Audio. Inspired by the SOUND property defined in RFC 2425 sec. 3.6.6. |
| **Inherited from:&nbsp;[Role](#role)** |  |  |  |
| **[blogUrl](#slot-blogurl)** | <sub>0..\*</sub> | [Resource](#resource) | A Blog url. |
| **[end](#slot-end)** | <sub>0..1</sub> | datetime | End datetime for the role, such as: the datetime of leaving a project or organization, datetime of ending employment, datetime of divorce. If absent or set to a date in the future, the role is currently active. |
| **[foafUrl](#slot-foafurl)** | <sub>0..\*</sub> | [Resource](#resource) | The URL of the FOAF file. |
| **[hasContactMedium](#slot-hascontactmedium)** | <sub>0..\*</sub> | [ContactMedium](#contactmedium) | A superProperty for all properties linking a Contact to an instance of a contact medium. |
| **[hasEmailAddress](#slot-hasemailaddress)** | <sub>0..\*</sub> | [EmailAddress](#emailaddress) | An address for electronic mail communication with the object specified by this contact. An equivalent of the 'EMAIL' property as defined in RFC 2426 Sec. 3.3.1. |
| **[hasIMAccount](#slot-hasimaccount)** | <sub>0..\*</sub> | [IMAccount](#imaccount) | Indicates that an Instant Messaging account owned by an entity represented by this contact. |
| **[hasPhoneNumber](#slot-hasphonenumber)** | <sub>0..\*</sub> | [PhoneNumber](#phonenumber) | A number for telephony communication with the object represented by this Contact. An equivalent of the 'TEL' property defined in RFC 2426 Sec. 3.3.1 |
| **[hasPostalAddress](#slot-haspostaladdress)** | <sub>0..\*</sub> | [PostalAddress](#postaladdress) | The default Address for a Contact. An equivalent of the 'ADR' property as defined in RFC 2426 Sec. 3.2.1. |
| **[start](#slot-start)** | <sub>0..1</sub> | datetime | Start datetime for the role, such as: the datetime of joining a project or organization, datetime of starting employment, datetime of marriage |
| **[url](#slot-url)** | <sub>0..\*</sub> | [Resource](#resource) | A uniform resource locator associated with the given role of a Contact. Inspired by the 'URL' property defined in RFC 2426 Sec. 3.6.8. |
| **[websiteUrl](#slot-websiteurl)** | <sub>0..\*</sub> | [Resource](#resource) | A url of a website. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Contact](#contact) - A Contact. A piece of data that can provide means to identify or communicate with an entity. ([nco:Contact](https://w3id.org/semanticdesktop/nco#Contact))
     * [Role](#role) - A role played by a contact. Contacts that denote people, can have many roles (e.g. see the hasAffiliation property and Affiliation class). Contacts that denote Organizations or other Agents usually have one role.  Each role can introduce additional contact media. ([nco:Role](https://w3id.org/semanticdesktop/nco#Role))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### PhoneNumber

A telephone number.

URI: [nco:PhoneNumber](https://w3id.org/semanticdesktop/nco#PhoneNumber)

Exact mappings: [legacy_nco:PhoneNumber](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#PhoneNumber)

![class_phonenumber_erd](images/class_phonenumber_erd.svg#only-light)![class_phonenumber_erd_dark](images/class_phonenumber_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[phoneNumber](#slot-phonenumber)** | <sub>0..1</sub> | string | The source gives no description. |
| **Inherited from:&nbsp;[ContactMedium](#contactmedium)** |  |  |  |
| **[contactMediumComment](#slot-contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [ContactMedium](#contactmedium) - A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter should be attached to nco:Affiliation or nco:OrganizationContact. ([nco:ContactMedium](https://w3id.org/semanticdesktop/nco#ContactMedium))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [FaxNumber](#faxnumber) - A fax number. Inspired by the (TYPE=fax) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.
 * [MessagingNumber](#messagingnumber) - A number that can accept textual messages.
 * [ModemNumber](#modemnumber) - A modem phone number. Inspired by the (TYPE=modem) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.
 * [VoicePhoneNumber](#voicephonenumber) - A telephone number with voice communication capabilities. Class inspired by the TYPE=voice parameter of the TEL property defined in RFC 2426 sec. 3.3.1

#### Referenced by:

 *  **[Role](#role)** : hasPhoneNumber  <sub>0..\*</sub> 




### PostalAddress

A postal address. A class aggregating the various parts of a value for the 'ADR' property as defined in RFC 2426 Sec. 3.2.1.

URI: [nco:PostalAddress](https://w3id.org/semanticdesktop/nco#PostalAddress)

Exact mappings: [legacy_nco:PostalAddress](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#PostalAddress)

![class_postaladdress_erd](images/class_postaladdress_erd.svg#only-light)![class_postaladdress_erd_dark](images/class_postaladdress_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[addressLocation](#slot-addresslocation)** | <sub>0..1</sub> | [Resource](#resource) | The geographical location of a postal address. |
| **[country](#slot-country)** | <sub>0..1</sub> | string | A part of an address specyfing the country. Inspired by the seventh part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[extendedAddress](#slot-extendedaddress)** | <sub>0..1</sub> | string | An extended part of an address. This field might be used to express parts of an address that aren't include in the name of the Contact but also aren't part of the actual location. Usually the streed address and following fields are enough for a postal letter to arrive. Examples may include ('University of California Campus building 45', 'Sears Tower 34th floor' etc.) Inspired by the second part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[locality](#slot-locality)** | <sub>0..1</sub> | string | Locality or City. Inspired by the fourth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[pobox](#slot-pobox)** | <sub>0..1</sub> | string | Post office box. This is the first part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[postalcode](#slot-postalcode)** | <sub>0..1</sub> | string | Postal Code. Inspired by the sixth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[region](#slot-region)** | <sub>0..1</sub> | string | Region. Inspired by the fifth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[streetAddress](#slot-streetaddress)** | <sub>0..1</sub> | string | The streed address. Inspired by the third part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **Inherited from:&nbsp;[ContactMedium](#contactmedium)** |  |  |  |
| **[contactMediumComment](#slot-contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [ContactMedium](#contactmedium) - A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter should be attached to nco:Affiliation or nco:OrganizationContact. ([nco:ContactMedium](https://w3id.org/semanticdesktop/nco#ContactMedium))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [DomesticDeliveryAddress](#domesticdeliveryaddress) - Domestic Delivery Addresse. Class inspired by TYPE=dom parameter of the ADR property defined in RFC 2426 sec. 3.2.1
 * [InternationalDeliveryAddress](#internationaldeliveryaddress) - International Delivery Addresse. Class inspired by TYPE=intl parameter of the ADR property defined in RFC 2426 sec. 3.2.1
 * [ParcelDeliveryAddress](#parceldeliveryaddress) - Parcel Delivery Addresse. Class inspired by TYPE=parcel parameter of the ADR property defined in RFC 2426 sec. 3.2.1

#### Referenced by:

 *  **[Role](#role)** : hasPostalAddress  <sub>0..\*</sub> 




### Role

A role played by a contact. Contacts that denote people, can have many roles (e.g. see the hasAffiliation property and Affiliation class). Contacts that denote Organizations or other Agents usually have one role.  Each role can introduce additional contact media.

URI: [nco:Role](https://w3id.org/semanticdesktop/nco#Role)

Exact mappings: [legacy_nco:Role](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#Role)

![class_role_erd](images/class_role_erd.svg#only-light)![class_role_erd_dark](images/class_role_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[blogUrl](#slot-blogurl)** | <sub>0..\*</sub> | [Resource](#resource) | A Blog url. |
| **[end](#slot-end)** | <sub>0..1</sub> | datetime | End datetime for the role, such as: the datetime of leaving a project or organization, datetime of ending employment, datetime of divorce. If absent or set to a date in the future, the role is currently active. |
| **[foafUrl](#slot-foafurl)** | <sub>0..\*</sub> | [Resource](#resource) | The URL of the FOAF file. |
| **[hasContactMedium](#slot-hascontactmedium)** | <sub>0..\*</sub> | [ContactMedium](#contactmedium) | A superProperty for all properties linking a Contact to an instance of a contact medium. |
| **[hasEmailAddress](#slot-hasemailaddress)** | <sub>0..\*</sub> | [EmailAddress](#emailaddress) | An address for electronic mail communication with the object specified by this contact. An equivalent of the 'EMAIL' property as defined in RFC 2426 Sec. 3.3.1. |
| **[hasIMAccount](#slot-hasimaccount)** | <sub>0..\*</sub> | [IMAccount](#imaccount) | Indicates that an Instant Messaging account owned by an entity represented by this contact. |
| **[hasPhoneNumber](#slot-hasphonenumber)** | <sub>0..\*</sub> | [PhoneNumber](#phonenumber) | A number for telephony communication with the object represented by this Contact. An equivalent of the 'TEL' property defined in RFC 2426 Sec. 3.3.1 |
| **[hasPostalAddress](#slot-haspostaladdress)** | <sub>0..\*</sub> | [PostalAddress](#postaladdress) | The default Address for a Contact. An equivalent of the 'ADR' property as defined in RFC 2426 Sec. 3.2.1. |
| **[start](#slot-start)** | <sub>0..1</sub> | datetime | Start datetime for the role, such as: the datetime of joining a project or organization, datetime of starting employment, datetime of marriage |
| **[url](#slot-url)** | <sub>0..\*</sub> | [Resource](#resource) | A uniform resource locator associated with the given role of a Contact. Inspired by the 'URL' property defined in RFC 2426 Sec. 3.6.8. |
| **[websiteUrl](#slot-websiteurl)** | <sub>0..\*</sub> | [Resource](#resource) | A url of a website. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [Affiliation](#affiliation) - Aggregates three properties defined in RFC2426. Originally all three were attached directly to a person. One person could have only one title and one role within one organization. This class is intended to lift this limitation.
 * [Contact](#contact) - A Contact. A piece of data that can provide means to identify or communicate with an entity.




### ~~VideoIMAccount~~ _(deprecated)_ { #videoimaccount }

Deprecated in favour of nco:imCapabilityVideo.

URI: [nco:VideoIMAccount](https://w3id.org/semanticdesktop/nco#VideoIMAccount)

Exact mappings: [legacy_nco:VideoIMAccount](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#VideoIMAccount)

![class_videoimaccount_erd](images/class_videoimaccount_erd.svg#only-light)![class_videoimaccount_erd_dark](images/class_videoimaccount_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[IMAccount](#imaccount)** |  |  |  |
| **[hasIMCapability](#slot-hasimcapability)** | <sub>0..\*</sub> | [IMCapability](#imcapability) | Indicates that an IMAccount has a certain capability. |
| **[imAccountType](#slot-imaccounttype)** | <sub>0..1</sub> | string | Type of the IM account. This may be the name of the service that provides the IM functionality. Examples might include Jabber, ICQ, MSN etc |
| **[imID](#slot-imid)** | <sub>0..\*</sub> | string | Identifier of the IM account. Examples of such identifier might include ICQ UINs, Jabber IDs, Skype names etc. |
| **[imNickname](#slot-imnickname)** | <sub>0..\*</sub> | string | A nickname attached to a particular IM Account. |
| **[imStatus](#slot-imstatus)** | <sub>0..1</sub> | string | Current status of the given IM account. When this property is set, the nco:imStatusType should also always be set. Applications should attempt to parse this property to determine the presence, only falling back to the nco:imStatusType property in the case that this property's value is unrecognised. Values for this property may include 'available', 'offline', 'busy' etc. The exact choice of them is unspecified, although it is recommended to follow the guidance of the Telepathy project when choosing a string identifier http://telepathy.freedesktop.org/spec/Connection_Interface_Simple_Presence.html#description |
| **[imStatusMessage](#slot-imstatusmessage)** | <sub>0..1</sub> | string | A feature common in most IM systems. A message left by the user for all his/her contacts to see. |
| **[imStatusType](#slot-imstatustype)** | <sub>0..1</sub> | [IMStatusType](#imstatustype) | Current status type of the given IM account. When this property is set, the nco:imStatus property should also always be set. Applications should attempt to parse the nco:imStatus property to determine the presence, only falling back to this property in the case that the nco:imStatus property's value is unrecognised. |
| **[isAccessedBy](#slot-isaccessedby)** | <sub>0..\*</sub> | [IMAccount](#imaccount) | Indicates the local IMAccount by which this IMAccount is accessed. This does not imply membership of a contact list. |
| **[isBlocked](#slot-isblocked)** | <sub>0..1</sub> | boolean | Indicates that this IMAccount has been blocked. |
| **[publishesPresenceTo](#slot-publishespresenceto)** | <sub>0..\*</sub> | [IMAccount](#imaccount) | Indicates that this IMAccount publishes its presence information to the other IMAccount. |
| **[requestedPresenceSubscriptionTo](#slot-requestedpresencesubscriptionto)** | <sub>0..\*</sub> | [IMAccount](#imaccount) | Indicates that this IMAccount has requested a subscription to the presence information of the other IMAccount. |
| **Inherited from:&nbsp;[ContactMedium](#contactmedium)** |  |  |  |
| **[contactMediumComment](#slot-contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [AudioIMAccount](#audioimaccount) - Deprecated in favour of nco:imCapabilityAudio. ([nco:AudioIMAccount](https://w3id.org/semanticdesktop/nco#AudioIMAccount))
     * [IMAccount](#imaccount) - An account in an Instant Messaging system. ([nco:IMAccount](https://w3id.org/semanticdesktop/nco#IMAccount))
         * [ContactMedium](#contactmedium) - A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter should be attached to nco:Affiliation or nco:OrganizationContact. ([nco:ContactMedium](https://w3id.org/semanticdesktop/nco#ContactMedium))
             * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### VideoTelephoneNumber

A Video telephone number. A class inspired by the TYPE=video parameter of the TEL property defined in RFC 2426 sec. 3.3.1

URI: [nco:VideoTelephoneNumber](https://w3id.org/semanticdesktop/nco#VideoTelephoneNumber)

Exact mappings: [legacy_nco:VideoTelephoneNumber](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#VideoTelephoneNumber)


#### Local class diagram

![class_videotelephonenumber_local](images/class_videotelephonenumber_local.svg#only-light)![class_videotelephonenumber_local_dark](images/class_videotelephonenumber_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[VoicePhoneNumber](#voicephonenumber)** |  |  |  |
| **[voiceMail](#slot-voicemail)** | <sub>0..1</sub> | boolean | Indicates if the given number accepts voice mail. (e.g. there is an answering machine). Inspired by TYPE=msg parameter of the TEL property defined in RFC 2426 sec. 3.3.1 |
| **Inherited from:&nbsp;[PhoneNumber](#phonenumber)** |  |  |  |
| **[phoneNumber](#slot-phonenumber)** | <sub>0..1</sub> | string | The source gives no description. |
| **Inherited from:&nbsp;[ContactMedium](#contactmedium)** |  |  |  |
| **[contactMediumComment](#slot-contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [VoicePhoneNumber](#voicephonenumber) - A telephone number with voice communication capabilities. Class inspired by the TYPE=voice parameter of the TEL property defined in RFC 2426 sec. 3.3.1 ([nco:VoicePhoneNumber](https://w3id.org/semanticdesktop/nco#VoicePhoneNumber))
     * [PhoneNumber](#phonenumber) - A telephone number. ([nco:PhoneNumber](https://w3id.org/semanticdesktop/nco#PhoneNumber))
         * [ContactMedium](#contactmedium) - A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter should be attached to nco:Affiliation or nco:OrganizationContact. ([nco:ContactMedium](https://w3id.org/semanticdesktop/nco#ContactMedium))
             * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### VoicePhoneNumber

A telephone number with voice communication capabilities. Class inspired by the TYPE=voice parameter of the TEL property defined in RFC 2426 sec. 3.3.1

URI: [nco:VoicePhoneNumber](https://w3id.org/semanticdesktop/nco#VoicePhoneNumber)

Exact mappings: [legacy_nco:VoicePhoneNumber](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#VoicePhoneNumber)


#### Local class diagram

![class_voicephonenumber_local](images/class_voicephonenumber_local.svg#only-light)![class_voicephonenumber_local_dark](images/class_voicephonenumber_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[voiceMail](#slot-voicemail)** | <sub>0..1</sub> | boolean | Indicates if the given number accepts voice mail. (e.g. there is an answering machine). Inspired by TYPE=msg parameter of the TEL property defined in RFC 2426 sec. 3.3.1 |
| **Inherited from:&nbsp;[PhoneNumber](#phonenumber)** |  |  |  |
| **[phoneNumber](#slot-phonenumber)** | <sub>0..1</sub> | string | The source gives no description. |
| **Inherited from:&nbsp;[ContactMedium](#contactmedium)** |  |  |  |
| **[contactMediumComment](#slot-contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [PhoneNumber](#phonenumber) - A telephone number. ([nco:PhoneNumber](https://w3id.org/semanticdesktop/nco#PhoneNumber))
     * [ContactMedium](#contactmedium) - A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter should be attached to nco:Affiliation or nco:OrganizationContact. ([nco:ContactMedium](https://w3id.org/semanticdesktop/nco#ContactMedium))
         * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [CarPhoneNumber](#carphonenumber) - A car phone number. Inspired by the (TYPE=car) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.
 * [IsdnNumber](#isdnnumber) - An ISDN phone number. Inspired by the (TYPE=isdn) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.
 * [PcsNumber](#pcsnumber) - Personal Communication Services Number. A class inspired by the TYPE=pcs parameter of the TEL property defined in RFC 2426 sec. 3.3.1
 * [VideoTelephoneNumber](#videotelephonenumber) - A Video telephone number. A class inspired by the TYPE=video parameter of the TEL property defined in RFC 2426 sec. 3.3.1

#### Used as mixin by

 * [CellPhoneNumber](#cellphonenumber) - A cellular phone number. Inspired by the (TYPE=cell) parameter of the TEL property as defined in RFC 2426 sec  3.3.1. Usually a cellular phone can accept voice calls as well as textual messages (SMS), therefore this class has two superclasses.




### GenderEnum

Individuals of the class Gender.

URI: [nco:GenderEnum](https://w3id.org/semanticdesktop/nco#GenderEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| female | nco:female | A Female |
| male | nco:male | A Male |

### IMCapabilityEnum

Individuals of the class IMCapability.

URI: [nco:IMCapabilityEnum](https://w3id.org/semanticdesktop/nco#IMCapabilityEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| imCapabilityAudio | nco:imCapabilityAudio | The source gives no description. |
| imCapabilityText | nco:imCapabilityText | The source gives no description. |
| imCapabilityVideo | nco:imCapabilityVideo | The source gives no description. |

### IMStatusTypeEnum

Individuals of the class IMStatusType.

URI: [nco:IMStatusTypeEnum](https://w3id.org/semanticdesktop/nco#IMStatusTypeEnum)

| Text | Meaning: | Description |
| --- | --- | --- |
| IMStatusTypeAvailable | nco:IMStatusTypeAvailable | The source gives no description. |
| IMStatusTypeAway | nco:IMStatusTypeAway | The source gives no description. |
| IMStatusTypeBusy | nco:IMStatusTypeBusy | The source gives no description. |
| IMStatusTypeExtendedAway | nco:IMStatusTypeExtendedAway | The source gives no description. |
| IMStatusTypeHidden | nco:IMStatusTypeHidden | The source gives no description. |
| IMStatusTypeOffline | nco:IMStatusTypeOffline | The source gives no description. |
| IMStatusTypeUnknown | nco:IMStatusTypeUnknown | The source gives no description. |

## Slots


### Semantic Desktop base

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="slot-id"></a>**id**<br/>Identifier of a resource.<br/>URI: [base:id](https://w3id.org/semanticdesktop/base#id) | <sub>1..1</sub><br/>uriorcurie | [Affiliation](#affiliation), [AudioIMAccount](#audioimaccount), [BbsNumber](#bbsnumber), [CarPhoneNumber](#carphonenumber), [CellPhoneNumber](#cellphonenumber), [Contact](#contact), [ContactGroup](#contactgroup), [ContactList](#contactlist), [ContactListDataObject](#contactlistdataobject), [ContactMedium](#contactmedium), [DomesticDeliveryAddress](#domesticdeliveryaddress), [EmailAddress](#emailaddress), [FaxNumber](#faxnumber), [Gender](#gender), [IMAccount](#imaccount), [IMCapability](#imcapability), [IMStatusType](#imstatustype), [InternationalDeliveryAddress](#internationaldeliveryaddress), [IsdnNumber](#isdnnumber), [MessagingNumber](#messagingnumber), [ModemNumber](#modemnumber), [OrganizationContact](#organizationcontact), [PagerNumber](#pagernumber), [ParcelDeliveryAddress](#parceldeliveryaddress), [PcsNumber](#pcsnumber), [PersonContact](#personcontact), [PhoneNumber](#phonenumber), [PostalAddress](#postaladdress), [Resource](#resource), [Role](#role), [VideoIMAccount](#videoimaccount), [VideoTelephoneNumber](#videotelephonenumber), [VoicePhoneNumber](#voicephonenumber) |

### NCO vocabulary

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="slot-addresslocation"></a>**addressLocation**<br/>The geographical location of a postal address.<br/>URI: [nco:addressLocation](https://w3id.org/semanticdesktop/nco#addressLocation)<br/>Exact mappings: [legacy_nco:addressLocation](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#addressLocation) | <sub>0..1</sub><br/>[Resource](#resource) | [DomesticDeliveryAddress](#domesticdeliveryaddress), [InternationalDeliveryAddress](#internationaldeliveryaddress), [ParcelDeliveryAddress](#parceldeliveryaddress), [PostalAddress](#postaladdress) |
| <a id="slot-belongstogroup"></a>**belongsToGroup**<br/>Links a Contact with a ContactGroup it belongs to.<br/>URI: [nco:belongsToGroup](https://w3id.org/semanticdesktop/nco#belongsToGroup)<br/>Exact mappings: [legacy_nco:belongsToGroup](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#belongsToGroup) | <sub>0..\*</sub><br/>[ContactGroup](#contactgroup) | [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact) |
| <a id="slot-birthdate"></a>**birthDate**<br/>Birth date of the object represented by this Contact. An equivalent of the 'BDAY' property as defined in RFC 2426 Sec. 3.1.5.<br/>URI: [nco:birthDate](https://w3id.org/semanticdesktop/nco#birthDate)<br/>Exact mappings: [legacy_nco:birthDate](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#birthDate)<br/>Broad mappings: [http://purl.org/dc/elements/1.1/date](http://purl.org/dc/elements/1.1/date) | <sub>0..1</sub><br/>date | [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact) |
| <a id="slot-blogurl"></a>**blogUrl**<br/>A Blog url.<br/>URI: [nco:blogUrl](https://w3id.org/semanticdesktop/nco#blogUrl)<br/>Exact mappings: [legacy_nco:blogUrl](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#blogUrl) | <sub>0..\*</sub><br/>[Resource](#resource) | [Affiliation](#affiliation), [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact), [Role](#role) |
| <a id="slot-contactgroupname"></a>**contactGroupName**<br/>The name of the contact group. This property was NOT defined in the VCARD standard. See documentation of the 'ContactGroup' class for details<br/>URI: [nco:contactGroupName](https://w3id.org/semanticdesktop/nco#contactGroupName)<br/>Exact mappings: [legacy_nco:contactGroupName](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#contactGroupName)<br/>Broad mappings: [http://purl.org/dc/elements/1.1/title](http://purl.org/dc/elements/1.1/title) | <sub>0..1</sub><br/>string | [ContactGroup](#contactgroup) |
| <a id="slot-contactmediumcomment"></a>**contactMediumComment**<br/>A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context)<br/>URI: [nco:contactMediumComment](https://w3id.org/semanticdesktop/nco#contactMediumComment)<br/>Exact mappings: [legacy_nco:contactMediumComment](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#contactMediumComment) | <sub>0..\*</sub><br/>string | [AudioIMAccount](#audioimaccount), [BbsNumber](#bbsnumber), [CarPhoneNumber](#carphonenumber), [CellPhoneNumber](#cellphonenumber), [ContactMedium](#contactmedium), [DomesticDeliveryAddress](#domesticdeliveryaddress), [EmailAddress](#emailaddress), [FaxNumber](#faxnumber), [IMAccount](#imaccount), [InternationalDeliveryAddress](#internationaldeliveryaddress), [IsdnNumber](#isdnnumber), [MessagingNumber](#messagingnumber), [ModemNumber](#modemnumber), [PagerNumber](#pagernumber), [ParcelDeliveryAddress](#parceldeliveryaddress), [PcsNumber](#pcsnumber), [PhoneNumber](#phonenumber), [PostalAddress](#postaladdress), [VideoIMAccount](#videoimaccount), [VideoTelephoneNumber](#videotelephonenumber), [VoicePhoneNumber](#voicephonenumber) |
| <a id="slot-contactuid"></a>**contactUID**<br/>A value that represents a globally unique identifier corresponding to the individual or resource associated with the Contact. An equivalent of the 'UID' property defined in RFC 2426 Sec. 3.6.7<br/>URI: [nco:contactUID](https://w3id.org/semanticdesktop/nco#contactUID)<br/>Exact mappings: [legacy_nco:contactUID](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#contactUID)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#identifier](https://w3id.org/semanticdesktop/nie#identifier) | <sub>0..1</sub><br/>string | [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact) |
| <a id="slot-containscontact"></a>**containsContact**<br/>A property used to group contacts into contact groups. This property was NOT defined in the VCARD standard. See documentation for the 'ContactList' class for details<br/>URI: [nco:containsContact](https://w3id.org/semanticdesktop/nco#containsContact)<br/>Exact mappings: [legacy_nco:containsContact](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#containsContact)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#hasPart](https://w3id.org/semanticdesktop/nie#hasPart) | <sub>0..\*</sub><br/>[ContactListDataObject](#contactlistdataobject) | [ContactList](#contactlist) |
| <a id="slot-contributor"></a>**contributor**<br/>An entity responsible for making contributions to the content of the InformationElement.<br/>URI: [nco:contributor](https://w3id.org/semanticdesktop/nco#contributor)<br/>Exact mappings: [legacy_nco:contributor](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#contributor)<br/>Broad mappings: [http://purl.org/dc/elements/1.1/contributor](http://purl.org/dc/elements/1.1/contributor), [https://w3id.org/semanticdesktop/nao#contributor](https://w3id.org/semanticdesktop/nao#contributor) | <sub>0..\*</sub><br/>[Contact](#contact) |  |
| <a id="slot-country"></a>**country**<br/>A part of an address specyfing the country. Inspired by the seventh part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1<br/>URI: [nco:country](https://w3id.org/semanticdesktop/nco#country)<br/>Exact mappings: [legacy_nco:country](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#country) | <sub>0..1</sub><br/>string | [DomesticDeliveryAddress](#domesticdeliveryaddress), [InternationalDeliveryAddress](#internationaldeliveryaddress), [ParcelDeliveryAddress](#parceldeliveryaddress), [PostalAddress](#postaladdress) |
| <a id="slot-creator"></a>**creator**<br/>Creator of an information element, an entity primarily responsible for the creation of the content of the data object.<br/>URI: [nco:creator](https://w3id.org/semanticdesktop/nco#creator)<br/>Exact mappings: [legacy_nco:creator](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#creator)<br/>Broad mappings: [http://purl.org/dc/elements/1.1/creator](http://purl.org/dc/elements/1.1/creator), [https://w3id.org/semanticdesktop/nao#creator](https://w3id.org/semanticdesktop/nao#creator) | <sub>0..\*</sub><br/>[Contact](#contact) |  |
| <a id="slot-department"></a>**department**<br/>Department. The organizational unit within the organization.<br/>URI: [nco:department](https://w3id.org/semanticdesktop/nco#department)<br/>Exact mappings: [legacy_nco:department](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#department) | <sub>0..\*</sub><br/>string | [Affiliation](#affiliation) |
| <a id="slot-emailaddress"></a>**emailAddress**<br/>The source gives no description.<br/>URI: [nco:emailAddress](https://w3id.org/semanticdesktop/nco#emailAddress)<br/>Exact mappings: [legacy_nco:emailAddress](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#emailAddress)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nao#identifier](https://w3id.org/semanticdesktop/nao#identifier) | <sub>0..1</sub><br/>string | [EmailAddress](#emailaddress) |
| <a id="slot-end"></a>**end**<br/>End datetime for the role, such as: the datetime of leaving a project or organization, datetime of ending employment, datetime of divorce. If absent or set to a date in the future, the role is currently active.<br/>URI: [nco:end](https://w3id.org/semanticdesktop/nco#end)<br/>Exact mappings: [legacy_nco:end](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#end) | <sub>0..1</sub><br/>datetime | [Affiliation](#affiliation), [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact), [Role](#role) |
| <a id="slot-extendedaddress"></a>**extendedAddress**<br/>An extended part of an address. This field might be used to express parts of an address that aren't include in the name of the Contact but also aren't part of the actual location. Usually the streed address and following fields are enough for a postal letter to arrive. Examples may include ('University of California Campus building 45', 'Sears Tower 34th floor' etc.) Inspired by the second part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1<br/>URI: [nco:extendedAddress](https://w3id.org/semanticdesktop/nco#extendedAddress)<br/>Exact mappings: [legacy_nco:extendedAddress](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#extendedAddress) | <sub>0..1</sub><br/>string | [DomesticDeliveryAddress](#domesticdeliveryaddress), [InternationalDeliveryAddress](#internationaldeliveryaddress), [ParcelDeliveryAddress](#parceldeliveryaddress), [PostalAddress](#postaladdress) |
| <a id="slot-foafurl"></a>**foafUrl**<br/>The URL of the FOAF file.<br/>URI: [nco:foafUrl](https://w3id.org/semanticdesktop/nco#foafUrl)<br/>Exact mappings: [legacy_nco:foafUrl](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#foafUrl) | <sub>0..\*</sub><br/>[Resource](#resource) | [Affiliation](#affiliation), [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact), [Role](#role) |
| <a id="slot-fullname"></a>**fullname**<br/>To specify the formatted text corresponding to the name of the object the Contact represents. An equivalent of the FN property as defined in RFC 2426 Sec. 3.1.1.<br/>URI: [nco:fullname](https://w3id.org/semanticdesktop/nco#fullname)<br/>Exact mappings: [legacy_nco:fullname](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#fullname)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#title](https://w3id.org/semanticdesktop/nie#title) | <sub>0..1</sub><br/>string | [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact) |
| <a id="slot-gender"></a>**gender**<br/>Gender of the given contact.<br/>URI: [nco:gender](https://w3id.org/semanticdesktop/nco#gender)<br/>Exact mappings: [legacy_nco:gender](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#gender) | <sub>0..1</sub><br/>[Gender](#gender) | [PersonContact](#personcontact) |
| <a id="slot-hasaffiliation"></a>**hasAffiliation**<br/>Links a PersonContact with an Affiliation.<br/>URI: [nco:hasAffiliation](https://w3id.org/semanticdesktop/nco#hasAffiliation)<br/>Exact mappings: [legacy_nco:hasAffiliation](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#hasAffiliation) | <sub>0..\*</sub><br/>[Affiliation](#affiliation) | [PersonContact](#personcontact) |
| <a id="slot-hascontactmedium"></a>**hasContactMedium**<br/>A superProperty for all properties linking a Contact to an instance of a contact medium.<br/>URI: [nco:hasContactMedium](https://w3id.org/semanticdesktop/nco#hasContactMedium)<br/>Exact mappings: [legacy_nco:hasContactMedium](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#hasContactMedium) | <sub>0..\*</sub><br/>[ContactMedium](#contactmedium) | [Affiliation](#affiliation), [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact), [Role](#role) |
| <a id="slot-hasemailaddress"></a>**hasEmailAddress**<br/>An address for electronic mail communication with the object specified by this contact. An equivalent of the 'EMAIL' property as defined in RFC 2426 Sec. 3.3.1.<br/>URI: [nco:hasEmailAddress](https://w3id.org/semanticdesktop/nco#hasEmailAddress)<br/>Exact mappings: [legacy_nco:hasEmailAddress](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#hasEmailAddress) | <sub>0..\*</sub><br/>[EmailAddress](#emailaddress) | [Affiliation](#affiliation), [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact), [Role](#role) |
| <a id="slot-hasimaccount"></a>**hasIMAccount**<br/>Indicates that an Instant Messaging account owned by an entity represented by this contact.<br/>URI: [nco:hasIMAccount](https://w3id.org/semanticdesktop/nco#hasIMAccount)<br/>Exact mappings: [legacy_nco:hasIMAccount](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#hasIMAccount) | <sub>0..\*</sub><br/>[IMAccount](#imaccount) | [Affiliation](#affiliation), [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact), [Role](#role) |
| <a id="slot-hasimcapability"></a>**hasIMCapability**<br/>Indicates that an IMAccount has a certain capability.<br/>URI: [nco:hasIMCapability](https://w3id.org/semanticdesktop/nco#hasIMCapability)<br/>Exact mappings: [legacy_nco:hasIMCapability](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#hasIMCapability) | <sub>0..\*</sub><br/>[IMCapability](#imcapability) | [AudioIMAccount](#audioimaccount), [IMAccount](#imaccount), [VideoIMAccount](#videoimaccount) |
| <a id="slot-haslocation"></a>**hasLocation**<br/>Geographical location of the contact. Inspired by the 'GEO' property specified in RFC 2426 Sec. 3.4.2<br/>URI: [nco:hasLocation](https://w3id.org/semanticdesktop/nco#hasLocation)<br/>Exact mappings: [legacy_nco:hasLocation](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#hasLocation) | <sub>0..1</sub><br/>[Resource](#resource) | [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact) |
| <a id="slot-hasphonenumber"></a>**hasPhoneNumber**<br/>A number for telephony communication with the object represented by this Contact. An equivalent of the 'TEL' property defined in RFC 2426 Sec. 3.3.1<br/>URI: [nco:hasPhoneNumber](https://w3id.org/semanticdesktop/nco#hasPhoneNumber)<br/>Exact mappings: [legacy_nco:hasPhoneNumber](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#hasPhoneNumber) | <sub>0..\*</sub><br/>[PhoneNumber](#phonenumber) | [Affiliation](#affiliation), [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact), [Role](#role) |
| <a id="slot-haspostaladdress"></a>**hasPostalAddress**<br/>The default Address for a Contact. An equivalent of the 'ADR' property as defined in RFC 2426 Sec. 3.2.1.<br/>URI: [nco:hasPostalAddress](https://w3id.org/semanticdesktop/nco#hasPostalAddress)<br/>Exact mappings: [legacy_nco:hasPostalAddress](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#hasPostalAddress) | <sub>0..\*</sub><br/>[PostalAddress](#postaladdress) | [Affiliation](#affiliation), [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact), [Role](#role) |
| <a id="slot-hobby"></a>**hobby**<br/>A hobby associated with a PersonContact. This property can be used to express hobbies and interests.<br/>URI: [nco:hobby](https://w3id.org/semanticdesktop/nco#hobby)<br/>Exact mappings: [legacy_nco:hobby](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#hobby) | <sub>0..\*</sub><br/>string | [PersonContact](#personcontact) |
| <a id="slot-imaccounttype"></a>**imAccountType**<br/>Type of the IM account. This may be the name of the service that provides the IM functionality. Examples might include Jabber, ICQ, MSN etc<br/>URI: [nco:imAccountType](https://w3id.org/semanticdesktop/nco#imAccountType)<br/>Exact mappings: [legacy_nco:imAccountType](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#imAccountType) | <sub>0..1</sub><br/>string | [AudioIMAccount](#audioimaccount), [IMAccount](#imaccount), [VideoIMAccount](#videoimaccount) |
| <a id="slot-imid"></a>**imID**<br/>Identifier of the IM account. Examples of such identifier might include ICQ UINs, Jabber IDs, Skype names etc.<br/>URI: [nco:imID](https://w3id.org/semanticdesktop/nco#imID)<br/>Exact mappings: [legacy_nco:imID](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#imID)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nao#identifier](https://w3id.org/semanticdesktop/nao#identifier) | <sub>0..\*</sub><br/>string | [AudioIMAccount](#audioimaccount), [IMAccount](#imaccount), [VideoIMAccount](#videoimaccount) |
| <a id="slot-imnickname"></a>**imNickname**<br/>A nickname attached to a particular IM Account.<br/>URI: [nco:imNickname](https://w3id.org/semanticdesktop/nco#imNickname)<br/>Exact mappings: [legacy_nco:imNickname](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#imNickname) | <sub>0..\*</sub><br/>string | [AudioIMAccount](#audioimaccount), [IMAccount](#imaccount), [VideoIMAccount](#videoimaccount) |
| <a id="slot-imstatus"></a>**imStatus**<br/>Current status of the given IM account. When this property is set, the nco:imStatusType should also always be set. Applications should attempt to parse this property to determine the presence, only falling back to the nco:imStatusType property in the case that this property's value is unrecognised. Values for this property may include 'available', 'offline', 'busy' etc. The exact choice of them is unspecified, although it is recommended to follow the guidance of the Telepathy project when choosing a string identifier http://telepathy.freedesktop.org/spec/Connection_Interface_Simple_Presence.html#description<br/>URI: [nco:imStatus](https://w3id.org/semanticdesktop/nco#imStatus)<br/>Exact mappings: [legacy_nco:imStatus](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#imStatus) | <sub>0..1</sub><br/>string | [AudioIMAccount](#audioimaccount), [IMAccount](#imaccount), [VideoIMAccount](#videoimaccount) |
| <a id="slot-imstatusmessage"></a>**imStatusMessage**<br/>A feature common in most IM systems. A message left by the user for all his/her contacts to see.<br/>URI: [nco:imStatusMessage](https://w3id.org/semanticdesktop/nco#imStatusMessage)<br/>Exact mappings: [legacy_nco:imStatusMessage](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#imStatusMessage) | <sub>0..1</sub><br/>string | [AudioIMAccount](#audioimaccount), [IMAccount](#imaccount), [VideoIMAccount](#videoimaccount) |
| <a id="slot-imstatustype"></a>**imStatusType**<br/>Current status type of the given IM account. When this property is set, the nco:imStatus property should also always be set. Applications should attempt to parse the nco:imStatus property to determine the presence, only falling back to this property in the case that the nco:imStatus property's value is unrecognised.<br/>URI: [nco:imStatusType](https://w3id.org/semanticdesktop/nco#imStatusType)<br/>Exact mappings: [legacy_nco:imStatusType](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#imStatusType) | <sub>0..1</sub><br/>[IMStatusType](#imstatustype) | [AudioIMAccount](#audioimaccount), [IMAccount](#imaccount), [VideoIMAccount](#videoimaccount) |
| <a id="slot-isaccessedby"></a>**isAccessedBy**<br/>Indicates the local IMAccount by which this IMAccount is accessed. This does not imply membership of a contact list.<br/>URI: [nco:isAccessedBy](https://w3id.org/semanticdesktop/nco#isAccessedBy)<br/>Exact mappings: [legacy_nco:isAccessedBy](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#isAccessedBy) | <sub>0..\*</sub><br/>[IMAccount](#imaccount) | [AudioIMAccount](#audioimaccount), [IMAccount](#imaccount), [VideoIMAccount](#videoimaccount) |
| <a id="slot-isblocked"></a>**isBlocked**<br/>Indicates that this IMAccount has been blocked.<br/>URI: [nco:isBlocked](https://w3id.org/semanticdesktop/nco#isBlocked)<br/>Exact mappings: [legacy_nco:isBlocked](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#isBlocked) | <sub>0..1</sub><br/>boolean | [AudioIMAccount](#audioimaccount), [IMAccount](#imaccount), [VideoIMAccount](#videoimaccount) |
| <a id="slot-key"></a>**key**<br/>An encryption key attached to a contact. Inspired by the KEY property defined in RFC 2426 sec. 3.7.2<br/>URI: [nco:key](https://w3id.org/semanticdesktop/nco#key)<br/>Exact mappings: [legacy_nco:key](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#key)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#hasPart](https://w3id.org/semanticdesktop/nie#hasPart) | <sub>0..\*</sub><br/>[Resource](#resource) | [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact) |
| <a id="slot-locality"></a>**locality**<br/>Locality or City. Inspired by the fourth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1<br/>URI: [nco:locality](https://w3id.org/semanticdesktop/nco#locality)<br/>Exact mappings: [legacy_nco:locality](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#locality) | <sub>0..1</sub><br/>string | [DomesticDeliveryAddress](#domesticdeliveryaddress), [InternationalDeliveryAddress](#internationaldeliveryaddress), [ParcelDeliveryAddress](#parceldeliveryaddress), [PostalAddress](#postaladdress) |
| <a id="slot-logo"></a>**logo**<br/>Logo of a company. Inspired by the LOGO property defined in RFC 2426 sec. 3.5.3<br/>URI: [nco:logo](https://w3id.org/semanticdesktop/nco#logo)<br/>Exact mappings: [legacy_nco:logo](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#logo)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#hasPart](https://w3id.org/semanticdesktop/nie#hasPart) | <sub>0..\*</sub><br/>[Resource](#resource) | [OrganizationContact](#organizationcontact) |
| <a id="slot-nameadditional"></a>**nameAdditional**<br/>Additional given name of an object represented by this contact. See documentation for 'nameFamily' property for details.<br/>URI: [nco:nameAdditional](https://w3id.org/semanticdesktop/nco#nameAdditional)<br/>Exact mappings: [legacy_nco:nameAdditional](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#nameAdditional) | <sub>0..\*</sub><br/>string | [PersonContact](#personcontact) |
| <a id="slot-namefamily"></a>**nameFamily**<br/>The family name of an Object represented by this Contact. These applies to people that have more than one given name. The 'first' one is considered 'the' given name (see nameGiven) property. All additional ones are considered 'additional' names. The name inherited from parents is the 'family name'. e.g. For Dr. John Phil Paul Stevenson Jr. M.D. A.C.P. we have contact with: honorificPrefix: 'Dr.', nameGiven: 'John', nameAdditional: 'Phil', nameAdditional: 'Paul', nameFamily: 'Stevenson', honorificSuffix: 'Jr.', honorificSuffix: 'M.D.', honorificSuffix: 'A.C.P.'. These properties form an equivalent of the compound 'N' property as defined in RFC 2426 Sec. 3.1.2<br/>URI: [nco:nameFamily](https://w3id.org/semanticdesktop/nco#nameFamily)<br/>Exact mappings: [legacy_nco:nameFamily](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#nameFamily) | <sub>0..1</sub><br/>string | [PersonContact](#personcontact) |
| <a id="slot-namegiven"></a>**nameGiven**<br/>The given name for the object represented by this Contact. See documentation for 'nameFamily' property for details.<br/>URI: [nco:nameGiven](https://w3id.org/semanticdesktop/nco#nameGiven)<br/>Exact mappings: [legacy_nco:nameGiven](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#nameGiven) | <sub>0..1</sub><br/>string | [PersonContact](#personcontact) |
| <a id="slot-namehonorificprefix"></a>**nameHonorificPrefix**<br/>A prefix for the name of the object represented by this Contact. See documentation for the 'nameFamily' property for details.<br/>URI: [nco:nameHonorificPrefix](https://w3id.org/semanticdesktop/nco#nameHonorificPrefix)<br/>Exact mappings: [legacy_nco:nameHonorificPrefix](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#nameHonorificPrefix) | <sub>0..\*</sub><br/>string | [PersonContact](#personcontact) |
| <a id="slot-namehonorificsuffix"></a>**nameHonorificSuffix**<br/>A suffix for the name of the Object represented by the given object. See documentation for the 'nameFamily' for details.<br/>URI: [nco:nameHonorificSuffix](https://w3id.org/semanticdesktop/nco#nameHonorificSuffix)<br/>Exact mappings: [legacy_nco:nameHonorificSuffix](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#nameHonorificSuffix) | <sub>0..\*</sub><br/>string | [PersonContact](#personcontact) |
| <a id="slot-nickname"></a>**nickname**<br/>A nickname of the Object represented by this Contact. This is an equivalent of the 'NICKNAME' property as defined in RFC 2426 Sec. 3.1.3.<br/>URI: [nco:nickname](https://w3id.org/semanticdesktop/nco#nickname)<br/>Exact mappings: [legacy_nco:nickname](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#nickname) | <sub>0..\*</sub><br/>string | [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact) |
| <a id="slot-note"></a>**note**<br/>A note about the object represented by this Contact. An equivalent for the 'NOTE' property defined in RFC 2426 Sec. 3.6.2<br/>URI: [nco:note](https://w3id.org/semanticdesktop/nco#note)<br/>Exact mappings: [legacy_nco:note](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#note)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#description](https://w3id.org/semanticdesktop/nie#description) | <sub>0..\*</sub><br/>string | [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact) |
| <a id="slot-org"></a>**org**<br/>Name of an organization or a unit within an organization the object represented by a Contact is associated with. An equivalent of the 'ORG' property defined in RFC 2426 Sec. 3.5.5<br/>URI: [nco:org](https://w3id.org/semanticdesktop/nco#org)<br/>Exact mappings: [legacy_nco:org](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#org) | <sub>0..1</sub><br/>[OrganizationContact](#organizationcontact) | [Affiliation](#affiliation) |
| <a id="slot-phonenumber"></a>**phoneNumber**<br/>The source gives no description.<br/>URI: [nco:phoneNumber](https://w3id.org/semanticdesktop/nco#phoneNumber)<br/>Exact mappings: [legacy_nco:phoneNumber](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#phoneNumber) | <sub>0..1</sub><br/>string | [BbsNumber](#bbsnumber), [CarPhoneNumber](#carphonenumber), [CellPhoneNumber](#cellphonenumber), [FaxNumber](#faxnumber), [IsdnNumber](#isdnnumber), [MessagingNumber](#messagingnumber), [ModemNumber](#modemnumber), [PagerNumber](#pagernumber), [PcsNumber](#pcsnumber), [PhoneNumber](#phonenumber), [VideoTelephoneNumber](#videotelephonenumber), [VoicePhoneNumber](#voicephonenumber) |
| <a id="slot-photo"></a>**photo**<br/>Photograph attached to a Contact. The DataObject referred to by this property is usually interpreted as an nfo:Image. Inspired by the PHOTO property defined in RFC 2426 sec. 3.1.4<br/>URI: [nco:photo](https://w3id.org/semanticdesktop/nco#photo)<br/>Exact mappings: [legacy_nco:photo](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#photo)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#hasPart](https://w3id.org/semanticdesktop/nie#hasPart) | <sub>0..\*</sub><br/>[Resource](#resource) | [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact) |
| <a id="slot-pobox"></a>**pobox**<br/>Post office box. This is the first part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1<br/>URI: [nco:pobox](https://w3id.org/semanticdesktop/nco#pobox)<br/>Exact mappings: [legacy_nco:pobox](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#pobox) | <sub>0..1</sub><br/>string | [DomesticDeliveryAddress](#domesticdeliveryaddress), [InternationalDeliveryAddress](#internationaldeliveryaddress), [ParcelDeliveryAddress](#parceldeliveryaddress), [PostalAddress](#postaladdress) |
| <a id="slot-postalcode"></a>**postalcode**<br/>Postal Code. Inspired by the sixth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1<br/>URI: [nco:postalcode](https://w3id.org/semanticdesktop/nco#postalcode)<br/>Exact mappings: [legacy_nco:postalcode](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#postalcode) | <sub>0..1</sub><br/>string | [DomesticDeliveryAddress](#domesticdeliveryaddress), [InternationalDeliveryAddress](#internationaldeliveryaddress), [ParcelDeliveryAddress](#parceldeliveryaddress), [PostalAddress](#postaladdress) |
| <a id="slot-publisher"></a>**publisher**<br/>An entity responsible for making the InformationElement available.<br/>URI: [nco:publisher](https://w3id.org/semanticdesktop/nco#publisher)<br/>Exact mappings: [legacy_nco:publisher](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#publisher)<br/>Broad mappings: [http://purl.org/dc/elements/1.1/publisher](http://purl.org/dc/elements/1.1/publisher) | <sub>0..\*</sub><br/>[Contact](#contact) |  |
| <a id="slot-publishespresenceto"></a>**publishesPresenceTo**<br/>Indicates that this IMAccount publishes its presence information to the other IMAccount.<br/>URI: [nco:publishesPresenceTo](https://w3id.org/semanticdesktop/nco#publishesPresenceTo)<br/>Exact mappings: [legacy_nco:publishesPresenceTo](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#publishesPresenceTo) | <sub>0..\*</sub><br/>[IMAccount](#imaccount) | [AudioIMAccount](#audioimaccount), [IMAccount](#imaccount), [VideoIMAccount](#videoimaccount) |
| <a id="slot-region"></a>**region**<br/>Region. Inspired by the fifth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1<br/>URI: [nco:region](https://w3id.org/semanticdesktop/nco#region)<br/>Exact mappings: [legacy_nco:region](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#region) | <sub>0..1</sub><br/>string | [DomesticDeliveryAddress](#domesticdeliveryaddress), [InternationalDeliveryAddress](#internationaldeliveryaddress), [ParcelDeliveryAddress](#parceldeliveryaddress), [PostalAddress](#postaladdress) |
| <a id="slot-representative"></a>**representative**<br/>An object that represent an object represented by this Contact. Usually this property is used to link a Contact to an organization, to a contact to the representative of this organization the user directly interacts with. An equivalent for the 'AGENT' property defined in RFC 2426 Sec. 3.5.4<br/>URI: [nco:representative](https://w3id.org/semanticdesktop/nco#representative)<br/>Exact mappings: [legacy_nco:representative](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#representative) | <sub>0..\*</sub><br/>[Contact](#contact) | [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact) |
| <a id="slot-requestedpresencesubscriptionto"></a>**requestedPresenceSubscriptionTo**<br/>Indicates that this IMAccount has requested a subscription to the presence information of the other IMAccount.<br/>URI: [nco:requestedPresenceSubscriptionTo](https://w3id.org/semanticdesktop/nco#requestedPresenceSubscriptionTo)<br/>Exact mappings: [legacy_nco:requestedPresenceSubscriptionTo](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#requestedPresenceSubscriptionTo) | <sub>0..\*</sub><br/>[IMAccount](#imaccount) | [AudioIMAccount](#audioimaccount), [IMAccount](#imaccount), [VideoIMAccount](#videoimaccount) |
| <a id="slot-role"></a>**role**<br/>Role an object represented by this contact represents in the organization. This might include 'Programmer', 'Manager', 'Sales Representative'. Be careful to avoid confusion with the title property. An equivalent of the 'ROLE' property as defined in RFC 2426. Sec. 3.5.2. Note the difference between nco:Role class and nco:role property.<br/>URI: [nco:role](https://w3id.org/semanticdesktop/nco#role)<br/>Exact mappings: [legacy_nco:role](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#role) | <sub>0..\*</sub><br/>string | [Affiliation](#affiliation) |
| <a id="slot-sound"></a>**sound**<br/>Sound clip attached to a Contact. The DataObject referred to by this property is usually interpreted as an nfo:Audio. Inspired by the SOUND property defined in RFC 2425 sec. 3.6.6.<br/>URI: [nco:sound](https://w3id.org/semanticdesktop/nco#sound)<br/>Exact mappings: [legacy_nco:sound](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#sound)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#hasPart](https://w3id.org/semanticdesktop/nie#hasPart) | <sub>0..\*</sub><br/>[Resource](#resource) | [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact) |
| <a id="slot-start"></a>**start**<br/>Start datetime for the role, such as: the datetime of joining a project or organization, datetime of starting employment, datetime of marriage<br/>URI: [nco:start](https://w3id.org/semanticdesktop/nco#start)<br/>Exact mappings: [legacy_nco:start](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#start) | <sub>0..1</sub><br/>datetime | [Affiliation](#affiliation), [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact), [Role](#role) |
| <a id="slot-streetaddress"></a>**streetAddress**<br/>The streed address. Inspired by the third part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1<br/>URI: [nco:streetAddress](https://w3id.org/semanticdesktop/nco#streetAddress)<br/>Exact mappings: [legacy_nco:streetAddress](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#streetAddress) | <sub>0..1</sub><br/>string | [DomesticDeliveryAddress](#domesticdeliveryaddress), [InternationalDeliveryAddress](#internationaldeliveryaddress), [ParcelDeliveryAddress](#parceldeliveryaddress), [PostalAddress](#postaladdress) |
| <a id="slot-title"></a>**title**<br/>The official title the object represented by this contact in an organization. E.g. 'CEO', 'Director, Research and Development', 'Junior Software Developer/Analyst' etc. An equivalent of the 'TITLE' property defined in RFC 2426 Sec. 3.5.1<br/>URI: [nco:title](https://w3id.org/semanticdesktop/nco#title)<br/>Exact mappings: [legacy_nco:title](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#title) | <sub>0..1</sub><br/>string | [Affiliation](#affiliation) |
| <a id="slot-url"></a>**url**<br/>A uniform resource locator associated with the given role of a Contact. Inspired by the 'URL' property defined in RFC 2426 Sec. 3.6.8.<br/>URI: [nco:url](https://w3id.org/semanticdesktop/nco#url)<br/>Exact mappings: [legacy_nco:url](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#url) | <sub>0..\*</sub><br/>[Resource](#resource) | [Affiliation](#affiliation), [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact), [Role](#role) |
| <a id="slot-voicemail"></a>**voiceMail**<br/>Indicates if the given number accepts voice mail. (e.g. there is an answering machine). Inspired by TYPE=msg parameter of the TEL property defined in RFC 2426 sec. 3.3.1<br/>URI: [nco:voiceMail](https://w3id.org/semanticdesktop/nco#voiceMail)<br/>Exact mappings: [legacy_nco:voiceMail](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#voiceMail) | <sub>0..1</sub><br/>boolean | [CarPhoneNumber](#carphonenumber), [CellPhoneNumber](#cellphonenumber), [IsdnNumber](#isdnnumber), [PcsNumber](#pcsnumber), [VideoTelephoneNumber](#videotelephonenumber), [VoicePhoneNumber](#voicephonenumber) |
| <a id="slot-websiteurl"></a>**websiteUrl**<br/>A url of a website.<br/>URI: [nco:websiteUrl](https://w3id.org/semanticdesktop/nco#websiteUrl)<br/>Exact mappings: [legacy_nco:websiteUrl](http://www.semanticdesktop.org/ontologies/2007/03/22/nco#websiteUrl) | <sub>0..\*</sub><br/>[Resource](#resource) | [Affiliation](#affiliation), [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact), [Role](#role) |

