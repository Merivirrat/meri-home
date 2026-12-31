#define main sieve_main
#include "vary.cpp"
#undef main
#include <random>
int main(){std::mt19937 rng(8202);std::ifstream in("primes.txt");int p,a,tr,rows=0;std::cout<<"AUDIT=[";
while(in>>p>>a>>tr && p<=47){for(int j=0;j<45;j++){int v0=rng()%p,v1=rng()%p,v2=rng()%p,u2=rng()%p;Poly h=normsextic(p,a,v0,v1,v2,u2);int t=test(p,a,tr,v0,v1,v2,u2);if(rows++)std::cout<<",";std::cout<<"["<<p<<","<<a<<","<<tr<<","<<v0<<","<<v1<<","<<v2<<","<<u2<<","<<t<<",[";for(int i=0;i<7;i++){if(i)std::cout<<",";std::cout<<h[i];}std::cout<<"]]";}}std::cout<<"];\n";}
