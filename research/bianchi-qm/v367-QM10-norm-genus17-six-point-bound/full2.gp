hc(v,w,pr)=(1-nfhilbert(H,v,w,pr))/2;
rndh()=nfbasistoalg(H,Col(vector(9,i,random(13)-6)));
globalA=a0;e1=12*a0;e2=4*a0*(4-k^2);if(e1+e2!=2*aa||e1*e2!=bp,error("split roots"));if(setminus(setunion(sup(e1),setunion(sup(e2),sup(e1-e2))),[2,3,7,31])!=[],error("bad support"));
du(pr)={my(rd=2+if(pr.p==2,pr.e*pr.f,0),ls=[nfbasistoalg(H,pr[2]),-1]);for(it=1,100,my(M=Mod(matrix(#ls,#ls,i,j,hc(ls[i],ls[j],pr)),2));if(matrank(M)==rd,my(id=matindexrank(M)[1]);return(vector(rd,j,ls[id[j]])));my(s=rndh());if(s,ls=concat(ls,[s])));error("dual");};
imgs(pr,U)={my(rd=#U,MM=Mod(matrix(2*rd,0),2),RR=Mod(matrix(0,2*n),2),pi=nfbasistoalg(H,pr[2]),ys=[0,e1,e2],ts=[e1*e2,-e1;e1,e1*(e1-e2);e2,e2-e1]);for(it=1,12000,if(matrank(MM)==rd,break);my(d0,d1);if(it<=3,d0=ts[it,1];d1=ts[it,2],my(j=random(3)+1,v=rndh());if(v==0,next);my(z=ys[j]+v*pi^(random(17)-5)*([1,e1,e2][random(3)+1]));if(z==0||z==e1||z==e2,next);d0=z;d1=z-e1;my(cc=Mod(Col(concat(apply(u->hc(d0,u,pr),U),apply(u->hc(d1,u,pr),U))),2));if(matrank(concat(MM,cc))==matrank(MM),next);if(!nfislocalpower(H,pr,d0*d1*(z-e2),2),next));my(vec=Mod(Col(concat(apply(u->hc(d0,u,pr),U),apply(u->hc(d1,u,pr),U))),2));if(matrank(concat(MM,vec))>matrank(MM),MM=concat(MM,vec);RR=matconcat([RR;Mod(Mat(concat(apply(v->hc(d1,v,pr),V),apply(v->hc(d0,v,pr),V))),2)])));print("local ",[pr.p,pr.e,pr.f,matrank(MM),rd]);RR};
setrand(20270101);G=Mod(matid(2*n),2);for(j=1,#S,my(RR=imgs(S[j],du(S[j]))*G);if(RR!=0*RR,G=G*matker(RR));print("upper ",matsize(G)[2]));
sg(v)=nfeltembed(H,v,1)<0;
for(j=1,2,my(ls=if(j==1,[e1*e2,-e1],[e1,e1*(e1-e2)]),row=Mod(Mat(concat(apply(v->sg(ls[2])*sg(v),V),apply(v->sg(ls[1])*sg(v),V))),2)*G);if(row!=0*row,G=G*matker(row)));
print("full Sel2 upper ",matsize(G)[2]," rank upper after subtracting 2-torsion ",matsize(G)[2]-2);
