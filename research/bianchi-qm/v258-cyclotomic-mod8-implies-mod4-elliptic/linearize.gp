zz=Mod(x,x^4+1);ii=zz^2;rt=zz+zz^(-1);if(rt^2!=2||ii^2!=-1,error("cyclotomic ring"));HH=[1,1;1,-1]/rt;UU=zz^5*[1,0;0,ii];I2=matid(2);S=[0,-1;1,0];T=[1,1;0,1];gens=[S,T];ims=[HH,UU];gm=Map();im=Map();order=List([I2]);key(a)=sum(i=1,2,sum(j=1,2,(a[i,j]%8)*8^(2*(i-1)+j-1)));
mapput(gm,key(I2),1);mapput(im,key(I2),I2);
{my(i=1);while(i<=#order,my(a=order[i],A=mapget(im,key(a)));for(j=1,2,my(b=lift(Mod(1,8)*a*gens[j]),B=A*ims[j],u=key(b));if(mapisdefined(gm,u),if(mapget(im,u)!=B,error("not linear on SL2 mod8",a,j)),listput(order,b);mapput(gm,u,#order);mapput(im,u,B)));i++);}
if(#order!=384,error("not full SL2"));for(i=1,4,my(d=[1,3,5,7][i],em=mapget(im,key(d*I2)));if(em!=kronecker(2,d)*I2,error("wrong scalar",d)));
{for(i=1,4,my(d=[1,3,5,7][i],D=[1,0;0,d]);for(j=1,#order,my(a=order[j],A=mapget(im,key(a)),C=matrix(2,2,i,j,subst(lift(A[i,j]),x,zz^d)));if(mapget(im,key(D*a*D))!=C,error("semilinear incompatibility",d,a))));}
print("PASS exact Q(zeta8) linear matrices for all 384 elements, 768 right multiplication edges in SL2(Z/8). Scalars dI mapped to (2/d)I; all 1536 cyclotomic determinant compatibilities hold.");
P1=[0,1;1,0];P2=[0,-ii;ii,0];P3=[1,0;0,-1];
if(HH*P1*HH^-1!=P3||HH*P2*HH^-1!=-P2||HH*P3*HH^-1!=P1,error("Hadamard rotation"));if(UU*P1*UU^-1!=P2||UU*P2*UU^-1!=-P1||UU*P3*UU^-1!=P3,error("phase rotation"));print("PASS Pauli-triple adjoint rotations S: X<->Z,Y->-Y and T: X->Y,Y->-X,Z->Z; conjugate i gives Y->-Y.");
