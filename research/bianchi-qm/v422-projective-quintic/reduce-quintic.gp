{
read("bianchi-projective-quintic/quintic-data.gp");
K=nfinit(y^2-y+1);ww=Mod(y,y^2-y+1);
R=rnfpolredabs(K,Q5,1);P5=R[1];xx=R[2];
if(subst(Q5,x,xx)!=0 || poldegree(P5)!=5,error("invalid field map"));
disc=rnfdisc(K,P5)[1];nd=idealnorm(K,disc);if(nd!=5^10*73^4,error("relative discriminant"));
D=poldisc(P5);rt=nfroots(K,x^2-D/5);if(#rt!=2 || rt[1]^2!=D/5,error("disc squareclass"));
print("P5=",P5," disc ideal ",disc," norm ",nd," polynomial disc/5 root ",rt[1]);
write("bianchi-projective-quintic/quintic-small.gp","P5=",P5,";");
print("PASS reduced projective quintic and exact discriminant");
}
