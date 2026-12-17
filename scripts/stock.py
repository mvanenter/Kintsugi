from osgeo import gdal
import numpy as np
from scipy.ndimage import gaussian_filter
gdal.UseExceptions()
gdal.SetCacheMax(64000000)
# Design layers only. Match the map frame at 1:1,160,000.
def sheet(name,w,h,transform):
 o=gdal.GetDriverByName('GTiff').Create('styles/'+name+'.tif',w,h,3,gdal.GDT_Byte,['TILED=YES','COMPRESS=LZW'])
 o.SetGeoTransform(transform);o.SetProjection(d.GetProjection());return o
d=gdal.Open('data/processed/dem.tif');m=gdal.Open('data/processed/mask.tif')
o=sheet('Ceramic',5200,4300,d.GetGeoTransform())
for i in range(0,4300,150):
 h=min(150,4300-i);a=max(i-14,0);b=min(i+h+14,4300)
 z=np.maximum(d.ReadAsArray(0,a,5200,b-a),0);land=m.ReadAsArray(0,a,5200,b-a)>0
 y,x=np.gradient(z,100)
 light=0
 for angle,w in [(315,.55),(270,.2),(20,.15),(110,.1)]:
  t=np.radians(angle)
  light+=w*(.68+1.5*(y*np.cos(t)-x*np.sin(t)))/np.sqrt(1+4*(x*x+y*y))
 v=43+np.sqrt(z)*.72+144*(light-.68)+.19*(z-gaussian_filter(z,3))
 v=52+57*np.tanh((v-52)/57)+.26*np.maximum(v-75,0)
 for k,c in enumerate([0,3,5]):
  band=o.GetRasterBand(k+1);band.SetNoDataValue(0)
  band.WriteArray(np.where(land,np.clip(v+c,22,175),0).astype('uint8')[i-a:i-a+h],0,i)
band=None;o=None
w,h=5940,4200
o=sheet('Washi',w,h,(2701500-297*1160,116,0,317000+210*1160,0,-116))
rng=np.random.default_rng(81)
def noise(y,x):
 return rng.standard_normal((y,x),dtype='f')
from scipy.ndimage import zoom
base=zoom(noise(20,27),(210,220),order=1)*1.25+zoom(noise(140,198),30,order=1)*1.4
for i in range(0,h,150):
 y,x=np.ogrid[i:i+150,:w];x=x.astype('f')/10;y=y.astype('f')/10
 n=noise(150,w)
 grain=base[i:i+150]+n*3.5+gaussian_filter(n,(.6,4))*11
 alpha=0
 if i<1050:
  X=x-552;Y=y-38;t=(np.arctan2(Y,X)+.95)%(2*np.pi)
  r=np.hypot(X,Y)-32-.38*np.sin(t*4)-.23*np.cos(t*7)
  q=t/(2*np.pi)
  thick=(.3+3.7*(1-q)**.7)*np.clip(t*12,0,1)
  alpha=np.clip((thick-abs(r+grain*.045))*3,0,1)*(.23+.1*np.sin(r*16+t)+.06*np.sin(r*6)+.012*grain)*np.clip((.98-q)*6,0,1)
 if i>=3300:
  alpha=np.zeros_like(grain)
  for j in range(9):
   dy=y-(354+9*j);dx=(x+12*(j%2))%24-12
   R=np.hypot(dx,dy)
   alpha=np.where((dy<0)&(R<14.8),np.clip((.31-abs((R+.65)%3-1.5))*4,0,1),alpha)
  alpha*=.38*np.clip((113-np.hypot(x,420-y)*1.22)/47,0,1)
 for k,(c,g) in enumerate(zip([241,233,217],[183,133,38])):
  o.GetRasterBand(k+1).WriteArray(np.clip(c+.5+grain+(g-c)*alpha,0,255).astype('uint8'),0,i)
o=None
