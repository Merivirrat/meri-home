#include <iostream>
#include <fstream>
#include <vector>
#include <string>
#include <numeric>
#include <algorithm>
using namespace std;
struct Test {int p,w; string tab; vector<int> inv;};
int mod(long long n,int p){ n%=p; return n<0?n+p:n; }
int main(int argc,char**argv){
 int H=argc>1?stoi(argv[1]):32,n;
 ifstream in("bianchi-from-hecke-mod25/sieve.txt"); in>>n;
 if(n<20)return 1; vector<Test> T(n);
 for(auto &t:T){in>>t.p>>t.w>>t.tab;if((int)t.tab.size()!=t.p+1)return 2;
  t.inv.resize(t.p);t.inv[1]=1;for(int i=2;i<t.p;i++)t.inv[i]=t.p-(long long)(t.p/i)*t.inv[t.p%i]%t.p;
 }
 long long tot=0, survivors=0; vector<long long> cnt(n+1);
 ofstream out("bianchi-from-hecke-mod25/candidates.gp");
 out<<"cands=["; bool first=true;
 int inf=3;for(auto&t:T)inf&=t.tab[t.p]-'0';
 cerr<<"infinity mask "<<inf<<"\n";
 vector<vector<unsigned char>> table(n);
 for(int c=-H;c<=H;c++)for(int d=-H;d<=H;d++){
  if(!c&&!d)continue;
  if(c<0 || (!c && d<0))continue;
  for(int k=0;k<n;k++){
   auto&t=T[k];int den=mod(c+(long long)d*t.w,t.p);
   table[k].resize(t.p);
   for(int r=0;r<t.p;r++)table[k][r]=den?t.tab[(long long)r*t.inv[den]%t.p]-'0':(!r?3:t.tab[t.p]-'0');
  }
  for(int a=-H;a<=H;a++)for(int b=-H;b<=H;b++){
   if(gcd(gcd(abs(a),abs(b)),gcd(abs(c),abs(d)))!=1)continue;
   ++tot; int mask=3; cnt[0]++;
   for(int k=0;k<n;k++){
    auto&t=T[k];mask &= table[k][mod(a+(long long)b*t.w,t.p)];
    if(!mask)break;
    cnt[k+1]++;
   }
   if(mask){
    ++survivors;
    if(!first)out<<",";first=false;
    out<<"["<<a<<","<<b<<","<<c<<","<<d<<","<<mask<<"]";
   }
  }
 }
 out<<"];\n";
 cerr<<"H="<<H<<" tested="<<tot<<" survivors="<<survivors<<"\n";
 for(int k=0;k<=n;k++)cerr<<cnt[k]<<" ";cerr<<"\n";
}
