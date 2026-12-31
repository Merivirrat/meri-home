eb(z)={my(u=sqrt(normcurve(z)+O(5^N)));ev(z,u);};
{outv=vector(3,j,my(res=[1,2,4][j]);vector(5,i,lift(Mod(lift(eb(res+5*(i-1))/5),5))));if(outv!=[[2,4,1,3,0],[0,3,4,3,0],[1,1,0,3,0]],error("all residue disks"));print("ALL independent PARI ",outv);}
