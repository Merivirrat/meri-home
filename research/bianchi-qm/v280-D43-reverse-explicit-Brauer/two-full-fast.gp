read("twofield-fast.gp");
if(HB.cyc!=[3],error("odd class not certified"));
embF(v)=subst(lift(v),y,rr0);
if(xi^3+embF(B0)||subst(F.pol,y,rr0),error("field embeddings"));
SF=concat(Vec(idealprimedec(F,2)),Vec(idealprimedec(F,3)));SH=concat(Vec(idealprimedec(HB,2)),Vec(idealprimedec(HB,3)));HS=bnfsunit(HB,SH);HHG=concat([HB.tu[2]],concat(HB.fu,HS[1]));GN=#HHG;if(GN!=HB.sign[1]+HB.sign[2]+#SH,error("Sunit rank"));for(j=1,GN,my(fac=idealfactor(HB,HHG[j]));for(k=1,matsize(fac)[1],if(!setsearch([2,3],fac[k,1].p),error("not S-unit"))));
CU=Mod(matrix(0,GN),2);
{forprime(p=5,3000,my(pr=idealprimedec(HB,p));for(i=1,#pr,if(pr[i].f>2,next);my(row=Mod(Mat(vector(GN,j,!issquare(nfmodpr(HB,HHG[j],pr[i])))),2),tmp=matconcat([CU;row]));if(matrank(tmp)>matrank(CU),CU=tmp);if(matrank(CU)==GN,break(2))));}
if(matrank(CU)!=GN,error("missing S-squareclass basis"));print(["Sunit rank",GN]);
CM=matrix(24,24,k,j,polcoef(lift(rr0^((j-1)%8)*xi^((j-1)\8)),k-1));MI=CM^-1;
Nh(v)={my(cc=MI*Col(vector(24,j,polcoef(lift(v),j-1))));norm(Mod(sum(j=1,24,cc[j]*r^((j-1)%8)*x^((j-1)\8)),x^3+B0))};
NV=apply(Nh,HHG);NC=Mod(matid(GN),2);
{forprime(p=5,500,my(pp=idealprimedec(F,p));for(j=1,#pp,my(q=pp[j]);if(q.f>2,next);my(row=Mod(Mat(vector(GN,j,!issquare(nfmodpr(F,NV[j],q)))),2)*NC);if(row!=0*row,NC=NC*matker(row))));}
for(j=1,matsize(NC)[2],if(!nfeltispower(F,prod(i=1,GN,NV[i]^lift(NC[i,j])),2),error("norm not square")));
basisH=vector(matsize(NC)[2],j,prod(i=1,GN,HHG[i]^lift(NC[i,j])));Nm=#basisH;print(["norm kernel",GN,Nm]);
overh(pr)={my(vv=nfbasistoalg(F,bnfisprincipal(F,pr,1)[2]));select(q->idealval(HB,embF(vv),q)>0,Vec(idealprimedec(HB,pr.p)))};
hpbit(v,w,pr)=(1-nfhilbert(HB,v,w,pr))/2;
hbasis(pr)={my(N=2+if(pr.p==2,pr.e*pr.f,0),L=List([nfbasistoalg(HB,pr[2]),-1]));for(k=1,200,if(k>1,my(v=nfbasistoalg(HB,Col(vector(24,i,random(29)-14))));if(v,listput(L,v)));my(r0=Vec(L),M=Mod(matrix(#r0,#r0,i,j,hpbit(r0[i],r0[j],pr)),2));if(matrank(M)==N,my(idx=matindexrank(M)[1]);return(vector(N,l,r0[idx[l]]))));error("not a local basis")};
eloc(pr,cap)={my(ee=ellinit([0,B0],F),ch=elllocalred(ee,pr)[3],u=nfbasistoalg(F,pr[2]),qs=overh(pr),dim=#qs-1+if(pr.p==2,pr.e*pr.f,0),hs=apply(hbasis,qs),kmax=sum(j=1,#qs,#hs[j]),W=Mod(matrix(kmax,0),2),M=Mod(matrix(0,Nm),2));for(it=1,cap,if(matrank(W)==dim,break);my(j=if(it%3==0,0,random(7*(pr.e)+5)-3*(pr.e)-2),w=nfbasistoalg(F,Col(vector(8,h,random(21)-10))),xx=ch[2]+ch[1]^2*w*u^j);if(!nfislocalpower(F,pr,xx^3+B0,2),next);my(v=embF(xx)-xi,vec=Mod(Col(concat(vector(#qs,j,vector(#hs[j],l,hpbit(v,hs[j][l],qs[j]))))),2),W1=concat(W,vec));if(matrank(W1)>matrank(W),print(["local point",pr.p,pr.e,pr.f,nfalgtobasis(F,xx)]);W=W1;M=matconcat([M;Mod(Mat(vector(Nm,h,sum(j=1,#qs,hpbit(v,basisH[h],qs[j]))%2)),2)])));if(matrank(W)!=dim,error("no coverage",dim,matrank(W)));print(["local dim",pr.p,pr.e,pr.f,#qs,matrank(W),dim]);M};
setrand(274);CS=Mod(matid(Nm),2);for(j=1,#SF,my(M=eloc(SF[j],800),Z=M*CS);if(matsize(Z)[1]&&Z!=0*Z,CS=CS*matker(Z));print(["upper",j,matsize(CS)[2]]));
print(["final Sel2 upper",matsize(CS)[2]]);
SGB=vector(matsize(CS)[2],j,prod(i=1,Nm,basisH[i]^lift(CS[i,j])));print(["full Sel2 candidate",SGB]);
