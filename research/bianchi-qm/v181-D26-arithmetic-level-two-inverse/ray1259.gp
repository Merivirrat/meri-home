rows=[[3,0,3,0],[3,1,3,-1],[2,-1,4,-4],[5,0,5,0],[5,1,5,0],[7,0,7,2],[7,1,7,2],[17,11,17,-1],[17,7,17,1],[23,18,23,-1],[23,6,23,1],[37,22,37,-4],[37,16,37,-4],[43,35,43,1],[43,9,43,1],[53,46,53,-7],[53,8,53,7],[61,37,61,-9],[61,25,61,-9],[67,63,67,-7],[67,5,67,-7],[71,58,71,-13],[71,14,71,13],[73,55,73,12],[73,19,73,12]];
K=bnfinit(a^2-a+315,1);if(!bnfcertify(K),error("base"));aa=Mod(a,K.pol);NF=K.nf;
P3=select(pr->nfeltval(NF,aa,pr)>0,idealprimedec(NF,3))[1];P2=idealprimedec(NF,2)[1];
R=bnrinit(K,idealmul(NF,P2,idealpow(NF,P3,2)),1);print("Cl=",K.clgp[1]," ray ",R.cyc);
chars=[[1,0],[0,1],[1,1],[1,2]];mis=vector(4);cnt=0;
for(i=1,#rows,p=rows[i][1];r=rows[i][2];t=rows[i][4];if(p==2||(p==3&&r==0),next);prs=idealprimedec(NF,p);pr=if(r==-1,prs[1],select(q->nfeltval(NF,aa-r,q)>0,prs)[1]);l=bnrisprincipal(R,pr,0);for(k=1,4,if((sum(j=1,2,chars[k][j]*l[j])%3==0)!=(t%2==0),mis[k]++));cnt++);
print("rows ",cnt," parity mismatch ",mis);
for(k=1,4,if(!mis[k],c=chars[k];H=mathnf(concat(matid(2)*3,Mat([c[2],-c[1]]~)));print("H ",H," field ",bnrclassfield(R,H,2))));
