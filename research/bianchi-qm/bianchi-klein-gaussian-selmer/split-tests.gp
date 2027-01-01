den(T)=if(type(T)=="t_POL",lcm(vector(poldegree(T)+1,k,den(polcoef(T,k-1)))),denominator(T));
{
read("bianchi-klein-gaussian-selmer/field-data.gp");read("bianchi-klein-gaussian-selmer/units-data.gp");read("bianchi-mod7-septic/reduced-septics.gp");read("bianchi-mod7-septic/gaussian-resolvent.gp");
K=nfinit(base2);I0=Mod(-(y^3+10*y)/12,base2);Q0=Mod((y^3+22*y)/12,base2);
F7=(subst(AA,y,I0)-Q0*subst(BB,y,I0)/7)/2;R=rnfpolredbest(K,F7,1);if(R[1]!=f2,error("relative reduction mismatch"));raw=liftall(R[2]);
read("bianchi-mod7-gaussian/line-data.gp");
D=den(raw)*den(rr)*den(ww)*den(ii)*den(q)*prod(k=1,#U,den(U[k]));D*=poldisc(P);
count=0;
forprime(p=3,500000,
 if(p%4!=1||D%p==0,next);
 I0=polrootsmod(y^2+1,p);for(j=1,#I0,
  ir=I0[j];ooo=polrootsmod(subst(P8,y,ir),p);if(#ooo!=8,next);
  ar=polrootsmod(P,p);ar=select(a->subst(ii,x,a)==ir,ar);if(#ar!=14,error("absolute split field root count"));
  rows=vector(14,k,
   a=ar[k];qv=subst(q,x,a);rv=subst(rr,x,a);wv=subst(ww,x,a);if(qv^2!=-7,error("q root"));
   th=substvec(raw,[x,y],[rv,wv]);v=vector(#U,k,if(kronecker(lift(subst(U[k],x,a)),p)==1,0,1));
   if(sum(k=1,#U,subst(U[k],x,a)==0)>0,error("zero residue unit"));
   [lift(a),lift(qv),lift(th),v]
  );
  print("split ",[p,lift(ir),Vec(lift(ooo)),rows]);count++;
 );
 if(count>=100,break);
);
print("PASS split Gaussian field test data count ",count);
}
