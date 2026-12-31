#include <algorithm>
#include <iostream>
#include <vector>
#include <numeric>
#include <fstream>
struct Mask{int p,a;std::vector<unsigned char> tab;};
int inv(int x,int p){int a=1;for(int i=1;i<p-1;i++) a=a*x%p;return a;}
int main(int argc,char**argv){int H=atoi(argv[1]),W=H;std::ifstream f("masks.txt");int p,a,n;std::vector<Mask>M;while(f>>p>>a>>n){std::vector<unsigned char> allowed(p+1),tab(p*p);for(int j=0,t;j<n;j++){f>>t;allowed[t]=1;}for(int w=0;w<p;w++)for(int x=0;x<p;x++)tab[w*p+x]= w?allowed[x*inv(w,p)%p]:(!x||allowed[p]);M.push_back({p,a,std::move(tab)});}std::sort(M.begin(),M.end(),[](auto &a,auto &b){return a.p<b.p;});long long pass=0,checked=0;for(int w=1;w<=W;w++){std::vector<int> offset;for(auto&m:M)offset.push_back(w%m.p*m.p);for(int v=-H;v<=H;v++){std::vector<int> shifts;for(auto &m:M)shifts.push_back(((v*m.a)%m.p+m.p)%m.p);for(int u=-H;u<=H;u++){bool yes=true;for(size_t i=0;i<M.size();i++){auto&m=M[i];int x=(u+shifts[i])%m.p;if(x<0)x+=m.p;if(!m.tab[offset[i]+x]){yes=false;break;}}if(!yes)continue;if(std::gcd(std::gcd(u,v),w)!=1)continue;pass++;std::cout<<u<<" "<<v<<" "<<w<<"\n";}}}std::cerr<<"PASS box "<<H<<" masks "<<M.size()<<" primitive survivors "<<pass<<"\n";}
