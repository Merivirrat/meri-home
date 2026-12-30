rows=[[2,1,2,0],[3,2,3,0],[3,1,3,-1],[5,4,5,-1],[5,1,5,1],[7,4,7,2],[7,3,7,2],[17,9,17,3],[17,8,17,-3],[19,14,19,3],[19,5,19,3],[23,16,23,3],[23,7,23,-3],[31,29,31,3],[31,2,31,3],[43,30,43,7],[43,13,43,7],[53,32,53,5],[53,21,53,-5],[59,41,59,10],[59,18,59,-10],[73,38,73,-5],[73,35,73,-5],[83,49,83,0],[83,34,83,0]];
K=bnfinit(a^2+89,1);if(!bnfcertify(K),error("base"));aa=Mod(a,K.pol);NF=K.nf;
P3=select(pr->nfeltval(NF,aa+1,pr)>0,idealprimedec(NF,3))[1];
R=bnrinit(K,idealpow(NF,P3,2),1);print("Cl=",K.clgp[1]," ray ",R.cyc);
cmb=select(i->R.cyc[i]%3==0,vector(#R.cyc,i,i));print(cmb);
cnt=0;mis=0;for(i=1,#rows,p=rows[i][1];r=rows[i][2];t=rows[i][4];if(p==2||(p==3&&r==2),next);prs=idealprimedec(NF,p);pr=if(r==-1,prs[1],select(q->nfeltval(NF,aa-r,q)>0,prs)[1]);l=bnrisprincipal(R,pr,0);if((l[1]%3==0)!=(t%2==0),mis++);cnt++);
print("rows ",cnt," parity mismatch ",mis);
P=bnrclassfield(R,Mat(3),2);print("absolute ",P);
