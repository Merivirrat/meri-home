from pathlib import Path
import sympy as s
D=Path('bianchi-mod7-septic-inverse')
x,y,z=s.symbols('x y z')
p=s.sympify((D/'gaussian-septic.txt').read_text().replace('^','**')).subs(y,y+z).expand()
p=s.rem(s.rem(p,y*y+1,y),z*z+7,z).expand()
(D/'gaussian-line7.gp').write_text("P7="+str(p).replace("**","^")+";\n")
