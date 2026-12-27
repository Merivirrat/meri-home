#include "newforms.h"
#include <fstream>
int main(){
  scalar p(1000033);
  Quad::field(102,150000);
  Qideal N=Qideal(Quad(9,0));
  std::cout<<"N "<<label(N)<<" p "<<p<<std::endl;
  homspace H(N,p,1,0,p);
  std::cout<<"dim "<<H.h1dim()<<" cusp "<<H.h1cuspdim()<<" denom "<<H.h1denom()<<" "<<H.h1cdenom()<<" hmod "<<H.h1hmod()<<std::endl;
  auto nul=make_nulist(N);
  std::vector<matop> ops;
  std::vector<long> eigs={1,1,-2,-17,-14};
  for (auto& A:nul){std::cout<<"chi "<<label(A)<<std::endl;ops.push_back(CharOp(A,N));}
  for (int q:{2,17,23}){auto ps=Quadprimes_above(q);auto P=ps[0];std::cout<<"prime "<<P<<" norm "<<P.norm()<<" P2 principal "<<(P*P).is_principal()<<std::endl;ops.push_back(HeckeP2Op(P,N));}
  if(ops.size()!=eigs.size())return 1;
  std::ofstream out("rank408-rows-1000033.txt");
  const int n=H.h1dim();out<<n<<" "<<ops.size()<<std::endl;
  ssubspace sub(n,p);
  for(size_t i=0;i<ops.size();i++){
    auto M=H.s_calcop(ops[i],0,1,1).as_mat();
    std::cout<<"matrix "<<i+1<<" "<<ops[i].name()<<" eigen "<<eigs[i]<<std::endl;
    for(int r=1;r<=n;r++){for(int c=1;c<=n;c++){scalar a=M(r,c);if(r==c)a-=eigs[i]*H.h1denom();out<<mod(a,p)<<" ";}out<<"\n";}out<<std::flush;
    auto A=restrict_mat(smat(M),sub);auto V=eigenspace(A,eigs[i]*H.h1denom(),p);sub=combine(sub,V);
    std::cout<<"joint "<<sub.dim()<<std::endl;
  }
  return 0;
}
