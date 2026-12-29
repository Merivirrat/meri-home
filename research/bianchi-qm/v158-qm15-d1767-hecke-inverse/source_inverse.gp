/* Requires independent extraction in cubic.gp. No known Shimura parameter
   or geometric t or tprime is used; search starts at unit radius 1. */
read("source_only.gp");
assert(a)=if(!a,error("assertion failed"));
D=matsize(CERT)[2];assert(D==2);
tunit=vector(#bm.fu,i,bm.fu[i]);
B0=1; Lst=List(); ans=List(); pairs=0;
{forvec(e=vector(#tunit,k,[-B0,B0]),
 for(j=0,bm.tu[1]-1,
  ex=Col(concat(concat([j],Vec(e)),vector(#SM,k,0)));
  mc=Mod(ex,3);
  if(matrank(concat(CERT,mc))!=D,next);
  t=prod(i=1,#GM,GM[i]^ex[i]);
  if(t==1,next);
  F0=(t-1)^2/t;
  listput(Lst,[t,mc,F0])
 )
)};
print("Unit radius ",B0," surviving unit count ",#Lst);
Km=Mat([Col(Vec(1,-8)),Col(Vec(lift(wM),-8))]);
{for(i=1,#Lst,for(j=1,#Lst,
 if(Lst[i][3]*Lst[j][3]!=25,next);
 if(matrank(Mat([Lst[i][2],Lst[j][2]]))!=2,next);
 pairs++;
 t=Lst[i][1];q=Lst[j][1];
 v=(q*(t-1)^2-t^2-21/2*t-1)/5;
 assert(v^2==t*(t*t+17/4*t+1));
 X=16*(t+1/t)+50;
 Y=64*v*(1-1/t^2);
 assert(Y^2==(X-82)*(X-18)*(X+18));
 if(Y==0,next);
 ss=(X^2-324)/(2*sM*Y);
 yy=X/(2*sM)-sM*ss^2;
 assert(yy^2==-(3*ss^2+1)*(ss^2+27));
 sc=matinverseimage(Km,Col(Vec(lift(ss),-8)));
 yc=matinverseimage(Km,Col(Vec(lift(yy),-8)));
 if(#sc!=2||#yc!=2,next);
 J0=ss^2/9;
 print("Recovered K point s=",Vec(sc)," y=",Vec(yc)," j=",lift(J0)," unit vectors=",lift(Lst[i][2]),";",lift(Lst[j][2]));
 if(setsearch(Set(Vec(ans)),lift(J0))==0,listput(ans,lift(J0)));
))};
print("Valid ordered unit pairs ",pairs);
print("Recovered j list ",Set(Vec(ans)));
print("UNIT INVERSE COMPLETE for stated finite radius (not global rational-point completeness)");
