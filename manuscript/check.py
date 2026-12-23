"""Exact algebra for the fourth partial quotient. Run with Python 3 and SymPy."""
import sympy as sp

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

m, j, y, w = sp.symbols('m j y w')
s = m*(m+1)
P = sp.summation(sp.expand((4*j+1-j*y)*((j+1)*(j-2)-j*j*y)), (j,0,m))
F = sp.expand(4*(P+y+y**2))
assert sp.expand(F - ((s**2+4)*y**2-(5*s**2-4*s-4)*y+4*(m+1)*(m+2)*(m*m-2*m-1))) == 0

def cf(*values):
    tail = values[-1]
    for digit in reversed(values[:-1]):
        tail = digit + 1/tail
    return sp.cancel(tail)

E = cf(4,3*m/4,3,w)
D = (9*m+4)*w+3*m
assert sp.cancel(sp.diff(E,w)+16/D**2)==0
H = sp.cancel(35**2*D**2*F.subs(y,E)/8)
rows = [
    [194,653633,16055337,21789398,7625288],
    [-16,653056,16271648,22105200,7740512],
    [-226,652409,16489397,22423270,7856600],
]
for c,row in enumerate(rows,128):
    h = sp.Poly(H.subs(w,(6*m+c)/35),m)
    assert h.all_coeffs()==row
    if c==129:
        assert h.eval(40736)>0>h.eval(40876)
        assert [a for a in range(0,140,4) if (6*a+c)%35==0]==[136]
print("Q polynomial, endpoints and threshold verified")

G = sp.expand(sp.summation((2*j-1)**3,(j,1,m+1))-y**3+
              sp.summation(sp.expand(((j-1)*(2-y))**3),(j,2,m+1)))
assert sp.expand(sp.diff(G,y)+3*(s/2)**2*(y-2)**2+3*y**2)==0
for j0 in (387,388):
    i = sp.Rational(j0,404)
    Y = cf(4,3*m/4,3,4,1,(9*m-92)/404+i)
    B = 27*m*m+(720+1212*i)*m+289+505*i
    assert sp.cancel(B*Y-(108*m*m+(2916+4848*i)*m+2101+3636*i))==0
    a = sp.Poly(sp.cancel(4*B**3*G.subs(y,Y)),m).all_coeffs()
    assert len(a)==7 and a[:2]==[[-5103,-346543866],[3078,-345946536]][j0-387]
    assert -6*10**10<a[2]<0 and all(-5*10**12<x<0 for x in a[3:])
R = (2*m+1)*(m+1)/(1+s/2)
assert sp.cancel(1/(R-4)-m/2-2-7/(m-3))==0
print("L endpoint bounds and R identity verified")

t = -m-1
L = cf(4,3*m/4,3,4,1,w)
assert sp.cancel(E.subs({m:t,w:-w})-cf(3,1,3*m/4-1,2,2,2,(w-7)/16))==0
assert sp.cancel(L.subs({m:t,w:-w})-cf(3,1,3*m/4-1,2,3,2,w-sp.Rational(5,4)))==0
assert sp.cancel(R.subs(m,t)-cf(3,1,m/2-3,1,1,(m-10)/28))==0
assert sp.expand(G.subs(m,t)-G+(2*m+1)**3)==0
assert sp.expand(G-((2*m+1)*(m+1)-(1+s/2)*y)**2+y*F/4)==0
print("Even and odd polynomial and tail identities verified")

for n in range(1,31):
    M = 10**(4*n+2)
    q = (6*M+128)//35
    assert (6*M+134)//35-q == (n%3==2)
    assert (M-3)//7-(M//7-1) == (n%3==2)
    assert (9*M-92)%404==0
    assert H.subs({m:M,w:q})>0>H.subs({m:M,w:q+1})
    a = (6*M-368)//560
    assert H.subs({m:-M-1,w:-16*a-7})<0<H.subs({m:-M-1,w:-16*(a+1)-7})
    for T,tail,shift in [(M,(9*M+295)//404,0),(-M-1,(9*M-792)//404,sp.Rational(5,4))]:
        test = G.subs(m,T)
        signs = [test.subs(y,L.subs({m:T,w:(tail+h+shift)*(1 if T>0 else -1)})) for h in range(2)]
        assert min(signs)<0<max(signs)
print("Exact integer checks passed for n = 1 through 30")
