default(parisizemax,4000000000);
B=bnfinit(y^2-y+8,1);if(!bnfcertify(B)||B.no%2==0,error("K class"));Q2=idealprimedec(B,2);Q5=idealprimedec(B,5);PS=[3,7,11,13,17,19,23,29,31,37,41];
rank3(C,ps)={my(M=matid(poldegree(C.pol)),S=idealprimedec(C,2),R,ix,W=List());for(i=1,#S,M=idealmul(C,M,S[i]));R=bnrinit(C,M,1);ix=select(i->R.cyc[i]%3==0,vector(#R.cyc,i,i));if(#ix==0,return([0,0,0]));for(i=1,#ps,my(Q=idealprimedec(C,ps[i]));for(j=1,#Q,listput(W,vecextract(bnrisprincipal(R,Q[j],0),ix)));if(matrank(Mat(Vec(W))*Mod(1,3))==#ix,return([#ix,#ix,i])));[#ix,matrank(Mat(Vec(W))*Mod(1,3)),#ps]};
for(k=1,2,S=Set(concat(Q2,[Q5[k]]));G=concat(apply(z->Mod(z,B.pol),bnfsunit(B,S)[1]),[-1]);if(#G!=4,error("rank"));z=rank3(B,PS);print("base ",[k,z]);if(z[1]!=z[2],error("base rank"));for(m=1,2^#G-1,d=prod(i=1,#G,G[i]^bittest(m,i-1));C=bnfinit(polredabs(rnfequation(B,x^2-d)),1);if(!bnfcertify(C),error("BNF"));z=rank3(C,PS);if(z[1]!=z[2],error("rank"));print([k,m,z,C.disc])));
print("PASS");
