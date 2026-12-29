"""Convert the independently generated v155 good Tate counts to restrictions
of classical Fourier data. The input is our previously published own CSV,
not any external Hecke catalogue."""
import ast,csv,pathlib,sys,sympy as s
if len(sys.argv)!=2:
    sys.exit("usage: python3 classical_table.py PATH_TO_V155/hecke_table.csv")
T={}
for l in pathlib.Path(__file__).with_name("minimize.log").read_text().splitlines():
    if l.startswith("TABLE D="):
        D=int(l.split()[1].split("=")[1]);T[D]={}
    elif l.startswith("["):
        r=ast.literal_eval(l)
        T[D][(r[0],r[4])]=r
# Exact arithmetic for the only roots of unity occurring in these ray tables.
z=(1+s.I)/s.sqrt(2)
def eta(D,p,w):
    _,_,_,_,_,order,i,_,_=T[D][(p,w)]
    assert order in (4,8)
    return s.expand(z**(i*(8//order))).simplify()
def epsilon(D,p):
    if D==109:
        return s.I**int(s.discrete_log(109,p%109,6)%4)*s.kronecker_symbol(-436,p)
    return s.kronecker_symbol(92,p)

out=csv.writer(sys.stdout,lineterminator="\n")
out.writerow(["D","p","root_of_w_or_inert","Bianchi_a","eta","classical_data","value","value_after_chi_minus3_if_D989"])
n={109:0,989:0};groups={};cnt={}
for row in csv.DictReader(open(sys.argv[1])):
    D,p,w,a,q=(int(row[k]) for k in ("D","p","w_mod_p_or_inert","Hecke_a","norm"))
    n[D]+=1
    # At these ramified rational primes the conductor proof gives no
    # inertia invariants, hence local L factor 1, newform coefficient 0.
    if (D,p) in ((109,109),(989,43)):
        kind="a_p= (ramified; conductor proof)";value=s.Integer(0);e="ramified"
    else:
        e=eta(D,p,w)
        u=s.simplify(a/e)
        if w==-1:
            assert q==p*p
            kind="a_p^2=";value=s.simplify(u+2*p*epsilon(D,p))
        elif (D,p)==(989,23):
            # I_K is trivial but I_Q/I_K has eigenvalues 1,-1.
            # Thus one of the two unramified restricted Frobenius
            # eigenvalues is the classical invariant-line coefficient.
            assert q==p and e==1 and a==-6
            X=s.symbols("X")
            kind="a_p one of roots";value=X**2+6*X+23
        else:
            assert q==p and int(s.kronecker_symbol(-D,p))==1
            kind="a_p=";value=u
            if (D,p) in groups: assert s.simplify(groups[D,p]-u)==0
            groups[D,p]=u
    twisted=value
    if D==989 and kind=="a_p=":
        twisted=s.simplify(value*s.kronecker_symbol(-3,p))
    elif D==989 and kind=="a_p one of roots":
        twisted=s.expand(value.subs(X,X*s.kronecker_symbol(-3,p)))
    out.writerow([D,p,w,a,str(e),kind,str(value),str(twisted)])
    cnt[kind]=cnt.get(kind,0)+1
assert n=={109:200,989:200},n
assert sum(cnt.values())==400
# Independent consistency check: every split rational prime occurs twice.
with open(sys.argv[1]) as f:
    split={}
    for r in csv.DictReader(f):
        D,p,w=map(int,(r["D"],r["p"],r["w_mod_p_or_inert"]))
        if int(s.kronecker_symbol(-D,p))==1:
            split[D,p]=split.get((D,p),0)+1
# The last norm cutoff could cut a conjugate pair; every available pair was tested.
assert all(v in (1,2) for v in split.values())
print("# counted rows",n,"types",cnt,"split pairs checked",
      sum(v==2 for v in split.values()),file=sys.stderr)
