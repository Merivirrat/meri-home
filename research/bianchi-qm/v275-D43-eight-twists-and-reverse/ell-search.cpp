#include <array>
#include <vector>
#include <fstream>
#include <sstream>
#include <iostream>
#include <cstdlib>
using namespace std;
struct M{int p,c[4],A[5];vector<unsigned char> sq;};
int main(int argc,char**argv){int H=argc>1?atoi(argv[1]):20,D=argc>2?atoi(argv[2]):5,ID=argc>3?atoi(argv[3]):1;ifstream f("ell-masks.log");string l,s;vector<M> ms;while(getline(f,l)){if(l.rfind("MASK ",0))continue;istringstream z(l);int id;M m;z>>s>>id>>m.p; if(id!=ID)continue;for(int i=0;i<5;i++)z>>m.A[i];for(int i=0;i<4;i++)z>>m.c[i];int p=m.p;m.sq.resize(p);for(int x=0;x<p;x++)m.sq[int(1LL*x*x%p)]=1;ms.push_back(move(m));if(ms.size()>=42)break;}if(ms.size()<10){cerr<<"no masks";return 1;}
long long checked=0,hits=0; for(int den=1;den<=D;den++){vector<vector<unsigned char>> masks;for(auto&m:ms){int p=m.p;vector<unsigned char> ok(p,1);if(den%p){int s=den%p,inv=1;while(1LL*s*s%p*inv%p!=1)inv++;for(int j=0;j<p;j++){long long x=1LL*j*inv%p,A=m.A[0]*x+m.A[2],B=((x+m.A[1])*x+m.A[3])*x+m.A[4],disc=((A%p)*(A%p)+4*(B%p))%p;ok[j]=m.sq[disc];}}masks.push_back(move(ok));}
for(int a=-H;a<=H;a++)for(int b=-H;b<=H;b++)for(int c=-H;c<=H;c++)for(int d=-H;d<=H;d++){checked++;bool ok=true;for(size_t k=0;k<ms.size();k++){auto&m=ms[k];int p=m.p;int v=(a*m.c[0]+b*m.c[1]+c*m.c[2]+d*m.c[3])%p;if(v<0)v+=p;if(!masks[k][v]){ok=false;break;}}if(ok){hits++;cout<<"HIT "<<ID<<" "<<den<<" ["<<a<<","<<b<<","<<c<<","<<d<<"]\n";}}}
cerr<<"H "<<H<<" denominators "<<D<<" curve "<<ID<<" checked "<<checked<<" hits "<<hits<<"\n";}
