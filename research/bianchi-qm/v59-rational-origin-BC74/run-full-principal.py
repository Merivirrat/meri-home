#!/usr/bin/env python3
# Full-matrix alternative used by the four earlier dimension controls.
import argparse,pathlib,subprocess,json,sys
p=argparse.ArgumentParser()
p.add_argument('--exe',type=pathlib.Path,required=True)
p.add_argument('--code-dir',type=pathlib.Path,required=True)
p.add_argument('--gp',default='gp')
a=p.parse_args();here=pathlib.Path.cwd();out=here/'principal-full-local';out.mkdir(exist_ok=True)
inp=subprocess.check_output([a.gp,'-q','-f','-s','500000000','principal-input.gp'],text=True)
labs={'2.0.568.1-9.1-a','2.0.1528.1-9.1-a','2.0.2296.1-9.1-a','2.0.2488.1-9.1-a'}
for g in inp.split('INPUT ')[1:]:
 first,*rows=g.splitlines();lab,d,n,ix,p0,m=first.split()
 if lab not in labs:continue
 for p0 in ['1000003','1000033']:
  local=out/f'{lab}-{p0}.in';mat=out/f'{lab}-{p0}.rows';log=out/f'{lab}-{p0}.log'
  local.write_text(' '.join([d,n,ix,p0,m])+'\n'+'\n'.join(rows)+'\n')
  with log.open('w') as f:subprocess.run([str(a.exe.resolve()),str(local),str(mat)],cwd=a.code_dir,stdout=f,stderr=subprocess.STDOUT,check=True)
  print(lab,p0,subprocess.check_output([sys.executable,'verify-rank.py',str(mat),p0],text=True),flush=True)
