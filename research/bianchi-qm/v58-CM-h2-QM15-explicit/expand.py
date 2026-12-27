import sympy as S
r,x0,x1,y0,y1=S.symbols('r x0 x1 y0 y1')
x=x0+r*x1;y=y0+r*y1
g=2*y*y+(r-1)*x*y+(r-1)*y-2*x**3-(r+3)*x*x-(8*r+6)*x-(14*r+18)
h=S.rem(S.Poly(g,r),S.Poly(r*r-5,r)).as_expr()
U=x0*y0+5*x1*y1;V=x0*y1+x1*y0;H=x0*x0+5*x1*x1;J=2*x0*x1
f0=2*(y0*y0+5*y1*y1)+5*V-U+5*y1-y0-(2*(x0**3+15*x0*x1*x1)+5*J+3*H+40*x1+6*x0+18)
f1=4*y0*y1+U-V+y0-y1-(2*(3*x0*x0*x1+5*x1**3)+H+3*J+8*x0+6*x1+14)
assert S.expand(h-f0-r*f1)==0
print('Both explicit affine equations exact.')
