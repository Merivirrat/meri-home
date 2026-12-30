from pathlib import Path
import sympy as s, ast
x=s.symbols('x')
rows={}
for l in Path('genus2.tsv').read_text().splitlines()[1:]:
    d,lab,P,Q=l.split('\t');P=s.Poly.from_list(list(map(int,P.split(','))),x);Q=s.Poly.from_list(list(map(int,Q.split(','))),x)
    H=4*P+Q*Q
    assert H.degree() in (5,6) and H.gcd(H.diff()).degree()==0
    rows[int(d),lab]=(H,list(map(int,reversed(H.all_coeffs()))),int(H.discriminant()))
n=0
with open('count-input.txt','w') as o:
    for l in ''.join(p.read_text() for p in sorted(Path('../v220-bianchi-paramodular-occurrence-bridge').glob('spin-euler-part-*'))).splitlines()[1:]:
        d,lab,p,typ,coeff=l.split('\t');d,p=int(d),int(p)
        if (d,lab) not in rows or p>199 or p==2:continue
        H,h,disc=rows[d,lab]
        if disc%p==0 or d%p==0:continue
        h=h[:]
        while h and h[-1]%p==0:h.pop()
        if len(h) not in (6,7):continue
        c=ast.literal_eval(coeff);n+=1
        o.write(f'{d} {lab} {p} {typ} {len(h)-1} '+ ' '.join(map(str,h))+f' {c[1]} {c[2]} {c[3]} {c[4]}\n')
print('rows',n)
