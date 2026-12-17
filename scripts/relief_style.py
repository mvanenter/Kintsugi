from osgeo import gdal
from scipy.ndimage import gaussian_filter
import numpy as np
from pathlib import Path
gdal.UseExceptions()
gdal.SetCacheMax(80000000)
d=gdal.Open('data/processed/dem.tif')
c=gdal.Open('styles/Ceramic.tif')
assert c.GetGeoTransform()==d.GetGeoTransform()
ice=gdal.Rasterize('', 'data/processed/Ice.gpkg',format='MEM',outputBounds=(2440000,110000,2960000,540000),xRes=100,yRes=100,burnValues=[1],outputType=gdal.GDT_Byte)
def make(name):
 t=gdal.GetDriverByName('GTiff').Create('styles/'+name+'.tif',5200,4300,3,gdal.GDT_Byte,['TILED=YES','COMPRESS=LZW'])
 t.SetGeoTransform(d.GetGeoTransform());t.SetProjection(d.GetProjection())
 for i in (1,2,3):t.GetRasterBand(i).SetNoDataValue(0)
 return t
rock=make('Obsidian');snow=make('GlacialRelief')
for i in range(0,4300,120):
 h=min(120,4300-i);a=max(i-40,0);b=min(i+h+40,4300)
 v=c.GetRasterBand(1).ReadAsArray(0,i,5200,h)
 mask=(ice.ReadAsArray(0,i,5200,h)==1)&(v>0)
 shade=np.interp(v,[0,22,38,52,65,85,110,165],[0,15,30,48,68,108,151,192])
 if mask.any():
  z=d.ReadAsArray(0,a,5200,b-a)
  y,x=np.gradient(z,100)
  ys,xs=np.gradient(gaussian_filter(z,9),100)
  relief=.62*x+.78*y
  local=relief-.62*xs-.78*ys
  value=201+23*np.tanh(relief*12)+31*np.tanh(local*42)+13*np.tanh((z-gaussian_filter(z,4))*.32)-13*np.tanh(np.hypot(x,y)*5)
  value=value[i-a:i-a+h]
 else:value=0
 for k in range(3):
  rock.GetRasterBand(k+1).WriteArray(np.where(v>0,shade+[0,4,7][k],0).astype('uint8'),0,i)
  snow.GetRasterBand(k+1).WriteArray(np.where(mask,np.clip(value+[0,6,9][k],105,254),0).astype('uint8'),0,i)
rock=snow=None
print('Style rasters complete')
