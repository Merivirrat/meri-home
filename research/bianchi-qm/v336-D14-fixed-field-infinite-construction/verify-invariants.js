for(let [DD,J,coeffs] of [[29,[7,2,10],[["768127920","497967400"],["-2701067376","-28178136"],["812011340","-189342860"],["121596440","76531140"],["-81729550","-5287100"],["9868950","-1271970"],["194716","152111"]]],[29,[931,529,5825],[["819600976656","406610259048"],["-2053439381448","213908948064"],["-727073786460","-108469850580"],["12036887940","-42845615120"],["31759555590","-3857197680"],["3473436582","155359974"],["80026216","31810053"]]],[29,[360962,30353,493330],[["4721311317244536","-3182445708815520"],["12837026639233440","643756769672184"],["-454824025247760","313020634348800"],["618500117041800","37833205868780"],["-49767503919210","23060216428200"],["7190465640120","537647994744"],["-1115620468879","331910577510"]]]]){let D=BigInt(DD);const assert=(x,msg)=>{if(!x)throw Error(msg)};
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
// Also calculate Lin–Yang (17) directly, not only by comparison with stored values.
let j=N(BigInt(J[0]),BigInt(J[1]),BigInt(J[2])),q=M(j,A(j,K(-1))),poly=(coeff,j)=>coeff.reduceRight((s,c)=>A(M(s,j),K(c)),K(0)),g=poly([3,-6,1,4,4,-6,3],j),h=poly([100,-80,-138,120,233,-34,-29,48,36],j);
let expected=[M(C(8192,P(g,5)),I(P(q,12))),M(M(C(512,P(g,3)),P(A(C(3,j),K(5)),2)),I(P(q,8))),M(M(C(128,P(g,2)),h),I(P(q,8)))];
for(let [k,x] of inv.entries())assert(x.every((n,j)=>n===expected[k][j]),"direct Lin–Yang formula "+k);
console.log("D14 absolute invariants and nondegeneracy verified",D.toString(),J);
}


