const add=(...ps)=>ps.reduce((a,b)=>Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]||0n)+(b[i]||0n)),[]),sc=(a,k)=>a.map(x=>x*BigInt(k)),mul=(a,b)=>{let r=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)r[i+j]+=a[i]*b[j];return r},eq=(a,b)=>add(a,sc(b,-1)).every(x=>x===0n);
const D=mul([1n,-2n,1n],[1n,-6n,1n]),num=[0n,0n,0n,-32n],A=[-1n,1n],B=[-5n,7n];
const ok=[eq(add(D,num.map(x=>-x/2n)),mul([-1n,4n,1n],[-1n,4n,1n])),eq(add(num,sc(D,-27)),sc(mul([9n,-6n,1n],[3n,-22n,27n]),-1)),eq(add(mul(A,A),sc(mul(A,B),-6),mul(B,B)),[-4n,0n,8n]),eq(add(sc(mul(A,A),-27),sc(mul(A,B),22),sc(mul(B,B),-3)),[8n,0n,-20n])];
const q=[-3n,-44n,-234n,-604n,-843n];const [a,b,c,d,e]=q,I=12n*a*e-3n*b*d+c*c,J=72n*a*c*e+9n*b*c*d-27n*a*d*d-27n*b*b*e-2n*c*c*c;
const npoints=p=>{let n=1;for(let x=0;x<p;x++)for(let y=0;y<p;y++)if((y*y-x*(x+4)*(x+5))%p===0)n++;return n};
const counts=[3,7,11].map(npoints);
if(ok.some(x=>!x)||I!==5376n||J!==663552n||-27n*I!==-7n*12n**4n||-27n*J!==-6n*12n**6n||counts.toString()!=="4,12,8")throw Error("identity failed");
console.log({identities:ok,I:String(I),J:String(J),counts});