default(parisizemax,600000000);
go()={for(j=1,2,my(N=[1849,7396][j],d=[130,151][j],B=mfinit([N,2],0),H,M=mfheckemat(B,3));if(mfdim(B)!=d,error("dim"));H=matker(M^2-10*matid(d));if(matsize(H)[2]!=[0,2][j],error("T3 kernel"));print([N,d,"T3-square kernel",matsize(H)[2]]);if(j==2,if(matrank(mfheckemat(B,11)*H-3*H)!=2,error("T11 kernel"));print("T11=3 kernel 0")));print("PASS independent exact D43 low-level exclusions.");};
go();
