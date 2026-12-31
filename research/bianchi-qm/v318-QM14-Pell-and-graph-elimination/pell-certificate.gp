f(z)=1-z+17*z^2-13*z^3;
A=(1+16*'Z^2)*(1+3*'Z)^4;B=80*f('Z)^2;
o5(p,z)={my(P=-z^2*A+B,Q,g);if(poldegree(P,'Z)!=6||poldegree(gcd(P,deriv(P,'Z)),'Z)>0,return(0));Q=factor(P)[,1];g=lcm(vector(#Q,i,poldegree(Q[i],'Z)));g/gcd(g,znorder(Mod(p,5)))};
bit(p,x)={my(h=Mod(x,p),d=-h^4+13*h^2-128,y,z1,z2,o1,o2);if(d==0||h^2+4==0||!issquare(d,&y),return(0));z1=2*(7*h+y)/(h*h+4);z2=2*(7*h-y)/(h*h+4);o1=o5(p,z1);o2=o5(p,z2);if(!o1||!o2,return(0));(o1!=o2)+2*(o1==3||o2==3)+4*(o1==5||o2==5)};

N=12480; prim=[521,1951,3041,31,2521,1601,61,241,859,3121,41,769]; M=vector(N/2); periods=List();
for(j=1,#prim,p=prim[j];if(!isprime(p),error("nonprime"));a=2;b=1;n=0;while(n==0||[a,b]!=[2,1],n++;c=(a+b)%p;a=b;b=c);if(N%n,error("period"));listput(periods,n);a=2;b=1;C=Map();V=vector(n,i,my(ans);if(!mapisdefined(C,a,&ans),ans=bit(p,a);mapput(C,a,ans));c=(a+b)%p;a=b;b=c;ans);for(i=1,#M,M[i]=bitor(M[i],V[1+(2*i-1)%n])));
print("primes ",prim);print("periods ",Vec(periods));print("odd residues ",#M,"; mask counts ",vector(8,b,sum(i=1,#M,M[i]==b-1)));if(vecmin(M)!=7,error("failure"));print("PASS every odd Pell index gives independent full A5 pair");
