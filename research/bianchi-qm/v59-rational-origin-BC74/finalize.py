import pathlib,subprocess,json,re,sys,collections
P=pathlib.Path('.');certs=[]
for f in sorted((P/'principal-local').glob('*.rows')):
 m=re.fullmatch(r'(.*)-(1000003|1000033)\.rows',f.name)
 if not m:continue
 lab,p=m.groups()
 try:r=json.loads(subprocess.check_output([sys.executable,'verify-restricted.py',str(f)],text=True,stderr=subprocess.DEVNULL));r.update(label=lab,method="projected")
 except subprocess.CalledProcessError:continue
 certs.append(r)
# Four earlier full-matrix controls are in adjacent temporary directory.
# Their reproducibility program also writes principal-full-local within this folder.
for f in sorted(list(pathlib.Path('..').glob('bc-principal-extra-*-matrices-p?.txt'))+list((P/'principal-full-local').glob('*.rows'))):
 if f.suffix=='.txt':
  lab,p=re.fullmatch(r'bc-principal-extra-(.*)-matrices-p([12])\.txt',f.name).groups();p='1000003' if p=='1' else '1000033'
 else:
  lab,p=re.fullmatch(r'(.*)-(1000003|1000033)\.rows',f.name).groups()
 try:r=json.loads(subprocess.check_output([sys.executable,'verify-rank.py',str(f),p],text=True,stderr=subprocess.DEVNULL));r.update(label=lab,method="full")
 except subprocess.CalledProcessError:continue
 if not any(q['label']==lab and q['prime']==int(p) for q in certs):certs.append(r)
certs.sort(key=lambda r:(r['label'],r['prime']))
(P/'rank-certificates.json').write_text(json.dumps(certs,indent=2)+'\n')
ranked=collections.defaultdict(list)
for r in certs:ranked[r['label']].append(r['prime'])
models=json.load(open('models.json'));R={m['label']:m for m in models}
strict_s3={}
for l in open('s3.log'):
 m=re.fullmatch(r'S3RESULT (\S+) (\d+)/(\d+)\n',l)
 if m:
  label,rank,d=m.groups();assert rank==d;strict_s3[label]=int(d)
strict_livne={}
for l in open('livne.log'):
 m=re.match(r'LIVNERESULT (\S+) (\d+)/(\d+) Q2=',l)
 if m:
  label,rank,d=m.groups()
  if rank==d:strict_livne[label]=int(d)
groupcheck={re.match(r'GROUPCHECK (\S+) rank (\d+)/(\d+) good (\d+)',l).group(1) for l in open('principal-groupcheck.log') if l.startswith('GROUPCHECK')}
assert len(groupcheck)==44
out=[]
for lab,m in R.items():
 if lab in strict_s3:row=dict(label=lab,method='ordinary-S3',kernel_rank=strict_s3[lab])
 elif lab in strict_livne:row=dict(label=lab,method='ordinary-Livne',noncubic_rank=strict_livne[lab])
 else:
  assert lab in groupcheck
  reps=[x for x in ranked if x.rsplit('-',1)[0]==lab.rsplit('-',1)[0]]
  if reps:
   assert len(reps)==1;row=dict(label=lab,method='principal-outer-space',representative=reps[0],test_primes=ranked[reps[0]])
  else:row=dict(label=lab,method='candidate-only',reason='exact modular elliptic model and all stored good signed traces, but global label comparison incomplete')
 out.append(row)
summ=dict(collections.Counter(r['method'] for r in out))
assert len(out)==74 and len(strict_s3)==26 and len(strict_livne)==4
(P/'status.json').write_text(json.dumps(dict(summary=summ,labels=out),indent=2)+'\n')
print(summ)
for r in certs:
 print(r['label'],r['prime'],r['method'],[(x['size'],x['kernel']) for x in r.get('stages',[])] or r.get('ranks'))
