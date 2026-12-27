// v25 exact global twist and local-reduction certificates for v24's F.
const coeffs=[["-102012096801151049548","14902521062822072820"],["-62811927080468404272","-1336696855274898600"],["-48376057129087691220","2034903648076796700"],["-11403620050706234190","-1701170300501135450"],["-3136486247967397920","-145885373913213900"],["59586451577572563","-165782992744793445"],["153427381798798337","0"]];
const ab=coeffs.map(a=>a.map(BigInt)),D=107n;
const assert=(v,m)=>{if(!v)throw Error(m)},mod=(a,m)=>(a%m+m)%m;
const G=(a,b)=>b?G(b,a%b):(a<0n?-a:a),powmod=(a,k,p)=>{let r=1n;while(k){if(k&1n)r=r*a%p;a=a*a%p;k>>=1n}return r};
const Q=1723903166278633n,fac=[2n,3n,61n,1627n,723742769n];
for(let p of fac)for(let q=2n;q*q<=p;q++)assert(p%q!==0n,"factor of P−1 prime");
assert(2n**3n*3n*61n*1627n*723742769n===Q-1n&&powmod(5n,Q-1n,Q)===1n&&fac.every(p=>G(powmod(5n,(Q-1n)/p,Q)-1n,Q)===1n),"P Lucas primality certificate");
const A=([a,b],[c,e])=>[a+c,b+e],S=([a,b],[c,e])=>[a-c,b-e],M=([a,b],[c,e])=>[a*c-D*b*e,a*e+b*c],Z=a=>a[0]===0n&&a[1]===0n;
function div([a,b],[c,e]){let z=c*c+D*e*e,u=a*c+D*b*e,v=b*c-a*e;assert(u%z===0n&&v%z===0n,"Bareiss exact");return[u/z,v/z]}
let f=ab.slice().reverse(),g=f.slice(0,6).map(([a,b],i)=>[a*BigInt(6-i),b*BigInt(6-i)]),N=11,mat=[];
for(let i=0;i<5;i++)mat.push(Array.from({length:N},(_,j)=>j>=i&&j<i+7?f[j-i]:[0n,0n]));for(let i=0;i<6;i++)mat.push(Array.from({length:N},(_,j)=>j>=i&&j<i+6?g[j-i]:[0n,0n]));
let old=[1n,0n],sign=1n;for(let k=0;k<N-1;k++){if(Z(mat[k][k])){let i=k+1;while(i<N&&Z(mat[i][k]))i++;assert(i<N,"nonzero resultant");[mat[k],mat[i]]=[mat[i],mat[k]];sign=-sign}let pivot=mat[k][k];for(let i=k+1;i<N;i++)for(let j=k+1;j<N;j++)mat[i][j]=div(S(M(mat[i][j],pivot),M(mat[i][k],mat[k][j])),old);for(let i=k+1;i<N;i++)mat[i][k]=[0n,0n];old=pivot}
let disc=div(mat[N-1][N-1].map(a=>-sign*a),f[0]),norm=disc[0]**2n+D*disc[1]**2n;
assert(norm===2n**36n*3n**174n*5n**60n*7n**40n*11n**12n*19n**12n*29n**6n*89n**10n*Q**10n,"exact discriminant norm");
const da=3n*10865283455n,db=3n*308915901n;assert((da*da+D*db*db)/4n===9n*89n*Q*11n*19n,"twist norm");
const inv=(a,m)=>{let r=m,s=mod(a,m),u=0n,v=1n;while(s){let q=r/s;[r,s]=[s,r-q*s];[u,v]=[v,u-q*v]}assert(r===1n,"unit modulo");return mod(u,m)};
function lift(p,w,k){let m=p;for(let j=1;j<k;j++){let t=mod(-(w*w+D)/m*inv(2n*w,p),p);w+=t*m;m*=p;assert(mod(w*w+D,m)===0n,"Hensel root")}return[w,m]}
const comb=(n,k)=>{let c=1n;for(let i=1;i<=k;i++)c=c*BigInt(n-i+1)/BigInt(i);return c};
function shifted(p,w0,cen,ds,k,twist){let[w,m]=lift(p,w0,k);let unit=twist?mod((da+db*w)*inv(2n,m),m):1n;return Array.from({length:7},(_,i)=>mod(unit*p**BigInt(i*ds)*ab.reduce((s,[a,b],j)=>j>=i?s+(a+b*w)*comb(j,i)*cen**BigInt(j-i):s,0n),m))}
function normalized(p,w,c,r,d,twist){let fs=shifted(p,w,c,r,d+1,twist);assert(fs.every(x=>x%p**BigInt(d)===0n),"integral normalization");return fs.map(x=>Number(mod(x/p**BigInt(d),p)))}
function val(a,p){if(a===0n)return 10000;let v=0;while(a%p===0n)a/=p,v++;return v}
function localVal([a,b],p,w,k=150){let [W,m]=lift(p,w,k);return val(mod(a+b*W,m),p)}
for(let [p,w,v] of [[11n,5n,12],[19n,8n,12],[29n,26n,6],[89n,58n,10],[Q,1042576305158675n,10]]){
 assert(localVal(disc,p,w)===v&&localVal(disc,p,mod(-w,p))===0,"split discriminant valuations");
 let [W,m]=lift(p,w,2);let u=mod((da+db*W)*inv(2n,m),m);assert(val(u,p)===([29n].includes(p)?0:1),"twist valuation at chosen prime");
 let [Wc,mc]=lift(p,mod(-w,p),2);assert(mod(da+db*Wc,p)!==0n,"twist unit conjugate")
}
// Scalar content only at 89 and Q. Per-coefficient conditions in O_K,p.
for(let [p,w] of [[89n,58n],[Q,1042576305158675n]]){let [W,m]=lift(p,w,2),vs=ab.map(([a,b])=>val(mod(a+b*W,m),p));assert(vs.every(v=>v>=1)&&vs.some(v=>v===1),"scalar content")}
console.log("exact discriminant, primality, split valuations, global twist support passed");
const m0=(a,p)=>((a%p)+p)%p;
function trim(f){while(f.length&&f.at(-1)===0)f.pop();return f}
function rem(a,b,p){a=a.slice();let iv=Number(inv(BigInt(b.at(-1)),BigInt(p)));while(a.length>=b.length){let k=a.length-b.length,c=m0(a.at(-1)*iv,p);for(let i=0;i<b.length;i++)a[k+i]=m0(a[k+i]-c*b[i],p);trim(a)}return a}
function sf(f,p){let a=f.slice(),b=trim(f.slice(1).map((x,i)=>m0(x*(i+1),p)));while(b.length){[a,b]=[b,rem(a,b,p)]}return a.length===1}
const sq=p=>new Set(Array.from({length:p},(_,i)=>i*i%p));
function count1(f,p){let s=sq(p),n=0;for(let x=0;x<p;x++){let v=f.reduceRight((a,c)=>(a*x+c)%p,0);n+=v===0?1:s.has(v)?2:0}return n+(f.length%2===0?1:s.has(f.at(-1))?2:0)}
for(let [w,c,r,d] of [[1n,2n,2,12],[2n,16n,3,18]])assert(normalized(3n,w,c,r,d,false).join()==="1,0,0,0,0,0,2","3-adic first scaling");
const stable=[{"p":3,"w":1,"cs":[{"cen":11,"ns":3,"div":16,"fs":[2,0,2,1],"n":2,"a":2},{"cen":20,"ns":3,"div":16,"fs":[2,2,2,2],"n":2,"a":2}]},{"p":3,"w":2,"cs":[{"cen":43,"ns":4,"div":22,"fs":[1,0,2,1],"n":5,"a":-1},{"cen":70,"ns":4,"div":22,"fs":[1,2,2,2],"n":5,"a":-1}]},{"p":11,"w":5,"cs":[{"cen":5,"ns":1,"div":4,"fs":[3,0,3,5],"n":12,"a":0},{"cen":-5,"ns":1,"div":4,"fs":[3,0,3,6],"n":12,"a":0}]},{"p":19,"w":8,"cs":[{"cen":2,"ns":1,"div":4,"fs":[0,18,4,17],"n":22,"a":-2},{"cen":-2,"ns":1,"div":4,"fs":[2,9,3,2],"n":22,"a":-2}]}];
for(let v of stable){let p=BigInt(v.p),w=BigInt(v.w);for(let c of v.cs){let fs=trim(normalized(p,w,BigInt(c.cen),c.ns,c.div,true));assert(fs.join()===c.fs.join()&&sf(fs,v.p)&&count1(fs,v.p)===c.n,"stable cubics")}}
console.log("3,11,19: semistable compact-type local polynomial checks and exact traces passed");
// At 5, inert, work in F_25=F5[w]/(w²−3); x=1+5Z, divide by 5^6.
const p5=5n;let raw=Array.from({length:7},(_,i)=>ab.reduce(([s,t],[a,b],j)=>j>=i?[s+a*comb(j,i)*p5**BigInt(i),t+b*comb(j,i)*p5**BigInt(i)]:[s,t],[0n,0n]));
let coeff=raw.map(([a,b])=>{assert(a%p5**6n===0n&&b%p5**6n===0n,"5 integral normalization");return[Number(mod(a/p5**6n,p5)),Number(mod(b/p5**6n,p5))]});
assert(JSON.stringify(coeff)==="[[3,4],[3,4],[1,1],[2,1],[3,0],[2,1],[2,0]]","5 normalized F");
function field(p,d){let m=x=>m0(x,p),M=(x,y)=>[m(x[0]*y[0]+d*x[1]*y[1]),m(x[0]*y[1]+x[1]*y[0])],A=(x,y)=>[m(x[0]+y[0]),m(x[1]+y[1])],N=x=>[m(-x[0]),m(-x[1])],C=n=>[m(n),0],Z=x=>x[0]===0&&x[1]===0,I=x=>{let n=m(x[0]*x[0]-d*x[1]*x[1]),i=Number(inv(BigInt(n),BigInt(p)));return[m(x[0]*i),m(-x[1]*i)]},E=Array.from({length:p*p},(_,i)=>[i%p,Math.floor(i/p)]);return{M,A,N,C,Z,I,E}}
function ffGcd(a,b,F){while(b.length){let c=a.slice(),iv=F.I(b.at(-1));while(c.length>=b.length){let k=c.length-b.length,q=F.M(c.at(-1),iv);for(let i=0;i<b.length;i++)c[k+i]=F.A(c[k+i],F.N(F.M(q,b[i])));while(c.length&&F.Z(c.at(-1)))c.pop()}[a,b]=[b,c]}return a}
let F=field(5,3),unit=[Number(mod(da*3n,5n)),Number(mod(db*3n,5n))],ff=coeff.map(x=>F.M(x,unit));assert(ffGcd(ff,ff.slice(1).map((x,i)=>F.M(x,F.C(i+1))),F).length===1,"5 smooth");
let squares=new Set(F.E.map(x=>F.M(x,x).join())),n=0;for(let x of F.E){let y=ff.reduceRight((s,c)=>F.A(F.M(s,x),c),[0,0]);n+=F.Z(y)?1:squares.has(y.join())?2:0}n+=squares.has(ff.at(-1).join())?2:0;assert(n===20,"#C(F25)");
console.log("5 inert: good Jacobian, constituent trace 3");
// 7: all six roots at depth 2/3, tame cubic base change.
let vs=ab.map(([a,b])=>Math.min(val(a,7n),val(b,7n)));assert(vs.join()==="4,4,3,2,2,1,0","7 valuations");
for(let i=0;i<7;i++){let h=3*vs[i]+2*i;assert(h>=12,"7 scaling integral");if(h===12){let [a,b]=ab[i],u=Number(mod(a/7n**BigInt(vs[i]),7n)),v=Number(mod(b/7n**BigInt(vs[i]),7n));assert(v===0&&u==={0:1,3:6,6:6}[i],"7 residual polynomial")}}
assert(sf([1,0,0,6,0,0,6],7),"7 smooth over tame cubic extension");
// 29: at w=26 the two clusters have depth 1/2; after tame quartic base change, smooth cubic components.
for(let [cen,expected] of [[3n,[0,22,0,28]],[11n,[0,7,0,1]]]){
 let fs=shifted(29n,26n,cen,0,5,true),vs=fs.map(x=>val(x,29n));assert(vs.join()==="2,1,1,0,0,0,0","29 Taylor valuations");
 let reduced=fs.map((x,i)=>2*vs[i]+i===3?Number(mod(x/29n**BigInt(vs[i]),29n)):0);trim(reduced);assert(reduced.join()===expected.join()&&sf(reduced,29),"29 normalized components");
}
console.log("7,29 tame potential good with inertia actions as in proof");
const table=[{"p":11,"w":6,"N":6,"trace":3},{"p":13,"w":6,"N":12,"trace":1},{"p":13,"w":7,"N":12,"trace":1},{"p":19,"w":11,"N":14,"trace":3},{"p":23,"w":10,"N":26,"trace":-1},{"p":23,"w":13,"N":12,"trace":6},{"p":29,"w":3,"N":38,"trace":-4},{"p":37,"w":2,"N":28,"trace":5},{"p":37,"w":35,"N":34,"trace":2},{"p":41,"w":4,"N":64,"trace":-11},{"p":41,"w":37,"N":44,"trace":-1},{"p":47,"w":9,"N":58,"trace":-5},{"p":47,"w":38,"N":54,"trace":-3},{"p":53,"w":23,"N":70,"trace":-8},{"p":53,"w":30,"N":52,"trace":1},{"p":61,"w":25,"N":54,"trace":4},{"p":61,"w":36,"N":52,"trace":5},{"p":79,"w":29,"N":78,"trace":1},{"p":79,"w":50,"N":108,"trace":-14},{"p":83,"w":15,"N":100,"trace":-8},{"p":83,"w":68,"N":96,"trace":-6},{"p":89,"w":31,"N":58,"trace":16},{"p":101,"w":14,"N":134,"trace":-16},{"p":101,"w":87,"N":72,"trace":15}];for(let {p,w,N,trace} of table){let P=BigInt(p),factor=mod((da+db*BigInt(w))*inv(2n,P),P),fs=trim(ab.map(([a,b])=>Number(mod(factor*(a+b*BigInt(w)),P))));assert([6,7].includes(fs.length)&&sf(fs,p)&&count1(fs,p)===N&&(p+1-N)/2===trace,"good split trace")}
console.log("good split trace table verified, count="+table.length);

let p89=trim(normalized(89n,58n,0n,0,2,true));assert([6,7].includes(p89.length)&&sf(p89,89)&&count1(p89,89)===56,"89 scalar-normalized trace");
let P107=107n,fac107=mod(da*inv(2n,P107),P107),f107=trim(ab.map(([a,b])=>Number(mod(fac107*a,P107))));assert([6,7].includes(f107.length)&&sf(f107,107)&&count1(f107,107)===122,"107 ramified-field good place trace");
console.log("89 normalized trace 17 and 107 trace -7 verified.");

for(let [p,a] of [[17,-7],[31,49],[43,56],[59,15],[67,-55]]){
 const dk=m0(-107,p);assert(!sq(p).has(dk),"inert prime");let G=field(p,dk),iv=inv(2n,BigInt(p));
 let u=[Number(mod(da*iv,BigInt(p))),Number(mod(db*iv,BigInt(p)))],gf=ab.map(([a,b])=>G.M(u,[Number(mod(a,BigInt(p))),Number(mod(b,BigInt(p)))]));
 assert(ffGcd(gf,gf.slice(1).map((x,i)=>G.M(x,G.C(i+1))),G).length===1,"inert good model");
 let ss=new Set(G.E.map(x=>G.M(x,x).join())),cnt=0;
 for(let x of G.E){let y=gf.reduceRight((s,c)=>G.A(G.M(s,x),c),[0,0]);cnt+=G.Z(y)?1:ss.has(y.join())?2:0}cnt+=ss.has(gf.at(-1).join())?2:0;
 assert((p*p+1-cnt)/2===a,"inert exact trace");console.log("inert p="+p+", a="+a)
}
