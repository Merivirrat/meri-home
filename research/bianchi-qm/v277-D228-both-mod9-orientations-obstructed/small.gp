read("desc.gp");
best=10^10;
for(i=-5,5,for(j=-5,5,forvec(k=vector(3,h,[-1,1]),my(scl=B0.fu[1]^i*B0.fu[2]^j*prod(h=1,3,BS0[1][h]^k[h]),u=desc/scl^3,vv=nfalgtobasis(B0,u));if(denominator(vv)>1,next);my(h=vecmax(abs(vv)));if(h<best,best=h;nuS=u;scS=scl))));
print(["small nu",nuS,scS,best,nfalgtobasis(B0,nuS)~,norm(nuS)]);if(nuS*scS^3!=desc,error("wrong reduction"));

