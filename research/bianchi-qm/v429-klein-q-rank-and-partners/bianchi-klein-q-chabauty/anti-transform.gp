{
read("bianchi-mod7-axis-quartic/axis-control-data.gp");
read("bianchi-mod7-axis-quartic/jmap-data.gp");
read("bianchi-klein-q-chabauty/transform.gp");
sy=polsym(P42,82);GG=matrix(21,21,i,j,sy[2*i+2*j-1]/2);
Vp=GG^-1*MomP;Vm=GG^-1*MomM;B=Vp~*GG*Vm;
if(matdet(B)==0,error("degenerate canonical pairing"));
Aanti=(A~)^-1*B;Aanti*=denominator(Aanti);Aanti/=gcd(Vec(Aanti));
a=-1;b=1;
Fa=-a^2*x^4+a*(3*a^3+19*b^2)*y^4+3*z^4+6*a^2*y^2*z^2+6*a*z^2*x^2-6*(a^3+6*b^2)*x^2*y^2-12*a*b*y^2*z*x+18*b*z^2*x*y+2*a*b*x^3*y-12*b*x^3*z-2*(4*a^3+21*b^2)*y^3*z+2*a^2*b*y^3*x-8*a*z^3*y;
rat=substvec(Fa,[x,y,z],Vec(Aanti*[x,y,z]~))/F1;
c=polcoef(polcoef(polcoef(rat,0,x),0,y),0,z);
if(rat!=c||c==0,error("not an anti-isomorphism"));
print("anti transform ",Aanti," scalar=",c);
write("bianchi-klein-q-chabauty/anti-transform-data.gp","Aanti=",Aanti,";");
write("bianchi-klein-q-chabauty/anti-transform-data.gp","Fa=",Fa,";");
print("PASS exact anti-HK isomorphism from dual canonical pairing");
}
