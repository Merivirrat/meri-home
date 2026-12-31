read("torsor.gp");
scpl=nfbasistoalg(F,[-4,-60,84,108,-24,8,-32,28]~);nu=a3/scpl^3;wi=r+1/r;p4=z^4-3*z^3+3*z^2+15*z-18;B4=bnfinit(p4,1);if(!bnfcertify(B4)||subst(p4,z,wi),error("F0")); zz=Mod(z,p4);cp=165*zz^3-812*zz^2+2071*zz-1537;nu4=-1308*zz^3+6973*zz^2-18391*zz+16439;cm=nu4^2;
if(subst(lift(cp),z,wi)!=nu^2||subst(lift(nu),y,1/r)!=-nu,error("descent sign"));sig=Mod(Mat(vector(2,i,Col(sqbits(subst(lift(sg[i]),y,1/r)^-1)))),3);if(sig!=-matid(2)*Mod(1,3),error("wrong eigenspaces"));print(["phi decomposition +/-",0,2]);
S4=concat(Vec(idealprimedec(B4,2)),Vec(idealprimedec(B4,3)));
comp(c,dplus)={my(src=c/(-27),E=ellinit([0,src],B4),EE=ellinit([0,c],B4),finite=[],mn=0);for(j=1,#S4,my(q=S4[j],l=elllocalred(E,q),k=elllocalred(EE,q),r=k[4]/l[4]*idealnorm(B4,q)^idealval(B4,k[3][1]/l[3][1],q));finite=concat(finite,r);mn+=valuation(r,3));my(real=sum(i=1,B4.sign[1],nfeltsign(B4,src)[i]>0),cx=B4.sign[2],h0s=nfeltispower(B4,src,2),h0d=nfeltispower(B4,c,2),ratio=mn-real-cx+h0s-h0d,dual=dplus-ratio,upper=dplus+dual-h0s-h0d);print(["Sel_phi,Sel_dual,MWupper",dplus,dual,upper,"Cassels",finite,-real,-cx,h0s-h0d,ratio]);if(upper!=2,error("rank bound"));};
comp(cp,0);comp(cm,2);
