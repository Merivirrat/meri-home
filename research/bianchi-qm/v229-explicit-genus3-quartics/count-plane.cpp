#include <bits/stdc++.h>
using namespace std;
struct FF{int p,e,q;vector<int> rel;vector<uint16_t> add,mul;int mod(int a){int b=a%p;return b<0?b+p:b;}
FF(int pp,int ee):p(pp),e(ee),q(1),rel(e,0){for(int i=0;i<e;i++)q*=p;
if(e==2){for(int n=2;n<p;n++){bool sq=false;for(int a=0;a<p;a++)if(a*a%p==n)sq=true;if(!sq){rel[0]=mod(-n);break;}}}
if(e==3){bool done=false;for(int a=0;a<p&&!done;a++)for(int b=1;b<p;b++){bool root=false;for(int x=0;x<p;x++)if(mod(x*x*x+a*x+b)==0)root=true;if(!root){rel[0]=b;rel[1]=a;done=true;break;}}assert(done);}
vector<array<int,3>> ds(q);for(int i=0;i<q;i++){int z=i;for(int j=0;j<e;j++){ds[i][j]=z%p;z/=p;}}
add.resize((size_t)q*q);mul.resize((size_t)q*q);
for(int i=0;i<q;i++)for(int j=0;j<q;j++){int sm=0,get=1;for(int k=0;k<e;k++){sm+=mod(ds[i][k]+ds[j][k])*get;get*=p;}add[(size_t)i*q+j]=sm;int c[5]={0};for(int a=0;a<e;a++)for(int b=0;b<e;b++)c[a+b]+=ds[i][a]*ds[j][b];for(int k=2*e-2;k>=e;k--)for(int a=0;a<e;a++)c[k-e+a]-=c[k]*rel[a];int mm=0;get=1;for(int k=0;k<e;k++){mm+=mod(c[k])*get;get*=p;}mul[(size_t)i*q+j]=mm;}}
inline int A(int i,int j){return add[(size_t)i*q+j];}inline int M(int i,int j){return mul[(size_t)i*q+j];}
};
int main(){int D,p,e,expected;long long c0;int passes=0;int pts[15][3];int ii=0;for(int i=0;i<5;i++)for(int j=0;j<5-i;j++){pts[ii][0]=i;pts[ii][1]=j;pts[ii][2]=4-i-j;ii++;}
while(cin>>D>>p>>e>>expected){FF f(p,e);int co[15];for(int i=0;i<15;i++){cin>>c0;co[i]=(c0%p+p)%p;}int n=0;
for(int x=0;x<f.q;x++){int xp[5]={1};for(int i=1;i<5;i++)xp[i]=f.M(xp[i-1],x);int cy[5]={0};for(int i=0;i<15;i++)cy[pts[i][1]]=f.A(cy[pts[i][1]],f.M(co[i],xp[pts[i][0]]));for(int y=0;y<f.q;y++){int r=0;for(int j=4;j>=0;j--)r=f.A(f.M(r,y),cy[j]);if(r==0)n++;}}
int cy[5]={0};for(int i=0;i<15;i++)if(pts[i][2]==0)cy[pts[i][1]]=f.A(cy[pts[i][1]],co[i]);for(int y=0;y<f.q;y++){int r=0;for(int j=4;j>=0;j--)r=f.A(f.M(r,y),cy[j]);if(r==0)n++;}if(cy[4]==0)n++;
if(n!=expected){cerr<<"FAIL "<<D<<" "<<p<<" "<<e<<" "<<n<<" "<<expected<<"\n";return 1;}cout<<D<<" "<<p<<" "<<e<<" "<<n<<" "<<expected<<"\n";passes++;}
cerr<<"PASS "<<passes<<"\n";}
