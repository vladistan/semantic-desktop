
# NMO


**metamodel version:** 1.12.0

**version:** 0.1.0


The NMO vocabulary, adapted from its upstream source.


## Class Diagram

![class_diagram](images/class_diagram.svg)

## ERD Diagram

![erd_diagram](images/erd_diagram.svg)

## Classes


### Email

An email.

![class_email_erd](images/class_email_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[from](#from)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:messageFrom |
| **[hasAttachment](#hasattachment)** | <sub>0..\*</sub> | [Resource](#resource) | Links a message with files that were sent as attachments. |
| **[htmlMessageContent](#htmlmessagecontent)** | <sub>0..\*</sub> | string | HTML representation of the body of the message. For multipart messages, all parts are concatenated into the value of this property. Attachments, whose mimeTypes are different from text/plain or message/rfc822 are considered separate DataObjects and are therefore not included in the value of this property. |
| **[inReplyTo](#inreplyto)** | <sub>0..\*</sub> | [Message](#message) | Signifies that a message is a reply to another message. This feature is commonly used to link messages into conversations. Note that it is more specific than nmo:references. See RFC 2822 sec. 3.6.4 |
| **[isRead](#isread)** | <sub>0..1</sub> | boolean | A flag that states the fact that a MailboxDataObject has been read. |
| **[messageFrom](#messagefrom)** | <sub>0..1</sub> | [Resource](#resource) | The sender of the message |
| **[messageHeader](#messageheader)** | <sub>0..\*</sub> | [MessageHeader](#messageheader) | Links the message with an arbitrary message header. |
| **[messageId](#messageid)** | <sub>0..\*</sub> | string | An identifier of a message. This property has been inspired by the message-id property defined in RFC 2822, Sec. 3.6.4. It should be used for all kinds of identifiers used by various messaging applications to connect multiple messages into conversations. For email messageids, values are according to RFC2822/sec 3.6.4 and the literal value in RDF must include the brackets. |
| **[messageRecipient](#messagerecipient)** | <sub>0..\*</sub> | [Resource](#resource) | A common superproperty for all properties that link a message with its recipients. Please don't use this property directly. |
| **[messageReplyTo](#messagereplyto)** | <sub>0..1</sub> | [Resource](#resource) | An address where the reply should be sent. |
| **[messageSender](#messagesender)** | <sub>0..\*</sub> | [Resource](#resource) | The person or agent submitting the message to the network, if other from the one given with the nmo:from property. Defined in RFC 822 sec. 4.4.2 |
| **[messageSubject](#messagesubject)** | <sub>0..1</sub> | string | The subject of a message |
| **[plainTextMessageContent](#plaintextmessagecontent)** | <sub>0..\*</sub> | string | Plain text representation of the body of the message. For multipart messages, all parts are concatenated into the value of this property. Attachments, whose mimeTypes are different from text/plain or message/rfc822 are considered separate DataObjects and are therefore not included in the value of this property. |
| **[primaryMessageRecipient](#primarymessagerecipient)** | <sub>0..\*</sub> | [Resource](#resource) | The primary intended recipient of a message. |
| **[primaryRecipient](#primaryrecipient)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of primaryMessageRecipient |
| **[receivedDate](#receiveddate)** | <sub>0..1</sub> | datetime | Date when this message was received. |
| **[recipient](#recipient)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:messageRecipient |
| **[references](#references)** | <sub>0..\*</sub> | [Message](#message) | Signifies that a message references another message. This property is a generic one. See RFC 2822 Sec. 3.6.4 |
| **[replyTo](#replyto)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:messageReplyTo |
| **[secondaryMessageRecipient](#secondarymessagerecipient)** | <sub>0..\*</sub> | [Resource](#resource) | A superproperty for all "additional" recipients of a message. |
| **[secondaryRecipient](#secondaryrecipient)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:secondaryMessageRecipient |
| **[sender](#sender)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:messageSender |
| **[sentDate](#sentdate)** | <sub>0..1</sub> | datetime | Date when this message was sent. |
| **[bcc](#bcc)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:emailBcc |
| **[cc](#cc)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:emailCc |
| **[contentMimeType](#contentmimetype)** | <sub>0..1</sub> | string | Key used to store the MIME type of the content of an object when it is different from the object's main MIME type. This value can be used, for example, to model an e-mail message whose mime type is"message/rfc822", but whose content has type "text/html". If not specified, the MIME type of the content defaults to the value specified by the 'mimeType' property. |
| **[emailBcc](#emailbcc)** | <sub>0..\*</sub> | [Resource](#resource) | A Contact that is to receive a bcc of the email. A Bcc (blind carbon copy) is a copy of an email message sent to a recipient whose email address does not appear in the message. |
| **[emailCc](#emailcc)** | <sub>0..\*</sub> | [Resource](#resource) | A Contact that is to receive a cc of the email. A cc (carbon copy) is a copy of an email message whose recipient appears on the recipient list, so that all other recipients are aware of it. |
| **[emailTo](#emailto)** | <sub>0..\*</sub> | [Resource](#resource) | The primary intended recipient of an email. |
| **[to](#to)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:emailTo |

#### Parents

 * [Message](#message) - A message. Could be an email, instant messanging message, SMS message etc.




### IMMessage

A message sent with Instant Messaging software.

![class_immessage_erd](images/class_immessage_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[from](#from)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:messageFrom |
| **[hasAttachment](#hasattachment)** | <sub>0..\*</sub> | [Resource](#resource) | Links a message with files that were sent as attachments. |
| **[htmlMessageContent](#htmlmessagecontent)** | <sub>0..\*</sub> | string | HTML representation of the body of the message. For multipart messages, all parts are concatenated into the value of this property. Attachments, whose mimeTypes are different from text/plain or message/rfc822 are considered separate DataObjects and are therefore not included in the value of this property. |
| **[inReplyTo](#inreplyto)** | <sub>0..\*</sub> | [Message](#message) | Signifies that a message is a reply to another message. This feature is commonly used to link messages into conversations. Note that it is more specific than nmo:references. See RFC 2822 sec. 3.6.4 |
| **[isRead](#isread)** | <sub>0..1</sub> | boolean | A flag that states the fact that a MailboxDataObject has been read. |
| **[messageFrom](#messagefrom)** | <sub>0..1</sub> | [Resource](#resource) | The sender of the message |
| **[messageHeader](#messageheader)** | <sub>0..\*</sub> | [MessageHeader](#messageheader) | Links the message with an arbitrary message header. |
| **[messageId](#messageid)** | <sub>0..\*</sub> | string | An identifier of a message. This property has been inspired by the message-id property defined in RFC 2822, Sec. 3.6.4. It should be used for all kinds of identifiers used by various messaging applications to connect multiple messages into conversations. For email messageids, values are according to RFC2822/sec 3.6.4 and the literal value in RDF must include the brackets. |
| **[messageRecipient](#messagerecipient)** | <sub>0..\*</sub> | [Resource](#resource) | A common superproperty for all properties that link a message with its recipients. Please don't use this property directly. |
| **[messageReplyTo](#messagereplyto)** | <sub>0..1</sub> | [Resource](#resource) | An address where the reply should be sent. |
| **[messageSender](#messagesender)** | <sub>0..\*</sub> | [Resource](#resource) | The person or agent submitting the message to the network, if other from the one given with the nmo:from property. Defined in RFC 822 sec. 4.4.2 |
| **[messageSubject](#messagesubject)** | <sub>0..1</sub> | string | The subject of a message |
| **[plainTextMessageContent](#plaintextmessagecontent)** | <sub>0..\*</sub> | string | Plain text representation of the body of the message. For multipart messages, all parts are concatenated into the value of this property. Attachments, whose mimeTypes are different from text/plain or message/rfc822 are considered separate DataObjects and are therefore not included in the value of this property. |
| **[primaryMessageRecipient](#primarymessagerecipient)** | <sub>0..\*</sub> | [Resource](#resource) | The primary intended recipient of a message. |
| **[primaryRecipient](#primaryrecipient)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of primaryMessageRecipient |
| **[receivedDate](#receiveddate)** | <sub>0..1</sub> | datetime | Date when this message was received. |
| **[recipient](#recipient)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:messageRecipient |
| **[references](#references)** | <sub>0..\*</sub> | [Message](#message) | Signifies that a message references another message. This property is a generic one. See RFC 2822 Sec. 3.6.4 |
| **[replyTo](#replyto)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:messageReplyTo |
| **[secondaryMessageRecipient](#secondarymessagerecipient)** | <sub>0..\*</sub> | [Resource](#resource) | A superproperty for all "additional" recipients of a message. |
| **[secondaryRecipient](#secondaryrecipient)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:secondaryMessageRecipient |
| **[sender](#sender)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:messageSender |
| **[sentDate](#sentdate)** | <sub>0..1</sub> | datetime | Date when this message was sent. |

#### Parents

 * [Message](#message) - A message. Could be an email, instant messanging message, SMS message etc.




### Mailbox

A mailbox - container for MailboxDataObjects.


#### Local class diagram

![class_mailbox_local](images/class_mailbox_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.




### MailboxDataObject

An entity encountered in a mailbox. Most common interpretations for such an entity include Message or Folder


#### Local class diagram

![class_mailboxdataobject_local](images/class_mailboxdataobject_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.




### Message

A message. Could be an email, instant messanging message, SMS message etc.

![class_message_erd](images/class_message_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[from](#from)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:messageFrom |
| **[hasAttachment](#hasattachment)** | <sub>0..\*</sub> | [Resource](#resource) | Links a message with files that were sent as attachments. |
| **[htmlMessageContent](#htmlmessagecontent)** | <sub>0..\*</sub> | string | HTML representation of the body of the message. For multipart messages, all parts are concatenated into the value of this property. Attachments, whose mimeTypes are different from text/plain or message/rfc822 are considered separate DataObjects and are therefore not included in the value of this property. |
| **[inReplyTo](#inreplyto)** | <sub>0..\*</sub> | [Message](#message) | Signifies that a message is a reply to another message. This feature is commonly used to link messages into conversations. Note that it is more specific than nmo:references. See RFC 2822 sec. 3.6.4 |
| **[isRead](#isread)** | <sub>0..1</sub> | boolean | A flag that states the fact that a MailboxDataObject has been read. |
| **[messageFrom](#messagefrom)** | <sub>0..1</sub> | [Resource](#resource) | The sender of the message |
| **[messageHeader](#messageheader)** | <sub>0..\*</sub> | [MessageHeader](#messageheader) | Links the message with an arbitrary message header. |
| **[messageId](#messageid)** | <sub>0..\*</sub> | string | An identifier of a message. This property has been inspired by the message-id property defined in RFC 2822, Sec. 3.6.4. It should be used for all kinds of identifiers used by various messaging applications to connect multiple messages into conversations. For email messageids, values are according to RFC2822/sec 3.6.4 and the literal value in RDF must include the brackets. |
| **[messageRecipient](#messagerecipient)** | <sub>0..\*</sub> | [Resource](#resource) | A common superproperty for all properties that link a message with its recipients. Please don't use this property directly. |
| **[messageReplyTo](#messagereplyto)** | <sub>0..1</sub> | [Resource](#resource) | An address where the reply should be sent. |
| **[messageSender](#messagesender)** | <sub>0..\*</sub> | [Resource](#resource) | The person or agent submitting the message to the network, if other from the one given with the nmo:from property. Defined in RFC 822 sec. 4.4.2 |
| **[messageSubject](#messagesubject)** | <sub>0..1</sub> | string | The subject of a message |
| **[plainTextMessageContent](#plaintextmessagecontent)** | <sub>0..\*</sub> | string | Plain text representation of the body of the message. For multipart messages, all parts are concatenated into the value of this property. Attachments, whose mimeTypes are different from text/plain or message/rfc822 are considered separate DataObjects and are therefore not included in the value of this property. |
| **[primaryMessageRecipient](#primarymessagerecipient)** | <sub>0..\*</sub> | [Resource](#resource) | The primary intended recipient of a message. |
| **[primaryRecipient](#primaryrecipient)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of primaryMessageRecipient |
| **[receivedDate](#receiveddate)** | <sub>0..1</sub> | datetime | Date when this message was received. |
| **[recipient](#recipient)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:messageRecipient |
| **[references](#references)** | <sub>0..\*</sub> | [Message](#message) | Signifies that a message references another message. This property is a generic one. See RFC 2822 Sec. 3.6.4 |
| **[replyTo](#replyto)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:messageReplyTo |
| **[secondaryMessageRecipient](#secondarymessagerecipient)** | <sub>0..\*</sub> | [Resource](#resource) | A superproperty for all "additional" recipients of a message. |
| **[secondaryRecipient](#secondaryrecipient)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:secondaryMessageRecipient |
| **[sender](#sender)** | <sub>0..\*</sub> | [Resource](#resource) | deprecated in favor of nmo:messageSender |
| **[sentDate](#sentdate)** | <sub>0..1</sub> | datetime | Date when this message was sent. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Children

 * [Email](#email) - An email.
 * [IMMessage](#immessage) - A message sent with Instant Messaging software.

#### Referenced by:

 *  **[Message](#message)** : inReplyTo  <sub>0..1</sub> 
 *  **[Message](#message)** : references  <sub>0..\*</sub> 




### MessageHeader

An arbitrary message header.

![class_messageheader_erd](images/class_messageheader_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[headerName](#headername)** | <sub>0..1</sub> | string | Name of the message header. |
| **[headerValue](#headervalue)** | <sub>0..1</sub> | string | Value of the message header. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[Message](#message)** : messageHeader  <sub>0..\*</sub> 




### MimeEntity

A MIME entity, as defined in RFC2045, Section 2.4.


#### Local class diagram

![class_mimeentity_local](images/class_mimeentity_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.




### Resource

Anything that has an identifier; the root of every module.

![class_resource_erd](images/class_resource_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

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




## Slots

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="id"></a>**id**<br/>Identifier of a resource. | <sub>1..1</sub><br/>uriorcurie | [Email](#email), [IMMessage](#immessage), [Mailbox](#mailbox), [MailboxDataObject](#mailboxdataobject), [Message](#message), [MessageHeader](#messageheader), [MimeEntity](#mimeentity), [Resource](#resource) |
| <a id="bcc"></a>**bcc**<br/>deprecated in favor of nmo:emailBcc | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email) |
| <a id="cc"></a>**cc**<br/>deprecated in favor of nmo:emailCc | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email) |
| <a id="contentmimetype"></a>**contentMimeType**<br/>Key used to store the MIME type of the content of an object when it is different from the object's main MIME type. This value can be used, for example, to model an e-mail message whose mime type is"message/rfc822", but whose content has type "text/html". If not specified, the MIME type of the content defaults to the value specified by the 'mimeType' property. | <sub>0..1</sub><br/>string | [Email](#email) |
| <a id="emailbcc"></a>**emailBcc**<br/>A Contact that is to receive a bcc of the email. A Bcc (blind carbon copy) is a copy of an email message sent to a recipient whose email address does not appear in the message. | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email) |
| <a id="emailcc"></a>**emailCc**<br/>A Contact that is to receive a cc of the email. A cc (carbon copy) is a copy of an email message whose recipient appears on the recipient list, so that all other recipients are aware of it. | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email) |
| <a id="emailto"></a>**emailTo**<br/>The primary intended recipient of an email. | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email) |
| <a id="from"></a>**from**<br/>deprecated in favor of nmo:messageFrom | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="hasattachment"></a>**hasAttachment**<br/>Links a message with files that were sent as attachments. | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="headername"></a>**headerName**<br/>Name of the message header. | <sub>0..1</sub><br/>string | [MessageHeader](#messageheader) |
| <a id="headervalue"></a>**headerValue**<br/>Value of the message header. | <sub>0..1</sub><br/>string | [MessageHeader](#messageheader) |
| <a id="htmlmessagecontent"></a>**htmlMessageContent**<br/>HTML representation of the body of the message. For multipart messages, all parts are concatenated into the value of this property. Attachments, whose mimeTypes are different from text/plain or message/rfc822 are considered separate DataObjects and are therefore not included in the value of this property. | <sub>0..\*</sub><br/>string | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="inreplyto"></a>**inReplyTo**<br/>Signifies that a message is a reply to another message. This feature is commonly used to link messages into conversations. Note that it is more specific than nmo:references. See RFC 2822 sec. 3.6.4 | <sub>0..1</sub><br/>[Message](#message) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="isread"></a>**isRead**<br/>A flag that states the fact that a MailboxDataObject has been read. | <sub>0..1</sub><br/>boolean | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="messagefrom"></a>**messageFrom**<br/>The sender of the message | <sub>0..1</sub><br/>[Resource](#resource) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="messageheader"></a>**messageHeader**<br/>Links the message with an arbitrary message header. | <sub>0..\*</sub><br/>[MessageHeader](#messageheader) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="messageid"></a>**messageId**<br/>An identifier of a message. This property has been inspired by the message-id property defined in RFC 2822, Sec. 3.6.4. It should be used for all kinds of identifiers used by various messaging applications to connect multiple messages into conversations. For email messageids, values are according to RFC2822/sec 3.6.4 and the literal value in RDF must include the brackets. | <sub>0..\*</sub><br/>string | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="messagerecipient"></a>**messageRecipient**<br/>A common superproperty for all properties that link a message with its recipients. Please don't use this property directly. | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="messagereplyto"></a>**messageReplyTo**<br/>An address where the reply should be sent. | <sub>0..1</sub><br/>[Resource](#resource) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="messagesender"></a>**messageSender**<br/>The person or agent submitting the message to the network, if other from the one given with the nmo:from property. Defined in RFC 822 sec. 4.4.2 | <sub>0..1</sub><br/>[Resource](#resource) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="messagesubject"></a>**messageSubject**<br/>The subject of a message | <sub>0..1</sub><br/>string | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="plaintextmessagecontent"></a>**plainTextMessageContent**<br/>Plain text representation of the body of the message. For multipart messages, all parts are concatenated into the value of this property. Attachments, whose mimeTypes are different from text/plain or message/rfc822 are considered separate DataObjects and are therefore not included in the value of this property. | <sub>0..\*</sub><br/>string | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="primarymessagerecipient"></a>**primaryMessageRecipient**<br/>The primary intended recipient of a message. | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="primaryrecipient"></a>**primaryRecipient**<br/>deprecated in favor of primaryMessageRecipient | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="receiveddate"></a>**receivedDate**<br/>Date when this message was received. | <sub>0..1</sub><br/>datetime | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="recipient"></a>**recipient**<br/>deprecated in favor of nmo:messageRecipient | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="references"></a>**references**<br/>Signifies that a message references another message. This property is a generic one. See RFC 2822 Sec. 3.6.4 | <sub>0..\*</sub><br/>[Message](#message) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="replyto"></a>**replyTo**<br/>deprecated in favor of nmo:messageReplyTo | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="secondarymessagerecipient"></a>**secondaryMessageRecipient**<br/>A superproperty for all "additional" recipients of a message. | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="secondaryrecipient"></a>**secondaryRecipient**<br/>deprecated in favor of nmo:secondaryMessageRecipient | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="sender"></a>**sender**<br/>deprecated in favor of nmo:messageSender | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="sentdate"></a>**sentDate**<br/>Date when this message was sent. | <sub>0..1</sub><br/>datetime | [Email](#email), [IMMessage](#immessage), [Message](#message) |
| <a id="to"></a>**to**<br/>deprecated in favor of nmo:emailTo | <sub>0..\*</sub><br/>[Resource](#resource) | [Email](#email) |

