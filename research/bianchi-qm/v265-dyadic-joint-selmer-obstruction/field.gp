read("input.gp");
DD=(137*a-324)*r^2+(-312*a+424)*r-177*a-1780;
MK=rnfequation(NF,x^2-DD,1); prH=polredabs(MK[1],1); polH=prH[1];xp=prH[2];sY=subst(lift(MK[2]),x,xp);sD=xp-MK[3]*sY;HB=bnfinit(polH,1);hh(u)=subst(lift(u),y,sY);
if(sD^2!=hh(DD)||!nfeltispower(NF,-getmodel(1)/DD,2)||!nfeltispower(NF,-getmodel(2)/DD,2),error("wrong edge field"));
HTB=concat(vector(6,i,sY^(i-1)),vector(6,i,sD*sY^(i-1)));HM=matrix(12,12,i,j,polcoef(lift(HTB[j]),i-1));
nn(v)={my(s=matsolve(HM,Col(vector(12,i,polcoef(lift(v),i-1)))),u=sum(i=1,6,s[i]*r^(i-1)),w=sum(i=1,6,s[6+i]*r^(i-1)));u^2-DD*w^2};
if(type(CERTCLASS)=="t_INT"&&CERTCLASS==0,print(["edge field; S-class proof below, direct full-H certificate not repeated",polH,"disc",HB.disc,"cl",HB.cyc]),if(!bnfcertify(HB),error("degree 12 class group unproved"));print(["certified edge field",polH,"disc",HB.disc,"cl",HB.cyc]));
