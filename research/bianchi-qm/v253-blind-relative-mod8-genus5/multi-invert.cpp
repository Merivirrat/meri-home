#include <iostream>
#include <vector>
#include <numeric>
#include <fstream>
#include <algorithm>
#include <map>
#include <cstdlib>
using namespace std;
int mod(long long x,int p){x%=p;return x<0?x+p:x;}
int powm(int a,int e,int p){int z=1;while(e){if(e&1)z=z*a%p;a=a*a%p;e>>=1;}return z;}
struct R{int p,a,t;vector<char> allow; vector<int> inv;};
bool pass(const R&r,long long u,long long v,long long w){int p=r.p,x=mod(u+r.a*v,p),den=mod(w,p);if(den==0)return x==0||r.allow[p];return r.allow[x*r.inv[den]%p];}
using TBL=vector<vector<vector<int>>>;
TBL table(const vector<R>&rs,const vector<int>&ix){int p=rs[ix[0]].p;TBL k(p,vector<vector<int>>(p));for(int w=0;w<p;w++)for(int v=0;v<p;v++)for(int u=0;u<p;u++)if(pass(rs[ix[0]],u,v,w)&&pass(rs[ix[1]],u,v,w))k[w][v].push_back(u);return k;}
int main(int argc,char**argv){string file=argv[1];int H=argc>2?atoi(argv[2]):256,W=argc>3?atoi(argv[3]):256;
 ifstream in(file);if(!in)return 2;vector<R> rs;int p,a,t,n;map<int,vector<int>> ix;
 while(in>>p>>a>>t>>n){R r{p,a,t,vector<char>(p+1),vector<int>(p)};while(n--){int x;in>>x;r.allow[x]=1;}for(int i=1;i<p;i++)r.inv[i]=powm(i,p-2,p);ix[p].push_back(rs.size());rs.push_back(r);}
 vector<pair<double,int>> pp;for(auto &[p,ii]:ix)if(ii.size()==2&&p<=131){double pr=1;for(auto i:ii)pr*=double(count(rs[i].allow.begin(),rs[i].allow.end(),1))/p;pp.push_back({pr,p});}sort(pp.begin(),pp.end());if(pp.size()<2)return 3;
 int p1=pp[0].second,p2=pp[1].second,M=p1*p2;auto k1=table(rs,ix[p1]),k2=table(rs,ix[p2]);int invp1=powm(p1%p2,p2-2,p2);
 vector<int> rest;for(int i=0;i<int(rs.size());i++)if(rs[i].p!=p1&&rs[i].p!=p2)rest.push_back(i);
 sort(rest.begin(),rest.end(),[&](int i,int j){return double(count(rs[i].allow.begin(),rs[i].allow.end(),1))/rs[i].p<double(count(rs[j].allow.begin(),rs[j].allow.end(),1))/rs[j].p;});
 long long tested=0,good=0;cout<<"SEARCH "<<file<<" H "<<H<<" W "<<W<<" p1 "<<p1<<" p2 "<<p2<<endl;
 bool inf=true;for(auto &r:rs)if(!r.allow[r.p])inf=false;if(inf){cout<<"SURVIVOR INF"<<endl;good++;}
 for(int w=1;w<=W;w++)for(int v=-H;v<=H;v++){
 for(int r1:k1[w%p1][mod(v,p1)])for(int r2:k2[w%p2][mod(v,p2)]){int u0=r1+p1*mod((r2-r1)*invp1,p2);int u=-H+mod(u0+H,M);for(;u<=H;u+=M){if(gcd(gcd(abs(u),abs(v)),w)!=1)continue;tested++;bool ok=true;for(int i:rest)if(!pass(rs[i],u,v,w)){ok=false;break;}if(ok){good++;cout<<"SURVIVOR "<<u<<" "<<v<<" "<<w<<endl;}}}
 }
 cout<<"RESULT "<<tested<<" "<<good<<endl;
}
