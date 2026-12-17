# Sources

Retrieved 17 December 2026 NZDT from [Náttúrufræðistofnun](https://atlas.lmi.is/heikir-html/download). Adapted under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per the [institute terms](https://www.natt.is/en/resources/open-data). The actual download routes and filenames are logged in logs/download. Raw archives are numbered by catalogue ID.

* 7 · IS 50V Strandlína, edition field 18 April 2024. National land polygons in EPSG 8088.
* 2 · IS 50V Vatnafar, edition field 29 January 2025. National hydrography in EPSG 8088. Jökull is surface water code 4.
* 71 · J600V Höggun, Iceland tectonics 1:600,000, EPSG 5325. Haukur Jóhannesson and Kristján Sæmundsson. Source records include 1989 and 1998 dates. Fault metadata stamped 27 November 2013. These are not observations of present activity. Exact archive release date unconfirmed. The volcanic system layer remains in the raw GDB. The fallback swarm service was downloaded separately and is not used as fracture geometry.
* [Copernicus GLO-90](https://registry.opendata.aws/copernicus-dem/) 2021 release, WGS 84 geographic DSM. 42 GeoTIFFs from the public 90 m bucket. Ocean-only requests returned 404. See scripts/dem.py for tile URLs. The [ÍslandsDEM viewer record](https://geoportal.gis.is/geonetwork/srv/api/records/9534cc67-1293-4677-a185-2de87fcb5670) did not establish a comparable direct 100 m product. The older LMÍ 2016 archive was not used.

[Copernicus licence and credit](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM)

produced using Copernicus WorldDEM-90 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved

[QUB Iceland Tectonic Geology](https://www.arcgis.com/home/item.html?id=9bbdc4a7d714440f9f28e0aa9c5af4d6) by Conor Graham, QUB and Icelandic Institute of Natural History, item modified February 2019. Reference only. Layer 2 Fault Swarms has 588 records and layer 3 Fracture/Fissure Swarms has 921. The service cites Icelandic Act 140/2012 article 31 and legacy institute terms. Redistribution rights for this copy were not independently confirmed. Excluded from Git and the artwork.
## Reuse

The Icelandic datasets were clipped, reprojected or styled as described in the methodology. The elevation data were mosaicked, projected and shaded. Source licences apply to their respective components. No separate open licence is granted here for the poster design or scripts.
