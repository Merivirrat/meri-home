x;y;
SB(K,S)={my(U=bnfsunit(K,S),G=concat(U[1],concat(K.fu,[K.tu[2]])),C=U[5],M,e,J,R);
 if(#C[2],M=matconcat(vector(#S,i,bnfisprincipal(K,S[i],0)));
 for(i=1,#C[2],n=C[2][i];if(n%2,next);J=idealpow(K,C[3][i],n);e=matsolvemod(M,K.cyc~,-bnfisprincipal(K,J,0));if(type(e)=="t_INT",error("no solution"));for(j=1,#S,J=idealmul(K,J,idealpow(K,S[j],e[j])));R=bnfisprincipal(K,J,1);if(R[1]!=0,error("not principal"));v=nfbasistoalg(K,R[2]);if(idealhnf(K,v)!=idealhnf(K,J),error("principal mismatch"));G=concat(G,[v]));
 );G};
{
K=bnfinit(y^2-y+226,1);a=Mod(y,K.pol);if(!bnfcertify(K),error("K cert"));
for(gp=1,2,f=if(gp==1,x^3-6*x-2,x^3-6*x-12);print("GROUP ",gp);PM=rnfequation(K,f,1);red=polredabs(PM[1],1);al=subst(lift(PM[2]),x,red[2]);C=bnfinit(red[1],1);if(!bnfcertify(C)||al^2-al+226!=0,error("C cert"));
S0=concat(idealprimedec(K,2),idealprimedec(K,3));S=concat(idealprimedec(C,2),idealprimedec(C,3));G0=SB(K,S0);G=SB(C,S);print("K S basis ",G0," C S basis ",G," C field ",C.pol," embedding ",al);
P=List();forprime(p=2,1000,Q=idealprimedec(K,p);for(i=1,#Q,pr=Q[i];H=idealhnf(K,pr);listput(P,[idealnorm(K,pr),H[1,2],pr.p,pr.f,pr])));P=vecsort(Vec(P),[1,2])[1..26];
V0=List();V=List();cnt=[0,0,0];HE=List();for(r=1,#P,pr=P[r][5];p=pr.p;if(p==2||p==3,next);QQ=idealprimedec(C,p);b=P[r][2];QQ=select(q->#idealprimedec(K,p)==1||idealval(C,al+b,q)>0,QQ);sz=vector(#QQ,j,QQ[j].f/pr.f);if(vecsum(sz)!=3,error("split type"));o=if(#QQ==3,1,if(#QQ==2,2,3));cnt[o]++;
 if(o==3,mp=nfmodprinit(K,pr);listput(V0,vector(#G0,j,nfmodpr(K,G0[j],mp)^((P[r][1]-1)/2)!=1)~));
 if(o>1,for(j=1,#QQ,q=QQ[j];mp=nfmodprinit(C,q);listput(V,vector(#G,j,nfmodpr(C,G[j],mp)^((p^q.f-1)/2)!=1)~)));
 print("v ",P[r][1]," HNF b ",b," type ",o," line residue degrees ",sz);
 );r0=matrank(Mat(Vec(V0))*Mod(1,2));r1=matrank(Mat(Vec(V))*Mod(1,2));print("S3 K rank ",r0,"/",#G0," line rank ",r1,"/",#G," counts ",cnt);print("scalar kernel ",matker(Mod(1,2)*Mat(Vec(V0))~));print("line kernel ",matker(Mod(1,2)*Mat(Vec(V))~));if(r0!=#G0-1||r1!=#G,error("rank"));ker=matker(Mod(1,2)*Mat(Vec(V0))~)[,1];z=prod(k=1,#G0,G0[k]^lift(ker[k]));sg=if(gp==1,-43,43);R=nfroots(K,x^2-z/sg);if(#R!=2,error("sign class"));print("scalar kernel exactly sign squareclass ",sg,", square root ",R[1]););
}
