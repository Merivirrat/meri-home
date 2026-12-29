#include<bits/stdc++.h>
using namespace std;constexpr int p=61,q=p*p,D=2;
using U=uint16_t;vector<U> mul(q*q),add(q*q);vector<int8_t> chi(q);
int mod(int x){x%=p;return x<0?x+p:x;}
inline int mu(int a,int b){return mul[a*q+b];}
inline int ad(int a,int b){return add[a*q+b];}
void init(){int leg[p];fill(leg,leg+p,-1);leg[0]=0;for(int x=1;x<p;x++)leg[x*x%p]=1;assert(leg[D]==-1);for(int a=0;a<q;a++){int x=a%p,y=a/p;chi[a]=leg[mod(x*x-D*y*y)];for(int b=0;b<q;b++){int u=b%p,v=b/p;mul[a*q+b]=mod(x*u+D*y*v)+p*mod(x*v+y*u);add[a*q+b]=(x+u)%p+p*((y+v)%p);}}}
using Co=array<array<int,7>,7>;
array<int,7> coeff(Co C,int v,int w){int pv[7]={1},pw[7]={1};for(int i=1;i<=6;i++){pv[i]=mu(pv[i-1],v);pw[i]=mu(pw[i-1],w);}array<int,7> A{};for(int i=0;i<=6;i++)for(int j=0;j<=6-i;j++)A[i]=ad(A[i],mu(C[i][j],mu(pv[j],pw[6-i-j])));return A;}
inline int value(const array<int,7>&a,int x){int y=a[6];for(int j=5;j>=0;j--)y=ad(mu(y,x),a[j]);return y;}
long long count(Co C,int n){long long s=0;for(int y=0;y<n;y++){auto a=coeff(C,y,1);for(int x=0;x<n;x++)s+=chi[value(a,x)];}
 auto r=coeff(C,1,0);for(int x=0;x<n;x++)s+=chi[value(r,x)];s+=chi[C[6][0]];return s;}
int main(){init();int b;while(cin>>b){Co C{};for(int i=0;i<=6;i++)for(int j=0;j<=6-i;j++)cin>>C[i][j];
 // chi on the subfield Fp is trivial for Fp²; compute p count separately with ordinary Legendre.
 int leg[p];fill(leg,leg+p,-1);leg[0]=0;for(int x=1;x<p;x++)leg[x*x%p]=1;
 long long s=0;for(int y=0;y<p;y++){auto a=coeff(C,y,1);for(int x=0;x<p;x++)s+=leg[value(a,x)];}auto rr=coeff(C,1,0);for(int x=0;x<p;x++)s+=leg[value(rr,x)];s+=leg[C[6][0]];
 auto s2=count(C,q);cout<<"b "<<b<<" S1 "<<s<<" S2 "<<s2<<" t2 "<<s2-2*q<<endl;
}}
