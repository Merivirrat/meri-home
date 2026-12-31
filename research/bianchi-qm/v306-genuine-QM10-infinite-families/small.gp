read("explicit.gp");
Gsmall=subst(G,x,5*x)/125^2;
print(["small sextic",Gsmall]);print(["small discriminant norm",factor(abs(norm(poldisc(Gsmall))))]);
G=Gsmall;
