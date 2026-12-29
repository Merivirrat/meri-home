b=bnfinit(y^4-y^3+148*y^2+147*y+21609,1);nf=b.nf;
if(!bnfcertify(b),error("class certificate"));
S=concat(idealprimedec(b,2),idealprimedec(b,3));su=bnfsunit(b,S);
print("FIELD ",b.pol," disc ",b.disc," class ",b.cyc," Sclass ",su[5][2]);
if(#su[5][2],error("need ext basis"));
U=concat(concat([b.tu[2]],b.fu),su[1]);
print("basis ",apply(lift,U));
print("valuations ",matrix(#S,#U,i,j,nfeltval(nf,U[j],S[i])));
wK=nfroots(b,x^2+1767)[1];
if(wK^2!=-1767||#nfroots(b,x^2+3)!=2,error("wrong field"));
print("wK ",wK);
cs=[[-17199099212589,869898729150],[52792320478140,678927438486],[19643363341101,-755298546750],[-10182744122040,-170917039436],[-1473670658115,43710447330],[176948970300,3825470550],[7296163875,-169177250]];
traces(p,wk)={
 my(d=lift(Mod(-4190*((1+wk)/2)-59750,p)),cc=vector(7,i,lift(Mod(d*(cs[i][1]+wk*cs[i][2]),p))),f=Mod(1,p)*Polrev(cc),n);
 if(poldegree(f)<5||poldegree(gcd(f,deriv(f)))>0,return([]));
 n=p+sum(i=0,p-1,kronecker(lift(subst(f,x,i)),p))+if(poldegree(f)==6,1+kronecker(cc[7],p),1);
 if((p+1-n)%2,error("odd trace"));return([(p+1-n)/2,n])
};
rows=List();rhs=List();probes=List();
{forprime(p=5,1800,
 if(p%3!=1||kronecker(-1767,p)!=1,next);
 pp=idealprimedec(b,p);
 for(j=1,#pp,pr=pp[j];if(pr.f!=1||pr.e!=1,next);
  wk=polcoef(nfmodpr(nf,wK,pr).pol,0);tr=traces(p,wk);if(!#tr,next);
  r=vector(#U,i,(1-kronecker(polcoef(nfmodpr(nf,U[i],pr).pol,0),p))/2);
  if(!prod(i=1,#U,r[i]==0||r[i]==1),error("leg invalid"));
  val=tr[1]%3==0;
  listput(rows,r);listput(rhs,val);listput(probes,[p,wk,tr[1]]);
 )
)}
A=Mat(Vec(rows)~)*Mod(1,2);B=Col(Vec(rhs))*Mod(1,2);
v=matinverseimage(A,B);if(type(v)!="t_COL"||A*v!=B||matrank(A)!=#U||#U!=6,error("no unique sign"));
print("sign rank ",matrank(A)," rows ",#rows," vector ",lift(v));
d=prod(i=1,#U,U[i]^lift(v[i]));
print("SIGN discriminant ",d);
if(v==Col(vector(#U,i,0)),error("trivial sign"));
print("sign check ",A*v==B);
for(i=1,#rows,print(probes[i]," ",rows[i]," val ",rhs[i]));
