
# NID3


**metamodel version:** 1.12.0

**version:** 0.1.0


The NID3 vocabulary, adapted from its upstream source.


## Class Diagram

![class_diagram](images/class_diagram.svg)

## ERD Diagram

![erd_diagram](images/erd_diagram.svg)

## Classes


### ID3Audio

A File annotated with ID3 tags. Implementation notes: use nie:title for the actual name of the piece (TIT2, the 'Title/Songname/Content description' frame); use nie:language for the languages of the text or lyrics spoken or sung in the audio (TLAN, the 'Language(s)' frame); use nie:comment for any kind of full text information that does not fit in any other frame (COMM frame).

![class_id3audio_erd](images/class_id3audio_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[albumTitle](#albumtitle)** | <sub>0..\*</sub> | string | TALB The 'Album/Movie/Show title' frame is intended for the title of the recording(/source of sound) which the audio in the file is taken from. |
| **[attachedPicture](#attachedpicture)** | <sub>0..\*</sub> | [Resource](#resource) | A picture attached to an audio file. The DataObject refered to by this property is usually interpreted as an nfo:Image Inspired by the attached picture tag defined in http://www.id3.org/id3v2.3.0 sec. 4.15) |
| **[audiofileSize](#audiofilesize)** | <sub>0..\*</sub> | integer | TSIZ The 'Size' frame contains the size of the audiofile in bytes, excluding the ID3v2 tag, represented as a numeric string. |
| **[backgroundArtist](#backgroundartist)** | <sub>0..\*</sub> | [Resource](#resource) | TPE2 The 'Band/Orchestra/Accompaniment' frame is used for additional information about the performers in the recording. |
| **[beatsPerMinute](#beatsperminute)** | <sub>0..\*</sub> | integer | TBPM The 'BPM' frame contains the number of beats per minute in the mainpart of the audio. The BPM is an integer and represented as a numerical string. |
| **[comments](#comments)** | <sub>0..\*</sub> | string | COMM - This frame is indended for any kind of full text information that does not fit in any other frame. It consists of a frame header followed by encoding, language and content descriptors and is ended with the actual comment as a text string. Newline characters are allowed in the comment text string. There may be more than one comment frame in each tag, but only one with the same language and content descriptor. Deprecated in favor of the more generic nie:comment. |
| **[commercialInformationURL](#commercialinformationurl)** | <sub>0..\*</sub> | [Resource](#resource) | WCOM The 'Commercial information' frame is a URL pointing at a webpage with information such as where the album can be bought. There may be more than one "WCOM" frame in a tag, but not with the same content. |
| **[composer](#composer)** | <sub>0..\*</sub> | [Resource](#resource) | TCOM The 'Composer(s)' frame is intended for the name of the composer(s). They are seperated with the "/" character. Note that in the RDF representation each composer is represented with a separate triple. |
| **[conductor](#conductor)** | <sub>0..\*</sub> | [Resource](#resource) | TPE3 The 'Conductor' frame is used for the name of the conductor. |
| **[contentGroupDescription](#contentgroupdescription)** | <sub>0..\*</sub> | string | TIT1 The 'Content group description' frame is used if the sound belongs to a larger category of sounds/music. For example, classical music is often sorted in different musical sections (e.g. "Piano Concerto", "Weather - Hurricane"). |
| **[contentType](#contenttype)** | <sub>0..\*</sub> | string | TCON The 'Content type', which previously was stored as a one byte numeric value only, is now a numeric string. You may use one or several of the types as ID3v1.1 did or, since the category list would be impossible to maintain with accurate and up to date categories, define your own. References to the ID3v1 genres can be made by, as first byte, enter "(" followed by a number from the genres list (appendix A) and ended with a ")" character. This is optionally followed by a refinement, e.g. "(21)" or "(4)Eurodisco". Several references can be made in the same frame, e.g. "(51)(39)". If the refinement should begin with a "(" character it should be replaced with "((", e.g. "((I can figure out any genre)" or "(55)((I think...)". The following new content types is defined in ID3v2 and is implemented in the same way as the numerig content types, e.g. "(RX)". RX Remix CR Cover |
| **[copyrightInformationURL](#copyrightinformationurl)** | <sub>0..\*</sub> | [Resource](#resource) | WCOP The 'Copyright/Legal information' frame is a URL pointing at a webpage where the terms of use and ownership of the file is described. |
| **[copyrightMessage](#copyrightmessage)** | <sub>0..\*</sub> | string | TCOP The 'Copyright message' frame, which must begin with a year and a space character (making five characters), is intended for the copyright holder of the original sound, not the audio file itself. The absence of this frame means only that the copyright information is unavailable or has been removed, and must not be interpreted to mean that the sound is public domain. Every time this field is displayed the field must be preceded with "Copyright". |
| **[date](#date)** | <sub>0..\*</sub> | datetime | TDAT The 'Date' frame is a numeric string in the DDMM format containing the date for the recording. This field is always four characters long. |
| **[encodedBy](#encodedby)** | <sub>0..\*</sub> | [Resource](#resource) | TENC The 'Encoded by' frame contains the name of the person or organisation that encoded the audio file. This field may contain a copyright message, if the audio file also is copyrighted by the encoder. Note that the RDF representation doesn't allow the copyright message in this field. Please move it to the copyrightMessage field. |
| **[encodingSettings](#encodingsettings)** | <sub>0..\*</sub> | string | TSSE The 'Software/Hardware and settings used for encoding' frame includes the used audio encoder and its settings when the file was encoded. Hardware refers to hardware encoders, not the computer on which a program was run. |
| **[fileType](#filetype)** | <sub>0..\*</sub> | string | TFLT The 'File type' frame indicates which type of audio this tag defines. The following type and refinements are defined: MPG MPEG Audio; /1 MPEG 1/2 layer I; /2 MPEG 1/2 layer II; /3 MPEG 1/2 layer III; /2.5 MPEG 2.5; /AAC Advanced audio compression; VQF Transform-domain Weighted Interleave Vector Quantization; PCM Pulse Code Modulated audio; |
| **[generalEncapsulatedObject](#generalencapsulatedobject)** | <sub>0..\*</sub> | [Resource](#resource) | An arbitrary file embedded in an audio file. Inspired by http://www.id3.org/id3v2.3.0 sec. 4.16) |
| **[hasSynchronizedText](#hassynchronizedtext)** | <sub>0..\*</sub> | [SynchronizedText](#synchronizedtext) | Links the ID3Audio with an instance of SynchronizedText |
| **[initialKey](#initialkey)** | <sub>0..\*</sub> | string | TKEY The 'Initial key' frame contains the musical key in which the sound starts. It is represented as a string with a maximum length of three characters. The ground keys are represented with "A","B","C","D","E", "F" and "G" and halfkeys represented with "b" and "#". Minor is represented as "m". Example "Cbm". Off key is represented with an "o" only. |
| **[internationalStandardRecordingCode](#internationalstandardrecordingcode)** | <sub>0..\*</sub> | string | TSRC The 'ISRC' frame should contain the International Standard Recording Code (ISRC) (12 characters). |
| **[internetRadioStationName](#internetradiostationname)** | <sub>0..\*</sub> | string | TRSN The 'Internet radio station name' frame contains the name of the internet radio station from which the audio is streamed. |
| **[internetRadioStationOwner](#internetradiostationowner)** | <sub>0..\*</sub> | [Resource](#resource) | TRSO The 'Internet radio station owner' frame contains the name of the owner of the internet radio station from which the audio is streamed. |
| **[interpretedBy](#interpretedby)** | <sub>0..\*</sub> | [Resource](#resource) | TPE4 The 'Interpreted, remixed, or otherwise modified by' frame contains more information about the people behind a remix and similar interpretations of another existing piece. |
| **[involvedPerson](#involvedperson)** | <sub>0..\*</sub> | [InvolvedPerson](#involvedperson) | Links an ID3 file to an InvolvedPerson, an equivalent of the involvedPeopleList tag. Since there might be a lot of people contributing to an audio file in various ways, such as musicians and technicians, the 'Text information frames' are often insufficient to list everyone involved in a project. The 'Involved people list' is a frame containing the names of those involved, and how they were involved. The body simply contains a terminated string with the involvement directly followed by a terminated string with the involvee followed by a new involvement and so on. There may only be one "IPLS" frame in each tag. |
| **[language](#language)** | <sub>0..\*</sub> | string | TLAN The 'Language(s)' frame should contain the languages of the text or lyrics spoken or sung in the audio. The language is represented with three characters according to ISO-639-2. If more than one language is used in the text their language codes should follow according to their usage. Deprecated in favor of the more generic nie:language. |
| **[leadArtist](#leadartist)** | <sub>0..\*</sub> | [Resource](#resource) | TPE1 The 'Lead artist(s)/Lead performer(s)/Soloist(s)/Performing group' is used for the main artist(s). They are seperated with the "/" character. |
| **[length](#length)** | <sub>0..\*</sub> | string | TLEN The 'Length' frame contains the length of the audiofile in milliseconds, represented as a numeric string. |
| **[licensee](#licensee)** | <sub>0..\*</sub> | [Resource](#resource) | TOWN The 'File owner/licensee' frame contains the name of the owner or licensee of the file and it's contents. |
| **[mediaType](#mediatype)** | <sub>0..\*</sub> | string | TMED The 'Media type' frame describes from which media the sound originated. This may be a text string or a reference to the predefined media types found in the list below. References are made within "(" and ")" and are optionally followed by a text refinement, e.g. "(MC) with four channels". If a text refinement should begin with a "(" character it should be replaced with "((" in the same way as in the "TCO" frame. Predefined refinements is appended after the media type, e.g. "(CD/A)" or "(VID/PAL/VHS)". See http://www.id3.org/id3v2.3.0 for details. |
| **[musicCDIdentifier](#musiccdidentifier)** | <sub>0..\*</sub> | string | This frame is intended for music that comes from a CD, so that the CD can be identified in databases such as the CDDB. The frame consists of a binary dump of the Table Of Contents, TOC, from the CD, which is a header of 4 bytes and then 8 bytes/track on the CD plus 8 bytes for the 'lead out' making a maximum of 804 bytes. The offset to the beginning of every track on the CD should be described with a four bytes absolute CD-frame address per track, and not with absolute time. This frame requires a present and valid "TRCK" frame, even if the CD's only got one track. There may only be one "MCDI" frame in each tag. |
| **[officialArtistWebpage](#officialartistwebpage)** | <sub>0..\*</sub> | [Resource](#resource) | The source gives no description. |
| **[officialAudioSourceWebpage](#officialaudiosourcewebpage)** | <sub>0..\*</sub> | [Resource](#resource) | WOAS The 'Official audio source webpage' frame is a URL pointing at the official webpage for the source of the audio file, e.g. a movie. |
| **[officialFileWebpage](#officialfilewebpage)** | <sub>0..\*</sub> | [Resource](#resource) | WOAF The 'Official audio file webpage' frame is a URL pointing at a file specific webpage. |
| **[officialInternetRadioStationHomepage](#officialinternetradiostationhomepage)** | <sub>0..\*</sub> | [Resource](#resource) | WORS The 'Official internet radio station homepage' contains a URL pointing at the homepage of the internet radio station. |
| **[originalAlbumTitle](#originalalbumtitle)** | <sub>0..\*</sub> | string | TOAL The 'Original album/movie/show title' frame is intended for the title of the original recording (or source of sound), if for example the music in the file should be a cover of a previously released song. |
| **[originalArtist](#originalartist)** | <sub>0..\*</sub> | [Resource](#resource) | TOPE The 'Original artist(s)/performer(s)' frame is intended for the performer(s) of the original recording, if for example the music in the file should be a cover of a previously released song. The performers are seperated with the "/" character. Note that in the RDF repressentation each orignal artist is represented with a separate triple. |
| **[originalFilename](#originalfilename)** | <sub>0..\*</sub> | string | TOFN The 'Original filename' frame contains the preferred filename for the file, since some media doesn't allow the desired length of the filename. The filename is case sensitive and includes its suffix. |
| **[originalReleaseYear](#originalreleaseyear)** | <sub>0..\*</sub> | integer | TORY The 'Original release year' frame is intended for the year when the original recording, if for example the music in the file should be a cover of a previously released song, was released. The field is formatted as in the "TYER" frame. |
| **[originalTextWriter](#originaltextwriter)** | <sub>0..\*</sub> | [Resource](#resource) | TOLY The 'Original lyricist(s)/text writer(s)' frame is intended for the text writer(s) of the original recording, if for example the music in the file should be a cover of a previously released song. The text writers are seperated with the "/" character. Note that in the RDF representation each original lyricist is represented with a separate triple. |
| **[partOfSet](#partofset)** | <sub>0..\*</sub> | string | TPOS The 'Part of a set' frame is a numeric string that describes which part of a set the audio came from. This frame is used if the source described in the "TALB" frame is divided into several mediums, e.g. a double CD. The value may be extended with a "/" character and a numeric string containing the total number of parts in the set. E.g. "1/2". |
| **[paymentURL](#paymenturl)** | <sub>0..\*</sub> | [Resource](#resource) | WPAY The 'Payment' frame is a URL pointing at a webpage that will handle the process of paying for this file. |
| **[playlistDelay](#playlistdelay)** | <sub>0..\*</sub> | integer | TDLY The 'Playlist delay' defines the numbers of milliseconds of silence between every song in a playlist. The player should use the "ETC" frame, if present, to skip initial silence and silence at the end of the audio to match the 'Playlist delay' time. The time is represented as a numeric string. |
| **[publisher](#publisher)** | <sub>0..\*</sub> | [Resource](#resource) | TPUB The 'Publisher' frame simply contains the name of the label or publisher. |
| **[publishersWebpage](#publisherswebpage)** | <sub>0..\*</sub> | [Resource](#resource) | WPUB The 'Publishers official webpage' frame is a URL pointing at the official wepage for the publisher. |
| **[recordingDate](#recordingdate)** | <sub>0..\*</sub> | string | TRDA The 'Recording dates' frame is a intended to be used as complement to the "TYER", "TDAT" and "TIME" frames. E.g. "4th-7th June, 12th June" in combination with the "TYER" frame. |
| **[recordingYear](#recordingyear)** | <sub>0..\*</sub> | integer | TYER The 'Year' frame is a numeric string with a year of the recording. This frames is always four characters long (until the year 10000). |
| **[subtitle](#subtitle)** | <sub>0..\*</sub> | string | TIT3 The 'Subtitle/Description refinement' frame is used for information directly related to the contents title (e.g. "Op. 16" or "Performed live at Wembley"). |
| **[textWriter](#textwriter)** | <sub>0..\*</sub> | [Resource](#resource) | TEXT The 'Lyricist(s)/Text writer(s)' frame is intended for the writer(s) of the text or lyrics in the recording. They are seperated with the "/" character. Note that in the RDF representation each text writer is represented with a separate triple. |
| **[time](#time)** | <sub>0..\*</sub> | string | TIME The 'Time' frame is a numeric string in the HHMM format containing the time for the recording. This field is always four characters long. |
| **[title](#title)** | <sub>0..\*</sub> | string | TIT2 The 'Title/Songname/Content description' frame is the actual name of the piece (e.g. "Adagio", "Hurricane Donna"). Deprecated in favor of the more generic nie:title. |
| **[trackNumber](#tracknumber)** | <sub>0..\*</sub> | string | TRCK The 'Track number/Position in set' frame is a numeric string containing the order number of the audio-file on its original recording. This may be extended with a "/" character and a numeric string containing the total numer of tracks/elements on the original recording. E.g. "4/9". |
| **[uniqueFileIdentifier](#uniquefileidentifier)** | <sub>0..\*</sub> | string | This frame's purpose is to be able to identify the audio file in a database that may contain more information relevant to the content. Since standardisation of such a database is beyond this document, all frames begin with a null-terminated string with a URL containing an email address, or a link to a location where an email address can be found, that belongs to the organisation responsible for this specific database implementation. Questions regarding the database should be sent to the indicated email address. The URL should not be used for the actual database queries. The string "http://www.id3.org/dummy/ufid.html" should be used for tests. Software that isn't told otherwise may safely remove such frames. The 'Owner identifier' must be non-empty (more than just a termination). The 'Owner identifier' is then followed by the actual identifier, which may be up to 64 bytes. There may be more than one "UFID" frame in a tag, but only one with the same 'Owner identifier'. |
| **[unsynchronizedTextContent](#unsynchronizedtextcontent)** | <sub>0..\*</sub> | string | Unsynchronized text content. Inspired by the content part of the USLT frame defined in the ID3 2.3.0 Spec sec. 4.9 |
| **[unsynchronizedTextContentDescriptor](#unsynchronizedtextcontentdescriptor)** | <sub>0..\*</sub> | string | The content descriptor of the unsynchronized text. Inspired by the Content Descriptor field of the USLT frame, defined in ID3 2.3.0 Spec sec. 4.9 |
| **[userDefinedFrame](#userdefinedframe)** | <sub>0..\*</sub> | [UserDefinedFrame](#userdefinedframe) | Links the ID3 file to a user-defined frame. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.




### InvolvedPerson

Since there might be a lot of people contributing to an audio file in various ways, such as musicians and technicians, the 'Text information frames' are often insufficient to list everyone involved in a project. The 'Involved people list' is a frame containing the names of those involved, and how they were involved. The body simply contains a terminated string with the involvement directly followed by a terminated string with the involvee followed by a new involvement and so on. There may only be one "IPLS" frame in each tag.
Note that in this RDF representation each InvolvedPerson is represented with a separate instance of the InvolvedPerson class and with a separate involvedPerson triple.

![class_involvedperson_erd](images/class_involvedperson_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[involvedPersonContact](#involvedpersoncontact)** | <sub>0..\*</sub> | [Resource](#resource) | An actual contact to the involved person. |
| **[involvment](#involvment)** | <sub>0..\*</sub> | string | How was this particular person involved in this particular track. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[ID3Audio](#id3audio)** : involvedPerson  <sub>0..\*</sub> 




### Resource

Anything that has an identifier; the root of every module.

![class_resource_erd](images/class_resource_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Children

 * [ID3Audio](#id3audio) - A File annotated with ID3 tags. Implementation notes: use nie:title for the actual name of the piece (TIT2, the 'Title/Songname/Content description' frame); use nie:language for the languages of the text or lyrics spoken or sung in the audio (TLAN, the 'Language(s)' frame); use nie:comment for any kind of full text information that does not fit in any other frame (COMM frame).
 * [InvolvedPerson](#involvedperson) - Since there might be a lot of people contributing to an audio file in various ways, such as musicians and technicians, the 'Text information frames' are often insufficient to list everyone involved in a project. The 'Involved people list' is a frame containing the names of those involved, and how they were involved. The body simply contains a terminated string with the involvement directly followed by a terminated string with the involvee followed by a new involvement and so on. There may only be one "IPLS" frame in each tag.
 * [SynchronizedText](#synchronizedtext) - SYLT This is another way of incorporating the words, said or sung lyrics, in the audio file as text, this time, however, in sync with the audio. It might also be used to describing events e.g. occurring on a stage or on the screen in sync with the audio. The header includes a content descriptor, represented with as terminated textstring. If no descriptor is entered, 'Content descriptor' is $00 (00) only.
 * [SynchronizedTextElement](#synchronizedtextelement) - An element of the synchronized text. It aggregates the actual text content, with the timestamp.
 * [UserDefinedFrame](#userdefinedframe) - This frame is intended for one-string text information concerning the audiofile in a similar way to the other "T"-frames. The frame body consists of a description of the string, represented as a terminated string, followed by the actual string. There may be more than one "TXXX" frame in each tag, but only one with the same description.

#### Referenced by:

 *  **[ID3Audio](#id3audio)** : attachedPicture  <sub>0..\*</sub> 
 *  **[ID3Audio](#id3audio)** : backgroundArtist  <sub>0..\*</sub> 
 *  **[ID3Audio](#id3audio)** : commercialInformationURL  <sub>0..\*</sub> 
 *  **[ID3Audio](#id3audio)** : composer  <sub>0..\*</sub> 
 *  **[ID3Audio](#id3audio)** : conductor  <sub>0..\*</sub> 
 *  **[ID3Audio](#id3audio)** : copyrightInformationURL  <sub>0..\*</sub> 
 *  **[ID3Audio](#id3audio)** : encodedBy  <sub>0..\*</sub> 
 *  **[ID3Audio](#id3audio)** : generalEncapsulatedObject  <sub>0..\*</sub> 
 *  **[ID3Audio](#id3audio)** : internetRadioStationOwner  <sub>0..\*</sub> 
 *  **[ID3Audio](#id3audio)** : interpretedBy  <sub>0..\*</sub> 
 *  **[InvolvedPerson](#involvedperson)** : involvedPersonContact  <sub>0..\*</sub> 
 *  **[ID3Audio](#id3audio)** : leadArtist  <sub>0..\*</sub> 
 *  **[ID3Audio](#id3audio)** : licensee  <sub>0..\*</sub> 
 *  **[ID3Audio](#id3audio)** : officialArtistWebpage  <sub>0..\*</sub> 
 *  **[ID3Audio](#id3audio)** : officialAudioSourceWebpage  <sub>0..\*</sub> 
 *  **[ID3Audio](#id3audio)** : officialFileWebpage  <sub>0..\*</sub> 
 *  **[ID3Audio](#id3audio)** : officialInternetRadioStationHomepage  <sub>0..\*</sub> 
 *  **[ID3Audio](#id3audio)** : originalArtist  <sub>0..\*</sub> 
 *  **[ID3Audio](#id3audio)** : originalTextWriter  <sub>0..\*</sub> 
 *  **[ID3Audio](#id3audio)** : paymentURL  <sub>0..\*</sub> 
 *  **[ID3Audio](#id3audio)** : publisher  <sub>0..\*</sub> 
 *  **[ID3Audio](#id3audio)** : publishersWebpage  <sub>0..\*</sub> 
 *  **[ID3Audio](#id3audio)** : textWriter  <sub>0..\*</sub> 




### SynchronizedText

SYLT This is another way of incorporating the words, said or sung lyrics, in the audio file as text, this time, however, in sync with the audio. It might also be used to describing events e.g. occurring on a stage or on the screen in sync with the audio. The header includes a content descriptor, represented with as terminated textstring. If no descriptor is entered, 'Content descriptor' is $00 (00) only.

![class_synchronizedtext_erd](images/class_synchronizedtext_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[hasSynchronizedTextElement](#hassynchronizedtextelement)** | <sub>0..\*</sub> | [SynchronizedTextElement](#synchronizedtextelement) | Links the synchronized text object with the text elements. |
| **[synchronizedTextContentDescriptor](#synchronizedtextcontentdescriptor)** | <sub>0..\*</sub> | string | Synchronized text content descriptor. Inspired by the content descriptor part of the SYLT frame defined in ID3 2.3.0 spec sec. 4.10 |
| **[textContentType](#textcontenttype)** | <sub>0..\*</sub> | string | Content type: $00 is other $01 is lyrics $02 is text transcription $03 is movement/part name (e.g. "Adagio") $04 is events (e.g. "Don Quijote enters the stage") $05 is chord (e.g. "Bb F Fsus") $06 is trivia/'pop up' information |
| **[timestampFormat](#timestampformat)** | <sub>0..\*</sub> | string | Time stamp format is: $01 Absolute time, 32 bit sized, using MPEG frames as unit $02 Absolute time, 32 bit sized, using milliseconds as unit |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[ID3Audio](#id3audio)** : hasSynchronizedText  <sub>0..\*</sub> 




### SynchronizedTextElement

An element of the synchronized text. It aggregates the actual text content, with the timestamp.

![class_synchronizedtextelement_erd](images/class_synchronizedtextelement_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[textElementContent](#textelementcontent)** | <sub>0..\*</sub> | string | The source gives no description. |
| **[textElementTimestamp](#textelementtimestamp)** | <sub>0..\*</sub> | integer | The 'time stamp' is set to zero or the whole sync is omitted if located directly at the beginning of the sound. All time stamps should be sorted in chronological order. The sync can be considered as a validator of the subsequent string. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[SynchronizedText](#synchronizedtext)** : hasSynchronizedTextElement  <sub>0..\*</sub> 




### UserDefinedFrame

This frame is intended for one-string text information concerning the audiofile in a similar way to the other "T"-frames. The frame body consists of a description of the string, represented as a terminated string, followed by the actual string. There may be more than one "TXXX" frame in each tag, but only one with the same description.

![class_userdefinedframe_erd](images/class_userdefinedframe_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[userDefinedFrameDescription](#userdefinedframedescription)** | <sub>0..\*</sub> | string | Description of a user-defined frame. |
| **[userDefinedFrameValue](#userdefinedframevalue)** | <sub>0..\*</sub> | string | Value of a user-defined frame. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Children

 * [UserDefinedURLFrame](#userdefinedurlframe) - This frame is intended for URL links concerning the audiofile in a similar way to the other "W"-frames. The frame body consists of a description of the string, represented as a terminated string, followed by the actual URL. The URL is always encoded with ISO-8859-1. There may be more than one "WXXX" frame in each tag, but only one with the same description.

#### Referenced by:

 *  **[ID3Audio](#id3audio)** : userDefinedFrame  <sub>0..\*</sub> 




### UserDefinedURLFrame

This frame is intended for URL links concerning the audiofile in a similar way to the other "W"-frames. The frame body consists of a description of the string, represented as a terminated string, followed by the actual URL. The URL is always encoded with ISO-8859-1. There may be more than one "WXXX" frame in each tag, but only one with the same description.


#### Local class diagram

![class_userdefinedurlframe_local](images/class_userdefinedurlframe_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[userDefinedFrameDescription](#userdefinedframedescription)** | <sub>0..\*</sub> | string | Description of a user-defined frame. |
| **[userDefinedFrameValue](#userdefinedframevalue)** | <sub>0..\*</sub> | string | Value of a user-defined frame. |

#### Parents

 * [UserDefinedFrame](#userdefinedframe) - This frame is intended for one-string text information concerning the audiofile in a similar way to the other "T"-frames. The frame body consists of a description of the string, represented as a terminated string, followed by the actual string. There may be more than one "TXXX" frame in each tag, but only one with the same description.




## Slots

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="id"></a>**id**<br/>Identifier of a resource. | <sub>1..1</sub><br/>uriorcurie | [ID3Audio](#id3audio), [InvolvedPerson](#involvedperson), [Resource](#resource), [SynchronizedText](#synchronizedtext), [SynchronizedTextElement](#synchronizedtextelement), [UserDefinedFrame](#userdefinedframe), [UserDefinedURLFrame](#userdefinedurlframe) |
| <a id="albumtitle"></a>**albumTitle**<br/>TALB The 'Album/Movie/Show title' frame is intended for the title of the recording(/source of sound) which the audio in the file is taken from. | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="attachedpicture"></a>**attachedPicture**<br/>A picture attached to an audio file. The DataObject refered to by this property is usually interpreted as an nfo:Image Inspired by the attached picture tag defined in http://www.id3.org/id3v2.3.0 sec. 4.15) | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="audiofilesize"></a>**audiofileSize**<br/>TSIZ The 'Size' frame contains the size of the audiofile in bytes, excluding the ID3v2 tag, represented as a numeric string. | <sub>0..\*</sub><br/>integer | [ID3Audio](#id3audio) |
| <a id="backgroundartist"></a>**backgroundArtist**<br/>TPE2 The 'Band/Orchestra/Accompaniment' frame is used for additional information about the performers in the recording. | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="beatsperminute"></a>**beatsPerMinute**<br/>TBPM The 'BPM' frame contains the number of beats per minute in the mainpart of the audio. The BPM is an integer and represented as a numerical string. | <sub>0..\*</sub><br/>integer | [ID3Audio](#id3audio) |
| <a id="comments"></a>**comments**<br/>COMM - This frame is indended for any kind of full text information that does not fit in any other frame. It consists of a frame header followed by encoding, language and content descriptors and is ended with the actual comment as a text string. Newline characters are allowed in the comment text string. There may be more than one comment frame in each tag, but only one with the same language and content descriptor. Deprecated in favor of the more generic nie:comment. | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="commercialinformationurl"></a>**commercialInformationURL**<br/>WCOM The 'Commercial information' frame is a URL pointing at a webpage with information such as where the album can be bought. There may be more than one "WCOM" frame in a tag, but not with the same content. | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="composer"></a>**composer**<br/>TCOM The 'Composer(s)' frame is intended for the name of the composer(s). They are seperated with the "/" character. Note that in the RDF representation each composer is represented with a separate triple. | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="conductor"></a>**conductor**<br/>TPE3 The 'Conductor' frame is used for the name of the conductor. | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="contentgroupdescription"></a>**contentGroupDescription**<br/>TIT1 The 'Content group description' frame is used if the sound belongs to a larger category of sounds/music. For example, classical music is often sorted in different musical sections (e.g. "Piano Concerto", "Weather - Hurricane"). | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="contenttype"></a>**contentType**<br/>TCON The 'Content type', which previously was stored as a one byte numeric value only, is now a numeric string. You may use one or several of the types as ID3v1.1 did or, since the category list would be impossible to maintain with accurate and up to date categories, define your own. References to the ID3v1 genres can be made by, as first byte, enter "(" followed by a number from the genres list (appendix A) and ended with a ")" character. This is optionally followed by a refinement, e.g. "(21)" or "(4)Eurodisco". Several references can be made in the same frame, e.g. "(51)(39)". If the refinement should begin with a "(" character it should be replaced with "((", e.g. "((I can figure out any genre)" or "(55)((I think...)". The following new content types is defined in ID3v2 and is implemented in the same way as the numerig content types, e.g. "(RX)". RX Remix CR Cover | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="copyrightinformationurl"></a>**copyrightInformationURL**<br/>WCOP The 'Copyright/Legal information' frame is a URL pointing at a webpage where the terms of use and ownership of the file is described. | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="copyrightmessage"></a>**copyrightMessage**<br/>TCOP The 'Copyright message' frame, which must begin with a year and a space character (making five characters), is intended for the copyright holder of the original sound, not the audio file itself. The absence of this frame means only that the copyright information is unavailable or has been removed, and must not be interpreted to mean that the sound is public domain. Every time this field is displayed the field must be preceded with "Copyright". | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="date"></a>**date**<br/>TDAT The 'Date' frame is a numeric string in the DDMM format containing the date for the recording. This field is always four characters long. | <sub>0..\*</sub><br/>datetime | [ID3Audio](#id3audio) |
| <a id="encodedby"></a>**encodedBy**<br/>TENC The 'Encoded by' frame contains the name of the person or organisation that encoded the audio file. This field may contain a copyright message, if the audio file also is copyrighted by the encoder. Note that the RDF representation doesn't allow the copyright message in this field. Please move it to the copyrightMessage field. | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="encodingsettings"></a>**encodingSettings**<br/>TSSE The 'Software/Hardware and settings used for encoding' frame includes the used audio encoder and its settings when the file was encoded. Hardware refers to hardware encoders, not the computer on which a program was run. | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="fileowner"></a>**fileOwner**<br/>TOWN The 'File owner/licensee' frame contains the name of the owner or licensee of the file and it's contents. | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="filetype"></a>**fileType**<br/>TFLT The 'File type' frame indicates which type of audio this tag defines. The following type and refinements are defined: MPG MPEG Audio; /1 MPEG 1/2 layer I; /2 MPEG 1/2 layer II; /3 MPEG 1/2 layer III; /2.5 MPEG 2.5; /AAC Advanced audio compression; VQF Transform-domain Weighted Interleave Vector Quantization; PCM Pulse Code Modulated audio; | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="generalencapsulatedobject"></a>**generalEncapsulatedObject**<br/>An arbitrary file embedded in an audio file. Inspired by http://www.id3.org/id3v2.3.0 sec. 4.16) | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="hassynchronizedtext"></a>**hasSynchronizedText**<br/>Links the ID3Audio with an instance of SynchronizedText | <sub>0..\*</sub><br/>[SynchronizedText](#synchronizedtext) | [ID3Audio](#id3audio) |
| <a id="hassynchronizedtextelement"></a>**hasSynchronizedTextElement**<br/>Links the synchronized text object with the text elements. | <sub>0..\*</sub><br/>[SynchronizedTextElement](#synchronizedtextelement) | [SynchronizedText](#synchronizedtext) |
| <a id="initialkey"></a>**initialKey**<br/>TKEY The 'Initial key' frame contains the musical key in which the sound starts. It is represented as a string with a maximum length of three characters. The ground keys are represented with "A","B","C","D","E", "F" and "G" and halfkeys represented with "b" and "#". Minor is represented as "m". Example "Cbm". Off key is represented with an "o" only. | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="internationalstandardrecordingcode"></a>**internationalStandardRecordingCode**<br/>TSRC The 'ISRC' frame should contain the International Standard Recording Code (ISRC) (12 characters). | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="internetradiostationname"></a>**internetRadioStationName**<br/>TRSN The 'Internet radio station name' frame contains the name of the internet radio station from which the audio is streamed. | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="internetradiostationowner"></a>**internetRadioStationOwner**<br/>TRSO The 'Internet radio station owner' frame contains the name of the owner of the internet radio station from which the audio is streamed. | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="interpretedby"></a>**interpretedBy**<br/>TPE4 The 'Interpreted, remixed, or otherwise modified by' frame contains more information about the people behind a remix and similar interpretations of another existing piece. | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="involvedperson"></a>**involvedPerson**<br/>Links an ID3 file to an InvolvedPerson, an equivalent of the involvedPeopleList tag. Since there might be a lot of people contributing to an audio file in various ways, such as musicians and technicians, the 'Text information frames' are often insufficient to list everyone involved in a project. The 'Involved people list' is a frame containing the names of those involved, and how they were involved. The body simply contains a terminated string with the involvement directly followed by a terminated string with the involvee followed by a new involvement and so on. There may only be one "IPLS" frame in each tag. | <sub>0..\*</sub><br/>[InvolvedPerson](#involvedperson) | [ID3Audio](#id3audio) |
| <a id="involvedpersoncontact"></a>**involvedPersonContact**<br/>An actual contact to the involved person. | <sub>0..\*</sub><br/>[Resource](#resource) | [InvolvedPerson](#involvedperson) |
| <a id="involvment"></a>**involvment**<br/>How was this particular person involved in this particular track. | <sub>0..\*</sub><br/>string | [InvolvedPerson](#involvedperson) |
| <a id="language"></a>**language**<br/>TLAN The 'Language(s)' frame should contain the languages of the text or lyrics spoken or sung in the audio. The language is represented with three characters according to ISO-639-2. If more than one language is used in the text their language codes should follow according to their usage. Deprecated in favor of the more generic nie:language. | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="leadartist"></a>**leadArtist**<br/>TPE1 The 'Lead artist(s)/Lead performer(s)/Soloist(s)/Performing group' is used for the main artist(s). They are seperated with the "/" character. | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="length"></a>**length**<br/>TLEN The 'Length' frame contains the length of the audiofile in milliseconds, represented as a numeric string. | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="licensee"></a>**licensee**<br/>TOWN The 'File owner/licensee' frame contains the name of the owner or licensee of the file and it's contents. | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="mediatype"></a>**mediaType**<br/>TMED The 'Media type' frame describes from which media the sound originated. This may be a text string or a reference to the predefined media types found in the list below. References are made within "(" and ")" and are optionally followed by a text refinement, e.g. "(MC) with four channels". If a text refinement should begin with a "(" character it should be replaced with "((" in the same way as in the "TCO" frame. Predefined refinements is appended after the media type, e.g. "(CD/A)" or "(VID/PAL/VHS)". See http://www.id3.org/id3v2.3.0 for details. | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="musiccdidentifier"></a>**musicCDIdentifier**<br/>This frame is intended for music that comes from a CD, so that the CD can be identified in databases such as the CDDB. The frame consists of a binary dump of the Table Of Contents, TOC, from the CD, which is a header of 4 bytes and then 8 bytes/track on the CD plus 8 bytes for the 'lead out' making a maximum of 804 bytes. The offset to the beginning of every track on the CD should be described with a four bytes absolute CD-frame address per track, and not with absolute time. This frame requires a present and valid "TRCK" frame, even if the CD's only got one track. There may only be one "MCDI" frame in each tag. | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="officialartistwebpage"></a>**officialArtistWebpage**<br/>The source gives no description. | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="officialaudiosourcewebpage"></a>**officialAudioSourceWebpage**<br/>WOAS The 'Official audio source webpage' frame is a URL pointing at the official webpage for the source of the audio file, e.g. a movie. | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="officialfilewebpage"></a>**officialFileWebpage**<br/>WOAF The 'Official audio file webpage' frame is a URL pointing at a file specific webpage. | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="officialinternetradiostationhomepage"></a>**officialInternetRadioStationHomepage**<br/>WORS The 'Official internet radio station homepage' contains a URL pointing at the homepage of the internet radio station. | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="originalalbumtitle"></a>**originalAlbumTitle**<br/>TOAL The 'Original album/movie/show title' frame is intended for the title of the original recording (or source of sound), if for example the music in the file should be a cover of a previously released song. | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="originalartist"></a>**originalArtist**<br/>TOPE The 'Original artist(s)/performer(s)' frame is intended for the performer(s) of the original recording, if for example the music in the file should be a cover of a previously released song. The performers are seperated with the "/" character. Note that in the RDF repressentation each orignal artist is represented with a separate triple. | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="originalfilename"></a>**originalFilename**<br/>TOFN The 'Original filename' frame contains the preferred filename for the file, since some media doesn't allow the desired length of the filename. The filename is case sensitive and includes its suffix. | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="originalreleaseyear"></a>**originalReleaseYear**<br/>TORY The 'Original release year' frame is intended for the year when the original recording, if for example the music in the file should be a cover of a previously released song, was released. The field is formatted as in the "TYER" frame. | <sub>0..\*</sub><br/>integer | [ID3Audio](#id3audio) |
| <a id="originaltextwriter"></a>**originalTextWriter**<br/>TOLY The 'Original lyricist(s)/text writer(s)' frame is intended for the text writer(s) of the original recording, if for example the music in the file should be a cover of a previously released song. The text writers are seperated with the "/" character. Note that in the RDF representation each original lyricist is represented with a separate triple. | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="partofset"></a>**partOfSet**<br/>TPOS The 'Part of a set' frame is a numeric string that describes which part of a set the audio came from. This frame is used if the source described in the "TALB" frame is divided into several mediums, e.g. a double CD. The value may be extended with a "/" character and a numeric string containing the total number of parts in the set. E.g. "1/2". | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="paymenturl"></a>**paymentURL**<br/>WPAY The 'Payment' frame is a URL pointing at a webpage that will handle the process of paying for this file. | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="playlistdelay"></a>**playlistDelay**<br/>TDLY The 'Playlist delay' defines the numbers of milliseconds of silence between every song in a playlist. The player should use the "ETC" frame, if present, to skip initial silence and silence at the end of the audio to match the 'Playlist delay' time. The time is represented as a numeric string. | <sub>0..\*</sub><br/>integer | [ID3Audio](#id3audio) |
| <a id="publisher"></a>**publisher**<br/>TPUB The 'Publisher' frame simply contains the name of the label or publisher. | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="publisherswebpage"></a>**publishersWebpage**<br/>WPUB The 'Publishers official webpage' frame is a URL pointing at the official wepage for the publisher. | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="recordingdate"></a>**recordingDate**<br/>TRDA The 'Recording dates' frame is a intended to be used as complement to the "TYER", "TDAT" and "TIME" frames. E.g. "4th-7th June, 12th June" in combination with the "TYER" frame. | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="recordingyear"></a>**recordingYear**<br/>TYER The 'Year' frame is a numeric string with a year of the recording. This frames is always four characters long (until the year 10000). | <sub>0..\*</sub><br/>integer | [ID3Audio](#id3audio) |
| <a id="subtitle"></a>**subtitle**<br/>TIT3 The 'Subtitle/Description refinement' frame is used for information directly related to the contents title (e.g. "Op. 16" or "Performed live at Wembley"). | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="synchronizedtextcontentdescriptor"></a>**synchronizedTextContentDescriptor**<br/>Synchronized text content descriptor. Inspired by the content descriptor part of the SYLT frame defined in ID3 2.3.0 spec sec. 4.10 | <sub>0..\*</sub><br/>string | [SynchronizedText](#synchronizedtext) |
| <a id="textcontenttype"></a>**textContentType**<br/>Content type: $00 is other $01 is lyrics $02 is text transcription $03 is movement/part name (e.g. "Adagio") $04 is events (e.g. "Don Quijote enters the stage") $05 is chord (e.g. "Bb F Fsus") $06 is trivia/'pop up' information | <sub>0..\*</sub><br/>string | [SynchronizedText](#synchronizedtext) |
| <a id="textelementcontent"></a>**textElementContent**<br/>The source gives no description. | <sub>0..\*</sub><br/>string | [SynchronizedTextElement](#synchronizedtextelement) |
| <a id="textelementtimestamp"></a>**textElementTimestamp**<br/>The 'time stamp' is set to zero or the whole sync is omitted if located directly at the beginning of the sound. All time stamps should be sorted in chronological order. The sync can be considered as a validator of the subsequent string. | <sub>0..\*</sub><br/>integer | [SynchronizedTextElement](#synchronizedtextelement) |
| <a id="textwriter"></a>**textWriter**<br/>TEXT The 'Lyricist(s)/Text writer(s)' frame is intended for the writer(s) of the text or lyrics in the recording. They are seperated with the "/" character. Note that in the RDF representation each text writer is represented with a separate triple. | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="time"></a>**time**<br/>TIME The 'Time' frame is a numeric string in the HHMM format containing the time for the recording. This field is always four characters long. | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="timestampformat"></a>**timestampFormat**<br/>Time stamp format is: $01 Absolute time, 32 bit sized, using MPEG frames as unit $02 Absolute time, 32 bit sized, using milliseconds as unit | <sub>0..\*</sub><br/>string | [SynchronizedText](#synchronizedtext) |
| <a id="title"></a>**title**<br/>TIT2 The 'Title/Songname/Content description' frame is the actual name of the piece (e.g. "Adagio", "Hurricane Donna"). Deprecated in favor of the more generic nie:title. | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="tracknumber"></a>**trackNumber**<br/>TRCK The 'Track number/Position in set' frame is a numeric string containing the order number of the audio-file on its original recording. This may be extended with a "/" character and a numeric string containing the total numer of tracks/elements on the original recording. E.g. "4/9". | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="uniquefileidentifier"></a>**uniqueFileIdentifier**<br/>This frame's purpose is to be able to identify the audio file in a database that may contain more information relevant to the content. Since standardisation of such a database is beyond this document, all frames begin with a null-terminated string with a URL containing an email address, or a link to a location where an email address can be found, that belongs to the organisation responsible for this specific database implementation. Questions regarding the database should be sent to the indicated email address. The URL should not be used for the actual database queries. The string "http://www.id3.org/dummy/ufid.html" should be used for tests. Software that isn't told otherwise may safely remove such frames. The 'Owner identifier' must be non-empty (more than just a termination). The 'Owner identifier' is then followed by the actual identifier, which may be up to 64 bytes. There may be more than one "UFID" frame in a tag, but only one with the same 'Owner identifier'. | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="unsynchronizedtextcontent"></a>**unsynchronizedTextContent**<br/>Unsynchronized text content. Inspired by the content part of the USLT frame defined in the ID3 2.3.0 Spec sec. 4.9 | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="unsynchronizedtextcontentdescriptor"></a>**unsynchronizedTextContentDescriptor**<br/>The content descriptor of the unsynchronized text. Inspired by the Content Descriptor field of the USLT frame, defined in ID3 2.3.0 Spec sec. 4.9 | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="userdefinedframe"></a>**userDefinedFrame**<br/>Links the ID3 file to a user-defined frame. | <sub>0..\*</sub><br/>[UserDefinedFrame](#userdefinedframe) | [ID3Audio](#id3audio) |
| <a id="userdefinedframedescription"></a>**userDefinedFrameDescription**<br/>Description of a user-defined frame. | <sub>0..\*</sub><br/>string | [UserDefinedFrame](#userdefinedframe), [UserDefinedURLFrame](#userdefinedurlframe) |
| <a id="userdefinedframevalue"></a>**userDefinedFrameValue**<br/>Value of a user-defined frame. | <sub>0..\*</sub><br/>string | [UserDefinedFrame](#userdefinedframe), [UserDefinedURLFrame](#userdefinedurlframe) |

