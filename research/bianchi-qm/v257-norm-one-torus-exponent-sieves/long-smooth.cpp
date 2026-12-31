#include <iostream>
#include <numeric>
#include <algorithm>
#include <gmp.h>
#include <cassert>
#include <cstdlib>
#include <cstdint>
using namespace std; using I=__int128_t;using U=__uint128_t;
struct Z{I a,b;};
const Z C[7]={{-49567442277431LL,12990116767599LL},{346744937312LL,-6986484721248LL},{2174551443200LL,360463827200LL},{-75596349440LL,29909237760LL},{-6723010560LL,2389770240LL},{-278921216,-216006656},{16777216,0}};
void seti(mpz_t z,I n){U m=n<0?U(-n):U(n);mpz_import(z,1,1,16,0,0,&m);if(n<0)mpz_neg(z,z);}
int main(int ac,char**av){
 int H=ac>=2?atoi(av[1]):64; int W=ac>=3?atoi(av[2]):H;assert(H>0&&H<=512&&W>0&&W<=512);
 mpz_t x,y,n,m,pa[4],f;mpz_inits(x,y,n,m,f,nullptr);
 int primes[3]={2,5,101};for(int j=0;j<3;j++)mpz_init_set_ui(pa[j],primes[j]);long long total=0,ng=0;
 cout<<"primitive bounding box H="<<H<<" W="<<W<<"; bad rational primes 2,5,101\n";
 // Infinity (1:0) has unit leading coefficient outside S.
 cout<<"CAND infinity\n";
 for(int w=1;w<=W;w++){
  Z cw[7];I wp=1;for(int j=6;j>=0;j--){cw[j]={C[j].a*wp,C[j].b*wp};wp*=w;}
  for(int v=-H;v<=H;v++){int gv=gcd(abs(v),w);
   for(int u=-H;u<=H;u++){
    if(gcd(abs(u),gv)!=1)continue;total++;
    Z z=cw[6];for(int j=5;j>=0;j--){I a=z.a*u-8*z.b*v+cw[j].a,b=z.a*v+z.b*(u+v)+cw[j].b;z={a,b};}
    // Norm z in Z[a], a^2=a-8.
    seti(x,z.a);seti(y,z.b);mpz_mul(n,x,x);mpz_addmul(n,x,y);mpz_mul(m,y,y);mpz_mul_2exp(m,m,3);mpz_add(n,n,m);assert(mpz_sgn(n)>0);
    for(int i=0;i<3;i++)if(mpz_divisible_p(n,pa[i]))mpz_remove(n,n,pa[i]);
    long gd=gcd(w,u*u+u*v+8*v*v);for(int p:primes)while(gd%p==0)gd/=p;
    mpz_ui_pow_ui(f,gd,6);if(mpz_cmp(n,f)==0){ng++;cout<<"CAND "<<u<<" "<<v<<" "<<w<<"\n";}
   }
  }
 }
 cout<<"RESULT finite primitive triples="<<total<<" finite smooth="<<ng<<endl;
}
