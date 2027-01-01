{
read("bianchi-klein-gaussian-selmer/field-data.gp");B=bnfinit(P,1);print("class prior ",B.clgp);
print("bnfcertify flag0 ",bnfcertify(B));
print("PASS full unconditional certification if preceding result = 1");
}
