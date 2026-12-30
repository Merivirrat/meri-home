const G=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a};
const K=(x,y=0n,d=1n)=>{x=BigInt(x);y=BigInt(y);d=BigInt(d);if(d===0n)throw Error("zero");if(d<0n){x=-x;y=-y;d=-d}let g=G(G(x,y),d);return[x/g,y/g,d/g]};
const ka=(a,b)=>K(a[0]*b[2]+b[0]*a[2],a[1]*b[2]+b[1]*a[2],a[2]*b[2]),kn=a=>K(-a[0],-a[1],a[2]),ks=(a,b)=>ka(a,kn(b)),km=(a,b)=>K(a[0]*b[0]-23n*a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1],a[2]*b[2]),ki=a=>{let v=a[0]*a[0]+a[0]*a[1]+23n*a[1]*a[1];return K((a[0]+a[1])*a[2],-a[1]*a[2],v)},kd=(a,b)=>km(a,ki(b));
const a=K(0n,1n),zero=K(0n),one=K(1n),L=(...args)=>Array.from({length:3},(_,i)=>args[i]||zero),la=(a,b)=>a.map((v,i)=>ka(v,b[i])),ls=(a,k)=>a.map(v=>km(v,k));
const g0=K(3),g1=K(-5,-1),g2=K(-2,1);function lm(a,b){let v=Array.from({length:5},()=>zero);for(let i=0;i<3;i++)for(let j=0;j<3;j++)v[i+j]=ka(v[i+j],km(a[i],b[j]));for(let k=4;k>=3;k--){v[k-1]=ks(v[k-1],km(v[k],g2));v[k-2]=ks(v[k-2],km(v[k],g1));v[k-3]=ks(v[k-3],km(v[k],g0))}return v.slice(0,3)}
const bas=[L(one),L(zero,one),L(zero,zero,one)],tr=v=>ka(ka(km(K(3),v[0]),km(K(2,-1),v[1])),km(K(-9,-1),v[2]));
const norm=v=>{const [x,y,z]=bas.map(e=>lm(v,e));return ka(ks(km(x[0],ks(km(y[1],z[2]),km(y[2],z[1]))),km(y[0],ks(km(x[1],z[2]),km(x[2],z[1])))),km(z[0],ks(km(x[1],y[2]),km(x[2],y[1]))))};
const e1=L(K(-2,1,3),one),e2=L(K(9,1,3),zero,one);
const b=la(ls(e1,K(-4,1,2)),e2),T=kd(tr(lm(b,b)),K(2)),t=kd(T,norm(b)),v=la(L(one),ls(b,t)),d=L(K(0,-1),K(-6,2),K(4)),u=L(K(-2,1),K(2)),du2=lm(d,lm(u,u)),e=kd(ks(K(9),tr(lm(v,v))),K(2)),j=kd(K(4),ks(e,K(3)));
if(v.toString()!==du2.toString()||tr(v).toString()!==K(3).toString()||norm(v).toString()!==K(1).toString()||norm(d).toString()!==K(1).toString()||norm(u).toString()!==K(1).toString()||j.toString()!==K(1,0,4).toString())throw Error("D91 exact mismatch");
const out={parameter:[-4,1,2],t:t.map(String),v:v.map(z=>z.map(String)),d:d.map(z=>z.map(String)),u:u.map(z=>z.map(String)),tr:tr(v).map(String),norm:norm(v).map(String),e2:e.map(String),j:j.map(String)};
console.log(JSON.stringify(out,null,2));