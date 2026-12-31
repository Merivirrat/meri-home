default(parisize,500000000);
F=bnfinit(y^3-3,1);h=Mod(y,F.pol);c=124/27;
Z=[9*x^2-3*x+1,19*x^2+6*x+7];Y=[64*x/3-32/9,(1915*x-1607)/361];
normcurve(t)=-243*t^6+286*t^3-27;
E=ellinit([0,-27,0,-18*c,-3*c^2]);if(!bnfcertify(F)||F.no!=1,error("F"));
pt(t,v)=[c*h*t/(h*t-1)^2,c*v/(3*(h*t-1)^3)];
lev(t)=if(type(t)=="t_POLMOD",lift(t),t);
{PP=vector(2);for(i=1,2,my(t=Mod(x,Z[i]),tc=-polcoef(Z[i],1)/polcoef(Z[i],2)-t,v=subst(Y[i],x,t),vc=subst(Y[i],x,tc));if(v^2!=normcurve(t)||vc^2!=normcurve(tc),error("bad divisor"));my(PP0=pt(t,v),QQ0=pt(tc,vc));my(P=apply(lev,elladd(E,PP0,QQ0)));if(#P!=2||!ellisoncurve(E,P),error("calc points"));PP[i]=P;print("P",i,": ",P));}
eps=F.fu[1];
padlog(hh,P,p,m)={my(Q=ellmul(E,apply(a->subst(lift(a),y,hh),P),m),tt=-Q[1]/Q[2]);if(valuation(tt,p)<1,error("not in kernel"));return(Mod(lift(tt/p),p));};
{forprime(p=11,197,if(E.disc%p==0||p==31,next);my(v=polrootspadic(y^3-3,p,12));if(#v!=3,next);my(Ep=ellinit(E[1..5],p),m=ellcard(Ep),ap=p+1-m);if(ap%p==0||m%p==0,next);my(L=matrix(3,2,i,j,padlog(v[i],PP[j],p,m)),U=vector(3,i,Mod(lift(log(subst(lift(eps),y,v[i]))/p),p)));if(matrank(L)==2&&matsize(matker(Mat([Col([1,1,1]),Col(U)])~))[2]==1,print("p=",p," roots ",apply(a->lift(Mod(lift(a),p)),v)," a=",ap," M=",m," logs ",lift(L)," eps ",lift(U)," char ",lift(matker(Mat([Col([1,1,1]),Col(U)])~)),"\nTrace log sums ",lift([sum(i=1,3,L[i,1]),sum(i=1,3,L[i,2])]));break));}
