f0=z^4-3*z^3+3*z^2+15*z-18; F0=nfinit(f0); b4(v)=nfbasistoalg(F0,Col(v));
p=y^8-3*y^7+7*y^6+6*y^5-6*y^4+6*y^3+7*y^2-3*y+1; F=nfinit(p); r=Mod(y,p); b8(v)=nfbasistoalg(F,Col(v));
a=(7*r^7-18*r^6+39*r^5+69*r^4-41*r^3+45*r^2+82*r-11)/8; th=(25*r^7-30*r^6+57*r^5+411*r^4+249*r^3-45*r^2+334*r+243)/24; D=(5*r^7-22*r^6+61*r^5-37*r^4-27*r^3+79*r^2-54*r+11)/4; f=x^4+(-18*a-84)*x^2+(-144*a-344)*x-279*a-291; if(a^2-a+11||subst(f,x,th),error("cusp algebra"));g=-divrem(f,x-th)[1]/D;
tp=b8([-546032855212,-61058051249,77823781831,63375643371,-7353098648,-10847120298,25801409687,-10824484156])/123312350059; wp=b8([17068448978,-8895819886,-96587504646,-139747480436,53918046292,48273877438,12729694990,13706288314])/123312350059; if(subst(g,x,tp)!=wp^3||poldegree(minpoly(tp))!=8,error("quotient")); print("original degree-eight quotient has F-point; parameter has degree 8 over Q");
wi=r+1/r;zet=Mod(z,f0);if(subst(f0,z,wi),error("F0")); emb4(t)=subst(lift(t),z,wi);
bu=165*zet^3-812*zet^2+2071*zet-1537;unit4=-1308*zet^3+6973*zet^2-18391*zet+16439;B=-27*16*poldisc(g);scaleplus=b8([-4,-60,84,108,-24,8,-32,28]);scaleminus=b8([-92,292,-172,-212,264,48,-248,276]);if(emb4(bu)*scaleplus^6!=B||emb4(unit4^2)*scaleminus^6!=B,error("isomorphisms"));
E1=ellinit([0,bu],F0); E2=ellinit([0,unit4^2],F0);P1=[b4([161,-82,-61,34])/36,b4([27,-166,-3,2])/72];P2=[b4([57540198,267641418,539487599,114211990])/22671003,b4([-1486355127191630,521349315690203,432122173149830,-191452055191156])/62322587247];if(!ellisoncurve(E1,P1)||!ellisoncurve(E2,P2)||ellorder(E1,P1)||ellorder(E2,P2),error("non-torsion witnesses"));
sg(t)=subst(lift(t),y,1/r);
rat=scaleminus/scaleplus;if(sg(rat)!=-rat,error("quadratic twist"));print("non-torsion quartic F0-points in both +/- parts, independent over F");
