x;y;a;
read("bianchi-dyadic-A4-screen/scope-models.gp");read("bianchi-local-orientation-expanded/data.gp");read("bianchi-local-orientation-isogeny/data.gp");read("bianchi-local-orientation-twistgood/data.gp");
{
for(kk=1,2,DD=[31,59][kk];K=nfinit(y^2-y+(DD+1)/4);bb=Mod(y,K.pol);S=if(kk==1,S31,S59);V=if(kk==1,EX31,EX59);ISO=if(kk==1,ISO31,ISO59);TW=if(kk==1,TW31,TW59);
n=0;m=0;sc=0;tw=0;
for(j=1,#S,
 h=V[j];if(h[1]!=S[j][1],error("label mismatch"));E=ellinit(subst(S[j][2],a,bb),K);
 if(h[2]>4,
   z=select(v->v[1]==h[1],ISO);if(#z!=1,error("missing iso",h));r=z[1][2];if(kronecker(r,7)!=-1,error("degree"));
   div=elldivpol(E,r);
   if(r==3,G=select(g->poldegree(g)==1,Vec(nffactor(K,div)[,1]));if(#G==0,error("missing linear kernel",h));,
     G=select(g->poldegree(g)==2,Vec(nffactor(K,div)[,1]));if(#G==0,error("missing quadratic kernel",h)));
   if(r==5,G=select(g->my(z=Mod(x,g),f=4*z^3+E.b2*z^2+2*E.b4*z+E.b6,xd=(z^4-E.b4*z^2-2*E.b6*z-E.b8)/f);subst(g,x,xd)==0,G);if(#G==0,error("no doubling-stable kernel",h)));
   F=ellisogeny(E,G[1],1);if(ellinit(F,K).disc==0,error("singular quotient"));print("anti ",DD," ",h[1]," kernel=",G[1]," deg=",r);m++;next);
 w=h[3];if(#w<6,next);
 l=w[2];f=w[3];q=l^f;t=w[5];u=w[6];P=idealprimedec(K,l);pr=select(v->v.f==f&&(if(#P==1,0,lift(nfmodpr(K,bb,nfmodprinit(K,v))))==w[4]),P);if(#pr!=1,error("prime tag",h));pr=pr[1];
 k0=0;
 if(#w==7&&h==TW[j]&&h[2]==1,d=subst(w[7],y,bb);E=ellinit([-d^2*E.c4/48,-d^3*E.c6/864],K);tw++,if(#w==7,k0=w[7]));
 E=ellintegralmodel(E);L=elllocalred(E,pr);if(L[1]!=0,error("not good",h));Em=ellchangecurve(E,L[3]);if(idealval(K,Em.disc,pr)!=0||sum(i=1,5,idealval(K,Em[i],pr)<0),error("bad local model",h));
 mp=nfmodprinit(K,pr);v=vector(5,i,nfmodpr(K,Em[i],mp));b=nfmodpr(K,bb,mp);z0=b-b;
 T=if(f==1,vector(l,i,z0+i-1),concat(vector(l,i,vector(l,j,z0+i-1+(j-1)*b))));if(#Set(T)!=q,error("residue count"));
 if(l==2,nt=1+sum(i=1,#T,sum(j=1,#T,my(X=T[i],Y=T[j]);Y^2+v[1]*X*Y+v[3]*Y==X^3+v[2]*X^2+v[4]*X+v[5]));,nt=q+1+sum(i=1,#T,my(X=T[i],z=(v[1]*X+v[3])^2+4*(X^3+v[2]*X^2+v[4]*X+v[5]));if(z==0,0,if(z^((q-1)/2)==1,1,-1))));
 if(q+1-nt!=t||t%l==0||t*t-4*q!=-7*u*u,error("trace",h));
 F=factor(u);if(sum(i=1,matsize(F)[1],F[i,1]!=7&&kronecker(F[i,1],7)!=1),error("conductor",h));
 if(k0,
    R=ellinit(v,b);F=elldivpol(R,7);if(Mod(x,F)^(q^3)!=Mod(x,F),error("non scalar",h));sc++);
 if(h[2]==1,if(!((q==2&&abs(t)==1)||(q==4&&abs(t)==3)),error("first level",h)),if(h[2]+k0<=valuation(-7*u*u,7)||7^(h[2]+k0)<=abs(t)||(7^(h[2]+k0)-abs(t))^2<=4*q,error("depth",h)));
 n++;
);
print("PASS ",DD," local counts ",n," scalar ",sc," twist ",tw," global anti ",m," cumulative ",vector(4,j,sum(k=1,#V,V[k][2]<=j)));
);
}
