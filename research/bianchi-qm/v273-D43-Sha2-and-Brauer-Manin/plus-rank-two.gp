read("point-direct.gp");B4=bnfinit(f0,1);E1=ellinit([0,bu],B4);if(#nfroots(B4,x^3+bu),error("rational 2-torsion"));
ZZ=zet;M1=x^3+(ZZ^3-2*ZZ^2+15)*x-ZZ-2;M3=x^3+(ZZ^2-3*ZZ+6)*x-ZZ^2+4*ZZ-8;
C1=b4([-84090381,-2852192,-38067030,-22834993])/3;C3=b4([-22433523,-1133869,-10876260,-6230291])/3;
DT1=[b4([19,-14,5,-6])/88,b4([5629,206,2579,1534])/88];DT3=[b4([79,3,-16,50])/259,b4([32360,-1748,9150,7731])/259];
cpt(gx,Pt)={my(t=Pt[1],W=Pt[2]);if(subst(gx,x,t)!=W^3,error("not cubic point"));my(AB=vector(4,i,polcoef(gx,4-i)),A=AB[1],B=AB[2],C=AB[3],D=AB[4],hes=(B^2-3*A*C)*x^2+(B*C-9*A*D)*x+C^2-3*B*D,bc=16*poldisc(gx),hs,yr);if(!nfeltispower(B4,bc/bu,6,&hs),error("wrong Jacobian"));hs=nfbasistoalg(B4,hs);my(xr=4*subst(hes,x,t)/W^2/hs^2,bdual=-27*bu);if(!nfeltispower(B4,xr^3+bdual,2,&yr),error("not descended"));yr=nfbasistoalg(B4,yr);my(p=[(xr^3+4*bdual)/(9*xr^2),yr*(xr^3-8*bdual)/(27*xr^3)]);if(!ellisoncurve(E1,p),error("not elliptic"));p;};
Q1=cpt(C1*M1,DT1);Q3=cpt(C3*M3,DT3);print(["two plus points",apply(z->nfalgtobasis(B4,z),Q1),apply(z->nfalgtobasis(B4,z),Q3)]);rows=Mod(matrix(0,2),2);found=List();
{forprime(p=5,500,if(p==43,next);my(qs=select(v->v.f==1,Vec(idealprimedec(B4,p))));for(k=1,#qs,my(q=qs[k]);if(idealval(B4,Q1[1],q)<0||idealval(B4,Q3[1],q)<0,next);my(a=nfmodpr(B4,Q1[1],q),b=nfmodpr(B4,Q3[1],q),w=nfmodpr(B4,bu,q));for(j=0,p-1,if(j^3+w||a==j||b==j,next);my(row=Mod(Mat([!issquare(a-j),!issquare(b-j)]),2),r1=matconcat([rows;row]));if(matrank(r1)>matrank(rows),rows=r1;listput(found,[p,k,j,lift(row)]);if(matrank(rows)==2,break(3))))));}
print(["finite 2-descent independent image",Vec(found)]);if(matrank(rows)!=2,error("failed independence"));

