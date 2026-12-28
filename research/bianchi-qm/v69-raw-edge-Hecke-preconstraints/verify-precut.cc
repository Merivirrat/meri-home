// Independent sparse rank verification, using only standard C++.
// Raw relation rows and pivot-normalized kernel are supplied by the
// exact geometric preconstraint code; no eclib or GP dependency here.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <queue>
#include <stdexcept>
#include <string>
#include <vector>
using I=std::int64_t;
using R=std::vector<std::pair<int,I>>;
static I md(I a,I p){a%=p;return a<0?a+p:a;}
static I pw(I a,I n,I p){I r=1;for(;n;n>>=1,a=a*a%p)if(n&1)r=r*a%p;return r;}
static R readrow(std::ifstream& f,int n,I p){
 int k;f>>k;if(!f||k<0||k>n)throw std::runtime_error("row size");
 R r;r.reserve(k);for(int i=0;i<k;i++){int j;I x;f>>j>>x;if(!f||j<1||j>n)throw std::runtime_error("entry");if(md(x,p))r.emplace_back(j-1,md(x,p));}
 std::sort(r.begin(),r.end());for(size_t i=1;i<r.size();i++)assert(r[i-1].first!=r[i].first);return r;
}
int main(int argc,char**argv){
 if(argc!=2)return 2;std::ifstream f(argv[1]),g(std::string(argv[1])+".kernel");
 I p,q;int n,m,n1,d;f>>p>>n>>m;g>>q>>n1>>d;
 assert(f&&g&&p==q&&n==n1&&p>2&&p<1000000000&&n>0&&m>0&&d>=0&&d<=n);
 for(I k=2;k*k<=p;k++)assert(p%k);
 std::vector<int> free(d);for(int& j:free){g>>j;--j;assert(j>=0&&j<n);}
 std::vector<R> ker(n),rows(m);for(auto& r:ker)r=readrow(g,d,p);
 for(int k=0;k<d;k++)assert((ker[free[k]]==R{{k,1}}));
 std::vector<int> weights(n,0);std::vector<I> check(d,0);
 for(auto& r:rows){
   r=readrow(f,n,p);std::fill(check.begin(),check.end(),0);
   for(auto [j,a]:r){++weights[j];for(auto [k,b]:ker[j])check[k]=(check[k]+a*b)%p;}
   for(I x:check)assert(x==0);
 }
 std::stable_sort(rows.begin(),rows.end(),[](const R&a,const R&b){return a.size()<b.size();});
 std::vector<R> piv(n);std::vector<int> order(n,-1),mark(n,0);std::vector<I> a(n,0);
 int rank=0,gen=0;std::vector<int> touched;touched.reserve(n);
 for(const auto& row:rows){
    ++gen;touched.clear();std::priority_queue<std::pair<int,int>,std::vector<std::pair<int,int>>,std::greater<std::pair<int,int>>> Q;
    auto add=[&](int j,I x){
      if(mark[j]!=gen){mark[j]=gen;a[j]=0;touched.push_back(j);}
      I old=a[j];a[j]=md(old+x,p);if(!old&&a[j]&&order[j]>=0)Q.push({order[j],j});
    };
    for(auto [j,x]:row)add(j,x);
    while(!Q.empty()){
      int j=Q.top().second;Q.pop();I c=a[j];if(!c)continue;
      assert(piv[j].size()&&order[j]>=0);
      for(auto [i,z]:piv[j])add(i,-c*z);assert(a[j]==0);
    }
    int j=-1;
    for(int k:touched)if(a[k]){assert(order[k]<0);if(j<0||weights[k]<weights[j]||(weights[k]==weights[j]&&k<j))j=k;}
    if(j<0)continue;
    I inv=pw(a[j],p-2,p);
    R r;r.reserve(touched.size());for(int k:touched)if(a[k])r.emplace_back(k,inv*a[k]%p);
    piv[j]=std::move(r);order[j]=rank++;
    if(rank%1000==0)std::cerr<<"rank "<<rank<<"/"<<n-d<<"\n";
    if(rank==n-d)break;
 }
 assert(rank==n-d);
 std::cout<<"verified p="<<p<<" generators="<<n<<" rows="<<m<<" rank="<<rank<<" kernel="<<d<<"\n";
}
