import hashlib,re, subprocess
from pathlib import Path
root=Path('/tmp/bianchi-source-pinned-v445')
commit='73d00de01edf963b8ed144f0ac8a9f9460155a96'
assert subprocess.check_output(['git','-C',str(root),'rev-parse','HEAD'],text=True).strip()==commit
by={}
for l in Path('bianchi-fake-rational-dim/inverse/twists.log').read_text().splitlines():
 m=re.match(r'HIT (\S+) j (\S+) d (.*?) model (\[.*\])$',l)
 if m:by[m[1]]=(m[2],m[3],m[4])
out=[]
for d in [622,574,382,334,142]:
 D=4*d; f=next(root.glob(f'newforms/newforms.{d}.*')); dimfiles=list(root.glob(f'dims/dimtabnew.{d}.*'))
 defs=[]
 for F in [f]+dimfiles:
  rel=str(F.relative_to(root)); h=subprocess.check_output(['git','-C',str(root),'rev-parse',f'{commit}:{rel}'],text=True).strip();b=F.read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h
  print(rel,h)
  if F!=f:
   for l in F.read_text().splitlines():
    w=l.split()
    if len(w)==5 and w[2]=='9.1': assert w[:2]==[str(d),'2'];defs.append(int(w[4]))
 rows=[l.split() for l in f.read_text().splitlines() if l.split()[1]=='9.1']
 assert len(set(defs))==1 and defs[0]==len(rows) and all(w[-2]=='x' and w[0]==f'2.0.{D}.1' for w in rows)
 vectors=[eval(w[-1],{"__builtins__":{}},{}) for w in rows]
 assert len({tuple(v[:min(map(len,vectors))]) for v in vectors})==len(rows)
 labs=['-'.join(w[:3]) for w in rows]
 target=[]
 for i,lab in enumerate(labs):
  if lab in by:
   assert rows[i][5]=='-1' and rows[i][6]=='0';j,t,E=by[lab]
   target.append(f'[{i+1},{j},{t},{E}]')
 print('field D',D,'dimension',defs[0],'rational rows',labs,'targets',len(target))
 out.append(f'[{D},[{",".join(chr(34)+lab+chr(34) for lab in labs)}],[{",".join(str(v) for v in vectors)}],[{",".join(target)}]]')
Path('/tmp/v448-dim-input.gp').write_text('DATA=['+','.join(out)+'];\n')
