
# NCO


**metamodel version:** 1.12.0

**version:** 0.1.0


The NCO vocabulary, adapted from its upstream source.


## Class Diagram

![class_diagram](images/class_diagram.svg)

## ERD Diagram

![erd_diagram](images/erd_diagram.svg)

## Classes


### Affiliation

Aggregates three properties defined in RFC2426. Originally all three were attached directly to a person. One person could have only one title and one role within one organization. This class is intended to lift this limitation.

![class_affiliation_erd](images/class_affiliation_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[blogUrl](#blogurl)** | <sub>0..\*</sub> | [Resource](#resource) | A Blog url. |
| **[end](#end)** | <sub>0..1</sub> | datetime | End datetime for the role, such as: the datetime of leaving a project or organization, datetime of ending employment, datetime of divorce. If absent or set to a date in the future, the role is currently active. |
| **[foafUrl](#foafurl)** | <sub>0..\*</sub> | [Resource](#resource) | The URL of the FOAF file. |
| **[hasContactMedium](#hascontactmedium)** | <sub>0..\*</sub> | [ContactMedium](#contactmedium) | A superProperty for all properties linking a Contact to an instance of a contact medium. |
| **[hasEmailAddress](#hasemailaddress)** | <sub>0..\*</sub> | [EmailAddress](#emailaddress) | An address for electronic mail communication with the object specified by this contact. An equivalent of the 'EMAIL' property as defined in RFC 2426 Sec. 3.3.1. |
| **[hasIMAccount](#hasimaccount)** | <sub>0..\*</sub> | [IMAccount](#imaccount) | Indicates that an Instant Messaging account owned by an entity represented by this contact. |
| **[hasPhoneNumber](#hasphonenumber)** | <sub>0..\*</sub> | [PhoneNumber](#phonenumber) | A number for telephony communication with the object represented by this Contact. An equivalent of the 'TEL' property defined in RFC 2426 Sec. 3.3.1 |
| **[hasPostalAddress](#haspostaladdress)** | <sub>0..\*</sub> | [PostalAddress](#postaladdress) | The default Address for a Contact. An equivalent of the 'ADR' property as defined in RFC 2426 Sec. 3.2.1. |
| **[start](#start)** | <sub>0..1</sub> | datetime | Start datetime for the role, such as: the datetime of joining a project or organization, datetime of starting employment, datetime of marriage |
| **[url](#url)** | <sub>0..\*</sub> | [Resource](#resource) | A uniform resource locator associated with the given role of a Contact. Inspired by the 'URL' property defined in RFC 2426 Sec. 3.6.8. |
| **[websiteUrl](#websiteurl)** | <sub>0..\*</sub> | [Resource](#resource) | A url of a website. |
| **[department](#department)** | <sub>0..\*</sub> | string | Department. The organizational unit within the organization. |
| **[org](#org)** | <sub>0..1</sub> | [OrganizationContact](#organizationcontact) | Name of an organization or a unit within an organization the object represented by a Contact is associated with. An equivalent of the 'ORG' property defined in RFC 2426 Sec. 3.5.5 |
| **[role](#role)** | <sub>0..\*</sub> | string | Role an object represented by this contact represents in the organization. This might include 'Programmer', 'Manager', 'Sales Representative'. Be careful to avoid confusion with the title property. An equivalent of the 'ROLE' property as defined in RFC 2426. Sec. 3.5.2. Note the difference between nco:Role class and nco:role property. |
| **[title](#title)** | <sub>0..1</sub> | string | The official title the object represented by this contact in an organization. E.g. 'CEO', 'Director, Research and Development', 'Junior Software Developer/Analyst' etc. An equivalent of the 'TITLE' property defined in RFC 2426 Sec. 3.5.1 |

#### Parents

 * [Role](#role) - A role played by a contact. Contacts that denote people, can have many roles (e.g. see the hasAffiliation property and Affiliation class). Contacts that denote Organizations or other Agents usually have one role.  Each role can introduce additional contact media.

#### Referenced by:

 *  **[PersonContact](#personcontact)** : hasAffiliation  <sub>0..\*</sub> 




### ~~AudioIMAccount~~ _(deprecated)_ { #audioimaccount }

Deprecated in favour of nco:imCapabilityAudio.

![class_audioimaccount_erd](images/class_audioimaccount_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[contactMediumComment](#contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **[hasIMCapability](#hasimcapability)** | <sub>0..\*</sub> | [IMCapability](#imcapability) | Indicates that an IMAccount has a certain capability. |
| **[imAccountType](#imaccounttype)** | <sub>0..1</sub> | string | Type of the IM account. This may be the name of the service that provides the IM functionality. Examples might include Jabber, ICQ, MSN etc |
| **[imID](#imid)** | <sub>0..\*</sub> | string | Identifier of the IM account. Examples of such identifier might include ICQ UINs, Jabber IDs, Skype names etc. |
| **[imNickname](#imnickname)** | <sub>0..\*</sub> | string | A nickname attached to a particular IM Account. |
| **[imStatus](#imstatus)** | <sub>0..1</sub> | string | Current status of the given IM account. When this property is set, the nco:imStatusType should also always be set. Applications should attempt to parse this property to determine the presence, only falling back to the nco:imStatusType property in the case that this property's value is unrecognised. Values for this property may include 'available', 'offline', 'busy' etc. The exact choice of them is unspecified, although it is recommended to follow the guidance of the Telepathy project when choosing a string identifier http://telepathy.freedesktop.org/spec/Connection_Interface_Simple_Presence.html#description |
| **[imStatusMessage](#imstatusmessage)** | <sub>0..1</sub> | string | A feature common in most IM systems. A message left by the user for all his/her contacts to see. |
| **[imStatusType](#imstatustype)** | <sub>0..1</sub> | [IMStatusType](#imstatustype) | Current status type of the given IM account. When this property is set, the nco:imStatus property should also always be set. Applications should attempt to parse the nco:imStatus property to determine the presence, only falling back to this property in the case that the nco:imStatus property's value is unrecognised. |
| **[isAccessedBy](#isaccessedby)** | <sub>0..\*</sub> | [IMAccount](#imaccount) | Indicates the local IMAccount by which this IMAccount is accessed. This does not imply membership of a contact list. |
| **[isBlocked](#isblocked)** | <sub>0..1</sub> | boolean | Indicates that this IMAccount has been blocked. |
| **[publishesPresenceTo](#publishespresenceto)** | <sub>0..\*</sub> | [IMAccount](#imaccount) | Indicates that this IMAccount publishes its presence information to the other IMAccount. |
| **[requestedPresenceSubscriptionTo](#requestedpresencesubscriptionto)** | <sub>0..\*</sub> | [IMAccount](#imaccount) | Indicates that this IMAccount has requested a subscription to the presence information of the other IMAccount. |

#### Parents

 * [IMAccount](#imaccount) - An account in an Instant Messaging system.

#### Children

 * [VideoIMAccount](#videoimaccount) - Deprecated in favour of nco:imCapabilityVideo.




### BbsNumber

A Bulletin Board System (BBS) phone number. Inspired by the (TYPE=bbsl) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.


#### Local class diagram

![class_bbsnumber_local](images/class_bbsnumber_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[contactMediumComment](#contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **[phoneNumber](#phonenumber)** | <sub>0..1</sub> | string | The source gives no description. |

#### Parents

 * [ModemNumber](#modemnumber) - A modem phone number. Inspired by the (TYPE=modem) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.




### CarPhoneNumber

A car phone number. Inspired by the (TYPE=car) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.


#### Local class diagram

![class_carphonenumber_local](images/class_carphonenumber_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[contactMediumComment](#contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **[phoneNumber](#phonenumber)** | <sub>0..1</sub> | string | The source gives no description. |
| **[voiceMail](#voicemail)** | <sub>0..1</sub> | boolean | Indicates if the given number accepts voice mail. (e.g. there is an answering machine). Inspired by TYPE=msg parameter of the TEL property defined in RFC 2426 sec. 3.3.1 |

#### Parents

 * [VoicePhoneNumber](#voicephonenumber) - A telephone number with voice communication capabilities. Class inspired by the TYPE=voice parameter of the TEL property defined in RFC 2426 sec. 3.3.1




### CellPhoneNumber

A cellular phone number. Inspired by the (TYPE=cell) parameter of the TEL property as defined in RFC 2426 sec  3.3.1. Usually a cellular phone can accept voice calls as well as textual messages (SMS), therefore this class has two superclasses.


#### Local class diagram

![class_cellphonenumber_local](images/class_cellphonenumber_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[contactMediumComment](#contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **[phoneNumber](#phonenumber)** | <sub>0..1</sub> | string | The source gives no description. |
| **[voiceMail](#voicemail)** | <sub>0..1</sub> | boolean | Indicates if the given number accepts voice mail. (e.g. there is an answering machine). Inspired by TYPE=msg parameter of the TEL property defined in RFC 2426 sec. 3.3.1 |

#### Parents

 * [MessagingNumber](#messagingnumber) - A number that can accept textual messages.

#### Uses

 *  mixin: [VoicePhoneNumber](#voicephonenumber) - A telephone number with voice communication capabilities. Class inspired by the TYPE=voice parameter of the TEL property defined in RFC 2426 sec. 3.3.1




### Contact

A Contact. A piece of data that can provide means to identify or communicate with an entity.

![class_contact_erd](images/class_contact_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[blogUrl](#blogurl)** | <sub>0..\*</sub> | [Resource](#resource) | A Blog url. |
| **[end](#end)** | <sub>0..1</sub> | datetime | End datetime for the role, such as: the datetime of leaving a project or organization, datetime of ending employment, datetime of divorce. If absent or set to a date in the future, the role is currently active. |
| **[foafUrl](#foafurl)** | <sub>0..\*</sub> | [Resource](#resource) | The URL of the FOAF file. |
| **[hasContactMedium](#hascontactmedium)** | <sub>0..\*</sub> | [ContactMedium](#contactmedium) | A superProperty for all properties linking a Contact to an instance of a contact medium. |
| **[hasEmailAddress](#hasemailaddress)** | <sub>0..\*</sub> | [EmailAddress](#emailaddress) | An address for electronic mail communication with the object specified by this contact. An equivalent of the 'EMAIL' property as defined in RFC 2426 Sec. 3.3.1. |
| **[hasIMAccount](#hasimaccount)** | <sub>0..\*</sub> | [IMAccount](#imaccount) | Indicates that an Instant Messaging account owned by an entity represented by this contact. |
| **[hasPhoneNumber](#hasphonenumber)** | <sub>0..\*</sub> | [PhoneNumber](#phonenumber) | A number for telephony communication with the object represented by this Contact. An equivalent of the 'TEL' property defined in RFC 2426 Sec. 3.3.1 |
| **[hasPostalAddress](#haspostaladdress)** | <sub>0..\*</sub> | [PostalAddress](#postaladdress) | The default Address for a Contact. An equivalent of the 'ADR' property as defined in RFC 2426 Sec. 3.2.1. |
| **[start](#start)** | <sub>0..1</sub> | datetime | Start datetime for the role, such as: the datetime of joining a project or organization, datetime of starting employment, datetime of marriage |
| **[url](#url)** | <sub>0..\*</sub> | [Resource](#resource) | A uniform resource locator associated with the given role of a Contact. Inspired by the 'URL' property defined in RFC 2426 Sec. 3.6.8. |
| **[websiteUrl](#websiteurl)** | <sub>0..\*</sub> | [Resource](#resource) | A url of a website. |
| **[belongsToGroup](#belongstogroup)** | <sub>0..\*</sub> | [ContactGroup](#contactgroup) | Links a Contact with a ContactGroup it belongs to. |
| **[birthDate](#birthdate)** | <sub>0..1</sub> | date | Birth date of the object represented by this Contact. An equivalent of the 'BDAY' property as defined in RFC 2426 Sec. 3.1.5. |
| **[contactUID](#contactuid)** | <sub>0..1</sub> | string | A value that represents a globally unique identifier corresponding to the individual or resource associated with the Contact. An equivalent of the 'UID' property defined in RFC 2426 Sec. 3.6.7 |
| **[fullname](#fullname)** | <sub>0..1</sub> | string | To specify the formatted text corresponding to the name of the object the Contact represents. An equivalent of the FN property as defined in RFC 2426 Sec. 3.1.1. |
| **[hasLocation](#haslocation)** | <sub>0..1</sub> | [Resource](#resource) | Geographical location of the contact. Inspired by the 'GEO' property specified in RFC 2426 Sec. 3.4.2 |
| **[key](#key)** | <sub>0..\*</sub> | [Resource](#resource) | An encryption key attached to a contact. Inspired by the KEY property defined in RFC 2426 sec. 3.7.2 |
| **[nickname](#nickname)** | <sub>0..\*</sub> | string | A nickname of the Object represented by this Contact. This is an equivalent of the 'NICKNAME' property as defined in RFC 2426 Sec. 3.1.3. |
| **[note](#note)** | <sub>0..\*</sub> | string | A note about the object represented by this Contact. An equivalent for the 'NOTE' property defined in RFC 2426 Sec. 3.6.2 |
| **[photo](#photo)** | <sub>0..\*</sub> | [Resource](#resource) | Photograph attached to a Contact. The DataObject referred to by this property is usually interpreted as an nfo:Image. Inspired by the PHOTO property defined in RFC 2426 sec. 3.1.4 |
| **[representative](#representative)** | <sub>0..\*</sub> | [Contact](#contact) | An object that represent an object represented by this Contact. Usually this property is used to link a Contact to an organization, to a contact to the representative of this organization the user directly interacts with. An equivalent for the 'AGENT' property defined in RFC 2426 Sec. 3.5.4 |
| **[sound](#sound)** | <sub>0..\*</sub> | [Resource](#resource) | Sound clip attached to a Contact. The DataObject referred to by this property is usually interpreted as an nfo:Audio. Inspired by the SOUND property defined in RFC 2425 sec. 3.6.6. |

#### Parents

 * [Role](#role) - A role played by a contact. Contacts that denote people, can have many roles (e.g. see the hasAffiliation property and Affiliation class). Contacts that denote Organizations or other Agents usually have one role.  Each role can introduce additional contact media.

#### Children

 * [OrganizationContact](#organizationcontact) - A Contact that denotes on Organization.
 * [PersonContact](#personcontact) - A Contact that denotes a Person. A person can have multiple Affiliations.

#### Referenced by:

 *  **[Contact](#contact)** : representative  <sub>0..\*</sub> 




### ContactGroup

A group of Contacts. Could be used to express a group in an addressbook or on a contact list of an IM application. One contact can belong to many groups.

![class_contactgroup_erd](images/class_contactgroup_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[contactGroupName](#contactgroupname)** | <sub>0..1</sub> | string | The name of the contact group. This property was NOT defined in the VCARD standard. See documentation of the 'ContactGroup' class for details |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[Contact](#contact)** : belongsToGroup  <sub>0..\*</sub> 




### ContactList

A contact list, this class represents an addressbook or a contact list of an IM application. Contacts inside a contact list can belong to contact groups.

![class_contactlist_erd](images/class_contactlist_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[containsContact](#containscontact)** | <sub>0..\*</sub> | [ContactListDataObject](#contactlistdataobject) | A property used to group contacts into contact groups. This property was NOT defined in the VCARD standard. See documentation for the 'ContactList' class for details |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.




### ContactListDataObject

An entity occuring on a contact list (usually interpreted as an nco:Contact)

![class_contactlistdataobject_erd](images/class_contactlistdataobject_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[ContactList](#contactlist)** : containsContact  <sub>0..\*</sub> 




### ContactMedium

A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter should be attached to nco:Affiliation or nco:OrganizationContact.

![class_contactmedium_erd](images/class_contactmedium_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[contactMediumComment](#contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Children

 * [EmailAddress](#emailaddress) - An email address. The recommended best practice is to use mailto: uris for instances of this class.
 * [IMAccount](#imaccount) - An account in an Instant Messaging system.
 * [PhoneNumber](#phonenumber) - A telephone number.
 * [PostalAddress](#postaladdress) - A postal address. A class aggregating the various parts of a value for the 'ADR' property as defined in RFC 2426 Sec. 3.2.1.

#### Referenced by:

 *  **[Role](#role)** : hasContactMedium  <sub>0..\*</sub> 




### DomesticDeliveryAddress

Domestic Delivery Addresse. Class inspired by TYPE=dom parameter of the ADR property defined in RFC 2426 sec. 3.2.1

![class_domesticdeliveryaddress_erd](images/class_domesticdeliveryaddress_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[addressLocation](#addresslocation)** | <sub>0..1</sub> | [Resource](#resource) | The geographical location of a postal address. |
| **[contactMediumComment](#contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **[country](#country)** | <sub>0..1</sub> | string | A part of an address specyfing the country. Inspired by the seventh part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[extendedAddress](#extendedaddress)** | <sub>0..1</sub> | string | An extended part of an address. This field might be used to express parts of an address that aren't include in the name of the Contact but also aren't part of the actual location. Usually the streed address and following fields are enough for a postal letter to arrive. Examples may include ('University of California Campus building 45', 'Sears Tower 34th floor' etc.) Inspired by the second part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[locality](#locality)** | <sub>0..1</sub> | string | Locality or City. Inspired by the fourth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[pobox](#pobox)** | <sub>0..1</sub> | string | Post office box. This is the first part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[postalcode](#postalcode)** | <sub>0..1</sub> | string | Postal Code. Inspired by the sixth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[region](#region)** | <sub>0..1</sub> | string | Region. Inspired by the fifth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[streetAddress](#streetaddress)** | <sub>0..1</sub> | string | The streed address. Inspired by the third part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |

#### Parents

 * [PostalAddress](#postaladdress) - A postal address. A class aggregating the various parts of a value for the 'ADR' property as defined in RFC 2426 Sec. 3.2.1.




### EmailAddress

An email address. The recommended best practice is to use mailto: uris for instances of this class.

![class_emailaddress_erd](images/class_emailaddress_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[contactMediumComment](#contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **[emailAddress](#emailaddress)** | <sub>0..1</sub> | string | The source gives no description. |

#### Parents

 * [ContactMedium](#contactmedium) - A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter should be attached to nco:Affiliation or nco:OrganizationContact.

#### Referenced by:

 *  **[Role](#role)** : hasEmailAddress  <sub>0..\*</sub> 




### FaxNumber

A fax number. Inspired by the (TYPE=fax) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.


#### Local class diagram

![class_faxnumber_local](images/class_faxnumber_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[contactMediumComment](#contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **[phoneNumber](#phonenumber)** | <sub>0..1</sub> | string | The source gives no description. |

#### Parents

 * [PhoneNumber](#phonenumber) - A telephone number.




### Gender

Gender. Instances of this class may include male and female.

![class_gender_erd](images/class_gender_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[PersonContact](#personcontact)** : gender  <sub>0..1</sub> 




### IMAccount

An account in an Instant Messaging system.

![class_imaccount_erd](images/class_imaccount_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[contactMediumComment](#contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **[hasIMCapability](#hasimcapability)** | <sub>0..\*</sub> | [IMCapability](#imcapability) | Indicates that an IMAccount has a certain capability. |
| **[imAccountType](#imaccounttype)** | <sub>0..1</sub> | string | Type of the IM account. This may be the name of the service that provides the IM functionality. Examples might include Jabber, ICQ, MSN etc |
| **[imID](#imid)** | <sub>0..\*</sub> | string | Identifier of the IM account. Examples of such identifier might include ICQ UINs, Jabber IDs, Skype names etc. |
| **[imNickname](#imnickname)** | <sub>0..\*</sub> | string | A nickname attached to a particular IM Account. |
| **[imStatus](#imstatus)** | <sub>0..1</sub> | string | Current status of the given IM account. When this property is set, the nco:imStatusType should also always be set. Applications should attempt to parse this property to determine the presence, only falling back to the nco:imStatusType property in the case that this property's value is unrecognised. Values for this property may include 'available', 'offline', 'busy' etc. The exact choice of them is unspecified, although it is recommended to follow the guidance of the Telepathy project when choosing a string identifier http://telepathy.freedesktop.org/spec/Connection_Interface_Simple_Presence.html#description |
| **[imStatusMessage](#imstatusmessage)** | <sub>0..1</sub> | string | A feature common in most IM systems. A message left by the user for all his/her contacts to see. |
| **[imStatusType](#imstatustype)** | <sub>0..1</sub> | [IMStatusType](#imstatustype) | Current status type of the given IM account. When this property is set, the nco:imStatus property should also always be set. Applications should attempt to parse the nco:imStatus property to determine the presence, only falling back to this property in the case that the nco:imStatus property's value is unrecognised. |
| **[isAccessedBy](#isaccessedby)** | <sub>0..\*</sub> | [IMAccount](#imaccount) | Indicates the local IMAccount by which this IMAccount is accessed. This does not imply membership of a contact list. |
| **[isBlocked](#isblocked)** | <sub>0..1</sub> | boolean | Indicates that this IMAccount has been blocked. |
| **[publishesPresenceTo](#publishespresenceto)** | <sub>0..\*</sub> | [IMAccount](#imaccount) | Indicates that this IMAccount publishes its presence information to the other IMAccount. |
| **[requestedPresenceSubscriptionTo](#requestedpresencesubscriptionto)** | <sub>0..\*</sub> | [IMAccount](#imaccount) | Indicates that this IMAccount has requested a subscription to the presence information of the other IMAccount. |

#### Parents

 * [ContactMedium](#contactmedium) - A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter should be attached to nco:Affiliation or nco:OrganizationContact.

#### Children

 * [AudioIMAccount](#audioimaccount) - Deprecated in favour of nco:imCapabilityAudio.

#### Referenced by:

 *  **[Role](#role)** : hasIMAccount  <sub>0..\*</sub> 
 *  **[IMAccount](#imaccount)** : isAccessedBy  <sub>0..\*</sub> 
 *  **[IMAccount](#imaccount)** : publishesPresenceTo  <sub>0..\*</sub> 
 *  **[IMAccount](#imaccount)** : requestedPresenceSubscriptionTo  <sub>0..\*</sub> 




### IMCapability

Capabilities of a cetain IMAccount.

![class_imcapability_erd](images/class_imcapability_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[IMAccount](#imaccount)** : hasIMCapability  <sub>0..\*</sub> 




### IMStatusType

The status type of an IMAccount. Based on the Connection_Presence_Type enumeration of the Telepathy project: http://telepathy.freedesktop.org/spec/Connection_Interface_Simple_Presence.html#Enum:Connection_Presence_Type

![class_imstatustype_erd](images/class_imstatustype_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[IMAccount](#imaccount)** : imStatusType  <sub>0..1</sub> 




### InternationalDeliveryAddress

International Delivery Addresse. Class inspired by TYPE=intl parameter of the ADR property defined in RFC 2426 sec. 3.2.1

![class_internationaldeliveryaddress_erd](images/class_internationaldeliveryaddress_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[addressLocation](#addresslocation)** | <sub>0..1</sub> | [Resource](#resource) | The geographical location of a postal address. |
| **[contactMediumComment](#contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **[country](#country)** | <sub>0..1</sub> | string | A part of an address specyfing the country. Inspired by the seventh part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[extendedAddress](#extendedaddress)** | <sub>0..1</sub> | string | An extended part of an address. This field might be used to express parts of an address that aren't include in the name of the Contact but also aren't part of the actual location. Usually the streed address and following fields are enough for a postal letter to arrive. Examples may include ('University of California Campus building 45', 'Sears Tower 34th floor' etc.) Inspired by the second part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[locality](#locality)** | <sub>0..1</sub> | string | Locality or City. Inspired by the fourth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[pobox](#pobox)** | <sub>0..1</sub> | string | Post office box. This is the first part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[postalcode](#postalcode)** | <sub>0..1</sub> | string | Postal Code. Inspired by the sixth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[region](#region)** | <sub>0..1</sub> | string | Region. Inspired by the fifth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[streetAddress](#streetaddress)** | <sub>0..1</sub> | string | The streed address. Inspired by the third part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |

#### Parents

 * [PostalAddress](#postaladdress) - A postal address. A class aggregating the various parts of a value for the 'ADR' property as defined in RFC 2426 Sec. 3.2.1.




### IsdnNumber

An ISDN phone number. Inspired by the (TYPE=isdn) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.


#### Local class diagram

![class_isdnnumber_local](images/class_isdnnumber_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[contactMediumComment](#contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **[phoneNumber](#phonenumber)** | <sub>0..1</sub> | string | The source gives no description. |
| **[voiceMail](#voicemail)** | <sub>0..1</sub> | boolean | Indicates if the given number accepts voice mail. (e.g. there is an answering machine). Inspired by TYPE=msg parameter of the TEL property defined in RFC 2426 sec. 3.3.1 |

#### Parents

 * [VoicePhoneNumber](#voicephonenumber) - A telephone number with voice communication capabilities. Class inspired by the TYPE=voice parameter of the TEL property defined in RFC 2426 sec. 3.3.1




### MessagingNumber

A number that can accept textual messages.


#### Local class diagram

![class_messagingnumber_local](images/class_messagingnumber_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[contactMediumComment](#contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **[phoneNumber](#phonenumber)** | <sub>0..1</sub> | string | The source gives no description. |

#### Parents

 * [PhoneNumber](#phonenumber) - A telephone number.

#### Children

 * [CellPhoneNumber](#cellphonenumber) - A cellular phone number. Inspired by the (TYPE=cell) parameter of the TEL property as defined in RFC 2426 sec  3.3.1. Usually a cellular phone can accept voice calls as well as textual messages (SMS), therefore this class has two superclasses.
 * [PagerNumber](#pagernumber) - A pager phone number. Inspired by the (TYPE=pager) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.




### ModemNumber

A modem phone number. Inspired by the (TYPE=modem) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.


#### Local class diagram

![class_modemnumber_local](images/class_modemnumber_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[contactMediumComment](#contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **[phoneNumber](#phonenumber)** | <sub>0..1</sub> | string | The source gives no description. |

#### Parents

 * [PhoneNumber](#phonenumber) - A telephone number.

#### Children

 * [BbsNumber](#bbsnumber) - A Bulletin Board System (BBS) phone number. Inspired by the (TYPE=bbsl) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.




### OrganizationContact

A Contact that denotes on Organization.

![class_organizationcontact_erd](images/class_organizationcontact_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[belongsToGroup](#belongstogroup)** | <sub>0..\*</sub> | [ContactGroup](#contactgroup) | Links a Contact with a ContactGroup it belongs to. |
| **[birthDate](#birthdate)** | <sub>0..1</sub> | date | Birth date of the object represented by this Contact. An equivalent of the 'BDAY' property as defined in RFC 2426 Sec. 3.1.5. |
| **[blogUrl](#blogurl)** | <sub>0..\*</sub> | [Resource](#resource) | A Blog url. |
| **[contactUID](#contactuid)** | <sub>0..1</sub> | string | A value that represents a globally unique identifier corresponding to the individual or resource associated with the Contact. An equivalent of the 'UID' property defined in RFC 2426 Sec. 3.6.7 |
| **[end](#end)** | <sub>0..1</sub> | datetime | End datetime for the role, such as: the datetime of leaving a project or organization, datetime of ending employment, datetime of divorce. If absent or set to a date in the future, the role is currently active. |
| **[foafUrl](#foafurl)** | <sub>0..\*</sub> | [Resource](#resource) | The URL of the FOAF file. |
| **[fullname](#fullname)** | <sub>0..1</sub> | string | To specify the formatted text corresponding to the name of the object the Contact represents. An equivalent of the FN property as defined in RFC 2426 Sec. 3.1.1. |
| **[hasContactMedium](#hascontactmedium)** | <sub>0..\*</sub> | [ContactMedium](#contactmedium) | A superProperty for all properties linking a Contact to an instance of a contact medium. |
| **[hasEmailAddress](#hasemailaddress)** | <sub>0..\*</sub> | [EmailAddress](#emailaddress) | An address for electronic mail communication with the object specified by this contact. An equivalent of the 'EMAIL' property as defined in RFC 2426 Sec. 3.3.1. |
| **[hasIMAccount](#hasimaccount)** | <sub>0..\*</sub> | [IMAccount](#imaccount) | Indicates that an Instant Messaging account owned by an entity represented by this contact. |
| **[hasLocation](#haslocation)** | <sub>0..1</sub> | [Resource](#resource) | Geographical location of the contact. Inspired by the 'GEO' property specified in RFC 2426 Sec. 3.4.2 |
| **[hasPhoneNumber](#hasphonenumber)** | <sub>0..\*</sub> | [PhoneNumber](#phonenumber) | A number for telephony communication with the object represented by this Contact. An equivalent of the 'TEL' property defined in RFC 2426 Sec. 3.3.1 |
| **[hasPostalAddress](#haspostaladdress)** | <sub>0..\*</sub> | [PostalAddress](#postaladdress) | The default Address for a Contact. An equivalent of the 'ADR' property as defined in RFC 2426 Sec. 3.2.1. |
| **[key](#key)** | <sub>0..\*</sub> | [Resource](#resource) | An encryption key attached to a contact. Inspired by the KEY property defined in RFC 2426 sec. 3.7.2 |
| **[nickname](#nickname)** | <sub>0..\*</sub> | string | A nickname of the Object represented by this Contact. This is an equivalent of the 'NICKNAME' property as defined in RFC 2426 Sec. 3.1.3. |
| **[note](#note)** | <sub>0..\*</sub> | string | A note about the object represented by this Contact. An equivalent for the 'NOTE' property defined in RFC 2426 Sec. 3.6.2 |
| **[photo](#photo)** | <sub>0..\*</sub> | [Resource](#resource) | Photograph attached to a Contact. The DataObject referred to by this property is usually interpreted as an nfo:Image. Inspired by the PHOTO property defined in RFC 2426 sec. 3.1.4 |
| **[representative](#representative)** | <sub>0..\*</sub> | [Contact](#contact) | An object that represent an object represented by this Contact. Usually this property is used to link a Contact to an organization, to a contact to the representative of this organization the user directly interacts with. An equivalent for the 'AGENT' property defined in RFC 2426 Sec. 3.5.4 |
| **[sound](#sound)** | <sub>0..\*</sub> | [Resource](#resource) | Sound clip attached to a Contact. The DataObject referred to by this property is usually interpreted as an nfo:Audio. Inspired by the SOUND property defined in RFC 2425 sec. 3.6.6. |
| **[start](#start)** | <sub>0..1</sub> | datetime | Start datetime for the role, such as: the datetime of joining a project or organization, datetime of starting employment, datetime of marriage |
| **[url](#url)** | <sub>0..\*</sub> | [Resource](#resource) | A uniform resource locator associated with the given role of a Contact. Inspired by the 'URL' property defined in RFC 2426 Sec. 3.6.8. |
| **[websiteUrl](#websiteurl)** | <sub>0..\*</sub> | [Resource](#resource) | A url of a website. |
| **[logo](#logo)** | <sub>0..\*</sub> | [Resource](#resource) | Logo of a company. Inspired by the LOGO property defined in RFC 2426 sec. 3.5.3 |

#### Parents

 * [Contact](#contact) - A Contact. A piece of data that can provide means to identify or communicate with an entity.

#### Referenced by:

 *  **[Affiliation](#affiliation)** : org  <sub>0..1</sub> 




### PagerNumber

A pager phone number. Inspired by the (TYPE=pager) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.


#### Local class diagram

![class_pagernumber_local](images/class_pagernumber_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[contactMediumComment](#contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **[phoneNumber](#phonenumber)** | <sub>0..1</sub> | string | The source gives no description. |

#### Parents

 * [MessagingNumber](#messagingnumber) - A number that can accept textual messages.




### ParcelDeliveryAddress

Parcel Delivery Addresse. Class inspired by TYPE=parcel parameter of the ADR property defined in RFC 2426 sec. 3.2.1

![class_parceldeliveryaddress_erd](images/class_parceldeliveryaddress_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[addressLocation](#addresslocation)** | <sub>0..1</sub> | [Resource](#resource) | The geographical location of a postal address. |
| **[contactMediumComment](#contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **[country](#country)** | <sub>0..1</sub> | string | A part of an address specyfing the country. Inspired by the seventh part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[extendedAddress](#extendedaddress)** | <sub>0..1</sub> | string | An extended part of an address. This field might be used to express parts of an address that aren't include in the name of the Contact but also aren't part of the actual location. Usually the streed address and following fields are enough for a postal letter to arrive. Examples may include ('University of California Campus building 45', 'Sears Tower 34th floor' etc.) Inspired by the second part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[locality](#locality)** | <sub>0..1</sub> | string | Locality or City. Inspired by the fourth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[pobox](#pobox)** | <sub>0..1</sub> | string | Post office box. This is the first part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[postalcode](#postalcode)** | <sub>0..1</sub> | string | Postal Code. Inspired by the sixth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[region](#region)** | <sub>0..1</sub> | string | Region. Inspired by the fifth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[streetAddress](#streetaddress)** | <sub>0..1</sub> | string | The streed address. Inspired by the third part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |

#### Parents

 * [PostalAddress](#postaladdress) - A postal address. A class aggregating the various parts of a value for the 'ADR' property as defined in RFC 2426 Sec. 3.2.1.




### PcsNumber

Personal Communication Services Number. A class inspired by the TYPE=pcs parameter of the TEL property defined in RFC 2426 sec. 3.3.1


#### Local class diagram

![class_pcsnumber_local](images/class_pcsnumber_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[contactMediumComment](#contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **[phoneNumber](#phonenumber)** | <sub>0..1</sub> | string | The source gives no description. |
| **[voiceMail](#voicemail)** | <sub>0..1</sub> | boolean | Indicates if the given number accepts voice mail. (e.g. there is an answering machine). Inspired by TYPE=msg parameter of the TEL property defined in RFC 2426 sec. 3.3.1 |

#### Parents

 * [VoicePhoneNumber](#voicephonenumber) - A telephone number with voice communication capabilities. Class inspired by the TYPE=voice parameter of the TEL property defined in RFC 2426 sec. 3.3.1




### PersonContact

A Contact that denotes a Person. A person can have multiple Affiliations.

![class_personcontact_erd](images/class_personcontact_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[belongsToGroup](#belongstogroup)** | <sub>0..\*</sub> | [ContactGroup](#contactgroup) | Links a Contact with a ContactGroup it belongs to. |
| **[birthDate](#birthdate)** | <sub>0..1</sub> | date | Birth date of the object represented by this Contact. An equivalent of the 'BDAY' property as defined in RFC 2426 Sec. 3.1.5. |
| **[blogUrl](#blogurl)** | <sub>0..\*</sub> | [Resource](#resource) | A Blog url. |
| **[contactUID](#contactuid)** | <sub>0..1</sub> | string | A value that represents a globally unique identifier corresponding to the individual or resource associated with the Contact. An equivalent of the 'UID' property defined in RFC 2426 Sec. 3.6.7 |
| **[end](#end)** | <sub>0..1</sub> | datetime | End datetime for the role, such as: the datetime of leaving a project or organization, datetime of ending employment, datetime of divorce. If absent or set to a date in the future, the role is currently active. |
| **[foafUrl](#foafurl)** | <sub>0..\*</sub> | [Resource](#resource) | The URL of the FOAF file. |
| **[fullname](#fullname)** | <sub>0..1</sub> | string | To specify the formatted text corresponding to the name of the object the Contact represents. An equivalent of the FN property as defined in RFC 2426 Sec. 3.1.1. |
| **[hasContactMedium](#hascontactmedium)** | <sub>0..\*</sub> | [ContactMedium](#contactmedium) | A superProperty for all properties linking a Contact to an instance of a contact medium. |
| **[hasEmailAddress](#hasemailaddress)** | <sub>0..\*</sub> | [EmailAddress](#emailaddress) | An address for electronic mail communication with the object specified by this contact. An equivalent of the 'EMAIL' property as defined in RFC 2426 Sec. 3.3.1. |
| **[hasIMAccount](#hasimaccount)** | <sub>0..\*</sub> | [IMAccount](#imaccount) | Indicates that an Instant Messaging account owned by an entity represented by this contact. |
| **[hasLocation](#haslocation)** | <sub>0..1</sub> | [Resource](#resource) | Geographical location of the contact. Inspired by the 'GEO' property specified in RFC 2426 Sec. 3.4.2 |
| **[hasPhoneNumber](#hasphonenumber)** | <sub>0..\*</sub> | [PhoneNumber](#phonenumber) | A number for telephony communication with the object represented by this Contact. An equivalent of the 'TEL' property defined in RFC 2426 Sec. 3.3.1 |
| **[hasPostalAddress](#haspostaladdress)** | <sub>0..\*</sub> | [PostalAddress](#postaladdress) | The default Address for a Contact. An equivalent of the 'ADR' property as defined in RFC 2426 Sec. 3.2.1. |
| **[key](#key)** | <sub>0..\*</sub> | [Resource](#resource) | An encryption key attached to a contact. Inspired by the KEY property defined in RFC 2426 sec. 3.7.2 |
| **[nickname](#nickname)** | <sub>0..\*</sub> | string | A nickname of the Object represented by this Contact. This is an equivalent of the 'NICKNAME' property as defined in RFC 2426 Sec. 3.1.3. |
| **[note](#note)** | <sub>0..\*</sub> | string | A note about the object represented by this Contact. An equivalent for the 'NOTE' property defined in RFC 2426 Sec. 3.6.2 |
| **[photo](#photo)** | <sub>0..\*</sub> | [Resource](#resource) | Photograph attached to a Contact. The DataObject referred to by this property is usually interpreted as an nfo:Image. Inspired by the PHOTO property defined in RFC 2426 sec. 3.1.4 |
| **[representative](#representative)** | <sub>0..\*</sub> | [Contact](#contact) | An object that represent an object represented by this Contact. Usually this property is used to link a Contact to an organization, to a contact to the representative of this organization the user directly interacts with. An equivalent for the 'AGENT' property defined in RFC 2426 Sec. 3.5.4 |
| **[sound](#sound)** | <sub>0..\*</sub> | [Resource](#resource) | Sound clip attached to a Contact. The DataObject referred to by this property is usually interpreted as an nfo:Audio. Inspired by the SOUND property defined in RFC 2425 sec. 3.6.6. |
| **[start](#start)** | <sub>0..1</sub> | datetime | Start datetime for the role, such as: the datetime of joining a project or organization, datetime of starting employment, datetime of marriage |
| **[url](#url)** | <sub>0..\*</sub> | [Resource](#resource) | A uniform resource locator associated with the given role of a Contact. Inspired by the 'URL' property defined in RFC 2426 Sec. 3.6.8. |
| **[websiteUrl](#websiteurl)** | <sub>0..\*</sub> | [Resource](#resource) | A url of a website. |
| **[gender](#gender)** | <sub>0..1</sub> | [Gender](#gender) | Gender of the given contact. |
| **[hasAffiliation](#hasaffiliation)** | <sub>0..\*</sub> | [Affiliation](#affiliation) | Links a PersonContact with an Affiliation. |
| **[hobby](#hobby)** | <sub>0..\*</sub> | string | A hobby associated with a PersonContact. This property can be used to express hobbies and interests. |
| **[nameAdditional](#nameadditional)** | <sub>0..\*</sub> | string | Additional given name of an object represented by this contact. See documentation for 'nameFamily' property for details. |
| **[nameFamily](#namefamily)** | <sub>0..1</sub> | string | The family name of an Object represented by this Contact. These applies to people that have more than one given name. The 'first' one is considered 'the' given name (see nameGiven) property. All additional ones are considered 'additional' names. The name inherited from parents is the 'family name'. e.g. For Dr. John Phil Paul Stevenson Jr. M.D. A.C.P. we have contact with: honorificPrefix: 'Dr.', nameGiven: 'John', nameAdditional: 'Phil', nameAdditional: 'Paul', nameFamily: 'Stevenson', honorificSuffix: 'Jr.', honorificSuffix: 'M.D.', honorificSuffix: 'A.C.P.'. These properties form an equivalent of the compound 'N' property as defined in RFC 2426 Sec. 3.1.2 |
| **[nameGiven](#namegiven)** | <sub>0..1</sub> | string | The given name for the object represented by this Contact. See documentation for 'nameFamily' property for details. |
| **[nameHonorificPrefix](#namehonorificprefix)** | <sub>0..\*</sub> | string | A prefix for the name of the object represented by this Contact. See documentation for the 'nameFamily' property for details. |
| **[nameHonorificSuffix](#namehonorificsuffix)** | <sub>0..\*</sub> | string | A suffix for the name of the Object represented by the given object. See documentation for the 'nameFamily' for details. |

#### Parents

 * [Contact](#contact) - A Contact. A piece of data that can provide means to identify or communicate with an entity.




### PhoneNumber

A telephone number.

![class_phonenumber_erd](images/class_phonenumber_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[contactMediumComment](#contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **[phoneNumber](#phonenumber)** | <sub>0..1</sub> | string | The source gives no description. |

#### Parents

 * [ContactMedium](#contactmedium) - A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter should be attached to nco:Affiliation or nco:OrganizationContact.

#### Children

 * [FaxNumber](#faxnumber) - A fax number. Inspired by the (TYPE=fax) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.
 * [MessagingNumber](#messagingnumber) - A number that can accept textual messages.
 * [ModemNumber](#modemnumber) - A modem phone number. Inspired by the (TYPE=modem) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.
 * [VoicePhoneNumber](#voicephonenumber) - A telephone number with voice communication capabilities. Class inspired by the TYPE=voice parameter of the TEL property defined in RFC 2426 sec. 3.3.1

#### Referenced by:

 *  **[Role](#role)** : hasPhoneNumber  <sub>0..\*</sub> 




### PostalAddress

A postal address. A class aggregating the various parts of a value for the 'ADR' property as defined in RFC 2426 Sec. 3.2.1.

![class_postaladdress_erd](images/class_postaladdress_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[contactMediumComment](#contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **[addressLocation](#addresslocation)** | <sub>0..1</sub> | [Resource](#resource) | The geographical location of a postal address. |
| **[country](#country)** | <sub>0..1</sub> | string | A part of an address specyfing the country. Inspired by the seventh part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[extendedAddress](#extendedaddress)** | <sub>0..1</sub> | string | An extended part of an address. This field might be used to express parts of an address that aren't include in the name of the Contact but also aren't part of the actual location. Usually the streed address and following fields are enough for a postal letter to arrive. Examples may include ('University of California Campus building 45', 'Sears Tower 34th floor' etc.) Inspired by the second part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[locality](#locality)** | <sub>0..1</sub> | string | Locality or City. Inspired by the fourth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[pobox](#pobox)** | <sub>0..1</sub> | string | Post office box. This is the first part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[postalcode](#postalcode)** | <sub>0..1</sub> | string | Postal Code. Inspired by the sixth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[region](#region)** | <sub>0..1</sub> | string | Region. Inspired by the fifth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |
| **[streetAddress](#streetaddress)** | <sub>0..1</sub> | string | The streed address. Inspired by the third part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 |

#### Parents

 * [ContactMedium](#contactmedium) - A superclass for all contact media - ways to contact an entity represented by a Contact instance. Some of the subclasses of this class (the various kinds of telephone numbers and postal addresses) have been inspired by the values of the TYPE parameter of ADR and TEL properties defined in RFC 2426 sec. 3.2.1. and 3.3.1 respectively. Each value is represented by an appropriate subclass with two major exceptions TYPE=home and TYPE=work. They are to be expressed by the roles these contact media are attached to i.e. contact media with TYPE=home parameter are to be attached to the default role (nco:Contact or nco:PersonContact), whereas media with TYPE=work parameter should be attached to nco:Affiliation or nco:OrganizationContact.

#### Children

 * [DomesticDeliveryAddress](#domesticdeliveryaddress) - Domestic Delivery Addresse. Class inspired by TYPE=dom parameter of the ADR property defined in RFC 2426 sec. 3.2.1
 * [InternationalDeliveryAddress](#internationaldeliveryaddress) - International Delivery Addresse. Class inspired by TYPE=intl parameter of the ADR property defined in RFC 2426 sec. 3.2.1
 * [ParcelDeliveryAddress](#parceldeliveryaddress) - Parcel Delivery Addresse. Class inspired by TYPE=parcel parameter of the ADR property defined in RFC 2426 sec. 3.2.1

#### Referenced by:

 *  **[Role](#role)** : hasPostalAddress  <sub>0..\*</sub> 




### Resource

Anything that has an identifier; the root of every module.

![class_resource_erd](images/class_resource_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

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




### Role

A role played by a contact. Contacts that denote people, can have many roles (e.g. see the hasAffiliation property and Affiliation class). Contacts that denote Organizations or other Agents usually have one role.  Each role can introduce additional contact media.

![class_role_erd](images/class_role_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[blogUrl](#blogurl)** | <sub>0..\*</sub> | [Resource](#resource) | A Blog url. |
| **[end](#end)** | <sub>0..1</sub> | datetime | End datetime for the role, such as: the datetime of leaving a project or organization, datetime of ending employment, datetime of divorce. If absent or set to a date in the future, the role is currently active. |
| **[foafUrl](#foafurl)** | <sub>0..\*</sub> | [Resource](#resource) | The URL of the FOAF file. |
| **[hasContactMedium](#hascontactmedium)** | <sub>0..\*</sub> | [ContactMedium](#contactmedium) | A superProperty for all properties linking a Contact to an instance of a contact medium. |
| **[hasEmailAddress](#hasemailaddress)** | <sub>0..\*</sub> | [EmailAddress](#emailaddress) | An address for electronic mail communication with the object specified by this contact. An equivalent of the 'EMAIL' property as defined in RFC 2426 Sec. 3.3.1. |
| **[hasIMAccount](#hasimaccount)** | <sub>0..\*</sub> | [IMAccount](#imaccount) | Indicates that an Instant Messaging account owned by an entity represented by this contact. |
| **[hasPhoneNumber](#hasphonenumber)** | <sub>0..\*</sub> | [PhoneNumber](#phonenumber) | A number for telephony communication with the object represented by this Contact. An equivalent of the 'TEL' property defined in RFC 2426 Sec. 3.3.1 |
| **[hasPostalAddress](#haspostaladdress)** | <sub>0..\*</sub> | [PostalAddress](#postaladdress) | The default Address for a Contact. An equivalent of the 'ADR' property as defined in RFC 2426 Sec. 3.2.1. |
| **[start](#start)** | <sub>0..1</sub> | datetime | Start datetime for the role, such as: the datetime of joining a project or organization, datetime of starting employment, datetime of marriage |
| **[url](#url)** | <sub>0..\*</sub> | [Resource](#resource) | A uniform resource locator associated with the given role of a Contact. Inspired by the 'URL' property defined in RFC 2426 Sec. 3.6.8. |
| **[websiteUrl](#websiteurl)** | <sub>0..\*</sub> | [Resource](#resource) | A url of a website. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Children

 * [Affiliation](#affiliation) - Aggregates three properties defined in RFC2426. Originally all three were attached directly to a person. One person could have only one title and one role within one organization. This class is intended to lift this limitation.
 * [Contact](#contact) - A Contact. A piece of data that can provide means to identify or communicate with an entity.




### ~~VideoIMAccount~~ _(deprecated)_ { #videoimaccount }

Deprecated in favour of nco:imCapabilityVideo.

![class_videoimaccount_erd](images/class_videoimaccount_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[contactMediumComment](#contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **[hasIMCapability](#hasimcapability)** | <sub>0..\*</sub> | [IMCapability](#imcapability) | Indicates that an IMAccount has a certain capability. |
| **[imAccountType](#imaccounttype)** | <sub>0..1</sub> | string | Type of the IM account. This may be the name of the service that provides the IM functionality. Examples might include Jabber, ICQ, MSN etc |
| **[imID](#imid)** | <sub>0..\*</sub> | string | Identifier of the IM account. Examples of such identifier might include ICQ UINs, Jabber IDs, Skype names etc. |
| **[imNickname](#imnickname)** | <sub>0..\*</sub> | string | A nickname attached to a particular IM Account. |
| **[imStatus](#imstatus)** | <sub>0..1</sub> | string | Current status of the given IM account. When this property is set, the nco:imStatusType should also always be set. Applications should attempt to parse this property to determine the presence, only falling back to the nco:imStatusType property in the case that this property's value is unrecognised. Values for this property may include 'available', 'offline', 'busy' etc. The exact choice of them is unspecified, although it is recommended to follow the guidance of the Telepathy project when choosing a string identifier http://telepathy.freedesktop.org/spec/Connection_Interface_Simple_Presence.html#description |
| **[imStatusMessage](#imstatusmessage)** | <sub>0..1</sub> | string | A feature common in most IM systems. A message left by the user for all his/her contacts to see. |
| **[imStatusType](#imstatustype)** | <sub>0..1</sub> | [IMStatusType](#imstatustype) | Current status type of the given IM account. When this property is set, the nco:imStatus property should also always be set. Applications should attempt to parse the nco:imStatus property to determine the presence, only falling back to this property in the case that the nco:imStatus property's value is unrecognised. |
| **[isAccessedBy](#isaccessedby)** | <sub>0..\*</sub> | [IMAccount](#imaccount) | Indicates the local IMAccount by which this IMAccount is accessed. This does not imply membership of a contact list. |
| **[isBlocked](#isblocked)** | <sub>0..1</sub> | boolean | Indicates that this IMAccount has been blocked. |
| **[publishesPresenceTo](#publishespresenceto)** | <sub>0..\*</sub> | [IMAccount](#imaccount) | Indicates that this IMAccount publishes its presence information to the other IMAccount. |
| **[requestedPresenceSubscriptionTo](#requestedpresencesubscriptionto)** | <sub>0..\*</sub> | [IMAccount](#imaccount) | Indicates that this IMAccount has requested a subscription to the presence information of the other IMAccount. |

#### Parents

 * [AudioIMAccount](#audioimaccount) - Deprecated in favour of nco:imCapabilityAudio.




### VideoTelephoneNumber

A Video telephone number. A class inspired by the TYPE=video parameter of the TEL property defined in RFC 2426 sec. 3.3.1


#### Local class diagram

![class_videotelephonenumber_local](images/class_videotelephonenumber_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[contactMediumComment](#contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **[phoneNumber](#phonenumber)** | <sub>0..1</sub> | string | The source gives no description. |
| **[voiceMail](#voicemail)** | <sub>0..1</sub> | boolean | Indicates if the given number accepts voice mail. (e.g. there is an answering machine). Inspired by TYPE=msg parameter of the TEL property defined in RFC 2426 sec. 3.3.1 |

#### Parents

 * [VoicePhoneNumber](#voicephonenumber) - A telephone number with voice communication capabilities. Class inspired by the TYPE=voice parameter of the TEL property defined in RFC 2426 sec. 3.3.1




### VoicePhoneNumber

A telephone number with voice communication capabilities. Class inspired by the TYPE=voice parameter of the TEL property defined in RFC 2426 sec. 3.3.1


#### Local class diagram

![class_voicephonenumber_local](images/class_voicephonenumber_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[contactMediumComment](#contactmediumcomment)** | <sub>0..\*</sub> | string | A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) |
| **[phoneNumber](#phonenumber)** | <sub>0..1</sub> | string | The source gives no description. |
| **[voiceMail](#voicemail)** | <sub>0..1</sub> | boolean | Indicates if the given number accepts voice mail. (e.g. there is an answering machine). Inspired by TYPE=msg parameter of the TEL property defined in RFC 2426 sec. 3.3.1 |

#### Parents

 * [PhoneNumber](#phonenumber) - A telephone number.

#### Children

 * [CarPhoneNumber](#carphonenumber) - A car phone number. Inspired by the (TYPE=car) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.
 * [IsdnNumber](#isdnnumber) - An ISDN phone number. Inspired by the (TYPE=isdn) parameter of the TEL property as defined in RFC 2426 sec  3.3.1.
 * [PcsNumber](#pcsnumber) - Personal Communication Services Number. A class inspired by the TYPE=pcs parameter of the TEL property defined in RFC 2426 sec. 3.3.1
 * [VideoTelephoneNumber](#videotelephonenumber) - A Video telephone number. A class inspired by the TYPE=video parameter of the TEL property defined in RFC 2426 sec. 3.3.1

#### Used as mixin by

 * [CellPhoneNumber](#cellphonenumber) - A cellular phone number. Inspired by the (TYPE=cell) parameter of the TEL property as defined in RFC 2426 sec  3.3.1. Usually a cellular phone can accept voice calls as well as textual messages (SMS), therefore this class has two superclasses.




## Slots

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="id"></a>**id**<br/>Identifier of a resource. | <sub>1..1</sub><br/>uriorcurie | [Affiliation](#affiliation), [AudioIMAccount](#audioimaccount), [BbsNumber](#bbsnumber), [CarPhoneNumber](#carphonenumber), [CellPhoneNumber](#cellphonenumber), [Contact](#contact), [ContactGroup](#contactgroup), [ContactList](#contactlist), [ContactListDataObject](#contactlistdataobject), [ContactMedium](#contactmedium), [DomesticDeliveryAddress](#domesticdeliveryaddress), [EmailAddress](#emailaddress), [FaxNumber](#faxnumber), [Gender](#gender), [IMAccount](#imaccount), [IMCapability](#imcapability), [IMStatusType](#imstatustype), [InternationalDeliveryAddress](#internationaldeliveryaddress), [IsdnNumber](#isdnnumber), [MessagingNumber](#messagingnumber), [ModemNumber](#modemnumber), [OrganizationContact](#organizationcontact), [PagerNumber](#pagernumber), [ParcelDeliveryAddress](#parceldeliveryaddress), [PcsNumber](#pcsnumber), [PersonContact](#personcontact), [PhoneNumber](#phonenumber), [PostalAddress](#postaladdress), [Resource](#resource), [Role](#role), [VideoIMAccount](#videoimaccount), [VideoTelephoneNumber](#videotelephonenumber), [VoicePhoneNumber](#voicephonenumber) |
| <a id="addresslocation"></a>**addressLocation**<br/>The geographical location of a postal address. | <sub>0..1</sub><br/>[Resource](#resource) | [DomesticDeliveryAddress](#domesticdeliveryaddress), [InternationalDeliveryAddress](#internationaldeliveryaddress), [ParcelDeliveryAddress](#parceldeliveryaddress), [PostalAddress](#postaladdress) |
| <a id="belongstogroup"></a>**belongsToGroup**<br/>Links a Contact with a ContactGroup it belongs to. | <sub>0..\*</sub><br/>[ContactGroup](#contactgroup) | [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact) |
| <a id="birthdate"></a>**birthDate**<br/>Birth date of the object represented by this Contact. An equivalent of the 'BDAY' property as defined in RFC 2426 Sec. 3.1.5. | <sub>0..1</sub><br/>date | [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact) |
| <a id="blogurl"></a>**blogUrl**<br/>A Blog url. | <sub>0..\*</sub><br/>[Resource](#resource) | [Affiliation](#affiliation), [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact), [Role](#role) |
| <a id="contactgroupname"></a>**contactGroupName**<br/>The name of the contact group. This property was NOT defined in the VCARD standard. See documentation of the 'ContactGroup' class for details | <sub>0..1</sub><br/>string | [ContactGroup](#contactgroup) |
| <a id="contactmediumcomment"></a>**contactMediumComment**<br/>A comment about the contact medium. (Deprecated in favor of nie:comment or nao:description - based on the context) | <sub>0..\*</sub><br/>string | [AudioIMAccount](#audioimaccount), [BbsNumber](#bbsnumber), [CarPhoneNumber](#carphonenumber), [CellPhoneNumber](#cellphonenumber), [ContactMedium](#contactmedium), [DomesticDeliveryAddress](#domesticdeliveryaddress), [EmailAddress](#emailaddress), [FaxNumber](#faxnumber), [IMAccount](#imaccount), [InternationalDeliveryAddress](#internationaldeliveryaddress), [IsdnNumber](#isdnnumber), [MessagingNumber](#messagingnumber), [ModemNumber](#modemnumber), [PagerNumber](#pagernumber), [ParcelDeliveryAddress](#parceldeliveryaddress), [PcsNumber](#pcsnumber), [PhoneNumber](#phonenumber), [PostalAddress](#postaladdress), [VideoIMAccount](#videoimaccount), [VideoTelephoneNumber](#videotelephonenumber), [VoicePhoneNumber](#voicephonenumber) |
| <a id="contactuid"></a>**contactUID**<br/>A value that represents a globally unique identifier corresponding to the individual or resource associated with the Contact. An equivalent of the 'UID' property defined in RFC 2426 Sec. 3.6.7 | <sub>0..1</sub><br/>string | [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact) |
| <a id="containscontact"></a>**containsContact**<br/>A property used to group contacts into contact groups. This property was NOT defined in the VCARD standard. See documentation for the 'ContactList' class for details | <sub>0..\*</sub><br/>[ContactListDataObject](#contactlistdataobject) | [ContactList](#contactlist) |
| <a id="contributor"></a>**contributor**<br/>An entity responsible for making contributions to the content of the InformationElement. | <sub>0..\*</sub><br/>[Contact](#contact) |  |
| <a id="country"></a>**country**<br/>A part of an address specyfing the country. Inspired by the seventh part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 | <sub>0..1</sub><br/>string | [DomesticDeliveryAddress](#domesticdeliveryaddress), [InternationalDeliveryAddress](#internationaldeliveryaddress), [ParcelDeliveryAddress](#parceldeliveryaddress), [PostalAddress](#postaladdress) |
| <a id="creator"></a>**creator**<br/>Creator of an information element, an entity primarily responsible for the creation of the content of the data object. | <sub>0..\*</sub><br/>[Contact](#contact) |  |
| <a id="department"></a>**department**<br/>Department. The organizational unit within the organization. | <sub>0..\*</sub><br/>string | [Affiliation](#affiliation) |
| <a id="emailaddress"></a>**emailAddress**<br/>The source gives no description. | <sub>0..1</sub><br/>string | [EmailAddress](#emailaddress) |
| <a id="end"></a>**end**<br/>End datetime for the role, such as: the datetime of leaving a project or organization, datetime of ending employment, datetime of divorce. If absent or set to a date in the future, the role is currently active. | <sub>0..1</sub><br/>datetime | [Affiliation](#affiliation), [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact), [Role](#role) |
| <a id="extendedaddress"></a>**extendedAddress**<br/>An extended part of an address. This field might be used to express parts of an address that aren't include in the name of the Contact but also aren't part of the actual location. Usually the streed address and following fields are enough for a postal letter to arrive. Examples may include ('University of California Campus building 45', 'Sears Tower 34th floor' etc.) Inspired by the second part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 | <sub>0..1</sub><br/>string | [DomesticDeliveryAddress](#domesticdeliveryaddress), [InternationalDeliveryAddress](#internationaldeliveryaddress), [ParcelDeliveryAddress](#parceldeliveryaddress), [PostalAddress](#postaladdress) |
| <a id="foafurl"></a>**foafUrl**<br/>The URL of the FOAF file. | <sub>0..\*</sub><br/>[Resource](#resource) | [Affiliation](#affiliation), [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact), [Role](#role) |
| <a id="fullname"></a>**fullname**<br/>To specify the formatted text corresponding to the name of the object the Contact represents. An equivalent of the FN property as defined in RFC 2426 Sec. 3.1.1. | <sub>0..1</sub><br/>string | [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact) |
| <a id="gender"></a>**gender**<br/>Gender of the given contact. | <sub>0..1</sub><br/>[Gender](#gender) | [PersonContact](#personcontact) |
| <a id="hasaffiliation"></a>**hasAffiliation**<br/>Links a PersonContact with an Affiliation. | <sub>0..\*</sub><br/>[Affiliation](#affiliation) | [PersonContact](#personcontact) |
| <a id="hascontactmedium"></a>**hasContactMedium**<br/>A superProperty for all properties linking a Contact to an instance of a contact medium. | <sub>0..\*</sub><br/>[ContactMedium](#contactmedium) | [Affiliation](#affiliation), [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact), [Role](#role) |
| <a id="hasemailaddress"></a>**hasEmailAddress**<br/>An address for electronic mail communication with the object specified by this contact. An equivalent of the 'EMAIL' property as defined in RFC 2426 Sec. 3.3.1. | <sub>0..\*</sub><br/>[EmailAddress](#emailaddress) | [Affiliation](#affiliation), [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact), [Role](#role) |
| <a id="hasimaccount"></a>**hasIMAccount**<br/>Indicates that an Instant Messaging account owned by an entity represented by this contact. | <sub>0..\*</sub><br/>[IMAccount](#imaccount) | [Affiliation](#affiliation), [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact), [Role](#role) |
| <a id="hasimcapability"></a>**hasIMCapability**<br/>Indicates that an IMAccount has a certain capability. | <sub>0..\*</sub><br/>[IMCapability](#imcapability) | [AudioIMAccount](#audioimaccount), [IMAccount](#imaccount), [VideoIMAccount](#videoimaccount) |
| <a id="haslocation"></a>**hasLocation**<br/>Geographical location of the contact. Inspired by the 'GEO' property specified in RFC 2426 Sec. 3.4.2 | <sub>0..1</sub><br/>[Resource](#resource) | [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact) |
| <a id="hasphonenumber"></a>**hasPhoneNumber**<br/>A number for telephony communication with the object represented by this Contact. An equivalent of the 'TEL' property defined in RFC 2426 Sec. 3.3.1 | <sub>0..\*</sub><br/>[PhoneNumber](#phonenumber) | [Affiliation](#affiliation), [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact), [Role](#role) |
| <a id="haspostaladdress"></a>**hasPostalAddress**<br/>The default Address for a Contact. An equivalent of the 'ADR' property as defined in RFC 2426 Sec. 3.2.1. | <sub>0..\*</sub><br/>[PostalAddress](#postaladdress) | [Affiliation](#affiliation), [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact), [Role](#role) |
| <a id="hobby"></a>**hobby**<br/>A hobby associated with a PersonContact. This property can be used to express hobbies and interests. | <sub>0..\*</sub><br/>string | [PersonContact](#personcontact) |
| <a id="imaccounttype"></a>**imAccountType**<br/>Type of the IM account. This may be the name of the service that provides the IM functionality. Examples might include Jabber, ICQ, MSN etc | <sub>0..1</sub><br/>string | [AudioIMAccount](#audioimaccount), [IMAccount](#imaccount), [VideoIMAccount](#videoimaccount) |
| <a id="imid"></a>**imID**<br/>Identifier of the IM account. Examples of such identifier might include ICQ UINs, Jabber IDs, Skype names etc. | <sub>0..\*</sub><br/>string | [AudioIMAccount](#audioimaccount), [IMAccount](#imaccount), [VideoIMAccount](#videoimaccount) |
| <a id="imnickname"></a>**imNickname**<br/>A nickname attached to a particular IM Account. | <sub>0..\*</sub><br/>string | [AudioIMAccount](#audioimaccount), [IMAccount](#imaccount), [VideoIMAccount](#videoimaccount) |
| <a id="imstatus"></a>**imStatus**<br/>Current status of the given IM account. When this property is set, the nco:imStatusType should also always be set. Applications should attempt to parse this property to determine the presence, only falling back to the nco:imStatusType property in the case that this property's value is unrecognised. Values for this property may include 'available', 'offline', 'busy' etc. The exact choice of them is unspecified, although it is recommended to follow the guidance of the Telepathy project when choosing a string identifier http://telepathy.freedesktop.org/spec/Connection_Interface_Simple_Presence.html#description | <sub>0..1</sub><br/>string | [AudioIMAccount](#audioimaccount), [IMAccount](#imaccount), [VideoIMAccount](#videoimaccount) |
| <a id="imstatusmessage"></a>**imStatusMessage**<br/>A feature common in most IM systems. A message left by the user for all his/her contacts to see. | <sub>0..1</sub><br/>string | [AudioIMAccount](#audioimaccount), [IMAccount](#imaccount), [VideoIMAccount](#videoimaccount) |
| <a id="imstatustype"></a>**imStatusType**<br/>Current status type of the given IM account. When this property is set, the nco:imStatus property should also always be set. Applications should attempt to parse the nco:imStatus property to determine the presence, only falling back to this property in the case that the nco:imStatus property's value is unrecognised. | <sub>0..1</sub><br/>[IMStatusType](#imstatustype) | [AudioIMAccount](#audioimaccount), [IMAccount](#imaccount), [VideoIMAccount](#videoimaccount) |
| <a id="isaccessedby"></a>**isAccessedBy**<br/>Indicates the local IMAccount by which this IMAccount is accessed. This does not imply membership of a contact list. | <sub>0..\*</sub><br/>[IMAccount](#imaccount) | [AudioIMAccount](#audioimaccount), [IMAccount](#imaccount), [VideoIMAccount](#videoimaccount) |
| <a id="isblocked"></a>**isBlocked**<br/>Indicates that this IMAccount has been blocked. | <sub>0..1</sub><br/>boolean | [AudioIMAccount](#audioimaccount), [IMAccount](#imaccount), [VideoIMAccount](#videoimaccount) |
| <a id="key"></a>**key**<br/>An encryption key attached to a contact. Inspired by the KEY property defined in RFC 2426 sec. 3.7.2 | <sub>0..\*</sub><br/>[Resource](#resource) | [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact) |
| <a id="locality"></a>**locality**<br/>Locality or City. Inspired by the fourth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 | <sub>0..1</sub><br/>string | [DomesticDeliveryAddress](#domesticdeliveryaddress), [InternationalDeliveryAddress](#internationaldeliveryaddress), [ParcelDeliveryAddress](#parceldeliveryaddress), [PostalAddress](#postaladdress) |
| <a id="logo"></a>**logo**<br/>Logo of a company. Inspired by the LOGO property defined in RFC 2426 sec. 3.5.3 | <sub>0..\*</sub><br/>[Resource](#resource) | [OrganizationContact](#organizationcontact) |
| <a id="nameadditional"></a>**nameAdditional**<br/>Additional given name of an object represented by this contact. See documentation for 'nameFamily' property for details. | <sub>0..\*</sub><br/>string | [PersonContact](#personcontact) |
| <a id="namefamily"></a>**nameFamily**<br/>The family name of an Object represented by this Contact. These applies to people that have more than one given name. The 'first' one is considered 'the' given name (see nameGiven) property. All additional ones are considered 'additional' names. The name inherited from parents is the 'family name'. e.g. For Dr. John Phil Paul Stevenson Jr. M.D. A.C.P. we have contact with: honorificPrefix: 'Dr.', nameGiven: 'John', nameAdditional: 'Phil', nameAdditional: 'Paul', nameFamily: 'Stevenson', honorificSuffix: 'Jr.', honorificSuffix: 'M.D.', honorificSuffix: 'A.C.P.'. These properties form an equivalent of the compound 'N' property as defined in RFC 2426 Sec. 3.1.2 | <sub>0..1</sub><br/>string | [PersonContact](#personcontact) |
| <a id="namegiven"></a>**nameGiven**<br/>The given name for the object represented by this Contact. See documentation for 'nameFamily' property for details. | <sub>0..1</sub><br/>string | [PersonContact](#personcontact) |
| <a id="namehonorificprefix"></a>**nameHonorificPrefix**<br/>A prefix for the name of the object represented by this Contact. See documentation for the 'nameFamily' property for details. | <sub>0..\*</sub><br/>string | [PersonContact](#personcontact) |
| <a id="namehonorificsuffix"></a>**nameHonorificSuffix**<br/>A suffix for the name of the Object represented by the given object. See documentation for the 'nameFamily' for details. | <sub>0..\*</sub><br/>string | [PersonContact](#personcontact) |
| <a id="nickname"></a>**nickname**<br/>A nickname of the Object represented by this Contact. This is an equivalent of the 'NICKNAME' property as defined in RFC 2426 Sec. 3.1.3. | <sub>0..\*</sub><br/>string | [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact) |
| <a id="note"></a>**note**<br/>A note about the object represented by this Contact. An equivalent for the 'NOTE' property defined in RFC 2426 Sec. 3.6.2 | <sub>0..\*</sub><br/>string | [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact) |
| <a id="org"></a>**org**<br/>Name of an organization or a unit within an organization the object represented by a Contact is associated with. An equivalent of the 'ORG' property defined in RFC 2426 Sec. 3.5.5 | <sub>0..1</sub><br/>[OrganizationContact](#organizationcontact) | [Affiliation](#affiliation) |
| <a id="phonenumber"></a>**phoneNumber**<br/>The source gives no description. | <sub>0..1</sub><br/>string | [BbsNumber](#bbsnumber), [CarPhoneNumber](#carphonenumber), [CellPhoneNumber](#cellphonenumber), [FaxNumber](#faxnumber), [IsdnNumber](#isdnnumber), [MessagingNumber](#messagingnumber), [ModemNumber](#modemnumber), [PagerNumber](#pagernumber), [PcsNumber](#pcsnumber), [PhoneNumber](#phonenumber), [VideoTelephoneNumber](#videotelephonenumber), [VoicePhoneNumber](#voicephonenumber) |
| <a id="photo"></a>**photo**<br/>Photograph attached to a Contact. The DataObject referred to by this property is usually interpreted as an nfo:Image. Inspired by the PHOTO property defined in RFC 2426 sec. 3.1.4 | <sub>0..\*</sub><br/>[Resource](#resource) | [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact) |
| <a id="pobox"></a>**pobox**<br/>Post office box. This is the first part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 | <sub>0..1</sub><br/>string | [DomesticDeliveryAddress](#domesticdeliveryaddress), [InternationalDeliveryAddress](#internationaldeliveryaddress), [ParcelDeliveryAddress](#parceldeliveryaddress), [PostalAddress](#postaladdress) |
| <a id="postalcode"></a>**postalcode**<br/>Postal Code. Inspired by the sixth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 | <sub>0..1</sub><br/>string | [DomesticDeliveryAddress](#domesticdeliveryaddress), [InternationalDeliveryAddress](#internationaldeliveryaddress), [ParcelDeliveryAddress](#parceldeliveryaddress), [PostalAddress](#postaladdress) |
| <a id="publisher"></a>**publisher**<br/>An entity responsible for making the InformationElement available. | <sub>0..\*</sub><br/>[Contact](#contact) |  |
| <a id="publishespresenceto"></a>**publishesPresenceTo**<br/>Indicates that this IMAccount publishes its presence information to the other IMAccount. | <sub>0..\*</sub><br/>[IMAccount](#imaccount) | [AudioIMAccount](#audioimaccount), [IMAccount](#imaccount), [VideoIMAccount](#videoimaccount) |
| <a id="region"></a>**region**<br/>Region. Inspired by the fifth part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 | <sub>0..1</sub><br/>string | [DomesticDeliveryAddress](#domesticdeliveryaddress), [InternationalDeliveryAddress](#internationaldeliveryaddress), [ParcelDeliveryAddress](#parceldeliveryaddress), [PostalAddress](#postaladdress) |
| <a id="representative"></a>**representative**<br/>An object that represent an object represented by this Contact. Usually this property is used to link a Contact to an organization, to a contact to the representative of this organization the user directly interacts with. An equivalent for the 'AGENT' property defined in RFC 2426 Sec. 3.5.4 | <sub>0..\*</sub><br/>[Contact](#contact) | [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact) |
| <a id="requestedpresencesubscriptionto"></a>**requestedPresenceSubscriptionTo**<br/>Indicates that this IMAccount has requested a subscription to the presence information of the other IMAccount. | <sub>0..\*</sub><br/>[IMAccount](#imaccount) | [AudioIMAccount](#audioimaccount), [IMAccount](#imaccount), [VideoIMAccount](#videoimaccount) |
| <a id="role"></a>**role**<br/>Role an object represented by this contact represents in the organization. This might include 'Programmer', 'Manager', 'Sales Representative'. Be careful to avoid confusion with the title property. An equivalent of the 'ROLE' property as defined in RFC 2426. Sec. 3.5.2. Note the difference between nco:Role class and nco:role property. | <sub>0..\*</sub><br/>string | [Affiliation](#affiliation) |
| <a id="sound"></a>**sound**<br/>Sound clip attached to a Contact. The DataObject referred to by this property is usually interpreted as an nfo:Audio. Inspired by the SOUND property defined in RFC 2425 sec. 3.6.6. | <sub>0..\*</sub><br/>[Resource](#resource) | [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact) |
| <a id="start"></a>**start**<br/>Start datetime for the role, such as: the datetime of joining a project or organization, datetime of starting employment, datetime of marriage | <sub>0..1</sub><br/>datetime | [Affiliation](#affiliation), [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact), [Role](#role) |
| <a id="streetaddress"></a>**streetAddress**<br/>The streed address. Inspired by the third part of the value of the 'ADR' property as defined in RFC 2426, sec. 3.2.1 | <sub>0..1</sub><br/>string | [DomesticDeliveryAddress](#domesticdeliveryaddress), [InternationalDeliveryAddress](#internationaldeliveryaddress), [ParcelDeliveryAddress](#parceldeliveryaddress), [PostalAddress](#postaladdress) |
| <a id="title"></a>**title**<br/>The official title the object represented by this contact in an organization. E.g. 'CEO', 'Director, Research and Development', 'Junior Software Developer/Analyst' etc. An equivalent of the 'TITLE' property defined in RFC 2426 Sec. 3.5.1 | <sub>0..1</sub><br/>string | [Affiliation](#affiliation) |
| <a id="url"></a>**url**<br/>A uniform resource locator associated with the given role of a Contact. Inspired by the 'URL' property defined in RFC 2426 Sec. 3.6.8. | <sub>0..\*</sub><br/>[Resource](#resource) | [Affiliation](#affiliation), [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact), [Role](#role) |
| <a id="voicemail"></a>**voiceMail**<br/>Indicates if the given number accepts voice mail. (e.g. there is an answering machine). Inspired by TYPE=msg parameter of the TEL property defined in RFC 2426 sec. 3.3.1 | <sub>0..1</sub><br/>boolean | [CarPhoneNumber](#carphonenumber), [CellPhoneNumber](#cellphonenumber), [IsdnNumber](#isdnnumber), [PcsNumber](#pcsnumber), [VideoTelephoneNumber](#videotelephonenumber), [VoicePhoneNumber](#voicephonenumber) |
| <a id="websiteurl"></a>**websiteUrl**<br/>A url of a website. | <sub>0..\*</sub><br/>[Resource](#resource) | [Affiliation](#affiliation), [Contact](#contact), [OrganizationContact](#organizationcontact), [PersonContact](#personcontact), [Role](#role) |

## Enums


### GenderEnum

Individuals of the class Gender.

| Text | Meaning: | Description |
| --- | --- | --- |
| female | nco:female | A Female |
| male | nco:male | A Male |

### IMCapabilityEnum

Individuals of the class IMCapability.

| Text | Meaning: | Description |
| --- | --- | --- |
| imCapabilityAudio | nco:imCapabilityAudio | The source gives no description. |
| imCapabilityText | nco:imCapabilityText | The source gives no description. |
| imCapabilityVideo | nco:imCapabilityVideo | The source gives no description. |

### IMStatusTypeEnum

Individuals of the class IMStatusType.

| Text | Meaning: | Description |
| --- | --- | --- |
| IMStatusTypeAvailable | nco:IMStatusTypeAvailable | The source gives no description. |
| IMStatusTypeAway | nco:IMStatusTypeAway | The source gives no description. |
| IMStatusTypeBusy | nco:IMStatusTypeBusy | The source gives no description. |
| IMStatusTypeExtendedAway | nco:IMStatusTypeExtendedAway | The source gives no description. |
| IMStatusTypeHidden | nco:IMStatusTypeHidden | The source gives no description. |
| IMStatusTypeOffline | nco:IMStatusTypeOffline | The source gives no description. |
| IMStatusTypeUnknown | nco:IMStatusTypeUnknown | The source gives no description. |

