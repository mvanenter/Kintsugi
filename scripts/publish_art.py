import arcpy as a
from pathlib import Path
r=Path.cwd();o=r/'output/v1.0.0';o.mkdir(exist_ok=True,parents=True)
src=str(r/'arcgis/Kintsugi_Washi_Refined.aprx')
p=a.mp.ArcGISProject(src)
assert not p.listBrokenDataSources()
t=p.listLayouts()[0];f=t.listElements('MAPFRAME_ELEMENT')[0]
print(t.pageWidth,t.pageHeight,f.camera.scale,f.camera.heading,f.map.spatialReference.factoryCode,flush=True)
for e in t.listElements():
 print(e.name,e.elementPositionX,e.elementPositionY,e.elementWidth,e.elementHeight,flush=True)
for e in t.listElements('TEXT_ELEMENT'):assert not e.isOverflowing
for ext in ['png','pdf','tif']:
 path=o/('Kintsugi_A2.'+ext)
 if path.exists():continue
 if ext=='pdf':t.exportToPDF(str(path),resolution=300,image_quality='BEST',image_compression='DEFLATE',embed_fonts=True,output_as_image=False,layers_attributes='NONE')
 if ext=='png':t.exportToPNG(str(path),resolution=300)
 if ext=='tif':t.exportToTIFF(str(path),resolution=300,tiff_compression='LZW')
 print(path,flush=True)
from PIL import Image
im=Image.open(o/'Kintsugi_A2.png').convert('RGB')
for n,w in [('Web',2400),('LinkedIn',1600)]:
 im.resize((w,round(w*im.height/im.width)),Image.Resampling.LANCZOS).save(o/('Kintsugi_'+n+'.png'),optimize=True)
print('packaging',flush=True)
a.management.PackageProject(src,str(o/'Kintsugi.ppkx'),'EXTERNAL',summary='KINTSUGI - Iceland by Melanie van Enter',tags='Iceland, geology, cartography',additional_files=[str(r/'docs/sources.md')],include_toolboxes='NO_TOOLBOXES',include_history_items='NO_HISTORY_ITEMS')
