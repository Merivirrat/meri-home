const quad=[{"b_ascending":["2265056964/401269697","-5507917272/2006348485","1353776916/2006348485","-78281586/2006348485","36203322/2006348485","-15879486/2006348485"],"c_ascending":["46635322059/10031742425","-38245758444/10031742425","2470169088/10031742425","-111185586/2006348485","386146629/10031742425","-32345946/10031742425"]},{"b_ascending":["22018093749/2006348485","-3754963626/2006348485","877287816/2006348485","-189345018/2006348485","33899763/2006348485","-2257986/401269697"],"c_ascending":["38627057538/10031742425","-1151466894/10031742425","64381473/2006348485","-902256039/10031742425","-338427/2006348485","-27760149/10031742425"]},{"b_ascending":["29785237803/2006348485","-4159028712/2006348485","56683920/401269697","-276045684/2006348485","31835469/2006348485","-6810102/2006348485"],"c_ascending":["-4609447119/10031742425","-8977358952/10031742425","1254100779/2006348485","-501292863/10031742425","-17052588/10031742425","-62361207/10031742425"]}];
function run(p,w){
 const mod=x=>((x%p)+p)%p,inv=x=>{x=mod(x);for(let i=1;i<p;i++)if(mod(i*x)===1)return i;throw Error("nonunit")};
 const rat=x=>{let [u,v="1"]=x.split("/");return mod(Number(BigInt(u)%BigInt(p))*inv(Number(BigInt(v)%BigInt(p))))};
 const ep=(as,t)=>as.map(rat).reduceRight((s,c)=>mod(s*t+c),0);
 const a=mod((1+w)*inv(2));let ts=[];for(let t=0;t<p;t++)if(mod(t*t*t+t*t+(1-2*a)*t-89-10*a)===0)ts.push(t);
 if(ts.length!==3)throw Error("not split cubic");
 let t=ts[0],pairs=quad.map(({b_ascending,c_ascending})=>{let B=ep(b_ascending,t),C=ep(c_ascending,t);let roots=[];for(let x=0;x<p;x++)if(mod(x*x+B*x+C)===0)roots.push(x);if(roots.length!==2)throw Error("not split branch");return {B,C,roots}});
 // Confirm these three quadratics are the original v36 sextic up to scalar.
 const original=[[1434672,618192],[-4424544,1096416],[-6065280,-622080],[600480,-846720],[1162080,-15120],[45126,42786],[-12657,973]].map(([s,t])=>mod(2*(s+t*w)));
 for(const r of pairs.flatMap(x=>x.roots))if(original.reduceRight((s,c)=>mod(s*r+c),0)!==0)throw Error("not v36 root");
 let [[A,Am],[B,Bm],[C,Cm]]=pairs.map(x=>x.roots);
 const normalize=(r,a,am,b)=>mod((r-a)*inv(r-am)*mod(b-am)*inv(b-a));
 const x=normalize(Bm,A,Am,B),y=normalize(C,A,Am,B),z=normalize(Cm,A,Am,B),x1=normalize(Cm,B,Bm,C),x2=normalize(Am,C,Cm,A);
 const R=mod(mod((B+Bm)*inv(2)-(A+Am)*inv(2))**2-mod((A-Am)*inv(2))**2-mod((B-Bm)*inv(2))**2);
 const d=mod(mod((A-Am)*inv(2))**2*mod((B-Bm)*inv(2))**2),sqrt_d=mod(mod((A-Am)*inv(2))*mod((B-Bm)*inv(2)));const u=mod(-2*inv(R));
 if(mod(x2*(x1-1)*y*y+(-x1*(x2+x)+(x*x2+1))*y+x*(x1-1))||mod(z-x2*y)||mod((x-1)*inv(x+1)-u*sqrt_d))throw Error("identity failure");
 return {p,w,t,pairs,x,y,z,x1,x2,R,d,sqrt_d,u};
}
const actual=[[199,141],[947,270]].map(([p,w])=>run(p,w));
console.log(JSON.stringify(actual,null,2));
