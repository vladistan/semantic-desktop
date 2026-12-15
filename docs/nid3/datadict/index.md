
# NID3


**metamodel version:** 1.12.0

**version:** 0.1.0


The NID3 vocabulary, adapted from its upstream source.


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
| [NID3 vocabulary](#nid3-vocabulary) | `https://w3id.org/semanticdesktop/nid3` | 6 | 0 |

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




## NID3 vocabulary

Schema `https://w3id.org/semanticdesktop/nid3`

The NID3 vocabulary, adapted from its upstream source.

| Name | Kind | Description |
| --- | --- | --- |
| [ID3Audio](#id3audio) | Class | A File annotated with ID3 tags. Implementation notes: use nie:title for the actual name of the piece (TIT2, the 'Title/Songname/Content description' frame); use nie:language for the languages of the text or lyrics spoken or sung in the audio (TLAN, the 'Language(s)' frame); use nie:comment for any kind of full text information that does not fit in any other frame (COMM frame). |
| [InvolvedPerson](#involvedperson) | Class | Since there might be a lot of people contributing to an audio file in various ways, such as musicians and technicians, the 'Text information frames' are often insufficient to list everyone involved in a project. The 'Involved people list' is a frame containing the names of those involved, and how they were involved. The body simply contains a terminated string with the involvement directly followed by a terminated string with the involvee followed by a new involvement and so on. There may only be one "IPLS" frame in each tag. Note that in this RDF representation each InvolvedPerson is represented with a separate instance of the InvolvedPerson class and with a separate involvedPerson triple. |
| [SynchronizedText](#synchronizedtext) | Class | SYLT This is another way of incorporating the words, said or sung lyrics, in the audio file as text, this time, however, in sync with the audio. It might also be used to describing events e.g. occurring on a stage or on the screen in sync with the audio. The header includes a content descriptor, represented with as terminated textstring. If no descriptor is entered, 'Content descriptor' is $00 (00) only. |
| [SynchronizedTextElement](#synchronizedtextelement) | Class | An element of the synchronized text. It aggregates the actual text content, with the timestamp. |
| [UserDefinedFrame](#userdefinedframe) | Class | This frame is intended for one-string text information concerning the audiofile in a similar way to the other "T"-frames. The frame body consists of a description of the string, represented as a terminated string, followed by the actual string. There may be more than one "TXXX" frame in each tag, but only one with the same description. |
| [UserDefinedURLFrame](#userdefinedurlframe) | Class | This frame is intended for URL links concerning the audiofile in a similar way to the other "W"-frames. The frame body consists of a description of the string, represented as a terminated string, followed by the actual URL. The URL is always encoded with ISO-8859-1. There may be more than one "WXXX" frame in each tag, but only one with the same description. |
![section_nid3_vocabulary_erd](images/section_nid3_vocabulary_erd.svg#only-light)![section_nid3_vocabulary_erd_dark](images/section_nid3_vocabulary_erd_dark.svg#only-dark)

### ID3Audio

A File annotated with ID3 tags. Implementation notes: use nie:title for the actual name of the piece (TIT2, the 'Title/Songname/Content description' frame); use nie:language for the languages of the text or lyrics spoken or sung in the audio (TLAN, the 'Language(s)' frame); use nie:comment for any kind of full text information that does not fit in any other frame (COMM frame).

URI: [nid3:ID3Audio](https://w3id.org/semanticdesktop/nid3#ID3Audio)

Exact mappings: [legacy_nid3:ID3Audio](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#ID3Audio)

Broad mappings: [https://w3id.org/semanticdesktop/nfo#Audio](https://w3id.org/semanticdesktop/nfo#Audio)

![class_id3audio_erd](images/class_id3audio_erd.svg#only-light)![class_id3audio_erd_dark](images/class_id3audio_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[albumTitle](#slot-albumtitle)** | <sub>0..\*</sub> | string | TALB The 'Album/Movie/Show title' frame is intended for the title of the recording(/source of sound) which the audio in the file is taken from. |
| **[attachedPicture](#slot-attachedpicture)** | <sub>0..\*</sub> | [Resource](#resource) | A picture attached to an audio file. The DataObject refered to by this property is usually interpreted as an nfo:Image Inspired by the attached picture tag defined in http://www.id3.org/id3v2.3.0 sec. 4.15) |
| **[audiofileSize](#slot-audiofilesize)** | <sub>0..\*</sub> | integer | TSIZ The 'Size' frame contains the size of the audiofile in bytes, excluding the ID3v2 tag, represented as a numeric string. |
| **[backgroundArtist](#slot-backgroundartist)** | <sub>0..\*</sub> | [Resource](#resource) | TPE2 The 'Band/Orchestra/Accompaniment' frame is used for additional information about the performers in the recording. |
| **[beatsPerMinute](#slot-beatsperminute)** | <sub>0..\*</sub> | integer | TBPM The 'BPM' frame contains the number of beats per minute in the mainpart of the audio. The BPM is an integer and represented as a numerical string. |
| **[comments](#slot-comments)** | <sub>0..\*</sub> | string | COMM - This frame is indended for any kind of full text information that does not fit in any other frame. It consists of a frame header followed by encoding, language and content descriptors and is ended with the actual comment as a text string. Newline characters are allowed in the comment text string. There may be more than one comment frame in each tag, but only one with the same language and content descriptor. Deprecated in favor of the more generic nie:comment. |
| **[commercialInformationURL](#slot-commercialinformationurl)** | <sub>0..\*</sub> | [Resource](#resource) | WCOM The 'Commercial information' frame is a URL pointing at a webpage with information such as where the album can be bought. There may be more than one "WCOM" frame in a tag, but not with the same content. |
| **[composer](#slot-composer)** | <sub>0..\*</sub> | [Resource](#resource) | TCOM The 'Composer(s)' frame is intended for the name of the composer(s). They are seperated with the "/" character. Note that in the RDF representation each composer is represented with a separate triple. |
| **[conductor](#slot-conductor)** | <sub>0..\*</sub> | [Resource](#resource) | TPE3 The 'Conductor' frame is used for the name of the conductor. |
| **[contentGroupDescription](#slot-contentgroupdescription)** | <sub>0..\*</sub> | string | TIT1 The 'Content group description' frame is used if the sound belongs to a larger category of sounds/music. For example, classical music is often sorted in different musical sections (e.g. "Piano Concerto", "Weather - Hurricane"). |
| **[contentType](#slot-contenttype)** | <sub>0..\*</sub> | string | TCON The 'Content type', which previously was stored as a one byte numeric value only, is now a numeric string. You may use one or several of the types as ID3v1.1 did or, since the category list would be impossible to maintain with accurate and up to date categories, define your own. References to the ID3v1 genres can be made by, as first byte, enter "(" followed by a number from the genres list (appendix A) and ended with a ")" character. This is optionally followed by a refinement, e.g. "(21)" or "(4)Eurodisco". Several references can be made in the same frame, e.g. "(51)(39)". If the refinement should begin with a "(" character it should be replaced with "((", e.g. "((I can figure out any genre)" or "(55)((I think...)". The following new content types is defined in ID3v2 and is implemented in the same way as the numerig content types, e.g. "(RX)". RX Remix CR Cover |
| **[copyrightInformationURL](#slot-copyrightinformationurl)** | <sub>0..\*</sub> | [Resource](#resource) | WCOP The 'Copyright/Legal information' frame is a URL pointing at a webpage where the terms of use and ownership of the file is described. |
| **[copyrightMessage](#slot-copyrightmessage)** | <sub>0..\*</sub> | string | TCOP The 'Copyright message' frame, which must begin with a year and a space character (making five characters), is intended for the copyright holder of the original sound, not the audio file itself. The absence of this frame means only that the copyright information is unavailable or has been removed, and must not be interpreted to mean that the sound is public domain. Every time this field is displayed the field must be preceded with "Copyright". |
| **[date](#slot-date)** | <sub>0..\*</sub> | datetime | TDAT The 'Date' frame is a numeric string in the DDMM format containing the date for the recording. This field is always four characters long. |
| **[encodedBy](#slot-encodedby)** | <sub>0..\*</sub> | [Resource](#resource) | TENC The 'Encoded by' frame contains the name of the person or organisation that encoded the audio file. This field may contain a copyright message, if the audio file also is copyrighted by the encoder. Note that the RDF representation doesn't allow the copyright message in this field. Please move it to the copyrightMessage field. |
| **[encodingSettings](#slot-encodingsettings)** | <sub>0..\*</sub> | string | TSSE The 'Software/Hardware and settings used for encoding' frame includes the used audio encoder and its settings when the file was encoded. Hardware refers to hardware encoders, not the computer on which a program was run. |
| **[fileType](#slot-filetype)** | <sub>0..\*</sub> | string | TFLT The 'File type' frame indicates which type of audio this tag defines. The following type and refinements are defined: MPG MPEG Audio; /1 MPEG 1/2 layer I; /2 MPEG 1/2 layer II; /3 MPEG 1/2 layer III; /2.5 MPEG 2.5; /AAC Advanced audio compression; VQF Transform-domain Weighted Interleave Vector Quantization; PCM Pulse Code Modulated audio; |
| **[generalEncapsulatedObject](#slot-generalencapsulatedobject)** | <sub>0..\*</sub> | [Resource](#resource) | An arbitrary file embedded in an audio file. Inspired by http://www.id3.org/id3v2.3.0 sec. 4.16) |
| **[hasSynchronizedText](#slot-hassynchronizedtext)** | <sub>0..\*</sub> | [SynchronizedText](#synchronizedtext) | Links the ID3Audio with an instance of SynchronizedText |
| **[initialKey](#slot-initialkey)** | <sub>0..\*</sub> | string | TKEY The 'Initial key' frame contains the musical key in which the sound starts. It is represented as a string with a maximum length of three characters. The ground keys are represented with "A","B","C","D","E", "F" and "G" and halfkeys represented with "b" and "#". Minor is represented as "m". Example "Cbm". Off key is represented with an "o" only. |
| **[internationalStandardRecordingCode](#slot-internationalstandardrecordingcode)** | <sub>0..\*</sub> | string | TSRC The 'ISRC' frame should contain the International Standard Recording Code (ISRC) (12 characters). |
| **[internetRadioStationName](#slot-internetradiostationname)** | <sub>0..\*</sub> | string | TRSN The 'Internet radio station name' frame contains the name of the internet radio station from which the audio is streamed. |
| **[internetRadioStationOwner](#slot-internetradiostationowner)** | <sub>0..\*</sub> | [Resource](#resource) | TRSO The 'Internet radio station owner' frame contains the name of the owner of the internet radio station from which the audio is streamed. |
| **[interpretedBy](#slot-interpretedby)** | <sub>0..\*</sub> | [Resource](#resource) | TPE4 The 'Interpreted, remixed, or otherwise modified by' frame contains more information about the people behind a remix and similar interpretations of another existing piece. |
| **[involvedPerson](#slot-involvedperson)** | <sub>0..\*</sub> | [InvolvedPerson](#involvedperson) | Links an ID3 file to an InvolvedPerson, an equivalent of the involvedPeopleList tag. Since there might be a lot of people contributing to an audio file in various ways, such as musicians and technicians, the 'Text information frames' are often insufficient to list everyone involved in a project. The 'Involved people list' is a frame containing the names of those involved, and how they were involved. The body simply contains a terminated string with the involvement directly followed by a terminated string with the involvee followed by a new involvement and so on. There may only be one "IPLS" frame in each tag. |
| **[language](#slot-language)** | <sub>0..\*</sub> | string | TLAN The 'Language(s)' frame should contain the languages of the text or lyrics spoken or sung in the audio. The language is represented with three characters according to ISO-639-2. If more than one language is used in the text their language codes should follow according to their usage. Deprecated in favor of the more generic nie:language. |
| **[leadArtist](#slot-leadartist)** | <sub>0..\*</sub> | [Resource](#resource) | TPE1 The 'Lead artist(s)/Lead performer(s)/Soloist(s)/Performing group' is used for the main artist(s). They are seperated with the "/" character. |
| **[length](#slot-length)** | <sub>0..\*</sub> | string | TLEN The 'Length' frame contains the length of the audiofile in milliseconds, represented as a numeric string. |
| **[licensee](#slot-licensee)** | <sub>0..\*</sub> | [Resource](#resource) | TOWN The 'File owner/licensee' frame contains the name of the owner or licensee of the file and it's contents. |
| **[mediaType](#slot-mediatype)** | <sub>0..\*</sub> | string | TMED The 'Media type' frame describes from which media the sound originated. This may be a text string or a reference to the predefined media types found in the list below. References are made within "(" and ")" and are optionally followed by a text refinement, e.g. "(MC) with four channels". If a text refinement should begin with a "(" character it should be replaced with "((" in the same way as in the "TCO" frame. Predefined refinements is appended after the media type, e.g. "(CD/A)" or "(VID/PAL/VHS)". See http://www.id3.org/id3v2.3.0 for details. |
| **[musicCDIdentifier](#slot-musiccdidentifier)** | <sub>0..\*</sub> | string | This frame is intended for music that comes from a CD, so that the CD can be identified in databases such as the CDDB. The frame consists of a binary dump of the Table Of Contents, TOC, from the CD, which is a header of 4 bytes and then 8 bytes/track on the CD plus 8 bytes for the 'lead out' making a maximum of 804 bytes. The offset to the beginning of every track on the CD should be described with a four bytes absolute CD-frame address per track, and not with absolute time. This frame requires a present and valid "TRCK" frame, even if the CD's only got one track. There may only be one "MCDI" frame in each tag. |
| **[officialArtistWebpage](#slot-officialartistwebpage)** | <sub>0..\*</sub> | [Resource](#resource) | The source gives no description. |
| **[officialAudioSourceWebpage](#slot-officialaudiosourcewebpage)** | <sub>0..\*</sub> | [Resource](#resource) | WOAS The 'Official audio source webpage' frame is a URL pointing at the official webpage for the source of the audio file, e.g. a movie. |
| **[officialFileWebpage](#slot-officialfilewebpage)** | <sub>0..\*</sub> | [Resource](#resource) | WOAF The 'Official audio file webpage' frame is a URL pointing at a file specific webpage. |
| **[officialInternetRadioStationHomepage](#slot-officialinternetradiostationhomepage)** | <sub>0..\*</sub> | [Resource](#resource) | WORS The 'Official internet radio station homepage' contains a URL pointing at the homepage of the internet radio station. |
| **[originalAlbumTitle](#slot-originalalbumtitle)** | <sub>0..\*</sub> | string | TOAL The 'Original album/movie/show title' frame is intended for the title of the original recording (or source of sound), if for example the music in the file should be a cover of a previously released song. |
| **[originalArtist](#slot-originalartist)** | <sub>0..\*</sub> | [Resource](#resource) | TOPE The 'Original artist(s)/performer(s)' frame is intended for the performer(s) of the original recording, if for example the music in the file should be a cover of a previously released song. The performers are seperated with the "/" character. Note that in the RDF repressentation each orignal artist is represented with a separate triple. |
| **[originalFilename](#slot-originalfilename)** | <sub>0..\*</sub> | string | TOFN The 'Original filename' frame contains the preferred filename for the file, since some media doesn't allow the desired length of the filename. The filename is case sensitive and includes its suffix. |
| **[originalReleaseYear](#slot-originalreleaseyear)** | <sub>0..\*</sub> | integer | TORY The 'Original release year' frame is intended for the year when the original recording, if for example the music in the file should be a cover of a previously released song, was released. The field is formatted as in the "TYER" frame. |
| **[originalTextWriter](#slot-originaltextwriter)** | <sub>0..\*</sub> | [Resource](#resource) | TOLY The 'Original lyricist(s)/text writer(s)' frame is intended for the text writer(s) of the original recording, if for example the music in the file should be a cover of a previously released song. The text writers are seperated with the "/" character. Note that in the RDF representation each original lyricist is represented with a separate triple. |
| **[partOfSet](#slot-partofset)** | <sub>0..\*</sub> | string | TPOS The 'Part of a set' frame is a numeric string that describes which part of a set the audio came from. This frame is used if the source described in the "TALB" frame is divided into several mediums, e.g. a double CD. The value may be extended with a "/" character and a numeric string containing the total number of parts in the set. E.g. "1/2". |
| **[paymentURL](#slot-paymenturl)** | <sub>0..\*</sub> | [Resource](#resource) | WPAY The 'Payment' frame is a URL pointing at a webpage that will handle the process of paying for this file. |
| **[playlistDelay](#slot-playlistdelay)** | <sub>0..\*</sub> | integer | TDLY The 'Playlist delay' defines the numbers of milliseconds of silence between every song in a playlist. The player should use the "ETC" frame, if present, to skip initial silence and silence at the end of the audio to match the 'Playlist delay' time. The time is represented as a numeric string. |
| **[publisher](#slot-publisher)** | <sub>0..\*</sub> | [Resource](#resource) | TPUB The 'Publisher' frame simply contains the name of the label or publisher. |
| **[publishersWebpage](#slot-publisherswebpage)** | <sub>0..\*</sub> | [Resource](#resource) | WPUB The 'Publishers official webpage' frame is a URL pointing at the official wepage for the publisher. |
| **[recordingDate](#slot-recordingdate)** | <sub>0..\*</sub> | string | TRDA The 'Recording dates' frame is a intended to be used as complement to the "TYER", "TDAT" and "TIME" frames. E.g. "4th-7th June, 12th June" in combination with the "TYER" frame. |
| **[recordingYear](#slot-recordingyear)** | <sub>0..\*</sub> | integer | TYER The 'Year' frame is a numeric string with a year of the recording. This frames is always four characters long (until the year 10000). |
| **[subtitle](#slot-subtitle)** | <sub>0..\*</sub> | string | TIT3 The 'Subtitle/Description refinement' frame is used for information directly related to the contents title (e.g. "Op. 16" or "Performed live at Wembley"). |
| **[textWriter](#slot-textwriter)** | <sub>0..\*</sub> | [Resource](#resource) | TEXT The 'Lyricist(s)/Text writer(s)' frame is intended for the writer(s) of the text or lyrics in the recording. They are seperated with the "/" character. Note that in the RDF representation each text writer is represented with a separate triple. |
| **[time](#slot-time)** | <sub>0..\*</sub> | string | TIME The 'Time' frame is a numeric string in the HHMM format containing the time for the recording. This field is always four characters long. |
| **[title](#slot-title)** | <sub>0..\*</sub> | string | TIT2 The 'Title/Songname/Content description' frame is the actual name of the piece (e.g. "Adagio", "Hurricane Donna"). Deprecated in favor of the more generic nie:title. |
| **[trackNumber](#slot-tracknumber)** | <sub>0..\*</sub> | string | TRCK The 'Track number/Position in set' frame is a numeric string containing the order number of the audio-file on its original recording. This may be extended with a "/" character and a numeric string containing the total numer of tracks/elements on the original recording. E.g. "4/9". |
| **[uniqueFileIdentifier](#slot-uniquefileidentifier)** | <sub>0..\*</sub> | string | This frame's purpose is to be able to identify the audio file in a database that may contain more information relevant to the content. Since standardisation of such a database is beyond this document, all frames begin with a null-terminated string with a URL containing an email address, or a link to a location where an email address can be found, that belongs to the organisation responsible for this specific database implementation. Questions regarding the database should be sent to the indicated email address. The URL should not be used for the actual database queries. The string "http://www.id3.org/dummy/ufid.html" should be used for tests. Software that isn't told otherwise may safely remove such frames. The 'Owner identifier' must be non-empty (more than just a termination). The 'Owner identifier' is then followed by the actual identifier, which may be up to 64 bytes. There may be more than one "UFID" frame in a tag, but only one with the same 'Owner identifier'. |
| **[unsynchronizedTextContent](#slot-unsynchronizedtextcontent)** | <sub>0..\*</sub> | string | Unsynchronized text content. Inspired by the content part of the USLT frame defined in the ID3 2.3.0 Spec sec. 4.9 |
| **[unsynchronizedTextContentDescriptor](#slot-unsynchronizedtextcontentdescriptor)** | <sub>0..\*</sub> | string | The content descriptor of the unsynchronized text. Inspired by the Content Descriptor field of the USLT frame, defined in ID3 2.3.0 Spec sec. 4.9 |
| **[userDefinedFrame](#slot-userdefinedframe)** | <sub>0..\*</sub> | [UserDefinedFrame](#userdefinedframe) | Links the ID3 file to a user-defined frame. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### InvolvedPerson

Since there might be a lot of people contributing to an audio file in various ways, such as musicians and technicians, the 'Text information frames' are often insufficient to list everyone involved in a project. The 'Involved people list' is a frame containing the names of those involved, and how they were involved. The body simply contains a terminated string with the involvement directly followed by a terminated string with the involvee followed by a new involvement and so on. There may only be one "IPLS" frame in each tag.
Note that in this RDF representation each InvolvedPerson is represented with a separate instance of the InvolvedPerson class and with a separate involvedPerson triple.

URI: [nid3:InvolvedPerson](https://w3id.org/semanticdesktop/nid3#InvolvedPerson)

Exact mappings: [legacy_nid3:InvolvedPerson](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#InvolvedPerson)

![class_involvedperson_erd](images/class_involvedperson_erd.svg#only-light)![class_involvedperson_erd_dark](images/class_involvedperson_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[involvedPersonContact](#slot-involvedpersoncontact)** | <sub>0..\*</sub> | [Resource](#resource) | An actual contact to the involved person. |
| **[involvment](#slot-involvment)** | <sub>0..\*</sub> | string | How was this particular person involved in this particular track. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[ID3Audio](#id3audio)** : involvedPerson  <sub>0..\*</sub> 




### SynchronizedText

SYLT This is another way of incorporating the words, said or sung lyrics, in the audio file as text, this time, however, in sync with the audio. It might also be used to describing events e.g. occurring on a stage or on the screen in sync with the audio. The header includes a content descriptor, represented with as terminated textstring. If no descriptor is entered, 'Content descriptor' is $00 (00) only.

URI: [nid3:SynchronizedText](https://w3id.org/semanticdesktop/nid3#SynchronizedText)

Exact mappings: [legacy_nid3:SynchronizedText](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#SynchronizedText)

![class_synchronizedtext_erd](images/class_synchronizedtext_erd.svg#only-light)![class_synchronizedtext_erd_dark](images/class_synchronizedtext_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[hasSynchronizedTextElement](#slot-hassynchronizedtextelement)** | <sub>0..\*</sub> | [SynchronizedTextElement](#synchronizedtextelement) | Links the synchronized text object with the text elements. |
| **[synchronizedTextContentDescriptor](#slot-synchronizedtextcontentdescriptor)** | <sub>0..\*</sub> | string | Synchronized text content descriptor. Inspired by the content descriptor part of the SYLT frame defined in ID3 2.3.0 spec sec. 4.10 |
| **[textContentType](#slot-textcontenttype)** | <sub>0..\*</sub> | string | Content type: $00 is other $01 is lyrics $02 is text transcription $03 is movement/part name (e.g. "Adagio") $04 is events (e.g. "Don Quijote enters the stage") $05 is chord (e.g. "Bb F Fsus") $06 is trivia/'pop up' information |
| **[timestampFormat](#slot-timestampformat)** | <sub>0..\*</sub> | string | Time stamp format is: $01 Absolute time, 32 bit sized, using MPEG frames as unit $02 Absolute time, 32 bit sized, using milliseconds as unit |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[ID3Audio](#id3audio)** : hasSynchronizedText  <sub>0..\*</sub> 




### SynchronizedTextElement

An element of the synchronized text. It aggregates the actual text content, with the timestamp.

URI: [nid3:SynchronizedTextElement](https://w3id.org/semanticdesktop/nid3#SynchronizedTextElement)

Exact mappings: [legacy_nid3:SynchronizedTextElement](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#SynchronizedTextElement)

![class_synchronizedtextelement_erd](images/class_synchronizedtextelement_erd.svg#only-light)![class_synchronizedtextelement_erd_dark](images/class_synchronizedtextelement_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[textElementContent](#slot-textelementcontent)** | <sub>0..\*</sub> | string | The source gives no description. |
| **[textElementTimestamp](#slot-textelementtimestamp)** | <sub>0..\*</sub> | integer | The 'time stamp' is set to zero or the whole sync is omitted if located directly at the beginning of the sound. All time stamps should be sorted in chronological order. The sync can be considered as a validator of the subsequent string. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[SynchronizedText](#synchronizedtext)** : hasSynchronizedTextElement  <sub>0..\*</sub> 




### UserDefinedFrame

This frame is intended for one-string text information concerning the audiofile in a similar way to the other "T"-frames. The frame body consists of a description of the string, represented as a terminated string, followed by the actual string. There may be more than one "TXXX" frame in each tag, but only one with the same description.

URI: [nid3:UserDefinedFrame](https://w3id.org/semanticdesktop/nid3#UserDefinedFrame)

Exact mappings: [legacy_nid3:UserDefinedFrame](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#UserDefinedFrame)

![class_userdefinedframe_erd](images/class_userdefinedframe_erd.svg#only-light)![class_userdefinedframe_erd_dark](images/class_userdefinedframe_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[userDefinedFrameDescription](#slot-userdefinedframedescription)** | <sub>0..\*</sub> | string | Description of a user-defined frame. |
| **[userDefinedFrameValue](#slot-userdefinedframevalue)** | <sub>0..\*</sub> | string | Value of a user-defined frame. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Children

 * [UserDefinedURLFrame](#userdefinedurlframe) - This frame is intended for URL links concerning the audiofile in a similar way to the other "W"-frames. The frame body consists of a description of the string, represented as a terminated string, followed by the actual URL. The URL is always encoded with ISO-8859-1. There may be more than one "WXXX" frame in each tag, but only one with the same description.

#### Referenced by:

 *  **[ID3Audio](#id3audio)** : userDefinedFrame  <sub>0..\*</sub> 




### UserDefinedURLFrame

This frame is intended for URL links concerning the audiofile in a similar way to the other "W"-frames. The frame body consists of a description of the string, represented as a terminated string, followed by the actual URL. The URL is always encoded with ISO-8859-1. There may be more than one "WXXX" frame in each tag, but only one with the same description.

URI: [nid3:UserDefinedURLFrame](https://w3id.org/semanticdesktop/nid3#UserDefinedURLFrame)

Exact mappings: [legacy_nid3:UserDefinedURLFrame](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#UserDefinedURLFrame)


#### Local class diagram

![class_userdefinedurlframe_local](images/class_userdefinedurlframe_local.svg#only-light)![class_userdefinedurlframe_local_dark](images/class_userdefinedurlframe_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[UserDefinedFrame](#userdefinedframe)** |  |  |  |
| **[userDefinedFrameDescription](#slot-userdefinedframedescription)** | <sub>0..\*</sub> | string | Description of a user-defined frame. |
| **[userDefinedFrameValue](#slot-userdefinedframevalue)** | <sub>0..\*</sub> | string | Value of a user-defined frame. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [UserDefinedFrame](#userdefinedframe) - This frame is intended for one-string text information concerning the audiofile in a similar way to the other "T"-frames. The frame body consists of a description of the string, represented as a terminated string, followed by the actual string. There may be more than one "TXXX" frame in each tag, but only one with the same description. ([nid3:UserDefinedFrame](https://w3id.org/semanticdesktop/nid3#UserDefinedFrame))
     * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




## Slots


### Semantic Desktop base

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="slot-id"></a>**id**<br/>Identifier of a resource.<br/>URI: [base:id](https://w3id.org/semanticdesktop/base#id) | <sub>1..1</sub><br/>uriorcurie | [ID3Audio](#id3audio), [InvolvedPerson](#involvedperson), [Resource](#resource), [SynchronizedText](#synchronizedtext), [SynchronizedTextElement](#synchronizedtextelement), [UserDefinedFrame](#userdefinedframe), [UserDefinedURLFrame](#userdefinedurlframe) |

### NID3 vocabulary

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="slot-albumtitle"></a>**albumTitle**<br/>TALB The 'Album/Movie/Show title' frame is intended for the title of the recording(/source of sound) which the audio in the file is taken from.<br/>URI: [nid3:albumTitle](https://w3id.org/semanticdesktop/nid3#albumTitle)<br/>Exact mappings: [legacy_nid3:albumTitle](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#albumTitle) | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="slot-attachedpicture"></a>**attachedPicture**<br/>A picture attached to an audio file. The DataObject refered to by this property is usually interpreted as an nfo:Image Inspired by the attached picture tag defined in http://www.id3.org/id3v2.3.0 sec. 4.15)<br/>URI: [nid3:attachedPicture](https://w3id.org/semanticdesktop/nid3#attachedPicture)<br/>Exact mappings: [legacy_nid3:attachedPicture](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#attachedPicture)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#hasPart](https://w3id.org/semanticdesktop/nie#hasPart) | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="slot-audiofilesize"></a>**audiofileSize**<br/>TSIZ The 'Size' frame contains the size of the audiofile in bytes, excluding the ID3v2 tag, represented as a numeric string.<br/>URI: [nid3:audiofileSize](https://w3id.org/semanticdesktop/nid3#audiofileSize)<br/>Exact mappings: [legacy_nid3:audiofileSize](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#audiofileSize) | <sub>0..\*</sub><br/>integer | [ID3Audio](#id3audio) |
| <a id="slot-backgroundartist"></a>**backgroundArtist**<br/>TPE2 The 'Band/Orchestra/Accompaniment' frame is used for additional information about the performers in the recording.<br/>URI: [nid3:backgroundArtist](https://w3id.org/semanticdesktop/nid3#backgroundArtist)<br/>Exact mappings: [legacy_nid3:backgroundArtist](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#backgroundArtist)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nco#contributor](https://w3id.org/semanticdesktop/nco#contributor) | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="slot-beatsperminute"></a>**beatsPerMinute**<br/>TBPM The 'BPM' frame contains the number of beats per minute in the mainpart of the audio. The BPM is an integer and represented as a numerical string.<br/>URI: [nid3:beatsPerMinute](https://w3id.org/semanticdesktop/nid3#beatsPerMinute)<br/>Exact mappings: [legacy_nid3:beatsPerMinute](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#beatsPerMinute) | <sub>0..\*</sub><br/>integer | [ID3Audio](#id3audio) |
| <a id="slot-comments"></a>**comments**<br/>COMM - This frame is indended for any kind of full text information that does not fit in any other frame. It consists of a frame header followed by encoding, language and content descriptors and is ended with the actual comment as a text string. Newline characters are allowed in the comment text string. There may be more than one comment frame in each tag, but only one with the same language and content descriptor. Deprecated in favor of the more generic nie:comment.<br/>URI: [nid3:comments](https://w3id.org/semanticdesktop/nid3#comments)<br/>Exact mappings: [legacy_nid3:comments](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#comments)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#comment](https://w3id.org/semanticdesktop/nie#comment) | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="slot-commercialinformationurl"></a>**commercialInformationURL**<br/>WCOM The 'Commercial information' frame is a URL pointing at a webpage with information such as where the album can be bought. There may be more than one "WCOM" frame in a tag, but not with the same content.<br/>URI: [nid3:commercialInformationURL](https://w3id.org/semanticdesktop/nid3#commercialInformationURL)<br/>Exact mappings: [legacy_nid3:commercialInformationURL](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#commercialInformationURL) | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="slot-composer"></a>**composer**<br/>TCOM The 'Composer(s)' frame is intended for the name of the composer(s). They are seperated with the "/" character. Note that in the RDF representation each composer is represented with a separate triple.<br/>URI: [nid3:composer](https://w3id.org/semanticdesktop/nid3#composer)<br/>Exact mappings: [legacy_nid3:composer](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#composer)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nco#creator](https://w3id.org/semanticdesktop/nco#creator) | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="slot-conductor"></a>**conductor**<br/>TPE3 The 'Conductor' frame is used for the name of the conductor.<br/>URI: [nid3:conductor](https://w3id.org/semanticdesktop/nid3#conductor)<br/>Exact mappings: [legacy_nid3:conductor](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#conductor)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nco#contributor](https://w3id.org/semanticdesktop/nco#contributor) | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="slot-contentgroupdescription"></a>**contentGroupDescription**<br/>TIT1 The 'Content group description' frame is used if the sound belongs to a larger category of sounds/music. For example, classical music is often sorted in different musical sections (e.g. "Piano Concerto", "Weather - Hurricane").<br/>URI: [nid3:contentGroupDescription](https://w3id.org/semanticdesktop/nid3#contentGroupDescription)<br/>Exact mappings: [legacy_nid3:contentGroupDescription](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#contentGroupDescription) | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="slot-contenttype"></a>**contentType**<br/>TCON The 'Content type', which previously was stored as a one byte numeric value only, is now a numeric string. You may use one or several of the types as ID3v1.1 did or, since the category list would be impossible to maintain with accurate and up to date categories, define your own. References to the ID3v1 genres can be made by, as first byte, enter "(" followed by a number from the genres list (appendix A) and ended with a ")" character. This is optionally followed by a refinement, e.g. "(21)" or "(4)Eurodisco". Several references can be made in the same frame, e.g. "(51)(39)". If the refinement should begin with a "(" character it should be replaced with "((", e.g. "((I can figure out any genre)" or "(55)((I think...)". The following new content types is defined in ID3v2 and is implemented in the same way as the numerig content types, e.g. "(RX)". RX Remix CR Cover<br/>URI: [nid3:contentType](https://w3id.org/semanticdesktop/nid3#contentType)<br/>Exact mappings: [legacy_nid3:contentType](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#contentType) | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="slot-copyrightinformationurl"></a>**copyrightInformationURL**<br/>WCOP The 'Copyright/Legal information' frame is a URL pointing at a webpage where the terms of use and ownership of the file is described.<br/>URI: [nid3:copyrightInformationURL](https://w3id.org/semanticdesktop/nid3#copyrightInformationURL)<br/>Exact mappings: [legacy_nid3:copyrightInformationURL](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#copyrightInformationURL) | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="slot-copyrightmessage"></a>**copyrightMessage**<br/>TCOP The 'Copyright message' frame, which must begin with a year and a space character (making five characters), is intended for the copyright holder of the original sound, not the audio file itself. The absence of this frame means only that the copyright information is unavailable or has been removed, and must not be interpreted to mean that the sound is public domain. Every time this field is displayed the field must be preceded with "Copyright".<br/>URI: [nid3:copyrightMessage](https://w3id.org/semanticdesktop/nid3#copyrightMessage)<br/>Exact mappings: [legacy_nid3:copyrightMessage](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#copyrightMessage)<br/>Broad mappings: [http://purl.org/dc/elements/1.1/rights](http://purl.org/dc/elements/1.1/rights) | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="slot-date"></a>**date**<br/>TDAT The 'Date' frame is a numeric string in the DDMM format containing the date for the recording. This field is always four characters long.<br/>URI: [nid3:date](https://w3id.org/semanticdesktop/nid3#date)<br/>Exact mappings: [legacy_nid3:date](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#date)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#contentCreated](https://w3id.org/semanticdesktop/nie#contentCreated) | <sub>0..\*</sub><br/>datetime | [ID3Audio](#id3audio) |
| <a id="slot-encodedby"></a>**encodedBy**<br/>TENC The 'Encoded by' frame contains the name of the person or organisation that encoded the audio file. This field may contain a copyright message, if the audio file also is copyrighted by the encoder. Note that the RDF representation doesn't allow the copyright message in this field. Please move it to the copyrightMessage field.<br/>URI: [nid3:encodedBy](https://w3id.org/semanticdesktop/nid3#encodedBy)<br/>Exact mappings: [legacy_nid3:encodedBy](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#encodedBy)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nco#contributor](https://w3id.org/semanticdesktop/nco#contributor) | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="slot-encodingsettings"></a>**encodingSettings**<br/>TSSE The 'Software/Hardware and settings used for encoding' frame includes the used audio encoder and its settings when the file was encoded. Hardware refers to hardware encoders, not the computer on which a program was run.<br/>URI: [nid3:encodingSettings](https://w3id.org/semanticdesktop/nid3#encodingSettings)<br/>Exact mappings: [legacy_nid3:encodingSettings](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#encodingSettings) | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="slot-fileowner"></a>**fileOwner**<br/>TOWN The 'File owner/licensee' frame contains the name of the owner or licensee of the file and it's contents.<br/>URI: [nid3:fileOwner](https://w3id.org/semanticdesktop/nid3#fileOwner)<br/>Exact mappings: [legacy_nid3:fileOwner](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#fileOwner)<br/>Broad mappings: [http://purl.org/dc/elements/1.1/rights](http://purl.org/dc/elements/1.1/rights) | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="slot-filetype"></a>**fileType**<br/>TFLT The 'File type' frame indicates which type of audio this tag defines. The following type and refinements are defined: MPG MPEG Audio; /1 MPEG 1/2 layer I; /2 MPEG 1/2 layer II; /3 MPEG 1/2 layer III; /2.5 MPEG 2.5; /AAC Advanced audio compression; VQF Transform-domain Weighted Interleave Vector Quantization; PCM Pulse Code Modulated audio;<br/>URI: [nid3:fileType](https://w3id.org/semanticdesktop/nid3#fileType)<br/>Exact mappings: [legacy_nid3:fileType](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#fileType) | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="slot-generalencapsulatedobject"></a>**generalEncapsulatedObject**<br/>An arbitrary file embedded in an audio file. Inspired by http://www.id3.org/id3v2.3.0 sec. 4.16)<br/>URI: [nid3:generalEncapsulatedObject](https://w3id.org/semanticdesktop/nid3#generalEncapsulatedObject)<br/>Exact mappings: [legacy_nid3:generalEncapsulatedObject](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#generalEncapsulatedObject)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#hasPart](https://w3id.org/semanticdesktop/nie#hasPart) | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="slot-hassynchronizedtext"></a>**hasSynchronizedText**<br/>Links the ID3Audio with an instance of SynchronizedText<br/>URI: [nid3:hasSynchronizedText](https://w3id.org/semanticdesktop/nid3#hasSynchronizedText)<br/>Exact mappings: [legacy_nid3:hasSynchronizedText](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#hasSynchronizedText) | <sub>0..\*</sub><br/>[SynchronizedText](#synchronizedtext) | [ID3Audio](#id3audio) |
| <a id="slot-hassynchronizedtextelement"></a>**hasSynchronizedTextElement**<br/>Links the synchronized text object with the text elements.<br/>URI: [nid3:hasSynchronizedTextElement](https://w3id.org/semanticdesktop/nid3#hasSynchronizedTextElement)<br/>Exact mappings: [legacy_nid3:hasSynchronizedTextElement](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#hasSynchronizedTextElement) | <sub>0..\*</sub><br/>[SynchronizedTextElement](#synchronizedtextelement) | [SynchronizedText](#synchronizedtext) |
| <a id="slot-initialkey"></a>**initialKey**<br/>TKEY The 'Initial key' frame contains the musical key in which the sound starts. It is represented as a string with a maximum length of three characters. The ground keys are represented with "A","B","C","D","E", "F" and "G" and halfkeys represented with "b" and "#". Minor is represented as "m". Example "Cbm". Off key is represented with an "o" only.<br/>URI: [nid3:initialKey](https://w3id.org/semanticdesktop/nid3#initialKey)<br/>Exact mappings: [legacy_nid3:initialKey](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#initialKey) | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="slot-internationalstandardrecordingcode"></a>**internationalStandardRecordingCode**<br/>TSRC The 'ISRC' frame should contain the International Standard Recording Code (ISRC) (12 characters).<br/>URI: [nid3:internationalStandardRecordingCode](https://w3id.org/semanticdesktop/nid3#internationalStandardRecordingCode)<br/>Exact mappings: [legacy_nid3:internationalStandardRecordingCode](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#internationalStandardRecordingCode) | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="slot-internetradiostationname"></a>**internetRadioStationName**<br/>TRSN The 'Internet radio station name' frame contains the name of the internet radio station from which the audio is streamed.<br/>URI: [nid3:internetRadioStationName](https://w3id.org/semanticdesktop/nid3#internetRadioStationName)<br/>Exact mappings: [legacy_nid3:internetRadioStationName](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#internetRadioStationName) | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="slot-internetradiostationowner"></a>**internetRadioStationOwner**<br/>TRSO The 'Internet radio station owner' frame contains the name of the owner of the internet radio station from which the audio is streamed.<br/>URI: [nid3:internetRadioStationOwner](https://w3id.org/semanticdesktop/nid3#internetRadioStationOwner)<br/>Exact mappings: [legacy_nid3:internetRadioStationOwner](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#internetRadioStationOwner) | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="slot-interpretedby"></a>**interpretedBy**<br/>TPE4 The 'Interpreted, remixed, or otherwise modified by' frame contains more information about the people behind a remix and similar interpretations of another existing piece.<br/>URI: [nid3:interpretedBy](https://w3id.org/semanticdesktop/nid3#interpretedBy)<br/>Exact mappings: [legacy_nid3:interpretedBy](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#interpretedBy)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nco#contributor](https://w3id.org/semanticdesktop/nco#contributor) | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="slot-involvedperson"></a>**involvedPerson**<br/>Links an ID3 file to an InvolvedPerson, an equivalent of the involvedPeopleList tag. Since there might be a lot of people contributing to an audio file in various ways, such as musicians and technicians, the 'Text information frames' are often insufficient to list everyone involved in a project. The 'Involved people list' is a frame containing the names of those involved, and how they were involved. The body simply contains a terminated string with the involvement directly followed by a terminated string with the involvee followed by a new involvement and so on. There may only be one "IPLS" frame in each tag.<br/>URI: [nid3:involvedPerson](https://w3id.org/semanticdesktop/nid3#involvedPerson)<br/>Exact mappings: [legacy_nid3:involvedPerson](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#involvedPerson) | <sub>0..\*</sub><br/>[InvolvedPerson](#involvedperson) | [ID3Audio](#id3audio) |
| <a id="slot-involvedpersoncontact"></a>**involvedPersonContact**<br/>An actual contact to the involved person.<br/>URI: [nid3:involvedPersonContact](https://w3id.org/semanticdesktop/nid3#involvedPersonContact)<br/>Exact mappings: [legacy_nid3:involvedPersonContact](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#involvedPersonContact) | <sub>0..\*</sub><br/>[Resource](#resource) | [InvolvedPerson](#involvedperson) |
| <a id="slot-involvment"></a>**involvment**<br/>How was this particular person involved in this particular track.<br/>URI: [nid3:involvment](https://w3id.org/semanticdesktop/nid3#involvment)<br/>Exact mappings: [legacy_nid3:involvment](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#involvment) | <sub>0..\*</sub><br/>string | [InvolvedPerson](#involvedperson) |
| <a id="slot-language"></a>**language**<br/>TLAN The 'Language(s)' frame should contain the languages of the text or lyrics spoken or sung in the audio. The language is represented with three characters according to ISO-639-2. If more than one language is used in the text their language codes should follow according to their usage. Deprecated in favor of the more generic nie:language.<br/>URI: [nid3:language](https://w3id.org/semanticdesktop/nid3#language)<br/>Exact mappings: [legacy_nid3:language](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#language)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#language](https://w3id.org/semanticdesktop/nie#language) | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="slot-leadartist"></a>**leadArtist**<br/>TPE1 The 'Lead artist(s)/Lead performer(s)/Soloist(s)/Performing group' is used for the main artist(s). They are seperated with the "/" character.<br/>URI: [nid3:leadArtist](https://w3id.org/semanticdesktop/nid3#leadArtist)<br/>Exact mappings: [legacy_nid3:leadArtist](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#leadArtist)<br/>Broad mappings: [http://purl.org/dc/elements/1.1/creator](http://purl.org/dc/elements/1.1/creator) | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="slot-length"></a>**length**<br/>TLEN The 'Length' frame contains the length of the audiofile in milliseconds, represented as a numeric string.<br/>URI: [nid3:length](https://w3id.org/semanticdesktop/nid3#length)<br/>Exact mappings: [legacy_nid3:length](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#length) | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="slot-licensee"></a>**licensee**<br/>TOWN The 'File owner/licensee' frame contains the name of the owner or licensee of the file and it's contents.<br/>URI: [nid3:licensee](https://w3id.org/semanticdesktop/nid3#licensee)<br/>Exact mappings: [legacy_nid3:licensee](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#licensee) | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="slot-mediatype"></a>**mediaType**<br/>TMED The 'Media type' frame describes from which media the sound originated. This may be a text string or a reference to the predefined media types found in the list below. References are made within "(" and ")" and are optionally followed by a text refinement, e.g. "(MC) with four channels". If a text refinement should begin with a "(" character it should be replaced with "((" in the same way as in the "TCO" frame. Predefined refinements is appended after the media type, e.g. "(CD/A)" or "(VID/PAL/VHS)". See http://www.id3.org/id3v2.3.0 for details.<br/>URI: [nid3:mediaType](https://w3id.org/semanticdesktop/nid3#mediaType)<br/>Exact mappings: [legacy_nid3:mediaType](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#mediaType) | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="slot-musiccdidentifier"></a>**musicCDIdentifier**<br/>This frame is intended for music that comes from a CD, so that the CD can be identified in databases such as the CDDB. The frame consists of a binary dump of the Table Of Contents, TOC, from the CD, which is a header of 4 bytes and then 8 bytes/track on the CD plus 8 bytes for the 'lead out' making a maximum of 804 bytes. The offset to the beginning of every track on the CD should be described with a four bytes absolute CD-frame address per track, and not with absolute time. This frame requires a present and valid "TRCK" frame, even if the CD's only got one track. There may only be one "MCDI" frame in each tag.<br/>URI: [nid3:musicCDIdentifier](https://w3id.org/semanticdesktop/nid3#musicCDIdentifier)<br/>Exact mappings: [legacy_nid3:musicCDIdentifier](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#musicCDIdentifier) | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="slot-officialartistwebpage"></a>**officialArtistWebpage**<br/>The source gives no description.<br/>URI: [nid3:officialArtistWebpage](https://w3id.org/semanticdesktop/nid3#officialArtistWebpage)<br/>Exact mappings: [legacy_nid3:officialArtistWebpage](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#officialArtistWebpage) | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="slot-officialaudiosourcewebpage"></a>**officialAudioSourceWebpage**<br/>WOAS The 'Official audio source webpage' frame is a URL pointing at the official webpage for the source of the audio file, e.g. a movie.<br/>URI: [nid3:officialAudioSourceWebpage](https://w3id.org/semanticdesktop/nid3#officialAudioSourceWebpage)<br/>Exact mappings: [legacy_nid3:officialAudioSourceWebpage](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#officialAudioSourceWebpage) | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="slot-officialfilewebpage"></a>**officialFileWebpage**<br/>WOAF The 'Official audio file webpage' frame is a URL pointing at a file specific webpage.<br/>URI: [nid3:officialFileWebpage](https://w3id.org/semanticdesktop/nid3#officialFileWebpage)<br/>Exact mappings: [legacy_nid3:officialFileWebpage](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#officialFileWebpage) | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="slot-officialinternetradiostationhomepage"></a>**officialInternetRadioStationHomepage**<br/>WORS The 'Official internet radio station homepage' contains a URL pointing at the homepage of the internet radio station.<br/>URI: [nid3:officialInternetRadioStationHomepage](https://w3id.org/semanticdesktop/nid3#officialInternetRadioStationHomepage)<br/>Exact mappings: [legacy_nid3:officialInternetRadioStationHomepage](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#officialInternetRadioStationHomepage) | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="slot-originalalbumtitle"></a>**originalAlbumTitle**<br/>TOAL The 'Original album/movie/show title' frame is intended for the title of the original recording (or source of sound), if for example the music in the file should be a cover of a previously released song.<br/>URI: [nid3:originalAlbumTitle](https://w3id.org/semanticdesktop/nid3#originalAlbumTitle)<br/>Exact mappings: [legacy_nid3:originalAlbumTitle](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#originalAlbumTitle) | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="slot-originalartist"></a>**originalArtist**<br/>TOPE The 'Original artist(s)/performer(s)' frame is intended for the performer(s) of the original recording, if for example the music in the file should be a cover of a previously released song. The performers are seperated with the "/" character. Note that in the RDF repressentation each orignal artist is represented with a separate triple.<br/>URI: [nid3:originalArtist](https://w3id.org/semanticdesktop/nid3#originalArtist)<br/>Exact mappings: [legacy_nid3:originalArtist](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#originalArtist)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nco#creator](https://w3id.org/semanticdesktop/nco#creator) | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="slot-originalfilename"></a>**originalFilename**<br/>TOFN The 'Original filename' frame contains the preferred filename for the file, since some media doesn't allow the desired length of the filename. The filename is case sensitive and includes its suffix.<br/>URI: [nid3:originalFilename](https://w3id.org/semanticdesktop/nid3#originalFilename)<br/>Exact mappings: [legacy_nid3:originalFilename](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#originalFilename) | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="slot-originalreleaseyear"></a>**originalReleaseYear**<br/>TORY The 'Original release year' frame is intended for the year when the original recording, if for example the music in the file should be a cover of a previously released song, was released. The field is formatted as in the "TYER" frame.<br/>URI: [nid3:originalReleaseYear](https://w3id.org/semanticdesktop/nid3#originalReleaseYear)<br/>Exact mappings: [legacy_nid3:originalReleaseYear](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#originalReleaseYear) | <sub>0..\*</sub><br/>integer | [ID3Audio](#id3audio) |
| <a id="slot-originaltextwriter"></a>**originalTextWriter**<br/>TOLY The 'Original lyricist(s)/text writer(s)' frame is intended for the text writer(s) of the original recording, if for example the music in the file should be a cover of a previously released song. The text writers are seperated with the "/" character. Note that in the RDF representation each original lyricist is represented with a separate triple.<br/>URI: [nid3:originalTextWriter](https://w3id.org/semanticdesktop/nid3#originalTextWriter)<br/>Exact mappings: [legacy_nid3:originalTextWriter](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#originalTextWriter)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nco#contributor](https://w3id.org/semanticdesktop/nco#contributor) | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="slot-partofset"></a>**partOfSet**<br/>TPOS The 'Part of a set' frame is a numeric string that describes which part of a set the audio came from. This frame is used if the source described in the "TALB" frame is divided into several mediums, e.g. a double CD. The value may be extended with a "/" character and a numeric string containing the total number of parts in the set. E.g. "1/2".<br/>URI: [nid3:partOfSet](https://w3id.org/semanticdesktop/nid3#partOfSet)<br/>Exact mappings: [legacy_nid3:partOfSet](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#partOfSet) | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="slot-paymenturl"></a>**paymentURL**<br/>WPAY The 'Payment' frame is a URL pointing at a webpage that will handle the process of paying for this file.<br/>URI: [nid3:paymentURL](https://w3id.org/semanticdesktop/nid3#paymentURL)<br/>Exact mappings: [legacy_nid3:paymentURL](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#paymentURL) | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="slot-playlistdelay"></a>**playlistDelay**<br/>TDLY The 'Playlist delay' defines the numbers of milliseconds of silence between every song in a playlist. The player should use the "ETC" frame, if present, to skip initial silence and silence at the end of the audio to match the 'Playlist delay' time. The time is represented as a numeric string.<br/>URI: [nid3:playlistDelay](https://w3id.org/semanticdesktop/nid3#playlistDelay)<br/>Exact mappings: [legacy_nid3:playlistDelay](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#playlistDelay) | <sub>0..\*</sub><br/>integer | [ID3Audio](#id3audio) |
| <a id="slot-publisher"></a>**publisher**<br/>TPUB The 'Publisher' frame simply contains the name of the label or publisher.<br/>URI: [nid3:publisher](https://w3id.org/semanticdesktop/nid3#publisher)<br/>Exact mappings: [legacy_nid3:publisher](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#publisher)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nco#publisher](https://w3id.org/semanticdesktop/nco#publisher) | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="slot-publisherswebpage"></a>**publishersWebpage**<br/>WPUB The 'Publishers official webpage' frame is a URL pointing at the official wepage for the publisher.<br/>URI: [nid3:publishersWebpage](https://w3id.org/semanticdesktop/nid3#publishersWebpage)<br/>Exact mappings: [legacy_nid3:publishersWebpage](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#publishersWebpage) | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="slot-recordingdate"></a>**recordingDate**<br/>TRDA The 'Recording dates' frame is a intended to be used as complement to the "TYER", "TDAT" and "TIME" frames. E.g. "4th-7th June, 12th June" in combination with the "TYER" frame.<br/>URI: [nid3:recordingDate](https://w3id.org/semanticdesktop/nid3#recordingDate)<br/>Exact mappings: [legacy_nid3:recordingDate](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#recordingDate) | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="slot-recordingyear"></a>**recordingYear**<br/>TYER The 'Year' frame is a numeric string with a year of the recording. This frames is always four characters long (until the year 10000).<br/>URI: [nid3:recordingYear](https://w3id.org/semanticdesktop/nid3#recordingYear)<br/>Exact mappings: [legacy_nid3:recordingYear](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#recordingYear) | <sub>0..\*</sub><br/>integer | [ID3Audio](#id3audio) |
| <a id="slot-subtitle"></a>**subtitle**<br/>TIT3 The 'Subtitle/Description refinement' frame is used for information directly related to the contents title (e.g. "Op. 16" or "Performed live at Wembley").<br/>URI: [nid3:subtitle](https://w3id.org/semanticdesktop/nid3#subtitle)<br/>Exact mappings: [legacy_nid3:subtitle](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#subtitle) | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="slot-synchronizedtextcontentdescriptor"></a>**synchronizedTextContentDescriptor**<br/>Synchronized text content descriptor. Inspired by the content descriptor part of the SYLT frame defined in ID3 2.3.0 spec sec. 4.10<br/>URI: [nid3:synchronizedTextContentDescriptor](https://w3id.org/semanticdesktop/nid3#synchronizedTextContentDescriptor)<br/>Exact mappings: [legacy_nid3:synchronizedTextContentDescriptor](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#synchronizedTextContentDescriptor) | <sub>0..\*</sub><br/>string | [SynchronizedText](#synchronizedtext) |
| <a id="slot-textcontenttype"></a>**textContentType**<br/>Content type: $00 is other $01 is lyrics $02 is text transcription $03 is movement/part name (e.g. "Adagio") $04 is events (e.g. "Don Quijote enters the stage") $05 is chord (e.g. "Bb F Fsus") $06 is trivia/'pop up' information<br/>URI: [nid3:textContentType](https://w3id.org/semanticdesktop/nid3#textContentType)<br/>Exact mappings: [legacy_nid3:textContentType](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#textContentType) | <sub>0..\*</sub><br/>string | [SynchronizedText](#synchronizedtext) |
| <a id="slot-textelementcontent"></a>**textElementContent**<br/>The source gives no description.<br/>URI: [nid3:textElementContent](https://w3id.org/semanticdesktop/nid3#textElementContent)<br/>Exact mappings: [legacy_nid3:textElementContent](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#textElementContent) | <sub>0..\*</sub><br/>string | [SynchronizedTextElement](#synchronizedtextelement) |
| <a id="slot-textelementtimestamp"></a>**textElementTimestamp**<br/>The 'time stamp' is set to zero or the whole sync is omitted if located directly at the beginning of the sound. All time stamps should be sorted in chronological order. The sync can be considered as a validator of the subsequent string.<br/>URI: [nid3:textElementTimestamp](https://w3id.org/semanticdesktop/nid3#textElementTimestamp)<br/>Exact mappings: [legacy_nid3:textElementTimestamp](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#textElementTimestamp) | <sub>0..\*</sub><br/>integer | [SynchronizedTextElement](#synchronizedtextelement) |
| <a id="slot-textwriter"></a>**textWriter**<br/>TEXT The 'Lyricist(s)/Text writer(s)' frame is intended for the writer(s) of the text or lyrics in the recording. They are seperated with the "/" character. Note that in the RDF representation each text writer is represented with a separate triple.<br/>URI: [nid3:textWriter](https://w3id.org/semanticdesktop/nid3#textWriter)<br/>Exact mappings: [legacy_nid3:textWriter](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#textWriter)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nco#contributor](https://w3id.org/semanticdesktop/nco#contributor) | <sub>0..\*</sub><br/>[Resource](#resource) | [ID3Audio](#id3audio) |
| <a id="slot-time"></a>**time**<br/>TIME The 'Time' frame is a numeric string in the HHMM format containing the time for the recording. This field is always four characters long.<br/>URI: [nid3:time](https://w3id.org/semanticdesktop/nid3#time)<br/>Exact mappings: [legacy_nid3:time](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#time) | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="slot-timestampformat"></a>**timestampFormat**<br/>Time stamp format is: $01 Absolute time, 32 bit sized, using MPEG frames as unit $02 Absolute time, 32 bit sized, using milliseconds as unit<br/>URI: [nid3:timestampFormat](https://w3id.org/semanticdesktop/nid3#timestampFormat)<br/>Exact mappings: [legacy_nid3:timestampFormat](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#timestampFormat) | <sub>0..\*</sub><br/>string | [SynchronizedText](#synchronizedtext) |
| <a id="slot-title"></a>**title**<br/>TIT2 The 'Title/Songname/Content description' frame is the actual name of the piece (e.g. "Adagio", "Hurricane Donna"). Deprecated in favor of the more generic nie:title.<br/>URI: [nid3:title](https://w3id.org/semanticdesktop/nid3#title)<br/>Exact mappings: [legacy_nid3:title](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#title)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#title](https://w3id.org/semanticdesktop/nie#title) | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="slot-tracknumber"></a>**trackNumber**<br/>TRCK The 'Track number/Position in set' frame is a numeric string containing the order number of the audio-file on its original recording. This may be extended with a "/" character and a numeric string containing the total numer of tracks/elements on the original recording. E.g. "4/9".<br/>URI: [nid3:trackNumber](https://w3id.org/semanticdesktop/nid3#trackNumber)<br/>Exact mappings: [legacy_nid3:trackNumber](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#trackNumber) | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="slot-uniquefileidentifier"></a>**uniqueFileIdentifier**<br/>This frame's purpose is to be able to identify the audio file in a database that may contain more information relevant to the content. Since standardisation of such a database is beyond this document, all frames begin with a null-terminated string with a URL containing an email address, or a link to a location where an email address can be found, that belongs to the organisation responsible for this specific database implementation. Questions regarding the database should be sent to the indicated email address. The URL should not be used for the actual database queries. The string "http://www.id3.org/dummy/ufid.html" should be used for tests. Software that isn't told otherwise may safely remove such frames. The 'Owner identifier' must be non-empty (more than just a termination). The 'Owner identifier' is then followed by the actual identifier, which may be up to 64 bytes. There may be more than one "UFID" frame in a tag, but only one with the same 'Owner identifier'.<br/>URI: [nid3:uniqueFileIdentifier](https://w3id.org/semanticdesktop/nid3#uniqueFileIdentifier)<br/>Exact mappings: [legacy_nid3:uniqueFileIdentifier](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#uniqueFileIdentifier)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#identifier](https://w3id.org/semanticdesktop/nie#identifier) | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="slot-unsynchronizedtextcontent"></a>**unsynchronizedTextContent**<br/>Unsynchronized text content. Inspired by the content part of the USLT frame defined in the ID3 2.3.0 Spec sec. 4.9<br/>URI: [nid3:unsynchronizedTextContent](https://w3id.org/semanticdesktop/nid3#unsynchronizedTextContent)<br/>Exact mappings: [legacy_nid3:unsynchronizedTextContent](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#unsynchronizedTextContent)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#plainTextContent](https://w3id.org/semanticdesktop/nie#plainTextContent) | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="slot-unsynchronizedtextcontentdescriptor"></a>**unsynchronizedTextContentDescriptor**<br/>The content descriptor of the unsynchronized text. Inspired by the Content Descriptor field of the USLT frame, defined in ID3 2.3.0 Spec sec. 4.9<br/>URI: [nid3:unsynchronizedTextContentDescriptor](https://w3id.org/semanticdesktop/nid3#unsynchronizedTextContentDescriptor)<br/>Exact mappings: [legacy_nid3:unsynchronizedTextContentDescriptor](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#unsynchronizedTextContentDescriptor) | <sub>0..\*</sub><br/>string | [ID3Audio](#id3audio) |
| <a id="slot-userdefinedframe"></a>**userDefinedFrame**<br/>Links the ID3 file to a user-defined frame.<br/>URI: [nid3:userDefinedFrame](https://w3id.org/semanticdesktop/nid3#userDefinedFrame)<br/>Exact mappings: [legacy_nid3:userDefinedFrame](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#userDefinedFrame) | <sub>0..\*</sub><br/>[UserDefinedFrame](#userdefinedframe) | [ID3Audio](#id3audio) |
| <a id="slot-userdefinedframedescription"></a>**userDefinedFrameDescription**<br/>Description of a user-defined frame.<br/>URI: [nid3:userDefinedFrameDescription](https://w3id.org/semanticdesktop/nid3#userDefinedFrameDescription)<br/>Exact mappings: [legacy_nid3:userDefinedFrameDescription](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#userDefinedFrameDescription) | <sub>0..\*</sub><br/>string | [UserDefinedFrame](#userdefinedframe), [UserDefinedURLFrame](#userdefinedurlframe) |
| <a id="slot-userdefinedframevalue"></a>**userDefinedFrameValue**<br/>Value of a user-defined frame.<br/>URI: [nid3:userDefinedFrameValue](https://w3id.org/semanticdesktop/nid3#userDefinedFrameValue)<br/>Exact mappings: [legacy_nid3:userDefinedFrameValue](http://www.semanticdesktop.org/ontologies/2007/05/10/nid3#userDefinedFrameValue) | <sub>0..\*</sub><br/>string | [UserDefinedFrame](#userdefinedframe), [UserDefinedURLFrame](#userdefinedurlframe) |

