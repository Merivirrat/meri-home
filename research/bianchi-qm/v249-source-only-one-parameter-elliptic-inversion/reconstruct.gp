default(parisizemax,1000000000);
K=bnfinit(y^2-y+8,1);a=Mod(y,K.pol);f=z^3-z^2+(2*a-1)*z+a+3;t=(-39+5*a)/28;
g=polresultant(f,x-(z-t)^2,z);
if(pollead(g)!=1||poldisc(g)==0,error("bad resultant"));
cc=polcoef(g,2);A=polcoef(g,1)-cc^2/3;B=polcoef(g,0)-polcoef(g,1)*cc/3+2*cc^3/27;
E=ellinit([A,B],K);
print(["source-only parameter",t]);print(["monic cubic",g]);print(["short A,B,j,disc,conductor",A,B,E.j,E.disc,ellglobalred(E)[1]]);
print(["discriminant ideals",idealfactor(K,E.disc)]);
print(["conductor ideal",ellglobalred(E)[1]]);
print(["class number",K.no, K.cyc, "certify",bnfcertify(K)]);
read("source.gp");
Sp=concat(vector(5,j,Vec(idealprimedec(K,[2,5,7,31,101][j]))));
S=concat([-1],bnfsunit(K,Sp)[1]);if(#S!=#Sp+1,error("wrong S basis size"));print(["S squareclass basis dimension",#S]);
if(nfeltispower(K,-1,2),error("unit squareclass"));
{my(V=matrix(#Sp,#Sp,i,j,idealval(K,S[j+1],Sp[i])));if(matrank(Mod(V,2))!=#Sp,error("S-squareclass dependence"));for(j=1,#S,my(F=idealfactor(K,S[j]));for(i=1,matsize(F)[1],if(!setsearch([2,5,7,31,101],F[i,1][1]),error("S-unit support"))));print("S-squareclass rank/support PASS");}

searchtwists()={my(C=List(vector(2^#S,j,j-1)),n=#S);for(i=1,#R,my(row=R[i],p=row[1],ar=row[2],tr=row[3]);if(setsearch([2,5,7,31,101],p)||tr==0,next);my(PP=select(P->nfmodpr(K,a,P)==ar,Vec(idealprimedec(K,p)))[1],te=ellap(E,PP));if(te^2!=tr^2,error("square-trace control",row,te));my(vec=vector(n,h,if(issquare(nfmodpr(K,S[h],PP)),0,1)),need=if(te==tr,0,1));C=List(select(m->(sum(h=1,n,bittest(m,h-1)*vec[h])%2)==need,Vec(C)));print(["twist sign filter",p,ar,#C]));Vec(C);};
M=searchtwists();print(["twist masks",M]);for(i=1,#M,my(d=prod(h=1,#S,if(bittest(M[i],h-1),S[h],1)),Et=ellinit([A*d^2,B*d^3],K),cond=ellglobalred(Et)[1]);if(cond==[1010,315;0,5],print(["EXACT CONDUCTOR MATCH",M[i],d,Et.a4,Et.a6]);GT=Et););
if(type(GT)=="t_POL",error("no exact conductor match"));
