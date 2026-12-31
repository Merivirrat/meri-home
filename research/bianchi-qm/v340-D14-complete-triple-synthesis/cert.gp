T=-36/25;f=(x+8)^2*(x^3+24*x^2+692*x-5488)-200000*T*x;R=polredabs(f);
Q=x^5+25*x^3-30*x^2-16;ck(v,s)=if(!v,error(s));
ck(polgalois(R)[1]==120&&polisirreducible(R),"unshifted S5");
ck(polgalois(Q)[1]==120&&polisirreducible(Q),"shifted S5");
d1=nfdisc(R);d2=nfdisc(Q);ck(valuation(d1,7)==0&&valuation(d2,7)>0,"distinct ramification at 7");
print("unshifted exceptional x=24/5 reduced quintic ",R," disc factors ",factor(d1));
print("shifted common quintic ",Q," disc factors ",factor(d2));
