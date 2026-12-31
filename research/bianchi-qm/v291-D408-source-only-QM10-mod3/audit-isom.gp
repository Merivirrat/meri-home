read("invert.gp");
if(#S!=1||#hits!=1||hits[1][1]!=1,error("unexpected inverse"));
tt=hits[1][3];PY=108/tt-4;P=x^4+30*x^2-16*PY*x+225+48*PY;R8=polcompositum(P,x^2+102,1)[1];F8=nfinit(R8[1]);aa=R8[3];if(aa^2!=-102||poldegree(F8.pol)!=8||!polisirreducible(F8.pol)||subst(P,x,R8[2]),error("relative quartic"));
dr=F8.disc/K.disc^4;print(["quartic",P,"degree8 field",F8.pol,"relative discriminant norm",dr]);if(abs(dr)!=3^valuation(dr,3),error("bad outside3"));
cltype(v)=if(v==[1,1,1,1],0,if(v==[1,1,2],1,if(v==[4],2,if(v==[2,2],3,if(v==[1,3],4,error("bad type"))))));
for(i=1,#data,my(p=data[i][1],cl=data[i][2],ps=Vec(idealprimedec(F8,p)),KP=idealprimedec(K,p),fk=KP[1].f,ek=KP[1].e,mygroups=if(#KP==1,[ps],my(rs=polrootsmod(z^2+102,p));vector(2,j,select(pr->nfmodpr(F8,aa,pr)==lift(rs[j]),ps))),types=[]);for(k=1,#mygroups,my(G8=mygroups[k]);if(sum(j=1,#G8,G8[j].e!=ek)||sum(j=1,#G8,G8[j].f/fk)!=4,error("non-unramified relative degree"));my(ft=vecsort(apply(z->z.f/fk,G8)),ty=cltype(ft));if(if(cl==5,ty!=0&&ty!=4,ty!=cl),error("quartic cycle mismatch",p,cl,ft));types=concat(types,[ft]));print(["exact relative quartic Frobenius",p,cl,types]));
print("PASS independent relative prime decomposition of the recovered QM10 line quartic at all stored good primes");
