#include <bits/stdc++.h>
using namespace std;
constexpr int P=5,Q=125,R=Q*Q;
int a[Q][Q],m[Q][Q],ne[Q],chi[Q],ch[R];
int enc(int x,int y,int z){auto md=[](int a){return (a%5+5)%5;};return md(x)+5*md(y)+25*md(z);}
array<int,3> dec(int x){return {x%5,x/5%5,x/25};}
void init(){for(int i=0;i<Q;i++){auto u=dec(i);ne[i]=enc(-u[0],-u[1],-u[2]);for(int j=0;j<Q;j++){auto v=dec(j);a[i][j]=enc(u[0]+v[0],u[1]+v[1],u[2]+v[2]);int c[5]={};for(int b=0;b<3;b++)for(int d=0;d<3;d++)c[b+d]+=u[b]*v[d];for(int k=4;k>=3;k--){c[k-1]+=c[k];c[k-2]-=3*c[k];c[k-3]-=c[k];}m[i][j]=enc(c[0],c[1],c[2]);}}
 fill(chi,chi+Q,-1);chi[0]=0;for(int i=1;i<Q;i++)chi[m[i][i]]=1;assert(chi[2]==-1);
 for(int x=0;x<R;x++){int u=x%Q,v=x/Q;ch[x]=chi[a[m[u][u]][ne[m[2][m[v][v]]]]];}
}
int mul0(int c,int x){return m[c][x%Q]+Q*m[c][x/Q];}
int add(int x,int y){return a[x%Q][y%Q]+Q*a[x/Q][y/Q];}
long long count(array<int,3>A,array<int,3>C){vector<int>x0(R),x1(R);for(int x=0;x<R;x++){x0[x]=mul0(A[0],x);x1[x]=mul0(C[1],x);}
 long long S=0;for(int y=1;y<R;y++){int v0=add(y,C[0]),v1=add(mul0(C[2],y),A[2]),v2=add(mul0(A[1],y),1);long long row=0;
 for(int x=1;x<R;x++)row+=ch[x]*ch[add(x0[x],v0)]*ch[add(x,v1)]*ch[add(x1[x],v2)];
 S+=ch[y]*row;}return S;
}
int main(){init();for(auto [A,C]:vector<pair<array<int,3>,array<int,3>>>{{{118,1,1},{28,10,90}},{{36,121,52},{70,26,117}}}){
 long long S=count(A,C),t=S-2LL*R;cout<<S<<","<<t<<"\n";assert(t==-12636);
}}
