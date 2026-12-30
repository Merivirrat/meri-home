// Exact finite-field and modular-power reproducibility for the supplement.
// No external dependencies. Run node replay.js.
const F=[[1434672,618192],[-4424544,1096416],[-6065280,-622080],[600480,-846720],[1162080,-15120],[45126,42786],[-12657,973]];
const eq=(ok,msg)=>{if(!ok)throw Error(msg)};
const expected={13:[148,11,"-23053423979520"],29:[928,-43,"-1292975814318935040"],31:[976,-7,"-1242216314608389120"]};
const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
let div=0n;
for(const p of [13,29,31]){
 const m=x=>(x%p+p)%p, add=(x,y)=>[m(x[0]+y[0]),m(x[1]+y[1])], mul=(x,y)=>[m(x[0]*y[0]-19*x[1]*y[1]),m(x[0]*y[1]+x[1]*y[0])], key=x=>x[0]+p*x[1];
 const sq=new Set();for(let a=0;a<p;a++)for(let b=0;b<p;b++)sq.add(key(mul([a,b],[a,b])));
 const rc=x=>key(x)===0?1:sq.has(key(x))?2:0;
 let count=rc(F[6].map(x=>m(2*x)));
 for(let a=0;a<p;a++)for(let b=0;b<p;b++){
  let v=[0,0];for(let i=6;i>=0;i--)v=add(mul(v,[a,b]),F[i].map(x=>m(2*x))); count+=rc(v);
 }
 const a=BigInt((p*p+1-count)/2),q=BigInt(p*p);let u=2n,v=a;
 for(let j=2;j<=12;j++){let t=a*v-q*u;u=v;v=t;}
 const D=v-2n*BigInt(p)**12n;
 eq(count===expected[p][0]&&Number(a)===expected[p][1]&&String(D)===expected[p][2],"marker mismatch");
 div=gcd(div,D);console.log(p,count,String(a),String(D));
}
eq(div===138240n,"gcd");console.log("gcd",String(div));
const m=x=>(x%64+64)%64, mul=(a,b)=>[m(a[0]*b[0]-139*a[1]*b[1]),m(a[0]*b[1]+a[1]*b[0]+a[1]*b[1])],pow=(a,n)=>{let b=[1,0];while(n){if(n&1)b=mul(a,b);a=mul(a,a);n>>=1;}return b};
for(const [z,expect] of [[[5,1],16],[[6,-1],16],[[34,53],32],[[23,11],32]]){
 const a=pow(z,12);eq(m(a[0]-1)===expect&&a[1]===0,"dyadic power");console.log(z,"z^12-1 mod64",m(a[0]-1),a[1]);
}
eq(37*53*53-253===256*405,"Hensel root");
