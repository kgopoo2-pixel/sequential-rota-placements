"""Rational envelopes for both proofs. No floating point log, exp, square root or grid inference."""
from fractions import Fraction as F
from math import isqrt
import json
if not __debug__:raise RuntimeError("Enable assertions")
counts={}
def check(group,**relations):
    for k,v in relations.items():
        assert v,(group,k)
    counts[group]=len(relations)
def log_range(t):
    v=(t-1)/(t+1)
    assert F(0)<=v<=F(1,3)
    l=sum(2*v**(2*j+1)/(2*j+1)for j in range(12))
    return (l,l+2*v**25/(25*(1-v*v)))
lo,hi=(3*u+v for u,v in zip(log_range(F(2)),log_range(F(5,4))))
def exp_bounds(t):
    # From log(1+u) <= u and -log(1-u) >= u.
    N=2048
    assert F(0)<t<N
    return (1+t/N)**N, (1-t/N)**(-N)
def above(t):return exp_bounds(t)[1]
def below(t):return exp_bounds(t)[0]
def f(s):return F(s)
def up(s):return above(f(s))
def down(s):return below(f(s))
check('logs',
  left=9<4*lo<4*hi<f('9.215'),cut=18<8*lo<8*hi<f('18.43'),
  ratios=f('9.215')/100<f('.093') and f('9.215')**2/100<f('.85'),
  high_ratios=f('18.43')/10000<f('.00185') and f('18.43')**2/10000<f('.035'),
  normalization=above(F(100,99))<3,entropy=up('4.5')*f('.0102')<1,
  lognine=below(F(3,8)*9-1)>9,derivative=F(3,16)>F(1,9),
  example=down('.75')>2 and up('1')<3)
a=f('.99')
T=f('.11')
c=f('.01')
u=c*f('.022')/a
check('repair',
    step=T==f('.1')+F(1,100),
    current=4*T*T+4*T/100==f('.0528')<f('.053'),
    available=1-f('.1')/100-F(1,10000)>a, ignored=4*T+F(4,100)==f('.48'),
    two=1+F(2,10)*100<=f('.21')*100, erased=F(1,100)+f('.053')*f('.21')/a<f('.022'),
    load=u<f('.015')**2<f('.00023'),fallback=c*c/a<f('.00011'),
    exponent=f('.48')/(a*100)<F(1,2),excess=2*c*f('.48')/a<f('.01'),
    progress=f('.01')+3*(f('.00023')+f('.015')+f('.00011'))<f('.06')<f('.2')-f('.1'))
k=f('1.01')
b=f('.97')
p=f('.0102')
M=f('.011')
A=f('.0101')
check('product',
    bmin=a/k-F(1,100)>b, bmax=k==1+F(1,100),p=F(1,99)<p,
    count=M+F(1,900)<f('.0122'),
    pairs=f('.0122')**2*f('.85')/(2*a)<f('.0001'),
    contradiction=M-f('.0001')>c,weight=c+f('.0001')==A,
    clipping=f('.093')/99<1,
    tilt=F(8,5)*f('1.002')<f('1.7'),
    capacity=f('.2')+A<f('.211'))
check('issued_small',
    marks=M*f('18.5')<1,denominator=M*f('18.5')*k/a<f('.21'),
    injection=1/(b*f('.79'))<2,
    exponent=F(8,5)*(up('1.7')-f('2.7'))*k/99<f('.05'),
    tail=f('1.7')*f('.55')-f('.05')==f('.885'),
    total=k/99+f('.2')+f('.55')+f('.23')<1,
    union=2*k*(1/below(f('.385')*9)+1/(99*f('.23')**2))<1)
r=f('.211')
w=f('.212')
g=f('.96')
h=f('.035')
v=f('.00185')
q=f('1.001')
check('issued_large',
    space=b-r*v>g, condition=M*v/a<f('.000021'),inverse=1/(1-f('.000021'))<q,
    unmarked=q/99<p,all_marks=q*A<p,local=q*r<w,
    multiple=r*r*h/(2*b)<f('.001'),
    score=(k*q+r*h)/g<f('1.1'),
    v0=k*k*f('1.7')*p/g<f('.136')**2,
    vu=r*w*h/g<f('.041')**2,
    combined=f('.177')**2<f('.032'),
    exponent=f('.032')*(up('1.87')-f('2.87'))/f('1.1')**2<f('.10'),
    remainder=2*(k**3*p+r*v*p)/g**2<f('.024'),
    mean=k*p<f('.011'),
    total=f('.011')+w+f('.5')+f('.24')+f('.001')<1,
    union=k/100+f('.024')/f('.24')**2<1)
U=f('.0111')
X=f('.103')
g=f('.95')
q=f('1.002')
V=f('.084')
t=f('1.7')
d=f('1.18')
check('cyclic_all',
    count=F(1,100)+M*f('.093')<U,scaled=f('.093')+M*f('.85')<X,
    space=b-U>g,condition=M*f('.093')/a<f('.0011'),
    inverse=1/(1-f('.0011'))<q,
    unmarked=q/99<p,local=q*r<w,all_marks=q*A<p,
    multiple=M*X/(2*b)<f('.001'),
    score=(k*q+X)/g<d,unmarked_energy=k*k*f('1.7')*p/g<f('.137')**2,
    marked_energy=X*w/g<f('.152')**2,
    combined=(f('.137')+f('.152'))**2<V,
    exponent=V*(above(t*d)-1-t*d)/d**2<f('.27'),
    tail=t*f('.53')-f('.27')==f('.631'),
    remainder=2*(k**3*p+U*p)/g**2<f('.024'),
    total=f('.011')+w+f('.53')+f('.24')+f('.001')<1,
    union=k/below(f('.131')*9)+f('.024')/f('.24')**2<F(4,5))
rows=[]
for n in [1,9999,10000,10001,10200,10201,10202,99999999,10**8,10**8+1,10**18+1]:
    if n<10000:
        rows.append([n,'first moment'])
        continue
    K=isqrt(n-1)+1
    T=isqrt((n-1)//100)+1
    assert (K-1)**2<n<=K*K and 100*(T-1)**2<n<=100*T*T
    for s in sorted({0,T-1}):
        m=n-s
        width,extra=divmod(m,K)
        assert extra*(width+1)+(K-extra)*width==m
        assert (m-1)>=a*n and b*b*n<=width**2<=(width+int(extra>0))**2<=k*k*n
        rows.append([n,T,K,s,width,extra])
print(json.dumps(dict(groups=counts,inequalities=sum(counts.values()),boundary_examples=rows,
      exp_power=2048,endpoint_logs=['9 < log(10^4) < 9.215','18 < log(10^8) < 18.43'],
      cyclic_union_lt='4/5'),sort_keys=True))
