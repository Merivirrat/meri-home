const assert=require("node:assert/strict");
// arithmetic field data
const f=x=>x*x*x-x*x-57*x+551;
const a=-1,b=-57,c=551,disc=a*a*b*b-4*b*b*b-4*a*a*a*c-27*c*c+18*a*b*c;
assert.equal(disc,-19*86*86*49);
assert.equal(f(1),494);assert.equal(f(29),22446);
assert.equal(3*29*29-2*29-57,2408);
assert(f(1)%4!==0&&f(29)%(43*43)!==0);
assert(Array.from({length:11},(_,x)=>x).every(x=>f(x)%11!==0));
assert.equal(f(2)%7,0);assert.equal(f(4)%7,0);assert.equal((3*2*2-2*2-57)%7,0);assert.notEqual((3*4*4-2*4-57)%7,0);

let r=1,logs={};for(let i=0;i<42;i++){logs[r]=i;r=r*3%43;}
assert.equal(logs[26],17);assert.equal(logs[12],13);
assert.equal((2*2+2-1)%3,2);assert.equal((2*2-2+1)%3,0);
// Tr(v0)=0 and Tr(v0²)=6 by Newton sums of alpha^3+alpha²−14alpha+8.
const T=[3n,-1n,29n];for(let i=3;i<=4;i++)T.push(-T[i-1]+14n*T[i-2]-8n*T[i-3]);
let aa=[-14n,45n,3n],tr2=0n;for(let i=0;i<3;i++)for(let j=0;j<3;j++)tr2+=aa[i]*aa[j]*T[i+j];
assert.equal(aa.reduce((s,x,i)=>s+x*T[i],0n),0n);assert.equal(tr2,6n*86n**2n);
// F59^2 for theta and q*: w²=-19.
const p=59,mod=x=>(x%p+p)%p,D=mod(-19),add=([a,b],[c,d])=>[mod(a+c),mod(b+d)],mul=([a,b],[c,d])=>[mod(a*c+D*b*d),mod(a*d+b*c)],sc=([a,b],k)=>[mod(a*k),mod(b*k)],w=[0,1];
const chi=new Int8Array(p).fill(-1);chi[0]=0;for(let x=1;x<p;x++)chi[x*x%p]=1;
assert.equal(chi[D],-1);
for(let [i,theta] of [[14,0],[23,4],[23,-4]].entries()){
 const th2=mul(theta,theta),val=add(add(sc(th2,3),add(sc(theta,-20),[-6,0])),mul(w,add(add(sc(th2,-21),sc(theta,-11)),[22,0])));
 const pol=add(add(mul(th2,theta),sc(th2,-1)),add(sc(theta,-57),[551,0]));
 assert.deepEqual(pol,[0,0]);assert.deepEqual(val,[[7,0],[3,0],[2,0]][i]);
}
const inv=x=>{x=mod(x);for(let i=1;i<p;i++)if(mod(i*x)===1)return i;throw Error('zero')};
const dv=(a,b)=>mod(a*inv(b));
const al=[8,31,19],v0=al.map((s,i)=>dv(21*s+3*al[(i+1)%3]+8,43));assert.deepEqual(v0,[9,29,21]);
const determinant=(a,b,c)=>mod(a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]));
function entry(q){
 let v=v0.map((s,i)=>dv((1-3*q*q)*s+2*q*(v0[(i+1)%3]-v0[(i+2)%3]),1+3*q*q));
 assert.equal(mod(v[0]+v[1]+v[2]),0);assert.equal(mod(v[0]*v[1]+v[0]*v[2]+v[1]*v[2]),56);
 let n=mod(v[0]*v[1]*v[2]),t=dv(n,3),xi=dv(18,n),l=dv(12-3*t*t,mod(t*t*t));
 let x=v.map(z=>mod(4+l*(t+z))),A=v.map(z=>mod(dv(3-z,z)**2)),C=x.map((z,i)=>dv(z,A[(i+1)%3]));
 assert.equal(mod(A[0]*A[1]*A[2]),mod((xi-1)**2));assert.equal(mod(C[0]*C[1]*C[2]),mod((xi+1)**2));assert.equal(mod(x.reduce((a,b)=>a+b,0)),mod(xi*xi+3));
 let lines=[[1,0,0],[0,1,0],[0,0,1],[A[0],1,C[0]],[1,C[2],A[2]],[C[1],A[1],1]];
 for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)for(let k=j+1;k<6;k++)if(!determinant(lines[i],lines[j],lines[k]))throw Error('triple');
 let d=inv(A[0]),e=C[2],f=dv(A[2],C[0]),ap=dv(C[1],A[0]),bp=A[1],cp=inv(C[0]);
 let s=dv(f-d,e-d),b=mod((s-1)*(1-dv(d,f))),k=mod(s*(dv(bp,cp)-1)),lambda=mod((s-1)*(dv(ap,cp)-1)-k);
 let a0=dv(-s,s-b),c0=dv(-b,s-b),A0=dv(-b,s-1),C0=dv(-b*s,s-1),u=mod(a0*c0-dv(b*s,s-b)),h=dv(s-b,s-1),z=dv(k-c0-a0*lambda,2);
 assert.equal(mod(z*z-u*lambda),0);assert.equal(mod(k-C0-A0*lambda+2*h*z),0);
 let delta=dv(-s*(s-1)*f*cp,A[0]*C[0]),c1=chi[mod(delta*a0*(a0+1))],c2=chi[mod(delta*A0*(A0+1))];
 if(!c1||!c2)throw Error('bad conic');
 let S1=0;for(let xx=0;xx<p;xx++)for(let yy=0;yy<p;yy++)S1+=chi[xx]*chi[yy]*chi[mod(A[0]*xx+yy+C[0])]*chi[mod(xx+C[2]*yy+A[2])]*chi[mod(C[1]*xx+A[1]*yy+1)];
 let t1=S1-p*(c1+c2);
 return {q,v,xi,A,C,params:[b,s,lambda,k,z,delta],c1,c2,S1,t1};
}
let good=[],bad=[];for(let q=0;q<p;q++){try{good.push(entry(q))}catch(e){if(!['zero','triple','bad conic'].includes(e.message))throw e;bad.push(q)}}
assert.equal(good.length,36);assert.equal(bad.length,23);
// Target genus-2 v36 model over F59^2 (w^2=-19), exact direct enumeration.
const coeff=[[1434672,618192],[-4424544,1096416],[-6065280,-622080],[600480,-846720],[1162080,-15120],[45126,42786],[-12657,973]].map(([a,b])=>[mod(2*a),mod(2*b)]);
const ncD=([a,b])=>chi[mod(a*a-D*b*b)];
let sum=0;for(let a=0;a<p;a++)for(let b=0;b<p;b++){let u=[0,0];for(let i=6;i>=0;i--)u=add(mul(u,[a,b]),coeff[i]);sum+=ncD(u);}
let inf=1+ncD(coeff[6]),pts=p*p+sum+inf,tr=(p*p+1-pts)/2;
assert.equal(pts,3450);assert.equal(tr,16);
let survivors=good.filter(x=>[mod(tr*tr),mod(-tr*tr)].includes(mod(x.t1*x.t1)));
assert.equal(survivors.length,0);console.log('target #C(F59²)',pts,'a_v',tr,'rational residue screen',good.length,bad,survivors);
// Independently enumerate q=7,2,3 over F59[sqrt(-1)] and raw coordinates.
assert.equal(chi[58],-1);
let rows=[];const nc=(a,b)=>chi[mod(a*a+b*b)];for(let x=0;x<p;x++)for(let a=0;a<p;a++)if(nc(x,a))rows.push([x,a,nc(x,a)]);
const expected={2:[-32,14358,86,7396],3:[-50,9462,-50,2500],7:[22,5558,140,-1404]};
for(const {q,A,C,S1,t1} of good.filter(x=>[2,3,7].includes(x.q))){
 let s=0;for(const [x,a,c] of rows)for(const [y,b,d] of rows)s+=c*d*nc(A[0]*x+y+C[0],A[0]*a+b)*nc(x+C[2]*y+A[2],a+C[2]*b)*nc(C[1]*x+A[1]*y+1,C[1]*a+A[1]*b);
 const t2=s-2*p*p;assert.deepEqual([S1,s,t1,t2],expected[q]);console.log({q,S1,S2:s,t1,t2,e2:(t1*t1-t2)/2});
}
console.log('exact checks passed');
