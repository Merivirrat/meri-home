/* Independent rediscovery/control; earlier v03/v04 already had b/c. */
read("d2159-basic.gp");K=Kof(2159);a=Mod(y,K.pol);N=idealhnf(K,2);ck(bnfcertify(K)&&K.no==60,"K class");
S=idealprimedec(K,2);G=[-1,83-7*y,2,21678703*y+437316942629];ck(#Kbasis(K,S)==4,"K(S,2) dimension");
for(m=1,15,d=prod(j=1,4,Mod(G[j],K.pol)^bittest(m,j-1));ck(#nfroots(K,x^2-d)==0,"basis independence");for(i=1,matsize(idealfactor(K,d))[1],pr=idealfactor(K,d)[i,1];if(pr.p!=2,ck(idealval(K,d,pr)%2==0,"Kummer support"))));
su=bnfsunit(K,S);ck(su[1]==[83-7*y,2]&&matrix(2,2,i,j,idealval(K,su[1][j],S[i]))==[15,1;0,1],"S-unit basis");
g=83-7*a;z=4-g/32;ck(z==(45+7*a)/32,"z");
d=10342*a-300510;T=ellinit([0,d*z,0,d^2*z,0],K);T0=ellchangecurve(T,[1/4,0,0,0]);E=ellchangecurve(T0,[7*a-83,0,0,0]);
ck(E[1..5]==[0,945-13*a,0,-7456*a-56160,0]&&E.j==-112*a-24543/4&&ellglobalred(E)[1]==N,"control model");
pv=primevec(K,25);
avec(E)=vector(25,j,ellap(E,pv[j][5]));
ck(avec(E)==data[2][5],"prior c exact");dt=-a-27;W=ellinit([0,0,0,-E.c4*dt^2/48,-E.c6*dt^3/864],K);ck(ellglobalred(W)[1]==N&&avec(W)==data[1][5],"prior b exact");
for(i=1,2,pr=S[i];lr=elllocalred(E,pr);ck(lr[1]==1&&idealval(K,ellchangecurve(E,lr[3]).disc,pr)==2,"predicted D2");print("mult ",[i,2]));
D=idealprimedec(K,3);ck(Set(vector(2,j,ellap(E,D[j])))==[0,2]&&!issquare(Mod(-12,5)),"genuine/CN");
ck(sum(i=1,#pv,pv[i][3]==19&&abs(avec(E)[i])==4),"Q2 split witness Δ=-60");
mon(v)={my(w=List());for(m=1,15,if(hammingweight(m)<=3,listput(w,prod(k=1,4,if(bittest(m,k-1),v[k],1)))));Vec(w)};
rr=List();r0=0;for(i=1,#pv,pr=pv[i][5];if(pr.p!=2,v=vector(4,j,Mod(lsq(K,Mod(G[j],K.pol),pr),2));listput(rr,mon(v));r1=matrank(rowmat(Vec(rr),14));if(r1>r0,print("LIVNE ",[pr.p,pv[i][2],lift(v),r1]);r0=r1)));
ck(r0==14,"full Livne rank14");print("D2159 CONTROL REPLAY COMPLETE, previously constructed b/c independently strictly identified.");
