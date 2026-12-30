"""Small ctypes wrapper for MPFI 1.5.x / MPFR on x86_64 Linux.
Every arithmetic/transcendental enclosure uses MPFI, not mpmath.
mpmath only formats/reads exact dyadic endpoints and proposes approximate roots."""
import ctypes as ct
import ctypes.util
import mpmath as m
P=900
m.mp.dps=310
lib=ct.CDLL(ctypes.util.find_library('mpfi'))
frlib=ct.CDLL(ctypes.util.find_library('mpfr'))
class FR(ct.Structure):
    _fields_=[('prec',ct.c_long),('sign',ct.c_int),('exp',ct.c_long),('mantissa',ct.c_void_p)]
class FI(ct.Structure):
    _fields_=[('left',FR),('right',FR)]
pfi=ct.POINTER(FI);pfr=ct.POINTER(FR)
def bind(name,args,rest=ct.c_int,L=lib):
    f=getattr(L,name);f.argtypes=args;f.restype=rest;return f
init=bind('mpfi_init2',[pfi,ct.c_long],None);clear=bind('mpfi_clear',[pfi],None)
setstr=bind('mpfi_set_str',[pfi,ct.c_char_p,ct.c_int]);setfi=bind('mpfi_set',[pfi,pfi]);shift=bind('mpfi_mul_2si',[pfi,pfi,ct.c_long])
ops={n:bind('mpfi_'+n,[pfi,pfi,pfi]) for n in ('add','sub','mul','div','union')}
uops={n:bind('mpfi_'+n,[pfi,pfi]) for n in ('neg','abs','sqr','sqrt','exp','sin','cos','sinh','cosh')}
piop=bind('mpfi_const_pi',[pfi])
bounded=bind('mpfi_bounded_p',[pfi]);nan=bind('mpfi_nan_p',[pfi])
getstr=bind('mpfr_get_str',[ct.c_void_p,ct.POINTER(ct.c_long),ct.c_int,ct.c_size_t,pfr,ct.c_int],ct.c_void_p,frlib)
free=bind('mpfr_free_str',[ct.c_void_p],None,frlib)
def endpoint(x):
    e=ct.c_long();p=getstr(None,ct.byref(e),2,P+10,ct.byref(x),0)
    assert p
    s=ct.string_at(p).decode();free(p)
    if s=='@NaN@' or 'Inf' in s:raise ArithmeticError(s)
    neg=s.startswith('-')
    if neg:s=s[1:]
    # mpmath precision > MPFI precision, so converting binary mantissa is exact.
    return (-1 if neg else 1)*m.ldexp(m.mpf(int(s,2)),e.value-len(s))
class R:
    def __init__(self,v=0):
        self.t=FI();init(ct.byref(self.t),P)
        if isinstance(v,R):setfi(self.ptr,v.ptr)
        elif isinstance(v,m.mpf):
            sign,man,exp,bc=v._mpf_
            assert bc>=0
            # exact dyadic via binary shift, with outward-directed MPFI parsing
            assert setstr(self.ptr,str(-man if sign else man).encode(),10)==0
            shift(self.ptr,self.ptr,exp)
        elif isinstance(v,(str,int)):
            assert setstr(self.ptr,str(v).encode(),10)==0
        elif isinstance(v,float):
            # Exact IEEE double
            from fractions import Fraction
            q=Fraction(v)
            setstr(self.ptr,str(q.numerator).encode(),10)
            shift(self.ptr,self.ptr,-(q.denominator.bit_length()-1))
        else:raise TypeError(type(v))
        self.check()
    @property
    def ptr(self):return ct.byref(self.t)
    def __del__(self):
        if hasattr(self,'t'):clear(self.ptr)
    def check(self):
        if nan(self.ptr) or not bounded(self.ptr):raise ArithmeticError('unbounded or NaN interval')
    def binary(self,v,n):
        if isinstance(v,C):return NotImplemented
        v=R(v);r=R();ops[n](r.ptr,self.ptr,v.ptr);r.check();return r
    def unary(self,n):
        r=R();uops[n](r.ptr,self.ptr);r.check();return r
    __add__=lambda s,v:s.binary(v,'add')
    __sub__=lambda s,v:s.binary(v,'sub')
    __mul__=lambda s,v:s.binary(v,'mul')
    __truediv__=lambda s,v:s.binary(v,'div')
    __radd__=__add__;__rmul__=__mul__
    __rsub__=lambda s,v:R(v)-s
    __rtruediv__=lambda s,v:R(v)/s
    __neg__=lambda s:s.unary('neg')
    __abs__=lambda s:s.unary('abs')
    def __pow__(self,n):
        assert isinstance(n,int)
        if n<0:return R(1)/self**(-n)
        if n==0:return R(1)
        if n==1:return R(self)
        if n%2:return self*(self**(n-1))
        return (self**(n//2)).unary('sqr')
    def lo(self):return endpoint(self.t.left)
    def hi(self):return endpoint(self.t.right)
    def mid(self):return (self.lo()+self.hi())/2
    def __repr__(self):return '['+m.nstr(self.lo(),20)+','+m.nstr(self.hi(),20)+']'
def hull(a,b):return R(a).binary(R(b),'union')
PI=R();piop(PI.ptr)
def sqrt(x):return R(x).unary('sqrt')
def exp(x):
    if isinstance(x,C):
        ex=x.real.unary('exp');return C(ex*x.imag.unary('cos'),ex*x.imag.unary('sin'))
    return R(x).unary('exp')
def sin(x):
    if isinstance(x,C):return C(x.real.unary('sin')*x.imag.unary('cosh'),x.real.unary('cos')*x.imag.unary('sinh'))
    return R(x).unary('sin')
def cos(x):
    if isinstance(x,C):return C(x.real.unary('cos')*x.imag.unary('cosh'),-x.real.unary('sin')*x.imag.unary('sinh'))
    return R(x).unary('cos')
class C:
    def __init__(self,a=0,b=0):
        if isinstance(a,C):self.real=R(a.real);self.imag=R(a.imag)
        elif isinstance(a,complex):self.real=R(a.real);self.imag=R(a.imag)
        else:self.real=R(a);self.imag=R(b)
    def __add__(self,v):
        v=C(v);return C(self.real+v.real,self.imag+v.imag)
    def __sub__(self,v):
        v=C(v);return C(self.real-v.real,self.imag-v.imag)
    def __mul__(self,v):
        v=C(v);return C(self.real*v.real-self.imag*v.imag,self.real*v.imag+self.imag*v.real)
    def __truediv__(self,v):
        v=C(v);d=v.real**2+v.imag**2
        return C((self.real*v.real+self.imag*v.imag)/d,(self.imag*v.real-self.real*v.imag)/d)
    __radd__=__add__;__rmul__=__mul__
    __rsub__=lambda s,v:C(v)-s
    __rtruediv__=lambda s,v:C(v)/s
    __neg__=lambda s:C(-s.real,-s.imag)
    __abs__=lambda s:sqrt(s.real**2+s.imag**2)
    def __pow__(self,n):
        assert isinstance(n,int)
        if n<0:return C(1)/self**(-n)
        if n==0:return C(1)
        if n%2:return self*(self**(n-1))
        y=self**(n//2);return y*y
def mid(z):
    return m.mpc(z.real.mid(),z.imag.mid()) if isinstance(z,C) else m.mpc(z.mid(),0)
def lo(x):return x.lo()
def hi(x):return x.hi()
def widen(z,r):
    z=C(z);r=R(r);u=hull(-r,r)
    return C(z.real+u,z.imag+u)
def conj(z):return C(z.real,-z.imag)
