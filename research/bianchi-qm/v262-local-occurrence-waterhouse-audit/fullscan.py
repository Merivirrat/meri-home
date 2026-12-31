import ast,json,math,urllib.request,hashlib,time,concurrent.futures,sys
from pathlib import Path
sha='73d00de01edf963b8ed144f0ac8a9f9460155a96'
allfiles=json.loads(Path('full.json').read_text())
allfiles.sort(key=lambda a:-a['size'])
N=int(sys.argv[1]) if len(sys.argv)>1 else len(allfiles)
def primes(n):
 mask=[True]*(n+1);mask[0]=mask[1]=False
 for p in range(2,math.isqrt(n)+1):
  if mask[p]:mask[p*p:n+1:p]=[False]*((n-p*p)//p+1)
 return [i for i,v in enumerate(mask) if v]
P=primes(500000)
def norms(D,n):
 a=[]
 for p in P:
  if D%p==0:typ=0
  elif p==2:typ=1 if (-D)%8 in (1,7) else -1
  else:typ=1 if pow((-D)%p,(p-1)//2,p)==1 else -1
  if typ==0:a.append((p,p,0))
  elif typ==1:a.extend([(p,p,1),(p,p,1)])
  else:a.append((p*p,p,2))
  if len(a)>=n and p>=sorted(a)[n-1][0]:break
 assert len(a)>=n and p>=sorted(a)[n-1][0], (D,n,p)
 return sorted(a)[:n]
def scan(entry):
 p=entry['path'];dest=Path('cache')/p.split('/')[-1]
 for retry in range(3):
  try:
   if dest.exists():raw=dest.read_bytes()
   else:
    url='https://raw.githubusercontent.com/JohnCremona/bianchi-data/'+sha+'/'+p
    raw=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Meri-Bianchi-audit'}),timeout=60).read()
   assert len(raw)==entry['size'] and hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\x00'+raw).hexdigest()==entry['sha']
   if not dest.exists():dest.write_bytes(raw)
   break
  except Exception as e:
   if retry==2:return {"path":p,"error":str(e)}
   time.sleep(0.5)
 rec=[];bad=[];m=None
 for ln,s in enumerate(raw.decode().splitlines(),1):
  w=s.split()
  if len(w)<10 or ' x ' not in s:continue
  try:
   a=ast.literal_eval(s.rsplit(' x ',1)[1])
   if not isinstance(a,list) or not all(type(x)==int for x in a) or w[4]!='2':continue
   D=int(w[0].split('.')[2]);norm=int(w[1].split('.')[0])
   bc,cm=w[5:7]
  except (ValueError,SyntaxError,IndexError):continue
  nn=norms(D,len(a)) if m is None or m[0]!=D or len(m[1])<len(a) else m[1][:len(a)]
  m=(D,nn)
  if len(nn)!=len(a):raise RuntimeError((D,len(a)))
  label=w[0]+'-'+w[1]+'-'+w[2]
  rec.append((label,bc,cm,len(a)))
  for i,((q,p,f),tr) in enumerate(zip(nn,a),1):
   if f!=2 or p==2 or norm%p==0 or abs(tr)>2*p:continue
   if tr==0 and p%4==1 or abs(tr)==p and p%3==1:
    bad.append((label,bc,cm,p,q,tr,i,ln,entry['sha']))
 return {'path':entry['path'],'sha':entry['sha'],'rows':len(rec),'genuine':sum(r[1]=='0' and r[2]=='0' for r in rec),'bad':bad}
Path('cache').mkdir(exist_ok=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
 out=list(ex.map(scan,allfiles[:N]))
Path(f'result-{N}.json').write_text(json.dumps(out,indent=2))
bad=[r for e in out for r in e.get('bad',[])]
print('files',len(out),'failures',sum('error' in e for e in out),'rational rows',sum(e.get('rows',0) for e in out),'genuine',sum(e.get('genuine',0) for e in out),'forbidden',len(bad),'labels',len({r[0] for r in bad}))
for r in bad[:50]:print(r)
