// Exact Gaussian-integer check of the scaled Matsumoto–Terasoma Clifford maps.
const z=(a=0,b=0)=>[BigInt(a),BigInt(b)];
const add=([a,b],[c,d])=>[a+c,b+d], neg=([a,b])=>[-a,-b], cm=([a,b])=>[a,-b];
const mul=([a,b],[c,d])=>[a*c-b*d,a*d+b*c];
const sc=(a,n)=>mul(a,z(n));
const M=(n=4)=>Array.from({length:n},()=>Array.from({length:n},()=>z()));
const I=(n=4)=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>z(i===j?1:0)));
const mm=(A,B)=>A.map(row=>B[0].map((_,j)=>row.reduce((a,x,k)=>add(a,mul(x,B[k][j])),z())));
const conj=A=>A.map(r=>r.map(cm)), scal=(A,n)=>A.map(r=>r.map(x=>sc(x,n)));
const ma=(A,B)=>A.map((r,i)=>r.map((x,j)=>add(x,B[i][j])));
const eq=(A,B)=>A.every((r,i)=>r.every((x,j)=>x[0]===B[i][j][0]&&x[1]===B[i][j][1]));
const assert=(b,s)=>{if(!b)throw Error(s)};
const J=M();for(let i=0;i<2;i++){J[i][i+2]=z(-1);J[i+2][i]=z(1);}
function D(m){
 const [a,b,c,d,e,f]=m.map(BigInt);
 const v=[z(2n*a),z(b-e,-b-e),z(2n*c),z(2n*d),z(e-b,-b-e),z(2n*f)];
 const K=M();let k=0;for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){K[i][j]=v[k++];K[j][i]=neg(K[i][j]);}
 return mm(K,J);
}
function h(m,n){return -(m[0]*n[5]+m[5]*n[0]+m[2]*n[3]+m[3]*n[2]+m[1]*n[1]+m[4]*n[4]);}
let basis=Array.from({length:6},(_,i)=>Array.from({length:6},(_,j)=>+(i===j)));
for(let i=0;i<6;i++)for(let j=i;j<6;j++){
 let v=basis[i],w=basis[j],A=D(v),B=D(w);
 assert(eq(ma(mm(A,conj(B)),mm(B,conj(A))),scal(I(),-4*h(v,w))),"Clifford anticommutator");
}
const t1=[1,-1,0,0,0,0],t2=[0,0,1,0,-1,0],
t3=[-2,1,0,0,0,1],t4=[0,0,-2,1,1,0],
r1=[1,1,0,0,0,1],r2=[0,0,1,1,1,0];
const all=[t1,t2,t3,t4,r1,r2],diag=[-1,-1,3,3,-3,-3];
for(let i=0;i<6;i++)for(let j=0;j<6;j++)assert(h(all[i],all[j])===(i===j?diag[i]:0),"sample orthogonality");
const [D1,D2,D3,D4]=all.slice(0,4).map(D);
// Actual quaternion I=(D1 conjugate(D2))/2 and J=(D1 conjugate(D3))/2.
const i2=mm(D1,conj(D2)),j2=mm(D1,conj(D3));
assert(eq(mm(i2,i2),scal(I(),-4)),'I²=-1');
assert(eq(mm(j2,j2),scal(I(),12)),'J²=3');
assert(eq(ma(mm(i2,j2),mm(j2,i2)),M()),'IJ=-JI');
// Actual volume Ω = (D1 conjugate(D2) D3 conjugate(D4))/4.
const o4=mm(mm(i2,D3),conj(D4));
assert(eq(mm(o4,o4),scal(I(),144)),'volume²=9');
assert(eq(mm(o4,i2),mm(i2,o4))&&eq(mm(o4,j2),mm(j2,o4)),'volume centrality');
console.log("21 exact Clifford anticommutators, sample rank-four norm axes, quaternion and volume identities passed.");
// Exact sample index calculation added in v109.
const o=o4.map(r=>r.map(([a,b])=>[a/4n,b/4n]));
function rk(A,p){let a=A.map(r=>r.map(x=>x.map(v=>(v%p+p)%p)));
function subp(x,y){return add(x,neg(y)).map(v=>(v%p+p)%p)}
function mulp(x,y){return mul(x,y).map(v=>(v%p+p)%p)}
function invp(x){for(let i=0n;i<p;i++)for(let j=0n;j<p;j++){let m=mulp(x,[i,j]);if(m[0]===1n&&m[1]===0n)return [i,j]}throw Error('noninv')}
let k=0;for(let j=0;j<a[0].length;j++){let i=a.findIndex((r,i)=>i>=k&&r[j].some(v=>v!==0n));if(i<0)continue;[a[i],a[k]]=[a[k],a[i]];const iv=invp(a[k][j]);a[k]=a[k].map(x=>mulp(x,iv));for(let b=0;b<a.length;b++)if(b!==k){const f=a[b][j];a[b]=a[b].map((x,i)=>subp(x,mulp(f,a[k][i])))}k++}return k}
const R=ma(scal(I(),3),o).map(r=>r.map(x=>{let y=mul(x,z(1,1));assert(y[0]%2n===0n&&y[1]%2n===0n,'integral pi projector');return [y[0]/2n,y[1]/2n]}));
const modpi=R.map(r=>r.map(([a,b])=>Number(((a+b)%2n+2n)%2n)));
function rank2(a){a=a.map(x=>x.slice());let k=0;for(let j=0;j<a[0].length;j++){let i=a.findIndex((r,i)=>i>=k&&r[j]);if(i<0)continue;[a[i],a[k]]=[a[k],a[i]];for(let b=0;b<a.length;b++)if(b!==k&&a[b][j])a[b]=a[b].map((x,i)=>x^a[k][i]);k++}return k}
assert(rk(o,3n)===1,'rank3');assert(rank2(modpi)===2,'rankpi');
console.log('Sample index: rank over F9=1, rank over F2=2, index=9*4=36.');
