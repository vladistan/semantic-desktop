
# NMO


**metamodel version:** 1.12.0

**version:** 0.1.0


The NMO vocabulary, adapted from its upstream source.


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
| [NMO vocabulary](#nmo-vocabulary) | `https://w3id.org/semanticdesktop/nmo` | 7 | 0 |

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

 * [Mailbox](#mailbox) - A mailbox - container for MailboxDataObjects.
 * [MailboxDataObject](#mailboxdataobject) - An entity encountered in a mailbox. Most common interpretations for such an entity include Message or Folder
 * [Message](#message) - A message. Could be an email, instant messanging message, SMS message etc.
 * [MessageHeader](#messageheader) - An arbitrary message header.
 * [MimeEntity](#mimeentity) - A MIME entity, as defined in RFC2045, Section 2.4.

#### Referenced by:

 *  **[Email](#email)** : bcc  <sub>0..\*</sub> 
 *  **[Email](#email)** : cc  <sub>0..\*</sub> 
 *  **[Email](#email)** : emailBcc  <sub>0..\*</sub> 
 *  **[Email](#email)** : emailCc  <sub>0..\*</sub> 
 *  **[Email](#email)** : emailTo  <sub>0..\*</sub> 
 *  **[Message](#message)** : from  <sub>0..\*</sub> 
 *  **[Message](#message)** : hasAttachment  <sub>0..\*</sub> 
 *  **[Message](#message)** : messageFrom  <sub>0..1</sub> 
 *  **[Message](#message)** : messageRecipient  <sub>0..\*</sub> 
 *  **[Message](#message)** : messageReplyTo  <sub>0..1</sub> 
 *  **[Message](#message)** : messageSender  <sub>0..1</sub> 
 *  **[Message](#message)** : primaryMessageRecipient  <sub>0..\*</sub> 
 *  **[Message](#message)** : primaryRecipient  <sub>0..\*</sub> 
 *  **[Message](#message)** : recipient  <sub>0..\*</sub> 
 *  **[Message](#message)** : replyTo  <sub>0..\*</sub> 
 *  **[Message](#message)** : secondaryMessageRecipient  <sub>0..\*</sub> 
 *  **[Message](#message)** : secondaryRecipient  <sub>0..\*</sub> 
 *  **[Message](#message)** : sender  <sub>0..\*</sub> 
 *  **[Email](#email)** : to  <sub>0..\*</sub> 




## NMO vocabulary

Schema `https://w3id.org/semanticdesktop/nmo`

The NMO vocabulary, adapted from its upstream source.

| Name | Kind | Description |
| --- | --- | --- |
| [Email](#email) | Class | An email. |
| [IMMessage](#immessage) | Class | A message sent with Instant Messaging software. |
| [Mailbox](#mailbox) | Class | A mailbox - container for MailboxDataObjects. |
| [MailboxDataObject](#mailboxdataobject) | Class | An entity encountered in a mailbox. Most common interpretations for such an entity include Message or Folder |
| [Message](#message) | Class | A message. Could be an email, instant messanging message, SMS message etc. |
| [MessageHeader](#messageheader) | Class | An arbitrary message header. |
| [MimeEntity](#mimeentity) | Class | A MIME entity, as defined in RFC2045, Section 2.4. |
![section_nmo_vocabulary_erd](images/section_nmo_vocabulary_erd.svg#only-light)![section_nmo_vocabulary_erd_dark](images/section_nmo_vocabulary_erd_dark.svg#only-dark)

### Email

An email.

URI: [nmo:Email](https://w3id.org/semanticdesktop/nmo#Email)

Exact mappings: [legacy_nmo:Email](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#Email)

![class_email_erd](images/class_email_erd.svg#only-light)![class_email_erd_dark](images/class_email_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[bcc](#slot-bcc)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:emailBcc |
| **[cc](#slot-cc)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:emailCc |
| **[contentMimeType](#slot-contentmimetype)** | <sub>0..1</sub> | string | Key used to store the MIME type of the content of an object when it is different from the object's main MIME type. This value can be used, for example, to model an e-mail message whose mime type is"message/rfc822", but whose content has type "text/html". If not specified, the MIME type of the content defaults to the value specified by the 'mimeType' property. |
| **[emailBcc](#slot-emailbcc)** | <sub>0..\*</sub> | [Resource](#resource) | A Contact that is to receive a bcc of the email. A Bcc (blind carbon copy) is a copy of an email message sent to a recipient whose email address does not appear in the message. |
| **[emailCc](#slot-emailcc)** | <sub>0..\*</sub> | [Resource](#resource) | A Contact that is to receive a cc of the email. A cc (carbon copy) is a copy of an email message whose recipient appears on the recipient list, so that all other recipients are aware of it. |
| **[emailTo](#slot-emailto)** | <sub>0..\*</sub> | [Resource](#resource) | The primary intended recipient of an email. |
| **[to](#slot-to)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:emailTo |
| **Inherited from:&nbsp;[Message](#message)** |  |  |  |
| **[from](#slot-from)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:messageFrom |
| **[hasAttachment](#slot-hasattachment)** | <sub>0..\*</sub> | [Resource](#resource) | Links a message with files that were sent as attachments. |
| **[htmlMessageContent](#slot-htmlmessagecontent)** | <sub>0..\*</sub> | string | HTML representation of the body of the message. For multipart messages, all parts are concatenated into the value of this property. Attachments, whose mimeTypes are different from text/plain or message/rfc822 are considered separate DataObjects and are therefore not included in the value of this property. |
| **[inReplyTo](#slot-inreplyto)** | <sub>0..\*</sub> | [Message](#message) | Signifies that a message is a reply to another message. This feature is commonly used to link messages into conversations. Note that it is more specific than nmo:references. See RFC 2822 sec. 3.6.4 |
| **[isRead](#slot-isread)** | <sub>0..1</sub> | boolean | A flag that states the fact that a MailboxDataObject has been read. |
| **[messageFrom](#slot-messagefrom)** | <sub>0..1</sub> | [Resource](#resource) | The sender of the message |
| **[messageHeader](#slot-messageheader)** | <sub>0..\*</sub> | [MessageHeader](#messageheader) | Links the message with an arbitrary message header. |
| **[messageId](#slot-messageid)** | <sub>0..\*</sub> | string | An identifier of a message. This property has been inspired by the message-id property defined in RFC 2822, Sec. 3.6.4. It should be used for all kinds of identifiers used by various messaging applications to connect multiple messages into conversations. For email messageids, values are according to RFC2822/sec 3.6.4 and the literal value in RDF must include the brackets. |
| **[messageRecipient](#slot-messagerecipient)** | <sub>0..\*</sub> | [Resource](#resource) | A common superproperty for all properties that link a message with its recipients. Please don't use this property directly. |
| **[messageReplyTo](#slot-messagereplyto)** | <sub>0..1</sub> | [Resource](#resource) | An address where the reply should be sent. |
| **[messageSender](#slot-messagesender)** | <sub>0..\*</sub> | [Resource](#resource) | The person or agent submitting the message to the network, if other from the one given with the nmo:from property. Defined in RFC 822 sec. 4.4.2 |
| **[messageSubject](#slot-messagesubject)** | <sub>0..1</sub> | string | The subject of a message |
| **[plainTextMessageContent](#slot-plaintextmessagecontent)** | <sub>0..\*</sub> | string | Plain text representation of the body of the message. For multipart messages, all parts are concatenated into the value of this property. Attachments, whose mimeTypes are different from text/plain or message/rfc822 are considered separate DataObjects and are therefore not included in the value of this property. |
| **[primaryMessageRecipient](#slot-primarymessagerecipient)** | <sub>0..\*</sub> | [Resource](#resource) | The primary intended recipient of a message. |
| **[primaryRecipient](#slot-primaryrecipient)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of primaryMessageRecipient |
| **[receivedDate](#slot-receiveddate)** | <sub>0..1</sub> | datetime | Date when this message was received. |
| **[recipient](#slot-recipient)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:messageRecipient |
| **[references](#slot-references)** | <sub>0..\*</sub> | [Message](#message) | Signifies that a message references another message. This property is a generic one. See RFC 2822 Sec. 3.6.4 |
| **[replyTo](#slot-replyto)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:messageReplyTo |
| **[secondaryMessageRecipient](#slot-secondarymessagerecipient)** | <sub>0..\*</sub> | [Resource](#resource) | A superproperty for all "additional" recipients of a message. |
| **[secondaryRecipient](#slot-secondaryrecipient)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:secondaryMessageRecipient |
| **[sender](#slot-sender)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:messageSender |
| **[sentDate](#slot-sentdate)** | <sub>0..1</sub> | datetime | Date when this message was sent. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Message](#message) - A message. Could be an email, instant messanging message, SMS message etc. ([nmo:Message](https://w3id.org/semanticdesktop/nmo#Message))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### IMMessage

A message sent with Instant Messaging software.

URI: [nmo:IMMessage](https://w3id.org/semanticdesktop/nmo#IMMessage)

Exact mappings: [legacy_nmo:IMMessage](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#IMMessage)

![class_immessage_erd](images/class_immessage_erd.svg#only-light)![class_immessage_erd_dark](images/class_immessage_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Message](#message)** |  |  |  |
| **[from](#slot-from)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:messageFrom |
| **[hasAttachment](#slot-hasattachment)** | <sub>0..\*</sub> | [Resource](#resource) | Links a message with files that were sent as attachments. |
| **[htmlMessageContent](#slot-htmlmessagecontent)** | <sub>0..\*</sub> | string | HTML representation of the body of the message. For multipart messages, all parts are concatenated into the value of this property. Attachments, whose mimeTypes are different from text/plain or message/rfc822 are considered separate DataObjects and are therefore not included in the value of this property. |
| **[inReplyTo](#slot-inreplyto)** | <sub>0..\*</sub> | [Message](#message) | Signifies that a message is a reply to another message. This feature is commonly used to link messages into conversations. Note that it is more specific than nmo:references. See RFC 2822 sec. 3.6.4 |
| **[isRead](#slot-isread)** | <sub>0..1</sub> | boolean | A flag that states the fact that a MailboxDataObject has been read. |
| **[messageFrom](#slot-messagefrom)** | <sub>0..1</sub> | [Resource](#resource) | The sender of the message |
| **[messageHeader](#slot-messageheader)** | <sub>0..\*</sub> | [MessageHeader](#messageheader) | Links the message with an arbitrary message header. |
| **[messageId](#slot-messageid)** | <sub>0..\*</sub> | string | An identifier of a message. This property has been inspired by the message-id property defined in RFC 2822, Sec. 3.6.4. It should be used for all kinds of identifiers used by various messaging applications to connect multiple messages into conversations. For email messageids, values are according to RFC2822/sec 3.6.4 and the literal value in RDF must include the brackets. |
| **[messageRecipient](#slot-messagerecipient)** | <sub>0..\*</sub> | [Resource](#resource) | A common superproperty for all properties that link a message with its recipients. Please don't use this property directly. |
| **[messageReplyTo](#slot-messagereplyto)** | <sub>0..1</sub> | [Resource](#resource) | An address where the reply should be sent. |
| **[messageSender](#slot-messagesender)** | <sub>0..\*</sub> | [Resource](#resource) | The person or agent submitting the message to the network, if other from the one given with the nmo:from property. Defined in RFC 822 sec. 4.4.2 |
| **[messageSubject](#slot-messagesubject)** | <sub>0..1</sub> | string | The subject of a message |
| **[plainTextMessageContent](#slot-plaintextmessagecontent)** | <sub>0..\*</sub> | string | Plain text representation of the body of the message. For multipart messages, all parts are concatenated into the value of this property. Attachments, whose mimeTypes are different from text/plain or message/rfc822 are considered separate DataObjects and are therefore not included in the value of this property. |
| **[primaryMessageRecipient](#slot-primarymessagerecipient)** | <sub>0..\*</sub> | [Resource](#resource) | The primary intended recipient of a message. |
| **[primaryRecipient](#slot-primaryrecipient)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of primaryMessageRecipient |
| **[receivedDate](#slot-receiveddate)** | <sub>0..1</sub> | datetime | Date when this message was received. |
| **[recipient](#slot-recipient)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:messageRecipient |
| **[references](#slot-references)** | <sub>0..\*</sub> | [Message](#message) | Signifies that a message references another message. This property is a generic one. See RFC 2822 Sec. 3.6.4 |
| **[replyTo](#slot-replyto)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:messageReplyTo |
| **[secondaryMessageRecipient](#slot-secondarymessagerecipient)** | <sub>0..\*</sub> | [Resource](#resource) | A superproperty for all "additional" recipients of a message. |
| **[secondaryRecipient](#slot-secondaryrecipient)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:secondaryMessageRecipient |
| **[sender](#slot-sender)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:messageSender |
| **[sentDate](#slot-sentdate)** | <sub>0..1</sub> | datetime | Date when this message was sent. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Message](#message) - A message. Could be an email, instant messanging message, SMS message etc. ([nmo:Message](https://w3id.org/semanticdesktop/nmo#Message))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### Mailbox

A mailbox - container for MailboxDataObjects.

URI: [nmo:Mailbox](https://w3id.org/semanticdesktop/nmo#Mailbox)

Exact mappings: [legacy_nmo:Mailbox](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#Mailbox)

Broad mappings: [https://w3id.org/semanticdesktop/nie#InformationElement](https://w3id.org/semanticdesktop/nie#InformationElement)


#### Local class diagram

![class_mailbox_local](images/class_mailbox_local.svg#only-light)![class_mailbox_local_dark](images/class_mailbox_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### MailboxDataObject

An entity encountered in a mailbox. Most common interpretations for such an entity include Message or Folder

URI: [nmo:MailboxDataObject](https://w3id.org/semanticdesktop/nmo#MailboxDataObject)

Exact mappings: [legacy_nmo:MailboxDataObject](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#MailboxDataObject)

Broad mappings: [https://w3id.org/semanticdesktop/nie#DataObject](https://w3id.org/semanticdesktop/nie#DataObject)


#### Local class diagram

![class_mailboxdataobject_local](images/class_mailboxdataobject_local.svg#only-light)![class_mailboxdataobject_local_dark](images/class_mailboxdataobject_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### Message

A message. Could be an email, instant messanging message, SMS message etc.

URI: [nmo:Message](https://w3id.org/semanticdesktop/nmo#Message)

Exact mappings: [legacy_nmo:Message](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#Message)

Broad mappings: [https://w3id.org/semanticdesktop/nie#InformationElement](https://w3id.org/semanticdesktop/nie#InformationElement)

![class_message_erd](images/class_message_erd.svg#only-light)![class_message_erd_dark](images/class_message_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[from](#slot-from)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:messageFrom |
| **[hasAttachment](#slot-hasattachment)** | <sub>0..\*</sub> | [Resource](#resource) | Links a message with files that were sent as attachments. |
| **[htmlMessageContent](#slot-htmlmessagecontent)** | <sub>0..\*</sub> | string | HTML representation of the body of the message. For multipart messages, all parts are concatenated into the value of this property. Attachments, whose mimeTypes are different from text/plain or message/rfc822 are considered separate DataObjects and are therefore not included in the value of this property. |
| **[inReplyTo](#slot-inreplyto)** | <sub>0..\*</sub> | [Message](#message) | Signifies that a message is a reply to another message. This feature is commonly used to link messages into conversations. Note that it is more specific than nmo:references. See RFC 2822 sec. 3.6.4 |
| **[isRead](#slot-isread)** | <sub>0..1</sub> | boolean | A flag that states the fact that a MailboxDataObject has been read. |
| **[messageFrom](#slot-messagefrom)** | <sub>0..1</sub> | [Resource](#resource) | The sender of the message |
| **[messageHeader](#slot-messageheader)** | <sub>0..\*</sub> | [MessageHeader](#messageheader) | Links the message with an arbitrary message header. |
| **[messageId](#slot-messageid)** | <sub>0..\*</sub> | string | An identifier of a message. This property has been inspired by the message-id property defined in RFC 2822, Sec. 3.6.4. It should be used for all kinds of identifiers used by various messaging applications to connect multiple messages into conversations. For email messageids, values are according to RFC2822/sec 3.6.4 and the literal value in RDF must include the brackets. |
| **[messageRecipient](#slot-messagerecipient)** | <sub>0..\*</sub> | [Resource](#resource) | A common superproperty for all properties that link a message with its recipients. Please don't use this property directly. |
| **[messageReplyTo](#slot-messagereplyto)** | <sub>0..1</sub> | [Resource](#resource) | An address where the reply should be sent. |
| **[messageSender](#slot-messagesender)** | <sub>0..\*</sub> | [Resource](#resource) | The person or agent submitting the message to the network, if other from the one given with the nmo:from property. Defined in RFC 822 sec. 4.4.2 |
| **[messageSubject](#slot-messagesubject)** | <sub>0..1</sub> | string | The subject of a message |
| **[plainTextMessageContent](#slot-plaintextmessagecontent)** | <sub>0..\*</sub> | string | Plain text representation of the body of the message. For multipart messages, all parts are concatenated into the value of this property. Attachments, whose mimeTypes are different from text/plain or message/rfc822 are considered separate DataObjects and are therefore not included in the value of this property. |
| **[primaryMessageRecipient](#slot-primarymessagerecipient)** | <sub>0..\*</sub> | [Resource](#resource) | The primary intended recipient of a message. |
| **[primaryRecipient](#slot-primaryrecipient)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of primaryMessageRecipient |
| **[receivedDate](#slot-receiveddate)** | <sub>0..1</sub> | datetime | Date when this message was received. |
| **[recipient](#slot-recipient)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:messageRecipient |
| **[references](#slot-references)** | <sub>0..\*</sub> | [Message](#message) | Signifies that a message references another message. This property is a generic one. See RFC 2822 Sec. 3.6.4 |
| **[replyTo](#slot-replyto)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:messageReplyTo |
| **[secondaryMessageRecipient](#slot-secondarymessagerecipient)** | <sub>0..\*</sub> | [Resource](#resource) | A superproperty for all "additional" recipients of a message. |
| **[secondaryRecipient](#slot-secondaryrecipient)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:secondaryMessageRecipient |
| **[sender](#slot-sender)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:messageSender |
| **[sentDate](#slot-sentdate)** | <sub>0..1</sub> | datetime | Date when this message was sent. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [Email](#email) - An email.
 * [IMMessage](#immessage) - A message sent with Instant Messaging software.

#### Referenced by:

 *  **[Message](#message)** : inReplyTo  <sub>0..1</sub> 
 *  **[Message](#message)** : references  <sub>0..\*</sub> 




### MessageHeader

An arbitrary message header.

URI: [nmo:MessageHeader](https://w3id.org/semanticdesktop/nmo#MessageHeader)

Exact mappings: [legacy_nmo:MessageHeader](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#MessageHeader)

![class_messageheader_erd](images/class_messageheader_erd.svg#only-light)![class_messageheader_erd_dark](images/class_messageheader_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[headerName](#slot-headername)** | <sub>0..1</sub> | string | Name of the message header. |
| **[headerValue](#slot-headervalue)** | <sub>0..1</sub> | string | Value of the message header. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[Message](#message)** : messageHeader  <sub>0..\*</sub> 




### MimeEntity

A MIME entity, as defined in RFC2045, Section 2.4.

URI: [nmo:MimeEntity](https://w3id.org/semanticdesktop/nmo#MimeEntity)

Exact mappings: [legacy_nmo:MimeEntity](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#MimeEntity)

Broad mappings: [https://w3id.org/semanticdesktop/nie#InformationElement](https://w3id.org/semanticdesktop/nie#InformationElement)


#### Local class diagram

![class_mimeentity_local](images/class_mimeentity_local.svg#only-light)![class_mimeentity_local_dark](images/class_mimeentity_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




## Slots


### Semantic Desktop base

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="slot-id"></a>**id**<br/>Identifier of a resource.<br/>URI: [base:id](https://w3id.org/semanticdesktop/base#id) | <sub>1..1</sub><br/>uriorcurie | [Email](#email), [IMMessage](#immessage), [Mailbox](#mailbox), [MailboxDataObject](#mailboxdataobject), [Message](#message), [MessageHeader](#messageheader), [MimeEntity](#mimeentity), [Resource](#resource) |

### NMO vocabulary

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="slot-bcc"></a>**bcc**<br/>deprecated in favor of nmo:emailBcc<br/>URI: [nmo:bcc](https://w3id.org/semanticdesktop/nmo#bcc)<br/>Exact mappings: [legacy_nmo:bcc](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#bcc) | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email) |
| <a id="slot-cc"></a>**cc**<br/>deprecated in favor of nmo:emailCc<br/>URI: [nmo:cc](https://w3id.org/semanticdesktop/nmo#cc)<br/>Exact mappings: [legacy_nmo:cc](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#cc) | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email) |
| <a id="slot-contentmimetype"></a>**contentMimeType**<br/>Key used to store the MIME type of the content of an object when it is different from the object's main MIME type. This value can be used, for example, to model an e-mail message whose mime type is"message/rfc822", but whose content has type "text/html". If not specified, the MIME type of the content defaults to the value specified by the 'mimeType' property.<br/>URI: [nmo:contentMimeType](https://w3id.org/semanticdesktop/nmo#contentMimeType)<br/>Exact mappings: [legacy_nmo:contentMimeType](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#contentMimeType)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#mimeType](https://w3id.org/semanticdesktop/nie#mimeType) | <sub>0..1</sub><br/>string | [Email](#email) |
| <a id="slot-emailbcc"></a>**emailBcc**<br/>A Contact that is to receive a bcc of the email. A Bcc (blind carbon copy) is a copy of an email message sent to a recipient whose email address does not appear in the message.<br/>URI: [nmo:emailBcc](https://w3id.org/semanticdesktop/nmo#emailBcc)<br/>Exact mappings: [legacy_nmo:emailBcc](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#emailBcc) | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email) |
| <a id="slot-emailcc"></a>**emailCc**<br/>A Contact that is to receive a cc of the email. A cc (carbon copy) is a copy of an email message whose recipient appears on the recipient list, so that all other recipients are aware of it.<br/>URI: [nmo:emailCc](https://w3id.org/semanticdesktop/nmo#emailCc)<br/>Exact mappings: [legacy_nmo:emailCc](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#emailCc) | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email) |
| <a id="slot-emailto"></a>**emailTo**<br/>The primary intended recipient of an email.<br/>URI: [nmo:emailTo](https://w3id.org/semanticdesktop/nmo#emailTo)<br/>Exact mappings: [legacy_nmo:emailTo](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#emailTo) | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email) |
| <a id="slot-from"></a>**from**<br/>deprecated in favor of nmo:messageFrom<br/>URI: [nmo:from](https://w3id.org/semanticdesktop/nmo#from)<br/>Exact mappings: [legacy_nmo:from](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#from) | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="slot-hasattachment"></a>**hasAttachment**<br/>Links a message with files that were sent as attachments.<br/>URI: [nmo:hasAttachment](https://w3id.org/semanticdesktop/nmo#hasAttachment)<br/>Exact mappings: [legacy_nmo:hasAttachment](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#hasAttachment)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#hasPart](https://w3id.org/semanticdesktop/nie#hasPart) | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="slot-headername"></a>**headerName**<br/>Name of the message header.<br/>URI: [nmo:headerName](https://w3id.org/semanticdesktop/nmo#headerName)<br/>Exact mappings: [legacy_nmo:headerName](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#headerName) | <sub>0..1</sub><br/>string | [MessageHeader](#messageheader) |
| <a id="slot-headervalue"></a>**headerValue**<br/>Value of the message header.<br/>URI: [nmo:headerValue](https://w3id.org/semanticdesktop/nmo#headerValue)<br/>Exact mappings: [legacy_nmo:headerValue](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#headerValue) | <sub>0..1</sub><br/>string | [MessageHeader](#messageheader) |
| <a id="slot-htmlmessagecontent"></a>**htmlMessageContent**<br/>HTML representation of the body of the message. For multipart messages, all parts are concatenated into the value of this property. Attachments, whose mimeTypes are different from text/plain or message/rfc822 are considered separate DataObjects and are therefore not included in the value of this property.<br/>URI: [nmo:htmlMessageContent](https://w3id.org/semanticdesktop/nmo#htmlMessageContent)<br/>Exact mappings: [legacy_nmo:htmlMessageContent](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#htmlMessageContent)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#htmlContent](https://w3id.org/semanticdesktop/nie#htmlContent) | <sub>0..\*</sub><br/>string | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="slot-inreplyto"></a>**inReplyTo**<br/>Signifies that a message is a reply to another message. This feature is commonly used to link messages into conversations. Note that it is more specific than nmo:references. See RFC 2822 sec. 3.6.4<br/>URI: [nmo:inReplyTo](https://w3id.org/semanticdesktop/nmo#inReplyTo)<br/>Exact mappings: [legacy_nmo:inReplyTo](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#inReplyTo) | <sub>0..\*</sub><br/>[Message](#message) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="slot-isread"></a>**isRead**<br/>A flag that states the fact that a MailboxDataObject has been read.<br/>URI: [nmo:isRead](https://w3id.org/semanticdesktop/nmo#isRead)<br/>Exact mappings: [legacy_nmo:isRead](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#isRead) | <sub>0..1</sub><br/>boolean | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="slot-messagefrom"></a>**messageFrom**<br/>The sender of the message<br/>URI: [nmo:messageFrom](https://w3id.org/semanticdesktop/nmo#messageFrom)<br/>Exact mappings: [legacy_nmo:messageFrom](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#messageFrom) | <sub>0..1</sub><br/>[Resource](#resource) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="slot-messageheader"></a>**messageHeader**<br/>Links the message with an arbitrary message header.<br/>URI: [nmo:messageHeader](https://w3id.org/semanticdesktop/nmo#messageHeader)<br/>Exact mappings: [legacy_nmo:messageHeader](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#messageHeader) | <sub>0..\*</sub><br/>[MessageHeader](#messageheader) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="slot-messageid"></a>**messageId**<br/>An identifier of a message. This property has been inspired by the message-id property defined in RFC 2822, Sec. 3.6.4. It should be used for all kinds of identifiers used by various messaging applications to connect multiple messages into conversations. For email messageids, values are according to RFC2822/sec 3.6.4 and the literal value in RDF must include the brackets.<br/>URI: [nmo:messageId](https://w3id.org/semanticdesktop/nmo#messageId)<br/>Exact mappings: [legacy_nmo:messageId](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#messageId)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#identifier](https://w3id.org/semanticdesktop/nie#identifier) | <sub>0..\*</sub><br/>string | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="slot-messagerecipient"></a>**messageRecipient**<br/>A common superproperty for all properties that link a message with its recipients. Please don't use this property directly.<br/>URI: [nmo:messageRecipient](https://w3id.org/semanticdesktop/nmo#messageRecipient)<br/>Exact mappings: [legacy_nmo:messageRecipient](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#messageRecipient) | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="slot-messagereplyto"></a>**messageReplyTo**<br/>An address where the reply should be sent.<br/>URI: [nmo:messageReplyTo](https://w3id.org/semanticdesktop/nmo#messageReplyTo)<br/>Exact mappings: [legacy_nmo:messageReplyTo](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#messageReplyTo) | <sub>0..1</sub><br/>[Resource](#resource) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="slot-messagesender"></a>**messageSender**<br/>The person or agent submitting the message to the network, if other from the one given with the nmo:from property. Defined in RFC 822 sec. 4.4.2<br/>URI: [nmo:messageSender](https://w3id.org/semanticdesktop/nmo#messageSender)<br/>Exact mappings: [legacy_nmo:messageSender](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#messageSender) | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="slot-messagesubject"></a>**messageSubject**<br/>The subject of a message<br/>URI: [nmo:messageSubject](https://w3id.org/semanticdesktop/nmo#messageSubject)<br/>Exact mappings: [legacy_nmo:messageSubject](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#messageSubject)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#subject](https://w3id.org/semanticdesktop/nie#subject) | <sub>0..1</sub><br/>string | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="slot-plaintextmessagecontent"></a>**plainTextMessageContent**<br/>Plain text representation of the body of the message. For multipart messages, all parts are concatenated into the value of this property. Attachments, whose mimeTypes are different from text/plain or message/rfc822 are considered separate DataObjects and are therefore not included in the value of this property.<br/>URI: [nmo:plainTextMessageContent](https://w3id.org/semanticdesktop/nmo#plainTextMessageContent)<br/>Exact mappings: [legacy_nmo:plainTextMessageContent](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#plainTextMessageContent)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#plainTextContent](https://w3id.org/semanticdesktop/nie#plainTextContent) | <sub>0..\*</sub><br/>string | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="slot-primarymessagerecipient"></a>**primaryMessageRecipient**<br/>The primary intended recipient of a message.<br/>URI: [nmo:primaryMessageRecipient](https://w3id.org/semanticdesktop/nmo#primaryMessageRecipient)<br/>Exact mappings: [legacy_nmo:primaryMessageRecipient](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#primaryMessageRecipient) | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="slot-primaryrecipient"></a>**primaryRecipient**<br/>deprecated in favor of primaryMessageRecipient<br/>URI: [nmo:primaryRecipient](https://w3id.org/semanticdesktop/nmo#primaryRecipient)<br/>Exact mappings: [legacy_nmo:primaryRecipient](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#primaryRecipient) | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="slot-receiveddate"></a>**receivedDate**<br/>Date when this message was received.<br/>URI: [nmo:receivedDate](https://w3id.org/semanticdesktop/nmo#receivedDate)<br/>Exact mappings: [legacy_nmo:receivedDate](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#receivedDate)<br/>Broad mappings: [http://purl.org/dc/elements/1.1/date](http://purl.org/dc/elements/1.1/date) | <sub>0..1</sub><br/>datetime | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="slot-recipient"></a>**recipient**<br/>deprecated in favor of nmo:messageRecipient<br/>URI: [nmo:recipient](https://w3id.org/semanticdesktop/nmo#recipient)<br/>Exact mappings: [legacy_nmo:recipient](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#recipient) | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="slot-references"></a>**references**<br/>Signifies that a message references another message. This property is a generic one. See RFC 2822 Sec. 3.6.4<br/>URI: [nmo:references](https://w3id.org/semanticdesktop/nmo#references)<br/>Exact mappings: [legacy_nmo:references](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#references) | <sub>0..\*</sub><br/>[Message](#message) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="slot-replyto"></a>**replyTo**<br/>deprecated in favor of nmo:messageReplyTo<br/>URI: [nmo:replyTo](https://w3id.org/semanticdesktop/nmo#replyTo)<br/>Exact mappings: [legacy_nmo:replyTo](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#replyTo) | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="slot-secondarymessagerecipient"></a>**secondaryMessageRecipient**<br/>A superproperty for all "additional" recipients of a message.<br/>URI: [nmo:secondaryMessageRecipient](https://w3id.org/semanticdesktop/nmo#secondaryMessageRecipient)<br/>Exact mappings: [legacy_nmo:secondaryMessageRecipient](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#secondaryMessageRecipient) | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="slot-secondaryrecipient"></a>**secondaryRecipient**<br/>deprecated in favor of nmo:secondaryMessageRecipient<br/>URI: [nmo:secondaryRecipient](https://w3id.org/semanticdesktop/nmo#secondaryRecipient)<br/>Exact mappings: [legacy_nmo:secondaryRecipient](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#secondaryRecipient) | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="slot-sender"></a>**sender**<br/>deprecated in favor of nmo:messageSender<br/>URI: [nmo:sender](https://w3id.org/semanticdesktop/nmo#sender)<br/>Exact mappings: [legacy_nmo:sender](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#sender) | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="slot-sentdate"></a>**sentDate**<br/>Date when this message was sent.<br/>URI: [nmo:sentDate](https://w3id.org/semanticdesktop/nmo#sentDate)<br/>Exact mappings: [legacy_nmo:sentDate](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#sentDate)<br/>Broad mappings: [http://purl.org/dc/elements/1.1/date](http://purl.org/dc/elements/1.1/date), [https://w3id.org/semanticdesktop/nie#contentCreated](https://w3id.org/semanticdesktop/nie#contentCreated) | <sub>0..1</sub><br/>datetime | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="slot-to"></a>**to**<br/>deprecated in favor of nmo:emailTo<br/>URI: [nmo:to](https://w3id.org/semanticdesktop/nmo#to)<br/>Exact mappings: [legacy_nmo:to](http://www.semanticdesktop.org/ontologies/2007/03/22/nmo#to) | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email) |

