rc(q)=lift(-polcoef(charpoly(q,'w),0));
{
read("bianchi-from-hecke-mod25/field-E2-data.gp");
read("bianchi-from-hecke-mod25/family-E2-data.gp");
read("bianchi-from-hecke-mod25/recovered.gp");
read("bianchi-from-hecke-mod25/candidates.gp");
read("bianchi-mod25-hecke-D3/trace-data.gp");
K=nfinit(y^2-y+1);KB=bnfinit(y^2-y+1,1);ww=Mod(y,y^2-y+1);nf=nfinit(newP);wf=Mod(iz,newP);
if(#cands!=1,error("expected only one tuple"));v=cands[1];t=(v[1]+v[2]*ww)/(v[3]+v[4]*ww);tf=subst(lift(t),y,wf);
ratio=Mod(subst(Q1,x,tf)/subst(Q2,x,tf),newP);
roots1=nfroots(nf,x^5-ratio/drec);roots2=nfroots(nf,x^5-ratio*drec);
if(#roots1+#roots2!=1,error("exact Kummer ambiguity or failure"));
if(#roots1,if(Mod(roots1[1],newP)^5!=ratio/drec,error("root1")),if(Mod(roots2[1],newP)^5!=ratio*drec,error("root2")));
print("parameter ",t," exact fifth roots direct/inverse ",#roots1,"/",#roots2);
E=ellinit([0,0,0,subst(A,x,t),subst(B,x,t)],K);
N=ellglobalred(E)[1];NN=idealnorm(K,N);if(N!=target_cond || NN!=target_cond_norm,error("conductor mismatch"));
for(i=1,#TA,p=TA[i][1];wr=TA[i][2];qr=select(q->rc(nfmodpr(K,ww,q))==wr,idealprimedec(K,p));if(#qr!=1 || ellap(E,qr[1])!=TA[i][3],error("exact Hecke mismatch ",i)));
Em=ellminimalmodel(ellinit(E[1..5],KB));
print("conductor ",N," norm ",NN," exact Hecke agreement ",#TA);
print("minimal model ",Em[1..5]," j ",E.j);
write("bianchi-from-hecke-mod25/constructed.gp","param=",t,";");
write("bianchi-from-hecke-mod25/constructed.gp","Model=",Em[1..5],";");
print("PASS exact Kummer and source-only conductor/Hecke realization");
}
