for(let [DD,J,coeffs] of [[2315,-2,[["-17929294604135505920","1629267007675034624"],["-112365451894919116800","-1044467490194299392"],["33369545297424232320","-1129602707583709632"],["11963587398884113280","135842340138449464"],["-257903209940818980","31509253250879664"],["-90428286069413040","474808517014962"],["-1295960650310855","-39075644570872"]]]]){let D=BigInt(DD);const assert=(x,msg)=>{if(!x)throw Error(msg)};
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;return b?gcd(b,a%b):a};
const N=(a,b,c)=>{assert(c!==0n,"nonzero denominator");let g=gcd(gcd(a,b),c);if(c<0n)g=-g;return[a/g,b/g,c/g]};
const K=n=>[BigInt(n),0n,1n],A=(x,y)=>N(x[0]*y[2]+y[0]*x[2],x[1]*y[2]+y[1]*x[2],x[2]*y[2]),S=(x,y)=>A(x,[-y[0],-y[1],y[2]]),M=(x,y)=>N(x[0]*y[0]-D*x[1]*y[1],x[0]*y[1]+x[1]*y[0],x[2]*y[2]),I=x=>N(x[0]*x[2],-x[1]*x[2],x[0]**2n+D*x[1]**2n),C=(n,x)=>M(K(n),x),P=(a,n)=>{let r=K(1);while(n--)r=M(r,a);return r};
const fac=n=>{let a=1n;for(let i=2;i<=n;i++)a*=BigInt(i);return a},fall=(n,k)=>n>=k?fac(n)/fac(n-k):0n,comb=(n,k)=>fac(n)/(fac(k)*fac(n-k));
function ub(a,b,r){
 let m=a.length-1,n=b.length-1,out=Array.from({length:m+n-2*r+1},()=>K(0));
 for(let i=0;i<=m;i++)for(let j=0;j<=n;j++){
  let s=i+j-r;if(s<0||s>=out.length)continue;
  let c=0n;for(let k=0;k<=r;k++)c+=(k%2===0?1n:-1n)*comb(r,k)*fall(i,r-k)*fall(m-i,k)*fall(j,k)*fall(n-j,r-k);
  out[s]=A(out[s],C(c,M(a[i],b[j])))
 }
 return out.map(x=>M(x,N(fac(m-r)*fac(n-r),0n,fac(m)*fac(n))))
}
let ab=coeffs.map(x=>x.map(BigInt)),f=ab.map(([a,b])=>[a,b,1n]),i=ub(f,f,4),d=ub(i,i,2),u=ub(f,i,4),v=ub(i,u,2),z=ub(i,v,2);
let a=ub(f,f,6)[0],b=ub(i,i,4)[0],c=ub(i,d,4)[0],e=ub(z,u,2)[0];
let I2=C(-120,a),I4=A(C(-720,P(a,2)),C(6750,b)),I6=A(A(C(8640,P(a,3)),C(-108000,M(a,b))),C(202500,c)),I10=[C(-62208,P(a,5)),C(972000,M(P(a,3),b)),C(1620000,M(P(a,2),c)),C(-3037500,M(a,P(b,2))),C(-6075000,M(b,c)),C(-4556250,e)].reduce(A,K(0));

let det=A(S(M(u[0],S(M(v[1],z[2]),M(v[2],z[1]))),M(u[1],S(M(v[0],z[2]),M(v[2],z[0])))),M(u[2],S(M(v[0],z[1]),M(v[1],z[0]))));
assert([I2,I10,det].every(x=>x.slice(0,2).some(v=>v!==0n)),"nonzero discriminant, I2, covariant determinant");
let inv=[M(P(I2,5),I(I10)),M(M(P(I2,3),I4),I(I10)),M(M(P(I2,2),I6),I(I10))];
let j=K(J),poly=(coeff,j)=>coeff.reduceRight((s,c)=>A(M(s,j),K(c)),K(0));
let s2=poly([36,-180,153,-240,346,-60,9],j),s3=poly([243,0,3240,-6048,11610,-8064,2600,-2016,675],j),s5=C(243,[A(j,K(1)),A(P(j,2),K(1)),A(P(j,2),K(3)),poly([2,1,1],j)].map(u=>P(u,2)).reduce(M,K(1))),s6=C(243,poly([435,576,2592,2208,6792,6180,11971,9984,12532,8548,7533,4032,2612,1068,525,160,61,12,3],j));
let expected=[M(C(8192n*243n,P(s6,5)),I(P(s5,6))),M(M(C(512n*243n,s2),P(s6,3)),I(P(s5,4))),M(M(C(128n*81n,A(C(4,M(s2,s6)),M(s3,s5))),P(s6,2)),I(P(s5,4)))];
for(let [k,x] of inv.entries())assert(x.every((n,j)=>n===expected[k][j]),"direct Lin–Yang formula "+k);
console.log("exact absolute invariants and nondegeneracy verified",D.toString(),J);
}
