
KP=z^2-z+8;K=nfinit(KP);a=Mod(z,KP);A=81648*a-2083104;B=-70462224*a+1134930960;m=-5563728*a+167833296;d=37+7*a;if(m^2*d!=-4*A^3-27*B^2,error("quadratic field"));ff=y^2-d;D=Mod(y,ff);Af=Mod(A,ff);Bf=Mod(B,ff);
bar(w)=subst(lift(Mod(w,ff)),y,-D);
drop(w)={my(c=lift(Mod(w,ff)));if(poldegree(c,y)>0,error("non-fixed coefficient",c));Mod(polcoef(c,0,y),KP)};
g(v)=v^3+Af*v+Bf;
G=x^3+Af*x+Bf;th0=Mod(x,G);eprime=(-th0+(m*D)/(3*th0^2+Af))/2; q=lift(eprime);h=polcoef(q,1)/polcoef(q,2);r=polcoef(q,0)-Af*polcoef(q,2)-h*polcoef(q,1);s=r*h-Bf*polcoef(q,2)-h*polcoef(q,0);t=g(r);
if(r+s/(th0-h)!=eprime||g(eprime)!=0||bar(h)!=r||bar(s)!=s||t*bar(t)!=s^3,error("Mobius identity"));
if((r*(x-h)+s)^3+Af*(r*(x-h)+s)*(x-h)^2+Bf*(x-h)^3!=t*g(x),error("functional identity"));
N=h*(x-D)^2+s^2/t*(x+D)^2;Fwide=t^2*(N^3+Af*N*(x-D)^4+Bf*(x-D)^6);C=sum(j=0,6,drop(polcoef(Fwide,j))*x^j);if(poldegree(C)!=6||poldegree(gcd(C,deriv(C)))!=0,error("bad sextic"));
H=rnfinit(K,ff);print(["field",[KP,ff],H.polabs,nfdisc(H.polabs),idealnorm(K,H.disc[1]),H.disc[1]]);


lc=12421523626-1252207026*a;bc=-50698145340-4747345380*a;C0=lc*(x^2-d)^2*(x^2+d)+bc*x*(x^4+14/9*d*x^2+d^2);if(!nfeltispower(K,pollead(C)/lc,2,&mu),error("not square scalar"));mu=nfbasistoalg(K,mu);if(C!=mu^2*C0,error("model mismatch"));print(["compact model",lc,bc,d,mu]);
discF=H.disc[1];print(["relative different factors",idealfactor(K,discF)]);
encode(b,P,p)={my(w=nfmodpr(K,b,P));for(i=0,p-1,if(w==i,return(i)));error("not Fp")};
cn(gg,p,n)={my(q=p^n,w=ffgen(q,'b),pr=if(pollead(gg)==0,0,if(issquare(pollead(gg)*w^0),2,0)),nn=pr);for(i=0,p-1,for(j=0,if(n==2,p-1,0),my(u=i+j*w,rr=subst(gg,x,u));nn+=if(rr==0,1,if(issquare(rr),2,0))));nn};
control(limit=300)={my(Z=[0,0],double=0,rows=0,EL=ellinit([A,B],K));forprime(p=7,limit,if(p==31||p==101,next);my(ps=idealprimedec(K,p));for(l=1,#ps,my(PP=ps[l]);if(PP[4]!=1||PP[3]!=1,next);if(idealval(K,poldisc(C0),PP)!=0,next);my(gg=sum(k=0,6,encode(polcoef(C0,k),PP,p)*x^k),dd=encode(d,PP,p),sg=kronecker(dd,p),aa0=ellap(EL,PP),hh=Mod(1,p)*gg,ww=hh^((p-1)/2),W=matrix(2,2,i,j,polcoef(ww,i*p-j)),det=lift(matdet(W)),tr=lift(trace(W)),PC=liftall(hyperellcharpoly(hh)),b1=-polcoef(PC,3),b2=polcoef(PC,2));if(det!=(sg*aa0^2)%p||tr!=((1+sg)*aa0)%p||b1!=(1+sg)*aa0||b2!=2*p+sg*aa0^2,error("Hasse-Witt sign or full Frobenius mismatch",p,l));if(sg==1,Z[1]++,Z[2]++);if((det-aa0^2)%p==0,double++);if(p<=47,my(n1=cn(gg,p,1),n2=cn(gg,p,2));if(n1!=p+1-b1||n2!=p^2+1-b1^2+2*b2,error("direct Fp or Fp2 count mismatch",p,l));print(["direct",p,encode(a,PP,p),sg,aa0,n1,n2,b1,b2,det]));rows++));print(["Total, split, inert, det matching",rows,Z[1],Z[2],double]);};
control(293);

