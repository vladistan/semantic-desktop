
# NEXIF


**metamodel version:** 1.12.0

**version:** 0.1.0


The NEXIF vocabulary, adapted from its upstream source.


## Class Diagram

![class_diagram](images/class_diagram.svg)

## ERD Diagram

![erd_diagram](images/erd_diagram.svg)

## Classes


### Photo

A photo, an image captured using a camera, an EXIF Image File Directory. Implementation notes: use nie:copyright to store copyright notices.

![class_photo_erd](images/class_photo_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |
| **[apertureValue](#aperturevalue)** | <sub>0..\*</sub> | float | tagNumber: 37378 The lens aperture. The unit is the APEX value. |
| **[artist](#artist)** | <sub>0..\*</sub> | [Resource](#resource) | tagNumber: 315 Person who created the image |
| **[bitsPerSample](#bitspersample)** | <sub>0..\*</sub> | string | tagNumber: 258 The number of bits per image component. In this standard each component of the image is 8 bits, so the value for this tag is 8. See also SamplesPerPixel. In JPEG compressed data a JPEG marker is used instead of this tag. |
| **[brightnessValue](#brightnessvalue)** | <sub>0..\*</sub> | float | tagNumber: 37379 The value of brightness. The unit is the APEX value. Ordinarily it is given in the range of -99.99 to 99.99. Note that if the numerator of the recorded value is FFFFFFFF.H, Unknown shall be indicated. |
| **[cfaPattern](#cfapattern)** | <sub>0..\*</sub> | string | tagNumber: 41730 The color filter array (CFA) geometric pattern of the image sensor when a one-chip color area sensor is used. It does not apply to all sensing methods. |
| **[colorSpace](#colorspace)** | <sub>0..\*</sub> | string | tagNumber: 40961 The color space information tag (ColorSpace) is always recorded as the color space specifier. Normally sRGB (=1) is used to define the color space based on the PC monitor conditions and environment. |
| **[componentsConfiguration](#componentsconfiguration)** | <sub>0..\*</sub> | string | Information specific to compressed data. The channels of each component are arranged in order from the 1st component to the 4th. For uncompressed data the data arrangement is given in the PhotometricInterpretation tag. However, since PhotometricInterpretation can only express the order of Y,Cb and Cr, this tag is provided for cases when compressed data uses components other than Y, Cb, and Cr and to enable support of other sequences. tagNumber: 37121 |
| **[compressedBitsPerPixel](#compressedbitsperpixel)** | <sub>0..\*</sub> | string | tagNumber: 37122 Information specific to compressed data. The compression mode used for a compressed image is indicated in unit bits per pixel. |
| **[compression](#compression)** | <sub>0..\*</sub> | string | The compression scheme used for the image data. When a primary image is JPEG compressed, this designation is not necessary and is omitted. When thumbnails use JPEG compression, this tag value is set to 6. tagNumber: 259 |
| **[contrast](#contrast)** | <sub>0..\*</sub> | string | tagNumber: 41992 The direction of contrast processing applied by the camera when the image was shot. |
| **[copyright](#copyright)** | <sub>0..\*</sub> | string | tagNumber: 33432 Copyright information. In this standard the tag is used to indicate both the photographer and editor copyrights. It is the copyright notice of the person or organization claiming rights to the image. Deprecated in favor of the more generic nie:copyright. |
| **[customRendered](#customrendered)** | <sub>0..\*</sub> | string | The use of special processing on image data, such as rendering geared to output. When special processing is performed, the reader is expected to disable or minimize any further processing. tagNumber: 41985 |
| **[datatype](#datatype)** | <sub>0..\*</sub> | string | The Exif field data type, such as ascii, byte, short etc. |
| **[date](#date)** | <sub>0..\*</sub> | datetime | a date information. Usually saved as YYYY:MM:DD (HH:MM:SS) format in Exif data, but represented here as W3C-DTF format |
| **[dateAndOrTime](#dateandortime)** | <sub>0..\*</sub> | string | An attribute relating to Date and/or Time |
| **[dateTime](#datetime)** | <sub>0..\*</sub> | datetime | The date and time of image creation. In this standard it is the date and time the file was changed. tagNumber: 306 |
| **[dateTimeDigitized](#datetimedigitized)** | <sub>0..\*</sub> | datetime | The date and time when the image was stored as digital data. If, for example, an image was captured by DSC and at the same time the file was recorded, then the DateTimeOriginal and DateTimeDigitized will have the same contents. tagNumber: 36868 |
| **[dateTimeOriginal](#datetimeoriginal)** | <sub>0..\*</sub> | datetime | tagNumber: 36867 The date and time when the original image data was generated. For a DSC the date and time the picture was taken are recorded. |
| **[deviceSettingDescription](#devicesettingdescription)** | <sub>0..\*</sub> | string | tagNumber: 41995 Information on the picture-taking conditions of a particular camera model. The tag is used only to indicate the picture-taking conditions in the reader. |
| **[digitalZoomRatio](#digitalzoomratio)** | <sub>0..\*</sub> | float | tagNumber: 41988 The digital zoom ratio when the image was shot. If the numerator of the recorded value is 0, this indicates that digital zoom was not used. |
| **[exifAttribute](#exifattribute)** | <sub>0..\*</sub> | string | A property that connects an IFD (or other resource) to one of its entries (Exif attribute). Super property which integrates all Exif tags. Domain definition dropped so that this vocabulary can be used to describe not only Exif IFD, but also general image. |
| **[exifIFDPointer](#exififdpointer)** | <sub>0..\*</sub> | [Photo](#photo) | tagNumber: 34665 A pointer to the Exif IFD, which is a set of tags for recording Exif-specific attribute information. |
| **[exifVersion](#exifversion)** | <sub>0..\*</sub> | string | tagNumber: 36864 Exif Version |
| **[exifdata](#exifdata)** | <sub>0..\*</sub> | string | An Exif IFD data entry |
| **[exposureBiasValue](#exposurebiasvalue)** | <sub>0..\*</sub> | float | tagNumber: 37380 The exposure bias. The unit is the APEX value. Ordinarily it is given in the range of -99.99 to 99.99. |
| **[exposureIndex](#exposureindex)** | <sub>0..\*</sub> | float | The exposure index selected on the camera or input device at the time the image is captured. tagNumber: 41493 |
| **[exposureMode](#exposuremode)** | <sub>0..\*</sub> | string | tagNumber: 41986 the exposure mode set when the image was shot. In auto-bracketing mode, the camera shoots a series of frames of the same scene at different exposure settings. |
| **[exposureProgram](#exposureprogram)** | <sub>0..\*</sub> | string | tagNumber: 34850 The class of the program used by the camera to set exposure when the picture is taken. |
| **[exposureTime](#exposuretime)** | <sub>0..\*</sub> | float | tagNumber: 33434 Exposure time, given in seconds (sec). |
| **[fNumber](#fnumber)** | <sub>0..\*</sub> | float | tagNumber: 33437 F number |
| **[fileSource](#filesource)** | <sub>0..\*</sub> | string | The image source. If a DSC recorded the image, this tag value of this tag always be set to 3, indicating that the image was recorded on a DSC. tagNumber: 41728 |
| **[flash](#flash)** | <sub>0..\*</sub> | string | tagNumber: 37385 The status of flash when the image was shot. |
| **[flashEnergy](#flashenergy)** | <sub>0..\*</sub> | float | tagNumber: 41483 The strobe energy at the time the image is captured, as measured in Beam Candle Power Seconds (BCPS). |
| **[flashpixVersion](#flashpixversion)** | <sub>0..\*</sub> | string | tagNumber: 40960 The Flashpix format version supported by a FPXR file. If the FPXR function supports Flashpix format Ver. 1.0, this is indicated similarly to ExifVersion by recording "0100" as 4-byte ASCII. |
| **[focalLength](#focallength)** | <sub>0..\*</sub> | float | The actual focal length of the lens, in mm. Conversion is not made to the focal length of a 35 mm film camera. tagNumber: 37386 |
| **[focalLengthIn35mmFilm](#focallengthin35mmfilm)** | <sub>0..\*</sub> | integer | The equivalent focal length assuming a 35mm film camera, in mm. A value of 0 means the focal length is unknown. Note that this tag differs from the FocalLength tag. tagNumber: 41989 |
| **[focalPlaneResolutionUnit](#focalplaneresolutionunit)** | <sub>0..\*</sub> | string | The unit for measuring FocalPlaneXResolution and FocalPlaneYResolution. This value is the same as the ResolutionUnit. tagNumber: 41488 |
| **[focalPlaneXResolution](#focalplanexresolution)** | <sub>0..\*</sub> | float | The number of pixels in the image width (X) direction per FocalPlaneResolutionUnit on the camera focal plane. tagNumber: 41486 |
| **[focalPlaneYResolution](#focalplaneyresolution)** | <sub>0..\*</sub> | float | tagNumber: 41487 The number of pixels in the image height (Y) direction per FocalPlaneResolutionUnit on the camera focal plane. |
| **[gainControl](#gaincontrol)** | <sub>0..\*</sub> | string | tagNumber: 41991 The degree of overall image gain adjustment. |
| **[geo](#geo)** | <sub>0..\*</sub> | [Resource](#resource) | Geometric data such as latitude, longitude and altitude. Usually saved as rational number. |
| **[gps](#gps)** | <sub>0..\*</sub> | [Resource](#resource) | The location where the picture has been made. This property aggregates values of two properties from the original EXIF specification: gpsLatitute (tag number 2) and gpsLongitude (tag number 4), and gpsAltitude (tag number 6). |
| **[gpsAltitudeRef](#gpsaltituderef)** | <sub>0..\*</sub> | string | Indicates the altitude used as the reference altitude. If the reference is sea level and the altitude is above sea level, 0 is given. If the altitude is below sea level, a value of 1 is given and the altitude is indicated as an absolute value in the GPSAltitude tag. The reference unit is meters. tagNumber: 5 |
| **[gpsAreaInformation](#gpsareainformation)** | <sub>0..\*</sub> | string | A character string recording the name of the GPS area. The first byte indicates the character code used, and this is followed by the name of the GPS area. tagNumber: 28 |
| **[gpsDOP](#gpsdop)** | <sub>0..\*</sub> | string | The GPS DOP (data degree of precision). An HDOP value is written during two-dimensional measurement, and PDOP during three-dimensional measurement. tagNumber: 11 |
| **[gpsDateStamp](#gpsdatestamp)** | <sub>0..\*</sub> | datetime | tagNumber: 29 date and time information relative to UTC (Coordinated Universal Time). The record format is "YYYY:MM:DD" while converted to W3C-DTF to use in RDF |
| **[gpsDestBearing](#gpsdestbearing)** | <sub>0..\*</sub> | string | The bearing to the destination point. The range of values is from 0.00 to 359.99. tagNumber: 24 |
| **[gpsDestBearingRef](#gpsdestbearingref)** | <sub>0..\*</sub> | string | Indicates the reference used for giving the bearing to the destination point. 'T' denotes true direction and 'M' is magnetic direction. tagNumber: 23 |
| **[gpsDestDistance](#gpsdestdistance)** | <sub>0..\*</sub> | string | The distance to the destination point. tagNumber: 26 |
| **[gpsDestDistanceRef](#gpsdestdistanceref)** | <sub>0..\*</sub> | string | Indicates the unit used to express the distance to the destination point. 'K', 'M' and 'N' represent kilometers, miles and knots. tagNumber: 25 |
| **[gpsDestLatitudeRef](#gpsdestlatituderef)** | <sub>0..\*</sub> | string | tagNumber: 19 Reference for latitude of destination |
| **[gpsDestLongitudeRef](#gpsdestlongituderef)** | <sub>0..\*</sub> | string | Reference for longitude of destination tagNumber: 21 |
| **[gpsDifferential](#gpsdifferential)** | <sub>0..\*</sub> | string | tagNumber: 30 Indicates whether differential correction is applied to the GPS receiver. |
| **[gpsImgDirection](#gpsimgdirection)** | <sub>0..\*</sub> | string | tagNumber: 17 The direction of the image when it was captured. The range of values is from 0.00 to 359.99. |
| **[gpsImgDirectionRef](#gpsimgdirectionref)** | <sub>0..\*</sub> | string | tagNumber: 16 The reference for giving the direction of the image when it is captured. 'T' denotes true direction and 'M' is magnetic direction. |
| **[gpsInfo](#gpsinfo)** | <sub>0..\*</sub> | string | An attribute relating to GPS information |
| **[gpsInfoIFDPointer](#gpsinfoifdpointer)** | <sub>0..\*</sub> | [Photo](#photo) | A pointer to the GPS IFD, which is a set of tags for recording GPS information. tagNumber: 34853 |
| **[gpsLatitudeRef](#gpslatituderef)** | <sub>0..\*</sub> | string | tagNumber: 1 Indicates whether the latitude is north or south latitude. The ASCII value 'N' indicates north latitude, and 'S' is south latitude. |
| **[gpsLongitudeRef](#gpslongituderef)** | <sub>0..\*</sub> | string | tagNumber: 3 Indicates whether the longitude is east or west longitude. ASCII 'E' indicates east longitude, and 'W' is west longitude. |
| **[gpsMapDatum](#gpsmapdatum)** | <sub>0..\*</sub> | string | The geodetic survey data used by the GPS receiver. If the survey data is restricted to Japan, the value of this tag is 'TOKYO' or 'WGS-84'. If a GPS Info tag is recorded, it is strongly recommended that this tag be recorded. tagNumber: 18 |
| **[gpsMeasureMode](#gpsmeasuremode)** | <sub>0..\*</sub> | string | The GPS measurement mode. '2' means two-dimensional measurement and '3' means three-dimensional measurement is in progress. tagNumber: 10 |
| **[gpsProcessingMethod](#gpsprocessingmethod)** | <sub>0..\*</sub> | string | tagNumber: 27 A character string recording the name of the method used for location finding. The first byte indicates the character code used, and this is followed by the name of the method. |
| **[gpsSatellites](#gpssatellites)** | <sub>0..\*</sub> | string | tagNumber: 8 The GPS satellites used for measurements. This tag can be used to describe the number of satellites, their ID number, angle of elevation, azimuth, SNR and other information in ASCII notation. The format is not specified. If the GPS receiver is incapable of taking measurements, value of the tag shall be set to NULL. |
| **[gpsSpeed](#gpsspeed)** | <sub>0..\*</sub> | string | The speed of GPS receiver movement. tagNumber: 13 |
| **[gpsSpeedRef](#gpsspeedref)** | <sub>0..\*</sub> | string | tagNumber: 12 The unit used to express the GPS receiver speed of movement. 'K' 'M' and 'N' represents kilometers per hour, miles per hour, and knots. |
| **[gpsStatus](#gpsstatus)** | <sub>0..\*</sub> | string | tagNumber: 9 The status of the GPS receiver when the image is recorded. 'A' means measurement is in progress, and 'V' means the measurement is Interoperability. |
| **[gpsTimeStamp](#gpstimestamp)** | <sub>0..\*</sub> | string | tagNumber: 7 The time as UTC (Coordinated Universal Time). TimeStamp is expressed as three RATIONAL values giving the hour, minute, and second. |
| **[gpsTrack](#gpstrack)** | <sub>0..\*</sub> | string | The direction of GPS receiver movement. The range of values is from 0.00 to 359.99. tagNumber: 15 |
| **[gpsTrackRef](#gpstrackref)** | <sub>0..\*</sub> | string | tagNumber: 14 The reference for giving the direction of GPS receiver movement. 'T' denotes true direction and 'M' is magnetic direction. |
| **[gpsVersionID](#gpsversionid)** | <sub>0..\*</sub> | string | The version of GPSInfoIFD. The version is given as 2.2.0.0. This tag is mandatory when GPSInfo tag is present. tagNumber: 0 |
| **[height](#height)** | <sub>0..\*</sub> | integer | Height of an object |
| **[ifdPointer](#ifdpointer)** | <sub>0..\*</sub> | [Photo](#photo) | A tag that refers a child IFD |
| **[imageConfig](#imageconfig)** | <sub>0..\*</sub> | string | An attribute relating to Image Configuration |
| **[imageDataCharacter](#imagedatacharacter)** | <sub>0..\*</sub> | string | An attribute relating to image data characteristics |
| **[imageDataStruct](#imagedatastruct)** | <sub>0..\*</sub> | string | An attribute relating to image data structure |
| **[imageDescription](#imagedescription)** | <sub>0..\*</sub> | string | tagNumber: 270 A character string giving the title of the image. It may be a comment such as "1988 company picnic" or the like. Two-byte character codes cannot be used. When a 2-byte code is necessary, the Exif Private tag UserComment is to be used. |
| **[imageLength](#imagelength)** | <sub>0..\*</sub> | integer | tagNumber: 257 Image height. The number of rows of image data. In JPEG compressed data a JPEG marker is used. |
| **[imageUniqueID](#imageuniqueid)** | <sub>0..\*</sub> | string | An identifier assigned uniquely to each image. It is recorded as an ASCII string equivalent to hexadecimal notation and 128-bit fixed length. tagNumber: 42016 |
| **[imageWidth](#imagewidth)** | <sub>0..\*</sub> | integer | tagNumber: 256 Image width. The number of columns of image data, equal to the number of pixels per row. In JPEG compressed data a JPEG marker is used instead of this tag. |
| **[interopInfo](#interopinfo)** | <sub>0..\*</sub> | string | An attribute relating to Interoperability. Tags stored in Interoperability IFD may be defined dependently to each Interoperability rule. |
| **[interoperabilityIFDPointer](#interoperabilityifdpointer)** | <sub>0..\*</sub> | [Photo](#photo) | A pointer to the Interoperability IFD, which is composed of tags storing the information to ensure the Interoperability tagNumber: 40965 |
| **[interoperabilityIndex](#interoperabilityindex)** | <sub>0..\*</sub> | string | Indicates the identification of the Interoperability rule. 'R98' = conforming to R98 file specification of Recommended Exif Interoperability Rules (ExifR98) or to DCF basic file stipulated by Design Rule for Camera File System. 'THM' = conforming to DCF thumbnail file stipulated by Design rule for Camera File System. tagNumber: 1 |
| **[interoperabilityVersion](#interoperabilityversion)** | <sub>0..\*</sub> | string | tagNumber: 2 Interoperability Version |
| **[isoSpeedRatings](#isospeedratings)** | <sub>0..\*</sub> | integer | Indicates the ISO Speed and ISO Latitude of the camera or input device as specified in ISO 12232. tagNumber: 34855 |
| **[jpegInterchangeFormat](#jpeginterchangeformat)** | <sub>0..\*</sub> | integer | tagNumber: 513 The offset to the start byte (SOI) of JPEG compressed thumbnail data. This is not used for primary image JPEG data. |
| **[jpegInterchangeFormatLength](#jpeginterchangeformatlength)** | <sub>0..\*</sub> | integer | The number of bytes of JPEG compressed thumbnail data. This is not used for primary image JPEG data. tagNumber: 514 |
| **[length](#length)** | <sub>0..\*</sub> | string | Length of an object. Could be a subProperty of other general schema. |
| **[lightSource](#lightsource)** | <sub>0..\*</sub> | string | tagNumber: 37384 Light source such as Daylight, Tungsten, Flash etc. |
| **[make](#make)** | <sub>0..\*</sub> | string | Manufacturer of image input equipment tagNumber: 271 |
| **[makerNote](#makernote)** | <sub>0..\*</sub> | string | Manufacturer notes tagNumber: 37500 |
| **[maxApertureValue](#maxaperturevalue)** | <sub>0..\*</sub> | float | tagNumber: 37381 The smallest F number of the lens. The unit is the APEX value. Ordinarily it is given in the range of 00.00 to 99.99, but it is not limited to this range. |
| **[meter](#meter)** | <sub>0..\*</sub> | string | A length with unit of meter |
| **[meteringMode](#meteringmode)** | <sub>0..\*</sub> | string | Metering mode, such as CenterWeightedAverage, Spot, MultiSpot,Pattern, Partial etc. tagNumber: 37383 |
| **[mm](#mm)** | <sub>0..\*</sub> | string | A length with unit of mm |
| **[model](#model)** | <sub>0..\*</sub> | string | tagNumber: 272 Model of image input equipment |
| **[oecf](#oecf)** | <sub>0..\*</sub> | string | tagNumber: 34856 Indicates the Opto-Electric Conversion Function (OECF) specified in ISO 14524. OECF is the relationship between the camera optical input and the image values. |
| **[orientation](#orientation)** | <sub>0..\*</sub> | integer | The image orientation viewed in terms of rows and columns. As defined in the EXIF specification this is a number between 1 and 8. |
| **[photometricInterpretation](#photometricinterpretation)** | <sub>0..\*</sub> | string | Pixel composition. In JPEG compressed data a JPEG marker is used instead of this tag. tagNumber: 262 |
| **[pictTaking](#picttaking)** | <sub>0..\*</sub> | string | An attribute relating to Picture-Taking Conditions |
| **[pimBrightness](#pimbrightness)** | <sub>0..\*</sub> | string | Brightness info for print image matching tagNumber: 10 |
| **[pimColorBalance](#pimcolorbalance)** | <sub>0..\*</sub> | string | tagNumber: 11 ColorBalance info for print image matching |
| **[pimContrast](#pimcontrast)** | <sub>0..\*</sub> | string | tagNumber: 9 Contrast info for print image matching |
| **[pimInfo](#piminfo)** | <sub>0..\*</sub> | string | An attribute relating to print image matching |
| **[pimSaturation](#pimsaturation)** | <sub>0..\*</sub> | string | tagNumber: 12 Saturation info for print image matching |
| **[pimSharpness](#pimsharpness)** | <sub>0..\*</sub> | string | Sharpness info for print image matching tagNumber: 13 |
| **[pixelXDimension](#pixelxdimension)** | <sub>0..\*</sub> | string | Information specific to compressed data. When a compressed file is recorded, the valid width of the meaningful image shall be recorded in this tag, whether or not there is padding data or a restart marker. This tag should not exist in an uncompressed file. tagNumber: 40962 |
| **[pixelYDimension](#pixelydimension)** | <sub>0..\*</sub> | integer | Information specific to compressed data. When a compressed file is recorded, the valid height of the meaningful image shall be recorded in this tag, whether or not there is padding data or a restart marker. This tag should not exist in an uncompressed file. Since data padding is unnecessary in the vertical direction, the number of lines recorded in this valid image height tag will in fact be the same as that recorded in the SOF. tagNumber: 40963 |
| **[planarConfiguration](#planarconfiguration)** | <sub>0..\*</sub> | string | Indicates whether pixel components are recorded in chunky or planar format. In JPEG compressed files a JPEG marker is used instead of this tag. If this field does not exist, the TIFF default of 1 (chunky) is assumed. tagNumber: 284 |
| **[primaryChromaticities](#primarychromaticities)** | <sub>0..\*</sub> | string | The chromaticity of the three primary colors of the image. Normally this tag is not necessary, since color space is specified in the color space information tag (ColorSpace). tagNumber: 319 |
| **[printImageMatchingIFDPointer](#printimagematchingifdpointer)** | <sub>0..\*</sub> | [Photo](#photo) | tagNumber: 50341 A pointer to the print image matching IFD |
| **[recOffset](#recoffset)** | <sub>0..\*</sub> | integer | An attribute relating to recording offset |
| **[referenceBlackWhite](#referenceblackwhite)** | <sub>0..\*</sub> | string | tagNumber: 532 The reference black point value and reference white point value. The color space is declared in a color space information tag, with the default being the value that gives the optimal image characteristics Interoperability these conditions. |
| **[relatedFile](#relatedfile)** | <sub>0..\*</sub> | string | Tag Relating to Related File Information |
| **[relatedImageFileFormat](#relatedimagefileformat)** | <sub>0..\*</sub> | string | Related image file format tagNumber: 4096 |
| **[relatedImageLength](#relatedimagelength)** | <sub>0..\*</sub> | integer | Related image length tagNumber: 4098 |
| **[relatedImageWidth](#relatedimagewidth)** | <sub>0..\*</sub> | string | tagNumber: 4097 Related image width |
| **[relatedSoundFile](#relatedsoundfile)** | <sub>0..\*</sub> | string | Related audio file tagNumber: 40964 |
| **[resolution](#resolution)** | <sub>0..\*</sub> | float | a rational number representing a resolution. Could be a subProperty of other general schema. |
| **[resolutionUnit](#resolutionunit)** | <sub>0..\*</sub> | string | tagNumber: 296 The unit for measuring XResolution and YResolution. The same unit is used for both XResolution and YResolution. If the image resolution in unknown, 2 (inches) is designated. |
| **[rowsPerStrip](#rowsperstrip)** | <sub>0..\*</sub> | integer | tagNumber: 278 The number of rows per strip. This is the number of rows in the image of one strip when an image is divided into strips. With JPEG compressed data this designation is not needed and is omitted. |
| **[samplesPerPixel](#samplesperpixel)** | <sub>0..\*</sub> | integer | The number of components per pixel. Since this standard applies to RGB and YCbCr images, the value set for this tag is 3. In JPEG compressed data a JPEG marker is used instead of this tag. tagNumber: 277 |
| **[saturation](#saturation)** | <sub>0..\*</sub> | string | The direction of saturation processing applied by the camera when the image was shot. tagNumber: 41993 |
| **[sceneCaptureType](#scenecapturetype)** | <sub>0..\*</sub> | string | tagNumber: 41990 The type of scene that was shot. It can also be used to record the mode in which the image was shot, such as Landscape, Portrait etc. Note that this differs from the scene type (SceneType) tag. |
| **[sceneType](#scenetype)** | <sub>0..\*</sub> | string | tagNumber: 41729 The type of scene. If a DSC recorded the image, this tag value shall always be set to 1, indicating that the image was directly photographed. |
| **[seconds](#seconds)** | <sub>0..\*</sub> | string | a mesurement of time length with unit of second |
| **[sensingMethod](#sensingmethod)** | <sub>0..\*</sub> | string | tagNumber: 41495 The image sensor type on the camera or input device, such as One-chip color area sensor etc. |
| **[sharpness](#sharpness)** | <sub>0..\*</sub> | string | tagNumber: 41994 The direction of sharpness processing applied by the camera when the image was shot. |
| **[shutterSpeedValue](#shutterspeedvalue)** | <sub>0..\*</sub> | float | tagNumber: 37377 Shutter speed. The unit is the APEX (Additive System of Photographic Exposure) setting |
| **[software](#software)** | <sub>0..\*</sub> | string | tagNumber: 305 The name and version of the software or firmware of the camera or image input device used to generate the image. |
| **[spatialFrequencyResponse](#spatialfrequencyresponse)** | <sub>0..\*</sub> | string | This tag records the camera or input device spatial frequency table and SFR values in the direction of image width, image height, and diagonal direction, as specified in ISO 12233. tagNumber: 41484 |
| **[spectralSensitivity](#spectralsensitivity)** | <sub>0..\*</sub> | string | Indicates the spectral sensitivity of each channel of the camera used. The tag value is an ASCII string compatible with the standard developed by the ASTM Technical committee. tagNumber: 34852 |
| **[stripByteCounts](#stripbytecounts)** | <sub>0..\*</sub> | string | tagNumber: 279 The total number of bytes in each strip. With JPEG compressed data this designation is not needed and is omitted. |
| **[stripOffsets](#stripoffsets)** | <sub>0..\*</sub> | string | For each strip, the byte offset of that strip. With JPEG compressed data this designation is not needed and is omitted. tagNumber: 273 |
| **[subSecTime](#subsectime)** | <sub>0..\*</sub> | string | tagNumber: 37520 DateTime subseconds |
| **[subSecTimeDigitized](#subsectimedigitized)** | <sub>0..\*</sub> | string | tagNumber: 37522 DateTimeDigitized subseconds |
| **[subSecTimeOriginal](#subsectimeoriginal)** | <sub>0..\*</sub> | string | tagNumber: 37521 DateTimeOriginal subseconds |
| **[subjectArea](#subjectarea)** | <sub>0..\*</sub> | string | tagNumber: 37396 The location and area of the main subject in the overall scene. |
| **[subjectDistance](#subjectdistance)** | <sub>0..\*</sub> | float | tagNumber: 37382 The distance to the subject, given in meters. Note that if the numerator of the recorded value is FFFFFFFF.H, Infinity shall be indicated; and if the numerator is 0, Distance unknown shall be indicated. |
| **[subjectDistanceRange](#subjectdistancerange)** | <sub>0..\*</sub> | string | The distance to the subject, such as Macro, Close View or Distant View. tagNumber: 41996 |
| **[subjectLocation](#subjectlocation)** | <sub>0..\*</sub> | string | The location of the main subject in the scene. The value of this tag represents the pixel at the center of the main subject relative to the left edge, prior to rotation processing as per the Rotation tag. The first value indicates the X column number and second indicates the Y row number. tagNumber: 41492 |
| **[subseconds](#subseconds)** | <sub>0..\*</sub> | string | A tag used to record fractions of seconds for a date property |
| **[tagNumber](#tagnumber)** | <sub>0..\*</sub> | string | The Exif tag number (for this schema definition) |
| **[tagid](#tagid)** | <sub>0..\*</sub> | string | The Exif tag number with context prefix, such as IFD type or maker name (for this schema definition) |
| **[transferFunction](#transferfunction)** | <sub>0..\*</sub> | string | tagNumber: 301 A transfer function for the image, described in tabular style. Normally this tag is not necessary, since color space is specified in the color space information tag (ColorSpace). |
| **[unknown](#unknown)** | <sub>0..\*</sub> | string | An Exif tag whose meaning is not known |
| **[userComment](#usercomment)** | <sub>0..\*</sub> | string | tagNumber: 37510 A tag for Exif users to write keywords or comments on the image besides those in ImageDescription, and without the character code limitations of the ImageDescription tag. The character code used in the UserComment tag is identified based on an ID code in a fixed 8-byte area at the start of the tag data area. |
| **[userInfo](#userinfo)** | <sub>0..\*</sub> | string | An attribute relating to User Information |
| **[versionInfo](#versioninfo)** | <sub>0..\*</sub> | string | An attribute relating to Version |
| **[whiteBalance](#whitebalance)** | <sub>0..\*</sub> | string | tagNumber: 41987 The white balance mode set when the image was shot. |
| **[whitePoint](#whitepoint)** | <sub>0..\*</sub> | string | The chromaticity of the white point of the image. Normally this tag is not necessary, since color space is specified in the color space information tag (ColorSpace). tagNumber: 318 |
| **[width](#width)** | <sub>0..\*</sub> | integer | Width of an object |
| **[xResolution](#xresolution)** | <sub>0..\*</sub> | float | The number of pixels per ResolutionUnit in the ImageWidth direction. When the image resolution is unknown, 72 [dpi] is designated. tagNumber: 282 |
| **[yCbCrCoefficients](#ycbcrcoefficients)** | <sub>0..\*</sub> | string | tagNumber: 529 The matrix coefficients for transformation from RGB to YCbCr image data. |
| **[yCbCrPositioning](#ycbcrpositioning)** | <sub>0..\*</sub> | string | The position of chrominance components in relation to the luminance component. This field is designated only for JPEG compressed data or uncompressed YCbCr data. tagNumber: 531 |
| **[yCbCrSubSampling](#ycbcrsubsampling)** | <sub>0..\*</sub> | string | The sampling ratio of chrominance components in relation to the luminance component. In JPEG compressed data a JPEG marker is used instead of this tag. tagNumber: 530 |
| **[yResolution](#yresolution)** | <sub>0..\*</sub> | float | tagNumber: 283 The number of pixels per ResolutionUnit in the ImageLength direction. The same value as XResolution is designated. |

#### Parents

 * [Resource](#resource) - Anything that has an identifier; the root of every module.

#### Referenced by:

 *  **[Photo](#photo)** : exifIFDPointer  <sub>0..\*</sub> 
 *  **[Photo](#photo)** : gpsInfoIFDPointer  <sub>0..\*</sub> 
 *  **[Photo](#photo)** : ifdPointer  <sub>0..\*</sub> 
 *  **[Photo](#photo)** : interoperabilityIFDPointer  <sub>0..\*</sub> 
 *  **[Photo](#photo)** : printImageMatchingIFDPointer  <sub>0..\*</sub> 




### Resource

Anything that has an identifier; the root of every module.

![class_resource_erd](images/class_resource_erd.svg)

#### Attributes

| Name | Cardinality: | Type | Description |
| --- | --- | --- | --- |
| **[id](#id)** | <sub>1..1</sub> | uriorcurie | Identifier of a resource. |

#### Children

 * [Photo](#photo) - A photo, an image captured using a camera, an EXIF Image File Directory. Implementation notes: use nie:copyright to store copyright notices.

#### Referenced by:

 *  **[Photo](#photo)** : artist  <sub>0..\*</sub> 
 *  **[Photo](#photo)** : geo  <sub>0..\*</sub> 
 *  **[Photo](#photo)** : gps  <sub>0..\*</sub> 




## Slots

| Name | Cardinality/Range | Used By |
| --- | --- | --- |
| <a id="id"></a>**id**<br/>Identifier of a resource. | <sub>1..1</sub><br/>uriorcurie | [Photo](#photo), [Resource](#resource) |
| <a id="aperturevalue"></a>**apertureValue**<br/>tagNumber: 37378 The lens aperture. The unit is the APEX value. | <sub>0..\*</sub><br/>float | [Photo](#photo) |
| <a id="artist"></a>**artist**<br/>tagNumber: 315 Person who created the image | <sub>0..\*</sub><br/>[Resource](#resource) | [Photo](#photo) |
| <a id="bitspersample"></a>**bitsPerSample**<br/>tagNumber: 258 The number of bits per image component. In this standard each component of the image is 8 bits, so the value for this tag is 8. See also SamplesPerPixel. In JPEG compressed data a JPEG marker is used instead of this tag. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="brightnessvalue"></a>**brightnessValue**<br/>tagNumber: 37379 The value of brightness. The unit is the APEX value. Ordinarily it is given in the range of -99.99 to 99.99. Note that if the numerator of the recorded value is FFFFFFFF.H, Unknown shall be indicated. | <sub>0..\*</sub><br/>float | [Photo](#photo) |
| <a id="cfapattern"></a>**cfaPattern**<br/>tagNumber: 41730 The color filter array (CFA) geometric pattern of the image sensor when a one-chip color area sensor is used. It does not apply to all sensing methods. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="colorspace"></a>**colorSpace**<br/>tagNumber: 40961 The color space information tag (ColorSpace) is always recorded as the color space specifier. Normally sRGB (=1) is used to define the color space based on the PC monitor conditions and environment. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="componentsconfiguration"></a>**componentsConfiguration**<br/>Information specific to compressed data. The channels of each component are arranged in order from the 1st component to the 4th. For uncompressed data the data arrangement is given in the PhotometricInterpretation tag. However, since PhotometricInterpretation can only express the order of Y,Cb and Cr, this tag is provided for cases when compressed data uses components other than Y, Cb, and Cr and to enable support of other sequences. tagNumber: 37121 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="compressedbitsperpixel"></a>**compressedBitsPerPixel**<br/>tagNumber: 37122 Information specific to compressed data. The compression mode used for a compressed image is indicated in unit bits per pixel. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="compression"></a>**compression**<br/>The compression scheme used for the image data. When a primary image is JPEG compressed, this designation is not necessary and is omitted. When thumbnails use JPEG compression, this tag value is set to 6. tagNumber: 259 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="contrast"></a>**contrast**<br/>tagNumber: 41992 The direction of contrast processing applied by the camera when the image was shot. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="copyright"></a>**copyright**<br/>tagNumber: 33432 Copyright information. In this standard the tag is used to indicate both the photographer and editor copyrights. It is the copyright notice of the person or organization claiming rights to the image. Deprecated in favor of the more generic nie:copyright. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="customrendered"></a>**customRendered**<br/>The use of special processing on image data, such as rendering geared to output. When special processing is performed, the reader is expected to disable or minimize any further processing. tagNumber: 41985 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="datatype"></a>**datatype**<br/>The Exif field data type, such as ascii, byte, short etc. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="date"></a>**date**<br/>a date information. Usually saved as YYYY:MM:DD (HH:MM:SS) format in Exif data, but represented here as W3C-DTF format | <sub>0..\*</sub><br/>datetime | [Photo](#photo) |
| <a id="dateandortime"></a>**dateAndOrTime**<br/>An attribute relating to Date and/or Time | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="datetime"></a>**dateTime**<br/>The date and time of image creation. In this standard it is the date and time the file was changed. tagNumber: 306 | <sub>0..\*</sub><br/>datetime | [Photo](#photo) |
| <a id="datetimedigitized"></a>**dateTimeDigitized**<br/>The date and time when the image was stored as digital data. If, for example, an image was captured by DSC and at the same time the file was recorded, then the DateTimeOriginal and DateTimeDigitized will have the same contents. tagNumber: 36868 | <sub>0..\*</sub><br/>datetime | [Photo](#photo) |
| <a id="datetimeoriginal"></a>**dateTimeOriginal**<br/>tagNumber: 36867 The date and time when the original image data was generated. For a DSC the date and time the picture was taken are recorded. | <sub>0..\*</sub><br/>datetime | [Photo](#photo) |
| <a id="devicesettingdescription"></a>**deviceSettingDescription**<br/>tagNumber: 41995 Information on the picture-taking conditions of a particular camera model. The tag is used only to indicate the picture-taking conditions in the reader. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="digitalzoomratio"></a>**digitalZoomRatio**<br/>tagNumber: 41988 The digital zoom ratio when the image was shot. If the numerator of the recorded value is 0, this indicates that digital zoom was not used. | <sub>0..\*</sub><br/>float | [Photo](#photo) |
| <a id="exifattribute"></a>**exifAttribute**<br/>A property that connects an IFD (or other resource) to one of its entries (Exif attribute). Super property which integrates all Exif tags. Domain definition dropped so that this vocabulary can be used to describe not only Exif IFD, but also general image. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="exififdpointer"></a>**exifIFDPointer**<br/>tagNumber: 34665 A pointer to the Exif IFD, which is a set of tags for recording Exif-specific attribute information. | <sub>0..\*</sub><br/>[Photo](#photo) | [Photo](#photo) |
| <a id="exifversion"></a>**exifVersion**<br/>tagNumber: 36864 Exif Version | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="exifdata"></a>**exifdata**<br/>An Exif IFD data entry | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="exposurebiasvalue"></a>**exposureBiasValue**<br/>tagNumber: 37380 The exposure bias. The unit is the APEX value. Ordinarily it is given in the range of -99.99 to 99.99. | <sub>0..\*</sub><br/>float | [Photo](#photo) |
| <a id="exposureindex"></a>**exposureIndex**<br/>The exposure index selected on the camera or input device at the time the image is captured. tagNumber: 41493 | <sub>0..\*</sub><br/>float | [Photo](#photo) |
| <a id="exposuremode"></a>**exposureMode**<br/>tagNumber: 41986 the exposure mode set when the image was shot. In auto-bracketing mode, the camera shoots a series of frames of the same scene at different exposure settings. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="exposureprogram"></a>**exposureProgram**<br/>tagNumber: 34850 The class of the program used by the camera to set exposure when the picture is taken. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="exposuretime"></a>**exposureTime**<br/>tagNumber: 33434 Exposure time, given in seconds (sec). | <sub>0..\*</sub><br/>float | [Photo](#photo) |
| <a id="fnumber"></a>**fNumber**<br/>tagNumber: 33437 F number | <sub>0..\*</sub><br/>float | [Photo](#photo) |
| <a id="filesource"></a>**fileSource**<br/>The image source. If a DSC recorded the image, this tag value of this tag always be set to 3, indicating that the image was recorded on a DSC. tagNumber: 41728 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="flash"></a>**flash**<br/>tagNumber: 37385 The status of flash when the image was shot. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="flashenergy"></a>**flashEnergy**<br/>tagNumber: 41483 The strobe energy at the time the image is captured, as measured in Beam Candle Power Seconds (BCPS). | <sub>0..\*</sub><br/>float | [Photo](#photo) |
| <a id="flashpixversion"></a>**flashpixVersion**<br/>tagNumber: 40960 The Flashpix format version supported by a FPXR file. If the FPXR function supports Flashpix format Ver. 1.0, this is indicated similarly to ExifVersion by recording "0100" as 4-byte ASCII. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="focallength"></a>**focalLength**<br/>The actual focal length of the lens, in mm. Conversion is not made to the focal length of a 35 mm film camera. tagNumber: 37386 | <sub>0..\*</sub><br/>float | [Photo](#photo) |
| <a id="focallengthin35mmfilm"></a>**focalLengthIn35mmFilm**<br/>The equivalent focal length assuming a 35mm film camera, in mm. A value of 0 means the focal length is unknown. Note that this tag differs from the FocalLength tag. tagNumber: 41989 | <sub>0..\*</sub><br/>integer | [Photo](#photo) |
| <a id="focalplaneresolutionunit"></a>**focalPlaneResolutionUnit**<br/>The unit for measuring FocalPlaneXResolution and FocalPlaneYResolution. This value is the same as the ResolutionUnit. tagNumber: 41488 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="focalplanexresolution"></a>**focalPlaneXResolution**<br/>The number of pixels in the image width (X) direction per FocalPlaneResolutionUnit on the camera focal plane. tagNumber: 41486 | <sub>0..\*</sub><br/>float | [Photo](#photo) |
| <a id="focalplaneyresolution"></a>**focalPlaneYResolution**<br/>tagNumber: 41487 The number of pixels in the image height (Y) direction per FocalPlaneResolutionUnit on the camera focal plane. | <sub>0..\*</sub><br/>float | [Photo](#photo) |
| <a id="gaincontrol"></a>**gainControl**<br/>tagNumber: 41991 The degree of overall image gain adjustment. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="geo"></a>**geo**<br/>Geometric data such as latitude, longitude and altitude. Usually saved as rational number. | <sub>0..\*</sub><br/>[Resource](#resource) | [Photo](#photo) |
| <a id="gps"></a>**gps**<br/>The location where the picture has been made. This property aggregates values of two properties from the original EXIF specification: gpsLatitute (tag number 2) and gpsLongitude (tag number 4), and gpsAltitude (tag number 6). | <sub>0..\*</sub><br/>[Resource](#resource) | [Photo](#photo) |
| <a id="gpsaltituderef"></a>**gpsAltitudeRef**<br/>Indicates the altitude used as the reference altitude. If the reference is sea level and the altitude is above sea level, 0 is given. If the altitude is below sea level, a value of 1 is given and the altitude is indicated as an absolute value in the GPSAltitude tag. The reference unit is meters. tagNumber: 5 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="gpsareainformation"></a>**gpsAreaInformation**<br/>A character string recording the name of the GPS area. The first byte indicates the character code used, and this is followed by the name of the GPS area. tagNumber: 28 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="gpsdop"></a>**gpsDOP**<br/>The GPS DOP (data degree of precision). An HDOP value is written during two-dimensional measurement, and PDOP during three-dimensional measurement. tagNumber: 11 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="gpsdatestamp"></a>**gpsDateStamp**<br/>tagNumber: 29 date and time information relative to UTC (Coordinated Universal Time). The record format is "YYYY:MM:DD" while converted to W3C-DTF to use in RDF | <sub>0..\*</sub><br/>datetime | [Photo](#photo) |
| <a id="gpsdest"></a>**gpsDest**<br/>Location of the destination. This property aggregates values of two other properties from the original exif specification. gpsDestLatitude (tag number 20) and gpsDestLongitude (tag number 22) | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="gpsdestbearing"></a>**gpsDestBearing**<br/>The bearing to the destination point. The range of values is from 0.00 to 359.99. tagNumber: 24 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="gpsdestbearingref"></a>**gpsDestBearingRef**<br/>Indicates the reference used for giving the bearing to the destination point. 'T' denotes true direction and 'M' is magnetic direction. tagNumber: 23 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="gpsdestdistance"></a>**gpsDestDistance**<br/>The distance to the destination point. tagNumber: 26 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="gpsdestdistanceref"></a>**gpsDestDistanceRef**<br/>Indicates the unit used to express the distance to the destination point. 'K', 'M' and 'N' represent kilometers, miles and knots. tagNumber: 25 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="gpsdestlatituderef"></a>**gpsDestLatitudeRef**<br/>tagNumber: 19 Reference for latitude of destination | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="gpsdestlongituderef"></a>**gpsDestLongitudeRef**<br/>Reference for longitude of destination tagNumber: 21 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="gpsdifferential"></a>**gpsDifferential**<br/>tagNumber: 30 Indicates whether differential correction is applied to the GPS receiver. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="gpsimgdirection"></a>**gpsImgDirection**<br/>tagNumber: 17 The direction of the image when it was captured. The range of values is from 0.00 to 359.99. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="gpsimgdirectionref"></a>**gpsImgDirectionRef**<br/>tagNumber: 16 The reference for giving the direction of the image when it is captured. 'T' denotes true direction and 'M' is magnetic direction. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="gpsinfo"></a>**gpsInfo**<br/>An attribute relating to GPS information | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="gpsinfoifdpointer"></a>**gpsInfoIFDPointer**<br/>A pointer to the GPS IFD, which is a set of tags for recording GPS information. tagNumber: 34853 | <sub>0..\*</sub><br/>[Photo](#photo) | [Photo](#photo) |
| <a id="gpslatituderef"></a>**gpsLatitudeRef**<br/>tagNumber: 1 Indicates whether the latitude is north or south latitude. The ASCII value 'N' indicates north latitude, and 'S' is south latitude. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="gpslongituderef"></a>**gpsLongitudeRef**<br/>tagNumber: 3 Indicates whether the longitude is east or west longitude. ASCII 'E' indicates east longitude, and 'W' is west longitude. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="gpsmapdatum"></a>**gpsMapDatum**<br/>The geodetic survey data used by the GPS receiver. If the survey data is restricted to Japan, the value of this tag is 'TOKYO' or 'WGS-84'. If a GPS Info tag is recorded, it is strongly recommended that this tag be recorded. tagNumber: 18 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="gpsmeasuremode"></a>**gpsMeasureMode**<br/>The GPS measurement mode. '2' means two-dimensional measurement and '3' means three-dimensional measurement is in progress. tagNumber: 10 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="gpsprocessingmethod"></a>**gpsProcessingMethod**<br/>tagNumber: 27 A character string recording the name of the method used for location finding. The first byte indicates the character code used, and this is followed by the name of the method. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="gpssatellites"></a>**gpsSatellites**<br/>tagNumber: 8 The GPS satellites used for measurements. This tag can be used to describe the number of satellites, their ID number, angle of elevation, azimuth, SNR and other information in ASCII notation. The format is not specified. If the GPS receiver is incapable of taking measurements, value of the tag shall be set to NULL. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="gpsspeed"></a>**gpsSpeed**<br/>The speed of GPS receiver movement. tagNumber: 13 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="gpsspeedref"></a>**gpsSpeedRef**<br/>tagNumber: 12 The unit used to express the GPS receiver speed of movement. 'K' 'M' and 'N' represents kilometers per hour, miles per hour, and knots. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="gpsstatus"></a>**gpsStatus**<br/>tagNumber: 9 The status of the GPS receiver when the image is recorded. 'A' means measurement is in progress, and 'V' means the measurement is Interoperability. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="gpstimestamp"></a>**gpsTimeStamp**<br/>tagNumber: 7 The time as UTC (Coordinated Universal Time). TimeStamp is expressed as three RATIONAL values giving the hour, minute, and second. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="gpstrack"></a>**gpsTrack**<br/>The direction of GPS receiver movement. The range of values is from 0.00 to 359.99. tagNumber: 15 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="gpstrackref"></a>**gpsTrackRef**<br/>tagNumber: 14 The reference for giving the direction of GPS receiver movement. 'T' denotes true direction and 'M' is magnetic direction. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="gpsversionid"></a>**gpsVersionID**<br/>The version of GPSInfoIFD. The version is given as 2.2.0.0. This tag is mandatory when GPSInfo tag is present. tagNumber: 0 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="height"></a>**height**<br/>Height of an object | <sub>0..\*</sub><br/>integer | [Photo](#photo) |
| <a id="ifdpointer"></a>**ifdPointer**<br/>A tag that refers a child IFD | <sub>0..\*</sub><br/>[Photo](#photo) | [Photo](#photo) |
| <a id="imageconfig"></a>**imageConfig**<br/>An attribute relating to Image Configuration | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="imagedatacharacter"></a>**imageDataCharacter**<br/>An attribute relating to image data characteristics | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="imagedatastruct"></a>**imageDataStruct**<br/>An attribute relating to image data structure | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="imagedescription"></a>**imageDescription**<br/>tagNumber: 270 A character string giving the title of the image. It may be a comment such as "1988 company picnic" or the like. Two-byte character codes cannot be used. When a 2-byte code is necessary, the Exif Private tag UserComment is to be used. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="imagelength"></a>**imageLength**<br/>tagNumber: 257 Image height. The number of rows of image data. In JPEG compressed data a JPEG marker is used. | <sub>0..\*</sub><br/>integer | [Photo](#photo) |
| <a id="imageuniqueid"></a>**imageUniqueID**<br/>An identifier assigned uniquely to each image. It is recorded as an ASCII string equivalent to hexadecimal notation and 128-bit fixed length. tagNumber: 42016 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="imagewidth"></a>**imageWidth**<br/>tagNumber: 256 Image width. The number of columns of image data, equal to the number of pixels per row. In JPEG compressed data a JPEG marker is used instead of this tag. | <sub>0..\*</sub><br/>integer | [Photo](#photo) |
| <a id="interopinfo"></a>**interopInfo**<br/>An attribute relating to Interoperability. Tags stored in Interoperability IFD may be defined dependently to each Interoperability rule. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="interoperabilityifdpointer"></a>**interoperabilityIFDPointer**<br/>A pointer to the Interoperability IFD, which is composed of tags storing the information to ensure the Interoperability tagNumber: 40965 | <sub>0..\*</sub><br/>[Photo](#photo) | [Photo](#photo) |
| <a id="interoperabilityindex"></a>**interoperabilityIndex**<br/>Indicates the identification of the Interoperability rule. 'R98' = conforming to R98 file specification of Recommended Exif Interoperability Rules (ExifR98) or to DCF basic file stipulated by Design Rule for Camera File System. 'THM' = conforming to DCF thumbnail file stipulated by Design rule for Camera File System. tagNumber: 1 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="interoperabilityversion"></a>**interoperabilityVersion**<br/>tagNumber: 2 Interoperability Version | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="isospeedratings"></a>**isoSpeedRatings**<br/>Indicates the ISO Speed and ISO Latitude of the camera or input device as specified in ISO 12232. tagNumber: 34855 | <sub>0..\*</sub><br/>integer | [Photo](#photo) |
| <a id="jpeginterchangeformat"></a>**jpegInterchangeFormat**<br/>tagNumber: 513 The offset to the start byte (SOI) of JPEG compressed thumbnail data. This is not used for primary image JPEG data. | <sub>0..\*</sub><br/>integer | [Photo](#photo) |
| <a id="jpeginterchangeformatlength"></a>**jpegInterchangeFormatLength**<br/>The number of bytes of JPEG compressed thumbnail data. This is not used for primary image JPEG data. tagNumber: 514 | <sub>0..\*</sub><br/>integer | [Photo](#photo) |
| <a id="length"></a>**length**<br/>Length of an object. Could be a subProperty of other general schema. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="lightsource"></a>**lightSource**<br/>tagNumber: 37384 Light source such as Daylight, Tungsten, Flash etc. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="make"></a>**make**<br/>Manufacturer of image input equipment tagNumber: 271 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="makernote"></a>**makerNote**<br/>Manufacturer notes tagNumber: 37500 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="maxaperturevalue"></a>**maxApertureValue**<br/>tagNumber: 37381 The smallest F number of the lens. The unit is the APEX value. Ordinarily it is given in the range of 00.00 to 99.99, but it is not limited to this range. | <sub>0..\*</sub><br/>float | [Photo](#photo) |
| <a id="meter"></a>**meter**<br/>A length with unit of meter | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="meteringmode"></a>**meteringMode**<br/>Metering mode, such as CenterWeightedAverage, Spot, MultiSpot,Pattern, Partial etc. tagNumber: 37383 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="mm"></a>**mm**<br/>A length with unit of mm | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="model"></a>**model**<br/>tagNumber: 272 Model of image input equipment | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="oecf"></a>**oecf**<br/>tagNumber: 34856 Indicates the Opto-Electric Conversion Function (OECF) specified in ISO 14524. OECF is the relationship between the camera optical input and the image values. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="orientation"></a>**orientation**<br/>The image orientation viewed in terms of rows and columns. As defined in the EXIF specification this is a number between 1 and 8. | <sub>0..\*</sub><br/>integer | [Photo](#photo) |
| <a id="photometricinterpretation"></a>**photometricInterpretation**<br/>Pixel composition. In JPEG compressed data a JPEG marker is used instead of this tag. tagNumber: 262 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="picttaking"></a>**pictTaking**<br/>An attribute relating to Picture-Taking Conditions | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="pimbrightness"></a>**pimBrightness**<br/>Brightness info for print image matching tagNumber: 10 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="pimcolorbalance"></a>**pimColorBalance**<br/>tagNumber: 11 ColorBalance info for print image matching | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="pimcontrast"></a>**pimContrast**<br/>tagNumber: 9 Contrast info for print image matching | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="piminfo"></a>**pimInfo**<br/>An attribute relating to print image matching | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="pimsaturation"></a>**pimSaturation**<br/>tagNumber: 12 Saturation info for print image matching | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="pimsharpness"></a>**pimSharpness**<br/>Sharpness info for print image matching tagNumber: 13 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="pixelxdimension"></a>**pixelXDimension**<br/>Information specific to compressed data. When a compressed file is recorded, the valid width of the meaningful image shall be recorded in this tag, whether or not there is padding data or a restart marker. This tag should not exist in an uncompressed file. tagNumber: 40962 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="pixelydimension"></a>**pixelYDimension**<br/>Information specific to compressed data. When a compressed file is recorded, the valid height of the meaningful image shall be recorded in this tag, whether or not there is padding data or a restart marker. This tag should not exist in an uncompressed file. Since data padding is unnecessary in the vertical direction, the number of lines recorded in this valid image height tag will in fact be the same as that recorded in the SOF. tagNumber: 40963 | <sub>0..\*</sub><br/>integer | [Photo](#photo) |
| <a id="planarconfiguration"></a>**planarConfiguration**<br/>Indicates whether pixel components are recorded in chunky or planar format. In JPEG compressed files a JPEG marker is used instead of this tag. If this field does not exist, the TIFF default of 1 (chunky) is assumed. tagNumber: 284 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="primarychromaticities"></a>**primaryChromaticities**<br/>The chromaticity of the three primary colors of the image. Normally this tag is not necessary, since color space is specified in the color space information tag (ColorSpace). tagNumber: 319 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="printimagematchingifdpointer"></a>**printImageMatchingIFDPointer**<br/>tagNumber: 50341 A pointer to the print image matching IFD | <sub>0..\*</sub><br/>[Photo](#photo) | [Photo](#photo) |
| <a id="recoffset"></a>**recOffset**<br/>An attribute relating to recording offset | <sub>0..\*</sub><br/>integer | [Photo](#photo) |
| <a id="referenceblackwhite"></a>**referenceBlackWhite**<br/>tagNumber: 532 The reference black point value and reference white point value. The color space is declared in a color space information tag, with the default being the value that gives the optimal image characteristics Interoperability these conditions. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="relatedfile"></a>**relatedFile**<br/>Tag Relating to Related File Information | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="relatedimagefileformat"></a>**relatedImageFileFormat**<br/>Related image file format tagNumber: 4096 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="relatedimagelength"></a>**relatedImageLength**<br/>Related image length tagNumber: 4098 | <sub>0..\*</sub><br/>integer | [Photo](#photo) |
| <a id="relatedimagewidth"></a>**relatedImageWidth**<br/>tagNumber: 4097 Related image width | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="relatedsoundfile"></a>**relatedSoundFile**<br/>Related audio file tagNumber: 40964 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="resolution"></a>**resolution**<br/>a rational number representing a resolution. Could be a subProperty of other general schema. | <sub>0..\*</sub><br/>float | [Photo](#photo) |
| <a id="resolutionunit"></a>**resolutionUnit**<br/>tagNumber: 296 The unit for measuring XResolution and YResolution. The same unit is used for both XResolution and YResolution. If the image resolution in unknown, 2 (inches) is designated. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="rowsperstrip"></a>**rowsPerStrip**<br/>tagNumber: 278 The number of rows per strip. This is the number of rows in the image of one strip when an image is divided into strips. With JPEG compressed data this designation is not needed and is omitted. | <sub>0..\*</sub><br/>integer | [Photo](#photo) |
| <a id="samplesperpixel"></a>**samplesPerPixel**<br/>The number of components per pixel. Since this standard applies to RGB and YCbCr images, the value set for this tag is 3. In JPEG compressed data a JPEG marker is used instead of this tag. tagNumber: 277 | <sub>0..\*</sub><br/>integer | [Photo](#photo) |
| <a id="saturation"></a>**saturation**<br/>The direction of saturation processing applied by the camera when the image was shot. tagNumber: 41993 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="scenecapturetype"></a>**sceneCaptureType**<br/>tagNumber: 41990 The type of scene that was shot. It can also be used to record the mode in which the image was shot, such as Landscape, Portrait etc. Note that this differs from the scene type (SceneType) tag. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="scenetype"></a>**sceneType**<br/>tagNumber: 41729 The type of scene. If a DSC recorded the image, this tag value shall always be set to 1, indicating that the image was directly photographed. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="seconds"></a>**seconds**<br/>a mesurement of time length with unit of second | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="sensingmethod"></a>**sensingMethod**<br/>tagNumber: 41495 The image sensor type on the camera or input device, such as One-chip color area sensor etc. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="sharpness"></a>**sharpness**<br/>tagNumber: 41994 The direction of sharpness processing applied by the camera when the image was shot. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="shutterspeedvalue"></a>**shutterSpeedValue**<br/>tagNumber: 37377 Shutter speed. The unit is the APEX (Additive System of Photographic Exposure) setting | <sub>0..\*</sub><br/>float | [Photo](#photo) |
| <a id="software"></a>**software**<br/>tagNumber: 305 The name and version of the software or firmware of the camera or image input device used to generate the image. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="spatialfrequencyresponse"></a>**spatialFrequencyResponse**<br/>This tag records the camera or input device spatial frequency table and SFR values in the direction of image width, image height, and diagonal direction, as specified in ISO 12233. tagNumber: 41484 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="spectralsensitivity"></a>**spectralSensitivity**<br/>Indicates the spectral sensitivity of each channel of the camera used. The tag value is an ASCII string compatible with the standard developed by the ASTM Technical committee. tagNumber: 34852 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="stripbytecounts"></a>**stripByteCounts**<br/>tagNumber: 279 The total number of bytes in each strip. With JPEG compressed data this designation is not needed and is omitted. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="stripoffsets"></a>**stripOffsets**<br/>For each strip, the byte offset of that strip. With JPEG compressed data this designation is not needed and is omitted. tagNumber: 273 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="subsectime"></a>**subSecTime**<br/>tagNumber: 37520 DateTime subseconds | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="subsectimedigitized"></a>**subSecTimeDigitized**<br/>tagNumber: 37522 DateTimeDigitized subseconds | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="subsectimeoriginal"></a>**subSecTimeOriginal**<br/>tagNumber: 37521 DateTimeOriginal subseconds | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="subjectarea"></a>**subjectArea**<br/>tagNumber: 37396 The location and area of the main subject in the overall scene. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="subjectdistance"></a>**subjectDistance**<br/>tagNumber: 37382 The distance to the subject, given in meters. Note that if the numerator of the recorded value is FFFFFFFF.H, Infinity shall be indicated; and if the numerator is 0, Distance unknown shall be indicated. | <sub>0..\*</sub><br/>float | [Photo](#photo) |
| <a id="subjectdistancerange"></a>**subjectDistanceRange**<br/>The distance to the subject, such as Macro, Close View or Distant View. tagNumber: 41996 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="subjectlocation"></a>**subjectLocation**<br/>The location of the main subject in the scene. The value of this tag represents the pixel at the center of the main subject relative to the left edge, prior to rotation processing as per the Rotation tag. The first value indicates the X column number and second indicates the Y row number. tagNumber: 41492 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="subsecond"></a>**subsecond**<br/>The source gives no description. | <sub>0..\*</sub><br/>[Resource](#resource) |  |
| <a id="subseconds"></a>**subseconds**<br/>A tag used to record fractions of seconds for a date property | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="tagnumber"></a>**tagNumber**<br/>The Exif tag number (for this schema definition) | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="tagid"></a>**tagid**<br/>The Exif tag number with context prefix, such as IFD type or maker name (for this schema definition) | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="transferfunction"></a>**transferFunction**<br/>tagNumber: 301 A transfer function for the image, described in tabular style. Normally this tag is not necessary, since color space is specified in the color space information tag (ColorSpace). | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="unknown"></a>**unknown**<br/>An Exif tag whose meaning is not known | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="usercomment"></a>**userComment**<br/>tagNumber: 37510 A tag for Exif users to write keywords or comments on the image besides those in ImageDescription, and without the character code limitations of the ImageDescription tag. The character code used in the UserComment tag is identified based on an ID code in a fixed 8-byte area at the start of the tag data area. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="userinfo"></a>**userInfo**<br/>An attribute relating to User Information | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="versioninfo"></a>**versionInfo**<br/>An attribute relating to Version | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="whitebalance"></a>**whiteBalance**<br/>tagNumber: 41987 The white balance mode set when the image was shot. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="whitepoint"></a>**whitePoint**<br/>The chromaticity of the white point of the image. Normally this tag is not necessary, since color space is specified in the color space information tag (ColorSpace). tagNumber: 318 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="width"></a>**width**<br/>Width of an object | <sub>0..\*</sub><br/>integer | [Photo](#photo) |
| <a id="xresolution"></a>**xResolution**<br/>The number of pixels per ResolutionUnit in the ImageWidth direction. When the image resolution is unknown, 72 [dpi] is designated. tagNumber: 282 | <sub>0..\*</sub><br/>float | [Photo](#photo) |
| <a id="ycbcrcoefficients"></a>**yCbCrCoefficients**<br/>tagNumber: 529 The matrix coefficients for transformation from RGB to YCbCr image data. | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="ycbcrpositioning"></a>**yCbCrPositioning**<br/>The position of chrominance components in relation to the luminance component. This field is designated only for JPEG compressed data or uncompressed YCbCr data. tagNumber: 531 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="ycbcrsubsampling"></a>**yCbCrSubSampling**<br/>The sampling ratio of chrominance components in relation to the luminance component. In JPEG compressed data a JPEG marker is used instead of this tag. tagNumber: 530 | <sub>0..\*</sub><br/>string | [Photo](#photo) |
| <a id="yresolution"></a>**yResolution**<br/>tagNumber: 283 The number of pixels per ResolutionUnit in the ImageLength direction. The same value as XResolution is designated. | <sub>0..\*</sub><br/>float | [Photo](#photo) |

