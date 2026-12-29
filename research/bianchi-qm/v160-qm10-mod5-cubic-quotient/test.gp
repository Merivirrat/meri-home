read(getenv("TRACE_INPUT"));
K=bnfinit(y^2+170,1);
PP=List();{forprime(p=2,200,pp=idealprimedec(K,p);for(j=1,#pp,pr=pp[j];id=idealhnf(K,pr);listput(PP,[p^pr.f,id[1,2],p,pr.e,pr.f,id])))};PP=vecsort(Vec(PP))[1..#vals];
froba(a,q,r)={my(t=2,u=a,v);if(r==0,return(t));for(i=2,r,v=a*u-q*t;t=u;u=v);u};
n=0;nn=0;
{for(i=1,#PP,p=PP[i][3];if(p==2||p==3||p==5||p==13||p==17,next);fk=PP[i][5];q=PP[i][1];a=vals[i];r=lcm(fk,lcm(znorder(Mod(p,5)),znorder(Mod(p,3))));N=p^r;g=ffgen(N,'g);wk=sqrt(-170+0*g);w3=sqrt(-3+0*g);t=3*wk*w3; if(t==14||t==-14,next);f=(t-14)/(t+14); cube=f^((N-1)/3)==1;ar=froba(a,q,r/fk); sp=(ar%5==2||ar%5==3); if(cube!=sp,error("split mismatch"));n++;nn+=cube;print(p," ",q," ",a," degree ",r," ar mod5 ",ar%5," cube ",cube," split ",sp," ",if(cube==sp,"PASS","FAIL")))}
print("checked ",n," split ",nn);
if(n!=19||nn!=1,error("count"));
