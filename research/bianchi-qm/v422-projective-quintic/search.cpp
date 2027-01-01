#include <fstream>
#include <iostream>
#include <map>
#include <string>
#include <vector>
#include <algorithm>
using namespace std;
int m(int a,int p){a%=p;return a<0?a+p:a;}
struct Test {int p,w;char val;const string *tab;};
int main(int argc,char**argv){
 int H=argc>1?stoi(argv[1]):64,n,k;
 ifstream in("bianchi-projective-quintic/trace-tables.txt");in>>n>>k;
 map<int,string> tabs;for(int i=0;i<n;i++){int p;string s;in>>p>>s;if((int)s.size()!=p*p || count(s.begin(),s.end(),'X')>5*p)return 2;tabs[p]=s;}
 vector<Test> tests(k);
 for(auto&t:tests){int r;in>>t.p>>t.w>>r;t.val='0'+r;t.tab=&tabs[t.p];}
 vector<long long> counts(k+1);
 ofstream out("bianchi-projective-quintic/search-candidates.gp");out<<"cand=[";bool first=true;
 vector<int> ta(k);
 for(int a=-H;a<=H;a++)for(int b=-H;b<=H;b++){
   for(int j=0;j<k;j++)ta[j]=m(a+b*tests[j].w,tests[j].p)*tests[j].p;
   for(int c=-H;c<=H;c++)for(int d=-H;d<=H;d++){
    counts[0]++;
    int j=0;for(;j<k;j++){
        auto&t=tests[j];char z=(*t.tab)[ta[j]+m(c+d*t.w,t.p)];
        if(z!='X'&&z!=t.val)break;counts[j+1]++;
    }
    if(j==k){
        if(counts[k]>1000000){cerr<<"too many candidates: abort to refine tables\n";return 3;}
        if(!first)out<<',';first=false;out<<'['<<a<<','<<b<<','<<c<<','<<d<<']';
    }
   }
 }
 out<<"];\n";cerr<<"H="<<H<<" tests="<<k<<" counts ";for(auto c:counts)cerr<<c<<" ";cerr<<"\n";
}
