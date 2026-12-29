a,b,c,d=784,-1650,-767,1534
for p in (5,13,59):print(p,[v%p for v in (a,b,c,d)])
assert [v%5 for v in (a,b,c,d)]==[4,0,3,4]
assert [v%13 for v in (a,b,c,d)]==[4,1,0,0]
assert [v%59 for v in (a,b,c,d)]==[17,2,0,0]
assert (1141-1)%60==0 and (1141-1)%6==0
N=5**2+19*4**2
print('twist norm',N,'at 5',[(5+4*w)%5 for w in (1,-1)],'at 13',pow(N%13,6,13),'at 59',pow(N%59,29,59))
assert pow(N%13,6,13)==1 and pow(N%59,29,59)==58
