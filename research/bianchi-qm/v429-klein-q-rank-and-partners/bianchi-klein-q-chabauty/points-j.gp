{
read("bianchi-klein-q-chabauty/small-data.gp");
read("bianchi-klein-q-chabauty/transform.gp");
for(i=1,2,p=if(i==1,[0,1,0],[3,-7,2]);
 if(substvec(Fs,[x,y,z],p)!=0,error("bad point"));
 j=1728*substvec(Js,[x,y,z],p)^3/(ks*substvec(Hs,[x,y,z],p)^7);
 pp=A^-1*p~;pp*=denominator(pp);pp/=gcd(Vec(pp));
 print("point ",p," source coordinates ",pp," j=",j);
 );
}
