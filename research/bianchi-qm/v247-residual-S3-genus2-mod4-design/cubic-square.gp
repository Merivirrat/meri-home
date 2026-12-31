absf=x^6-2*x^5+x^4+7*x^3+24*x^2+31*x+20;T=nfinit(absf);r=Mod(x,absf);aa=4/25*r^5-2/5*r^4+9/25*r^3+11/25*r^2+103/25*r+17/5;
if(aa^2-aa+8!=0||r^3-r^2+(2*aa-1)*r+aa+3!=0,error("residual field"));D=172-63*aa;der=3*r^2-2*r+2*aa-1;
{my(total=[0,0,0]);for(u=0,8,for(v=if(u==0,1,-8),8,my(t=u+v*aa,q=t^4-((3*r-1)^2-2*der)*t^2+der^2,idx=if(nfeltispower(T,q,2),1,if(nfeltispower(T,q*D,2),2,3)));if(q==0,error("singular"));total[idx]++));print(["144 shifts: failure densities 0,1/2,1/4 over K",total]);}
