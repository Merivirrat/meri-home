#define main c2sieve137main
#include "c2_sieve137.cpp"
#undef main
int count2(Cfg r){
 auto[a,b,c,e]=r;
 vector<int> X(q),Xc(q),Y(q),Yc(q);vector<int8_t> G(q);
 for(int x=0;x<q;x++){
  X[x]=mul(enc(a,b),x);Xc[x]=mul(enc(a,-b),x);
  Y[x]=add(1,mul(enc(c,e),x));Yc[x]=add(1,mul(enc(c,-e),x));
  int z=mul(p,x);G[x]=chi[add(1,z)]*chi[sub(1,z)];
 }
 long long S=0;
 for(int y=1;y<q;y++){
  if(!chi[y])continue;int uy=Y[y],vy=Yc[y];long long R=0;
  for(int x=1;x<q;x++)R+=chi[x]*G[add(x,y)]*chi[add(X[x],uy)]*chi[add(Xc[x],vy)];
  S+=chi[y]*R;
 }
 for(int x=1;x<q;x++){
   int z=mul(p,add(x,1));
   S+=chi[x]*chi[z]*chi[neg(z)]*chi[add(X[x],enc(c,e))]*chi[add(Xc[x],enc(c,-e))];
 }
 return S;
}
int main(int argc,char**argv){init();int maxn=argc>1?atoi(argv[1]):1;string line;getline(cin,line);int i=0;
 while(i<maxn&&getline(cin,line)){replace(line.begin(),line.end(),',',' ');istringstream in(line);Cfg r;in>>r[0]>>r[1]>>r[2]>>r[3];int S=count2(r),t2=S-2*q,e2=(256*256-t2)/2;assert((256*256-t2)%2==0);cout<<i++<<" "<<S<<" "<<t2<<" "<<e2<<(e2==32606?" MATCH":" reject")<<endl;}
}
