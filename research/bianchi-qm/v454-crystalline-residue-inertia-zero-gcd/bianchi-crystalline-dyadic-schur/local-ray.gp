a;B=bnfinit(a^2-a+161,1);
if(!bnfcertify(B),error("class group certificate"));
if(B.clgp.cyc!=[3],error("class group"));
P=idealprimedec(B,2);Q=idealprimedec(B,3);
if(#P!=1||P[1].e!=1||P[1].f!=2||#Q!=1||Q[1].e!=1||Q[1].f!=2,error("inert"));
{
for(i=1,2,
 M=if(i==1,idealhnf(B,2),idealhnf(B,6));
 RC=bnrinit(B,M,1);CC=if(i==1,[9],[36]);
 if(RC.cyc!=CC,error("ray group",RC.cyc));
 print("level ",if(i==1,1,81)," modulus norm ",idealnorm(B,M)," class ", B.clgp.cyc," ray ",RC.cyc,
       "; every element of order <=3 is killed by all characters to F4*");
);
print("Exact ray class and inertia exponent checks PASS");
}
