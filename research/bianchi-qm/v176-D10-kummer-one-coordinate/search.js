// Local D10 Kummer parameter sieve (Schembri C2), actual pinned Bianchi traces, using only known Hecke traces and cubic resolvent.
// This is a finite control; singular/bad reduction residues are retained as unknown.
const rows=[{"p":7,"w":5,"N":7,"roots":2,"t":-1},{"p":7,"w":3,"N":7,"roots":2,"t":-1},{"p":13,"w":4,"N":13,"roots":2,"t":-5},{"p":19,"w":8,"N":19,"roots":2,"t":-3},{"p":37,"w":27,"N":37,"roots":2,"t":-4},{"p":37,"w":11,"N":37,"roots":2,"t":-5},{"p":103,"w":57,"N":103,"roots":2,"t":-2},{"p":103,"w":47,"N":103,"roots":2,"t":-18},{"p":127,"w":108,"N":127,"roots":2,"t":-19},{"p":127,"w":20,"N":127,"roots":2,"t":-6},{"p":139,"w":97,"N":139,"roots":2,"t":-13},{"p":139,"w":43,"N":139,"roots":2,"t":7},{"p":157,"w":145,"N":157,"roots":2,"t":-20},{"p":157,"w":13,"N":157,"roots":2,"t":9},{"p":211,"w":197,"N":211,"roots":2,"t":6},{"p":211,"w":15,"N":211,"roots":2,"t":-8},{"p":223,"w":184,"N":223,"roots":2,"t":-5},{"p":223,"w":40,"N":223,"roots":2,"t":-3},{"p":241,"w":226,"N":241,"roots":2,"t":-1},{"p":241,"w":16,"N":241,"roots":2,"t":9},{"p":277,"w":161,"N":277,"roots":2,"t":-9},{"p":277,"w":117,"N":277,"roots":2,"t":15},{"p":331,"w":300,"N":331,"roots":2,"t":-19},{"p":331,"w":32,"N":331,"roots":2,"t":-17},{"p":367,"w":284,"N":367,"roots":2,"t":5},{"p":367,"w":84,"N":367,"roots":2,"t":5},{"p":373,"w":285,"N":373,"roots":2,"t":-25},{"p":373,"w":89,"N":373,"roots":2,"t":-2},{"p":379,"w":328,"N":379,"roots":2,"t":-22},{"p":379,"w":52,"N":379,"roots":2,"t":-1},{"p":397,"w":363,"N":397,"roots":2,"t":35},{"p":397,"w":35,"N":397,"roots":2,"t":-25},{"p":409,"w":356,"N":409,"roots":2,"t":-17},{"p":409,"w":54,"N":409,"roots":2,"t":13},{"p":463,"w":442,"N":463,"roots":2,"t":2},{"p":463,"w":22,"N":463,"roots":2,"t":-22},{"p":487,"w":255,"N":487,"roots":2,"t":19},{"p":487,"w":233,"N":487,"roots":2,"t":-25},{"p":499,"w":360,"N":499,"roots":2,"t":27},{"p":499,"w":140,"N":499,"roots":2,"t":-32}];
function run(row){
 const {p,w:a,t:trace}=row,mod=x=>((x%p)+p)%p,inv=a=>{a=mod(a);for(let i=1;i<p;i++)if(mod(a*i)===1)return i;throw Error("nonunit")},c0=mod(-7-2*a),c1=mod(2*a-11),c2=mod(-1);
 const tr=v=>mod(3*v[0]+v[1]+(23-4*a)*v[2]);
 const add=(a,b)=>a.map((v,i)=>mod(v+b[i])),scale=(a,k)=>a.map(v=>mod(v*k));
 const mul=(a,b)=>{let c=Array(5).fill(0);for(let i=0;i<3;i++)for(let j=0;j<3;j++)c[i+j]=mod(c[i+j]+a[i]*b[j]);for(let k=4;k>=3;k--){let v=c[k];c[k-1]=mod(c[k-1]-v*c2);c[k-2]=mod(c[k-2]-v*c1);c[k-3]=mod(c[k-3]-v*c0)}return c.slice(0,3)};
 const bas=[[1,0,0],[0,1,0],[0,0,1]],one=bas[0];
 const det=v=>{const [x,y,z]=bas.map(e=>mul(v,e));return mod(x[0]*(y[1]*z[2]-y[2]*z[1])-y[0]*(x[1]*z[2]-x[2]*z[1])+z[0]*(x[1]*y[2]-x[2]*y[1]))};
 const e1=[mod((a-2)*inv(3)),1,0],e2=[mod((9+a)*inv(3)),0,1];
 const trim=x=>{x=x.map(mod);while(x.length&&x.at(-1)===0)x.pop();return x};
 const rem=(f,g)=>{f=trim(f);g=trim(g);let lead=inv(g.at(-1));while(f.length>=g.length){let d=f.length-g.length,k=mod(f.at(-1)*lead);for(let j=0;j<g.length;j++)f[j+d]=mod(f[j+d]-k*g[j]);f=trim(f)}return f};
 const gcd=(f,g)=>{while(g.length)[f,g]=[g,rem(f,g)];return trim(f)};
 const g=[c0,c1,c2,1];if(gcd(g,[c1,2*c2,3]).length!==1)return null;
 const sq=new Map;for(let i=0;i<p;i++)sq.set(i*i%p,i);
 const roots=[];for(let T=0;T<p;T++)if(mod(T*T*T+c2*T*T+c1*T+c0)===0)roots.push(T);const dRed=[mod((-5+16*a)*inv(3)),mod(-2+4*a),mod((2-4*a)*inv(3))];const ev=(coeff,t)=>coeff.reduceRight((s,c)=>mod(s*t+c),0);
 const countBG=h=>{const tt=mod(h*h-5),n=mod(h*h+2*h-10),f=trim([-(h*h-2*h-10),-4*tt*(3*h-4),15*tt*(-3*h*h+2*h-2),-40*tt*tt*h,15*tt*tt*(3*h*h+2*h+2),-4*tt**3*(3*h+4),tt**3*n]);
 if(f.length<6||gcd(f,trim(f.slice(1).map((x,i)=>x*(i+1)))).length!==1)return null;
 let npts=0;const ev=x=>f.reduceRight((s,c)=>mod(s*x+c),0);for(let x=0;x<p;x++){let y=ev(x);npts+=y===0?1:sq.has(y)?2:0}
 npts+=f.length%2===0?1:sq.has(f.at(-1))?2:0;
 return (p+1-npts)/2};
 const allow=[],unknown=[],strict=[];
 const e=[mod(5-7*a),mod(4-2*a),mod(a-1)],eSquared=mul(e,e),c=mod(172+144*a);
 if(!c)return null;
 for(let u=0;u<=p;u++){
   if(!u||u===p){allow.push(u);unknown.push(u);continue;}
   const C=mod(c*u*u*u),den=mod(C-1);
   if(!den){allow.push(u);unknown.push(u);continue;}
   const tau=mod(-108*C*inv(mod(den*den))),den2=mod(tau-2);
   if(!tau||!den2||tau===27%p){allow.push(u);unknown.push(u);continue;}
   if(!sq.has(mod(C*C+52*C+1)))continue;
   const T0=mod(1-4*inv(den2)),r=scale(add(scale(e,u),scale(eSquared,inv(mod(c*u)))),inv(12)),v=add(scale(one,mod(T0*inv(3))),scale(r,mod(T0-3)));
   if(tr(v)!==T0)throw Error("trace identity");
   if(roots.length===3&&roots.some(T=>{const z=ev(dRed,T),vv=ev(v,T);return z!==0&&vv!==0&&!sq.has(mod(vv*inv(z)))}))continue;
   const h=sq.get(mod(den2*inv(5)));if(h===undefined)continue;
   const counts=[countBG(h),countBG(mod(-h))];
   if(counts.includes(null)){allow.push(u);unknown.push(u);continue;}
   if(counts.some(x=>Math.abs(x)===Math.abs(trace))){allow.push(u);strict.push(u);}
 }
 return {p,a,trace,allow,unknown,strict};
}
const tables=rows.map(run).filter(Boolean).sort((a,b)=>(a.allow.length/(a.p+1))-(b.allow.length/(b.p+1)));
const num=[];for(let x=-12;x<=12;x++)for(let y=-12;y<=12;y++)if(x||y)num.push([x,y]);
const dens=[];for(let x=-6;x<=6;x++)for(let y=-6;y<=6;y++)if(x>0||x===0&&y>0)dens.push([x,y]);
for(const T of tables){const md=v=>((v%T.p)+T.p)%T.p;T.nv=Uint16Array.from(num,([x,y])=>md(x+y*T.a));T.dv=Uint16Array.from(dens,([x,y])=>md(x+y*T.a));T.masks=Array.from({length:T.p},(_,d)=>{let m=new Uint8Array(T.p);if(d===0){if(T.allow.includes(T.p))m.fill(1);m[0]=1}else for(const t of T.allow)if(t!==T.p)m[md(t*d)]=1;return m})}
const survivors=[],passcounts=Array(tables.length).fill(0);
for(let j=0;j<dens.length;j++){const masks=tables.map(T=>T.masks[T.dv[j]]);for(let k=0;k<num.length;k++){let i=0;for(;i<tables.length;i++){if(!masks[i][tables[i].nv[k]])break;passcounts[i]++}if(i===tables.length)survivors.push([num[k],dens[j]])}}
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b){[a,b]=[b,a%b]}return a}
const distinct=new Map;for(const [[x,y],[u,v]] of survivors){const d=u*u+u*v+v*v,s=x*(u+v)+y*v,t=-x*v+y*u,h=gcd(gcd(s,t),d);distinct.set([s/h,t/h,d/h].join(","),[s/h,t/h,d/h]);}
const out={num:num.length,dens:dens.length,pairs:num.length*dens.length,passed_raw:survivors.length,distinct:[...distinct.values()],passcounts,filters:tables.map(x=>[x.p,x.a,x.allow.length])};
console.log(JSON.stringify(out,null,2));