// v23 exact checks, standalone Node.js, no external dependencies.
// Polynomial pair (a(x), b(x)) denotes a(x)+b(x)y, y²=f(x).
const F=[-128n,0n,13n,0n,-1n];
const trim=a=>{while(a.length>1&&a[a.length-1]===0n)a.pop();return a.length?a:[0n]};
const add=(a,b)=>trim(Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]||0n)+(b[i]||0n)));
const neg=a=>a.map(x=>-x);
const mul=(a,b)=>{let r=Array(a.length+b.length-1).fill(0n);a.forEach((x,i)=>b.forEach((y,j)=>r[i+j]+=x*y));return trim(r)};
const pa=(a,b)=>[add(a[0],b[0]),add(a[1],b[1])];
const pn=a=>[neg(a[0]),neg(a[1])];
const ps=(a,b)=>pa(a,pn(b));
const pm=(a,b)=>[add(mul(a[0],b[0]),mul(F,mul(a[1],b[1]))),add(mul(a[0],b[1]),mul(a[1],b[0]))];
const pc=n=>[[BigInt(n)],[0n]];
const pp=(a,n)=>{let r=pc(1);for(let i=0;i<n;i++)r=pm(r,a);return r};
const eq=(a,b)=>ps(a,b).every(x=>x.every(y=>y===0n));
const C=(n,a)=>pm(pc(n),a),x=[[0n,1n],[0n]],y=[[0n],[1n]],one=pc(1);
function tau([X,Y,Z]){
 const x2=pp(X,2),z2=pp(Z,2),xz=pm(X,Z),H=pa(x2,C(4,z2)),NX=ps(C(14,xz),C(2,Y)),NY=C(14,pa(pm(ps(C(4,z2),x2),Y),pm(xz,ps(C(3,x2),C(44,z2)))));
 return [NX,NY,H]
}
function assert(v,msg){if(!v)throw Error(msg)}
let P=[x,y,one];let Q=tau(P),R=tau(tau(Q));
let [X,Y,Z]=Q;
let rhs=ps(pa(pn(pp(X,4)),C(13,pm(pp(X,2),pp(Z,2)))),C(128,pp(Z,4)));
assert(eq(pp(Y,2),rhs),"tau preserves quartic");
assert(eq(R[0],pm(x,R[2]))&&eq(R[1],pm(y,pp(R[2],2))),"tau^3=1");
assert(!eq(Q[0],pm(x,Q[2])),"nonidentity");
console.log("symbolic identity, order three, nonidentity: verified");
// t=5, w²=-107. Check seed and translated values via exact quadratic ring.
const d=107n, qm=([a,b],[c,e])=>[a*c-d*b*e,a*e+b*c],qa=([a,b],[c,e])=>[a+c,b+e],qc=(n,p)=>[n*p[0],n*p[1]],qeq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
let seedX=[5n,0n],seedY=[0n,2n],den=29n,qX=[70n,-4n],qY=[2170n,-588n];
assert(qeq(qX,qa(qc(14n,seedX),qc(-2n,seedY))),"translated x numerator");
assert(qeq(qY,qc(14n,qa(qc(-21n,seedY),[155n,0n]))),"translated y numerator");
let Z2=den*den,x2=qm(qX,qX);
assert(qeq(qm(qY,qY),qa(qa(qc(-1n,qm(x2,x2)),qc(13n*Z2,x2)),[-128n*Z2*Z2,0n])),"translated point");
const mod=(a,p)=>(a%p+p)%p;
function tau11(x,y){let h=mod(x*x+4,11),inv=Array.from({length:11},(_,i)=>i).find(i=>i*h%11===1);assert(inv!==undefined,"nonzero denominator");return [mod((14*x-2*y)*inv,11),mod(14*((4-x*x)*y+x*(3*x*x-44))*inv*inv,11)]}
let a=tau11(5,1),b=tau11(5,-1);assert(a.join()==="5,10"&&b.join()==="4,0","distinct reduction witnesses");
const f=t=>-(t**4)+13*t*t-128;
assert(f(5)===-428&&mod(f(5)/4,8)===5&&mod(f(5),7)===6&&mod(f(5),11)===1,"local congruences");
assert(1232%16===0&&1232%7===0&&1232%11===0,"progression period");
let sq11=new Set(Array.from({length:11},(_,i)=>i*i%11));
assert(!sq11.has(mod(-14,11))&&!sq11.has(mod(-1,11)),"CM fields inert at11");
assert(mod(-128,11)!==0&&mod(169-512,11)!==0,"four distinct branch points");
assert(mod(f(4),11)===0&&mod(f(5),11)===1,"ordinary vs supersingular coordinates");
// Eichler class number mass + elliptic correction at Dp=154.
const mass=(2-1)*(7-1)*(11-1)/12;
const correction4=(1-0)*(1-(-1))*(1-(-1))/4;
const correction3=0;
assert(mass+correction4+correction3===6,"supersingular class number");
console.log("t=5 point and reductions, local progression, six-point SS count verified");
// Q(w) rational arithmetic, triples [a,b,c] = (a+bw)/c.
function G(a,b){if(a<0n)a=-a;if(b<0n)b=-b;return b?G(b,a%b):a;}
function norm(a,b,c){assert(c!==0n,"denominator");let g=G(G(a,b),c);if(c<0n)g=-g;return [a/g,b/g,c/g]}
const A=(x,y)=>norm(x[0]*y[2]+y[0]*x[2],x[1]*y[2]+y[1]*x[2],x[2]*y[2]);
const M=(x,y)=>norm(x[0]*y[0]-107n*x[1]*y[1],x[0]*y[1]+x[1]*y[0],x[2]*y[2]);
const I=x=>norm(x[0]*x[2],-x[1]*x[2],x[0]**2n+107n*x[1]**2n);
const K=n=>[BigInt(n),0n,1n], POW=(a,n)=>{let b=K(1);while(n--)b=M(b,a);return b;};
const poly=(coeff,j)=>coeff.reduceRight((s,c)=>A(M(s,j),K(c)),K(0));
const j=[35n,-2n,58n],q=M(j,A(j,K(-1))),g=poly([3,-6,1,4,4,-6,3],j),h=poly([100,-80,-138,120,233,-34,-29,48,36],j);
let i1=M(M(K(8192),POW(g,5)),I(POW(q,12))),i2=M(M(M(K(512),POW(g,3)),POW(A(M(K(3),j),K(5)),2)),I(POW(q,8))),i3=M(M(M(K(128),POW(g,2)),h),I(POW(q,8)));
let expected=[
["68710058405189816250052581437375198979479368832","6197548246259940233200845914123843344592681472","9036332520073175130949577817703324271187"],
["799165274446908207424828273842848","222391356456926921183904092489472","625703456466146447735094243"],
["567238742866968412619866520708096","74189355011469263693958467145600","1877110369398439343205282729"]];
for(let [k,z] of [i1,i2,i3].entries())assert(z.map(String).join()===expected[k].join(),"Igusa invariant "+k);
assert(-107+14*25===3*81,"explicit obstruction conic witness");
console.log("Lin–Yang invariants verified; Mestre conic witness verified.");
console.log("v23 exact arithmetic passed.");
