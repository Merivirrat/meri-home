#include <iostream>
#include <vector>
#include <array>
#include <numeric>
#include <cstdint>
#include <gmpxx.h>
using namespace std; using cpp_int=mpz_class; using I=__int128_t;
struct Z{I u,v;};
Z mul(Z a,Z b){return {a.u*b.u-8*a.v*b.v,a.u*b.v+a.v*b.u+a.v*b.v};}
Z add(Z a,Z b){return {a.u+b.u,a.v+b.v};}
const Z C[7]={{-464351705,-10441305},{-32503788,-71769348},{227943720,-8726130},{-164119770,15870330},{4330260,-12400290},{0,0},{1062882,0}};
int mod(I x,int p){I y=x%p;return int(y<0?y+p:y);}
cpp_int big(I x){bool neg=x<0;__uint128_t q=neg?-x:x;cpp_int y=(uint64_t)(q>>64);y<<=64;y+=(uint64_t)q;return neg?-y:y;}
int main(int argc,char**argv){int H=argc>1?atoi(argv[1]):256,W=H; if(H>512||H<1)return 3;
const int bad[]={2,3,5,101}; const int filt[]={7,11,13,17,19,23,29,37,41,47,53,59,67,71,73,79,83,89,97};
struct Tab{int p;vector<int>iv;vector<unsigned char>ok;};
vector<Tab>T;
for(int p:filt){Tab R{p,vector<int>(p),vector<unsigned char>(p*p)};for(int w=1;w<p;w++)for(int i=1;i<p;i++)if(i*w%p==1){R.iv[w]=i;break;}for(int u=0;u<p;u++)for(int v=0;v<p;v++){Z x{u,v},r{0,0},pow{1,0};for(int j=0;j<7;j++){r=add(r,mul(C[j],pow));r={mod(r.u,p),mod(r.v,p)};pow=mul(pow,x);pow={mod(pow.u,p),mod(pow.v,p)};}R.ok[u*p+v]=mod(r.u*r.u+r.u*r.v+8*r.v*r.v,p)!=0;}T.push_back(R);}
long long total=0,kept=0,ng=0;
for(int w=1;w<=W;w++){I wp[7];wp[0]=1;for(int j=1;j<7;j++)wp[j]=wp[j-1]*w;
for(int v=-H;v<=H;v++)for(int u=-H;u<=H;u++){if(gcd(gcd(abs(u),abs(v)),w)!=1)continue;total++;bool test=true;for(auto &r:T){int p=r.p,s=w%p;if(!s)continue;int xx=mod(u*r.iv[s],p),yy=mod(v*r.iv[s],p);if(!r.ok[xx*p+yy]){test=false;break;}}if(!test)continue;kept++;
Z r{0,0},pw{1,0},U{u,v};for(int j=0;j<7;j++){Z z=mul(C[j],pw);r=add(r,{z.u*wp[6-j],z.v*wp[6-j]});pw=mul(pw,U);}
cpp_int x=big(r.u),y=big(r.v),n=x*x+x*y+8*y*y;if(n<=0)throw 1;
for(int p:bad)while(n%p==0)n/=p;
int g=gcd(w,u*u+u*v+8*v*v);for(int p:bad)while(g%p==0)g/=p;
cpp_int g6=cpp_int(g)*g*g*g*g*g;
if(n==g6){ng++;cout<<"CAND "<<u<<" "<<v<<" "<<w<<"\n";}
}}
cout<<"TOTAL "<<total<<" after independent prime pre-sieve "<<kept<<" smooth "<<ng<<endl;
}
