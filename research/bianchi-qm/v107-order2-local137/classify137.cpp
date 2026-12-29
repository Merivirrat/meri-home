#define main c2sieve137main
#include "c2_sieve137.cpp"
#undef main
using Key=array<int,5>;
Key canon(Cfg v){
 auto o=geom(v);auto &L=o.L;
 array<int,6> s={0,1,2,3,4,5};Key best={q,q,q,q,2};
 do{
    auto x=L[s[0]],y=L[s[1]],z=L[s[2]];int den=det(x,y,z);
    auto co=[&](Row r){return Row{dv(det(r,y,z),den),dv(det(x,r,z),den),dv(det(x,y,r),den)};};
    Row d4=co(L[s[3]]),d5=co(L[s[4]]),d6=co(L[s[5]]);
    int r50=dv(d5[0],d4[0]),r60=dv(d6[0],d4[0]);
    int delta=dv(mul(r50,r60),mul(mul(d4[0],d4[1]),d4[2]));
    Key k={dv(dv(d5[1],d4[1]),r50),dv(dv(d5[2],d4[2]),r50),
           dv(dv(d6[1],d4[1]),r60),dv(dv(d6[2],d4[2]),r60),chi[delta]};
    best=min(best,k);
 }while(next_permutation(s.begin(),s.end()));
 return best;
}
int main(){init();string line;getline(cin,line);map<Key,vector<int>> classes;vector<string> lines;int ix=0;
 while(getline(cin,line)){lines.push_back(line);replace(line.begin(),line.end(),',',' ');istringstream in(line);Cfg v;for(int &z:v)in>>z;classes[canon(v)].push_back(ix++);}
 cerr<<"Fq²-projective-and-twist classes "<<classes.size()<<" among "<<ix<<" necessary trace hits\n";
 cout<<"u0,u1,v0,v1,S,trace_p_possible,d,e,f,ap,bp,cp,delta\n";
 for(auto&[k,v]:classes){cout<<lines[v[0]]<<"\n";for(int z:k)cerr<<z<<" ";cerr<<": ";for(int i:v)cerr<<i<<" ";cerr<<"\n";}
}
