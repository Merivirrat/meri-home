// v171 exact replay: point counts and root degrees for v36 genus-2 sextic.
const coeff=[[1434672,618192],[-4424544,1096416],[-6065280,-622080],[600480,-846720],[1162080,-15120],[45126,42786],[-12657,973]];
const controls=[[199,58],[199,141],[947,270],[947,677]];
function run(p,w){
 const mod=x=>((x%p)+p)%p;
 const trim=x=>{x=x.map(mod);while(x.length&&x.at(-1)===0)x.pop();return x};
 const inv=x=>{for(let i=1;i<p;i++)if(mod(i*x)===1)return i;throw Error("nonunit")};
 const add=(a,b,sign=1)=>trim(Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]||0)+sign*(b[i]||0)));
 const rem=(a,b)=>{a=trim(a);b=trim(b);let lead=inv(b.at(-1));while(a.length>=b.length){let d=a.length-b.length,k=mod(a.at(-1)*lead);for(let j=0;j<b.length;j++)a[j+d]=mod(a[j+d]-k*b[j]);a=trim(a)}return a};
 const gcd=(a,b)=>{while(b.length){[a,b]=[b,rem(a,b)]}return trim(a.map(x=>x*inv(a.at(-1))))};
 const f=coeff.map(([a,b])=>mod(2*(a+b*w)));
 const mul=(a,b)=>{let c=Array(Math.max(0,a.length+b.length-1)).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]=mod(c[i+j]+a[i]*b[j]);return rem(c,f)};
 const pow=(a,n)=>{let b=[1];while(n){if(n%2)b=mul(b,a);a=mul(a,a);n=Math.floor(n/2)}return b};
 const deriv=trim(f.slice(1).map((x,i)=>x*(i+1)));
 const squarefree=gcd(f,deriv).length===1;
 const x=[0,1],n1=gcd(f,add(pow(x,p),x,-1)).length-1,n2=gcd(f,add(pow(x,p*p),x,-1)).length-1;
 let sq=new Set;for(let j=1;j<p;j++)sq.add(j*j%p);
 const countSquare=y=>y===0?1:sq.has(y)?2:0;
 let n=0;for(let x=0;x<p;x++){let y=0;for(let i=6;i>=0;i--)y=mod(y*x+f[i]);n+=countSquare(y)}
 n+=countSquare(f[6]);const a=(p+1-n)/2;
 if(!squarefree||n2!==6)throw Error("bad witness");
 return {p,w,n,a,mod4:((p+1-a)%4+4)%4,factorDegrees:[...Array(n1).fill(1),...Array((n2-n1)/2).fill(2)]};
}
const actual=controls.map(([p,w])=>run(p,w));
const expected=[[-10,2],[4,0],[-16,0],[-10,2]];
if(actual.some((x,i)=>x.a!==expected[i][0]||x.mod4!==expected[i][1]))throw Error("control mismatch");
console.log(JSON.stringify(actual,null,2));