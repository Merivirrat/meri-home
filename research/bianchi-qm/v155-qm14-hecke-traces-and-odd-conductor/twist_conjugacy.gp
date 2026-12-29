models=[[109,-4/9,[[-49,-4,-14,1,25]],[[6601996184,-1520088296],[16451225616,-1870559904],[31111425660,383495460],[5023587520,1568183120],[-4235256690,299830110],[-625160004,-51831624],[26351339,-4068491]]],[989,-4/25,[[189,4,54,-1,-125]],[[-6556343472,-1088017952],[20877924312,-853526688],[15338716470,-28163730],[3843222390,107523640],[-114287355,32624445],[-117785178,3080322],[-11629737,-290817]]]];
{for(k=1,2,D=models[k][1];co=models[k][4];v=models[k][3][1];P=y^2+D;nf=nfinit(P);w=Mod(y,P);B=matdiagonal([1,14,3*D]);q=[v[1]+v[2]*w,v[3]+v[4]*w,v[5]/w]~;qc=conj(q);dd=[x,1,0]~;
 G=(dd~*B*dd)*q-2*(q~*B*dd)*dd;Gc=(dd~*B*dd)*qc-2*(qc~*B*dd)*dd;
 m=(Gc[1]*q[3]-Gc[3]*q[1])/(Gc[2]*q[3]-Gc[3]*q[2]);n=numerator(m);den=denominator(m);if(poldegree(n)>1||poldegree(den)>1,error("not Mobius"));if(poldegree(n)==0&&poldegree(den)==0,error("constant"));
 F=sum(i=1,7,(co[i][1]+co[i][2]*w)*x^(i-1));Fc=sum(i=1,7,(co[i][1]-co[i][2]*w)*x^(i-1));M=sum(i=1,7,(co[i][1]+co[i][2]*w)*n^(i-1)*den^(7-i));
 g=Fc/M;if(type(g)=="t_RFRAC"||poldegree(g)>0||Fc!=g*M,error("wrong ratio"));
 g=polcoeff(g,0,x);print("D=",D," Mobius numerator=",n," denominator=",den," scalar=",g," norm=",norm(g));
 print("square? ",nfroots(nf,x^2-g)," ideal factor=",idealfactor(nf,g));roots=nfroots(nf,x^2+g/10);if(#roots!=2,error("square class -10"));print("scalar/(-10) square roots=",roots);
)};
