read("bianchi-genus-one-qm14/degree24-base.gp");
s='y; m='t; c=-(m-32)*(m^3-16*m^2-448*m+100352)*(m^3+64*m^2+2432*m+28672)^2;d=12800000*m^4*(m+32)^2; FG=c*d*(16*c^2+13*c*d+8*d^2);H8=-5*(m-32)*(m^3-16*m^2-448*m+100352)*(m^4+72*m^3+5104*m^2+114688*m+802816);rr=6400*m^2*(m+32)*(m^3+64*m^2+2432*m+28672)*(m^4-28*m^3-896*m^2+25088*m+802816)*(m^4+72*m^3+2304*m^2+114688*m+3670016);ck(FG==H8*rr^2,"square root");e=Mod(s,s^2-H8);ss=16*rr*e/d^2;
a0=16*c/d;slope=(ss+28)/(a0-4);a1=slope^2-13-a0-4;
u=(m-896/m)/2-18;v=m^3/(8*(m+32));U=mon(v*x^2-u*x+1);V=lift(Mod(ss*bd,U)/Mod(bn,U));ck(lift(Mod(F5-V^2,U))==0,"D");
print("input OK");D0=madd(U,V,A[1],-A[2]);U1=D0[1];V1=D0[2];T1=lift(Mod(an-a1*ad,U1));
nnv=vector(2);for(j=0,1,zz=lift(polcoef(T1,j,x));aaa=polcoef(zz,0,y);bbb=polcoef(zz,1,y);den=lcm(denominator(aaa),denominator(bbb));na=numerator(aaa*den);nb=numerator(bbb*den);NN=(aaa*den)^2-H8*(bbb*den)^2;ck(denominator(NN)==1,"polynomial norm");nnv[j+1]=NN);GG=gcd(nnv[1],nnv[2]);ff=factor(GG);print("gcd table ", vector(matsize(ff)[1],i,[poldegree(ff[i,1],m),ff[i,2]]));print("degree<=2 ",select(v->poldegree(v,m)<=2,Vec(ff[,1])));print("higher degree<=6 ",select(v->poldegree(v,m)>2&&poldegree(v,m)<=6,Vec(ff[,1])));
Gs=GG/gcd(GG,deriv(GG,m));Gs=Gs/content(Gs);if(pollead(Gs,m)<0,Gs=-Gs);ck(poldegree(Gs,m)==30,"squarefree total degree");
forprime(l=11,10000,if(pollead(Gs,m)%l==0,next);gg=Mod(1,l)*Gs;T=Mod(m,gg);if(poldegree(gcd(lift(T^(l^2))-m,gg),m)==0,print("single-prime degree<=2 exclusion: ",l);ck(l==167,"canonical prime");print("PASS");break));
