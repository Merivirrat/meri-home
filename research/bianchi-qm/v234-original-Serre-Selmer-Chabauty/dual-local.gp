default(parisizemax,1000000000);
read("data-dual.gp"); D=-3131; AA=pollead(D*P); k=AA/2^0; F=k^9/AA*subst(D*P,x,x/k); if(pollead(F)!=1,error("monicity"));
RP=polredabs(P,1);R=subst(RP[1],x,y);th=Mod(subst(lift(RP[2]),x,y),R);T=k*th;NF=nfinit(R);PP=idealprimedec(NF,2);
zz=Mod(-1694213/462505*y^8+8013/92501*y^7+9092583/462505*y^6+4450599/92501*y^5-35022602/462505*y^4-25337339/92501*y^3+181939902/462505*y^2-5201344/92501*y-6868861/92501,R);
issq2(a)={if(a==0,return(1));my(v=valuation(a,2));(v%2==0)&&(lift(Mod(a/2^v,8))==1)};
lsq(a)=prod(j=1,#PP,nfislocalpower(NF,PP[j],a,2));
tag(a)={if(lsq(a),return(0));if(lsq(a/zz),return(1));2};
print("v(T) at each prime",vector(#PP,i,idealval(NF,T,PP[i])));

if(!lsq(zz),error("expected locally trivial z"));for(t=0,6,forstep(b=1,7,2,if(tag(2^t*b-T)!=2,error("admissible integral disk",t,b))));if(tag(-T)!=2,error("admissible x=0"));print("PASS dual: all rational points in infinity disk; local Selmer NONINJECTIVE");

