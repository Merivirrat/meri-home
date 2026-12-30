#include <bits/stdc++.h>
using namespace std; using I=long long;
int main(){int D,p,n; string lab,typ; long long a,b,c,d; size_t good=0,split=0,inert=0; while(cin>>D>>lab>>p>>typ>>n){
vector<I> h(n+1);for(auto &v:h)cin>>v;cin>>a>>b>>c>>d;
auto mod=[p](I x){int r=x%p;return r<0?r+p:r;};
for(auto &v:h)v=mod(v);
vector<int> chi(p,-1);chi[0]=0;for(int v=1;v<p;v++)chi[v*v%p]=1;
int nr=1;while(chi[nr]!=-1)nr++;
I sum1=0,sum2=0;for(int u=0;u<p;u++){
int z=0;for(int i=n;i>=0;i--)z=mod(z*u+h[i]);sum1+=chi[z];
for(int v=0;v<p;v++){int r=0,s=0;for(int i=n;i>=0;i--){int rr=mod((I)r*u+(I)s*v*nr+h[i]);s=mod((I)r*v+(I)s*u);r=rr;}
int norm=mod((I)r*r-(I)nr*s*s);sum2+=chi[norm];}}
I N1=p+sum1+(n%2?1:1+chi[h[n]]);I N2=(I)p*p+sum2+(n%2?1:2);
I t1=p+1-N1,t2=(I)p*p+1-N2,e2=(t1*t1-t2)/2;
if(a!=-t1||b!=e2||c!=-p*t1||d!=(I)p*p){cerr<<"FAIL "<<D<<" "<<lab<<" "<<p<<" "<<t1<<" "<<e2<<" expect "<<-a<<" "<<b<<endl;return 1;}
cout<<D<<" "<<lab<<" "<<p<<" "<<typ<<" "<<N1<<" "<<N2<<" ["<<1<<","<<-t1<<","<<e2<<","<<-p*t1<<","<<(I)p*p<<"]\n";good++;if(typ=="split")split++;else inert++;}
cerr<<"PASS "<<good<<" split "<<split<<" inert "<<inert<<"\n";
}
