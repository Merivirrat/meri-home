read("d959-basic.gp");
for(i=1,#data,if(data[i][2]=="2.0.959.1-16.1-a",r=data[i];break));K=Kof(r[1]);a=Mod(y,K.pol);N=nK(K,r[4]);pv=primevec(K,#r[5]);S=idealprimedec(K,2);su=bnfsunit(K,S);g=(a-17)/512;ck(su[1]==[y-17,2]&&matrix(2,2,i,j,idealval(K,su[1][j],S[i]))==[9,1;0,1],"S-unit basis");
surv(m,sgn,B)={my(L=vector(2*B+1,i,i-B-1),P,F,gg,c,n,z,E,q,ap,ord,allowed);for(i=1,#pv,P=pv[i][5];if(P.p==2,next);F=nfmodprinit(K,P,'t);gg=nfmodpr(K,g,F);ord=fforder(gg);c=nfmodpr(K,sgn*2^m,F);q=pv[i][1];ap=r[5][i];allowed=vector(ord,j,z=4+c*gg^(j-1);if(z==0||z==4,1,E=ellinit([0,z,0,z,0]);(q+1-ellcard(E))^2==ap^2));L=select(n->allowed[(n%ord)+1],L);if(#L<10,print([m,sgn,P.p,pv[i][2],#L,L]));if(!#L,break));L};
for(i=1,2,m=[-4,8][i];for(s=1,2,sgn=[-1,1][s];print("FINAL ",[m,sgn,surv(m,sgn,100000)])));
