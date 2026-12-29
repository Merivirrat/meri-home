"""Exact degree-six arithmetic for v104 field templates.
Uses SymPy only. No global embedding or real-number calculations.
"""
import sympy as S, json, pathlib
HERE=pathlib.Path(__file__).resolve().parent
RAD=HERE.parent/'v103-exact-degree36-field'/'radicands.json'
if not RAD.exists():RAD=HERE.parent/'bianchi-v103'/'radicands.json'
T,x=S.symbols('T x')
P=T**6+2*T**5+T**4-188*T**3-169*T**2+190*T+9311
r=S.CRootOf(P,0);L=S.QQ.algebraic_field(r);t=L.from_sympy(r)
a=(t**3+t**2+t-89)/(2*t+10)
def ev(v,y):
    o=L.zero
    for k in v.to_list():o=o*y+L(k)
    return o
def asc(v):return [str(c) for c in ([L.dom.zero]*(6-len(v.to_list()))+list(v.to_list()))[::-1]]
f=S.Poly.from_list([L(c) for c in S.Poly(P,T).all_coeffs()],x,domain=L)
factors=f.factor_list()[1]
roots=[-p.monic().rep.to_list()[1] for p,m in factors if p.degree()==1]
roots=[v for v in roots if ev(a,v)==a]
assert len(roots)==3
g=next(v for v in roots if v!=t)
g2=ev(g,g)
assert g2!=g and g2!=t and ev(g,g2)==t
print("sigma(t) ascending",asc(g),flush=True)
print("sigma²(t) ascending",asc(g2),flush=True)
rows=json.loads(RAD.read_text())
def from_asc(cs):
    o=L.zero
    for k in reversed(cs):o=o*t+L(S.Rational(k))
    return o
ds=[from_asc(row['disc_ascending']) for row in rows]
perm=[ds.index(ev(d,g)) for d in ds]
assert set(perm)=={0,1,2} and all(i!=j for i,j in enumerate(perm))
print("discriminant perm (0-based)",perm,flush=True)
d=ds[0]*ds[1]*ds[2];q=S.Poly.from_list([L.one,L.zero,-d],x,domain=L)
ff=q.factor_list()[1];assert len(ff)==2 and all(v.degree()==1 for v,m in ff)
z=-ff[0][0].monic().rep.to_list()[1]
assert z*z==d and ev(z,g)==z
print("sqrt product ascending",asc(z),flush=True)
# Since z fixed by sigma, its expression p+q*a exists uniquely.
A=S.Matrix([S.Rational(c) for c in asc(a)]);Z=S.Matrix([S.Rational(c) for c in asc(z)])
unit=S.Matrix([1,0,0,0,0,0])
coeff=S.Matrix.hstack(unit,A).gauss_jordan_solve(Z)[0]
print("sqrt product in K",list(map(str,coeff)),flush=True)
p,q=coeff
norm=S.expand(p*p+p*q+5*q*q) # a(1-a)=5
print("s for m=d_i(T)d_j(U) is rational up to sign",norm,flush=True)
assert norm>0
result={'P':str(P),'a_asc':asc(a),'sigma_asc':asc(g),'sigma2_asc':asc(g2),'disc_cycle_zero_based':perm,'square_root_L_asc':asc(z),'square_root_L_in_K':[str(p),str(q)],'s_all_pairings':str(norm)}
(HERE/'field_templates.json').write_text(json.dumps(result,indent=2)+'\n')
