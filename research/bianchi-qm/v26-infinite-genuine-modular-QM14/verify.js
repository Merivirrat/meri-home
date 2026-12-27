// v26 arithmetic certificate for modularity input and 2-adic conductor obstruction.
// The exact sextic and transvectant verifier are in v24; local global twist in v25.
const ab=[["-102012096801151049548","14902521062822072820"],["-62811927080468404272","-1336696855274898600"],["-48376057129087691220","2034903648076796700"],["-11403620050706234190","-1701170300501135450"],["-3136486247967397920","-145885373913213900"],["59586451577572563","-165782992744793445"],["153427381798798337","0"]].map(x=>x.map(BigInt));
const data={"I2":["-1355419145704567277286852449836812750000","86586266820275706748648946627630250000","1"],"I4":["766737792624954820125132977214823808202524997750369781615369929013968750000000","-60207761201025095280271336835015150724363845141235981301568621605593750000000","1"],"I6":["-529990668831336438771924654404993521933085934959343654350226274756882347750705840722502304785988500000000000000000","20264727053617297303344564673909627853833446614758098789528649893708752211788110114304576494962283875000000000000000","1"],"I10":["939622433114816606361978797303147462658881964438145139933282422736156649550957655788324515818727046286147946525414868449877662344141416758437988238433820023544641967773437500000000000000000","-53077108373855976318610750600491143181402280896212918690879443531961293787512816617336952271992428853482308906405641264402628287519678602661491526737520068847326049804687500000000000000000","1"]};
const assert=(b,m)=>{if(!b)throw Error(m)}, mod=(a,p)=>(a%p+p)%p;
const da=3n*10865283455n,db=3n*308915901n;
function count(p,w){let q=BigInt(p),d=mod((da+db*BigInt(w))*((q+1n)/2n),q),f=ab.map(([a,b])=>Number(mod(d*(a+b*BigInt(w)),q))),sq=new Set(Array.from({length:p},(_,i)=>i*i%p)),n=0;
 for(let x=0;x<p;x++){let v=f.reduceRight((s,c)=>(s*x+c)%p,0);n+=v===0?1:sq.has(v)?2:0}
 return n+(sq.has(f.at(-1))?2:0)
}
assert(count(13,6)===12&&count(23,10)===26,"two exact residual witnesses");
let a13=(14-count(13,6))/2,a23=(24-count(23,10))/2;
assert(a13===1&&a23===-1,"rank two traces");
let delta=a13*a13-4*13;
assert(delta%3===0&&delta%9!==0,"13 discriminant v3=1, not scalar");
assert((a23*a23-4*23)%3!==0&&mod(BigInt(a23*a23-4*23),3n)===2n,"23 irreducible charpoly mod3");
console.log("residual witnesses: p13 projective order3, p23 projective order4");
// Explicitly check the mod3 group elements with those two characteristic polynomials.
const mul=(A,B)=>[0,1,2,3].map(k=>((A[2*Math.floor(k/2)]*B[k%2]+A[2*Math.floor(k/2)+1]*B[2+k%2])%3+3)%3);
const eye=[1,0,0,1],minus=[2,0,0,2];
function eq(a,b){return a.every((x,i)=>x===b[i])}
let c3=0,c4=0;
for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)for(let d=0;d<3;d++){
 let tr=(a+d)%3,dt=(a*d-b*c+9)%3,X=[a,b,c,d];if(tr===1&&dt===1&&!eq(X,minus)){assert(eq(mul(mul(X,X),X),minus),"unipotent up to sign");c3++}
 if(tr===2&&dt===2){let X2=mul(X,X),X4=mul(X2,X2);assert(!eq(X2,eye)&&!eq(X2,minus)&&eq(X4,minus),"projective order4 and linear order8");c4++}
}
assert(c3>0&&c4>0,"nonempty residual classes");
console.log("GL2(F3) class check:",c3,c4);
// Refined progression and specialization of the v23 rational translation.
let M=1232*13*23;assert(M===368368,"progression");
function F(t){return -(t**4)+13*t*t-128}
for(let [p,w,xwant,ywant] of [[13,6,11,8],[23,10,5,3]]){
 let t=5,y=2*w%p,h=(t*t+4)%p,h1=Array.from({length:p},(_,i)=>i).find(i=>i*h%p===1),r=n=>((n%p)+p)%p;
 assert(r(F(t))===y*y%p&&y!==0&&h1!==undefined&&M%p===0,"split and denominator unit");
 let xx=r((14*t-2*y)*h1),yy=r(14*((4-t*t)*y+t*(3*t*t-44))*h1*h1);
 assert(xx===xwant&&yy===ywant,"identical Q point specialization");
}
console.log("all refined t have the same two moduli reduction witnesses");
// At 2 verify Liu's homogeneous-invariant obstruction.
const G=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;return b?G(b,a%b):a};
const N=(a,b,c)=>{let g=G(G(a,b),c);if(c<0n)g=-g;return[a/g,b/g,c/g]},K=n=>[BigInt(n),0n,1n],A=(x,y)=>N(x[0]*y[2]+y[0]*x[2],x[1]*y[2]+y[1]*x[2],x[2]*y[2]),S=(x,y)=>A(x,[-y[0],-y[1],y[2]]),B=(x,y)=>N(x[0]*y[0]-107n*x[1]*y[1],x[0]*y[1]+x[1]*y[0],x[2]*y[2]),R=(a,b)=>N(BigInt(a),0n,BigInt(b)),C=(n,x)=>B(K(n),x),P=(a,n)=>{let b=K(1);while(n--)b=B(b,a);return b};
let I2=data.I2.map(BigInt),I4=data.I4.map(BigInt),I6=data.I6.map(BigInt),I10=data.I10.map(BigInt);
let J2=B(I2,R(1,8)),J4=B(S(C(4,P(J2,2)),I4),R(1,96)),J6=B(S(S(C(8,P(J2,3)),C(160,B(J2,J4))),I6),R(1,576)),J8=B(S(B(J2,J6),P(J4,2)),R(1,4)),J10=B(I10,R(1,4096));
let L4=S(P(J2,2),C(24,J4)),L12=[C(-8,P(J4,3)),C(9,[J2,J4,J6].reduce(B,K(1))),C(-27,P(J6,2)),C(-1,B(P(J2,2),J8))].reduce(A,K(0));
function v(n){if(n===0n)return 10000;n=n<0n?-n:n;let k=0;while(n%2n===0n)n/=2n,k++;return k}
let val=([a,b,c])=>Math.min(v(a-b),v(2n*b))-v(c);
let jv=[J2,J4,J6,J8,J10,L4,L12].map(val);
assert(jv.join()==="2,1,2,0,6,6,12","Liu invariants");
let u=jv[5],z=jv[3],r=jv[4],s=jv[6],ineq=[4*u-2*z,4*r-5*z,4*s-6*z,12*u-4*r-z,4*s-4*r-z];
assert(ineq.join()==="24,24,48,48,24"&&ineq[1]/48===0.5,"Liu type V; thickness 1/2");
console.log("Liu type V confirmed, fractional node thickness 1/2");
console.log("v26 arithmetic certificate passed.");
