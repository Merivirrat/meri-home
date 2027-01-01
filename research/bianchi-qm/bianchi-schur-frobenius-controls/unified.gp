x;s;y;
read("bianchi-schur-frobenius-controls/models.gp");read("bianchi-schur-frobenius-controls/data.gp");
powtrace(t,q,n)={my(a=2,b=t,c);if(n==0,return(a));if(n==1,return(b));for(j=2,n,c=t*b-q*a;a=b;b=c);b};
{
Rlist=R;
for(m=1,#MODELS+1,
 if(m<=#MODELS,W=MODELS[m];name=W[1];D=W[2];discD=W[3];C=W[4];F=sum(k=1,7,C[k]*x^(k-1));splitW=eval(Str("W",m)),name="Gaussian E";D=1;discD=1;splitW=W0);
 G=0;cuts=List();first=0;
 forprime(l=3,211,
  Q=kronecker(-D,l);e=if(Q==0,2,1);f=if(Q==-1,2,1);q=l^f;
  if(f==1,B=polrootsmod(s^2+D,l);FF=Mod(1,l),FF=ffgen([l,2],y);B=polrootsmod(s^2+D,FF));
  a=List();for(j=1,#B,b=B[j];if(m<=#MODELS,ff=FF^0*subst(F,s,b);if(poldegree(ff,x)<5||poldisc(ff)==0,next);P=hyperellcharpoly(ff);t=-polcoef(P,3,x)/2;if(denominator(t)!=1||P!=(x^2-t*x+q)^2,error("QM finite trace"));,E=ellinit([FF^0*(-2-b),FF^0*(-1-b)]);if(E==[],next);t=q+1-ellcard(E));listput(a,t));
  if(Q==1&&#a==2,cut=powtrace(a[1],l,12)-powtrace(a[2],l,12),if(Q==-1&&#a>=1,if(#Set(Vec(a))!=1,error("inert embeddings trace"));cut=l*(powtrace(a[1],q,12)-2*l^12),if(Q==0&&#a==1,cut=l*(powtrace(a[1],l,24)-2*l^12),next)));
  if(cut%discD,error("ramification divisibility",[name,l,cut]));if(cut!=0&&first==0,first=[l,Q,Vec(a),cut]);G=gcd(G,cut);listput(cuts,[l,Q,Vec(a),cut]);
 );
 if(G==0,error("no nonzero cut"));fac=factor(G);PP=Vec(fac[,1]);discK=if(D%4==3,-D,-4*D);CAND=select(p->kronecker(discK,p)!=1,PP);CAND=select(p->my(i=select(k->Rlist[k]==p,vector(#Rlist,k,k)));#i==0||#splitW[i[1]]==0,CAND);
 print(name," cuts ",#cuts," first nonzero ",first[1..3]," gcd ",G," factors ",fac," after K/split witnesses ",CAND);
 write("bianchi-schur-frobenius-controls/unified-data.gp","C",m,"=",Vec(cuts),";\nG",m,"=",G,";\n");
);
}
