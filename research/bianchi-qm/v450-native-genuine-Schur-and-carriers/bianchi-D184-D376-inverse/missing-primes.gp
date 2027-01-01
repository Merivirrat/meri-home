x;y;K=bnfinit(y^2+94);s=Mod(y,K.pol);G=[2,3,-1,8*s+272];OR=List();
forprime(q=2,2000,F=idealprimedec(K,q);for(j=1,#F,P=F[j];H=idealhnf(K,P);listput(OR,[q^P.f,H[1,2],P])));OR=vecsort(Vec(OR),[1,2]);
{
V=List();for(k=1,25,P=OR[k][3];q=OR[k][1];if(P.p==2||P.p==3,next);mp=nfmodprinit(K,P);v=vector(4,j,nfmodpr(K,G[j],mp)^((q-1)/2)!=1);listput(V,v));
M=select(v->sum(j=1,4,v[j])!=0&&!setsearch(Set(Vec(V)),v),vector(16,m,vector(4,j,bittest(m-1,j-1))));print("missing ",M);
for(k=26,#OR,P=OR[k][3];q=OR[k][1];if(P.p==2||P.p==3,next);mp=nfmodprinit(K,P);v=vector(4,j,nfmodpr(K,G[j],mp)^((q-1)/2)!=1);
 if(#select(w->w==v,M),print("new class ",v," norm ",q," rational p ",P.p," HNF b ",OR[k][2]);M=select(w->w!=v,M));if(#M==0,break));
}
