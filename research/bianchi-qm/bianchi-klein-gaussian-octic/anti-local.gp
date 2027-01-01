x;y;z;t;w;
{
read("bianchi-klein-gaussian-points/models.gp");K=nfinit(t^2+1);ki=Mod(t,K.pol);pk=idealprimedec(K,2)[1];F=subst(liftall(Fa),w,ki);q=1+ki;VK=[x,y,z];
for(chart=1,3,V=select(j->j!=chart,[1,2,3]);u=VK[V[1]];v=VK[V[2]];f=subst(F,VK[chart],1);fu=deriv(f,u);fv=deriv(f,v);L=[[0,0]];done=0;
 for(n=1,12,W=List();step=q^(n-1);for(j=1,#L,for(a=0,1,for(b=0,1,aa=L[j][1]+a*step;bb=L[j][2]+b*step;if(chart==2&&idealval(K,aa,pk)==0,next);if(chart==3&&(idealval(K,aa,pk)==0||idealval(K,bb,pk)==0),next);ef=substvec(f,[u,v],[aa,bb]);if(idealval(K,ef,pk)<n,next);vd=min(idealval(K,substvec(fu,[u,v],[aa,bb]),pk),idealval(K,substvec(fv,[u,v],[aa,bb]),pk));if(n>2*vd,print("dyadic anti locally soluble witness chart ",chart," coords ",liftall([aa,bb])," precision ",n," derivative ",vd);done=1;break(3));listput(W,[aa,bb]);)));if(done,break);L=Vec(W);print("anti chart ",chart," n=",n," #",#L);if(#L==0,break));if(done,break);
);
}
