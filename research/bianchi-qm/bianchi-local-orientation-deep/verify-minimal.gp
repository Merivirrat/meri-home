{
read("bianchi-dyadic-A4-screen/scope-models.gp");read("bianchi-local-orientation-deep/scan-data.gp");
for(j=1,2,D=[31,59][j];K=nfinit(y^2-y+(D+1)/4);b=Mod(y,K.pol);S=if(j==1,S31,S59);V=if(j==1,DEEP31,DEEP59);M=Map();for(k=1,#S,mapput(M,S[k][1],subst(S[k][2],a,b)));
 n=0;
 for(k=1,#V,h=V[k];if(h[2]==1||h[2]==99,next);
  lab=h[1];N=h[2];w=h[3];p=w[2];q=p^w[3];t=w[5];u=w[6];P=idealprimedec(K,p);pr=select(v->v.f==w[3]&&(if(#P==1,0,lift(nfmodpr(K,b,nfmodprinit(K,v))))==w[4]),P);
  if(#pr!=1,error("prime tag",h));pr=pr[1];
  E=ellintegralmodel(ellinit(mapget(M,lab),K));L=elllocalred(E,pr);if(L[1]!=0,error("not good"));
  Em=ellchangecurve(E,L[3]);if(idealval(K,Em.disc,pr)!=0||sum(i=1,5,idealval(K,Em[i],pr)<0),error("local model"));
  mp=nfmodprinit(K,pr);v=vector(5,i,nfmodpr(K,Em[i],mp));bb=nfmodpr(K,b,mp);zz0=bb-bb;
  T=if(pr.f==1,vector(p,i,zz0+i-1),concat(vector(p,i,vector(p,j,zz0+i-1+(j-1)*bb))));
  if(#Set(T)!=q,error("residue count"));
  if(p==2,nt=1+sum(i=1,#T,sum(l=1,#T,my(X=T[i],Y=T[l]);Y^2+v[1]*X*Y+v[3]*Y==X^3+v[2]*X^2+v[4]*X+v[5])); 
  ,nt=q+1+sum(i=1,#T,my(X=T[i],f=(v[1]*X+v[3])^2+4*(X^3+v[2]*X^2+v[4]*X+v[5]));if(f==0,0,if(f^((q-1)/2)==1,1,-1))));
  if(q+1-nt!=t||t%p==0||t*t-4*q!=-7*u^2,error("curves trace or discr mismatch",h));
  fac=factor(u);if(sum(i=1,matsize(fac)[1],fac[i,1]!=7&&kronecker(fac[i,1],7)!=1),error("bad residue prime",h));
  if(!(N>valuation(-7*u^2,7)&&7^(2*N)>16*q),error("bad depth",h));
  if(N>1 && N-1>valuation(-7*u^2,7)&&7^(2*(N-1))>16*q,error("not minimal depth",h));
  n++;
 );
 print("PASS ",D," independent direct point counts and exact depth criterion ",n);
);
}
