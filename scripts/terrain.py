from osgeo import gdal
import numpy as np
gdal.UseExceptions()
gdal.SetCacheMax(100000000)
p='data/processed/'
d=gdal.Open(p+'dem.tif');m=gdal.Open(p+'mask.tif')
o=gdal.GetDriverByName('GTiff').Create(p+'Basalt.tif',5200,4300,3,gdal.GDT_Byte,['TILED=YES','COMPRESS=LZW'])
o.SetGeoTransform(d.GetGeoTransform());o.SetProjection(d.GetProjection())
missing=0
for i in range(0,4300,200):
 h=min(200,4300-i);a=max(i-1,0);b=min(i+h+1,4300)
 z=d.ReadAsArray(0,a,5200,b-a);land=m.ReadAsArray(0,a,5200,b-a)>0
 missing+=np.sum(land&(z<-100))
 z=np.maximum(z,0)
 y,x=np.gradient(z,100)
 light=0
 for angle,w in [(315,.55),(270,.2),(20,.15),(110,.1)]:
  t=np.radians(angle)
  light+=w*(.68+1.5*(y*np.cos(t)-x*np.sin(t)))/np.sqrt(1+4*(x*x+y*y))
 v=np.clip(41+np.sqrt(z)*.83+135*(light-.68),20,165)
 for k,c in enumerate([241,233,217]):
  u=np.where(land,v+[0,3,6][k],c).astype('uint8')
  o.GetRasterBand(k+1).WriteArray(u[i-a:i-a+h],0,i)
o=None
print('missing land pixels',missing)
