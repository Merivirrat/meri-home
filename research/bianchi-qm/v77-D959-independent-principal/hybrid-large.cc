// Sparse finite-field row elimination with dynamic minimum row size and
// minimum incidence pivot choice. Exact modular operations. Exports
// pivot-normalized nullspace basis in the existing precut format.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <queue>
#include <unordered_map>
#include <unordered_set>
#include <vector>
#include <random>
#include <flint/nmod_mat.h>
using I=int64_t;
using Row=std::unordered_map<int,I>;
using Pair=std::pair<int,I>;
using R=std::vector<Pair>;
I md(I a,I p){a%=p; return a<0?a+p:a;}
I pw(I a,I n,I p){I b=1;for(;n;n>>=1,a=a*a%p)if(n&1)b=b*a%p;return b;}
int main(int argc,char**argv){
 if(argc!=2)return 2;
 std::ifstream f(argv[1]); I p;int n,m;f>>p>>n>>m;
 assert(f&&p>2&&p<1000000000&&n>0&&m>0);
 for(I k=2;k*k<=p;k++)assert(p%k);
 std::vector<Row> rows(m);std::vector<std::unordered_set<int>> cols(n);
 using H=std::pair<int,int>;
 std::priority_queue<H,std::vector<H>,std::greater<H>> heap;
 size_t nz=0;
 for(int i=0;i<m;i++){
   int k;f>>k;assert(k>=0&&k<=n);
   for(int j=0;j<k;j++){int c;I v;f>>c>>v;--c;assert(c>=0&&c<n);v=md(v,p);if(v){assert(!rows[i].count(c));rows[i][c]=v;cols[c].insert(i);}}
   if(!rows[i].empty())heap.push({(int)rows[i].size(),i});nz+=rows[i].size();
 }
 std::vector<int> pc;std::vector<R> piv;std::vector<int> eliminated(n,0);
 std::vector<int> hit;
 while(!heap.empty()){
   auto [nn,i]=heap.top();heap.pop();
   Row& row=rows[i]; if((int)row.size()!=nn||!nn)continue;
   int c=-1;for(auto [j,v]:row)if(c<0||cols[j].size()<cols[c].size()||(cols[j].size()==cols[c].size()&&j<c))c=j;
   assert(c>=0&&!eliminated[c]);eliminated[c]=1;
   I inv=pw(row.at(c),p-2,p);
   R pr;pr.reserve(row.size()-1);
   for(auto [j,v]:row){cols[j].erase(i);if(j!=c)pr.emplace_back(j,v*inv%p);}
   nz-=row.size();Row().swap(row);pc.push_back(c);piv.push_back(pr);
   hit.assign(cols[c].begin(),cols[c].end());
   for(int ii:hit){
      Row& rr=rows[ii];I q=rr.at(c);rr.erase(c);--nz;
      for(auto [j,v]:pr){I x=md(-q*v,p);auto it=rr.find(j);if(it==rr.end()){if(x){rr.emplace(j,x);cols[j].insert(ii);++nz;}}else{I u=md(it->second+x,p);if(u)it->second=u;else{rr.erase(it);cols[j].erase(ii);--nz;}}}
      if(!rr.empty())heap.push({(int)rr.size(),ii});
   }
   std::unordered_set<int>().swap(cols[c]);
   if(pc.size()%1000==0||pc.size()==(size_t)n)std::cerr<<"rank "<<pc.size()<<"/"<<n<<" active nz "<<nz<<" pivot nnz "<<nn<<" heap "<<heap.size()<<"\n";
   if(n-(int)pc.size()<=9000)break;
 }
 if(!heap.empty()){
   // Switch to bounded-size dense exact elimination after sparse peeling.
   // The selected rows are an integral combination of original rows; every
   // unselected row is reduced and checked, so no equation is dropped.
   std::mt19937 rng(17);
   for(;;){
     std::vector<int> active,sample,rev(n,-1);
     for(int j=0;j<n;j++)if(!eliminated[j]){rev[j]=active.size();active.push_back(j);}
     for(int i=0;i<(int)rows.size();i++)if(!rows[i].empty())sample.push_back(i);
     int d0=active.size();
     if(sample.empty()||!d0)break;
     std::shuffle(sample.begin(),sample.end(),rng);
     int m0=std::min((int)sample.size(),d0+d0/4);
     nmod_mat_t Z;nmod_mat_init(Z,m0,d0,p);
     for(int u=0;u<m0;u++)for(auto [j,x]:rows[sample[u]]){assert(rev[j]>=0);nmod_mat_entry(Z,u,rev[j])=x;}
     int r0=nmod_mat_rref(Z);assert(r0>0&&r0<=d0);
     std::cerr<<"DENSE stage "<<m0<<" x "<<d0<<" rank "<<r0<<"\n";
     std::vector<int> pp(d0,-1),ff;
     std::vector<R> eq(r0);
     for(int i=0;i<r0;i++){int c=0;while(c<d0&&!nmod_mat_entry(Z,i,c))++c;assert(c<d0&&pp[c]<0&&nmod_mat_entry(Z,i,c)==1);pp[c]=i;}
     for(int c=0;c<d0;c++)if(pp[c]<0)ff.push_back(c);
     for(int c=0;c<d0;c++)if(pp[c]>=0){int i=pp[c];for(int j:ff){I x=nmod_mat_entry(Z,i,j);if(x)eq[i].emplace_back(active[j],x);}pc.push_back(active[c]);piv.push_back(eq[i]);eliminated[active[c]]=1;}
     nmod_mat_clear(Z);
     if(ff.empty()){for(auto& row:rows)Row().swap(row);break;}
     // First sample rows reduce to zero by definition; reduce *all* rows,
     // including unsampled, using their image on the remaining free coords.
     std::vector<I> t(ff.size());std::vector<int> fr(n,-1);
     for(int i=0;i<(int)ff.size();i++)fr[active[ff[i]]]=i;
     std::vector<Row> next;next.reserve(rows.size());
     for(auto& row:rows)if(!row.empty()){
       std::fill(t.begin(),t.end(),0);
       for(auto [j,a]:row){int c=rev[j];assert(c>=0);if(pp[c]<0){int u=fr[j];assert(u>=0);t[u]=md(t[u]+a,p);}else for(auto [k,b]:eq[pp[c]]){int u=fr[k];assert(u>=0);t[u]=md(t[u]-a*b,p);}}
       Row rr;for(int u=0;u<(int)ff.size();u++)if(t[u])rr.emplace(active[ff[u]],t[u]);
       if(!rr.empty())next.push_back(std::move(rr));
       Row().swap(row);
     }
     rows=std::move(next);
     std::cerr<<"DENSE remaining equations "<<rows.size()<<" x "<<ff.size()<<"\n";
   }
 }
 int rk=pc.size(),d=n-rk;std::cerr<<"FINAL rank "<<rk<<" nullity "<<d<<"\n";
 // Each pivot equation x_c + sum_{j not yet eliminated} a_j x_j=0.
 // Back-substitute in reverse order, with identity free rows.
 if(d>3000){std::cerr<<"nullity too large to export dense-kernel buffer\n";return 3;}
 std::vector<int> free;std::vector<R> K(n);
 for(int i=0;i<n;i++)if(!eliminated[i]){K[i]={{(int)free.size(),1}};free.push_back(i);}
 assert((int)free.size()==d);
 std::vector<I> t(d);
 for(int k=rk-1;k>=0;k--){
   std::fill(t.begin(),t.end(),0);
   for(auto [j,a]:piv[k])for(auto [q,b]:K[j])t[q]=md(t[q]-a*b,p);
   R rr;for(int q=0;q<d;q++)if(t[q])rr.emplace_back(q,t[q]);K[pc[k]]=std::move(rr);
 }
 std::ofstream g(std::string(argv[1])+".hybrid-large.kernel");
 g<<p<<" "<<n<<" "<<d<<"\n";for(int c:free)g<<c+1<<" ";g<<"\n";
 for(const R&r:K){g<<r.size();for(auto [j,v]:r)g<<" "<<j+1<<" "<<v;g<<"\n";}
 // Independently verify every input row annihilates the computed basis.
 f.clear();f.seekg(0);f>>p>>n>>m;
 for(int i=0;i<m;i++){std::fill(t.begin(),t.end(),0);int k;f>>k;for(int j=0;j<k;j++){int c;I a;f>>c>>a;--c;a=md(a,p);for(auto[q,b]:K[c])t[q]=md(t[q]+a*b,p);}for(I a:t)assert(a==0);}
 std::cout<<"Verified exact modular kernel p="<<p<<" cols="<<n<<" rows="<<m<<" rank="<<rk<<" nullity="<<d<<"\n";
}
