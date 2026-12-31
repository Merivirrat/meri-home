import sympy as s
A,B,k,X=s.symbols('A B k X')
f=X**3+A*X+B;Fk=f.subs(X,k)
Q=(k*k-A-2*k*X-2*X**2)/9
P=s.expand(s.resultant(f,9*Q,X))
print('P6=Norm(9Q)',P)
n=(A-k**2)**2-8*k*B
# x(2P)=n/(4f(k))
assert s.expand(n**3+16*A*n*Fk**2+64*B*Fk**3-P**2)==0
print('PASS duplication y^2 numerator P6²')
print('P6 mod f(k):',s.rem(P,Fk,k).factor())
# use discriminant Δ for root separation
print('res(f,P6)=',s.factor(s.resultant(Fk,P,k)))
# discriminant of P6 over k
print('disc(P6)=',s.factor(s.discriminant(P,k)))
