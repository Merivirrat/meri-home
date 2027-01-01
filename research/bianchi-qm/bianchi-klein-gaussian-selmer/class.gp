{
read("bianchi-klein-gaussian-selmer/field-data.gp");B=bnfinit(P,1);print("provisional class invariants ",B.cyc," signature ",B.sign);
S=concat(vector(3,j,idealprimedec(B,[2,7,41][j])));print("S degrees ",vector(#S,j,[S[j].p,S[j].e,S[j].f]));
U=bnfsunit(B,S);print("provisional S class ",U[5][1]," S generators ",#U[1]," expected rank ",B.sign[1]+B.sign[2]+#S);
print("candidate S units ready");
}
