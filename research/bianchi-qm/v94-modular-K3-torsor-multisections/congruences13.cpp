#define main previous_main
#include "base.cpp"
#undef main
struct PtJ {K x,y;bool O;};
K gA,gB;PtJ inf={k(),k(),true};
PtJ jplus(PtJ a,PtJ b){
 if(a.O)return b;if(b.O)return a;
 K l;
 if(a.x==b.x){
  if(add(a.y,b.y)==k())return inf;
  l=dv(add(add(sc(sq(a.x),3),sc(mul(gA,a.x),2)),gB),sc(a.y,2));
 }else l=dv(sub(b.y,a.y),sub(b.x,a.x));
 K X=sub(sub(sub(sq(l),gA),a.x),b.x),Y=sub(mul(l,sub(a.x,X)),a.y);
 return {X,Y,false};
}
int main(){
 init(13);K al=k(0,1),v0=dv(add(add(sc(al,mod(21)),sc(betaR,3)),k(8%P)),k(mod(43)));K w=sub(sig(v0),sig(sig(v0)));
 set<pair<int,K>> hit;ifstream f("matches.csv");string line;getline(f,line);
 while(getline(f,line)){replace(line.begin(),line.end(),',',' ');istringstream is(line);int xi;K x;is>>xi>>x[0]>>x[1]>>x[2];for(int j=0;j<3;j++,x=sig(x)){hit.emplace(xi,x);K y=x;for(int &a:y)a=a%P+P*mod(-(a/P));hit.emplace(xi%P+P*mod(-(xi/P)),y);}}
 cout<<"q,xi,m,period,shift\n";
 for(int q=0;q<=Q;q++)try{
  K v=q==Q?neg(v0):dv(add(sc(v0,su(1,mu(3,mu(q,q)))),sc(w,mu(2,q))),k(ad(1,mu(3,mu(q,q)))));
  int N=norm(v),tt=mu(N,iv[3]);if(!tt)throw "zero";int xi=mu(mod(18),iv[N]),l=mu(su(mod(12),mu(3,mu(tt,tt))),iv[mu(tt,mu(tt,tt))]);
  if(xi==0||xi==1||xi==P-1||xi==3||xi==P-3)continue;
  K x=add(k(4),sc(add(k(tt),v),l));int s=ad(mu(xi,xi),3),n=su(mu(xi,xi),1);n=mu(n,n);
  gA=k(mu(mu(s,s),iv[4]));gB=k(mu(mu(s,n),iv[2]));K X=dv(k(ne[n]),sig(x)),Y=dv(sc(x,n),sig(x));Y=add(Y,sc(add(sc(X,s),k(n)),iv[2]));
  PtJ pp={X,Y,false},u=pp;
  int es[]={ne[mu(su(xi,1),su(xi,1))],ne[mu(ad(xi,1),ad(xi,1))],ne[mu(n,iv[4])]};
  vector<pair<int,int>> hits;int ord=1;
  for(;!u.O&&ord<5000;ord++,u=jplus(u,pp)){
   for(int shift=-1;shift<3;shift++){
    auto z=shift<0?u:jplus(u,{k(es[shift]),k(),false});if(z.O||z.x==k())continue;
    K YY=sub(z.y,sc(add(sc(z.x,s),k(n)),iv[2])),xn=neg(dv(YY,z.x));
    if(hit.count({xi,xn}))hits.emplace_back(ord,shift);
   }
  }
  if(!u.O)throw runtime_error("order");
  for(auto [m,shift]:hits)if(ord%3!=0||m%3==1)cout<<q<<","<<xi<<","<<m<<","<<ord<<","<<shift<<"\n";
 }catch(const char*m){}
}
