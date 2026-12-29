#define REPLAY 1
#include "joint59.cpp"
int main(){
 init();int lc[59];fill(lc,lc+59,-1);lc[0]=0;for(int i=1;i<59;i++)lc[i*i%59]=1;chi.resize(Q);for(int i=0;i<Q;i++)chi[i]=lc[norm(i)];
 for(auto [q,sh]:vector<pair<int,int>>{{186,1},{285,0},{526,1},{1289,0}}){
  auto se=seed(q);auto x=frompoint(se,4,sh);
  Row v0={9,29,21},v,a;int d=ad(1,mu(3,sq(q)));for(int i=0;i<3;i++){v[i]=dv(ad(mu(su(1,mu(3,sq(q))),v0[i]),mu(mu(2,q),su(v0[(i+1)%3],v0[(i+2)%3]))),d);a[i]=sq(dv(su(3,v[i]),v[i]));}
  auto D=get_a(se.xi,x,a);long long t=exact(D);assert(t==256);auto can=get_x(se.xi,x);assert(exact(can)==t);
  cout<<q<<","<<sh<<","<<se.xi;for(int u:x)cout<<","<<u;for(int u:D.a)cout<<","<<u;for(int u:D.c)cout<<","<<u;cout<<","<<norm(hasse(D))<<","<<t<<"\n";
 }
}
