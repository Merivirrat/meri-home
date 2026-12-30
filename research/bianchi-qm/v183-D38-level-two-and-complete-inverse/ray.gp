rows=[[3,0,3,0],[3,1,3,-1],[2,-1,4,-4],[5,3,5,0],[7,6,7,2],[7,2,7,2],[13,11,13,4],[13,3,13,4],[23,17,23,-3],[23,7,23,3],[29,24,29,4],[29,6,29,-4],[31,23,31,3],[31,9,31,3],[37,21,37,-5],[37,17,37,-5],[53,43,53,-9],[53,11,53,9],[59,42,59,2],[59,18,59,-2],[61,35,61,-11],[61,27,61,-11],[79,68,79,-11],[79,12,79,-11],[83,82,83,3],[83,2,83,-3]];
K=bnfinit(a^2-a+579,1);if(!bnfcertify(K),error("base"));aa=Mod(a,K.pol);NF=K.nf;
P3=select(pr->nfeltval(NF,aa,pr)>0,idealprimedec(NF,3))[1];P2=idealprimedec(NF,2)[1];
R=bnrinit(K,idealmul(NF,P2,idealpow(NF,P3,2)),1);print("Cl=",K.clgp[1]," ray ",R.cyc);
chars=[[1,0],[0,1],[1,1],[1,2]];mis=vector(4);cnt=0;
for(i=1,#rows,p=rows[i][1];r=rows[i][2];t=rows[i][4];if(p==2||(p==3&&r==0),next);prs=idealprimedec(NF,p);pr=if(r==-1,prs[1],select(q->nfeltval(NF,aa-r,q)>0,prs)[1]);l=bnrisprincipal(R,pr,0);for(k=1,4,if((sum(j=1,2,chars[k][j]*l[j])%3==0)!=(t%2==0),mis[k]++));cnt++);
print("rows ",cnt," parity mismatch ",mis);
for(k=1,4,if(!mis[k],c=chars[k];H=mathnf(concat(matid(2)*3,Mat([c[2],-c[1]]~)));print("H ",H," field ",bnrclassfield(R,H,2))));
