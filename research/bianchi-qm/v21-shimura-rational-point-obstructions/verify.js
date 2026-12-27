// node verify.js; entirely integral checks, no CAS or network.
const data = {
  "description": "Exact finite certificates: x=(a+b*w)/c, y=±(r+s*w)/h, w²=-d; infinity denotes z=y/x²=±(numerator/denominator)*w.",
  "curves": {
    "14": {
      "f": [
        -128,
        0,
        13,
        0,
        -1
      ],
      "I": 1705,
      "J": 115414,
      "r": -78,
      "s": 3,
      "base": {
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
        "bound": 0
      }
    },
    "15": {
      "f": [
        -27,
        0,
        -82,
        0,
        -3
      ],
      "I": 7696,
      "J": 624512,
      "r": -408,
      "s": 6,
      "base": {
        "A": -34,
        "B": 225,
        "a": {
          "ok": [
            1,
            5
          ],
          "bad": {
            "3": 16,
            "15": 16,
            "-1": "real",
            "-3": "real",
            "-5": "real",
            "-15": "real"
          }
        },
        "b": {
          "ok": [
            1,
            -1
          ],
          "bad": {
            "2": 256,
            "-2": 256
          }
        },
        "bound": 0
      }
    },
    "33": {
      "f": [
        -243,
        0,
        -10,
        0,
        -3
      ],
      "I": 8848,
      "J": -522880,
      "r": -516,
      "s": 6,
      "base": {
        "A": -43,
        "B": 432,
        "a": {
          "ok": [
            1,
            3
          ],
          "bad": {
            "2": 16,
            "6": 16,
            "-1": "real",
            "-2": "real",
            "-3": "real",
            "-6": "real"
          }
        },
        "b": {
          "ok": [
            1,
            -11
          ],
          "bad": {
            "11": 16,
            "-1": 16
          }
        },
        "bound": 0
      }
    },
    "46": {
      "f": [
        -512,
        0,
        45,
        0,
        -1
      ],
      "I": 8169,
      "J": 1476630,
      "r": -270,
      "s": 3,
      "base": {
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
        "bound": 0
      }
    }
  },
  "cases": [
    {
      "D": 14,
      "d": 1,
      "twist": {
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
        "bound": 0
      },
      "finite": [
        [
          0,
          -2,
          1,
          0,
          14,
          1
        ],
        [
          0,
          2,
          1,
          0,
          14,
          1
        ]
      ],
      "infinity": [
        1,
        1
      ],
      "cm": "infinity",
      "split_counts": [
        [
          5,
          6
        ],
        [
          13,
          18
        ]
      ]
    },
    {
      "D": 14,
      "d": 2,
      "twist": {
        "A": 52,
        "B": -1372,
        "a": {
          "ok": [
            1,
            -7
          ],
          "bad": {
            "2": 16,
            "7": 16,
            "14": 64,
            "-1": 16,
            "-2": 64,
            "-14": 16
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
        "bound": 0
      },
      "finite": [
        [
          0,
          -4,
          1,
          0,
          28,
          1
        ],
        [
          0,
          0,
          1,
          0,
          8,
          1
        ],
        [
          0,
          4,
          1,
          0,
          28,
          1
        ]
      ],
      "infinity": null,
      "cm": "x=0",
      "split_counts": [
        [
          11,
          12
        ],
        [
          19,
          18
        ]
      ]
    },
    {
      "D": 15,
      "d": 3,
      "twist": {
        "A": 102,
        "B": 2025,
        "a": {
          "ok": [
            1,
            -3
          ],
          "bad": {
            "3": 16,
            "5": 25,
            "15": 16,
            "-1": 16,
            "-5": 16,
            "-15": 25
          }
        },
        "b": {
          "ok": [
            1,
            3
          ],
          "bad": {
            "2": 256,
            "6": 256,
            "-1": "real",
            "-2": "real",
            "-3": "real",
            "-6": "real"
          }
        },
        "bound": 0
      },
      "finite": [
        [
          0,
          0,
          1,
          0,
          3,
          1
        ],
        [
          0,
          -3,
          1,
          0,
          0,
          1
        ],
        [
          0,
          3,
          1,
          0,
          0,
          1
        ],
        [
          0,
          -1,
          3,
          0,
          0,
          1
        ],
        [
          0,
          1,
          3,
          0,
          0,
          1
        ]
      ],
      "infinity": [
        1,
        1
      ],
      "cm": "all",
      "split_counts": [
        [
          7,
          8
        ],
        [
          13,
          16
        ]
      ]
    },
    {
      "D": 33,
      "d": 3,
      "twist": {
        "A": 129,
        "B": 3888,
        "a": {
          "ok": [
            1,
            3,
            -1,
            -3
          ],
          "bad": {
            "2": 16,
            "6": 16,
            "-2": 16,
            "-6": 16
          }
        },
        "b": {
          "ok": [
            1
          ],
          "bad": {
            "3": 16,
            "11": 16,
            "33": 9,
            "-1": "real",
            "-3": "real",
            "-11": "real",
            "-33": "real"
          }
        },
        "bound": 0
      },
      "finite": [
        [
          0,
          0,
          1,
          0,
          9,
          1
        ]
      ],
      "infinity": [
        1,
        1
      ],
      "cm": "all",
      "split_counts": [
        [
          7,
          4
        ],
        [
          13,
          16
        ]
      ]
    },
    {
      "D": 46,
      "d": 1,
      "twist": {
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
        "bound": 0
      },
      "finite": [],
      "infinity": [
        1,
        1
      ],
      "cm": "all",
      "split_counts": [
        [
          5,
          2
        ],
        [
          13,
          16
        ]
      ]
    },
    {
      "D": 46,
      "d": 2,
      "twist": {
        "A": 180,
        "B": -92,
        "a": {
          "ok": [
            1,
            -23
          ],
          "bad": {
            "2": 16,
            "23": 16,
            "46": 64,
            "-1": 16,
            "-2": 64,
            "-46": 16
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
        "bound": 0
      },
      "finite": [
        [
          0,
          0,
          1,
          0,
          16,
          1
        ]
      ],
      "infinity": null,
      "cm": "all",
      "split_counts": [
        [
          17,
          20
        ],
        [
          19,
          22
        ]
      ]
    }
  ]
};
const assert=(v,m)=>{if(!v)throw Error(m)};
const mod=(n,p)=>((n%p)+p)%p;
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
function divisors(n) {
 let x=Math.abs(n),out=[1];
 for(let p=2;p<=x;p++) if(x%p===0) {out=out.concat(out.map(d=>p*d));while(x%p===0)x/=p}
 return out.concat(out.map(d=>-d)).sort((a,b)=>a-b);
}
function checkAlpha(A,B,cert) {
 let ds=divisors(B), covered=cert.ok.concat(Object.keys(cert.bad).map(Number)).sort((a,b)=>a-b);
 assert(JSON.stringify(ds)===JSON.stringify(covered),"squareclass coverage");
 for(let [d,m] of Object.entries(cert.bad)){
  d=Number(d);
  if(m==="real"){assert(d<0&&B/d<0&&(A<=0||A*A-4*B<0),"real obstruction");continue}
  let p=2;while(m%p)p++;
  assert(Number.isInteger(Math.log(m)/Math.log(p)) || [16,64,256,9,25].includes(m),"prime power");
  const sq=new Set(Array.from({length:m},(_,i)=>i*i%m));
  for(let u=0;u<m;u++)for(let v=0;v<m;v++)if(u%p||v%p){
   const z=mod(mod(d,m)*mod(u**4,m)+mod(A,m)*mod(u*u*v*v,m)+mod(B/d,m)*mod(v**4,m),m);
   assert(!sq.has(z),"local obstruction fails");
  }
 }
 return cert.ok.length;
}
function checkRank(C) {
 const {A,B,a,b}=C;
 assert(B*(A*A-4*B)!==0,"nonsingular E");
 assert(checkAlpha(A,B,a)*checkAlpha(-2*A,A*A-4*B,b)===4,"rank upper bound");
}
function count(f,p) {
 assert(f[1]===0&&f[3]===0,"even quartic");
 assert(mod(f[4]*f[0]*(f[2]**2-4*f[4]*f[0]),p)!==0,"smooth reduction");
 let sq=new Set(Array.from({length:p},(_,i)=>i*i%p)),n=0;
 for(let x=0;x<p;x++){let v=mod(f.reduce((s,a,i)=>s+a*x**i,0),p);n+=v===0?1:sq.has(v)?2:0}
 return n+(sq.has(mod(f[4],p))?2:0);
}
for(let [D,C] of Object.entries(data.curves)){
 let {f,I,J,r,s,base}=C,[a0,a1,a2,a3,a4]=f;
 assert(I===12*a4*a0-3*a3*a1+a2*a2,"I");
 assert(J===72*a4*a2*a0+9*a3*a2*a1-27*a4*a1*a1-27*a3*a3*a0-2*a2**3,"J");
 assert(r**3-27*I*r-27*J===0&&(3*r===base.A*s*s)&&(3*r*r-27*I===base.B*s**4),"Jacobian transform");
 checkRank(base);
}
for(let C of data.cases){
 let {D,d,twist,finite,infinity,split_counts,cm}=C,{f,base}=data.curves[D];
 assert(twist.A===-d*base.A&&twist.B===d*d*base.B,"quadratic twist");checkRank(twist);
 let mm=0;
 for(let [p,n] of split_counts){
  assert(Array.from({length:p-1},(_,i)=>i+1).some(i=>i*i%p===mod(-d,p)),"split prime");
  assert(count(f,p)===n,"point count");mm=gcd(mm,n);
 }
 let [[p,n],[q,k]]=split_counts;
 assert(n%q!==0&&k%p!==0,"prime-to-residue torsion bounds give gcd");
 const mull=([a,b],[c,e])=>[a*c-d*b*e,a*e+b*c];let total=0,seen=new Set();
 for(let [a,b,c,r,s,h] of finite){
  assert(gcd(gcd(a,b),c)===1&&c>0&&h>0,"normal form");
  let key=[a,b,c].join();assert(!seen.has(key),"distinct");seen.add(key);
  let z=[0,0],cp=1;for(let i=4;i>=0;i--){z=mull(z,[a,b]);z[0]+=f[i]*cp;cp*=c}
  let y=mull([r,s],[r,s]);
  assert(y.every((yi,i)=>yi*c**4===z[i]*h*h),"point equation");
  total+=r===0&&s===0?1:2;
  if(cm==="all")assert((a===0&&b===0)||(r===0&&s===0),"fixed CM point");
 }
 if(infinity){let [r,s]=infinity;assert(-d*r*r===f[4]*s*s,"infinite points");total+=2}
 assert(total===mm,"exact point count by torsion bound");
 console.log("D="+D+" d="+d+": exact "+total+" K-points, rank 0; CM-fixed classification: "+cm);
}
console.log("All six certificates verified.");
