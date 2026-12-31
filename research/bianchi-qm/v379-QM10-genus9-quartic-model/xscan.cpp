#include <iostream>
#include <numeric>
#include <vector>
#include <array>
#include <cassert>
using namespace std;
struct Fp {int p;vector<vector<int>> roots;vector<unsigned char> ok;};
int main(int argc,char**argv){int B=argc>1?atoi(argv[1]):500;vector<array<long long,4>> ts;array<long long,4> c;while(cin>>c[0]>>c[1]>>c[2]>>c[3])ts.push_back(c);vector<Fp> ff;
for(int p:{11,13,17,19,23,29,37,41,43,47,53,59,61,67,71,73,79,83}){Fp f{p,vector<vector<int>>(p*p),vector<unsigned char>(p*p*p)};long long corner=0;for(auto&t:ts)if(t[2]==0&&t[3]==0)corner+=t[0];assert(corner%p!=0);vector<vector<int>> pow(p,vector<int>(9,1));for(int i=0;i<p;i++)for(int e=1;e<=8;e++)pow[i][e]=pow[i][e-1]*i%p;
for(int mode=0;mode<2;mode++){int z=mode;for(int x=0;x<p;x++)for(int y=0;y<p;y++){if(!mode&&y!=1)continue;long long s=0;for(auto&t:ts)s+=(long long)(t[0]%p)*pow[x][t[1]]*pow[y][t[2]]*pow[z][t[3]];if(s%p)continue;for(int a=1;a<p;a++){auto u=x*a%p,v=y*a%p,w=z*a%p;f.ok[(u*p+v)*p+w]=1;f.roots[v*p+w].push_back(u);}}}
f.ok[0]=0;ff.push_back(move(f));}
int m=2431,m1=143,inv11=6,inv143=5;while((inv11*11)%13!=1)inv11++;while((inv143*143)%17!=1)inv143++;
auto md=[](int a,int p){int b=a%p;return b<0?b+p:b;};
for(int w=1;w<=B;w++)for(int v=-B;v<=B;v++){auto &t0=ff[0].roots[md(v,11)*11+w%11];auto &t1=ff[1].roots[md(v,13)*13+w%13];auto &t2=ff[2].roots[md(v,17)*17+w%17];if(t0.empty()||t1.empty()||t2.empty())continue;for(int x:t0)for(int y:t1){int r=x+11*md((y-x)*inv11,13);for(int z:t2){int r0=r+143*md((z-r)*inv143,17);int u0=-B+md(r0+B,m);for(int u=u0;u<=B;u+=m){if(gcd(gcd(abs(u),abs(v)),w)!=1)continue;bool ok=true;for(int j=3;j<(int)ff.size();j++){auto &f=ff[j];int p=f.p;if(!f.ok[(md(u,p)*p+md(v,p))*p+w%p]){ok=false;break;}}if(ok)cout<<u<<" "<<v<<" "<<w<<"\n";}}}}
}
