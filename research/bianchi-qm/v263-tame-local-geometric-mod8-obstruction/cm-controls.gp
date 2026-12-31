{forprime(p=5,43,for(f=1,2,my(q=p^f,u=ffgen(ffinit(p,f,z)),g=ffprimroot(u));for(m0i=1,2,my(m0=[4,6][m0i],nn=gcd(m0,q-1),tr=Set(vector(nn,j,my(d=g^(j-1),E=ellinit(if(m0==4,[d,0],[0,d]),u));q+1-ellcard(E))),sp=if(m0==4,p%4==1,p%3==1),want=List(),bad=List(),B=2*p+2);
if(q%m0!=1,if(tr!=[0],error("anti",p,f,m0,tr));print(["ANTI",p,f,m0,tr]);next);
for(a=-B,B,for(b=-B,B,my(n=if(m0==4,a*a+b*b,a*a-a*b+b*b),t=if(m0==4,2*a,2*a-b));if(n!=q,next);if(sp&&a%p==0&&b%p==0,listput(bad,t),listput(want,t))));
my(W=Set(Vec(want)));if(W!=tr,error("CM local trace set mismatch",p,f,m0,W,tr));print(["CENTRAL",p,f,m0,tr,"excluded split supersingular",Set(Vec(bad))]))))}
