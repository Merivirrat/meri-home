from pathlib import Path
import os,subprocess,sys
def run(cmd,log):
 r=subprocess.run(cmd,capture_output=True,text=True)
 Path(log).write_text(r.stdout)
 if r.returncode or '  ***   at' in r.stderr or 'skipping file' in r.stderr:
  raise RuntimeError((cmd,r.stderr))
 print(Path(log).name,r.stdout.strip().splitlines()[-1] if r.stdout.strip() else '(ok)')
gp=os.environ.get('GP','gp')
if not Path('raw/68.1002.1.raw').is_file():run([sys.executable,'fetch-source.py']+sys.argv[1:],'fetch.log')
run([sys.executable,'source.py'],'source.log')
run([gp,'-fq','-s','128M','residual.gp'],'residual.log')
from collections import defaultdict
hits=defaultdict(list)
for s in Path('residual.log').read_text().splitlines():
 if s.startswith('RESULT '):
  name,n=s.split()[1],s.split()[-1]
  hits[name].append(int(n))
assert [sum(h) for h in hits.values()]==[1,1,1,1] and all(all(v in (0,1) for v in h) for h in hits.values())
run([os.environ.get('CXX','g++'),'-O3','-std=c++17','multi-invert.cpp','-o','blind'],'compile.log')
run([sys.executable,'models-search.py'],'model-search.log')
run([gp,'-fq','-s','128M','signed.gp'],'signed.log')
assert Path('signed.log').read_text().count('PASS models 1')==5
run([gp,'-fq','-s','128M','isogeny.gp'],'isogeny.log')
run([gp,'-fq','-s','128M','strict.gp'],'strict.log')
assert Path('strict.log').read_text().count('EXACT TRACE QUOTIENT')==4
print('PASS all stages; eight raw eigenpackets by four explicit comparisons and conjugation.')
