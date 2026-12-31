read("audit-vary-data.gp");
{for(i=1,#AUDIT,my(r=AUDIT[i],p=r[1],a=r[2],tr=r[3],f=y^3-y^2+(2*a-1)*y+a+3,v=r[4]+r[5]*y+r[6]*y^2,d=37+7*a,h=polresultant(f,(x-y-r[7]*y^2)^2-d*v^2,y));h=Mod(1,p)*h;if(Vec(liftall(h))!=Vecrev(r[9]),error("norm mismatch",i));my(t=2);if(poldisc(h)!=0,my(P=liftall(hyperellcharpoly(h)),b1=-polcoef(P,3),b2=polcoef(P,2),ok=0);for(T=-2,2,if(b1==T*tr&&(b2-tr^2)%p==0,ok=1));if(b1==0&&(b2+tr^2)%p==0,ok=1);t=ok);if(t!=r[8],error("filter mismatch",i,t,r[8])));}
print(["independent GP norms, finite-field Euler test PASS",#AUDIT]);
