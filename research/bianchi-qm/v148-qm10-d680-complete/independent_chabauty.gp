\\ Rational u elliptic Chabauty on the only dyadically and locally surviving mask56.
P=y^2+1;nf=nfinit(P);ii=Mod(y,P);
E=ellinit([0,544*ii-272,0,-57800*ii,0],nf);
Q=[70*ii+230,-4520*ii-1640];
rho=-1-2*ii;lead=680-680*ii;off=-170-170*ii;delta=17-34*ii;
G=(u^2+2*u+5)*(u+ii)*(u-1-2*ii);
if(!ellisoncurve(E,Q),error("point"));
xx=lead/(u-rho)-off;
if((lead/(u-rho)^2)^2*delta*G != xx^3+E.a2*xx^2+E.a4*xx,error("quartic map identity"));
if(rho+lead/(Q[1]+off)!=7,error("known u"));
if(!issquare(norm(subst(delta*G,u,7))),error("norm"));
Vq=Q[2]*(7-rho)^2/lead;
if(Vq^2!=subst(delta*G,u,7),error("known map"));
subi(A,i0)=subst(lift(A),y,i0);
rx(i0,p)=lift(Mod(i0,p));
p=29;
IP=[12,-12];
Gprep=vector(2,k,subi(delta*G,IP[k]));
isok(v)=if(v%p==0,1,kronecker(v,p)==1);
ellfromi(i0)=ellinit(vector(5,k,subi(E[k],i0)));
M=vector(2,k,my(e=ellfromi(Mod(IP[k],p)));if(e.disc==0,error("bad reduction"));ellcard(e));
if(gcd(prod(k=1,2,M[k]),p)!=1,error("M"));
\\ scaled log modulo p², divide by p. Formal parameter exactly log mod p² for p>=5.
formal(E0,P0,N)={my(Q0=ellmul(E0,P0,N),z);if(#Q0==1,return(0));z=-Q0[1]/Q0[2]/N;if(valuation(z,p)<1,error("not formal"));return(lift(Mod(z/p,p)))};
prec=8;
iA=sqrt(-1+O(p^prec));if(lift(Mod(iA,p))!=IP[1],iA=-iA);
Is=[iA,-iA];
Es=vector(2,k,ellfromi(Is[k]));
logs=vector(2,k,formal(Es[k],apply(t->subi(t,Is[k]),Q),M[k]));
if(logs==[0,0],error("need normalize higher prec"));
print("p=",p," i=",IP," counts=",M," Q normalized logs=",logs);
liftmap(ut,k,v0)={my(i0=Is[k],V=sqrt(subi(delta*subst(G,u,ut),i0)),X,Y);
 if(lift(Mod(V,p))!=v0,V=-V);
 if(lift(Mod(V,p))!=v0,error("sign"));
 X=subi(lead,i0)/(ut-subi(rho,i0))-subi(off,i0);
 Y=subi(lead,i0)*V/(ut-subi(rho,i0))^2;
 if(!ellisoncurve(Es[k],[X,Y]),error("map"));
 return(formal(Es[k],[X,Y],M[k]));
};
if(M!=[24,36]||kronecker(2,p)!=-1,error("counts/inf"));
pvals=List();pairs=List();
{for(a=0,p-1,
 if(!isok(2*(a^2+1))||!isok(17*(a^2+2*a+5))||!isok(10*(a^2-2*a+5)),next);
 le=vector(2,k,select(v->v*v%p==lift(Mod(subst(Gprep[k],u,a),p)),vector(p,v,v-1)));
 if(!#le[1]||!#le[2],next);
 print("u=",a," y residues=",le);
 for(i=1,#le[1],for(j=1,#le[2],
   if(le[1][i]==0||le[2][j]==0,error("branch need different chart"));
   yy=[le[1][i],le[2][j]];
   fs=vector(2,h,my(ut=a+p*(h+1)+O(p^prec),ll=vector(2,k,liftmap(ut,k,yy[k])));lift(Mod(ll[1]*logs[2]-ll[2]*logs[1],p)));
   slope=lift(Mod(fs[2]-fs[1],p));c=lift(Mod(fs[1]-2*slope,p));
   print("  y=",yy," F offset0=",c," slope=",slope);
   if(slope==0,if(c==0,error("nontransverse survivor")),listput(pairs,[a,yy,lift(Mod(-c/slope,p))]));
 ));
);
print("survivors=",Vec(pairs));
if(Vec(pairs)!=[[7,[1,6],0],[7,[1,23],27],[7,[28,6],27],[7,[28,23],0]],error("unexpected local"));
}
\\ Direct three-primary certificate, without assuming full saturation of Q.
{proj=vector(2,k,M[k]/3^valuation(M[k],3));for(k=1,2,
 EE=ellfromi(Mod(IP[k],p));QQ=apply(t->subi(t,Mod(IP[k],p)),Q);
 aQ=ellmul(EE,QQ,proj[k]);
 if(ellorder(EE,aQ)!=3,error("order3"));
 print("3-primary image of Q, embedding ",k," = ",aQ," order 3");
);
for(k=1,#pairs,rec=pairs[k];Ps=vector(2,j,[subi(lead,Mod(IP[j],p))/(rec[1]-subi(rho,Mod(IP[j],p)))-subi(off,Mod(IP[j],p)),subi(lead,Mod(IP[j],p))*rec[2][j]/(rec[1]-subi(rho,Mod(IP[j],p)))^2]);
 poss=List();
 for(n=0,2,if(prod(j=1,2,my(EE=ellfromi(Mod(IP[j],p)),QQ=apply(t->subi(t,Mod(IP[j],p)),Q));ellmul(EE,QQ,n*proj[j])==ellmul(EE,Ps[j],proj[j])),listput(poss,n)));
 print("3-sieve ",rec," allowed coeff mod3 ",Vec(poss));
 if((#poss>0)!=(rec[3]==0),error("3-sieve failure"));
)}
