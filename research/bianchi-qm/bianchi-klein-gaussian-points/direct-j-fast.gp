{
x;y;z;w;
read("bianchi-klein-gaussian-points/models.gp");V=[x,y,z];F=Fd;P=[-1,1,1];OO=[0,1,0];if(substvec(F,V,P)!=0||substvec(F,V,OO)!=0,error("point"));
D=matrix(3,3,i,j,deriv(deriv(F,V[i]),V[j]));H=matdet(D);g=vector(3,i,deriv(H,V[i]))~;J=matdet(matconcat([D,g;g~,Mat(0)]));
j0=(-162432+186624*ii)/41;jp=j0*(substvec(J,V,P)/substvec(J,V,OO))^3*(substvec(H,V,OO)/substvec(H,V,P))^7;
print("exact new point j=",jp);
write("bianchi-klein-gaussian-points/newj.gp","newj=",lift(jp),";");
print("PASS exact direct modular j from normalized covariants");
}
