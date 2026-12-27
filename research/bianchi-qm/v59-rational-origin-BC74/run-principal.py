#!/usr/bin/env python3
import argparse,pathlib,subprocess,json,sys
p=argparse.ArgumentParser()
p.add_argument('--exe',type=pathlib.Path,required=True)
p.add_argument('--code-dir',type=pathlib.Path,required=True)
p.add_argument('--gp',default='gp')
p.add_argument('--only',nargs='*')
a=p.parse_args();here=pathlib.Path.cwd();out=here/'principal-local';out.mkdir(exist_ok=True)
inp=subprocess.check_output([a.gp,'-q','-f','-s','500000000','principal-input.gp'],text=True);certs=[]
for g in inp.split('INPUT ')[1:]:
    first,*rows=g.splitlines();lab,d,n,ix,p0,m=first.split();assert len(rows)==int(m)
    if a.only and lab not in a.only:continue
    local=out/f'{lab}.in';prefix=out/lab;log=out/f'{lab}.log'
    local.write_text(' '.join([d,n,ix,p0,m])+'\n'+'\n'.join(rows)+'\n')
    print('Compute',lab,flush=True)
    with log.open('w') as f:
        subprocess.run([str(a.exe.resolve()),str(local),str(prefix)],cwd=a.code_dir,stdout=f,stderr=subprocess.STDOUT,check=True)
    for p0 in ['1000003','1000033']:
        cert=json.loads(subprocess.check_output([sys.executable,'verify-restricted.py',str(prefix)+'-'+p0+'.rows'],text=True))
        cert['label']=lab;certs.append(cert)
        print('rank cert',lab,p0,[(v['size'],v['rank'],v['kernel'],v['minor_det']) for v in cert['stages']],flush=True)
    (out/'rank-certificates.json').write_text(json.dumps(certs,indent=2)+'\n')
