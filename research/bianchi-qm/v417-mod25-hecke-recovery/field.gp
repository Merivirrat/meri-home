{
E0=ellinit([0,0,0,-1,1]);
f=elldivpol(E0,5); P0=5^11*subst(f,x,x/5);
if(denominator(P0)!=1,error("bad poly"));
rd=polredabs(P0,1); fldpol=subst(rd[1],x,y); thx=subst(lift(rd[2]),x,y)/5;
print("P=",fldpol," theta=",thx);
if(subst(f,x,Mod(thx,fldpol))!=0,error("theta invalid"));
nf=nfinit(fldpol); print("sig ",nf.sign," discr ",factor(nf.disc));
print("begin bnf");
bnf=bnfinit(fldpol,1); print("cl ",bnf.clgp);
print("cert ",bnfcertify(bnf));
S=concat(vector(4,i,idealprimedec(nf,[2,5,23,4733][i])));
print("S lengths ",vector(4,i,#idealprimedec(nf,[2,5,23,4733][i])));
sunit=bnfsunit(bnf,S); print("S-class ",sunit[5]," S basis#",#sunit[1]," fu#",#bnf.fu);


}