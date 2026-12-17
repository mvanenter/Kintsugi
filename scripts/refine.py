import arcpy as a
from pathlib import Path
r=Path.cwd()
p=a.mp.ArcGISProject(str(r/'arcgis/Kintsugi.aprx'))
t=p.listLayouts()[0];mf=t.listElements('MAPFRAME_ELEMENT')[0];m=mf.map
mf.camera.scale=1160000;mf.camera.Y=317000
for l in m.listLayers():
 if l.isRasterLayer:
  orig=l;l.visible=False
 elif l.name=='Ice':l.transparency=37
 elif l.name in ['Faults','Fissures','Eruptive']:
  c=l.getDefinition('V3')
  for stroke,v,w in zip(c.renderer.symbol.symbol.symbolLayers,[[255,224,129],[236,177,47],[117,77,19]],[.22,.78,1.04]):
   stroke.color.values=v+[100];stroke.width=w*(1 if l.name=='Faults' else .78)
  l.setDefinition(c)
for name in ['Washi','Ceramic']:
 l=m.addDataFromPath(str(r/'styles'/(name+'.tif')))
 m.moveLayer(orig,l,'AFTER')
 c=l.getDefinition('V3');c.colorizer=orig.getDefinition('V3').colorizer;l.setDefinition(c)
for e in t.listElements():
 n=e.name
 if n in ('Title','Subtitle'):
  e.textSize=65 if n=='Title' else 18
  e.text=('  '.join('KINTSUGI') if n=='Title' else '  '.join('ICELAND'))
  e.elementPositionX=297;e.elementPositionY=400 if n=='Title' else 378
  c=e.getDefinition('V3');c.graphic.symbol.symbol.symbol.symbolLayers[0].color.values=([43,43,43] if n=='Title' else [84,75,60])+[100];e.setDefinition(c)
 if n=='Divider':e.visible=False
 if n in ('Legend','Gold key'):e.elementPositionX+=95
 if n=='Scale 50 km':e.elementWidth=50000/1160
 if n.startswith('Tick') and e.elementPositionX>530:e.elementPositionX=515+50000/1160
 if n=='Scale':e.elementPositionX=515+25000/1160
assert not p.listBrokenDataSources()
print([(l.name,l.visible) for l in m.listLayers()],flush=True)
p.saveACopy(str(r/'arcgis/Kintsugi_Washi.aprx'))
t.exportToPNG(str(r/'output/Kintsugi_Washi_Preview.png'),resolution=90)

