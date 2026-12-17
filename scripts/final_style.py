import arcpy as a
from pathlib import Path
r=Path.cwd()
p=a.mp.ArcGISProject(str(r/'arcgis/Kintsugi_Washi.aprx'))
t=p.listLayouts()[0];mf=t.listElements('MAPFRAME_ELEMENT')[0];m=mf.map
assert abs(mf.camera.heading)<.001
for l in m.listLayers():
 if l.name=='Ceramic.tif':base=l;l.visible=False
 if l.name=='Ice':l.visible=False
 if l.name in ['Faults','Fissures','Eruptive']:
  c=l.getDefinition('V3')
  for stroke,v,w in zip(c.renderer.symbol.symbol.symbolLayers,[[255,235,162],[243,181,36],[122,78,15]],[.32,.99,1.24]):
   stroke.color.values=v+[100];stroke.width=w*(1 if l.name=='Faults' else .82)
  l.setDefinition(c)
for name in ['Obsidian','GlacialRelief']:
 l=m.addDataFromPath(str(r/'styles'/(name+'.tif')))
 m.moveLayer(base,l,'AFTER')
 c=l.getDefinition('V3');c.colorizer=base.getDefinition('V3').colorizer;l.setDefinition(c)
e=t.listElements('TEXT_ELEMENT','Title')[0]
e.fontFamilyName='Segoe UI';e.fontStyleName='Light';e.textSize=64
e.text='  '.join('KINTSUGI')
e.elementPositionX=297;e.elementPositionY=400
print(e.fontFamilyName,e.fontStyleName,e.elementWidth)
x=515+25000/1160
for dx,col,name in [(-3.4,[49,53,55],'North west face'),(3.4,[133,132,122],'North east face')]:
 poly=a.Polygon(a.Array([a.Point(x,46),a.Point(x+dx,36),a.Point(x,38.7),a.Point(x,46)]))
 g=p.createGraphicElement(t,poly,None,name)
 c=g.getDefinition('V3')
 for s in c.graphic.symbol.symbol.symbolLayers:
  if hasattr(s,'width'):s.enable=False
  else:s.color.values=col+[100]
 g.setDefinition(c)
e=p.createTextElement(t,a.Point(x,49),'POINT','N',13,'Segoe UI','Regular',name='Grid north')
e.setAnchor('CENTER_POINT');e.elementPositionX=x;e.elementPositionY=49
c=e.getDefinition('V3');c.graphic.symbol.symbol.symbol.symbolLayers[0].color.values=[48,51,53,100];e.setDefinition(c)
dest=str(r/'arcgis/Kintsugi_Washi_Refined.aprx')
p.saveACopy(dest)
q=a.mp.ArcGISProject(dest)
assert not q.listBrokenDataSources()
print([(l.name,l.visible) for l in q.listMaps()[0].listLayers()])
q.listLayouts()[0].exportToPNG(str(r/'output/Kintsugi_Refined_Preview.png'),resolution=90)
