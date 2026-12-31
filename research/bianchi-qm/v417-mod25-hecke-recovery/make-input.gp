{
read("bianchi-mod25-hecke-recovery/family.gp");
ET=ellinit([0,0,0,A1,B1]); N=ellglobalred(ET)[1];
if(N!=435436,error("unexpected target conductor"));
V=List();
forprime(p=7,5000,if(N%p && p!=5,listput(V,[p,ellap(ET,p)])));
write("bianchi-mod25-hecke-recovery/trace-data.gp","target_cond=",N,";");
write("bianchi-mod25-hecke-recovery/trace-data.gp","TA=",Vec(V),";");
print("Generated ",#V," target traces and conductor, NO target equation in trace-data.gp");
}
