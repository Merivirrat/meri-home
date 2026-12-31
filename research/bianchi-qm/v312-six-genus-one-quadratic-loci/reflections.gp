E=ellinit([0,164,0,6400,0]);R=[-80,160];T=[-64,0];Z=[0,0];Pts=concat(vector(4,i,ellmul(E,R,i-1)),vector(4,i,elladd(E,ellmul(E,R,i-1),T)));
if(ellrank(E)[1..2]!=[0,0]||elltors(E)[1]!=8||#Set(Pts)!=8,error("torsion"));
sl(S,P)={if(#P==1,return([1,0]));if(#S==1,return([P[1],1]));my(n=P[2]+S[2],d=P[1]-S[1]);if(n||d,return([n,d]));[3*P[1]^2+328*P[1]+6400,2*P[2]]};
class(v)={my(ff=factor(abs(v)));sign(v)*prod(i=1,matsize(ff)[1],ff[i,1]^(ff[i,2]%2))};
{for(k=1,#Pts,my(S=Pts[k],M=matrix(#Pts,4));for(i=1,#Pts,my(w=sl(S,Pts[i]),v=sl(S,elladd(E,Pts[i],Z)));M[i,]=[v[2]*w[1],v[2]*w[2],-v[1]*w[1],-v[1]*w[2]]);
if(matrank(M)!=3,error("rank",S,M));my(e=matker(M)[,1],A=matrix(2,2,i,j,e[2*(i-1)+j]),l=(A^2)[1,1]);if(!l||A^2!=l*matid(2),error("not reflection"));my(ps=Vec(factor(abs(2*3*numerator(l)*denominator(l)))[,1]),bad=select(p->hilbert(-3,l,p)==-1,ps));if(hilbert(-3,l)==-1,bad=concat(bad,[-1]));print(["S on J",S,"M",A,"scalar",l,"squareclass",class(l),"conic obstruction",bad]));}
