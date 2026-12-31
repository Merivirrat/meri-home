s=Mod(y,y^2+29);K=bnfinit(y^2+29,1);P=idealprimedec(K,2)[1];
C=[[-12750385648,752242904],[3549580776,-873176472],[-2680387220,937597360],[-826728980,-308070840],[266808430,96632410],[-183303414,1347108],[913132,-2951961]];
f=Polrev(apply(a->a[1]+a[2]*s,C),x);
b=34682245-12761320*s;c=-33769113+9809359*s;
U=x^2+(-59675-1337*s)/34231*x+(676228+36400*s)/102693;
H=x^3+(-449134-47236*s)/168129*x^2+(1119160+106918*s)/168129*x+(-12008626-1575742*s)/1513161;
if(f!=b*H^2+c*U^3||b==0||c==0||poldisc(U)==0||poldegree(gcd(H,U))!=0,error("3 torsion identity"));
print("f=b H^2+c U^3; U squarefree; H and U coprime PASS");
gam=161-29*s;z0=gam*b;print("radicand ",z0);if(idealval(K,rnfdisc(K,x^2-z0)[1],P)!=5,error("dyadic sign conductor"));print("sign conductor exp 5 PASS");
