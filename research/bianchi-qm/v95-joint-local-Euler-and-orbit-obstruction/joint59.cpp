#define main previous_main
#include "base59.cpp"
#undef main
struct PtJ {int x,y;bool O;};
int gA,gB;PtJ inf={0,0,true};
PtJ jplus(PtJ a,PtJ b){
 if(a.O)return b;if(b.O)return a;int l;
 if(a.x==b.x){if(ad(a.y,b.y)==0)return inf;l=dv(ad(ad(mu(3,sq(a.x)),mu(mu(2,gA),a.x)),gB),mu(2,a.y));}
 else l=dv(su(b.y,a.y),su(b.x,a.x));
 int X=su(su(su(sq(l),gA),a.x),b.x),Y=su(mu(l,su(a.x,X)),a.y);return {X,Y,false};
}
PtJ jmul(PtJ a,int m){PtJ r=inf;while(m){if(m&1)r=jplus(r,a);a=jplus(a,a);m>>=1;}return r;}
int conj(int x){return x%59+59*mod(-x/59);}
struct Seed{int q,xi,s,n;Row x;PtJ P;};
Seed seed(int q){
 Row v0={9,29,21},v,x;int d=ad(1,mu(3,sq(q)));for(int i=0;i<3;i++)v[i]=dv(ad(mu(su(1,mu(3,sq(q))),v0[i]),mu(mu(2,q),su(v0[(i+1)%3],v0[(i+2)%3]))),d);
 int Nn=mu(v[0],mu(v[1],v[2])),t=dv(Nn,3),l=dv(su(12,mu(3,sq(t))),cb(t)),xi=dv(18,Nn);
 for(int i=0;i<3;i++)x[i]=ad(4,mu(l,ad(t,v[i])));
 int s=ad(sq(xi),3),n=sq(su(sq(xi),1));if(!n||!xi||sq(xi)==9)throw "bad fiber";
 int X=dv(ne[n],x[1]),Y=dv(mu(n,x[0]),x[1]);Y=ad(Y,dv(ad(mu(s,X),n),2));return {q,xi,s,n,x,{X,Y,false}};
}
Row frompoint(Seed a,int m,int sh){
 int s=a.s,n=a.n,xi=a.xi;gA=dv(sq(s),4);gB=dv(mu(s,n),2);
 int es[]={ne[sq(su(xi,1))],ne[sq(ad(xi,1))],ne[dv(n,4)]};
 PtJ z=jplus(jmul(a.P,m),{es[sh],0,false});
 if(z.O||!z.x)throw "boundary";
 int YY=su(z.y,dv(ad(mu(s,z.x),n),2)),x0=ne[dv(YY,z.x)],x1=ne[dv(n,z.x)],x2=su(su(s,x0),x1);
 if(mu(mu(x0,x1),x2)!=n)throw runtime_error("norm");return {x0,x1,x2};
}
vector<int8_t> chi;
long long exact(Data d){
 auto a=d.a,c=d.c;auto par=d.par;int b=par[0],s=par[1],delta=par[5],a0=dv(ne[s],su(s,b)),A0=dv(ne[b],su(s,1));int c1=chi[mu(delta,mu(a0,ad(a0,1)))],c2=chi[mu(delta,mu(A0,ad(A0,1)))];
 int xx0[Q],xx1[Q];for(int x=0;x<Q;x++){xx0[x]=mu(a[0],x);xx1[x]=mu(c[1],x);}
 long long sum=0;
 for(int y=1;y<Q;y++){int yy=chi[y],m1=ad(y,c[0]),m2=ad(mu(c[2],y),a[2]),m3=ad(mu(a[1],y),1);long long row=0;for(int x=1;x<Q;x++)row+=chi[x]*chi[ad(xx0[x],m1)]*chi[ad(x,m2)]*chi[ad(xx1[x],m3)];sum+=yy*row;}
 return sum-Q*(c1+c2);
}
array<int,4> key(int xi,Row x){array<int,4> k={xi,x[0],x[1],x[2]};for(int r=0;r<3;r++){k=min(k,{xi,x[r],x[(r+1)%3],x[(r+2)%3]});k=min(k,{conj(xi),conj(x[r]),conj(x[(r+1)%3]),conj(x[(r+2)%3])});}return k;}
#ifndef REPLAY
int main(int argc,char**argv){
 int maxm=argc>1?atoi(argv[1]):40;
 init();int lc[59];fill(lc,lc+59,-1);lc[0]=0;for(int i=1;i<59;i++)lc[i*i%59]=1;chi.resize(Q);for(int i=0;i<Q;i++)chi[i]=lc[norm(i)];
 vector<Seed> seeds;set<array<int,4>> sset;
 for(int q=0;q<Q;q++)try{auto a=seed(q);if(sset.insert(key(a.xi,a.x)).second)seeds.push_back(a);}catch(const char*){}
 cerr<<"seeds "<<seeds.size()<<"\n";set<array<int,4>> visited;
 cout<<"m,shift,q,xi,x0,x1,x2,H,t\n";
 for(int m=1;m<=maxm;m+=3){
  int shifts[2]={m%2?2:0,m%2?2:1};int total=0,hs=0,hit=0;
  for(auto a:seeds) for(int si=0;si<(m%2?1:2);si++)try{
   int sh=shifts[si];Row x=frompoint(a,m,sh);auto k=key(a.xi,x);if(!visited.insert(k).second)continue;
   auto d=get_x(a.xi,x);total++;int h=hasse(d);if(norm(h)!=20&&norm(h)!=39)continue;hs++;long long t=exact(d);assert(mod(t)==norm(h));
   if(t==256||t==-256){hit++;cout<<m<<","<<sh<<","<<a.q<<","<<a.xi<<","<<x[0]<<","<<x[1]<<","<<x[2]<<","<<h<<","<<t<<"\n";cout.flush();}
  }catch(const char*){}
  cerr<<"m "<<m<<" new "<<total<<" hs "<<hs<<" hit "<<hit<<"\n";if(hit)return 0;
 }
}
#endif
