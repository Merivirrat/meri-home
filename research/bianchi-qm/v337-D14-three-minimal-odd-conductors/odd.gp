rows=apply(eval,readstr("models.txt"));s=Mod(y,y^2+29);K=nfinit(y^2+29);
ck(v,msg)=if(!v,error(msg));
val(z,P)=if(z==0,+oo,idealval(K,z,P));
red(g,m)=Polrev(apply(z->nfmodpr(K,z,m),vector(7,i,polcoef(g,i-1))),x);
prim(g,P,p)={my(v=vecmin(apply(z->val(z,P),Vec(g))));[g/p^v,v]};
minlocal(g,P,p)={my(m=nfmodprinit(K,P),g1=g,tw=0,D,gg,cof,best,dmin,h,r,hh,wv,d,pt);
 pt=prim(g1,P,p);g1=pt[1];tw=pt[2];
 for(step=1,20,D=idealval(K,poldisc(g1),P);gg=red(g1,m);cof=factor(gg);if(D==0,break);
 best=0;dmin=D;for(k=0,matsize(cof)[1],if(k==0,if(6-poldegree(gg)<4,next);h=Pol(vector(7,i,polcoef(g1,i-1)),x);r=0;hh=subst(h,x,p*x),if(poldegree(cof[k,1])!=1||cof[k,2]<4,next);r=nfmodprlift(K,-polcoef(cof[k,1],0),m);hh=subst(g1,x,r+p*x));
 pt=prim(hh,P,p);hh=pt[1];wv=pt[2];d=idealval(K,poldisc(hh),P);if(d<dmin,best=[hh,wv];dmin=d));if(best==0,break);g1=best[1];tw+=best[2]);[g1,tw]};
cubcheck(g,P,p,r,d)={my(m=nfmodprinit(K,P),h,hh,rr,ok=0);
for(j=0,if(d==1,0,p-1),rr=r+j*p;h=subst(g,x,rr+p^d*x)/p^(3*d);
if(vecmin(apply(z->val(z,P),Vec(h)))<0,next);hh=red(h,m);if(poldegree(hh)==3&&poldegree(gcd(hh,deriv(hh)))==0,ok=1;break));ck(ok,"no separable triple at expected integral depth");rr};
cert(g,P,p)={my(m=nfmodprinit(K,P),pt=minlocal(g,P,p),h=pt[1],tw=pt[2],D=idealval(K,poldisc(h),P),rr,fac,gg,d,a,center,co,vv);
 gg=red(h,m);if(D==0,return([tw%2*2,"good after scalar removal",tw%2]));
 if(poldegree(gg)<6,for(a=0,p-1,if(val(subst(h,x,a),P)==0,break));ck(a<p,"no unit infinity change");h=subst(h,x,a+1/x)*x^6;ck(type(h)!="t_RFRAC","not polynomial");gg=red(h,m));
 ck(poldegree(gg)==6&&idealval(K,polcoef(h,6),P)==0,"unit leading");ck(idealval(K,poldisc(h),P)==D,"coordinate disc");
 fac=factor(gg);if(matsize(fac)[1]==2&&fac[1,2]==3&&fac[2,2]==3&&poldegree(fac[1,1])==1&&poldegree(fac[2,1])==1,
 d=D/12;ck(d==1/2||d==1||d==2,"unexpected depth");rr=vector(2,j,nfmodprlift(K,-polcoef(fac[j,1],0),m));
 if(d==1/2,for(j=1,2,co=subst(h,x,rr[j]+x);vv=vector(4,k,val(polcoef(co,k-1),P));ck(vv[1]>=2&&vv[2]==1&&vv[3]>=1&&vv[4]==0,"half-depth cubic"));return([2,"two triples depth 1/2, tame order4",tw%2,rr]));
 rr=apply(r->cubcheck(h,P,p,r,d),rr);return([2*((3*d+tw)%2),"two separable triples depth",d,tw%2,rr]));
 if(matsize(fac)[1]==1&&fac[1,2]==6&&poldegree(fac[1,1])==1&& (D==10||D==20),d=D/30;center=nfmodprlift(K,-polcoef(fac[1,1],0),m);co=subst(h,x,center+x);vv=vector(7,k,val(polcoef(co,k-1),P));ck(vv[1]==6*d&&sum(k=1,7,vv[k]<(7-k)*d)==0,"depth Newton");return([2,"single sextuple depth cubic tame",d,tw%2,center]));
 error("unclassified model ",[p,D,fac]);};
{for(i=1,#rows,C=rows[i][4];f=Polrev(apply(a->a[1]+a[2]*s,C),x);D=poldisc(f);L=idealfactor(K,D);print("PARAM ",rows[i][1]);N=1;for(j=1,matsize(L)[1],P=L[j,1];p=P.p;if(p==2,next);ans=cert(f,P,p);N*=p^(P.f*ans[1]);print("prime ",p," ",P[2]," e,f ",[P.e,P.f]," -> ",ans));print("odd conductor norm ",N));}
B=bnfinit(y^2+29,1);ck(bnfcertify(B),"class group");
G=B.clgp[3][1];P2=idealprimedec(K,2)[1];
{for(i=1,#rows,C=rows[i][4];f=Polrev(apply(a->a[1]+a[2]*s,C),x);D=poldisc(f);L=idealfactor(K,D);Id=idealhnf(B,1);N=1;S=List();for(j=1,matsize(L)[1],P=L[j,1];p=P.p;if(p==2,next);ans=cert(f,P,p);if(ans[1]==0,next);if(ans[2]=="two separable triples depth"||ans[2]=="good after scalar removal",Id=idealmul(B,Id,P);listput(S,P),N*=p^(P.f*ans[1])));
cl=bnfisprincipal(B,Id,0)[1];if(cl%2,Id=idealmul(B,Id,P2));ok=0;for(n=0,5,J=idealmul(B,Id,idealpow(B,G,2*n));if(bnfisprincipal(B,J,0)[1]==0,ok=1;break));ck(ok,"class correction");b=nfbasistoalg(B,bnfisprincipal(B,J)[2]);ck(idealhnf(B,b)==J,"generator");fac=idealfactor(B,b);for(j=1,matsize(fac)[1],P=fac[j,1];if(P.p==2,next);ck(fac[j,2]%2==sum(k=1,#S,S[k]==P),"twist support wrong"));for(j=1,#S,ck(idealval(B,b,S[j])%2==1,"scalar not removed"));print("parameter ",rows[i][1]," gamma ",b," odd minimal norm ",N," factor ",factor(N)););}
print("ALL PASS");
