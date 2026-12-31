read("jac.gp");
t0=Mod(nfgaloisconj(TT)[3],TT.pol);inv(v)=Mod(subst(lift(v),y,t0),TT.pol);
w0=R+t0;wpol=minpoly(w0,x);W0=polredbest(wpol,1);K04=subst(W0[1],x,z);B0=bnfinit(K04,1);if(!bnfcertify(B0),error("base"));listw=nfroots(TT,subst(K04,z,x));w=select(uu->inv(uu)==uu,listw)[1];if(minpoly(w,z)!=K04,error("generator"));
proj(v)={my(WW=matrix(8,4,i,j,polcoef(lift(w^(j-1)),i-1)),u=matsolve(WW,Col(vector(8,i,polcoef(lift(v),i-1)))));if(WW*u!=Col(vector(8,i,polcoef(lift(v),i-1))),error("not F0"));Mod(sum(i=1,4,u[i]*z^(i-1)),K04)};
if(!nfeltispower(TT,inv(nu)/nu,3,&rh),error("not invariant"));rh=nfbasistoalg(TT,rh);hh=1+1/rh;if(!hh,hh=aT);if(inv(hh)/hh!=rh,error("H90"));nu4=proj(nu/hh^3);print(["F0",B0.pol,B0.disc,B0.sign,B0.cyc,"w mapping",w,"nu4",nu4]);
S0=concat(Vec(idealprimedec(B0,2)),Vec(idealprimedec(B0,3)));BS0=bnfsunit(B0,S0);
if(B0.no%3==0||B0.tu[1]%3==0,error("class units cubic"));G0=concat(B0.fu,BS0[1]);GG0=List();for(m=0,3^#G0-1,my(cc=prod(i=1,#G0,G0[i]^((m\3^(i-1))%3)),u);if(nfeltispower(B0,nu4/cc,3,&u),u=nfbasistoalg(B0,u);listput(GG0,[m,cc,u])));if(#GG0!=1,error("reduction"));desc=GG0[1][2];scale0=hh*subst(lift(GG0[1][3]),z,w);if(scale0^3*subst(lift(desc),z,w)!=nu,error("field reduction"));print(["reduced nu",desc,"absolute norm",norm(desc),"Ssize",#S0,"Sunits",#G0]);
