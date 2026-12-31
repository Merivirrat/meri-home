read("sepdata.gp");
HH=nfinit(PH);pk=rnfpolredbest(HH,x^2+1,3);Q0=subst(pk[1],x,y);HB=nfinit(Q0);rhL=Mod(subst(lift(pk[2]),x,y),Q0);iL=Mod(subst(lift(pk[3]),x,y),Q0);wL=subst(lift(wH),y,rhL);xi=subst(lift(rtH),y,rhL);r=Mod(y,F.pol);
dir=vector(8,j,w^((j-1)%4)*I0^((j-1)\4));stM=matrix(8,8,i,j,polcoef(lift(dir[j]),i-1));cT=matsolve(stM,Col(vector(8,j,polcoef(lift(r),j-1))));rr0=sum(j=1,8,cT[j]*wL^((j-1)%4)*iL^((j-1)\4));B0=evw(Nsm,w)^2;
if(subst(F.pol,y,rr0)||subst(lift(w),y,rr0)!=wL||subst(lift(I0),y,rr0)!=iL||xi^3+subst(lift(B0),y,rr0),error("degree24 embeddings"));print(["H24",Q0,HB.sign,"exact explicit witnesses"]);
embF(v)=subst(lift(v),y,rr0);
if(xi^3+embF(B0)||subst(F.pol,y,rr0),error("field embeddings"));
BETA=[nfbasistoalg(HB,Col([210,140,276,-60,-92,51,33,56,1,47,-46,-60,11,23,86,140,-16,-35,106,-131,33,160,0,8]))];
WIT=[[Col([-111826279182669861/17183559093068392, -39706021689782023/8591779546534196, 78370401904250083/34367118186136784, -46378493384175141/17183559093068392, 94816848356225505/34367118186136784, -38861287999029837/17183559093068392, -14548740448111489/4295889773267098, 45651769089234623/17183559093068392]),Col([-728999071917/127758803665936, 303223562362699/31939700916484, 73320310444359/63879401832968, -27102648456525/7984925229121, -240396929717783/63879401832968, 469128726518985/127758803665936, 133169606306661/63879401832968, 141502863047705/127758803665936])],[Col([-199/128, 2173/256, 10207/2048, 6003/4096, 14061/4096, -949/1024, 1275/2048, -783/2048]),Col([25/64, -2111/256, -10213/2048, -9729/4096, -16159/4096, -81/512, 287/1024, -355/1024])],[Col([-4, -65/6, -49/6, 19/6, -15/4, 2/3, 35/3, -13/3]),Col([-365/6, 41/3, 14, -49/6, 20/3, -32, 179/4, -43/2]),Col([73/2, 271/6, 62/3, 61/4, 31/2, 62/3, -105/4, 27/2]),Col([-41/6, -77/6, -17/6, 63/2, 211/12, 15/2, -37/2, 197/12])],[]];
CM=matrix(24,24,k,j,polcoef(lift(rr0^((j-1)%8)*xi^((j-1)\8)),k-1));MI=CM^-1;
Nh(v)={my(cc=MI*Col(vector(24,j,polcoef(lift(v),j-1))));norm(Mod(sum(j=1,24,cc[j]*r^((j-1)%8)*x^((j-1)\8)),x^3+B0))};
overh(pr)={my(vv=nfbasistoalg(F,bnfisprincipal(F,idealpow(F,pr,F.no),1)[2]));select(q->idealval(HB,embF(vv),q)>0,Vec(idealprimedec(HB,pr.p)))};
lsm(v,pr)={my(unii=nfbasistoalg(HB,pr[2]));my(ordv=idealval(HB,v,pr));my(aa0=v/unii^(ordv-(ordv%2)));my(prx=2*(pr.e)+2);my(mm0=matrix(1,2,i,j,if(j==1,pr,prx)));my(bb0=nfbasistoalg(HB,idealchinese(HB,mm0,[aa0])));if(!bb0||idealval(HB,aa0-bb0,pr)<=2*(pr.e)+idealval(HB,aa0,pr),error("square-equivalence precision"));bb0};
hpbit(v,w,pr)=(1-nfhilbert(HB,lsm(v,pr),lsm(w,pr),pr))/2;
bet=BETA[1];if(!nfeltispower(F,Nh(bet),2),error("nonsquare relative norm"));FA=idealfactor(HB,bet);for(h=1,matsize(FA)[1],if(!setsearch([2,5],FA[h,1].p),error("extra support")));print(["single beta",nfalgtobasis(HB,bet)~,"square relative norm and complete ideal support",apply(q->[q[1].p,q[1].f,q[2]],Vec(FA~))]);
SF=concat(Vec(idealprimedec(F,2)),Vec(idealprimedec(F,3)));RRW=List();
{for(i=1,#SF,my(pr=SF[i],QS=overh(pr),ex=#QS-1+if(pr.p==2,pr.e*pr.f,0),V=List(),bits=List());if(sum(j=1,#QS,QS[j].e*QS[j].f)!=3*pr.e*pr.f,error("local root extension decomposition"));for(j=1,#WIT[i],my(x0=nfbasistoalg(F,WIT[i][j]),v=embF(x0)-xi);if(!nfislocalpower(F,pr,x0^3+B0,2),error("false local point"));listput(V,v);listput(bits,sum(h=1,#QS,hpbit(v,bet,QS[h]))%2));if(#V!=ex,error("local generator count"));for(m=1,2^ex-1,my(u=prod(j=1,ex,if(bittest(m,j-1),V[j],1)));if(vecprod(apply(q->nfislocalpower(HB,q,lsm(u,q),2),QS)),error("dependent local witnesses",i,m)));listput(RRW,Vec(bits));print(["local Kummer dimension, complete beta action",i,pr.p,pr.e,pr.f,ex,Vec(bits)]));}
if(#RRW!=4||#RRW[1]!=2||#RRW[2]!=2||RRW[3]!=[0,0,0,0]||RRW[4]!=[],error("unexpected local characters"));ROW=sum(j=1,2,RRW[1][j]*2^(j-1)+RRW[2][j]*2^(j+1));print(["dyadic rational components character mask",ROW]);
oq(p,side,mp)={my(ed=lcm(apply(P->P.f,Vec(idealprimedec(F,p)))),g=ffgen(ffinit(p,3*ed,'gg)),ZR=Vec(polrootsff(subst(Q0,y,x)*g^0)),PP=if(p==5,Vec(idealprimedec(HB,5)),select(pr->idealval(HB,subst(lift(aT),y,rr0)-side,pr)>0,Vec(idealprimedec(HB,p)))),nn=vector(12));if(poldisc(Q0)%p==0,error("bad primitive polynomial"));
for(j=1,12,my(m=mp[j],rs=select(r->ev(rr0,r)==m[1]&&ev(xi,r)==m[2],ZR));if(#rs!=1,error("quartic-cubic pair assignment",p,j));my(ix=select(i->ev(nfbasistoalg(HB,PP[i][2]),rs[1])==0,[1..#PP]));if(#ix!=1,error("residue prime"));nn[j]=ix[1]);if(#Set(nn)!=#PP,error("missed prime"));for(h=1,#PP,if(PP[h].f!=if(p==5,2,1)*#select(i->nn[i]==h,[1..12]),error("orbit length")));my(idx=vector(#PP,h,select(i->nn[i]==h,[1..12])[1]));print(["orbit index",p,nn,idx]);[PP,idx]};
C5=oq(5,0,MAP5);if(TAB5!=[1773,2995,3422],error("unexpected five-fiber")); MASK5=sum(j=1,#C5[1],(idealval(HB,bet,C5[1][j])%2)*2^(C5[2][j]-1));if(sum(j=1,#TAB5,hammingweight(bitand(MASK5,TAB5[j]))%2),error("nonzero at 5"));print(["all projective five-fibers",TAB5,"beta parity mask",MASK5,"evaluations",vector(#TAB5,j,0)]);
SF=Vec(idealprimedec(F,2));Q2=vector(2,i,overh(SF[i])[1]);for(i=1,2,if(#overh(SF[i])!=1||SF[i].f!=1||Q2[i].e*Q2[i].f!=6,error("unexpected dyadic completions")));
C=vector(2,i,vector(2,j,embF(nfbasistoalg(F,WIT[i][j]))-xi));ND=emb(norm4(D9));Nw=evw(Nsm,w);cst=evw(CSm,w);
cuber(v,pr,prec)={my(vv=idealval(F,v,pr),uni=nfbasistoalg(F,pr[2]));if(vv%3||pr.f!=1,error("local cubic"));my(u=v/uni^vv,h=1,L);L=matrix(1,2,i,j,if(j==1,pr,prec));for(j=1,8,my(t=(2*h+u/h^2)/3);h=nfbasistoalg(F,idealchinese(F,L,[t]));if(idealval(F,h^3-u,pr)>=prec,return(h*uni^(vv/3))));error("Newton approximation")};

piK=1+aT;
for(i=1,3,if(idealval(F,piK,SF[i])!=1,error("wrong base uniformizer")));
ghom=vector(2,j,if(j==1,G3,sum(i=0,3,polcoef(G3,i)*x^(3-i))));
dlin=vector(2,j,if(j==1,x-st,1-x*st));slin=vector(2,j,if(j==1,x-s,1-x*s));
gsplit=vector(2,j,divrem(ghom[j],dlin[j]));for(j=1,2,if(gsplit[j][2],error("missing branch factor")));
val(k,pr)=idealval(F,k,pr);
pper(P,pr,k,lev)={my(ff=subst(P,x,x+k));vecmin(vector(poldegree(ff),i,if(polcoef(ff,i),val(polcoef(ff,i),pr)+lev*i,+oo)))};
fixc(k,lev,rev)={my(B=-1,h=slin[rev],bf=1);for(i=1,3,my(pr=SF[i],zc=D9*subst(h,x,k),ep=val(D9*polcoef(h,1),pr)+lev,vv=val(zc,pr));if(vv>=ep,next);if(B<0,B=vv%3,if(vv%3!=B,return(0)));if(pr.f==2&&nfmodpr(F,zc/piK^vv,pr)!=1,return(0)));1};
constc(k,lev,rev,ii)={my(pr=SF[ii],hq=Q2[ii],G0=ghom[rev],D0=dlin[rev],gx=subst(G0,x,k),dx=subst(D0,x,k),eg=pper(G0,pr,k,lev),ed=val(polcoef(D0,1),pr)+lev,vg=val(gx,pr),vd=val(dx,pr),gl=4*AA/scale0^2,vgsc=val(gl,pr),cc0=4*nu^2/27,vc=val(cc0,pr),vs=val(cst,pr),rat=hq.e/pr.e,ep=pr.e);
if(vd>=ed,my(g2=gsplit[rev][1],m2=val(subst(g2,x,k),pr),der=pper(g2,pr,k,lev));if(m2>=der,return(-1));my(vx=vgsc+(m2-2*ed)/3);if(3*vx>=vc,return(-1));my(vp=vx-2*vs);if(val(Nw^2,pr)-3*vp>2*ep&&idealval(HB,xi,hq)-rat*vp>2*hq.e,return(0),return(-1)));
if(vg>=eg,return(-1));if(vg%3,return(-2));my(ww=cuber(gx,pr,80),vw=val(ww,pr),ew=min(eg,val(ww^3-gx,pr))-2*vw,xx=gl*ww/dx,vx=val(xx,pr),ex=vgsc+min(ew-vd,vw+ed-2*vd),xp=(xx-cc0/xx^2)/cst^2,vsig=embF(xp)-xi);if(ex<=vx,return(-1));my(precx=ex+min(0,vc-3*vx)-2*vs);
if(rat*precx<=idealval(HB,vsig,hq)+2*hq.e,return(-1));my(ids=select(m->nfislocalpower(HB,hq,lsm(vsig*prod(j=1,2,if(bittest(m,j-1),C[ii][j],1)),hq),2),[0..3]));if(#ids!=1,error("invalid code",ii,ids));if(hpbit(vsig,bet,hq)!=sum(j=1,2,bittest(ids[1],j-1)*RRW[ii][j])%2,error("direct Hilbert vs Kummer-basis mismatch",ii,ids));ids[1]};
mpget0(v,k,b)=if(mapisdefined(v,k),mapget(v,k),b);
LEAV=Map();COLL=Map();RMAX=0;
tree(k,lev,rev)={if(lev>35,error("uncertified deep branch",rev,k));RMAX=max(RMAX,lev);my(v=if(!fixc(k,lev,rev),-2,[constc(k,lev,rev,1),constc(k,lev,rev,2)]));if(type(v)!="t_VEC"||vecmin(v)==-2,mapput(LEAV,[lev,rev,-2],mpget0(LEAV,[lev,rev,-2],0)+1);return());if(vecmin(v)>=0,my(code=v[1]+4*v[2]);mapput(LEAV,[lev,rev,code],mpget0(LEAV,[lev,rev,code],0)+1);mapput(COLL,code,1);return());tree(k,lev+1,rev);tree(k+piK^lev,lev+1,rev)};
tree(0,0,1);tree(0,1,2);print(["all dyadic disk counts",Mat(LEAV),"rational masks",Vec(COLL),"max level",RMAX]);

if(Vec(COLL)!=[3,5,10,12]||RMAX!=9||sum(i=1,#Vec(COLL),!(hammingweight(bitand(ROW,Vec(COLL)[i]))%2)),error("character or disk mismatch"));


fixed=List();ct=vector(2);cus=0;
{for(rc=1,2,for(iz=0,31,for(jz=0,15,if(rc==2&&(iz+jz)%2,next);my(c=iz+jz*aT);ct[rc]++;if(!fixc(c,9,rc),next);my(v=vector(2,i,constc(c,9,rc,i)));if(vecmin(v)==-2,next);if(vecmin(v)<0,error("fixed depth missing disk",rc,iz,jz));my(mask=v[1]+4*v[2]);if(rc!=1||!(hammingweight(bitand(ROW,mask))%2),error("bad fixed-depth mask",rc,iz,jz,mask));for(i=1,3,my(pr=SF[i]);if(val(c-s,pr)>=9,cus++));my(vv=emb(norm4(D9))*subst(pF,x,c)/(D9*(c-s)));if(!vecprod(apply(pr->my(vx=val(vv,pr));(vx%3==0)&&(pr.f==1||nfmodpr(F,vv/piK^vx,pr)==1),SF)),error("non-cube center"));listput(fixed,[iz,jz,mask]))));}
if(ct!=[512,256]||#fixed!=4||cus,error("fixed-depth computation failed"));print(["fixed chart sizes",ct,"all four nonempty residue disks (i+j*a mod pi^9,mask)",Vec(fixed),"contains a cusp",cus]);
print("PASS one explicit globally corestricted quaternion: invariant 1/2 on every dyadic point, zero at 5 and everywhere else");
