{
read("bianchi-mod7-septic/reduced-septics.gp");K=nfinit(base2);R=rnfequation(K,f2,1);P=R[1];ww=R[2];rr=Mod(x,P)-R[3]*ww;R2=polredbest(P,1);NP=R2[1];m=R2[2];ww=subst(lift(ww),x,m);rr=subst(lift(rr),x,m);
ii=-(ww^3+10*ww)/12;q=(ww^3+22*ww)/12;
if(ii^2!=-1||q^2!=-7||substvec(liftall(f2),[x,y],[rr,ww])!=0,error("relative field structure"));
F=nfinit(NP);print("absolute degree ",poldegree(NP)," disc factors ",factor(abs(F.disc))," rootdisc ",exp(log(abs(F.disc))/28));
write("bianchi-klein-gaussian-selmer/field-data.gp","P=",NP,";\nww=",lift(ww),";\nii=",lift(ii),";\nq=",lift(q),";\nrr=",lift(rr),";");
print("PASS maximal absolute degree28 Gaussian septic field");
}
