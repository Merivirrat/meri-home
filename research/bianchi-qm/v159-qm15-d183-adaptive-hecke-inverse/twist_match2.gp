read("geometry2.gp");
read(getenv("TRACE_INPUT"));
PP=List();{forprime(p=2,2000,pp=idealprimedec(K,p);for(j=1,#pp,pr=pp[j];id=idealhnf(K,pr);listput(PP,[p^pr.f,id[1,2],p,pr.e,pr.f,id,pr])))}
PP=vecsort(Vec(PP))[1..#vals];
basis=concat([-1],su[1]);RR=List();BB=List();checks=0;zeros=0;
{for(i=1,#PP,pr=PP[i][7];p=pr.p;q=PP[i][1];
 if(idealval(K,disc,pr)!=0||p==2,next);
 red=sum(j=0,6,nfmodpr(K,polcoef(F,j),pr)*x^j);
 if(poldegree(red)<5||poldegree(gcd(red,deriv(red)))!=0,error("bad red"));
 P0=hyperellcharpoly(red);a0=-polcoef(P0,3)/2;
 if(P0!=(x^2-a0*x+q)^2,error("QM square"));
 if(abs(a0)!=abs(vals[i]),error("trace magnitude mismatch ",i," ",a0," vs ",vals[i]));
 checks++;if(a0==0,zeros++;next);
 row=vector(#basis,j,my(chi=nfmodpr(K,basis[j],pr)^((q-1)/2));if(chi==1,0,if(chi==-1,1,error("leg"))));
 listput(RR,row);listput(BB,a0!=vals[i]);
)}
A=Mod(Mat(Vec(RR)~),2);bb=Mod(Col(Vec(BB)),2);v=matinverseimage(A,bb);
if(type(v)!="t_COL"||A*v!=bb,error("no twist"));
print("smooth exact traces ",checks," zero ",zeros," sign rank ",matrank(A),"/",#basis," v ",lift(v));
TT=Mod(prod(i=1,#basis,basis[i]^lift(v[i])),K.pol);if(matrank(A)!=#basis||TT!=29*a+77,error("unexpected rank or twist"));print("twist ",TT," norm ",norm(TT)," squareclass nullity ",matsize(matker(A))[2]);
