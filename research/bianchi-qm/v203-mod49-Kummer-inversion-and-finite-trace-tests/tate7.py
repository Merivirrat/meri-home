import sympy as S
t=S.symbols("t")
b=t*t*(t-1);c=t*(t-1);a1=1-c;a2=-b;a3=-b
r=b;s=b*c;v=S.cancel((3*r*r+2*a2*r-a1*s)/(2*s+a1*r+a3))
A2=S.factor(a2-v*a1+3*r-v*v)
A3=S.factor(a3+r*a1+2*s)
A4=S.factor(-v*a3+2*r*a2-(s+r*v)*a1+3*r*r-2*v*s)
u=S.cancel(A3/A2)
bp=S.factor(-A2/u**2);cp=S.factor(1-(a1+2*v)/u)
tp=S.factor(bp/cp)
assert A4==0
print('slope',v,'A2',A2,'A3',A3,'u',u,'bnew',bp,'cnew',cp,'tnew',tp)
assert S.cancel(tp-(t-1)/t)==0 or S.cancel(tp-1/(1-t))==0
b2=S.expand(a1*a1+4*a2);b4=S.expand(a1*a3);b6=a3*a3;b8=a2*a3*a3
D=S.factor(-b2*b2*b8-8*b4**3-27*b6*b6+9*b2*b4*b6)
c4=S.factor(b2*b2-24*b4)
print('Delta',D,'c4',c4)
assert S.factor(D-t**7*(t-1)**7*(t**3-8*t*t+5*t+1))==0
print('checked degree',S.degree(c4,t),S.degree(D,t),c4.subs(t,0),c4.subs(t,1))
h=(t**3-8*t*t+5*t+1)/(t*(t-1))
tr=t+(t-1)/t-1/(t-1)
assert S.cancel(h-(tr-8))==0
assert S.cancel(c4**3/D-(h*h+13*h+49)*(h*h+5*h+1)**3/h)==0
print('X0 trace and j formulas checked')
