{
read("bianchi-mod5-paley-conic/d3-jmap-data.gp");
read("bianchi-mod5-paley-conic/d3-reference-data.gp");
read("bianchi-mod25-hecke-D3/field-pre-data.gp");
nf=nfinit(newP);K=nfinit(y^2-y+1);ww=Mod(y,y^2-y+1);wf=Mod(iz,newP);
E0=ellinit([1+ww,1,1,0,0],K);jj=E0.j;
if(ER1!=E0[1..5] || NR1!=73 || NR2!=3139,error("original model not recovered/new model norm"));
for(k=1,2,D=if(k==1,D1,D2);H=if(k==1,H1,H2);cc=if(k==1,c1,c2);
 roots=nfroots(K,1728*H^3-jj*cc*D^5);
 if(k==1 && #roots!=0 || k==2 && roots!=[ww]~,error("orientation calibration"));
 print("original j preimages orientation ",k,": ",roots);
);
A=subst(lift(-E0.c4/48),y,wf);B=subst(lift(-E0.c6/864),y,wf);b2=subst(lift(E0.b2),y,wf);
u=Mod(thx,newP)+b2/12;
u2=(u^4-2*A*u^2-8*B*u+A^2)/(4*(u^3+A*u+B));
if(u2-b2/12!=Mod(subst(thx,z,-z),newP),error("doubling not z->-z"));
print("PASS actual doubling is the specified abstract involution");
E2=ellinit(ER2,K);if(idealnorm(K,ellglobalred(E2)[1])!=3139,error("bad E2 norm"));
f=elldivpol(E2,5);fF=Polrev(vector(13,j,subst(lift(polcoef(f,j-1)),y,wf)),x);
cf=nffactor(nf,fF);deg=vecsort(vector(matsize(cf)[1],i,poldegree(cf[i,1])));
if(deg!=[1,1,10],error("unexpected E2 division-field factors"));
print("E2 5-division over original residual field: ",deg);
f1=select(q->poldegree(q)==1,Vec(cf[,1]));xx=-polcoef(f1[1],0);
if(subst(fF,x,xx)!=0,error("xP root"));
xx=lift(xx);
write("bianchi-mod5-paley-conic/d3-E2-x.gp","thx2=",xx,";");
print("PASS posthoc model/orientation/doubling/division-field checks");
}
