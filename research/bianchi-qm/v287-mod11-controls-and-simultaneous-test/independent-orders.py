"""Direct eigenvalue-ratio computation of the four mod-11 image witnesses."""
r=11
def ratio_order(t,q):
    D=(t*t-4*q)%r
    rt=next((z for z in range(r) if z*z%r==D),None)
    if rt is not None:
        x=(t+rt)*pow((t-rt)%r,-1,r)%r
        return 'split',next(i for i in range(1,r) if pow(x,i,r)==1)
    # ratio=(t+u)/(t-u), u^2=D; explicit F_{r^2} arithmetic
    d=pow(4*q%r,-1,r)
    x=((t*t+D)*d%r,2*t*d%r)
    y=(1,0)
    for i in range(1,r+2):
        y=((y[0]*x[0]+D*y[1]*x[1])%r,(y[0]*x[1]+y[1]*x[0])%r)
        if y==(1,0):return 'nonsplit',i
    raise AssertionError()
for a,q,t,want in [('D43',23,-3,('split',5)),('D43',9,4,('nonsplit',6)),
                    ('D228',19,-6,('split',10)),('D228',31,-3,('nonsplit',3))]:
    out=ratio_order(t,q);assert out==want;print(a,q,t,out)
print("PASS independent exact eigenvalue ratios")
