trrel(q,j)=trace(Mod(x,q)^j);
{
read("bianchi-mod5-paley-conic/d3-field-input.gp");
nf=nfinit(newP);K=nfinit(y^2-y+1);
wF=Mod(iz,newP); zF=Mod(z,newP);
fa=nffactor(K,subst(newP,z,x));pk=0;
for(i=1,matsize(fa)[1],
 PP=fa[i,1];coeff=vector(13,j,subst(lift(polcoef(PP,j-1)),y,wF));
 if(sum(j=1,13,coeff[j]*zF^(j-1))==0,pk=PP)
);
if(pk==0 || poldegree(pk)!=12,error("K polynomial"));
write("bianchi-mod5-paley-conic/d3-conic-data.gp","pk=",pk,";");
print("pk ",pk);if(subst(pk,x,-x)!=pk,error("not even"));
print("start compositum");
R=rnfequation(nf,x^2-5,1);print("reduce",poldegree(R[1]));
Rd=polredbest(R[1],1);
HP=subst(Rd[1],x,h);oldH=Mod(subst(lift(Rd[2]),x,h),HP);
zH=subst(lift(R[2]),x,oldH);sqH=oldH-R[3]*zH;
if(subst(newP,z,zH)!=0 || sqH^2!=5,error("bad compositum embedding"));
wH=subst(iz,z,zH);if(wH^2-wH+1!=0,error("bad w"));
print("nfinit compositum",poldegree(HP)); H=nfinit(HP);print("H disc factors",factor(H.disc));
pH=Polrev(vector(13,j,subst(lift(polcoef(pk,j-1)),y,wH)),x);
print("factor over H");
cf=nffactor(H,pH);print("degrees ",vector(matsize(cf)[1],i,poldegree(cf[i,1])));
if(vecsort(vector(matsize(cf)[1],i,poldegree(cf[i,1])))!=[1,1,5,5],error("factor pattern"));
q5=select(f->poldegree(f)==5,Vec(cf[,1]));print("quintic coefficient calculation");
for(i=1,2,if(pollead(q5[i])!=1,error("not monic")));
ZB=matrix(48,12,i,j,polcoef(lift(zH^(j-1)),i-1,h));WB=matrix(48,12,i,j,polcoef(lift(wH*zH^(j-1)),i-1,h));B=matconcat([ZB,WB]);if(matrank(B)!=24,error("basis embedding"));
bpow=[1,3,5,7,9,11];
S=matrix(6,6);
for(j=1,6,
 ss=(trrel(q5[1],bpow[j])-trrel(q5[2],bpow[j]))/(2*sqH);
 col=vector(48,i,polcoef(lift(ss),i-1,h))~;
 cc=matinverseimage(B,col);if(#cc==0 || B*cc!=col,error("trace not descended"));
 for(i=1,12,if(i%2==1 && (cc[i]!=0 || cc[i+12]!=0),error("not anti-invariant")));
 for(i=1,6,S[i,j]=cc[2*i]+cc[2*i+12]*Mod(y,y^2-y+1));
);
print("S=",S);if(S^2!=matid(6),error("not involution"));
qmat=matrix(6,6,i,j,trace(Mod(x,pk)^(bpow[i]+bpow[j]))/2);
if(mattranspose(S)*qmat!=qmat*S,error("not self adjoint"));
for(k=1,2,
 e=2*k-3; V=matker(S-e*matid(6));
 if(matsize(V)[2]!=3,error("eigen dim"));
 G=mattranspose(V)*qmat*V;
 if(matdet(G)==0,error("degenerate"));
 print("eig ",e," V=",V," Gram=",G);
 write("bianchi-mod5-paley-conic/d3-conic-data.gp","V",k,"=",V,";");
 write("bianchi-mod5-paley-conic/d3-conic-data.gp","G",k,"=",G,";");
);
print("PASS exact Paley involution and conic trace matrices");
}
