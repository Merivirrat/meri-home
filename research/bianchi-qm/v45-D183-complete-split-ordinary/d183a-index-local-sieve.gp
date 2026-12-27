P=x^6-2*x^5+4*x^4-14*x^3+59*x^2-108*x+76;b=bnfinit(P,1);al=Mod(x,P);a=(-al^3+al^2-al+5)/(al-1);
S=concat(idealprimedec(b,2),idealprimedec(b,61));su=bnfsunit(b,S);G=[b.fu[1],b.fu[2],Mod(su[1][6],P)];s1=Mod(su[1][1],P);s3=Mod(su[1][3],P);s4=Mod(su[1][4],P);q=1009;
toff(z)=Mod(lift(z)*Mod(1,q),P*Mod(1,q));
vecp(z)=vector(6,i,polcoeff(lift(z),i-1))~;
B=Mat(vector(6,i,vecp([1,a,al,a*al,al^2,a*al^2][i])));Binv=B^-1;Bmod=Mod(Binv[5..6,],q);print(Binv[5..6,]);
g=vector(3,i,toff(G[i]));bb=16;n=2*bb+1;tab=vector(2,i,vector(n,j,g[i]^(j-bb-1)));
L=vector(n*n,i,tab[1][(i-1)\n+1]*tab[2][(i-1)%n+1]);cnt=0;found=0;tests=0;
for(k=1,3,for(r=0,2,for(z=0,16,e6=-2*z;e3=[0,-4,-8][k];e4=[0,32,52][k]-8*r-4*e6;bas=s1^r*s3^e3*s4^e4*G[3]^e6;base=toff(bas);for(i=1,#L,tests++;v=vecp(base*L[i]);if(Bmod*v==[0,0]~,ee=[(i-1)\n-bb,(i-1)%n-bb];gam=bas*G[1]^ee[1]*G[2]^ee[2];coords=Binv*vecp(gam);cnt++;if(coords[5]==0&&coords[6]==0,found++;print(["FOUND",k,r,e3,e4,e6,ee,coords[1..4]])))))));
print(["checked",tests,"modular survivors",cnt,"exact hits",found])
