{
read("bianchi-projective-quintic/vector-data.gp");
K=nfinit(y^2-y+1);ww=Mod(y,y^2-y+1);
for(k=1,2,Q=if(k==1,Q1,Q2);
 print("start reduction ",k);
 R=rnfpolredabs(K,Q,1);P=R[1];a=R[2];
 if(subst(Q,x,a)!=0 || poldegree(P)!=12,error("bad relative map"));
 print("relative reduced ",P);
 print("relative disc norm ",idealnorm(K,rnfdisc(K,P)[1]));
 write("bianchi-projective-quintic/vector-reduced.gp","P",k,"=",P,";");
);
print("PASS reduced vector fields");
}
