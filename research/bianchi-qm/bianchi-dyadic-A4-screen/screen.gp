\\ For the 3-division quartic f and its cubic pair-partition resolvent R,
\\ a degree-4 inertia orbit and degree-3 inertia orbit force A4 in PSL2(F3).
x;y;a;
read("bianchi-dyadic-A4-screen/scope-models.gp");
localorbs(K,F,basepri)={
 my(deg=poldegree(F,x),f,fac,rr,B,base,pr,tag,L=List());
 F/=pollead(F,x);fac=nffactor(K,F);
 for(j=1,matsize(fac)[1],f=fac[j,1];
  if(fac[j,2]!=1,error("nonseparable factor"));
  if(poldegree(f,x)==1,
    for(jj=1,#basepri,listput(L,[basepri[jj][1],1,1]));
  ,
    my(n=poldegree(f,x), D=lcm(concat(vector(n,j,vector(#nfalgtobasis(K,polcoef(f,j-1,x)),i,denominator(nfalgtobasis(K,polcoef(f,j-1,x))[i]))))));
    ff=Polrev(vector(n+1,j,D^(n-j+1)*polcoef(f,j-1,x)),x);
    rr=rnfequation(K,ff,1);B=nfinit(rr[1]);base=nfalgtobasis(B,rr[2]);
    for(jj=1,#idealprimedec(B,2),pr=idealprimedec(B,2)[jj];
      tag=if(#basepri==1,0,my(v=nfmodpr(B,base,nfmodprinit(B,pr)));if(v==0,0,if(v==1,1,error("bad split tag"))));
      listput(L,[tag,pr.e\basepri[1][2],pr.f\basepri[1][3]]);
    );
  );
 );
 for(j=1,#basepri,if(sum(k=1,#L,if(L[k][1]==basepri[j][1],L[k][2]*L[k][3],0))!=deg,error("bad relative degree partition",[F,L,basepri])));
 return(vecsort(Vec(L)));
};
{
for(d=1,3,DD=[31,59,4][d];K=nfinit(if(DD==4,y^2+1,y^2-y+(DD+1)/4));bb=Mod(y,K.pol);p2=idealprimedec(K,2);
 pids=vector(#p2,j,[if(#p2==1,0,if(nfmodpr(K,bb,nfmodprinit(K,p2[j]))==0,0,1)),p2[j].e,p2[j].f]);
 S=if(DD==31,S31,if(DD==59,S59,[["Gaussian-control",[0,0,0,-2-a,-1-a]]]));
 nA=0;ncur=0;
 for(j=1,#S,
  E=ellinit(subst(S[j][2],a,bb),K);jv=vector(#p2,i,idealval(K,E.j,p2[i]));cv=vector(#p2,i,elllocalred(E,p2[i])[1]);
  f=elldivpol(E,3);f/=pollead(f,x);aa=polcoef(f,3,x);b=polcoef(f,2,x);c=polcoef(f,1,x);e=polcoef(f,0,x);
  R=x^3-b*x^2+(aa*c-4*e)*x+4*b*e-aa^2*e-c^2;
  if(poldisc(f)==0||poldisc(R)==0,error("inseparable projective field"));
  if(sum(i=1,#p2,cv[i]>0&&jv[i]>=0)==0,
    print(DD,"\t",S[j][1],"\t",pids,"\t",cv,"\t",jv,"\t",[],"\t",[],"\t",[]);next
  );
  O4=localorbs(K,f,pids);O3=localorbs(K,R,pids);
  hit=select(t->sum(k=1,#O4,O4[k][1]==t&&O4[k][2]==4)&&sum(k=1,#O3,O3[k][1]==t&&O3[k][2]==3),vector(#pids,i,pids[i][1]));
  nA+=#hit;if(#hit,ncur++);
  print(DD,"\t",S[j][1],"\t",pids,"\t",cv,"\t",jv,"\t",O4,"\t",O3,"\t",hit);
 );
 print("SUMMARY ",DD," curves ",#S," positive curves ",ncur," positive places ",nA);
);
}
