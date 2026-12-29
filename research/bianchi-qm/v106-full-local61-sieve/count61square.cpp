#include <bits/stdc++.h>
using namespace std;constexpr int p=61,q=p*p,D=2; // 2 nonsquare mod61
using U=uint16_t;
int mod(int x){x%=p;return x<0?x+p:x;}
vector<U> mt(q*q),at(q*q),sq(q),cu(q);
vector<int8_t> chi(q);
inline int mu(int a,int b){return mt[a*q+b];}
inline int ad(int a,int b){return at[a*q+b];}
void init(){
 int leg[p];fill(leg,leg+p,-1);leg[0]=0;for(int x=1;x<p;x++)leg[x*x%p]=1;
 assert(leg[D]==-1);
 for(int a=0;a<q;a++){int x=a%p,y=a/p;chi[a]=leg[mod(x*x-D*y*y)];
  for(int b=0;b<q;b++){int u=b%p,v=b/p;mt[a*q+b]=mod(x*u+D*y*v)+p*mod(x*v+y*u);at[a*q+b]=(x+u)%p+p*((y+v)%p);}}
 for(int a=0;a<q;a++){sq[a]=mu(a,a);cu[a]=mu(sq[a],a);}
}
using Co=array<int,10>;
struct Poly{int c3,c2,c1,c0;};
Poly row(Co c,int v,int w){
 int v2=sq[v],w2=sq[w],v3=cu[v],w3=cu[w];
 int c2=ad(mu(c[1],v),mu(c[2],w));
 int c1=ad(ad(mu(c[3],v2),mu(c[4],mu(v,w))),mu(c[5],w2));
 int c0=ad(ad(mu(c[6],v3),mu(c[7],mu(v2,w))),ad(mu(c[8],mu(v,w2)),mu(c[9],w3)));
 return {c[0],c2,c1,c0};
}
inline int eval(Poly r,int u){return ad(ad(mu(r.c3,cu[u]),mu(r.c2,sq[u])),ad(mu(r.c1,u),r.c0));}
vector<int8_t> first(q*q+q+1);
void pre(Co c){
 for(int v=0;v<q;v++){auto r=row(c,v,1);for(int u=0;u<q;u++)first[v*q+u]=chi[eval(r,u)];}
 auto r=row(c,1,0);for(int u=0;u<q;u++)first[q*q+u]=chi[eval(r,u)];
 first[q*q+q]=chi[c[0]];
}
long long sum(Co c){
 long long s=0;
 for(int v=0;v<q;v++){auto r=row(c,v,1);for(int u=0;u<q;u++)s+=first[v*q+u]*chi[eval(r,u)];}
 auto r=row(c,1,0);for(int u=0;u<q;u++)s+=first[q*q+u]*chi[eval(r,u)];
 return s+first[q*q+q]*chi[c[0]];
}
int main(){init();Co c;for(int&i:c)cin>>i;pre(c);int i=0;
 while(cin>>c[0]){for(int j=1;j<10;j++)cin>>c[j];long long S=sum(c),t2=S-2*q,e2=(45*45-t2)/2;assert((45*45-t2)%2==0);cout<<i++<<" "<<S<<" "<<t2<<" "<<e2<<(e2==6832?" MATCH":" reject")<<endl;}
}
