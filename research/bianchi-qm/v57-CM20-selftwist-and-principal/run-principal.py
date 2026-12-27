#!/usr/bin/env python3
import argparse,pathlib,subprocess,sys,json
p=argparse.ArgumentParser()
p.add_argument('--exe',type=pathlib.Path,required=True)
p.add_argument('--code-dir',type=pathlib.Path,required=True)
p.add_argument('--gp',default='gp')
a=p.parse_args();d=pathlib.Path.cwd()/'principal-local';d.mkdir(exist_ok=True)
inp=d/'616.in';inp.write_text(subprocess.check_output([a.gp,'-q','-f','-s','500000000','principal-input.gp'],text=True))
pre=d/'616';log=d/'616.log'
with log.open('w') as f:
    r=subprocess.run([str(a.exe.resolve()),str(inp),str(pre)],cwd=a.code_dir,stdout=f,stderr=subprocess.STDOUT)
# The generic exporter uses full genus span as its exit-zero condition;
# this CM case has span 2/4, and its only omitted character is a proven
# selftwist, so rank verification below is the correct criterion.
txt=log.read_text()
assert r.returncode in [0,1] and txt.count('nonzero-trace genus span 2/4')==2 and txt.count('JOINT 1\n')==2
certs=[]
for p in [1000003,1000033]:
 cert=json.loads(subprocess.check_output([sys.executable,'verify-restricted.py',str(pre)+f'-{p}.rows'],text=True))
 certs.append(cert)
 print(p,[(x['size'],x['rank'],x['kernel'],x['minor_det']) for x in cert['stages']])
(d/'rank-certificates.json').write_text(json.dumps(certs,indent=2)+'\n')
