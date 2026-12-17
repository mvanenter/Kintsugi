from osgeo import gdal,ogr
from pathlib import Path
gdal.UseExceptions()
gdal.SetCacheMax(100000000)
p=Path('data/processed')
for i,l,n,q in [(7,'strandlina_flakar','Land',''),(2,'vatnafar_flakar','Ice','yfirbordsvatn=4'),(71,'j600v_hoggun_li','Faults',"jardhnik='mis'"),(71,'j600v_hoggun_li','Fissures',"jardhnik='jspr'"),(71,'j600v_gosspr_li','Eruptive','')]:
 src=next(Path(f'data/raw/{i}').rglob('*.gdb' if i==71 else '*.gpkg'))
 dest=str(p/(n+'.gpkg'))
 if not Path(dest).exists():gdal.VectorTranslate(dest,str(src),layers=[l],where=q or None,layerName=n,dstSRS='EPSG:8088',makeValid=True)
 d=ogr.Open(dest);a=d.GetLayer(0)
 print(n,a.GetFeatureCount(),a.GetExtent(),sum(not f.geometry().IsValid() for f in a),flush=True)
 if i==7:print(sorted([(f.geometry().GetArea(),f.geometry().GetEnvelope()) for f in a],reverse=True)[:2])
if not (p/'dem.tif').exists():
 files=list(map(str,Path('data/raw').glob('*.tif')))
 assert len(files)==42
 v=gdal.BuildVRT(str(p/'dem.vrt'),files,VRTNodata=-9999)
 print(v.GetProjection(),flush=True)
 gdal.Warp(str(p/'dem.tif'),v,dstSRS='EPSG:8088',outputBounds=(2440000,110000,2960000,540000),xRes=100,yRes=100,resampleAlg='bilinear',warpMemoryLimit=96,creationOptions=['TILED=YES','COMPRESS=LZW'])
gdal.Rasterize(str(p/'mask.tif'),str(p/'Land.gpkg'),outputBounds=(2440000,110000,2960000,540000),xRes=100,yRes=100,burnValues=[1],outputType=gdal.GDT_Byte)
