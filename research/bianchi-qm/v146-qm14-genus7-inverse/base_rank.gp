\\ Jac(D) where D:y²=−4s⁴−11s²−8.
E=ellminimalmodel(ellinit([-27*505,27*22682]));
print("Jac(D) model=",E[1..5]," conductor=",ellglobalred(E)[1]," rank=",ellrank(E)," torsion=",elltors(E));
for(i=1,2,D=[-53,-1187][i];T=ellminimalmodel(elltwist(E,quaddisc(D)));print(D," rank=",ellrank(T)," torsion=",elltors(T)));
