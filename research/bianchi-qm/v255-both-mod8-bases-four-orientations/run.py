import os,subprocess,sys
from pathlib import Path
gp=os.environ.get('GP','gp')
def call(args,fn=None):
 o=subprocess.run(args,check=True,capture_output=True,text=True)
 if '***' in o.stderr:raise RuntimeError(o.stderr)
 if fn:Path(fn).write_text(o.stdout)
 return o.stdout
def picks(s):return [list(map(int,l.split()[1:])) for l in s.splitlines() if l.startswith('SURVIVOR ') and not l.endswith('INF')]
def gpn(f):return call([gp,'-fq',f+'.gp'],f+'.log')
call([sys.executable,'allowed-projective.py'],'allowed.txt')
call([os.environ.get('CXX','c++'),'-O3','-std=c++17','multi-invert.cpp','-o','blind'])
o=call(['./blind','allowed.txt','120','120'],'small-results.txt')
v=picks(o)[0];Path('first-reference.gp').write_text('FIRST='+str(v)+';\n')
gpn('relative')
for j in range(2):Path('chen'+str(j)+'.txt').write_text('')
gpn('chen-allowed')
o=[call(['./blind','chen'+str(j)+'.txt','256','256'],'opp'+str(j)+'-search.log') for j in range(2)]
S=picks(o[1]);assert S==[[239,29,36]] and not picks(o[0])
Path('opp-survivors.gp').write_text('SURVIVORS='+str(S)+';\n')
gpn('opp-recover');gpn('opp-compare');gpn('opp-obstruction');gpn('opp-norm-audit')
print('PASS complementary base, exact source-only point and two local obstruction methods.')
