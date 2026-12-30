F=y^3-y^2+15*y-35;nfF=nfinit(F);E0=x^3-7*x^2-5*x-1;R=rnfinit(nfF,E0);M=bnfinit(R.polabs,1);nfM=M.nf;
if(!bnfcertify(M),error("M cert"));print("Cl ",M.clgp[1]," disc ",M.disc);
S=concat(idealprimedec(M,2),idealprimedec(M,19));su=bnfsunit(M,S);if(su[5][1]%2==0,error("Sclass"));print("Sclass ",su[5][1]);G=concat([M.tu[2]],concat(M.fu,su[1]));print("G ",vector(#G,i,nfalgtobasis(nfM,G[i])));
N=vector(#G,i,rnfeltnorm(R,rnfeltabstorel(R,G[i])));W=List();masks=List();
for(m=0,2^#G-1,nn=prod(i=1,#G,if(bittest(m,i-1),N[i],1));if(#nfroots(nfF,x^2-nn),listput(W,prod(i=1,#G,if(bittest(m,i-1),G[i],1)));listput(masks,m)));W=Vec(W);masks=Vec(masks);print("norm masks ",masks);
th=rnfeltreltoabs(R,Mod(x,E0));
ins(bas,code)={my(v=code);forstep(i=#bas,1,-1,if(bittest(v,i-1),if(bas[i],v=bitxor(v,bas[i]),bas[i]=v;return(bas))));return(bas)};
contains(bas,code)={my(v=code);forstep(i=#bas,1,-1,if(bittest(v,i-1),if(bas[i],v=bitxor(v,bas[i]),return(0))));return(v==0)};
rk(bas)=sum(i=1,#bas,bas[i]!=0);
info(nf,pr)={my(pi=if(pr.e==1,pr.p,nfbasistoalg(nf,pr[2])),k=2*nfeltval(nf,2,pr)+1,bid);if(nfeltval(nf,pi,pr)!=1,pi=nfbasistoalg(nf,idealappr(nf,pr)));if(nfeltval(nf,pi,pr)!=1,error("pi"));bid=idealstar(nf,idealpow(nf,pr,k),2,2);return([pr,pi,bid,1+#bid.cyc])};
sig(nf,xx,I)={my(v=nfeltval(nf,xx,I[1]),lg=ideallog(nf,xx/I[2]^v,I[3]),res=v%2);for(i=1,#lg,if(lg[i]%2,res+=2^i));return(res)};
packed(xx,J)={my(v=0,sh=0);for(i=1,#J,v+=2^sh*sig(nfM,xx,J[i]);sh+=J[i][4]);return(v)};
localimage(pr,prs)={my(I=info(nfF,pr),J=vector(#prs,i,info(nfM,prs[i])),deg=pr.e*pr.f,goal=if(pr.p==2,deg,0)+#prs-1,bas=vector(sum(i=1,#J,J[i][4])),ctr=0,unit,xx,ff,z,cod,ws=List(),gvals);setrand(9825743+pr.p);
 while(rk(bas)<goal&&ctr<100000,ctr++;unit=nfbasistoalg(nfF,Col(vector(3,i,random(121)-60)));if(!unit,next);xx=I[2]^(random(31)-10)*unit+random(41)-20;ff=subst(E0,x,xx);if(!ff||sig(nfF,ff,I),next);z=rnfeltreltoabs(R,xx)-th;if(!z,next);cod=packed(z,J);if(!contains(bas,cod),bas=ins(bas,cod);listput(ws,[nfalgtobasis(nfF,xx),cod])));
 if(rk(bas)!=goal,error("local rank",pr,goal,bas));print("local ",[pr.p,pr.e,pr.f]," dims ",goal," ws ",Vec(ws)," basis ",bas);gvals=vector(#W,i,packed(W[i],J));return([bas,gvals])};
S0=concat(idealprimedec(nfF,2),idealprimedec(nfF,19));LL=vector(#S0,i,localimage(S0[i],rnfidealprimedec(R,S0[i])));ok=select(i->sum(j=1,#LL,!contains(LL[j][1],LL[j][2][i]))==0,vector(#W,i,i));print("SEL ",vecextract(masks,ok)," dim ",valuation(#ok,2));print("real ",vector(#ok,i,nfeltsign(nfM,W[ok[i]])));

