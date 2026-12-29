#define main hasse_main
#include "neg2hasse59.cpp"
#undef main
int conj(int x){return x%59+59*mod(-x/59);} // -floor(x/59) in C++ truncation
vector<int> key(Data d){vector<int> out(6,INT_MAX);for(int s=0;s<3;s++)for(int c=0;c<2;c++){vector<int> t;for(auto row:{d.a,d.c})for(int i=0;i<3;i++)t.push_back(c?conj(row[(i+s)%3]):row[(i+s)%3]);out=min(out,t);}return out;}
int main(){
 init();
 int lc[59];fill(lc,lc+59,-1);lc[0]=0;for(int i=1;i<59;i++)lc[i*i%59]=1;vector<int8_t> chi(Q);for(int i=0;i<Q;i++)chi[i]=lc[norm(i)];
 ifstream in("neg2survivors59.csv");string line;getline(in,line);map<vector<int>,vector<int>> groups;
 while(getline(in,line)){int q=stoi(line.substr(0,line.find(',')));auto d=get(q);groups[key(d)].push_back(q);}
 cerr<<"groups "<<groups.size()<<"\n";
 cout<<"q,orbit_size,S,t,params\n";
 for(auto &[k,qs]:groups){int q=qs[0];auto d=get(q);auto a=d.a,c=d.c;auto par=d.par;
 int b=par[0],s=par[1],delta=par[5],a0=dv(ne[s],su(s,b)),A0=dv(ne[b],su(s,1));int c1=chi[mu(delta,mu(a0,ad(a0,1)))],c2=chi[mu(delta,mu(A0,ad(A0,1)))];
 int x0[Q],x1[Q];for(int x=0;x<Q;x++){x0[x]=mu(a[0],x);x1[x]=mu(c[1],x);}
 long long sum=0;
 for(int y=0;y<Q;y++){int yy=chi[y];if(!yy)continue;int m1=ad(y,c[0]),m2=ad(mu(c[2],y),a[2]),m3=ad(mu(a[1],y),1);long long row=0;
  for(int x=0;x<Q;x++)if(chi[x])row+=chi[x]*chi[ad(x0[x],m1)]*chi[ad(x,m2)]*chi[ad(x1[x],m3)];
  sum+=yy*row;
 }
 long long t=sum-Q*(c1+c2);
 cout<<q<<","<<qs.size()<<","<<sum<<","<<t;for(int i:par)cout<<","<<i;cout<<"\n";cout.flush();
 if(mod(t)!=20 && mod(t)!=39)throw runtime_error("failed Hasse check");
 if(t==256||t==-256)cerr<<"MATCH "<<q<<" "<<t<<"\n";
 }
}
