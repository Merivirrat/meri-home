default(parisizemax,700000000);
go()={my(B=mfinit([8208,2,76],0),de=mfdim(B),H=matid(de),C,M,R);print(["init",de,getwalltime()]);for(j=1,7,my(p=[5,7,11,13,31,23,61][j],aa=[10,-10,-1,0,-3,0,-3][j]);M=mfheckemat(B,p);C=if(j<4,M*(M*H)-aa*H,if(j==6,(M-2*mfheckemat(B,11))*H,M*H-aa*H));H=H*matker(C);print(["T-constraint",p,aa,matsize(H)[2],getwalltime()]);if(matsize(H)[2]==4,break()));if(matsize(H)[2]!=4,error("more primes needed"));forprime(p=5,32,C=matinverseimage(H,mfheckemat(B,p)*H);print(["hecke-polynomial",p,charpoly(C)]));};
go();
