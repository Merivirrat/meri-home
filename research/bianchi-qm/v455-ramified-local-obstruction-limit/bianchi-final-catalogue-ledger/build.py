from pathlib import Path
import ast,json,re,hashlib,collections
PUBLIC={'bianchi-source-schur-catalogue/steinberg.log': 'bianchi-source-schur-catalogue/steinberg.log', 'bianchi-intrinsic-schur-all-ray/ray.log': 'bianchi-intrinsic-schur-all-ray/ray.log', 'bianchi-source-all-catalogue/sieve.log': 'bianchi-source-all-catalogue/sieve.log', 'bianchi-source-schur-at-p/scan.log': 'v449-coefficient-place-ordinary-Schur/scan.log', 'bianchi-schur-native-six/verify.log': 'v450-native-genuine-Schur-and-carriers/native-six/verify.log', 'bianchi-schur-native-D111/verify.log': 'v451-native-extra-zero-gcd-effective-inert/D111/verify.log', 'bianchi-schur-native-atp-sixteen/verify.log': 'v452-effective-projective-descent-higher-rank-Schur/atp-sixteen/verify.log', 'bianchi-zero-gcd-extra/verify.log': 'v451-native-extra-zero-gcd-effective-inert/bianchi-zero-gcd-extra/verify.log', 'bianchi-schur-native-zero-ten/verify.log': 'v451-native-extra-zero-gcd-effective-inert/zero-ten/verify.log', 'bianchi-schur-native-D51672/verify.log': 'v453-polynomial-descent-induction-sharp-Schur/D51672/verify.log', 'bianchi-publish-v454/bianchi-zero-gcd-QM/verify.log': 'v454-crystalline-residue-inertia-zero-gcd/bianchi-zero-gcd-QM/verify.log'}
BASE=Path(__file__).resolve().parents[2]
def rd(p):
 f=BASE/PUBLIC[p]
 if not f.exists(): f=Path(p)
 return f.read_text().splitlines()
def leading(p,rx):
 return {m[1] for l in rd(p) if (m:=re.match(rx,l))}
L=r'2[.]0[.]\d+[.]1-\d+[.]\d+-[a-z]+'
B={}
for l in rd('bianchi-source-schur-catalogue/steinberg.log'):
 if l.startswith('remaining '):
  for lab,old,new,*_ in ast.literal_eval(l[10:]):
   if len(new)==2:B[lab]=new
assert len(B)==65
R=dict(json.loads(l) for l in rd('bianchi-intrinsic-schur-all-ray/ray.log') if l.startswith('["'))
assert len(R)==88 and sum(len(v)==2 for v in R.values())==36
assert not B.keys()&R.keys()
Z={json.loads(l)[0] for l in rd('bianchi-source-all-catalogue/sieve.log') if l.startswith('["') and json.loads(l)[4] is None}
assert len(Z)==68 and not Z&(B.keys()|R.keys())
A=leading('bianchi-source-schur-at-p/scan.log',r'('+L+r') .* -> \[\]')
assert len(A)==42
S=leading('bianchi-schur-native-six/verify.log',r'('+L+r') column')
D111=leading('bianchi-schur-native-D111/verify.log',r'('+L+r') column')
V452=leading('bianchi-schur-native-atp-sixteen/verify.log',r'CLOSED ('+L+r') p')
assert len(S)==6 and len(D111)==8 and len(V452)==16
assert len(A&S)==4 and V452<=A
C=A-S-V452
assert len(C)==22
assert (S|D111|V452)<=(R.keys()-B.keys())
ZZ={}
for path,count in [('bianchi-zero-gcd-extra/verify.log',22),('bianchi-schur-native-zero-ten/verify.log',10),('bianchi-schur-native-D51672/verify.log',12)]:
 labs=leading(path,r'('+L+r') .* remainder \[\]$')|leading(path,r'('+L+r') .* remaining \[\]$')
 assert len(labs)==count,(path,len(labs))
 for lab in labs: assert lab in Z and lab not in ZZ; ZZ[lab]=[]
for l in rd('bianchi-publish-v454/bianchi-zero-gcd-QM/verify.log'):
 m=re.match('('+L+r') .* remaining (\[.*?\])$',l)
 if m:
  lab=m[1];assert lab in Z and lab not in ZZ;ZZ[lab]=ast.literal_eval(m[2])
assert len(ZZ)==58 and sum(bool(v) for v in ZZ.values())==10
P={**B,**{k:v for k,v in R.items() if len(v)==2},**{k:v for k,v in ZZ.items() if v}}
assert len(P)==111
U=Z-ZZ.keys();assert len(U)==10
# Rows outside the union of these buckets are unconditionally split.
assert not (P.keys()&C or P.keys()&U or C&U)
unconditional=232483-len(P)-len(U)-len(C)
assert unconditional==232340
print('unconditional all-p split',unconditional,'preprint-only split',len(C),'nonempty pair',len(P),'zero-gcd unresolved',len(U))
for lab in sorted(C):print(lab,'PREPRINT_ONLY',R[lab])
for lab in sorted(P):print(lab,'FINITE_PAIR',P[lab])
for lab in sorted(U):print(lab,'ZERO_GCD')
# Historical provenance is separate from the source-only arithmetic.
# v78 exact proof outcomes; the JSON contains only the relevant metadata.
prior={}
for x in json.loads((Path(__file__).parent/'prior-v78.json').read_text()):
 assert x['status']=='strict'
 m=re.match(r'QM(\d+):',x['comparison']); assert m
 prior[x['label']]=(int(m[1]),x['release'])
def add(D,spec,disc,ref):
 for lev,tags in spec:
  for tag in tags:
   lab=f'2.0.{D}.1-{lev}-{tag}'
   assert lab not in prior
   prior[lab]=(disc,ref)
# v13 paper.tex table of labels; v34 and v38 README list exact models.
add(183,[('9.1','ab'),('16.1','ab'),('16.5','ab')],15,'v13')
add(1731,[('9.1','ab')],6,'v13')
add(932,[('64.1','ac')],14,'v13')
add(228,[('81.1','abef')],10,'v34')
add(408,[('81.1','abde')],10,'v38')
add(356,[('9.1','ab'),('9.3','ab')],26,'v65')
add(1259,[('9.1','a'),('9.3','a')],26,'v66')
add(2315,[('9.1','ab'),('9.3','ab')],38,'v72')
assert len(prior)==52
assert len(prior.keys()&P.keys())==46 and len(prior.keys()&U)==6
for lab,v in prior.items():
 if lab in P:assert v[0]==P[lab][0]*P[lab][1]
 else: assert lab in U
print('prior project strict additional finite pair controls',len(prior.keys()&P.keys()))
print('prior project QM solutions among zero-gcd unresolved source-only',len(prior.keys()&U))
for lab in sorted(prior): print(lab,'PRIOR_GEOMETRY',*prior[lab])
# 37 class-number-one controls with strict earlier project realization;
# the remaining 28 are the previously recognized CDPSV nonelliptic
# source labels, whose independent geometric proof is NOT inferred here.
basegeom={x['label']:(x['QM'],'v81') for x in json.loads((Path(__file__).parent/'prior-v81.json').read_text())}
for lev in ['1849.1','1849.3']:basegeom[f'2.0.19.1-{lev}-a']=(6,'v36')
assert len(basegeom)==37 and basegeom.keys()<=B.keys() and not basegeom.keys()&prior.keys()
for lab,(disc,ref) in sorted(basegeom.items()):
 assert disc==B[lab][0]*B[lab][1]
 print(lab,'PRIOR_GEOMETRY',disc,ref)
assert len(set(P)-set(prior)-set(basegeom))==28
for lab in sorted(set(P)-set(prior)-set(basegeom)):
 print(lab,'RECOGNIZED_CDPSV_CONTROL_NOT_NEW_PROOF',P[lab])
print('finite pair with strict prior project geometry',len(basegeom)+len(prior.keys()&P.keys()),'recognized CDPSV control only',28)
print('zero-gcd rows with strict prior project geometry',len(prior.keys()&U),'zero-gcd rows without proof in this ledger',len(U-prior.keys()))
