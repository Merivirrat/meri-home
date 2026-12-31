default(parisizemax,2000000000);
K=bnfinit(w^2-w+8,1);a=Mod(w,K.pol);read("known-models.gp");read("recovered.gp");
cv(e)=Mod(subst(lift(e),y,w),K.pol);
short(E)=[-E.c4/48,-E.c6/864];
{for(i=1,#R,my(rr=R[i],lab=rr[2],ix=0);for(k=1,#Labs,if(Labs[k]==lab,ix=k;break));if(!ix,error("unknown label",lab));my(F=ellinit(Models[ix],K),known=short(F),E=ellinit([cv(rr[5]),cv(rr[6])],K),IA=ellisomat(E),ok=0);if(ellglobalred(E)[1]!=Jv[ix],error("conductor",lab));for(k=1,#IA[1],my(m=IA[1][k][1],u2=(known[2]/m[2])/(known[1]/m[1]),u);if(nfeltispower(K,u2,2,&u),u=nfbasistoalg(K,u);if(m[1]*u^4==known[1]&&m[2]*u^6==known[2],my(mp=IA[1][k][2],X=mp[1],Y=polcoef(mp[2],1,y),Z=mp[3],f=x^3+E.a4*x+E.a6);if(mp[2]!=y*Y||f*Y^2!=X^3+m[1]*X*Z^4+m[2]*Z^6,error("rational map identity",lab));if(poldegree(X)<=2*poldegree(Z)||poldegree(X)<1,error("not a nonconstant infinity-preserving map",lab));print(["MAP STRICT",lab,rr[3],IA[2][1,k],u]);ok=1;break)));if(!ok,error("no isogeny",lab)););}
