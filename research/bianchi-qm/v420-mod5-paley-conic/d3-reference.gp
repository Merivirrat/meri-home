rc(q)=lift(-polcoef(charpoly(q,'w),0));
{
read("bianchi-mod5-paley-conic/d3-jmap-data.gp");
read("bianchi-mod5-paley-conic/d3-source.gp");
K=nfinit(y^2-y+1);ww=Mod(y,y^2-y+1);KF=bnfinit(y^2-y+1,1);
if(!bnfcertify(KF) || KF.no!=1,error("base class"));
V=List();ts=List();for(a=-2,2,for(b=-2,2,for(c=1,3,listput(ts,(a+b*ww)/c))));ts=Set(Vec(ts));
for(k=1,2,D=if(k==1,D1,D2);H=if(k==1,H1,H2);cc=if(k==1,c1,c2);for(i=1,#ts,t=ts[i];jj=1728*subst(H,x,t)^3/(cc*subst(D,x,t)^5);if(jj!=0 && jj!=1728,N=idealnumden(K,jj);hh=max(idealnorm(K,N[1]),idealnorm(K,N[2]));listput(V,[hh,k,t,jj]))));
VV=vecsort(Vec(V),1);
if(VV[1][4]==VV[2][4],error("expected distinct j"));
for(k=1,2,
 jj=VV[k][4];t=VV[k][3];idx=VV[k][2];u=jj/(1728-jj);a=3*u;b=2*u;
 E=ellinit([0,0,0,a,b],K);if(E.j!=jj,error("wrong j"));
 NE=idealnorm(K,ellglobalred(E)[1]);print("candidate ",k," orientation ",idx," t=",t," j=",jj," base norm ",NE," factors ",factor(NE));
 sp=Vec(Set(concat([2,5],Vec(factor(NE*Nr)[,1]))));
 Ss=concat(vector(#sp,i,idealprimedec(K,sp[i])));
 basis=concat([ww],vector(#Ss,i,my(cc=bnfisprincipal(KF,Ss[i],1));if(#cc[1] || idealhnf(K,cc[2])!=idealhnf(K,Ss[i]),error("prime generator"));nfbasistoalg(K,cc[2])));
 dim=#basis;print("quadratic twist basis dim ",dim," S rational ",sp);
 rowlist=List();rhslist=List();allr=List();allb=List();first=0;firstp=0;
 for(i=1,#rowsrc,
  p=rowsrc[i][1];wr=rowsrc[i][2];tar=rowsrc[i][3];
  if(setsearch(Set(sp),p),next);
  q=select(q->rc(nfmodpr(K,ww,q))==wr,idealprimedec(K,p));if(#q!=1,error("prime labels"));
  pr=q[1];a0=ellap(E,pr)%5;
  if(a0==0,if(tar!=0,error("zero trace mismatch"));next);
  if(tar^2%5!=a0^2%5,error("projective trace mismatch"));
  bit=if(tar==a0,0,1);
  row=vector(dim,j,my(v=rc(nfmodpr(K,basis[j],pr)));if(v==0,error("basis vanishes"));if(kronecker(v,p)==1,0,1));
  listput(allr,row);listput(allb,bit);
  MM=matrix(#rowlist+1,dim,s,j,if(s<=#rowlist,rowlist[s][j],row[j]));
  if(matrank(Mod(MM,2))>#rowlist,listput(rowlist,row);listput(rhslist,bit));
  if(#rowlist==dim && first==0,first=#allr;firstp=p);
 );
 if(#rowlist!=dim,error("incomplete quadratic class"));
 M=matrix(dim,dim,i,j,rowlist[i][j]);sol=lift(matsolve(Mod(M,2),Mod(Vec(rhslist)~,2)));
 for(i=1,#allr,if((allr[i]*sol-allb[i])%2,error("test mismatch")));
 d=prod(j=1,dim,basis[j]^sol[j]);
 ET=ellinit([0,0,0,a*d^2,b*d^3],K);
 if(ET.j!=jj,error("twist j"));
 NT=idealnorm(K,ellglobalred(ET)[1]);
 print("twist vector ",Vec(sol)," d=",d," first p ",firstp," tests ",first," total ",#allr," final norm ",NT);
 for(i=1,#rowsrc,p=rowsrc[i][1];if(NT%p==0,next);wr=rowsrc[i][2];q=select(q->rc(nfmodpr(K,ww,q))==wr,idealprimedec(K,p));if(ellap(ET,q[1])%5!=rowsrc[i][3],error("twist held-out mismatch")));
 gem=0;forprime(p=7,1000,if(p%3!=1 || NT%p==0,next);qq=idealprimedec(K,p);tr=vector(2,j,ellap(ET,qq[j]));if(tr[1]^2!=tr[2]^2,gem=p;print("genuine witness p=",p," traces ",tr);break));if(!gem,error("no genuine witness"));
 Emin=ellminimalmodel(ellinit(ET[1..5],KF));print("minimal model ",Emin[1..5]);
 write("bianchi-mod5-paley-conic/d3-reference-data.gp","ER",k,"=",Emin[1..5],";");
 write("bianchi-mod5-paley-conic/d3-reference-data.gp","NR",k,"=",NT,";");
);
print("PASS two actual source-only modular reference models (rank certified scalar twists)");
}
