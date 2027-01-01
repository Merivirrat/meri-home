{
read("bianchi-mod7-axis-quartic/axis-reference-data.gp");
a0=P42;a1=AA;a2=BB;p0=MomP;m0=MomM;c0=CP;s0=selP;s1=selM;
read("bianchi-mod7-axis-quartic/axis-control-data.gp");
if(P42!=a0 || AA!=a1,error("field/projector mismatch"));
if(BB==a2,
 if(MomP!=p0 || MomM!=m0 || CP!=c0 || selP!=s0 || selM!=s1,error("same orientation mismatch"));
 print("same orientation"),
 if(BB!=-a2,error("not sign swap"));
 if(MomP!=m0 || MomM!=p0 || CP[1,]!=c0[2,] || CP[2,]!=c0[1,] || selP!=s1 || selM!=s0,error("swap orientation mismatch"));
 print("swapped orientation");
);
print("PASS reference-assisted and source-only labels produce exactly same field/moments (up to overall orientation)");
}
