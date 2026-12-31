#include <algorithm>
#include <iostream>
#include <vector>
#include <numeric>
#include <fstream>
#include <map>
struct Mask{int p,a;std::vector<unsigned char> tab;};
struct Group{int p;std::vector<std::vector<int>> u;};
int md(int x,int p){x%=p;return x<0?x+p:x;}
int inv(int x,int p){int a=1;for(int i=1;i<p-1;i++) a=a*x%p;return a;}
int main(int argc,char**argv){int H=atoi(argv[1]),W=H;std::ifstream f("masks.txt");int p,a,n;std::vector<Mask>M;while(f>>p>>a>>n){std::vector<unsigned char> allowed(p+1),tab(p*p);for(int j=0,t;j<n;j++){f>>t;allowed[t]=1;}for(int w=0;w<p;w++)for(int x=0;x<p;x++)tab[w*p+x]= w?allowed[x*inv(w,p)%p]:(!x||allowed[p]);M.push_back({p,a,std::move(tab)});}std::sort(M.begin(),M.end(),[](auto &a,auto &b){return a.p<b.p;});std::vector<Group>G;int mod=1;for(int pp:{11,13,17,23}){std::vector<std::vector<int>> U(pp*pp);for(int w=0;w<pp;w++)for(int v=0;v<pp;v++)for(int u=0;u<pp;u++){bool yes=true;for(auto&m:M)if(m.p==pp&&!m.tab[w*pp+(u+v*m.a)%pp]){yes=false;break;}if(yes)U[w*pp+v].push_back(u);}G.push_back({pp,std::move(U)});mod*=pp;}
std::vector<int>weight;for(auto&g:G){int mp=mod/g.p;weight.push_back(mp*inv(mp%g.p,g.p));}std::vector<Mask>rest;for(auto&m:M)if(m.p>23)rest.push_back(m);long long pass=0,checked=0;for(int w=1;w<=W;w++){std::vector<int> offset;for(auto&m:rest)offset.push_back(w%m.p*m.p);int key[4];for(int k=0;k<4;k++)key[k]=(w%G[k].p)*G[k].p;for(int v=-H;v<=H;v++){auto&a=G[0].u[key[0]+md(v,G[0].p)];if(a.empty())continue;auto&b=G[1].u[key[1]+md(v,G[1].p)];if(b.empty())continue;auto&c=G[2].u[key[2]+md(v,G[2].p)];if(c.empty())continue;auto&d=G[3].u[key[3]+md(v,G[3].p)];if(d.empty())continue;for(int x:a)for(int y:b)for(int z:c)for(int t:d){int base=md(x*weight[0]+y*weight[1]+z*weight[2]+t*weight[3],mod);int u0=-H+md(base+H,mod);for(int u=u0;u<=H;u+=mod){checked++;bool yes=true;for(size_t i=0;i<rest.size();i++){auto&m=rest[i];if(!m.tab[offset[i]+md(u+v*m.a,m.p)]){yes=false;break;}}if(!yes)continue;if(std::gcd(std::gcd(u,v),w)!=1)continue;pass++;std::cout<<u<<" "<<v<<" "<<w<<"\n";}}}}std::cerr<<"PASS CRT box "<<H<<" masks "<<M.size()<<" candidate visits "<<checked<<" primitive survivors "<<pass<<"\n";}
