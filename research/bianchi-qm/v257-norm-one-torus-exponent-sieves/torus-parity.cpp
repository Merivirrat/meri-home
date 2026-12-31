#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <unordered_map>
#include <vector>
using namespace std;using V=array<int,3>;
int mod(int x,int p){x%=p;return x<0?x+p:x;}
int powm(int x,int n,int p){int y=1;while(n){if(n&1)y=y*x%p;x=x*x%p;n>>=1;}return y;}
struct T{int p;V e,s,c;array<V,10>g; vector<int> iv; vector<V> ok; array<vector<V>,10>pw;};
unsigned key(V x,int p){return (x[0]*p+x[1])*p+x[2];}
V mul(V x,V y,int p){return {x[0]*y[0]%p,x[1]*y[1]%p,x[2]*y[2]%p};}
int main(int argc,char**argv){assert(argc==4);int B=atoi(argv[2]),R=2*B+1,mask=atoi(argv[3]);ifstream fin(argv[1]);assert(fin);vector<T> tables;
 while(true){T t;int p;for(int j=0;j<3;j++){if(!(fin>>p)){assert(!j);goto done;}t.p=p;fin>>t.e[j]>>t.s[j]>>t.c[j];for(int k=0;k<10;k++)fin>>t.g[k][j];}
 t.iv.resize(p);for(int i=1;i<p;i++)t.iv[i]=powm(i,p-2,p);
 for(int k=0;k<=p;k++){V z{};bool ok=1;for(int j=0;j<3;j++){if(k==p)z[j]=1;else{int a=mod(k-t.e[j]-t.s[j],p),b=mod(k-t.e[j]+t.s[j],p);if(!a||!b){ok=0;break;}z[j]=a*t.iv[b]%p;}if(t.c[j]*powm(z[j],4,p)%p==1)ok=0;}if(ok)t.ok.push_back(z);}
 for(int k=0;k<10;k++){t.pw[k].resize(R);for(int v=0;v<R;v++)for(int j=0;j<3;j++)t.pw[k][v][j]=powm(t.g[k][j],mod(v-B,p-1),p);}
 tables.push_back(t);
 }
 done:assert(tables.size()>1);cout<<"relative exponent bounding box "<<B<<"; split primes "<<tables.size()<<"; "<<tables[0].p<<" first\n";
 T&F=tables[0];int p=F.p;array<vector<int>,10> vv; array<int,2> mm={1,1};for(int j=0;j<10;j++){for(int x=-B;x<=B;x++)if(mod(x,2)==((mask>>j)&1))vv[j].push_back(x);mm[j/5]*=(int)vv[j].size();}
 int m=mm[0],mr=mm[1];
 vector<V> left(m);vector<int> tail(mr,-1);unordered_map<unsigned,int> heads;heads.reserve(mr*2);
 for(int i=0;i<m;i++){int q=i;V x={1,1,1};for(int k=0;k<5;k++){int n=vv[k].size();int h=vv[k][q%n]+B;q/=n;x=mul(x,F.pw[k][h],p);}for(int j=0;j<3;j++)x[j]=F.iv[x[j]];left[i]=x;}
 for(int i=0;i<mr;i++){int q=i;V y={1,1,1};for(int k=5;k<10;k++){int n=vv[k].size();int h=vv[k][q%n]+B;q/=n;y=mul(y,F.pw[k][h],p);}auto r=heads.emplace(key(y,p),i);if(!r.second){tail[i]=r.first->second;r.first->second=i;}}
 vector<long long> counts(tables.size());array<int,10> E;
 for(int i=0;i<m;i++){int q=i;for(int k=0;k<5;k++){int n=vv[k].size();E[k]=vv[k][q%n]+B;q/=n;}
 for(int sg=(mask>>10);sg<=(mask>>10);sg++){V inv=left[i];if(sg)for(auto&v:inv)v=p-v;
 for(auto&z:F.ok){auto it=heads.find(key(mul(z,inv,p),p));if(it==heads.end())continue;
 for(int r=it->second;r!=-1;r=tail[r]){counts[0]++;q=r;for(int k=5;k<10;k++){int n=vv[k].size();E[k]=vv[k][q%n]+B;q/=n;}
 bool ok=1;for(int d=1;d<(int)tables.size();d++){const T&t=tables[d];int v=t.p;V h={1,1,1};for(int k=0;k<10;k++)h=mul(h,t.pw[k][E[k]],v);if(sg)for(auto&j:h)j=v-j;
 // Homogeneous k=e+s(1+z)/(1-z) equality, plus 1-c z^4 nonzero.
 int n0=0,d0=0;for(int j=0;j<3;j++){int den=mod(1-h[j],v),num=mod(t.e[j]*den+t.s[j]*(1+h[j]),v);if(t.c[j]*powm(h[j],4,v)%v==1||(j&&mod(num*d0-n0*den,v)!=0)){ok=0;break;}if(!j){n0=num;d0=den;}}if(!ok)break;counts[d]++;}
 if(ok){cout<<"VECTOR";for(int h:E)cout<<" "<<h-B;cout<<" "<<sg<<"\n";}
 }}}}
 cout<<"RESULT ";for(auto c:counts)cout<<c<<" ";cout<<"of "<<1LL*m*mr<<" exponent/sign vectors.\n";
}
