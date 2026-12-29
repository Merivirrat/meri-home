#define main local61main
#include "local61.cpp"
#undef main
using Key=array<int,4>;
Key canon(int A,int C){
 int A1=sig[A],A2=sig[A1],C1=sig[C],C2=sig[C1];
 Row L[6]={{1,0,0},{0,1,0},{0,0,1},{A,1,C},{1,C2,A2},{C1,A1,1}};
 array<int,6> s={0,1,2,3,4,5};Key best={Q,Q,Q,Q};
 do{
    auto x=L[s[0]],y=L[s[1]],z=L[s[2]];
    auto co=[&](Row r){return Row{det(r,y,z),det(x,r,z),det(x,y,r)};};
    Row d4=co(L[s[3]]),d5=co(L[s[4]]),d6=co(L[s[5]]);
    // divide by d4 coordinate-wise, then first-coordinate normalization.
    int r50=dv(d5[0],d4[0]),r60=dv(d6[0],d4[0]);
    Key k={dv(dv(d5[1],d4[1]),r50),dv(dv(d5[2],d4[2]),r50),
           dv(dv(d6[1],d4[1]),r60),dv(dv(d6[2],d4[2]),r60)};
    best=min(best,k);
 }while(next_permutation(s.begin(),s.end()));
 return best;
}
int main(){init();string line;getline(cin,line);map<Key,vector<int>> classes;int ix=0;
 while(getline(cin,line)){replace(line.begin(),line.end(),',',' ');istringstream in(line);int P,R,T,x,A,C;in>>P>>R>>T>>x>>A>>C;classes[canon(A,C)].push_back(ix++);}
 cout<<"projective classes "<<classes.size()<<" among "<<ix<<" trace/full-factor hits\n";
 for(auto&[k,v]:classes){for(int z:k)cout<<z<<" ";cout<<": ";for(int i:v)cout<<i<<" ";cout<<"\n";}
}
