#include <array>
#include <vector>
#include <fstream>
#include <iostream>
#include <string>
#include <sstream>
#include <cstdlib>
using namespace std;
struct M { int p,a,b,c[4]; vector<unsigned char> ok; };
struct V { array<int,4>x; vector<int> im; };
int main(int argc,char**argv){
 int H=argc>1?atoi(argv[1]):3, lim=argc>2?atoi(argv[2]):55; ifstream f("diagonal-masks.log");string ln,s;vector<M> ms;
 while(getline(f,ln)){if(ln.rfind("MASK ",0))continue; if((int)ms.size()>=lim) break; istringstream z(ln); M m; z>>s>>m.p>>m.a>>m.b>>m.c[0]>>m.c[1]>>m.c[2]>>m.c[3];int p=m.p;vector<int> c(p),is(p);for(int i=0;i<p;i++)is[c[i]=int(1LL*i*i%p*i%p)]=1;m.ok.resize(p*p);for(int x=0;x<p;x++)for(int y=0;y<p;y++)m.ok[x*p+y]=is[(1LL*m.a*c[x]+1LL*m.b*c[y])%p];ms.push_back(move(m));}
 if(ms.size()<10){cerr<<"no masks";return 1;} vector<V> vs; for(int a=-H;a<=H;a++)for(int b=-H;b<=H;b++)for(int c=-H;c<=H;c++)for(int d=-H;d<=H;d++){if(!a&&!b&&!c&&!d)continue;V v;v.x={a,b,c,d};for(auto &m:ms){int p=m.p;int x=(a*m.c[0]+b*m.c[1]+c*m.c[2]+d*m.c[3])%p;v.im.push_back((x+p)%p);}vs.push_back(move(v));}
 size_t n=0,N=0; for(auto &u:vs){int j=0;while(!u.x[j])j++;if(u.x[j]<0)continue;for(auto &v:vs){N++;bool ok=true;for(size_t k=0;k<ms.size();k++)if(!ms[k].ok[u.im[k]*ms[k].p+v.im[k]]){ok=false;break;}if(ok){n++;cout<<"HIT ["<<u.x[0]<<","<<u.x[1]<<","<<u.x[2]<<","<<u.x[3]<<"],["<<v.x[0]<<","<<v.x[1]<<","<<v.x[2]<<","<<v.x[3]<<"]\n";}}}
 cerr<<"H "<<H<<" masks "<<ms.size()<<" pairs "<<N<<" hits "<<n<<"\n";
}
