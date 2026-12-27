#include "newforms.h"
#include <fstream>
// Read d, positive integer level generator, test prime, then q b a_p rows
// in exact dataset order. Compute common dual homology eigenspace for
// principal operators and trivial central character.
int main(int argc,char**argv){
  if(argc<2){std::cerr<<"usage: bc-principal-rank input [full_rows]"<<std::endl; return 2;}
  std::ifstream in(argv[1]); long d,nn,pv; int ix,m; in>>d>>nn>>ix>>pv>>m;
  std::vector<std::vector<long>> dat(m,std::vector<long>(3));for(auto& row:dat)in>>row[0]>>row[1]>>row[2];if(!in)return 2;
  scalar p(pv);Quad::field(d,150000); Qideal N=Qideal_from_norm_index(INT(nn),ix);
  std::cout<<"field "<<d<<" N "<<label(N)<<" p "<<p<<" class "<<Quad::class_number<<" r2 "<<Quad::class_group_2_rank<<std::endl;
  homspace H(N,p,1,0,p);
  std::cout<<"homology dim "<<H.h1dim()<<" cusp "<<H.h1cuspdim()<<" denom "<<H.h1denom()<<" "<<H.h1cdenom()<<" hmod "<<H.h1hmod()<<std::endl;
  if(H.h1hmod()!=p)return 3;
  std::vector<matop> ops; std::vector<long> eigs;
  auto nul=make_nulist(N);for(auto&A:nul){ops.push_back(CharOp(A,N));eigs.push_back(1);}
  std::vector<long> genus;
  for(int i=0;i<m;++i){Quadprime P=Quadprimes::list[i];
    long q=dat[i][0],b=dat[i][1],ap=dat[i][2];
    if(P.norm()!=INT(q)||P.get_b()!=INT(b)){std::cerr<<"ORDER mismatch "<<i<<" "<<P<<" "<<P.norm()<<" "<<P.get_b()<<" expected "<<q<<" "<<b<<std::endl;return 4;}
    if(P.divides(N))continue;
    std::cout<<"P "<<i+1<<" "<<label(P)<<" b="<<b<<" a="<<ap<<" genus "<<P.genus_class(1)<<std::endl;
    if(ap)genus.push_back(P.genus_class(1));
    if(P.is_principal()){ops.push_back(HeckePOp(P,N));eigs.push_back(ap);}
    else if(P.has_square_class()){Qideal A=P.sqrt_coprime_to(N); ops.push_back(HeckePChiOp(P,A,N));eigs.push_back(ap);}
    else if((P*P).is_principal()){ops.push_back(HeckeP2Op(P,N));eigs.push_back(ap*ap-q);}
    else{Qideal A=P.equivalent_mod_2_coprime_to(N,1);ops.push_back(HeckeP2ChiOp(P,A,N));eigs.push_back(ap*ap-q);}
  }
  std::set<long> span={0}; for(long v:genus){std::vector<long> old(span.begin(),span.end());for(long u:old)span.insert(u^v);}
  std::cout<<"nonzero-trace genus span "<<span.size()<<"/"<<(1<<Quad::class_group_2_rank)<<std::endl;
  const int dim=H.h1dim();ssubspace sub(dim,p); std::ofstream out; if(argc>2){out.open(argv[2]);out<<dim<<" "<<ops.size()<<std::endl;}
  for(size_t i=0;i<ops.size();++i){
    std::cout<<"operator "<<i+1<<" "<<ops[i].name()<<" eigen "<<eigs[i]<<std::endl;
    smat A;if(argc>2){auto M=H.s_calcop(ops[i],0,1,1).as_mat();for(int r=1;r<=dim;++r){for(int c=1;c<=dim;++c){scalar z=M(r,c);if(r==c)z-=eigs[i]*H.h1denom();out<<mod(z,p)<<" ";}out<<"\n";}out<<std::flush;A=restrict_mat(smat(M),sub);}else{
      if(i==0)A=H.s_calcop(ops[i],0,1,1);else A=H.s_calcop_restricted(ops[i],sub,1,1);
    }
    auto V=eigenspace(A,eigs[i]*H.h1denom(),p);sub=combine(sub,V);
    std::cout<<"JOINT "<<sub.dim()<<std::endl;
    if(sub.dim()<=1)break;
  }
  return sub.dim()==1&&span.size()==size_t(1<<Quad::class_group_2_rank)?0:1;
}
