"""1D illustration of integrated order-g^2 vacuum emission kernel; no claim of all-order decay."""
import numpy as np
from scipy.integrate import quad
M,q,Pmax=1.,1.,8.
def E(p): return np.hypot(M,p)
def v(p): return p/E(p)
def d(p,w): return E(p)-E(p-q)-w
def root(w): return q/2+w/2*np.sqrt(1+4*M*M/(q*q-w*w))
def coeff(T,w):
    fun=lambda p:T*np.sinc(T*d(p,w)/(2*np.pi))**2/(2*Pmax)
    pts=[root(w)] if 0<=w<q and abs(root(w))<Pmax else None
    res,err=quad(fun,-Pmax,Pmax,epsabs=1e-8,epsrel=1e-7,limit=5000,points=pts)
    return res,err
print('M=1, q=1, incoming uniform momentum density on [-8,8]; coefficients are transition probability / (g^2 T) at order g^2')
for w in [.8,.95,1.,1.05]:
    pstar=root(w) if w<q else np.inf
    asym=np.pi/Pmax/(v(pstar)-v(pstar-q)) if abs(pstar)<Pmax else 0.
    if abs(pstar)<Pmax: assert abs(d(pstar,w))<1e-12
    print(f'omega={w:.2f}, pstar={pstar:.9g}, rate_limit={asym:.9g}, numerical rates [T=100,400,1600,6400]')
    for T in [100,400,1600,6400]:
        r,err=coeff(T,w); print(f'  {T:4d}: {r:.9g}, quadrature err {err:.2g}')
