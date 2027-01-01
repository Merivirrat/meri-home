x;y;K=bnfinit(y^2+94,1);s=Mod(y,K.pol);G=[2,3,-1,8*s+272];D0=-187*s+506;Eb=ellinit([3/242*D0^2,1/121*D0^3],K);Da=2*D0;Ea=ellinit([3/242*Da^2,1/121*Da^3],K);
PP=[89,103,191,241];AP=[-10,-6,-8,-2];
read("bianchi-D184-D376-inverse/source.gp");R=select(v->v[1]==376&&v[3]==81,ROWS);
OR=List();forprime(q=2,2000,F=idealprimedec(K,q);for(j=1,#F,P=F[j];H=idealhnf(K,P);listput(OR,[q^P.f,H[1,2],P])));OR=vecsort(Vec(OR),[1,2])[1..25];
MON=select(m->hammingweight(m)<=3,vector(15,j,j));V=List();
{
for(k=1,#OR,P=OR[k][3];if(P.p==2||P.p==3,next);if(ellap(Ea,P)!=R[1][4][k]||ellap(Eb,P)!=R[2][4][k],error("original source traces"));mp=nfmodprinit(K,P);v=vector(4,j,nfmodpr(K,G[j],mp)^((OR[k][1]-1)/2)!=1);listput(V,v));
for(i=1,#PP,p=PP[i];F=idealprimedec(K,p);if(#F!=2,error("split prime"));for(j=1,2,P=F[j];a=ellap(Ea,P);b=ellap(Eb,P);if(b!=AP[i]||a!=kronecker(8,p)*AP[i],error("extra modular trace mismatch",p,j,a,b));mp=nfmodprinit(K,P);v=vector(4,k,nfmodpr(K,G[k],mp)^((p-1)/2)!=1);listput(V,v);print("q ",p," HNF b ",idealhnf(K,P)[1,2]," actual base trace ",b," genus twist trace ",a," class ",v)));
M=Mat(vector(#V,j,vector(#MON,k,prod(h=1,4,if(bittest(MON[k],h-1),V[j][h],1)))~))*Mod(1,2);r=matrank(M);if(r!=14,error("noncubic rank",r));print("extended exact noncubic rank ",r,"/14; distinct frobs ",#Set(Vec(V)));
}
