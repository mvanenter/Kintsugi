# Release validation · v1.0.0

The approved Kintsugi_Washi_Refined.aprx was exported without layout changes. ArcGIS Pro 3.5.3 Basic reported no broken connections. Both extracted package projects opened with all ten layers resolving inside the package, including the hidden source layers. The package includes the source credit document.

| Check | Result |
| --- | --- |
| Print layout | 594 × 420 mm, landscape |
| PDF | One A2 page, 300 DPI export, vector content retained |
| PNG and LZW TIFF | 7016 × 4961 pixels, 300 DPI |
| Web and LinkedIn | 2400 × 1697 and 1600 × 1131 pixels, full composition |
| Projection | EPSG 8088, 1:1,160,000 |
| Grid north | Map rotation 0°, arrow points up |
| Scale | 43.1034 mm represents 50 km at actual print size |

The five exports, including an independent PDF rendering, were compared visually with the approved preview. No missing motifs, cropped edges or obvious terrain seams were visible. The footer was checked at print pixel resolution. For small screens use the [full credits](sources.md). Print at actual size. A physical press proof was not performed.

Prepared geometry checks passed for 6,244 land polygons, 208 glaciers, 745 faults, 97 earthquake fissures and 588 eruptive fissures. Two repeated eruptive geometries were hidden by definition query. The comparison used exact geometry bytes and does not rule out partial overlaps. All masked land cells had DEM coverage. Features smaller than the 100 m grid may disappear. Regional mapping and differing source dates limit site-level interpretation.
