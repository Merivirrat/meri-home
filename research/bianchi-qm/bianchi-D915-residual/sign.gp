x;a;B=bnfinit(a^2-a+229,1);K=B.nf;if(!bnfcertify(B),error("class cert"));
M=idealmul(K,idealhnf(K,8),idealprimedec(K,3)[1]);R=bnrinit(B,M,1);if(R.cyc!=[24,4,2,2],error("ray"));
read("bianchi-D915-residual/target.gp");
ORD=List();forprime(q=2,500,F=idealprimedec(K,q);for(j=1,#F,P=F[j];listput(ORD,[q^P.f,q,P])));ORD=vecsort(Vec(ORD),[1,2])[1..#T];
KERN(v,m)={my(P=select(i->v[i]!=0,vector(#v,i,i))[1],I=matid(#v));if(gcd(v[P],m)!=1,error("pivot"));for(j=1,#v,if(j!=P,I[P,j]=-lift(Mod(v[j]/v[P],m))));I[P,P]=m;mathnf(I)};
{
H=vector(15,j,vector(4,i,bittest(j,i-1)));
k=1;
while(k<=#T,
 q=ORD[k][1];p=ORD[k][2];h=k;while(h<#T&&ORD[h+1][1]==q,h++);
 if(p==2||p==3,k=h+1;next);
 J=vector(h-k+1,i,Vec(bnrisprincipal(R,ORD[k+i-1][3],0))%2);
 n=sum(i=k,h,T[i]%2);
 H0=#H;H=select(v->sum(i=1,#J,sum(j=1,4,J[i][j]*v[j])%2==0)>=n,H);
 if(#H!=H0,print(q," parity ",T[k..h]%2," sign candidates ",H0," -> ",#H));
 k=h+1;
);
print("sign candidates ",H);
for(i=1,#H,v=H[i];P=bnrclassfield(R,KERN(v,2),1);print(v," relative polynomial ",P);write("bianchi-D915-residual/sign-data.gp","S",i,"=",P,";"));
write("bianchi-D915-residual/sign-data.gp","NS=",#H,";");
}
