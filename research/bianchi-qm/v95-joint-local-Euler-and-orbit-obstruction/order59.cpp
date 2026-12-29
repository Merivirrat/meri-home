#define REPLAY 1
#include "joint59.cpp"
int main(){init();for(int q:{186,285,526,1289}){auto a=seed(q);gA=dv(sq(a.s),4);gB=dv(mu(a.s,a.n),2);auto p=a.P,u=p;int n=1;while(!u.O&&n<4000){u=jplus(u,p);n++;}assert(u.O);cout<<q<<","<<n<<"\n";}}
