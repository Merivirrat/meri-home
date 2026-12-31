read("relative.gp");
th0=dw*(th-t0)^2+ref.a2/3;ash=ref.a4-ref.a2^2/3;DD=W8;
v=select(w->nfmodpr(K,A,w)==0,Vec(idealprimedec(K,2)))[1];if(v.e!=1||v.f!=1,error("not split prime"));
Dnorm=norm(DD);
Npoly(chart)={my(Q0=if(chart,9,-ash-2*th0^2),Q1=-6*th0,Q2=if(chart,-ash-2*th0^2,9),mul=matrix(3,3,i,j,sum(h=0,2,my(q=[Q0,Q1,Q2][h+1]);polcoef(lift(q*th^(j-1)),i-1,y)*x^h)));Dnorm*matdet(mul)};


DISKS=[[1,0,2],[0,3,4],[0,1,4],[0,6,8],[0,2,8],[0,12,16],[0,4,16],[0,8,16],[0,0,16]];
{for(i=1,#DISKS,my(chart=DISKS[i][1],u=DISKS[i][2],m=DISKS[i][3],P=Npoly(chart),F=DD*if(chart,9-6*th0*u-(ash+2*th0^2)*u^2,9*u^2-6*th0*u-ash-2*th0^2),R=norm(F),ord=idealval(K,R,v),unit=R/2^ord,mod8=0,V=subst(P,x,u+m*x));if(polcoef(V,0,x)!=R,error("determinant norm mismatch"));my(bound=vecmin(vector(6,j,my(c=polcoef(V,j,x));if(c,idealval(K,c,v),10^6))));for(j=1,7,if(idealval(K,unit-j,v)>=3,mod8=j));if(bound<=ord+2||mod8==0||ord%2==0&&mod8==1,error("norm disk not excluded"));print(["disk norm",chart,u,m,ord,mod8,bound,1]));}

{for(i=0,15,if(sum(j=1,#DISKS,DISKS[j][1]==0&&(i-DISKS[j][2])%DISKS[j][3]==0)!=1,error("finite cover",i)));if(DISKS[1]!=[1,0,2],error("infinity cover"));}
print("PASS independent norm test on all nine projective residue disks.");
