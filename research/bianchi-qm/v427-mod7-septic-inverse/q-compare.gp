{
read("bianchi-mod7-septic-inverse/descended8.gp");
read("bianchi-mod7-axis-quartic/line-data.gp");
if(!nfisisom(P8new,P8),error("not isomorphic"));
if(polredbest(P8)!=P8new,error("reduction mismatch"));
print("PASS posthoc exact isomorphism with original unmarked octic");
}
