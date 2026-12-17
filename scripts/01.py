import requests,concurrent.futures,pathlib,zipfile
def get(t):
 i,c,f=t
 u=f'https://atlas.lmi.is/heikir/d/1/s/{i}/c/{c}/f/{f}'
 r=requests.get(u,timeout=90);print(i,r.json()['url'],flush=True)
 p=pathlib.Path(f'data/raw/{i}.zip')
 if p.exists():return
 url='https://atlas.lmi.is'+r.json()['url']
 s=requests.get(url,stream=True,timeout=150);s.raise_for_status()
 print(i,s.headers.get('Content-Length'),flush=True)
 if i==22 and int(s.headers.get('Content-Length',0))>450000000:return
 with p.with_suffix('.part').open('wb') as o:
  for b in s.iter_content(262144):o.write(b)
 with zipfile.ZipFile(p.with_suffix('.part')) as z:print(i,z.namelist()[:10],flush=True)
 p.with_suffix('.part').replace(p)
with concurrent.futures.ThreadPoolExecutor(4) as ex:list(ex.map(get,[(71,5325,6),(7,8088,1),(2,8088,1)]))
