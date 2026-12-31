read("reverse9.gp");
s=3*th/2;
red(v)=liftint(v);
{for(v=1,2,my(kp=idealprimedec(Kz,73)[v],r=idealhnf(Kz,kp)[1,2],PS=select(P->nfmodpr(TT,aT+r,P)==0,Vec(idealprimedec(TT,73))),xv=apply(P->nfmodpr(TT,s,P),PS),dv=apply(P->nfmodpr(TT,D9,P),PS));if(#PS!=4||#Set(xv)!=4,error("not split"));print(["split",r,xv,dv]);my(sol=List(),inc=Set(xv));for(k=0,73,for(c=1,72,if(prod(i=1,4,my(d=dv[i]*c*if(k==73,1,k-xv[i]));d==0||d^24==1),listput(sol,[k,c]);break)));print(["residue solutions",r,Vec(sol)]))}
