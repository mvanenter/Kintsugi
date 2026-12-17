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
w,h=5940,4200
o=sheet('Washi',w,h,(2701500-297*1160,116,0,317000+210*1160,0,-116))
rng=np.random.default_rng(81)
def noise(y,x):
 return rng.standard_normal((y,x),dtype='f')
from scipy.ndimage import zoom
base=zoom(noise(20,27),(210,220),order=1)*2.25+zoom(noise(140,198),30,order=1)*2.3
for i in range(0,h,150):
 y,x=np.ogrid[i:i+150,:w];x=x.astype('f')/10;y=y.astype('f')/10
 n=noise(150,w)
 grain=base[i:i+150]+n*3.5+gaussian_filter(n,(.6,4))*11
 alpha=0
 grain+=zoom(noise(25,990),6,order=1)*2
 if i<1050:
  X=x-589;Y=y-5;t=(np.arctan2(Y,X)+.95)%(2*np.pi)
  r=np.hypot(X,Y)-53-.38*np.sin(t*4)-.23*np.cos(t*7)
  q=t/(2*np.pi)
  thick=(.3+3.7*(1-q)**.7)*np.clip(t*12,0,1)
  alpha=np.clip((thick-abs(r+grain*.045))*3,0,1)*(.23+.1*np.sin(r*16+t)+.06*np.sin(r*6)+.012*grain)*np.clip((.98-q)*6,0,1)
  alpha+=np.clip((-r-5+grain*.22+2*np.sin(t*6))*.6,0,1)*(.55+.019*grain)+np.clip((.6-abs(r-4))*2,0,1)*.32*(q<.85)
  u=(x-297)/54
  f=y-(34+1.8*u*u-.9*u)
  alpha+=np.clip((1.26*(1-u*u)-abs(f+grain*.038))*3,0,1)*np.clip(1+grain*.03+.2*np.sin(18*f+u*6),0,1)*(abs(u)<1)
 if i>=3300:
  alpha=np.zeros_like(grain)
  for j in range(9):
   dy=y-(359+9*j);dx=(x+12*(j%2))%24-12
   R=np.hypot(dx,dy)
   alpha=np.where((dy<0)&(R<14.8),np.clip((.31-abs((R+.65)%3-1.5))*4,0,1),alpha)
  alpha*=.64*np.clip((129-x-1.7*(420-y))/17,0,1)
 for k,(c,g) in enumerate(zip([241,233,217],[195,143,43])):
  o.GetRasterBand(k+1).WriteArray(np.clip(c+.5+grain+(g-c)*alpha,0,255).astype('uint8'),0,i)
o=None


