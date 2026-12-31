"""Generate source rows from the immutable Git blob and the standard HNF prime order.
Usage: python fetch-source.py [local-path-to-newforms.31.1-5120]; default downloads
the original immutable public GitHub blob. Supplies no elliptic equation or assigned trace table.
"""
import sys,re,ast,hashlib,base64,json,urllib.request,subprocess,os,pathlib
blob='e8184ca38685d359c49a0d0cbdd11a3147bdd66e'
commit='73d00de01edf963b8ed144f0ac8a9f9460155a96'
if len(sys.argv)>1: raw=pathlib.Path(sys.argv[1]).read_bytes()
else:
 url='https://raw.githubusercontent.com/JohnCremona/bianchi-data/'+commit+'/newforms/newforms.31.1-5120'
 raw=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Meri-Bianchi-source-replay'}),timeout=60).read()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==blob
field='2.0.31.1'
labels=re.findall(r'\["([^"]+)"',pathlib.Path('fields.gp').read_text())
wanted=set(labels);rows={}
for line in raw.decode().splitlines():
 tok=line.split()
 if len(tok)<4 or tok[0]!=field:continue
 lab=tok[1]+'-'+tok[2]
 if lab not in wanted:continue
 assert lab not in rows;v=ast.literal_eval(line.rsplit(' x ',1)[1]);assert len(v)==100 and all(type(k)==int for k in v);rows[lab]=v
assert set(rows)==wanted and len(wanted)==33
gp=os.environ.get('GP','gp')
prog="K=nfinit(y^2-y+8);P=List();forprime(p=2,1000,for(i=1,#idealprimedec(K,p),v=idealprimedec(K,p)[i];listput(P,[idealnorm(K,v),idealhnf(K,v)[1,2],p,v.f])));print(vecsort(Vec(P),[1,2])[1..100]);"
out=subprocess.run([gp,'-fq'],input=prog+'\n',text=True,capture_output=True,check=True);p=ast.literal_eval(out.stdout.strip())
assert len(p)==100 and p[-1][0]==541
src='PALL='+repr(p)+';\nROWS='+repr([rows[s] for s in labels])+';\nLABS=["'+'","'.join(labels)+'"];\nLEVELS='+repr([int(s.split('.')[0]) for s in labels])+';\n'
pathlib.Path('rows.gp').write_text(src)
print(f'PASS reconstructed {len(labels)} rows of 100 coefficients. Source commit {commit}, verified blob {blob}; normalized prime basis by HNF.')
