#include <iostream>
#include <vector>
#include <numeric>
#include <fstream>
#include <algorithm>
#include <cstdlib>
using namespace std;
int mod(long long x,int p){x%=p;return x<0?x+p:x;}
int powm(int a,int e,int p){int z=1;while(e){if(e&1)z=z*a%p;a=a*a%p;e>>=1;}return z;}
struct R{int p,a,t;vector<char> allow; vector<int> inv;};
bool pass(const R&r,long long u,long long v,long long w){int p=r.p,x=mod(u+r.a*v,p),den=mod(w,p);if(den==0)return x==0||r.allow[p];return r.allow[x*r.inv[den]%p];}
int main(int argc,char**argv){
 int H=argc>1?atoi(argv[1]):200,W=argc>2?atoi(argv[2]):200;
 ifstream in("allowed.txt");vector<R> rs;int p,a,t,n;
 while(in>>p>>a>>t>>n){R r{p,a,t,vector<char>(p+1),vector<int>(p)};while(n--){int x;in>>x;r.allow[x]=1;}for(int i=1;i<p;i++)r.inv[i]=powm(i,p-2,p);rs.push_back(r);}
 const int M=7*19;vector<vector<vector<int>>> keep(M,vector<vector<int>>(M));
 for(int w=0;w<M;w++)for(int v=0;v<M;v++)for(int u=0;u<M;u++){bool ok=true;for(int j=0;j<4;j++)if(!pass(rs[j],u,v,w)){ok=false;break;}if(ok)keep[w][v].push_back(u);}
 vector<long long> cnt(rs.size());long long good=0;
 cout<<"search H "<<H<<" W "<<W<<" source constraints "<<rs.size()<<endl;
 for(int w=1;w<=W;w++)for(int v=-H;v<=H;v++){
 const auto &r=keep[w%M][mod(v,M)];for(int u0:r){int u=-H+mod(u0+H,M);for(;u<=H;u+=M){if(gcd(gcd(abs(u),abs(v)),w)!=1)continue;cnt[3]++;bool ok=true;for(int i=4;i<(int)rs.size();i++){if(!pass(rs[i],u,v,w)){ok=false;break;}cnt[i]++;}if(ok){good++;cout<<"SURVIVOR "<<u<<" "<<v<<" "<<w<<endl;}}}
 }
 for(int i=3;i<(int)rs.size();i++)cout<<rs[i].p<<" "<<rs[i].a<<" "<<cnt[i]<<"\n";
 cout<<"total "<<good<<endl;
}
