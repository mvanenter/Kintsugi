from pathlib import Path
import zipfile
from osgeo import ogr
for z in Path('data/raw').glob('*.zip'):
 p=z.with_suffix('')
 if not p.exists():zipfile.ZipFile(z).extractall(p)
 for f in [*p.rglob('*.gdb'),*p.rglob('*.gpkg')]:
  d=ogr.Open(str(f))
  for l in d:
   if l.GetSpatialRef():
    print(l.GetName(),l.GetFeatureCount(),l.GetSpatialRef().GetAuthorityCode(None),str(l.GetNextFeature().items())[:340])
