// v24: independent exact BigInt verifier for genus-two sextic over Q(w), w²=-107.
const coeffs=[["-102012096801151049548","14902521062822072820"],["-62811927080468404272","-1336696855274898600"],["-48376057129087691220","2034903648076796700"],["-11403620050706234190","-1701170300501135450"],["-3136486247967397920","-145885373913213900"],["59586451577572563","-165782992744793445"],["153427381798798337","0"]];
const target=[["68710058405189816250052581437375198979479368832","6197548246259940233200845914123843344592681472","9036332520073175130949577817703324271187"],["799165274446908207424828273842848","222391356456926921183904092489472","625703456466146447735094243"],["567238742866968412619866520708096","74189355011469263693958467145600","1877110369398439343205282729"]];
const assert=(x,msg)=>{if(!x)throw Error(msg)};
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;return b?gcd(b,a%b):a};
const N=(a,b,c)=>{assert(c!==0n,"nonzero denominator");let g=gcd(gcd(a,b),c);if(c<0n)g=-g;return[a/g,b/g,c/g]};
const K=n=>[BigInt(n),0n,1n],A=(x,y)=>N(x[0]*y[2]+y[0]*x[2],x[1]*y[2]+y[1]*x[2],x[2]*y[2]),S=(x,y)=>A(x,[-y[0],-y[1],y[2]]),M=(x,y)=>N(x[0]*y[0]-107n*x[1]*y[1],x[0]*y[1]+x[1]*y[0],x[2]*y[2]),I=x=>N(x[0]*x[2],-x[1]*x[2],x[0]**2n+107n*x[1]**2n),C=(n,x)=>M(K(n),x),P=(a,n)=>{let r=K(1);while(n--)r=M(r,a);return r};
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
for(let [k,x] of inv.entries())assert(x.map(String).join()===target[k].join(),"Igusa invariant "+k);
// Also calculate Lin–Yang (17) directly, not only by comparison with stored values.
let j=[35n,-2n,58n],q=M(j,A(j,K(-1))),poly=(coeff,j)=>coeff.reduceRight((s,c)=>A(M(s,j),K(c)),K(0)),g=poly([3,-6,1,4,4,-6,3],j),h=poly([100,-80,-138,120,233,-34,-29,48,36],j);
let expected=[M(C(8192,P(g,5)),I(P(q,12))),M(M(C(512,P(g,3)),P(A(C(3,j),K(5)),2)),I(P(q,8))),M(M(C(128,P(g,2)),h),I(P(q,8)))];
for(let [k,x] of inv.entries())assert(x.every((n,j)=>n===expected[k][j]),"direct Lin–Yang formula "+k);
console.log("all absolute Igusa invariants and nondegeneracy verified");
const p=11n,pn=11,mod=(n,m)=>(n%m+m)%m,m0=(n,p)=>((n%p)+p)%p;
const sq=new Set(Array.from({length:11},(_,i)=>i*i%11));
function rem(a,b){let inv=Array.from({length:11},(_,i)=>i).find(i=>m0(i*b.at(-1),11)===1);a=a.slice();while(a.length>=b.length){let k=a.length-b.length,c=m0(a.at(-1)*inv,11);for(let i=0;i<b.length;i++)a[k+i]=m0(a[k+i]-c*b[i],11);while(a.length&&a.at(-1)===0)a.pop()}return a}
function squarefree(f){let a=f,b=f.slice(1).map((c,i)=>m0(c*(i+1),11));while(b.length){[a,b]=[b,rem(a,b)]}return a.length===1}
function count1(f){let n=0;for(let x=0;x<11;x++){let y=f.reduceRight((s,c)=>m0(s*x+c,11),0);n+=y===0?1:sq.has(y)?2:0}return n+(f.length%2===0?1:sq.has(f.at(-1))?2:0)}
function count2(f){let nr=Array.from({length:10},(_,i)=>i+1).find(x=>!sq.has(x));let mul=([a,b],[c,d])=>[m0(a*c+nr*b*d,11),m0(a*d+b*c,11)],squares=new Set();for(let a=0;a<11;a++)for(let b=0;b<11;b++)squares.add(mul([a,b],[a,b]).join());let n=0;for(let a=0;a<11;a++)for(let b=0;b<11;b++){let v=f.reduceRight((s,c)=>{let [v,w]=mul(s,[a,b]);return [m0(v+c,11),w]},[0,0]);n+=v[0]===0&&v[1]===0?1:squares.has(v.join())?2:0}return n+(f.length%2===0?1:squares.has([f.at(-1),0].join())?2:0)}
// Twist by w−5. At w=-5 it equals 1 mod 11.
let ordinary=ab.map(([a,b])=>Number(mod(a-5n*b,p)));assert(ordinary.join()==="2,1,0,3,0,1,10"&&squarefree(ordinary),"ordinary smooth reduction");
let n1=count1(ordinary),n2=count2(ordinary);assert(n1===6&&n2===148,"finite field counts");
let a1=12-n1,a2=(a1*a1-(122-n2))/2;assert(a1===6&&a2===31,"squared Euler polynomial");
console.log("w=-5: smooth ordinary, Euler polynomial (1-3T+11T²)^2");
// At w=+5: Hensel lift to 11^5, translate x=±5+11z, twist and normalize y=11²Y.
let w=5n,modulus=p;for(let k=1;k<5;k++){let u=0n;for(;u<p;u++)if(mod((w+modulus*u)**2n+107n,modulus*p)===0n)break;assert(u<p,"Hensel");w+=modulus*u;modulus*=p}
assert(mod(w,p*p)===16n,"w-5 valuation1, unit part1 mod11");
let ftwist=ab.map(([a,b])=>mod((w-5n)*(a+w*b),modulus));
let cubics=[];for(let cen of [5n,-5n]){
 let fs=Array.from({length:7},(_,i)=>mod(ftwist.reduce((sum,c,j)=>j>=i?sum+c*comb(j,i)*cen**BigInt(j-i)*p**BigInt(i):sum,0n),modulus));
 assert(fs.every(v=>v%p**4n===0n),"normalization integral");
 let reduced=fs.map(v=>Number(mod(v/p**4n,p)));while(reduced.length&&reduced.at(-1)===0)reduced.pop();
 assert(reduced.length===4&&squarefree(reduced)&&count1(reduced)===12,"two smooth trace-zero components");
 cubics.push(reduced);
}
assert(cubics[0].join()==="5,0,5,1"&&cubics[1].join()==="5,0,5,10","stable elliptic charts");
console.log("w=+5: two separable depth-one odd triples, even cluster valuation after twist; trace-zero elliptic components verified");
console.log("v24 exact arithmetic passed.");

const recon=[[["652167342879305887908945090317092188000","2983447297420785861299294830907899328048"],["243550204020096713659419210037695793600","9410825708791737946804291840921256265552"],["-3230627868771238882458272731737205101600","-16519252022823913481356541554326311899040"]],[["-2319543116282881790250250687225469613900","60159628139434906298901213640889060897880"],["-2652681853084896729442470139735932641100","-52830036181629239701753066340703335495130"],["-23698663071327058598070387432871904851500","-114148209752489445405074728484275716864150"]],[["-5544986017056266818284502867339855954500","74059265234269330644296371952574575993025"],["-2228930402203724094728200695589212505500","-54635852196511849505798278445274004989900"],["-30625479267654049237085727127470975945000","-218892041763370156079774410770906346084500"]]].map(row=>row.map(([b,a])=>[BigInt(a),BigInt(b),1n]));
const R=(a,b)=>N(BigInt(a),0n,BigInt(b));
const r4=M(I4,I(P(I2,2))),r6=M(I6,I(P(I2,3))),r10=M(I10,I(P(I2,5)));
let xx=M(R(8,225),A(K(1),C(20,r4)));
let yy=M(R(16,3375),A(A(K(1),C(80,r4)),C(-600,r6)));
let zz=M(R(-64,253125),[C(-10800000,r10),K(-9),C(-700,r4),C(3600,r6),C(12400,P(r4,2)),C(-48000,M(r4,r6))].reduce(A,K(0)));
let l00=A(xx,C(6,yy)),l01=A(C(6,P(xx,2)),C(2,yy)),l02=C(2,zz),l11=l02,l12=[C(9,P(xx,3)),C(4,M(xx,yy)),C(6,P(yy,2))].reduce(A,K(0)),l22=[C(6,M(P(xx,2),yy)),C(2,P(yy,2)),C(3,M(xx,zz))].reduce(A,K(0));
let L=[[l00,l01,l02],[l01,l11,l12],[l02,l12,l22]];
function matmul(a,b){return a.map(row=>[0,1,2].map(j=>row.map((x,k)=>M(x,b[k][j])).reduce(A,K(0))))}
let LL=matmul(matmul([0,1,2].map(j=>recon.map(row=>row[j])),L),recon),s=LL[0][0];
function equal(a,b){return a.every((x,i)=>x===b[i])}
assert(s.slice(0,2).some(v=>v!==0n),"nonzero conic scaling");
for(let k=0;k<3;k++)for(let j=0;j<3;j++)assert(equal(LL[k][j],C(k===j?[1,14,-70][k]:0,s)),"Mestre diagonalization");
let pp=[[-70n,-14n,1n],[-70n,1n,1n],[27n,0n,1n]];
assert(equal([M(pp[0],pp[0]),C(14,M(pp[1],pp[1])),C(-70,M(pp[2],pp[2]))].reduce(A,K(0)),K(0)),"point on actual conic");
console.log("explicit Mestre-conic matrix diagonalization and rational point verified.");

// Recompute sextic using the standard Mestre cubic coefficients (Lauter–Yang).
function Padd(a,b){return Array.from({length:Math.max(a.length,b.length)},(_,i)=>A(a[i]||K(0),b[i]||K(0)))}
function Pmul(a,b){let r=Array.from({length:a.length+b.length-1},()=>K(0));for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)r[i+j]=A(r[i+j],M(a[i],b[j]));return r}
const Pscale=(k,f)=>f.map(a=>M(k,a));
const Zpoly=[
 [M(K(14),pp[0]),C(-28,pp[1]),C(-1,pp[0])],
 [C(-14,pp[1]),C(-2,pp[0]),pp[1]],
 [C(14,pp[2]),K(0),pp[2]]
];
let FF=recon.map(row=>row.map((c,k)=>Pscale(c,Zpoly[k])).reduce(Padd,[]));
// Coefficient entries given by [numerator,denominator, powers of xx,yy,zz].
let cterms=[
 [[12,1,1,1,0],[-2,3,0,1,0],[-4,1,0,0,1]],
 [[-18,1,3,0,0],[-12,1,1,1,0],[-36,1,0,2,0],[-2,1,0,0,1]],
 [[-9,1,3,0,0],[-36,1,2,1,0],[-4,1,1,1,0],[-6,1,1,0,1],[-18,1,0,2,0]],
 [[-9,1,3,0,0],[-36,1,2,1,0],[-4,1,1,1,0],[-6,1,1,0,1],[-18,1,0,2,0]],
 [[-54,1,4,0,0],[-36,1,2,1,0],[-36,1,1,2,0],[-6,1,1,0,1],[-4,1,0,2,0],[-24,1,0,1,1]],
 [[-27,2,4,0,0],[-72,1,3,1,0],[-6,1,2,1,0],[-9,1,2,0,1],[-39,1,1,2,0],[-36,1,0,3,0],[-2,1,0,1,1]],
 [[-27,1,4,0,0],[-18,1,2,1,0],[-6,1,1,2,0],[-8,3,0,2,0],[2,1,0,1,1]],
 [[9,1,3,1,0],[-27,1,2,0,1],[6,1,1,2,0],[18,1,0,3,0],[-8,1,0,1,1]],
 [[-81,2,5,0,0],[-27,1,3,1,0],[-9,1,2,2,0],[-4,1,1,2,0],[3,1,1,1,1],[-6,1,0,0,2]],
 [[27,2,4,1,0],[-27,2,3,0,1],[9,1,2,2,0],[3,1,1,3,0],[-6,1,1,1,1],[4,3,0,3,0],[-10,1,0,2,1]]
],inds=[[0,0,0],[0,0,1],[0,0,2],[0,1,1],[0,1,2],[0,2,2],[1,1,1],[1,1,2],[1,2,2],[2,2,2]];
let cubic=cterms.map(terms=>terms.map(([n,d,a,b,c])=>[R(n,d),P(xx,a),P(yy,b),P(zz,c)].reduce(M,K(1))).reduce(A,K(0)));
let sextic=inds.map(([a,b,c],k)=>Pscale(cubic[k],Pmul(Pmul(FF[a],FF[b]),FF[c]))).reduce(Padd,[]);
assert(sextic.length===7,"degree six");
let normalized=sextic.map(a=>M(a,I(sextic[6])));
for(let k=0;k<7;k++)assert(equal(normalized[k],M(f[k],I(f[6]))),"Mestre exact recovered sextic coefficient "+k);
console.log("Mestre cubic substitution reproduces all seven sextic coefficients up to scalar.");
