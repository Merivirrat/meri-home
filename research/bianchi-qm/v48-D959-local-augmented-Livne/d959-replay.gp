/* D959 12 genuine targets, local-augmented Livne.
 Data generated from pinned source manifest. */
read("d959-basic.gp");
K=Kof(959);ck(bnfcertify(K)&&K.no==36,"K class");
a=Mod(y,K.pol);S=idealprimedec(K,2);G=[-1,y-17,2,182032*y+5957616];
ck(#Kbasis(K,S)==4,"K(S,2) dimension");
for(m=1,15,d=prod(j=1,4,Mod(G[j],K.pol)^bittest(m,j-1));ck(#nfroots(K,x^2-d)==0,"G independence");for(j=1,matsize(idealfactor(K,d))[1],pr=idealfactor(K,d)[j,1];if(pr.p!=2,ck(idealval(K,d,pr)%2==0,"unram outside 2"))));
/* Construct from the S-unit hit. */
su=bnfsunit(K,S);ck(su[1]==[y-17,2]&&matrix(2,2,i,j,idealval(K,su[1][j],S[i]))==[9,1;0,1],"S-unit basis");
g=(a-17)/512;z=4+g^(-2)/16;ck(z==(33*a+80)/16,"z");
d=370-18*a;T=ellinit([0,d*z,0,d^2*z,0],K);E=ellchangecurve(T,[2,0,0,0]);ck(E[1..5]==[0,159*a+2690,0,1887*a+420545,0]&&ellglobalred(E)[1]==[16,0;0,1],"base model");
ck(E.j==(238623*a-16612303)/64,"j");
print("BASE ",E[1..5]," j ",E.j);
D=idealprimedec(K,5);ck(Set(vector(2,j,ellap(E,D[j])))==[-4,0],"ordinary vs supersingular");
D=idealprimedec(K,3);ck(ellap(E,D[1])==2&&!issquare(Mod(-8,5)),"CN");
pv=primevec(K,25);avec(E)=vector(#pv,j,ellap(E,pv[j][5]));
/* Twelve exact label matches; bit mask applied to fixed global basis. */
map=[["16.1-c",0,0],["32.5-c",0,1],["64.1-c",0,7],["16.1-a",0,10],["32.5-d",0,11],["64.1-a",0,13],["16.5-c",1,0],["32.2-c",1,1],["64.7-a",1,3],["64.7-c",1,9],["16.5-a",1,10],["32.2-d",1,11]];
for(i=1,#map,l=Str("2.0.959.1-",map[i][1]);j=0;for(k=1,#data,if(data[k][2]==l,j=k;break));ck(j,"label exists");r=data[j];aa=if(map[i][2],1-a,a);Ec=ellinit([0,159*aa+2690,0,1887*aa+420545,0],K);m=map[i][3];d=prod(k=1,4,Mod(G[k],K.pol)^bittest(m,k-1));V=ellinit([0,0,0,-Ec.c4*d^2/48,-Ec.c6*d^3/864],K);N=nK(K,r[4]);ck(ellglobalred(V)[1]==N&&avec(V)==r[5],"all signed traces/conductor");ck(sum(k=3,#r[5],r[5][k]%2)==0,"even good odd traces");print("LABEL ",[l,map[i][2],m,N]););
/* Exhaustive local square kernel and exact Kummer image, fixed basis. */
mon(v)={my(w=List());for(m=1,15,if(hammingweight(m)<=3,listput(w,prod(k=1,4,if(bittest(m,k-1),v[k],1)))));Vec(w)};
rr=List();for(i=1,#pv,pr=pv[i][5];if(pr.p!=2,v=vector(4,j,Mod(lsq(K,Mod(G[j],K.pol),pr),2));listput(rr,mon(v))));M=rowmat(Vec(rr),14);ck(matrank(M)==13,"odd-prime rank13");
ck(lift(matker(M))==[0;0;0;0;0;0;0;0;0;1;0;0;0;1],"unique missing cubic x2*x4*(1+x3)");
for(i=1,2,pr=S[i];F=nfmodprinit(K,pr,'t);ar=nfmodpr(K,a,F);ker=List();for(m=0,15,d=prod(j=1,4,Mod(G[j],K.pol)^bittest(m,j-1));if(nfislocalpower(K,pr,d,2),listput(ker,m)));image=List();for(m=0,15,if(sum(j=1,#ker,hammingweight(bitand(m,ker[j]))%2)==0,listput(image,m)));ck(Vec(ker)==if(ar==1,[0,7,10,13],[0,3,9,10]),"local square kernel");ck(Vec(image)==if(ar==1,[0,5,11,14],[0,4,11,15]),"Kummer image");ck(setsearch(Set(Vec(image)),11),"common local mask11");print("LOCAL ",[ar,Vec(ker),Vec(image)]));
v11=vector(4,j,Mod(bittest(11,j-1),2));ck(matrank(rowmat(concat(Vec(rr),[mon(v11)]),14))==14,"augmented full14");
for(i=1,#data,r=data[i];N=nK(K,r[4]);ct=0;for(j=1,2,pr=pv[j][5];ex=idealval(K,N,pr);if((ex==0&&r[5][j]%2)||(ex==1&&abs(r[5][j])==1),ct++;print("TRACE EQUALITY LOCAL TYPE ",[r[2],pv[j][2],ex,r[5][j]])));ck(ct==1,"one eligible local place per label"));
print("D959 REPLAY COMPLETE: all twelve, local augmented rank14; preprint-dependent trace comparison.");
