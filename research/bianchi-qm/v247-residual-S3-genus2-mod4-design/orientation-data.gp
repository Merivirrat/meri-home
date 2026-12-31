read("source.gp");
KPOL=y^2-y+8;a=Mod(y,KPOL);K=nfinit(KPOL);
f=x^3-x^2+(2*a-1)*x+a+3; d=poldisc(f); if(d!=172-63*a||d!=(2-a/2)^2*(37+7*a),error("discriminant"));
absf=x^6-2*x^5+x^4+7*x^3+24*x^2+31*x+20;emb=4/25*x^5-2/5*x^4+9/25*x^3+11/25*x^2+103/25*x+17/5;
if(poldegree(f)!=3||#nffactor(K,f)[,1]!=1||nfeltispower(K,d,2)||Mod(absf,f)!=0||Mod(emb-a,f)!=0,error("source-only residual cubic field"));
\\ f(X-t sqrt(d)) f(X+t sqrt(d)) expanded without choosing sqrt(d).
reg(t)={my(q=t^2*d,l=x^3-x^2+(2*a-1)*x+a+3+q*(3*x-1),r=3*x^2-2*x+2*a-1+q); l^2-q*r^2};
sext(k,t)=if(k==1,f*subst(f,x,x+t),reg(t));
patterns(p,A)={my(L=List());for(i=0,4,my(T=i-2,D=1);listput(L,[T*A,D*A^2+p*(T^2-2*D)]));listput(L,[0,2*p-A^2]);Vec(L)};
matches(P,b1,b2,n)={for(i=1,#P,if(n==0,if(P[i]==[b1,b2],return(1)),if((b1-P[i][1])%n==0&&(b2-P[i][2])%n==0,return(1))));0};
atmod(g,p,h)={my(gp=Mod(1,p)*subst(liftall(g),y,h));if(poldegree(gp)!=6||poldisc(gp)==0,return(0));gp};
run(B=8)={for(k=1,2,my(Cnt=vector(6),M4=Map(),M8=Map(),lastmod4=[],lastmod8=[],rough=0);for(u=0,B,for(v=if(u==0,1,-B),B,my(t=u+v*a,g=sext(k,t),n2=0,ex=0,m4=0,m8=0,m16=0,bad=0);if(poldegree(gcd(g,deriv(g)))>0,error("singular over K",k,t));Cnt[1]++;for(i=1,#R,my(w=R[i],p=w[1],h=w[2],A=w[3],gg=atmod(g,p,h));if(!gg,bad++;next);my(pc=liftall(hyperellcharpoly(gg)),b1=-polcoef(pc,3),b2=polcoef(pc,2),P=patterns(p,A));if(!matches(P,b1,b2,2),error("residual mismatch",k,t,w));n2++;if(!m4&&!matches(P,b1,b2,4),m4=i);if(!m8&&!matches(P,b1,b2,8),m8=i);if(!m16&&!matches(P,b1,b2,16),m16=i);if(!ex&&!matches(P,b1,b2,0),ex=i);if(m4,break));if(!n2,error("no good reductions checked"));if(!m4,Cnt[2]++);if(!m8,Cnt[3]++,mapput(M8,m8,if(mapisdefined(M8,m8),mapget(M8,m8),0)+1);if(#lastmod8==0||lastmod8[1]<m8,lastmod8=[m8,u,v,R[m8]]));if(!m16,Cnt[4]++);if(!ex,Cnt[5]++);Cnt[6]+=n2;if(m4,mapput(M4,m4,if(mapisdefined(M4,m4),mapget(M4,m4),0)+1);if(#lastmod4==0||lastmod4[1]<m4,lastmod4=[m4,u,v,R[m4]]))));print(["family total,remain mod4/8/16/equality,good prime checks",k,Cnt]);print(["first failures at prime index",Mat(M4),"latest",lastmod4]);print(["first failures mod8 at prime index",Mat(M8),"latest",lastmod8]););};
coherent(B=8)={for(k=1,2,my(Cnt=vector(4));for(u=0,B,for(v=if(u==0,1,-B),B,my(t=u+v*a,g=sext(k,t),fail=0,negfail=0);Cnt[1]++;for(i=1,#R,my(w=R[i],p=w[1],h=w[2],A=w[3]);if(!(A%2),next);my(gg=atmod(g,p,h));if(!gg,next);my(pc=liftall(hyperellcharpoly(gg)),b1=-polcoef(pc,3),eps=if(b1%4==0,-1,1));if(eps!=kronecker(-1,p)&&!negfail,negfail=i);if(eps!=1&&!fail,fail=i));if(!fail,Cnt[2]++);if(!negfail,Cnt[3]++);if(!fail||!negfail,Cnt[4]++)));if(Cnt!=[144,0,144,144],error("orientation regression",k,Cnt));print(["orientation, family, total, trival survive, minus-one survive, either survive",k,Cnt]););};
if(nfeltispower(K,-1,2)||nfeltispower(K,-d,2),error("orientation obstruction does not apply"));
coherent(8);
