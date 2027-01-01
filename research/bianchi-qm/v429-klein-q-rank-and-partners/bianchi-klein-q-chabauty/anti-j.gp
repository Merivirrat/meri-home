{
read("bianchi-klein-q-chabauty/anti-jmap-data.gp");read("bianchi-klein-q-chabauty/anti-transform-data.gp");
for(i=1,2,p=if(i==1,[-1,-1,1],[12,-21,20]);
 if(substvec(Fa,[x,y,z],p)!=0,error("point"));
 j=1728*substvec(Ja,[x,y,z],p)^3/(ka*substvec(Ha,[x,y,z],p)^7);
 pp=Aanti^-1*p~;pp*=denominator(pp);pp/=gcd(Vec(pp));
 print("point=",p," source=",pp," j=",j);
 print("numerator factor ",factor(numerator(j))," denominator factor ",factor(denominator(j))," j-1728 numerator factor ",factor(numerator(j-1728)));
 );
}
