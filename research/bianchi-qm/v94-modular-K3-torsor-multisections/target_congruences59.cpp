#define main previous_main
#include "original59.cpp"
#undef main
struct PtJ {int x,y;bool O;};
int gA,gB;PtJ inf={0,0,true};
PtJ jplus(PtJ a,PtJ b){
 if(a.O)return b;if(b.O)return a;
 int l;
 if(a.x==b.x){
  if(ad(a.y,b.y)==0)return inf;
  l=dv(ad(ad(mu(3,sq(a.x)),mu(mu(2,gA),a.x)),gB),mu(2,a.y));
 }else l=dv(su(b.y,a.y),su(b.x,a.x));
 int X=su(su(su(sq(l),gA),a.x),b.x),Y=su(mu(l,su(a.x,X)),a.y);
 return {X,Y,false};
}
int main(){
 init();map<int,set<Row>> targets;ifstream f("fixed_xi59.csv");string line;getline(f,line);while(getline(f,line)){replace(line.begin(),line.end(),',',' ');istringstream is(line);int xi,x0,x1,x2;is>>xi>>x0>>x1>>x2;targets[xi].insert({x0,x1,x2});targets[xi].insert({x1,x2,x0});targets[xi].insert({x2,x0,x1});}
 cout<<"q,xi,m,period,shift\n";
 for(int q:{537,408,636,79}){
  Row v0={9,29,21},v,x;int d=ad(1,mu(3,sq(q)));for(int i=0;i<3;i++)v[i]=dv(ad(mu(su(1,mu(3,sq(q))),v0[i]),mu(mu(2,q),su(v0[(i+1)%3],v0[(i+2)%3]))),d);
  int Nn=mu(v[0],mu(v[1],v[2])),t=dv(Nn,3),l=dv(su(12,mu(3,sq(t))),cb(t)),xi=dv(18,Nn);
  for(int i=0;i<3;i++)x[i]=ad(4,mu(l,ad(t,v[i])));
  int s=ad(sq(xi),3),n=sq(su(sq(xi),1));gA=dv(sq(s),4);gB=dv(mu(s,n),2);
  int X=dv(ne[n],x[1]),Y=dv(mu(n,x[0]),x[1]);Y=ad(Y,dv(ad(mu(s,X),n),2));
  PtJ Pp={X,Y,false},u=Pp;
  assert(sq(Y)==ad(ad(ad(cb(X),mu(gA,sq(X))),mu(gB,X)),dv(sq(n),4)));
  int es[]={ne[sq(su(xi,1))],ne[sq(ad(xi,1))],ne[dv(n,4)]};
  vector<pair<int,int>> hits;int ord=1;
  for(;!u.O&&ord<4000;ord++,u=jplus(u,Pp)){
   for(int shift=-1;shift<3;shift++){
    auto z=shift<0?u:jplus(u,{es[shift],0,false});
    if(!z.O&&z.x!=0){int YY=su(z.y,dv(ad(mu(s,z.x),n),2)),xn=ne[dv(YY,z.x)];int x1n=ne[dv(n,z.x)],x2n=su(su(s,xn),x1n);if(targets[xi].count({xn,x1n,x2n}))hits.emplace_back(ord,shift);}
   }
  }
  if(!u.O)throw runtime_error("order");
  for(auto [m,shift]:hits)if(ord%3!=0||m%3==1)cout<<q<<","<<xi<<","<<m<<","<<ord<<","<<shift<<"\n";
 }
}
