read("cusp.gp");c4=-A0/27;c6=-B0/54;de=c4^3-c6^2;
A=108/de;B=432*c6/de^2;S0=vecsort(Set(concat(Vec(idealfactor(K,A)[,1]),Vec(idealfactor(K,B)[,1]))));II=idealhnf(K,1);for(i=1,#S0,my(p=S0[i],v=min(idealval(K,A,p)\4,idealval(K,B,p)\6));II=idealmul(K,II,idealpow(K,p,v)));C=bnfisprincipal(K,II,1);print(["scale class",C[1]]);
if(C[1]!=[0,0]~,my(p=select(q->bnfisprincipal(K,q,0)==C[1],concat(Vec(idealprimedec(K,2)),Vec(idealprimedec(K,17))))[1]);II=idealmul(K,II,p);C=bnfisprincipal(K,II,1));u=nfbasistoalg(K,C[2]);A=A/u^4;B=B/u^6;E0=ellinit([A,B],K);
print(["scaled",A,B,apply(v->[v[1].p,v[1].f,v[2],idealhnf(K,v[1])[1,2]],Vec(idealfactor(K,ellglobalred(E0)[1])~))]);
