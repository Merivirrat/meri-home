\\ Deterministic replay of rank-one certificate, PARI/GP 2.17.2.
\\ All local squareclasses are tested directly using nfislocalpower, rather
\\ than the discovery script's idealstar logarithms.
P=y^6+2*y^5+y^4-188*y^3-169*y^2+190*y+9311;
bn=bnfinit(P,1); if(!bnfcertify(bn),error("uncertified BNF"));
nf=bn.nf; b(v)=nfbasistoalg(nf,Col(v));
if(nf.disc!=-202916656 || nf.sign!=[0,3] || bn.clgp.cyc!=[3],error("field data"));
a=Mod((y^3+y^2+y-89)/(2*y+10),P); w=2*a-1; j=(-787+168*w)/1849;
if(w*w!=-19,error("K embedding"));
z=nfroots(nf,x^3+4*j*x-4*j*j)[1]; if(z^3+4*j*z-4*j*j,error("resolvent"));
eps=b([-4,1,-2,0,-1,1]); if(eps!=1/bn.fu[2],error("unit basis"));
if(!#nfroots(nf,x^2-z/eps),error("twist square"));
S=concat(idealprimedec(nf,2),idealprimedec(nf,3));
if(#S!=2 || [S[1].e,S[1].f,S[2].e,S[2].f]!=[3,2,1,6],error("S decomposition"));
su=bnfsunit(bn,S); if(su[5][1]!=3,error("S class group"));
gens=concat([bn.tu[2]],concat(bn.fu,su[1]));
expected=vector(5,i,b([[-1,0,0,0,0,0],[1,1,0,0,1,-1],[0,1,0,0,0,1],[1,-1,1,0,0,0],[3,0,0,0,0,0]][i]));
if(gens!=expected,error("global S generators"));
GP=vector(32,i,prod(k=1,5,if(bittest(i-1,k-1),gens[k],1)));
print("Certified field discriminant ",nf.disc,", signature ",nf.sign,", class group ",bn.clgp.cyc,", S class ",su[5][1]);
print("Twist z/eps square, eps unit: ", nfalgtobasis(nf,eps));
print("Global S-unit squareclasses dimension 5");
W2=[[-185212940,56301181,187731758,127161800,-115331501,49582717],[-3024,-1589,1004,2198,1545,9],[-2260,-1261,400,782,2297,-631],[-662,-877,2748,4026,693,1631],[-1347065633983/313243941124,175295261287/156621970562,-310626588541/156621970562,-10030195356/78310985281,-309720322935/313243941124,69357722728/78310985281],[358,91,-32,-58,-613,-55]];
W3=[[0,18,78,-54,-57,30]];
\\ Build a local squareclass basis iteratively from given elements by actual
\\ square tests; classid returns its binary mask among current products.
classid(t,pr,prods)={for(i=1,#prods,if(nfislocalpower(nf,pr,t/prods[i],2),return(i-1))); -1};
localverify(pr,ws)={
 my(pairs=[[-3,-eps],[eps,1]],prods=[1],v,t,code,mask,n,imgs,globalids,i,k);
 for(i=1,#ws,t=b(ws[i]);if(t==0||t==eps||t==-3*eps,error("zero factor"));
  if(!nfislocalpower(nf,pr,t*(t-eps)*(t+3*eps),2),error("nonlocal point"));
  pairs=concat(pairs,[[t,t-eps]]);
 );
 for(i=1,#pairs,for(k=1,2,t=pairs[i][k];if(classid(t,pr,prods)==-1,prods=concat(prods,vector(#prods,jj,prods[jj]*t)))));
 for(i=1,#gens,t=gens[i];if(classid(t,pr,prods)==-1,prods=concat(prods,vector(#prods,jj,prods[jj]*t))));
 n=#prods; code=vector(#pairs,i,classid(pairs[i][1],pr,prods)+n*classid(pairs[i][2],pr,prods));
 imgs=Set(vector(2^#code,i,fold_xor(code,i-1)));
 if(#imgs!=2^(2+if(pr.p==2,pr.e*pr.f,0)),error("local image size"));
 globalids=vector(32,i,classid(GP[i],pr,prods));if(vecmin(globalids)<0,error("global class missing"));
 print("Local p=",pr.p," squareclasses generated=",n," Kummer classes=",#imgs);
 return([n,imgs,globalids]);
};
fold_xor(v,i)={my(t=0);for(k=1,#v,if(bittest(i,k-1),t=bitxor(t,v[k])));t};
LV=[localverify(S[1],W2),localverify(S[2],W3)];
V=List();for(i=1,32,for(k=1,32,ok=1;for(ii=1,2,if(!setsearch(LV[ii][2],LV[ii][3][i]+LV[ii][1]*LV[ii][3][k]),ok=0;break));if(ok,listput(V,[i-1,k-1]))));
want=concat(vector(4,i,vector(8,k,[[0,4,17,21][i],k-1])));
if(Vec(V)!=want,error("Selmer enumeration"));
print("Selmer class pairs ",Vec(V)," exact dimension 5");
\\ Cassels pairing on (1,u,u) and (1,bp,bp) (mask pairs (0,2),(0,4)).
u=gens[2]; bp=gens[3]; if(!setsearch(Set(Vec(V)),[0,2])||!setsearch(Set(Vec(V)),[0,4]),error("not Selmer"));
A0=b([-15,23/2,-25/2,2,-1,-1/2]); A1=b([3/2,-11/2,3,-5/2,-1,5/2]);
B0=b([-8,-11/2,95/2,18,-33/2,5]); B1=b([-130,-107/2,60,167/2,171/2,-17/2]);
if(A0^2-u*A1^2!=eps || B0^2-u*B1^2!=-3*eps,error("norm conics"));
if(vector(4,i,denominator(nfalgtobasis(nf,[A0,A1,B0,B1][i])))!=[2,2,2,2],error("integral outside 2"));
U2=[[-39413/12167,-25493/24334,14015/24334,-11651/12167,-67885/24334,19286/12167],[3876232/279841,-6631747/559682,2818845/279841,211333/559682,-516107/559682,-911217/559682],[2109522/279841,-605667/559682,516213/279841,2151149/559682,2122345/559682,1006463/559682]];
U3=[[-5/9,-4/27,2/27,5/9,14/27,-2/27],[682685498/9,432969782/3,-332329231/3,-4814527232/27,410476309/3,4806802549/27],[-11413307/9,35561434/3,282732850/3,3315009953/27,-191806360/3,-638444701/27]];
pairlocal(pr,vec)={
 my(U=vector(3,i,b(vec[i])),k2=nfeltval(nf,2,pr),t2=(U[1]^2-eps)/u,t3=(U[1]^2+3*eps)/u,err2,err3,d2,d3,L2,L3,margin2,margin3,s2,s3);
 err2=nfeltval(nf,U[2]^2-t2,pr);err3=nfeltval(nf,U[3]^2-t3,pr);
 d2=k2+nfeltval(nf,U[2],pr);d3=k2+nfeltval(nf,U[3],pr);
 if(err2<=2*d2||err3<=2*d3,error("Hensel"));
 L2=-B0*U[1]+u*B1*U[3]-3*eps;L3=A0*U[1]-u*A1*U[2]-eps;
 margin2=nfeltval(nf,u*B1,pr)+err3-d3-nfeltval(nf,L2,pr);
 margin3=nfeltval(nf,u*A1,pr)+err2-d2-nfeltval(nf,L3,pr);
 if(margin2<=2*k2||margin3<=2*k2,error("Hilbert symbol not stable"));
 s2=nfhilbert(nf,L2,bp,pr);s3=nfhilbert(nf,L3,bp,pr);
 print("Pairing p=",pr.p," Hensel error valuations ",[err2,err3]," derivative valuations ",[d2,d3]," relative margins ",[margin2,margin3]," symbols ",[s2,s3]);
 return(s2*s3);
};
if(pairlocal(S[1],U2)*pairlocal(S[2],U3)!=-1,error("pairing trivial"));
print("Cassels pairing nontrivial: rank <= 5-2-2 = 1");
\\ Independent check of supplied point and torsion bound.
E=ellinit([0,2*eps,0,-3*eps^2,0],nf);
Q=[b([48/5,-122/25,154/25,-16/25,43/25,-23/25]),b([1109/125,563/25,-1669/125,1144/125,1768/125,-2452/125])];
if(!ellisoncurve(E,Q)||Q[2]==0,error("Q point"));
ord5=vector(#idealprimedec(nf,5),i,ellcard(E,idealprimedec(nf,5)[i]));
ord17=vector(#idealprimedec(nf,17),i,ellcard(E,idealprimedec(nf,17)[i]));
ord23=vector(#idealprimedec(nf,23),i,ellcard(E,idealprimedec(nf,23)[i]));
if(!setsearch(Set(ord5),8)||!setsearch(Set(ord17),20)||!setsearch(Set(ord23),16),error("torsion reduction"));
print("Orders at 5,17,23 ",[ord5,ord17,ord23],"; Q non-torsion (all torsion exponent 2)");
print("EXACT rank E(L)=1; Sha(E/L)[2] dimension 2, independent of finiteness of Sha");
