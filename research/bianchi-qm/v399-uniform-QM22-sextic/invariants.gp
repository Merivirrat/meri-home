ly(j)={my(s2=(j-1)^2*(9*j+64),s3=(j-1)^2*(351*j^2-782*j+539),s5=3^5*(j-1)^4*j*(j+1)^2,s6=3^5*(j-1)^4*(3*j^5+5*j^4+23*j^3+10*j^2+4*j+3),i1=2^13*3^5*s6^5/s5^6,i2=2^9*3^5*s2*s6^3/s5^4,i3=2^7*3^4*(4*s2*s6+s3*s5)*s6^2/s5^4);[1,i2/i1,i3/i1,1/i1];};

read("example.gp");
fall(m,k)=if(m<k,0,m!/(m-k)!);
tr(f,m,g,n,r)={my(h=0);for(i=0,m,for(j=0,n,if(i+j<r||i+j>m+n-r,next);my(c=sum(k=0,r,(-1)^k*binomial(r,k)*fall(i,r-k)*fall(m-i,k)*fall(j,k)*fall(n-j,r-k)));h+=c*polcoef(f,i)*polcoef(g,j)*x^(i+j-r)));return(h*(m-r)!*(n-r)!/(m!*n!));};
i=tr(F,6,F,6,4);d=tr(i,4,i,4,2);u=tr(F,6,i,4,4);v=tr(i,4,u,2,2);z0=tr(i,4,v,2,2);
a=tr(F,6,F,6,6);b=tr(i,4,i,4,4);c=tr(i,4,d,4,4);e=tr(z0,2,u,2,2);
i2=-120*a;i4=-720*a^2+6750*b;i6=8640*a^3-108000*a*b+202500*c;i10=-62208*a^5+972000*a^3*b+1620000*a^2*c-3037500*a*b^2-6075000*b*c-4556250*e;
j=Mod((-22+4*y)/64,y^2+26);if([1,i4/i2^2,i6/i2^3,i10/i2^5]!=ly(j),error("absolute Igusa-Clebsch mismatch"));print("All three exact transvectant absolute invariants match the original Lin--Yang X_22^1 row");
getcount(B,p,m)={my(Q=p^m,E=ffgen(ffinit(p,m,'h)),g=sum(i=0,6,E^0*polcoef(B,i)*x^i),ct=0);for(i=0,Q-1,my(t=sum(k=0,m-1,(i\p^k%p)*E^k),w=subst(g,x,t));ct+=if(!w,1,if(issquare(w),2,0)));return(ct+if(issquare(pollead(g)),2,0));};
{p=211;for(i=1,2,my(a=[94,117][i],T=[6,7][i],g=sum(j=0,6,subst(lift(polcoef(F,j)),y,Mod(a,p))*x^j));if(poldegree(g)!=6||poldisc(g)==0,error("bad reduction"));my(n1=getcount(g,p,1),n2=getcount(g,p,2));if(n1!=p+1-2*T||n2!=p^2+1-2*(T^2-2*p),error("bad counts"));print([p,a,n1,n2,T]));}
