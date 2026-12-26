import os,time,json,subprocess,datetime,sys
from pathlib import Path
from fl_mcp.bridge import Bridge
B=Bridge(os.getenv('FL_MCP_PORT','BUHO_FL_CONNECT'))
c=B.call
def status():return c({'o':'status'})
def batch(q):
 return sum([c({'o':'call','c':q[j:j+32]}) for j in range(0,len(q),32)],[])
def read(k):
 s=0; rows=[]
 while s is not None:
  a=c(dict(o='list',k=k,s=s,n=12,a=1))
  rows.extend(dict(zip(a['cols'],r)) for r in a['rows']);s=a['next']
 return rows
def title():
 raw=subprocess.check_output(['powershell','-NoProfile','-Command','[Console]::OutputEncoding=[Text.Encoding]::UTF8; (Get-Process FL64 | Where-Object MainWindowTitle).MainWindowTitle'],encoding='utf-8-sig').strip()
 if not raw or len(raw.splitlines())!=1:raise RuntimeError('Abrí una sola instancia de FL Studio.')
 return raw.split(' - FL Studio')[0]
d={'project':title(),'status':status(),'rack':read('channels'),'tracks':read('mixer')}
ids=[t['i'] for t in d['tracks']]
assert ids==list(range(batch([['mixer.trackCount']])[0]-1))
for t in d['tracks']:
 i=t['i']
 t['db'],t['enabled'],t['fxEnabled'],*slots=batch([['mixer.getTrackVolume',i,1],['mixer.isTrackEnabled',i],['mixer.isTrackSlotsEnabled',i]]+[['plugins.isValid',i,j] for j in range(10)])
 js=[j for j,v in enumerate(slots) if v]
 t['plugins']=list(zip(js,batch([['plugins.getPluginName',i,j] for j in js])))
 dest=[j for j,on in zip(ids,batch([['mixer.getRouteSendActive',i,j] for j in ids])) if on]
 t['routes']=list(zip(dest,batch([['mixer.getRouteToLevel',i,j] for j in dest])))
print('Inventario',len(ids),flush=True)
pre=status()
if pre['rec'] or title()!=d['project']:raise RuntimeError('Grabación activa o cambio de proyecto.')
if not pre['play']:c({'o':'tr','a':'play'})
try:
 d['start']=status();assert d['start']['play']
 d['date']=datetime.datetime.now().astimezone().isoformat(timespec='seconds')
 a=d['frames']=[]
 groups=[ids[i:i+64] for i in range(0,len(ids),64)]
 start=time.perf_counter();k=0
 while (t:=time.perf_counter()-start)<30:
  ix=groups[k%len(groups)];v=c({'o':'peaks','t':ix});end=time.perf_counter()-start
  if end<=30:a.append(dict(t=round(end,6),request=round(t,6),offset=ix[0],**v))
  k+=1
 d['duration']=30;d['end']=status()
finally:
 if not pre['play'] and title()==d['project'] and not status()['rec']:c({'o':'tr','a':'stop'})
B.close()
if title()!=d['project'] or len(a)<len(groups) or any('m' not in f for f in a):raise RuntimeError('Captura incompleta o Master lineal no disponible.')
p=Path(sys.argv[1]);p.mkdir(exist_ok=True,parents=True)
(p/'BUHO_MIX_DATA.json').write_text(json.dumps(d,ensure_ascii=False),encoding='utf8')
print(len(a))
