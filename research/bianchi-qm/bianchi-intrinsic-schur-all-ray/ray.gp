x;a;z;
read("bianchi-intrinsic-schur-all-ray/input.gp");
CAP=100000;
{
OLD=0;tot=0;removed=0;capped=0;sol=List();
for(j=1,#ROWS,
 lab=ROWS[j][1];D=ROWS[j][2];N=ROWS[j][3];G=ROWS[j][4];T=ROWS[j][5];CAND=ROWS[j][6];
 if(OLD!=D,
   OLD=D;bb=if(D%4,1,0);B=bnfinit(a^2-bb*a+if(bb,(D+1)/4,D/4),1);if(!bnfcertify(B),error("class certificate",D));K=B.nf;b=Mod(a,K.pol);
   OR=List();forprime(l=2,3000,F=idealprimedec(K,l);for(h=1,#F,V=F[h];listput(OR,[l^(V.f),l,V])));OR=vecsort(Vec(OR),[1,2])[1..300];
 );
 if(#T>#OR||OR[#T][1]>3000,error("source order bound",lab));
 J=idealhnf(K,G[1][1]+G[1][2]*b);for(h=2,#G,J=idealadd(K,J,idealhnf(K,G[h][1]+G[h][2]*b)));
 if(idealnorm(K,J)!=N,error("conductor norm",lab));F=idealfactor(K,J);
 REM=List();
 for(ii=1,#CAND,
   p=CAND[ii];m=p^2-1;tot++;P=idealprimedec(K,p);M=idealhnf(K,1);
   for(h=1,#P,M=idealmul(K,M,P[h]));
   for(h=1,matsize(F)[1],V=F[h,1];e=F[h,2];if(V.p!=p && e>=2,M=idealmul(K,M,idealpow(K,V,e\2))));
   RC=bnrinit(B,M,1);cyc=RC.cyc;for(h=1,#cyc,if(bnrisprincipal(RC,RC.gen[h],0)!=Col(vector(#cyc,i,i==h)),error("ray generator basis")));Z=ffprimroot(ffgen([p,2],z));
   TR=vector(m,h,lift(Z^(h-1)+Z^((h-1)*p)));NR=vector(m,h,lift(Z^((h-1)*(p+1))));
   NL=vector(#cyc,h,my(q=idealnorm(K,RC.gen[h]));if(valuation(q,p),error("generator not coprime",lab,p));lift(Mod(q,p)));
   EX=vector(#cyc,h,select(i->(i*cyc[h])%m==0&&NR[i+1]==NL[h],vector(m,k,k-1)));
   nc=prod(h=1,#EX,#EX[h]);
   if(nc>CAP,print(lab," p ",p," CAP ",nc," modulus norm ",idealnorm(K,M)," cyc ",cyc);capped++;listput(REM,p);next);
   H=[[]];for(h=1,#EX,A=List();for(u=1,#H,for(v=1,#EX[h],listput(A,concat(H[u],EX[h][v]))));H=Vec(A));
   if(#H!=nc,error("enumerator",lab,p));
   k=1;checks=0;firstempty=0;
   while(k<=#T&&#H,
     q=OR[k][1];l=OR[k][2];kk=k;while(kk<#T&&OR[kk+1][1]==q,kk++);
     if(l==p||N%l==0,k=kk+1;next);
     for(h=k,kk,if(T[h]^2>4*q,error("Hasse",lab,q,T[h])));
     J1=bnrisprincipal(RC,OR[k][3],0);if(#J1!=#cyc,error("coord1"));t1=lift(Mod(T[k],p));checks++;
     if(kk==k,
       if(k<#OR&&OR[k+1][1]==q,
         J2=bnrisprincipal(RC,OR[k+1][3],0);H=select(v->TR[(sum(h=1,#v,v[h]*J1[h]))%m+1]==t1||TR[(sum(h=1,#v,v[h]*J2[h]))%m+1]==t1,H)
       ,H=select(v->TR[(sum(h=1,#v,v[h]*J1[h]))%m+1]==t1,H))
     ,if(kk!=k+1,error("norm multiplicity"));J2=bnrisprincipal(RC,OR[kk][3],0);t2=lift(Mod(T[kk],p));checks++;
       H=select(v->my(u=TR[(sum(h=1,#v,v[h]*J1[h]))%m+1],w=TR[(sum(h=1,#v,v[h]*J2[h]))%m+1]);(u==t1&&w==t2)||(u==t2&&w==t1),H));
     if(#H==0,firstempty=[q,l,T[k..kk]]);
     k=kk+1;
   );
   if(#H==0,removed++,listput(REM,p));
   print(lab," p ",p," modulus norm ",idealnorm(K,M)," cyc ",cyc," norm-compatible ",nc," checks ",checks," survivors ",#H," cut ",firstempty);
 );
 if(#REM,listput(sol,[lab,Vec(REM)]));
);
print("TOTAL labels ",#ROWS," candidate primes ",tot," removed ",removed," capped ",capped," remaining labels ",#sol," remaining primes ",sum(j=1,#sol,#sol[j][2]));
for(j=1,#sol,print(sol[j]));
}
