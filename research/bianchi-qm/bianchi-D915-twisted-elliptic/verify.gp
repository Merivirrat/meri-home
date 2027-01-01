a;x;K=nfinit(a^2-a+229);b=Mod(a,K.pol);D=-915;
read("/tmp/v445-D915-source.gp");
OR=List();forprime(p=2,1000,P=idealprimedec(K,p);for(j=1,#P,H=idealhnf(K,P[j]);listput(OR,[p^(P[j].f),H[1,2],p,P[j]])));OR=vecsort(Vec(OR),[1,2])[1..26];
{
for(i=1,4,d=[-3*b-29,9*b+87,-15*b-145,45*b+435][i];E=ellinit([(-375/61)*d^2,(-250/61)*d^3],K);if(ellglobalred(E)[1]!=idealhnf(K,9),error("conductor"));
 T=vector(#OR,k,ellap(E,OR[k][4]));match=List();for(j=1,#TARGET,t0=TARGET[j][2];k=1;ok=1;while(k<=#OR,z=k;while(z<#OR&&OR[z+1][1]==OR[k][1],z++);if(vecsort(T[k..z])!=vecsort(t0[k..z]),ok=0;break);k=z+1);if(ok,listput(match,TARGET[j][1])));
 signed=select(j->T==TARGET[j][2],vector(#TARGET,k,k));if(#signed!=1,error("signed unique"));print("twist ",lift(d)," trace unordered matches ",Vec(match)," signed match ",TARGET[signed[1]][1]," trace ",T);
);
}
