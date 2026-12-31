cnt(p,n)={my(h=ffgen(ffinit(p,n,'a),'a),G=ffprimroot(h),q=p^n,t=0*h,Q,R,res=1+#polrootsmod(x^2-34,h));for(i=0,q-1,if(i,t=G^(i-1));Q=-2*(51*t^2-2*t+26);R=3*t^2+2*t-24;res+=#polrootsmod(2*x^3-3*R*x^2+6*Q*x-Q*R,h));res}
wp(p)={my(N=vector(3,n,cnt(p,n)),t=vector(3,i,p^i+1-N[i]),a=-t[1],b=(t[1]^2-t[2])/2,c=-(t[1]^3-3*t[1]*t[2]+2*t[3])/6,P=x^6+a*x^5+b*x^4+c*x^3+p*b*x^2+p^2*a*x+p^3);print(p," ",N," ",P," factors=",factor(P)[,1]~);return(P)}
for(i=1,3,p=[11,13,23][i];wp(p));
A=x^6+3*x^4-45*x^3+33*x^2+1331;B=x^6+18*x^4+7*x^3+234*x^2+2197;for(i=1,2,P=[A,B][i];F=[T[1]|T<-nfsubfields(P)];print("all subfield degree/disc ",[[poldegree(f),nfdisc(f)]|f<-F]));if(!isprime(11)||gcd(gcd(1323,2457),12591)!=9,error("torsion bound"));print("PASS gcd 9")
