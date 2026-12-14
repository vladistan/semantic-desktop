
# NMM


**metamodel version:** 1.12.0

**version:** 0.1.0


The NMM vocabulary, adapted from its upstream source.


## Class Diagram

![class_diagram](images/class_diagram.svg)

## ERD Diagram

![erd_diagram](images/erd_diagram.svg)

## Classes


### Movie

A Movie


#### Local class diagram

![class_movie_local](images/class_movie_local.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.




### MusicAlbum

The music album as provided by the publisher. Not to be confused with media lists or collections.

![class_musicalbum_erd](images/class_musicalbum_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[albumArtist](#albumartist)** | <sub>0..\*</sub> | [Resource](#resource) | The artist of a music album, not to be confused with the performers of the individual music pieces. |
| **[albumConductor](#albumconductor)** | <sub>0..\*</sub> | [Resource](#resource) | The conductor of the orchestra of a classical music album. |
| **[albumGain](#albumgain)** | <sub>0..1</sub> | float | ReplayGain album(audiophile) gain |
| **[albumPeakGain](#albumpeakgain)** | <sub>0..1</sub> | float | ReplayGain album(audiophile) peak gain |
| **[albumProducer](#albumproducer)** | <sub>0..\*</sub> | [Resource](#resource) | The producer of a music album. |
| **[albumTrackCount](#albumtrackcount)** | <sub>0..1</sub> | integer | The number of tracks in a music album. |
| **[internationalStandardRecordingCode](#internationalstandardrecordingcode)** | <sub>0..1</sub> | string | ISRC ID. Format: 'CC-XXX-YY-NNNNN' |
| **[musicBrainzAlbumID](#musicbrainzalbumid)** | <sub>0..1</sub> | string | MusicBrainz album ID |
| **[musicCDIdentifier](#musiccdidentifier)** | <sub>0..\*</sub> | string | Music CD identifier to for databases like FreeDB.org. This property is intended for music that comes from a CD, so that the CD can be identified in external databases. |
| **[setSize](#setsize)** | <sub>0..1</sub> | integer | The number of parts in the set. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[MusicPiece](#musicpiece)** : musicAlbum  <sub>0..1</sub> 




### MusicPiece

Used to assign music-specific properties such a BPM to video and audio

![class_musicpiece_erd](images/class_musicpiece_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[beatsPerMinute](#beatsperminute)** | <sub>0..\*</sub> | integer | beats per minute |
| **[composer](#composer)** | <sub>0..\*</sub> | [Resource](#resource) | Composer |
| **[lyricist](#lyricist)** | <sub>0..\*</sub> | [Resource](#resource) | Lyricist |
| **[musicAlbum](#musicalbum)** | <sub>0..1</sub> | [MusicAlbum](#musicalbum) | Album the music belongs to |
| **[musicBrainzTrackID](#musicbrainztrackid)** | <sub>0..1</sub> | string | MusicBrainz track ID |
| **[performer](#performer)** | <sub>0..\*</sub> | [Resource](#resource) | Performer |
| **[setNumber](#setnumber)** | <sub>0..1</sub> | integer | The part of a set the audio came from. |
| **[trackGain](#trackgain)** | <sub>0..1</sub> | float | ReplayGain track gain |
| **[trackNumber](#tracknumber)** | <sub>0..1</sub> | integer | Track number of the music in its album |
| **[trackPeakGain](#trackpeakgain)** | <sub>0..1</sub> | float | ReplayGain track peak gain |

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




### TVSeason

A season of a TV Show

![class_tvseason_erd](images/class_tvseason_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[hasSeasonEpisode](#hasseasonepisode)** | <sub>0..\*</sub> | [TVShow](#tvshow) | Relates a TV Show season to its episodes |
| **[seasonNumber](#seasonnumber)** | <sub>1..1</sub> | integer | The number of a season |
| **[seasonOf](#seasonof)** | <sub>1..1</sub> | [TVSeries](#tvseries) | Relates a TV Season to its series |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[TVSeries](#tvseries)** : hasSeason  <sub>0..\*</sub> 
 *  **[TVShow](#tvshow)** : isPartOfSeason  <sub>0..1</sub> 




### TVSeries

A TV Series has multiple seasons and episodes

![class_tvseries_erd](images/class_tvseries_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[hasEpisode](#hasepisode)** | <sub>0..\*</sub> | [TVShow](#tvshow) | A TVSeries has many episodes |
| **[hasSeason](#hasseason)** | <sub>0..\*</sub> | [TVSeason](#tvseason) | Relates a TV Series to its seasons |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[TVSeason](#tvseason)** : seasonOf  <sub>1..1</sub> 
 *  **[TVShow](#tvshow)** : series  <sub>0..1</sub> 




### TVShow

A TV Show

![class_tvshow_erd](images/class_tvshow_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[episodeNumber](#episodenumber)** | <sub>0..1</sub> | integer | The source gives no description. |
| **[isPartOfSeason](#ispartofseason)** | <sub>0..1</sub> | [TVSeason](#tvseason) | Relates a TV Show to its season |
| **[season](#season)** | <sub>0..1</sub> | integer | The season number. This property is deprecated. Use nmm:Season and nmm:hasSeason instead. |
| **[series](#series)** | <sub>0..1</sub> | [TVSeries](#tvseries) | series |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[TVSeries](#tvseries)** : hasEpisode  <sub>0..\*</sub> 
 *  **[TVSeason](#tvseason)** : hasSeasonEpisode  <sub>0..\*</sub> 




## Slots

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="id"></a>**id**<br/>Identifier of a resource. | <sub>1..1</sub><br/>uriorcurie | [Movie](#movie), [MusicAlbum](#musicalbum), [MusicPiece](#musicpiece), [Resource](#resource), [TVSeason](#tvseason), [TVSeries](#tvseries), [TVShow](#tvshow) |
| <a id="actor"></a>**actor**<br/>Actor | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="albumartist"></a>**albumArtist**<br/>The artist of a music album, not to be confused with the performers of the individual music pieces. | <sub>0..\*</sub><br/>[Resource](#resource) | [MusicAlbum](#musicalbum) |
| <a id="albumconductor"></a>**albumConductor**<br/>The conductor of the orchestra of a classical music album. | <sub>0..\*</sub><br/>[Resource](#resource) | [MusicAlbum](#musicalbum) |
| <a id="albumgain"></a>**albumGain**<br/>ReplayGain album(audiophile) gain | <sub>0..1</sub><br/>float | [MusicAlbum](#musicalbum) |
| <a id="albumpeakgain"></a>**albumPeakGain**<br/>ReplayGain album(audiophile) peak gain | <sub>0..1</sub><br/>float | [MusicAlbum](#musicalbum) |
| <a id="albumproducer"></a>**albumProducer**<br/>The producer of a music album. | <sub>0..\*</sub><br/>[Resource](#resource) | [MusicAlbum](#musicalbum) |
| <a id="albumtrackcount"></a>**albumTrackCount**<br/>The number of tracks in a music album. | <sub>0..1</sub><br/>integer | [MusicAlbum](#musicalbum) |
| <a id="artwork"></a>**artwork**<br/>Associated Artwork | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="assistantdirector"></a>**assistantDirector**<br/>The source gives no description. | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="audiencerating"></a>**audienceRating**<br/>Rating used to identify appropriate audience for video (MPAA rating, BBFC, FSK, TV content rating, etc.) | <sub>0..\*</sub><br/>string |  |
| <a id="beatsperminute"></a>**beatsPerMinute**<br/>beats per minute | <sub>0..\*</sub><br/>integer | [MusicPiece](#musicpiece) |
| <a id="cinematographer"></a>**cinematographer**<br/>The source gives no description. | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="composer"></a>**composer**<br/>Composer | <sub>0..\*</sub><br/>[Resource](#resource) | [MusicPiece](#musicpiece) |
| <a id="director"></a>**director**<br/>Director | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="episodenumber"></a>**episodeNumber**<br/>The source gives no description. | <sub>0..1</sub><br/>integer | [TVShow](#tvshow) |
| <a id="genre"></a>**genre**<br/>Genre | <sub>0..\*</sub><br/>string |  |
| <a id="hasepisode"></a>**hasEpisode**<br/>A TVSeries has many episodes | <sub>0..\*</sub><br/>[TVShow](#tvshow) | [TVSeries](#tvseries) |
| <a id="hasseason"></a>**hasSeason**<br/>Relates a TV Series to its seasons | <sub>0..\*</sub><br/>[TVSeason](#tvseason) | [TVSeries](#tvseries) |
| <a id="hasseasonepisode"></a>**hasSeasonEpisode**<br/>Relates a TV Show season to its episodes | <sub>0..\*</sub><br/>[TVShow](#tvshow) | [TVSeason](#tvseason) |
| <a id="internationalstandardrecordingcode"></a>**internationalStandardRecordingCode**<br/>ISRC ID. Format: 'CC-XXX-YY-NNNNN' | <sub>0..1</sub><br/>string | [MusicAlbum](#musicalbum) |
| <a id="ispartofseason"></a>**isPartOfSeason**<br/>Relates a TV Show to its season | <sub>0..1</sub><br/>[TVSeason](#tvseason) | [TVShow](#tvshow) |
| <a id="lyricist"></a>**lyricist**<br/>Lyricist | <sub>0..\*</sub><br/>[Resource](#resource) | [MusicPiece](#musicpiece) |
| <a id="musicalbum"></a>**musicAlbum**<br/>Album the music belongs to | <sub>0..1</sub><br/>[MusicAlbum](#musicalbum) | [MusicPiece](#musicpiece) |
| <a id="musicbrainzalbumid"></a>**musicBrainzAlbumID**<br/>MusicBrainz album ID | <sub>0..1</sub><br/>string | [MusicAlbum](#musicalbum) |
| <a id="musicbrainztrackid"></a>**musicBrainzTrackID**<br/>MusicBrainz track ID | <sub>0..1</sub><br/>string | [MusicPiece](#musicpiece) |
| <a id="musiccdidentifier"></a>**musicCDIdentifier**<br/>Music CD identifier to for databases like FreeDB.org. This property is intended for music that comes from a CD, so that the CD can be identified in external databases. | <sub>0..\*</sub><br/>string | [MusicAlbum](#musicalbum) |
| <a id="performer"></a>**performer**<br/>Performer | <sub>0..\*</sub><br/>[Resource](#resource) | [MusicPiece](#musicpiece) |
| <a id="producer"></a>**producer**<br/>Producer | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="releasedate"></a>**releaseDate**<br/>The date the media was released. | <sub>0..1</sub><br/>datetime |  |
| <a id="season"></a>**season**<br/>The season number. This property is deprecated. Use nmm:Season and nmm:hasSeason instead. | <sub>0..1</sub><br/>integer | [TVShow](#tvshow) |
| <a id="seasonnumber"></a>**seasonNumber**<br/>The number of a season | <sub>1..1</sub><br/>integer | [TVSeason](#tvseason) |
| <a id="seasonof"></a>**seasonOf**<br/>Relates a TV Season to its series | <sub>1..1</sub><br/>[TVSeries](#tvseries) | [TVSeason](#tvseason) |
| <a id="series"></a>**series**<br/>series | <sub>0..1</sub><br/>[TVSeries](#tvseries) | [TVShow](#tvshow) |
| <a id="setnumber"></a>**setNumber**<br/>The part of a set the audio came from. | <sub>0..1</sub><br/>integer | [MusicPiece](#musicpiece) |
| <a id="setsize"></a>**setSize**<br/>The number of parts in the set. | <sub>0..1</sub><br/>integer | [MusicAlbum](#musicalbum) |
| <a id="synopsis"></a>**synopsis**<br/>Long form description of video content (plot, premise, etc.) | <sub>0..1</sub><br/>string |  |
| <a id="trackgain"></a>**trackGain**<br/>ReplayGain track gain | <sub>0..1</sub><br/>float | [MusicPiece](#musicpiece) |
| <a id="tracknumber"></a>**trackNumber**<br/>Track number of the music in its album | <sub>0..1</sub><br/>integer | [MusicPiece](#musicpiece) |
| <a id="trackpeakgain"></a>**trackPeakGain**<br/>ReplayGain track peak gain | <sub>0..1</sub><br/>float | [MusicPiece](#musicpiece) |
| <a id="writer"></a>**writer**<br/>Writer | <sub>0..\*</sub><br/>[Resource](#resource) |  |

