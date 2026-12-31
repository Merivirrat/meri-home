read("reverse9.gp");
PP=idealprimedec(TT,3)[1];if(PP.e!=4||PP.f!=2,error("p3 shape"));s=3*th/2;sp=subst(thpol,x,2*x/3)*81/16;if(sp!=x^4+6*x^2+24*A*x-3,error("cusp model",sp));if(idealval(TT,s,PP)!=1,error("cusp val"));
emb(c)=subst(lift(c),z,aT);
check(k,inv)={my(l=if(inv,1-emb(k)*s,emb(k)-s),c=if(inv,1+6*k^2+24*A*k^3-3*k^4,subst(sp,x,k)),h=D9*l/emb(c*norm4(D9)));if(norm4(l)!=c,error("norm chart"));nfislocalpower(TT,PP,h,3)};
SS=List();II=List();for(m=0,80,my(v=vector(4,j,m\3^(j-1)%3),k=sum(j=1,4,v[j]*A^(j-1)));if(check(k,0),listput(SS,k));if(v[1]==0&&check(k,1),listput(II,k)));print(["local p3",#SS,#II,"finite/inf witnesses",Vec(SS)[1..min(5,#SS)],Vec(II)[1..min(5,#II)]]);
