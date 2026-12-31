read("reverse-mod9.gp");
print(["disc support",factor(abs(norm(poldisc(cp))))]);print(["th denom",idealval(T,th,idealprimedec(T,3)[1]),factor(denominator(lift(th)))]);print(["D support",apply(v->[v[1].p,v[1].f,v[2]],Vec(idealfactor(T,D9)~))]);
