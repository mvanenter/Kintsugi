from pathlib import Path
import requests,concurrent.futures
def tile(x):
 y,w=x
 n=f'Copernicus_DSM_COG_30_N{y}_00_W{w:03}_00_DEM'
 p=Path('data/raw/'+n+'.tif')
 if p.exists():return
 for retry in range(4):
  try:
   r=requests.get(f'https://copernicus-dem-90m.s3.amazonaws.com/{n}/{n}.tif',timeout=45)
   print(x,r.status_code,len(r.content),flush=True)
   if r.status_code==404:return
   r.raise_for_status()
   assert r.content[:2]==b'II'
   p.write_bytes(r.content);return
  except Exception as e:print(e)
 raise ValueError(x)
with concurrent.futures.ThreadPoolExecutor(5) as pool:list(pool.map(tile,[(y,w) for y in range(63,68) for w in range(14,26)]))
