#include "newforms.h"
#include <fstream>
#include <cstdlib>
extern std::vector<matop> precut_ops;
extern std::vector<long> precut_eigs;
extern std::string precut_path;
// Read d, positive integer level generator, test prime, then q b a_p rows
// in exact dataset order. Compute common dual homology eigenspace for
// principal operators and trivial central character.
int run_rank(long d,long nn,int ix,long pv,const std::vector<std::vector<long>>& dat,const std::string& outname){
  int m=dat.size();
  scalar p(pv);Qideal N=Qideal_from_norm_index(INT(nn),ix);
  std::cout<<"field "<<d<<" N "<<label(N)<<" p "<<p<<" class "<<Quad::class_number<<" r2 "<<Quad::class_group_2_rank<<std::endl;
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
  int npre=std::min<int>(ops.size(),std::atoi(std::getenv("PRECUT_COUNT")?std::getenv("PRECUT_COUNT"):"2"));
  precut_ops.assign(ops.begin(),ops.begin()+npre);
  precut_eigs.assign(eigs.begin(),eigs.begin()+npre);
  precut_path=outname+".pre";
  homspace H(N,p,1,0,p);
  std::cout<<"homology dim "<<H.h1dim()<<" cusp "<<H.h1cuspdim()<<" denom "<<H.h1denom()<<" "<<H.h1cdenom()<<" hmod "<<H.h1hmod()<<std::endl;
  if(H.h1hmod()!=p)return 3;
  const int dim=H.h1dim();ssubspace sub(dim,p);std::ofstream out(outname);
  out<<pv<<" "<<dim<<std::endl;
  for(size_t i=0;i<ops.size();++i){
    std::cout<<"operator "<<i+1<<" "<<ops[i].name()<<" eigen "<<eigs[i]<<std::endl;
    smat A;
    if(i==0) A=H.s_calcop(ops[i],0,1,1);else A=H.s_calcop_restricted(ops[i],sub,1,1);
    auto M=A.as_mat(); const int n=sub.dim();
    if(M.nrows()!=n||M.ncols()!=n)return 5;
    out<<"SIZE "<<n<<std::endl;
    for(int r=1;r<=n;++r){for(int c=1;c<=n;++c){scalar z=M(r,c);if(r==c)z-=eigs[i]*H.h1denom();out<<mod(z,p)<<" ";}out<<"\n";}out<<std::flush;
    auto V=eigenspace(A,eigs[i]*H.h1denom(),p);
    auto Vb=V.bas().as_mat();auto Vp=V.pivs();const int k=V.dim();
    out<<"KERNEL "<<n<<" "<<k<<std::endl;
    for(int j=1;j<=k;++j)out<<Vp[j]<<" ";out<<"\n";
    for(int r=1;r<=n;++r){for(int c=1;c<=k;++c)out<<mod(Vb(r,c),p)<<" ";out<<"\n";}out<<std::flush;
    for(int r=1;r<=k;++r)for(int c=1;c<=k;++c)if(mod(Vb(Vp[r],c),p)!=scalar(r==c))return 6;
    auto shifted=A;shifted.sub_mod_p(eigs[i]*H.h1denom(),p);
    if(!(mult_mod_p(shifted,V.bas(),p)==smat(n,k)))return 7;
    auto old=sub;sub=combine(sub,V);
    if(!(sub.bas()==mult_mod_p(old.bas(),V.bas(),p)))return 8;
    auto Sb=sub.bas().as_mat();auto Sp=sub.pivs();
    for(int r=1;r<=k;++r)for(int c=1;c<=k;++c)if(mod(Sb(Sp[r],c),p)!=scalar(r==c))return 9;
    std::cout<<"JOINT "<<sub.dim()<<std::endl;
    if(sub.dim()<=1)break;
  }
  if(sub.dim()!=1)return 1;
  const std::vector<std::pair<long,long>> extra={{89,0},{121,0},{151,45},{157,15},{157,142},{211,79},{211,132},{233,12},{233,221},{359,98},{359,261},{401,134},{503,194},{797,388}};
  for(auto qr:extra){Quadprime R=Quadprimes::list[0];int ri=-1;
  for(size_t i=0;i<Quadprimes::list.size();i++){auto P=Quadprimes::list[i];if(P.norm()==INT(qr.first)&&P.get_b()==INT(qr.second)){R=P;ri=i;break;}}
  if(ri<0||R.divides(N))return 10;
  matop op;long fac=1;std::string qlab="none";
  if(R.is_principal())op=HeckePOp(R,N);
  else if(R.has_square_class()){Qideal A=R.sqrt_coprime_to(N);op=HeckePChiOp(R,A,N);}
  else {Quadprime Q=Quadprimes::list[0];int qi=-1;
  for(int i=0;i<m;i++){auto P=Quadprimes::list[i];if(!P.divides(N)&&dat[i][2]&&P.genus_class(1)==R.genus_class(1)){Q=P;qi=i;break;}}
  if(qi<0||ri==qi)return 11;fac=dat[qi][2];qlab=label(Q);Qideal B=R*Q;if(!B.has_square_class())return 13;
  if(B.is_principal())op=HeckePQOp(R,Q,N);else{Qideal A=B.sqrt_coprime_to(N);op=HeckePQChiOp(R,Q,A,N);}}
  std::cout<<"EXTRA "<<op.name()<<" known factor "<<fac<<std::endl;
  auto M=H.s_calcop_restricted(op,sub,1,1).as_mat();if(M.nrows()!=1||M.ncols()!=1)return 12;
  auto a=mod(M(1,1),p);std::cout<<"EXTRA residue matrix "<<a<<" denom "<<H.h1denom()<<" p "<<p<<" known Q "<<qlab<<" "<<fac<<" target P "<<label(R)<<" norm "<<qr.first<<" b "<<qr.second<<std::endl;
  }return 0;
}

int main(int argc,char**argv){
  if(argc!=3){std::cerr<<"usage: principal-restricted input output-prefix"<<std::endl;return 2;}
  std::ifstream in(argv[1]);long d,nn,pv;int ix,m;in>>d>>nn>>ix>>pv>>m;
  std::vector<std::vector<long>> dat(m,std::vector<long>(3));for(auto& row:dat)in>>row[0]>>row[1]>>row[2];if(!in)return 2;
  Quad::field(d,150000);
  int a=run_rank(d,nn,ix,1000003,dat,std::string(argv[2])+"-1000003.rows");
  int b=run_rank(d,nn,ix,1000033,dat,std::string(argv[2])+"-1000033.rows");return a||b?1:0;
}
