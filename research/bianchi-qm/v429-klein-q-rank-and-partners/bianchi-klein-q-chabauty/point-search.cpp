// Exhaustive primitive projective height bound for the small HK direct 7-congruence quartic.
#include <array>
#include <vector>
#include <numeric>
#include <iostream>
#include <cstdlib>
#include <algorithm>
using namespace std;
using I=__int128_t;
I F(long long a,long long b,long long c){
 I x=a,y=b,z=c;return -x*x*x*x+7*x*x*x*z+3*x*x*y*y-3*x*x*z*z-6*x*y*z*z+5*x*z*z*z+2*y*y*y*z-3*y*y*z*z+2*y*z*z*z-4*z*z*z*z;
}
int md(long long n,int p){int r=n%p;return r<0?r+p:r;}
int main(int argc,char**argv){
 int H=argc>1?atoi(argv[1]):1000;
 const array<int,4> P={11,13,17,19};int m=P[0]*P[1]*P[2]*P[3];
 vector<vector<vector<int>>> R(4);
 for(int k=0;k<4;k++){int p=P[k];R[k].resize(p*p);
 for(int a=0;a<p;a++)for(int c=0;c<p;c++)for(int b=0;b<p;b++)if(F(a,b,c)%p==0)R[k][a*p+c].push_back(b);}
 int W[4];
 for(int k=0;k<4;k++){int p=P[k];for(int j=1;j<p;j++)if((m/p*j)%p==1){W[k]=m/p*j;break;}}
 long long candidates=0,n=1;cout<<"point 0 1 0\n";
 for(int z=1;z<=H;z++)for(int x=-H;x<=H;x++){
 const auto& A=R[0][md(x,P[0])*P[0]+z%P[0]];
 const auto& B=R[1][md(x,P[1])*P[1]+z%P[1]];
 const auto& C=R[2][md(x,P[2])*P[2]+z%P[2]];
 const auto& D=R[3][md(x,P[3])*P[3]+z%P[3]];
 for(int a:A)for(int b:B)for(int c:C)for(int d:D){
 int y=md(a*W[0]+b*W[1]+c*W[2]+d*W[3]+H,m)-H;
 for(;y<=H;y+=m){
 if(gcd(gcd(abs(x),abs(y)),z)!=1)continue;
 ++candidates;
 if(F(x,y,z)==0){++n;cout<<"point "<<x<<" "<<y<<" "<<z<<"\n";}
 }
 }
 }
 cout<<"height "<<H<<" exact candidates "<<candidates<<" found "<<n<<"\n";
}
