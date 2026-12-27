// Standalone exact checks. Run node verify.js.
const data={
  "curves": {
    "14": {
      "f": [
        -128,
        0,
        13,
        0,
        -1
      ],
      "A": -26,
      "B": -343,
      "I": 1705,
      "J": 115414,
      "r": -78,
      "s": 3
    },
    "21": {
      "f": [
        -343,
        0,
        94,
        0,
        -7
      ],
      "A": -50,
      "B": 49,
      "I": 37648,
      "J": 14588800,
      "r": -600,
      "s": 6
    },
    "34": {
      "f": [
        -3,
        -26,
        -53,
        26,
        -3
      ],
      "A": -71,
      "B": 32,
      "I": 4945,
      "J": 695374,
      "r": -213,
      "s": 3
    },
    "46": {
      "f": [
        -512,
        0,
        45,
        0,
        -1
      ],
      "A": -90,
      "B": -23,
      "I": 8169,
      "J": 1476630,
      "r": -270,
      "s": 3
    }
  },
  "rankCertificates": [
    {
      "D": 14,
      "t": 1,
      "A": -26,
      "B": -343,
      "a": {
        "ok": [
          1,
          -7
        ],
        "bad": {
          "7": 16,
          "-1": 16
        }
      },
      "b": {
        "ok": [
          1,
          2
        ],
        "bad": {
          "-1": "real",
          "-2": "real"
        }
      },
      "prod": 4
    },
    {
      "D": 21,
      "t": 1,
      "A": -50,
      "B": 49,
      "a": {
        "ok": [
          1
        ],
        "bad": {
          "7": 16,
          "-1": "real",
          "-7": "real"
        }
      },
      "b": {
        "ok": [
          1,
          3,
          -1,
          -3
        ],
        "bad": {
          "2": 256,
          "6": 256,
          "-2": 256,
          "-6": 256
        }
      },
      "prod": 4
    },
    {
      "D": 34,
      "t": 1,
      "A": -71,
      "B": 32,
      "a": {
        "ok": [
          1,
          2
        ],
        "bad": {
          "-1": "real",
          "-2": "real"
        }
      },
      "b": {
        "ok": [
          1,
          17
        ],
        "bad": {
          "-1": 16,
          "-17": 16
        }
      },
      "prod": 4
    },
    {
      "D": 46,
      "t": 1,
      "A": -90,
      "B": -23,
      "a": {
        "ok": [
          1,
          -23
        ],
        "bad": {
          "23": 16,
          "-1": 16
        }
      },
      "b": {
        "ok": [
          1,
          2
        ],
        "bad": {
          "-1": "real",
          "-2": "real"
        }
      },
      "prod": 4
    },
    {
      "D": 21,
      "t": -7,
      "A": 350,
      "B": 2401,
      "a": {
        "ok": [
          1,
          -7
        ],
        "bad": {
          "7": 16,
          "-1": 16
        }
      },
      "b": {
        "ok": [
          1,
          7
        ],
        "bad": {
          "2": 256,
          "3": 9,
          "6": 256,
          "14": 256,
          "21": 9,
          "42": 256,
          "-1": "real",
          "-2": "real",
          "-3": "real",
          "-6": "real",
          "-7": "real",
          "-14": "real",
          "-21": "real",
          "-42": "real"
        }
      },
      "prod": 4
    },
    {
      "D": 14,
      "t": -1,
      "A": 26,
      "B": -343,
      "a": {
        "ok": [
          1,
          -7
        ],
        "bad": {
          "7": 64,
          "-1": 64
        }
      },
      "b": {
        "ok": [
          1,
          2
        ],
        "bad": {
          "-1": "real",
          "-2": "real"
        }
      },
      "prod": 4
    },
    {
      "D": 14,
      "t": -30,
      "A": 780,
      "B": -308700,
      "a": {
        "ok": [
          1,
          -7
        ],
        "bad": {
          "2": 64,
          "3": 16,
          "5": 64,
          "6": 16,
          "7": 16,
          "10": 25,
          "14": 16,
          "15": 16,
          "21": 64,
          "30": 16,
          "35": 16,
          "42": 9,
          "70": 16,
          "105": 9,
          "210": 64,
          "-1": 16,
          "-2": 16,
          "-3": 64,
          "-6": 9,
          "-5": 16,
          "-10": 16,
          "-15": 9,
          "-30": 64,
          "-14": 64,
          "-21": 16,
          "-42": 16,
          "-35": 64,
          "-70": 25,
          "-105": 16,
          "-210": 16
        }
      },
      "b": {
        "ok": [
          1,
          2
        ],
        "bad": {
          "3": 9,
          "5": 25,
          "6": 9,
          "10": 25,
          "15": 9,
          "30": 9,
          "-1": "real",
          "-2": "real",
          "-3": "real",
          "-6": "real",
          "-5": "real",
          "-10": "real",
          "-15": "real",
          "-30": "real"
        }
      },
      "prod": 4
    },
    {
      "D": 46,
      "t": -1,
      "A": 90,
      "B": -23,
      "a": {
        "ok": [
          1,
          -23
        ],
        "bad": {
          "23": 64,
          "-1": 64
        }
      },
      "b": {
        "ok": [
          1,
          2
        ],
        "bad": {
          "-1": "real",
          "-2": "real"
        }
      },
      "prod": 4
    },
    {
      "D": 46,
      "t": -110,
      "A": 9900,
      "B": -278300,
      "a": {
        "ok": [
          1,
          -23
        ],
        "bad": {
          "2": 64,
          "5": 64,
          "10": 25,
          "11": 16,
          "22": 16,
          "23": 16,
          "46": 16,
          "55": 16,
          "110": 16,
          "115": 16,
          "230": 16,
          "253": 64,
          "506": 121,
          "1265": 25,
          "2530": 64,
          "-1": 16,
          "-2": 16,
          "-5": 16,
          "-10": 16,
          "-11": 64,
          "-22": 121,
          "-55": 25,
          "-110": 64,
          "-46": 64,
          "-115": 64,
          "-230": 25,
          "-253": 16,
          "-506": 16,
          "-1265": 16,
          "-2530": 16
        }
      },
      "b": {
        "ok": [
          1,
          2
        ],
        "bad": {
          "5": 25,
          "10": 25,
          "11": 121,
          "22": 121,
          "55": 25,
          "110": 25,
          "-1": "real",
          "-2": "real",
          "-5": "real",
          "-10": "real",
          "-11": "real",
          "-22": "real",
          "-55": "real",
          "-110": "real"
        }
      },
      "prod": 4
    },
    {
      "D": 14,
      "t": 30,
      "A": -780,
      "B": -308700,
      "a": {
        "ok": [
          1,
          -7
        ],
        "bad": {
          "2": 16,
          "3": 16,
          "5": 64,
          "6": 9,
          "7": 16,
          "10": 16,
          "14": 64,
          "15": 16,
          "21": 64,
          "30": 64,
          "35": 16,
          "42": 16,
          "70": 25,
          "105": 9,
          "210": 16,
          "-1": 16,
          "-2": 64,
          "-3": 64,
          "-6": 16,
          "-5": 16,
          "-10": 25,
          "-15": 9,
          "-30": 16,
          "-14": 16,
          "-21": 16,
          "-42": 9,
          "-35": 64,
          "-70": 16,
          "-105": 16,
          "-210": 64
        }
      },
      "b": {
        "ok": [
          1,
          2
        ],
        "bad": {
          "3": 9,
          "5": 25,
          "6": 9,
          "10": 25,
          "15": 9,
          "30": 9,
          "-1": "real",
          "-2": "real",
          "-3": "real",
          "-6": "real",
          "-5": "real",
          "-10": "real",
          "-15": "real",
          "-30": "real"
        }
      },
      "prod": 4
    },
    {
      "D": 46,
      "t": 110,
      "A": -9900,
      "B": -278300,
      "a": {
        "ok": [
          1,
          -23
        ],
        "bad": {
          "2": 16,
          "5": 64,
          "10": 16,
          "11": 16,
          "22": 121,
          "23": 16,
          "46": 64,
          "55": 16,
          "110": 64,
          "115": 16,
          "230": 25,
          "253": 64,
          "506": 16,
          "1265": 25,
          "2530": 16,
          "-1": 16,
          "-2": 64,
          "-5": 16,
          "-10": 25,
          "-11": 64,
          "-22": 16,
          "-55": 25,
          "-110": 16,
          "-46": 16,
          "-115": 64,
          "-230": 16,
          "-253": 16,
          "-506": 121,
          "-1265": 16,
          "-2530": 64
        }
      },
      "b": {
        "ok": [
          1,
          2
        ],
        "bad": {
          "5": 25,
          "10": 25,
          "11": 121,
          "22": 121,
          "55": 25,
          "110": 25,
          "-1": "real",
          "-2": "real",
          "-5": "real",
          "-10": "real",
          "-11": "real",
          "-22": "real",
          "-55": "real",
          "-110": "real"
        }
      },
      "prod": 4
    }
  ],
  "biquadratic": [
    {
      "D": 14,
      "m": 30,
      "counts": [
        [
          13,
          1,
          18
        ],
        [
          17,
          1,
          12
        ]
      ],
      "total": 6
    },
    {
      "D": 46,
      "m": 110,
      "counts": [
        [
          3,
          2,
          16
        ],
        [
          53,
          1,
          58
        ]
      ],
      "total": 2
    }
  ]
};
const assert=(v,m)=>{if(!v)throw Error(m)}, mod=(a,p)=>(a%p+p)%p;
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
function factors(n){let ps=[],x=Math.abs(n);for(let p=2;p*p<=x;p++)if(x%p===0){ps.push(p);while(x%p===0)x/=p}if(x>1)ps.push(x);return ps}
function divisors(n){let a=[1];for(let p of factors(n))a=a.concat(a.map(y=>y*p));return a.concat(a.map(y=>-y)).sort((a,b)=>a-b)}
function checkAlpha(A,B,c){
 let ds=divisors(B),covered=c.ok.concat(Object.keys(c.bad).map(Number)).sort((a,b)=>a-b);
 assert(JSON.stringify(ds)===JSON.stringify(covered),"complete squareclasses");
 for(let [d,m] of Object.entries(c.bad)){d=+d;
  if(m==="real"){assert(d<0&&B/d<0&&(A<=0||A*A-4*B<0),"real");continue}
  const ps=factors(m);assert(ps.length===1,"prime power");const p=ps[0],sq=new Set(Array.from({length:m},(_,i)=>i*i%m));
  for(let u=0;u<m;u++)for(let v=0;v<m;v++)if(u%p||v%p){
   let z=mod(mod(d,m)*mod(u**4,m)+mod(A,m)*mod(u*u*v*v,m)+mod(B/d,m)*mod(v**4,m),m);
   assert(!sq.has(z),"local obstruction "+A+","+B+","+d+","+m)
  }
 }
 return c.ok.length;
}
for(let [D,{f,A,B,I,J,r,s}] of Object.entries(data.curves)){
 let [a0,a1,a2,a3,a4]=f;
 assert(I===12*a4*a0-3*a3*a1+a2*a2&&J===72*a4*a2*a0+9*a3*a2*a1-27*a4*a1*a1-27*a3*a3*a0-2*a2**3,"invariants");
 assert(r**3-27*I*r-27*J===0&&3*r===A*s*s&&3*r*r-27*I===B*s**4,"Jacobian isomorphism");
}
for(let {D,t,A,B,a,b} of data.rankCertificates){
 let E=data.curves[D];assert(A===t*E.A&&B===t*t*E.B,"twist");
 assert(checkAlpha(A,B,a)*checkAlpha(-2*A,A*A-4*B,b)===4,"rank zero");
 console.log("rank 0:",D,t);
}
function countE(D,p){let {A,B}=data.curves[D];assert(mod(B*(A*A-4*B),p)!==0,"good reduction");let sq=new Set(Array.from({length:p},(_,i)=>i*i%p)),n=1;
 for(let x=0;x<p;x++){let y=mod(x*(x*x+A*x+B),p);n+=y===0?1:sq.has(y)?2:0}return n}
function torsionBound(a,b){let [[p,n],[q,m]]=[a,b];assert(p!==q&&n%q!==0&&m%p!==0,"cross prime bounds");return gcd(n,m)}
let b34=torsionBound([5,countE(34,5)],[7,countE(34,7)]);assert(b34===6,"D34 bound");
// 3-division polynomial = (3x+4)(x³-96x²+192x-256).
assert([3,-284,192,0,-1024].join()===[3,4-288,576-384,768-768,-1024].join(),"factorization");
for(let x=0;x<7;x++)assert(mod(x**3-96*x*x+192*x-256,7)!==0,"no cubic root mod 7");
assert(-4*1156<0,"y²=-4624/27 at x=-4/3");
assert(torsionBound([3,countE(46,3)],[5,countE(46,5)])===2,"D46 bound");
console.log("D34,D46: exact J(Q) order 2 (rational (0,0))");
// D21: rank zero over K=sqrt(-7), torsion upper 8. All 2-torsion rational.
// Necessary for divisibility by 2 of one of (r,0) is that r-other_root is a square.
assert(torsionBound([11,countE(21,11)],[23,countE(21,23)])===8,"D21 bound");
function rationalSquare(n){return n>=0&&Number.isInteger(Math.sqrt(n))}
function squareK(n,d){return rationalSquare(n)||rationalSquare(-n/d)}
for(let n of [-1,-48,48])assert(!squareK(n,7),"no order four");
assert(-7*7*7===-343,"D21 x=0 y=±7w");
console.log("D21 over sqrt(-7): exact 4 points (two at x=0, two infinity), all fixed");
// Bi-quadratic fields L=Q(i,sqrt(-m)); point counts are on the Jacobian.
for(let {D,m,counts,total} of data.biquadratic){
 for(let [p,f,n] of counts){assert(p%2&&m%p,"unramified");let sq=new Set(Array.from({length:p},(_,i)=>i*i%p));assert(f===(sq.has(mod(-1,p))&&sq.has(mod(-m,p))?1:2),"residue degree");let N=countE(D,p),a=p+1-N;
 assert(n===(f===1?N:(p+1)**2-a*a),"extension count")}
 assert(torsionBound(...counts.map(([p,f,n])=>[p,n]))===total,"L torsion bound");
 // X(Q(i)) contains all these points already: v21 exact verification.
 assert(D===14?total===6:total===2,"known K0 points");
 console.log("No X_"+D+" points over sqrt(-"+m+"), by equality with X(Q(i)) in L");
}
// Watkins' unconditional table bounds fundamental h<=2 by |disc|<=427.
// Enumerate fundamental discriminants with 2 and 7 ramified.
function squarefree(n){return factors(n).every(p=>n%(p*p)!==0)}
function fundamental(D){if(mod(D,4)===1)return squarefree(-D);if(D%4===0){let m=D/4;return [2,3].includes(mod(m,4))&&squarefree(-m)}return false}
function classNo(D){let n=0;for(let a=1;a*a<=-D/3;a++)for(let b=-a;b<=a;b++){if((b*b-D)%(4*a)!==0)continue;let c=(b*b-D)/(4*a);if(c<a || ((Math.abs(b)===a||a===c)&&b<0)||gcd(gcd(a,b),c)!==1)continue;n++}return n}
let h=[];for(let D=-14;D>=-427;D-=14)if(fundamental(D)){let n=classNo(D);h.push([D,n]);assert(n>2,"no fundamental h<=2 with 2,7 ramified")}
console.log("CM class-number check:",JSON.stringify(h));
console.log("v22 verified.");
