# From fault traces to gold

Gold follows mapped faults and fissures. Kintsugi is a visual metaphor and implies no geological repair, activity level or hazard rating.

GDAL reads source coordinate systems, validates geometry and transforms J600V from EPSG 5325 to ISN2016 / Lambert 2016 (EPSG 8088). IS 50V supplies the coast and glaciers (yfirbordsvatn 4). The land-clipped classes use jardhnik mis and jspr, plus the separate Gossprungur layer. The 79 brok records and volcanic system boundaries are excluded. No new connections were drawn. Three strokes give the lines a dark edge, gold body and champagne highlight.

A virtual mosaic of 42 GLO-90 tiles was resampled bilinearly to 100 m. Relief combines illumination from 315°, 270°, 20° and 110° with weights of 55%, 20%, 15% and 10%. Local relief and tonal curves emphasise volcanic ridges. Ice uses masked DEM gradients and local elevation differences. The original polygons remain editable. Seeded texture, sun, waves and divider share a separate raster registered to the fixed layout. Changing the map extent will move that raster. The graphic scale and north arrow are fixed to the published view.

## Rebuild on Windows

Use a fresh checkout with ArcGIS Pro 3.5.3, its licensed default Python environment, installed Blank.aprx template, Georgia and Segoe UI Light. Run ./scripts/run.ps1 from PowerShell. The pipeline downloads national archives and AWS tiles, prepares the layers, builds the successive layouts and exports to output/v1.0.0. No paid analyst extension was needed. Close Pro before running. Scripts reuse local caches and can replace generated projects. Use a fresh checkout when inputs change.

The live catalogue may change. Check editions, codes and counts against the source and validation notes. The release package preserves the published rendering inputs. It omits raw archives and the unused swarm service.
