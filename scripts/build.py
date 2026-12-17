import arcpy as a,os,sys,copy
from pathlib import Path
r=Path.cwd();p=r/'data/processed';g=str(r/'arcgis/Kintsugi.gdb')
a.env.overwriteOutput=True
if not a.Exists(g):a.management.CreateFileGDB(str(r/'arcgis'),'Kintsugi')
a.env.workspace=g
seen=set();dup={}
for n in ['Land','Ice','Faults','Fissures','Eruptive']:
 src=str(p/(n+'.gpkg'))+'\\main.'+n
 if not a.Exists(n):
  if n in ['Land','Ice']:a.management.CopyFeatures(src,n)
  else:
   a.analysis.PairwiseClip(src,'Land',n)
 if n not in ['Land','Ice']:
  with a.da.SearchCursor(n,['OID@','SHAPE@WKB']) as rows:
   for oid,b in rows:
    if bytes(b) in seen:dup.setdefault(n,[]).append(oid)
    seen.add(bytes(b))
 print(n,a.management.GetCount(n),a.Describe(n).spatialReference.factoryCode,flush=True)
proj=a.mp.ArcGISProject(r'C:\Program Files\ArcGIS\Pro\Resources\ArcToolBox\Services\routingservices\data\Blank.aprx')
proj.defaultGeodatabase=g
for item in proj.listLayouts()+proj.listMaps():proj.deleteItem(item)
m=proj.createMap('Iceland','MAP')
for l in m.listLayers():m.removeLayer(l)
m.spatialReference=a.SpatialReference(8088)
l=m.addDataFromPath(str(p/'Basalt.tif'))
c=l.getDefinition('V3');c.colorizer.stretchType='None';c.colorizer.useGammaStretch=False;c.colorizer.useDefaultMapping=False;c.colorizer.gammaR=c.colorizer.gammaG=c.colorizer.gammaB=1;c.colorizer.resamplingType='Bilinear';l.setDefinition(c)
def rgb(v):return {'RGB':[*v,100]}
gold=[197,160,71];ink=[39,40,41]
for n in ['Land','Ice','Eruptive','Fissures','Faults']:
 l=m.addDataFromPath(g+'\\'+n)
 if n in dup:
  print('duplicates hidden',n,dup[n]);l.definitionQuery='OBJECTID NOT IN ('+','.join(map(str,dup[n]))+')'
 s=l.symbology
 if n in ['Land','Ice']:
  s.renderer.symbol.color=rgb([220,228,230] if n=='Ice' else ink)
  s.renderer.symbol.outlineWidth=0
  s.renderer.symbol.outlineColor={'RGB':[0,0,0,0]}
  l.symbology=s;l.visible=n=='Ice';l.transparency=23 if n=='Ice' else 0
 else:
  layers=[]
  for v,w in [([232,203,128],.16),(gold,.54),([98,73,30],.88)]:
   s.renderer.symbol.color=rgb(v);s.renderer.symbol.size=w*(1.19 if n=='Faults' else .93)
   l.symbology=s
   layers.append(l.getDefinition('V3').renderer.symbol.symbol.symbolLayers[0])
  c=l.getDefinition('V3');c.renderer.symbol.symbol.symbolLayers=layers;l.setDefinition(c)
 l.saveACopy(str(r/'styles'/(n+'.lyrx')))
layout=proj.createLayout(594,420,'MILLIMETER','Kintsugi')
def rect(x,y,w,h):return a.Polygon(a.Array([a.Point(i,j) for i,j in [(x,y),(x,y+h),(x+w,y+h),(x+w,y),(x,y)]]))
def box(name,x,y,w,h,col):
 e=proj.createGraphicElement(layout,rect(x,y,w,h),None,name)
 c=e.getDefinition('V3')
 for layer in c.graphic.symbol.symbol.symbolLayers:
  if hasattr(layer,'width'):layer.enable=False
  else:layer.color.values=[*col,100]
 e.setDefinition(c)
box('Ivory',0,0,594,420,[241,233,217])
mf=layout.createMapFrame(rect(0,0,594,420),m,'Iceland')
mf.camera.X=2701500;mf.camera.Y=314000;mf.camera.scale=1080000
c=mf.getDefinition('V3');c.graphicFrame.borderSymbol.symbol.symbolLayers[0].width=0;mf.setDefinition(c)
def label(name,t,x,y,size,col=ink):
 e=proj.createTextElement(layout,a.Point(x,y),'POINT',t,size,'Georgia','Regular',name=name)
 e.setAnchor('CENTER_POINT');e.elementPositionX=x;e.elementPositionY=y
 c=e.getDefinition('V3');c.graphic.symbol.symbol.symbol.symbolLayers[0].color.values=[*col,100];e.setDefinition(c)
label('Title','K I N T S U G I',297,398,57)
label('Subtitle','I C E L A N D',297,378,19)
box('Divider',281,387,32,.35,gold)
box('Gold key',33,22,13,.55,gold)
label('Legend','Faults and fissures',68,22,12)
box('Scale 50 km',515,22,50000/1080,.5,ink)
for x in [515,515+50000/1080]:box('Tick',x,22,.35,2,ink)
label('Scale','50 km',538,27,11)
label('Credit','Cartography   ·   Melanie van Enter',297,18,12)
label('Sources','Adapted from Náttúrufræðistofnun   ·   IS 50V and J600V   ·   CC BY 4.0     /     Copernicus DEM GLO-90',297,12,9)
label('DEM licence','produced using Copernicus WorldDEM-90 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved',297,7,8)
dest=str(r/'arcgis/Kintsugi.aprx')
proj.saveACopy(dest)
print('broken',proj.listBrokenDataSources(),flush=True)
layout.exportToPNG(str(r/'output/Kintsugi_Preview.png'),resolution=75)

