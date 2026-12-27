read("d2159-basic.gp");
for(i=1,#data,if(data[i][2]=="2.0.2159.1-4.2-b",r=data[i];break));K=Kof(r[1]);a=Mod(y,K.pol);N=nK(K,r[4]);pv=primevec(K,#r[5]);S=idealprimedec(K,2);su=bnfsunit(K,S);g=83-7*a;ck(su[1]==[83-7*y,2]&&matrix(2,2,i,j,idealval(K,su[1][j],S[i]))==[15,1;0,1],"S-unit basis");
validv(t)=t<=-5||t>=9;
surv(sgn,B,C)={my(L=List(),P,F,gg,c,m,n,z,E,q,ap,om,on,allowed);for(m=-B,B,if(validv(m),for(n=-C,C,if(validv(m+15*n),listput(L,[m,n])))));L=Vec(L);print("init ",[sgn,#L]);
 for(i=1,#pv,P=pv[i][5];if(P.p==2,next);F=nfmodprinit(K,P,'t);gg=nfmodpr(K,g,F);c=nfmodpr(K,2,F);om=fforder(c);on=fforder(gg);q=pv[i][1];ap=r[5][i];allowed=matrix(om,on,j,k,z=4+sgn*c^(j-1)*gg^(k-1);if(z==0||z==4,1,E=ellinit([0,z,0,z,0]);(q+1-ellcard(E))^2==ap^2));L=select(v->allowed[(v[1]%om)+1,(v[2]%on)+1],L);print([sgn,P.p,pv[i][2],#L,if(#L<=20,L,[])]);if(!#L,break));L};
for(s=1,2,sgn=[-1,1][s];print("FINAL ",[sgn,surv(sgn,1000,100)]));
