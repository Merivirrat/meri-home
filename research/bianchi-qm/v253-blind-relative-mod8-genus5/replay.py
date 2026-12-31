"""Offline replay; to regenerate original inputs first use fetch-source.py.
Run from this directory; builds binary and regenerates text outputs in cwd."""
from pathlib import Path
import os,subprocess,sys,ast
gp=os.environ.get('GP','gp')
def call(args,fn=None):
 o=subprocess.run(args,check=True,capture_output=True,text=True)
 if '***' in o.stderr:raise RuntimeError(o.stderr)
 if fn:Path(fn).write_text(o.stdout)
 return o.stdout
def picks(s):return [list(map(int,l.split()[1:])) for l in s.splitlines() if l.startswith('SURVIVOR ') and not l.endswith('INF')]
def gpn(f):return call([gp,'-fq',f+'.gp'],f+'.log')
call([sys.executable,'difference-module.py'],'difference-module.log')
call([sys.executable,'allowed-projective.py'],'allowed.txt')
call([os.environ.get('CXX','c++'),'-O3','-std=c++17','multi-invert.cpp','-o','blind'])
o=call(['./blind','allowed.txt','120','120'],'small-results.txt')
v=picks(o)[0];Path('first-reference.gp').write_text('FIRST='+str(v)+';\n')
gpn('relative')
for j in range(2):Path('chen'+str(j)+'.txt').write_text('')
gpn('chen-allowed')
o=[call(['./blind','chen'+str(j)+'.txt','32','32'],'chen'+str(j)+'-search.log') for j in range(2)]
S=picks(o[0]);assert S==[[7,7,18]] and not picks(o[1])
Path('chen-survivors.gp').write_text('SURVIVORS='+str(S)+';\n')
gpn('chen-recover');gpn('known-comparison')
print('PASS source-only reference, mod8 enumeration and verification; posthoc exact isomorphism.')
