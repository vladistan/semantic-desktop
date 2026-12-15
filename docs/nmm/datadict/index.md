
# NMM


**metamodel version:** 1.12.0

**version:** 0.1.0


The NMM vocabulary, adapted from its upstream source.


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
| [NMM vocabulary](#nmm-vocabulary) | `https://w3id.org/semanticdesktop/nmm` | 6 | 0 |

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

 * [Movie](#movie) - A Movie
 * [MusicAlbum](#musicalbum) - The music album as provided by the publisher. Not to be confused with media lists or collections.
 * [MusicPiece](#musicpiece) - Used to assign music-specific properties such a BPM to video and audio
 * [TVSeason](#tvseason) - A season of a TV Show
 * [TVSeries](#tvseries) - A TV Series has multiple seasons and episodes
 * [TVShow](#tvshow) - A TV Show

#### Referenced by:

 *  **[MusicAlbum](#musicalbum)** : albumArtist  <sub>0..\*</sub> 
 *  **[MusicAlbum](#musicalbum)** : albumConductor  <sub>0..\*</sub> 
 *  **[MusicAlbum](#musicalbum)** : albumProducer  <sub>0..\*</sub> 
 *  **[MusicPiece](#musicpiece)** : composer  <sub>0..\*</sub> 
 *  **[MusicPiece](#musicpiece)** : lyricist  <sub>0..\*</sub> 
 *  **[MusicPiece](#musicpiece)** : performer  <sub>0..\*</sub> 




## NMM vocabulary

Schema `https://w3id.org/semanticdesktop/nmm`

The NMM vocabulary, adapted from its upstream source.

| Name | Kind | Description |
| --- | --- | --- |
| [Movie](#movie) | Class | A Movie |
| [MusicAlbum](#musicalbum) | Class | The music album as provided by the publisher. Not to be confused with media lists or collections. |
| [MusicPiece](#musicpiece) | Class | Used to assign music-specific properties such a BPM to video and audio |
| [TVSeason](#tvseason) | Class | A season of a TV Show |
| [TVSeries](#tvseries) | Class | A TV Series has multiple seasons and episodes |
| [TVShow](#tvshow) | Class | A TV Show |
![section_nmm_vocabulary_erd](images/section_nmm_vocabulary_erd.svg#only-light)![section_nmm_vocabulary_erd_dark](images/section_nmm_vocabulary_erd_dark.svg#only-dark)

### Movie

A Movie

URI: [nmm:Movie](https://w3id.org/semanticdesktop/nmm#Movie)

Exact mappings: [legacy_nmm:Movie](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#Movie)

Broad mappings: [https://w3id.org/semanticdesktop/nfo#Video](https://w3id.org/semanticdesktop/nfo#Video)


#### Local class diagram

![class_movie_local](images/class_movie_local.svg#only-light)![class_movie_local_dark](images/class_movie_local_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### MusicAlbum

The music album as provided by the publisher. Not to be confused with media lists or collections.

URI: [nmm:MusicAlbum](https://w3id.org/semanticdesktop/nmm#MusicAlbum)

Exact mappings: [legacy_nmm:MusicAlbum](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#MusicAlbum)

Broad mappings: [https://w3id.org/semanticdesktop/nfo#MediaList](https://w3id.org/semanticdesktop/nfo#MediaList)

![class_musicalbum_erd](images/class_musicalbum_erd.svg#only-light)![class_musicalbum_erd_dark](images/class_musicalbum_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[albumArtist](#slot-albumartist)** | <sub>0..\*</sub> | [Resource](#resource) | The artist of a music album, not to be confused with the performers of the individual music pieces. |
| **[albumConductor](#slot-albumconductor)** | <sub>0..\*</sub> | [Resource](#resource) | The conductor of the orchestra of a classical music album. |
| **[albumGain](#slot-albumgain)** | <sub>0..1</sub> | float | ReplayGain album(audiophile) gain |
| **[albumPeakGain](#slot-albumpeakgain)** | <sub>0..1</sub> | float | ReplayGain album(audiophile) peak gain |
| **[albumProducer](#slot-albumproducer)** | <sub>0..\*</sub> | [Resource](#resource) | The producer of a music album. |
| **[albumTrackCount](#slot-albumtrackcount)** | <sub>0..1</sub> | integer | The number of tracks in a music album. |
| **[internationalStandardRecordingCode](#slot-internationalstandardrecordingcode)** | <sub>0..1</sub> | string | ISRC ID. Format: 'CC-XXX-YY-NNNNN' |
| **[musicBrainzAlbumID](#slot-musicbrainzalbumid)** | <sub>0..1</sub> | string | MusicBrainz album ID |
| **[musicCDIdentifier](#slot-musiccdidentifier)** | <sub>0..\*</sub> | string | Music CD identifier to for databases like FreeDB.org. This property is intended for music that comes from a CD, so that the CD can be identified in external databases. |
| **[setSize](#slot-setsize)** | <sub>0..1</sub> | integer | The number of parts in the set. |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[MusicPiece](#musicpiece)** : musicAlbum  <sub>0..1</sub> 




### MusicPiece

Used to assign music-specific properties such a BPM to video and audio

URI: [nmm:MusicPiece](https://w3id.org/semanticdesktop/nmm#MusicPiece)

Exact mappings: [legacy_nmm:MusicPiece](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#MusicPiece)

Broad mappings: [https://w3id.org/semanticdesktop/nfo#Audio](https://w3id.org/semanticdesktop/nfo#Audio)

![class_musicpiece_erd](images/class_musicpiece_erd.svg#only-light)![class_musicpiece_erd_dark](images/class_musicpiece_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[beatsPerMinute](#slot-beatsperminute)** | <sub>0..\*</sub> | integer | beats per minute |
| **[composer](#slot-composer)** | <sub>0..\*</sub> | [Resource](#resource) | Composer |
| **[lyricist](#slot-lyricist)** | <sub>0..\*</sub> | [Resource](#resource) | Lyricist |
| **[musicAlbum](#slot-musicalbum)** | <sub>0..1</sub> | [MusicAlbum](#musicalbum) | Album the music belongs to |
| **[musicBrainzTrackID](#slot-musicbrainztrackid)** | <sub>0..1</sub> | string | MusicBrainz track ID |
| **[performer](#slot-performer)** | <sub>0..\*</sub> | [Resource](#resource) | Performer |
| **[setNumber](#slot-setnumber)** | <sub>0..1</sub> | integer | The part of a set the audio came from. |
| **[trackGain](#slot-trackgain)** | <sub>0..1</sub> | float | ReplayGain track gain |
| **[trackNumber](#slot-tracknumber)** | <sub>0..1</sub> | integer | Track number of the music in its album |
| **[trackPeakGain](#slot-trackpeakgain)** | <sub>0..1</sub> | float | ReplayGain track peak gain |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))




### TVSeason

A season of a TV Show

URI: [nmm:TVSeason](https://w3id.org/semanticdesktop/nmm#TVSeason)

Exact mappings: [legacy_nmm:TVSeason](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#TVSeason)

Broad mappings: [https://w3id.org/semanticdesktop/nie#InformationElement](https://w3id.org/semanticdesktop/nie#InformationElement)

![class_tvseason_erd](images/class_tvseason_erd.svg#only-light)![class_tvseason_erd_dark](images/class_tvseason_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[hasSeasonEpisode](#slot-hasseasonepisode)** | <sub>0..\*</sub> | [TVShow](#tvshow) | Relates a TV Show season to its episodes |
| **[seasonNumber](#slot-seasonnumber)** | <sub>1..1</sub> | integer | The number of a season |
| **[seasonOf](#slot-seasonof)** | <sub>1..1</sub> | [TVSeries](#tvseries) | Relates a TV Season to its series |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[TVSeries](#tvseries)** : hasSeason  <sub>0..\*</sub> 
 *  **[TVShow](#tvshow)** : isPartOfSeason  <sub>0..1</sub> 




### TVSeries

A TV Series has multiple seasons and episodes

URI: [nmm:TVSeries](https://w3id.org/semanticdesktop/nmm#TVSeries)

Exact mappings: [legacy_nmm:TVSeries](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#TVSeries)

Broad mappings: [https://w3id.org/semanticdesktop/nie#InformationElement](https://w3id.org/semanticdesktop/nie#InformationElement)

![class_tvseries_erd](images/class_tvseries_erd.svg#only-light)![class_tvseries_erd_dark](images/class_tvseries_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[hasEpisode](#slot-hasepisode)** | <sub>0..\*</sub> | [TVShow](#tvshow) | A TVSeries has many episodes |
| **[hasSeason](#slot-hasseason)** | <sub>0..\*</sub> | [TVSeason](#tvseason) | Relates a TV Series to its seasons |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[TVSeason](#tvseason)** : seasonOf  <sub>1..1</sub> 
 *  **[TVShow](#tvshow)** : series  <sub>0..1</sub> 




### TVShow

A TV Show

URI: [nmm:TVShow](https://w3id.org/semanticdesktop/nmm#TVShow)

Exact mappings: [legacy_nmm:TVShow](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#TVShow)

Broad mappings: [https://w3id.org/semanticdesktop/nfo#Video](https://w3id.org/semanticdesktop/nfo#Video)

![class_tvshow_erd](images/class_tvshow_erd.svg#only-light)![class_tvshow_erd_dark](images/class_tvshow_erd_dark.svg#only-dark)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[episodeNumber](#slot-episodenumber)** | <sub>0..1</sub> | integer | The source gives no description. |
| **[isPartOfSeason](#slot-ispartofseason)** | <sub>0..1</sub> | [TVSeason](#tvseason) | Relates a TV Show to its season |
| **[season](#slot-season)** | <sub>0..1</sub> | integer | The season number. This property is deprecated. Use nmm:Season and nmm:hasSeason instead. |
| **[series](#slot-series)** | <sub>0..1</sub> | [TVSeries](#tvseries) | series |
| **Inherited from:&nbsp;[Resource](#resource)** |  |  |  |
| **[id](#slot-id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module. ([rdfs:Resource](http://www.w3.org/2000/01/rdf-schema#Resource))

#### Referenced by:

 *  **[TVSeries](#tvseries)** : hasEpisode  <sub>0..\*</sub> 
 *  **[TVSeason](#tvseason)** : hasSeasonEpisode  <sub>0..\*</sub> 




## Slots


### Semantic Desktop base

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="slot-id"></a>**id**<br/>Identifier of a resource.<br/>URI: [base:id](https://w3id.org/semanticdesktop/base#id) | <sub>1..1</sub><br/>uriorcurie | [Movie](#movie), [MusicAlbum](#musicalbum), [MusicPiece](#musicpiece), [Resource](#resource), [TVSeason](#tvseason), [TVSeries](#tvseries), [TVShow](#tvshow) |

### NMM vocabulary

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="slot-actor"></a>**actor**<br/>Actor<br/>URI: [nmm:actor](https://w3id.org/semanticdesktop/nmm#actor)<br/>Exact mappings: [legacy_nmm:actor](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#actor)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nco#contributor](https://w3id.org/semanticdesktop/nco#contributor) | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="slot-albumartist"></a>**albumArtist**<br/>The artist of a music album, not to be confused with the performers of the individual music pieces.<br/>URI: [nmm:albumArtist](https://w3id.org/semanticdesktop/nmm#albumArtist)<br/>Exact mappings: [legacy_nmm:albumArtist](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#albumArtist)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nco#contributor](https://w3id.org/semanticdesktop/nco#contributor) | <sub>0..\*</sub><br/>[Resource](#resource) | [MusicAlbum](#musicalbum) |
| <a id="slot-albumconductor"></a>**albumConductor**<br/>The conductor of the orchestra of a classical music album.<br/>URI: [nmm:albumConductor](https://w3id.org/semanticdesktop/nmm#albumConductor)<br/>Exact mappings: [legacy_nmm:albumConductor](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#albumConductor)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nco#contributor](https://w3id.org/semanticdesktop/nco#contributor) | <sub>0..\*</sub><br/>[Resource](#resource) | [MusicAlbum](#musicalbum) |
| <a id="slot-albumgain"></a>**albumGain**<br/>ReplayGain album(audiophile) gain<br/>URI: [nmm:albumGain](https://w3id.org/semanticdesktop/nmm#albumGain)<br/>Exact mappings: [legacy_nmm:albumGain](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#albumGain) | <sub>0..1</sub><br/>float | [MusicAlbum](#musicalbum) |
| <a id="slot-albumpeakgain"></a>**albumPeakGain**<br/>ReplayGain album(audiophile) peak gain<br/>URI: [nmm:albumPeakGain](https://w3id.org/semanticdesktop/nmm#albumPeakGain)<br/>Exact mappings: [legacy_nmm:albumPeakGain](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#albumPeakGain) | <sub>0..1</sub><br/>float | [MusicAlbum](#musicalbum) |
| <a id="slot-albumproducer"></a>**albumProducer**<br/>The producer of a music album.<br/>URI: [nmm:albumProducer](https://w3id.org/semanticdesktop/nmm#albumProducer)<br/>Exact mappings: [legacy_nmm:albumProducer](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#albumProducer)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nco#contributor](https://w3id.org/semanticdesktop/nco#contributor) | <sub>0..\*</sub><br/>[Resource](#resource) | [MusicAlbum](#musicalbum) |
| <a id="slot-albumtrackcount"></a>**albumTrackCount**<br/>The number of tracks in a music album.<br/>URI: [nmm:albumTrackCount](https://w3id.org/semanticdesktop/nmm#albumTrackCount)<br/>Exact mappings: [legacy_nmm:albumTrackCount](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#albumTrackCount) | <sub>0..1</sub><br/>integer | [MusicAlbum](#musicalbum) |
| <a id="slot-artwork"></a>**artwork**<br/>Associated Artwork<br/>URI: [nmm:artwork](https://w3id.org/semanticdesktop/nmm#artwork)<br/>Exact mappings: [legacy_nmm:artwork](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#artwork)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nfo#depiction](https://w3id.org/semanticdesktop/nfo#depiction) | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="slot-assistantdirector"></a>**assistantDirector**<br/>The source gives no description.<br/>URI: [nmm:assistantDirector](https://w3id.org/semanticdesktop/nmm#assistantDirector)<br/>Exact mappings: [legacy_nmm:assistantDirector](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#assistantDirector)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nco#contributor](https://w3id.org/semanticdesktop/nco#contributor) | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="slot-audiencerating"></a>**audienceRating**<br/>Rating used to identify appropriate audience for video (MPAA rating, BBFC, FSK, TV content rating, etc.)<br/>URI: [nmm:audienceRating](https://w3id.org/semanticdesktop/nmm#audienceRating)<br/>Exact mappings: [legacy_nmm:audienceRating](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#audienceRating)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nao#rating](https://w3id.org/semanticdesktop/nao#rating) | <sub>0..\*</sub><br/>string |  |
| <a id="slot-beatsperminute"></a>**beatsPerMinute**<br/>beats per minute<br/>URI: [nmm:beatsPerMinute](https://w3id.org/semanticdesktop/nmm#beatsPerMinute)<br/>Exact mappings: [legacy_nmm:beatsPerMinute](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#beatsPerMinute) | <sub>0..\*</sub><br/>integer | [MusicPiece](#musicpiece) |
| <a id="slot-cinematographer"></a>**cinematographer**<br/>The source gives no description.<br/>URI: [nmm:cinematographer](https://w3id.org/semanticdesktop/nmm#cinematographer)<br/>Exact mappings: [legacy_nmm:cinematographer](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#cinematographer)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nco#contributor](https://w3id.org/semanticdesktop/nco#contributor) | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="slot-composer"></a>**composer**<br/>Composer<br/>URI: [nmm:composer](https://w3id.org/semanticdesktop/nmm#composer)<br/>Exact mappings: [legacy_nmm:composer](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#composer)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nco#contributor](https://w3id.org/semanticdesktop/nco#contributor) | <sub>0..\*</sub><br/>[Resource](#resource) | [MusicPiece](#musicpiece) |
| <a id="slot-director"></a>**director**<br/>Director<br/>URI: [nmm:director](https://w3id.org/semanticdesktop/nmm#director)<br/>Exact mappings: [legacy_nmm:director](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#director)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nco#contributor](https://w3id.org/semanticdesktop/nco#contributor) | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="slot-episodenumber"></a>**episodeNumber**<br/>The source gives no description.<br/>URI: [nmm:episodeNumber](https://w3id.org/semanticdesktop/nmm#episodeNumber)<br/>Exact mappings: [legacy_nmm:episodeNumber](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#episodeNumber) | <sub>0..1</sub><br/>integer | [TVShow](#tvshow) |
| <a id="slot-genre"></a>**genre**<br/>Genre<br/>URI: [nmm:genre](https://w3id.org/semanticdesktop/nmm#genre)<br/>Exact mappings: [legacy_nmm:genre](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#genre) | <sub>0..\*</sub><br/>string |  |
| <a id="slot-hasepisode"></a>**hasEpisode**<br/>A TVSeries has many episodes<br/>URI: [nmm:hasEpisode](https://w3id.org/semanticdesktop/nmm#hasEpisode)<br/>Exact mappings: [legacy_nmm:hasEpisode](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#hasEpisode) | <sub>0..\*</sub><br/>[TVShow](#tvshow) | [TVSeries](#tvseries) |
| <a id="slot-hasseason"></a>**hasSeason**<br/>Relates a TV Series to its seasons<br/>URI: [nmm:hasSeason](https://w3id.org/semanticdesktop/nmm#hasSeason)<br/>Exact mappings: [legacy_nmm:hasSeason](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#hasSeason)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#hasLogicalPart](https://w3id.org/semanticdesktop/nie#hasLogicalPart) | <sub>0..\*</sub><br/>[TVSeason](#tvseason) | [TVSeries](#tvseries) |
| <a id="slot-hasseasonepisode"></a>**hasSeasonEpisode**<br/>Relates a TV Show season to its episodes<br/>URI: [nmm:hasSeasonEpisode](https://w3id.org/semanticdesktop/nmm#hasSeasonEpisode)<br/>Exact mappings: [legacy_nmm:hasSeasonEpisode](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#hasSeasonEpisode)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#hasLogicalPart](https://w3id.org/semanticdesktop/nie#hasLogicalPart) | <sub>0..\*</sub><br/>[TVShow](#tvshow) | [TVSeason](#tvseason) |
| <a id="slot-internationalstandardrecordingcode"></a>**internationalStandardRecordingCode**<br/>ISRC ID. Format: 'CC-XXX-YY-NNNNN'<br/>URI: [nmm:internationalStandardRecordingCode](https://w3id.org/semanticdesktop/nmm#internationalStandardRecordingCode)<br/>Exact mappings: [legacy_nmm:internationalStandardRecordingCode](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#internationalStandardRecordingCode)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#identifier](https://w3id.org/semanticdesktop/nie#identifier) | <sub>0..1</sub><br/>string | [MusicAlbum](#musicalbum) |
| <a id="slot-ispartofseason"></a>**isPartOfSeason**<br/>Relates a TV Show to its season<br/>URI: [nmm:isPartOfSeason](https://w3id.org/semanticdesktop/nmm#isPartOfSeason)<br/>Exact mappings: [legacy_nmm:isPartOfSeason](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#isPartOfSeason)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#isLogicalPartOf](https://w3id.org/semanticdesktop/nie#isLogicalPartOf) | <sub>0..1</sub><br/>[TVSeason](#tvseason) | [TVShow](#tvshow) |
| <a id="slot-lyricist"></a>**lyricist**<br/>Lyricist<br/>URI: [nmm:lyricist](https://w3id.org/semanticdesktop/nmm#lyricist)<br/>Exact mappings: [legacy_nmm:lyricist](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#lyricist)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nco#contributor](https://w3id.org/semanticdesktop/nco#contributor) | <sub>0..\*</sub><br/>[Resource](#resource) | [MusicPiece](#musicpiece) |
| <a id="slot-musicalbum"></a>**musicAlbum**<br/>Album the music belongs to<br/>URI: [nmm:musicAlbum](https://w3id.org/semanticdesktop/nmm#musicAlbum)<br/>Exact mappings: [legacy_nmm:musicAlbum](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#musicAlbum)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#isLogicalPartOf](https://w3id.org/semanticdesktop/nie#isLogicalPartOf) | <sub>0..1</sub><br/>[MusicAlbum](#musicalbum) | [MusicPiece](#musicpiece) |
| <a id="slot-musicbrainzalbumid"></a>**musicBrainzAlbumID**<br/>MusicBrainz album ID<br/>URI: [nmm:musicBrainzAlbumID](https://w3id.org/semanticdesktop/nmm#musicBrainzAlbumID)<br/>Exact mappings: [legacy_nmm:musicBrainzAlbumID](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#musicBrainzAlbumID)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#identifier](https://w3id.org/semanticdesktop/nie#identifier) | <sub>0..1</sub><br/>string | [MusicAlbum](#musicalbum) |
| <a id="slot-musicbrainztrackid"></a>**musicBrainzTrackID**<br/>MusicBrainz track ID<br/>URI: [nmm:musicBrainzTrackID](https://w3id.org/semanticdesktop/nmm#musicBrainzTrackID)<br/>Exact mappings: [legacy_nmm:musicBrainzTrackID](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#musicBrainzTrackID)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#identifier](https://w3id.org/semanticdesktop/nie#identifier) | <sub>0..1</sub><br/>string | [MusicPiece](#musicpiece) |
| <a id="slot-musiccdidentifier"></a>**musicCDIdentifier**<br/>Music CD identifier to for databases like FreeDB.org. This property is intended for music that comes from a CD, so that the CD can be identified in external databases.<br/>URI: [nmm:musicCDIdentifier](https://w3id.org/semanticdesktop/nmm#musicCDIdentifier)<br/>Exact mappings: [legacy_nmm:musicCDIdentifier](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#musicCDIdentifier)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#identifier](https://w3id.org/semanticdesktop/nie#identifier) | <sub>0..\*</sub><br/>string | [MusicAlbum](#musicalbum) |
| <a id="slot-performer"></a>**performer**<br/>Performer<br/>URI: [nmm:performer](https://w3id.org/semanticdesktop/nmm#performer)<br/>Exact mappings: [legacy_nmm:performer](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#performer)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nco#contributor](https://w3id.org/semanticdesktop/nco#contributor) | <sub>0..\*</sub><br/>[Resource](#resource) | [MusicPiece](#musicpiece) |
| <a id="slot-producer"></a>**producer**<br/>Producer<br/>URI: [nmm:producer](https://w3id.org/semanticdesktop/nmm#producer)<br/>Exact mappings: [legacy_nmm:producer](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#producer)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nco#contributor](https://w3id.org/semanticdesktop/nco#contributor) | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="slot-releasedate"></a>**releaseDate**<br/>The date the media was released.<br/>URI: [nmm:releaseDate](https://w3id.org/semanticdesktop/nmm#releaseDate)<br/>Exact mappings: [legacy_nmm:releaseDate](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#releaseDate)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#informationElementDate](https://w3id.org/semanticdesktop/nie#informationElementDate) | <sub>0..1</sub><br/>datetime |  |
| <a id="slot-season"></a>**season**<br/>The season number. This property is deprecated. Use nmm:Season and nmm:hasSeason instead.<br/>URI: [nmm:season](https://w3id.org/semanticdesktop/nmm#season)<br/>Exact mappings: [legacy_nmm:season](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#season) | <sub>0..1</sub><br/>integer | [TVShow](#tvshow) |
| <a id="slot-seasonnumber"></a>**seasonNumber**<br/>The number of a season<br/>URI: [nmm:seasonNumber](https://w3id.org/semanticdesktop/nmm#seasonNumber)<br/>Exact mappings: [legacy_nmm:seasonNumber](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#seasonNumber) | <sub>1..1</sub><br/>integer | [TVSeason](#tvseason) |
| <a id="slot-seasonof"></a>**seasonOf**<br/>Relates a TV Season to its series<br/>URI: [nmm:seasonOf](https://w3id.org/semanticdesktop/nmm#seasonOf)<br/>Exact mappings: [legacy_nmm:seasonOf](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#seasonOf)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#isLogicalPartOf](https://w3id.org/semanticdesktop/nie#isLogicalPartOf) | <sub>1..1</sub><br/>[TVSeries](#tvseries) | [TVSeason](#tvseason) |
| <a id="slot-series"></a>**series**<br/>series<br/>URI: [nmm:series](https://w3id.org/semanticdesktop/nmm#series)<br/>Exact mappings: [legacy_nmm:series](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#series) | <sub>0..1</sub><br/>[TVSeries](#tvseries) | [TVShow](#tvshow) |
| <a id="slot-setnumber"></a>**setNumber**<br/>The part of a set the audio came from.<br/>URI: [nmm:setNumber](https://w3id.org/semanticdesktop/nmm#setNumber)<br/>Exact mappings: [legacy_nmm:setNumber](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#setNumber) | <sub>0..1</sub><br/>integer | [MusicPiece](#musicpiece) |
| <a id="slot-setsize"></a>**setSize**<br/>The number of parts in the set.<br/>URI: [nmm:setSize](https://w3id.org/semanticdesktop/nmm#setSize)<br/>Exact mappings: [legacy_nmm:setSize](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#setSize) | <sub>0..1</sub><br/>integer | [MusicAlbum](#musicalbum) |
| <a id="slot-synopsis"></a>**synopsis**<br/>Long form description of video content (plot, premise, etc.)<br/>URI: [nmm:synopsis](https://w3id.org/semanticdesktop/nmm#synopsis)<br/>Exact mappings: [legacy_nmm:synopsis](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#synopsis)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nie#description](https://w3id.org/semanticdesktop/nie#description) | <sub>0..1</sub><br/>string |  |
| <a id="slot-trackgain"></a>**trackGain**<br/>ReplayGain track gain<br/>URI: [nmm:trackGain](https://w3id.org/semanticdesktop/nmm#trackGain)<br/>Exact mappings: [legacy_nmm:trackGain](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#trackGain) | <sub>0..1</sub><br/>float | [MusicPiece](#musicpiece) |
| <a id="slot-tracknumber"></a>**trackNumber**<br/>Track number of the music in its album<br/>URI: [nmm:trackNumber](https://w3id.org/semanticdesktop/nmm#trackNumber)<br/>Exact mappings: [legacy_nmm:trackNumber](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#trackNumber) | <sub>0..1</sub><br/>integer | [MusicPiece](#musicpiece) |
| <a id="slot-trackpeakgain"></a>**trackPeakGain**<br/>ReplayGain track peak gain<br/>URI: [nmm:trackPeakGain](https://w3id.org/semanticdesktop/nmm#trackPeakGain)<br/>Exact mappings: [legacy_nmm:trackPeakGain](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#trackPeakGain) | <sub>0..1</sub><br/>float | [MusicPiece](#musicpiece) |
| <a id="slot-writer"></a>**writer**<br/>Writer<br/>URI: [nmm:writer](https://w3id.org/semanticdesktop/nmm#writer)<br/>Exact mappings: [legacy_nmm:writer](http://www.semanticdesktop.org/ontologies/2009/02/19/nmm#writer)<br/>Broad mappings: [https://w3id.org/semanticdesktop/nco#contributor](https://w3id.org/semanticdesktop/nco#contributor) | <sub>0..\*</sub><br/>[Resource](#resource) |  |

