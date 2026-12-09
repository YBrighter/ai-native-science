"""GT02-19 numerical checks (dimensionless hbar=1).
Finite oscillator Ritz spectra and independent coordinate quadrature; radial
SU(1,1) reduction; exact spectral bounds for external geometric shear.
No external data or special nonstandard dependencies.
"""
import numpy as np
import scipy.linalg as la
import scipy.sparse as sp
import scipy.sparse.linalg as sla
from scipy.special import roots_hermite
from scipy.integrate import quad
np.set_printoptions(precision=10)


def operators(n, w=1.):
    a=sp.diags(np.sqrt(np.arange(1,n)),1,shape=(n,n),format='csc')
    x=(a+a.T)/np.sqrt(2*w)
    D=(a.T@a.T-a@a)*.5 # actual dilation i D
    H=sp.diags(w*(np.arange(n)+.5),format='csc')
    return H,x,D


def hermite(n, t):
    # normalized polynomials for weight exp(-t^2), not wavefunctions
    u=np.empty((len(t),n)); u[:,0]=np.pi**(-.25)
    if n>1: u[:,1]=np.sqrt(2)*t*u[:,0]
    for j in range(1,n-1):
        u[:,j+1]=(np.sqrt(2)*t*u[:,j]-np.sqrt(j)*u[:,j-1])/np.sqrt(j+1)
    return u


def two_dim(n, i0, shear, lam=.0, wx=1.,wy=1.):
    hx,x,dx=operators(n,wx); hy,y,dy=operators(n,wy)
    H=sp.kronsum(hy,hx,format='csc') # x major, y minor
    Id=sp.eye(n,format='csc')
    X2=sp.kron(x@x,Id,format='csc'); Y2=sp.kron(Id,y@y,format='csc')
    if lam: H=H+lam*(X2@Y2)
    d=sp.kron(dx,Id,format='csc')+(-1 if shear else 1)*sp.kron(Id,dy,format='csc')
    # D=i*d, D^2=-d^2
    K=H-(d@d)/(2*i0)
    e0,v=sla.eigsh(K,k=1,which='SA',tol=2e-12)
    e0=float(e0[0]); v=v[:,0]
    if v[0]<0: v=-v
    b=d@v; b=b-v*np.dot(v,b)
    def op(z): return K@z-e0*z+v*np.dot(v,z)
    solver=sla.LinearOperator(K.shape,matvec=op,dtype=np.float64)
    sol,info=sla.cg(solver,b,rtol=1e-10,atol=1e-13,maxiter=15000)
    assert info==0,info
    c=1/i0-2*np.dot(b,sol)/i0**2
    assert c>0
    # Independent position quadrature: exact polynomial for norm, nonpolynomial integrand for harmonic mean
    t,wt=roots_hermite(2*n+50); U=hermite(n,t)
    amp=U@v.reshape(n,n)@U.T
    prob=(wt[:,None]*wt[None,:])*amp**2
    assert abs(prob.sum()-1)<3e-12
    I=t[:,None]**2/wx+t[None,:]**2/wy
    lower=np.sum(prob/(i0+I)); mean=np.sum(prob*I); var=np.sum(prob*(I-mean)**2)
    if not shear:
        if abs(c-lower)>3e-7: print('coarse truncation discrepancy',n,c,lower)
    else: assert c>lower+1e-5,(c,lower,n)
    assert c<=1/i0+1e-9
    assert 1/c<=i0+mean+1e-6
    # direct finite momentum bands, independent of perturbative resolvent
    def energy(p):
        M=K+(1j*p/i0)*d+sp.eye(n*n,format='csc')*(p*p/(2*i0))
        # use actual complex Hermitian eigensolve
        return float(sla.eigsh(M,k=1,which='SA',v0=v.astype(complex),tol=2e-12)[0][0])
    # Avoid ARPACK nondeterminism/slow complex solve for many repeats: use 2 checks only in main.
    return dict(e=e0,c=c,harm=lower,defect=c-lower,mean=mean,var=var,energy=energy)


def two_coordinates(n, J, lam=.15, wx=.8, wy=1.3):
    hx,x,dx=operators(n,wx); hy,y,dy=operators(n,wy)
    H=sp.kronsum(hy,hx,format='csc'); Id=sp.eye(n,format='csc')
    X2=sp.kron(x@x,Id,format='csc'); Y2=sp.kron(Id,y@y,format='csc')
    H=H+lam*X2@Y2
    ds=[sp.kron(dx,Id,format='csc'),sp.kron(Id,dy,format='csc')]
    Ji=la.inv(J); K=H.copy()
    for a in range(2):
        for b in range(2): K=K-Ji[a,b]*(ds[a]@ds[b])/2
    e,U=sla.eigsh(K,k=1,which='SA',tol=2e-12); e=float(e[0]); v=U[:,0]
    def op(z):return K@z-e*z+v*np.dot(v,z)
    solver=sla.LinearOperator(K.shape,matvec=op,dtype=np.float64)
    Bs=np.stack([d@v-v*np.dot(v,d@v) for d in ds],axis=1)
    us=[]
    for b in Bs.T:
        u,info=sla.cg(solver,b,rtol=1e-10,atol=1e-13,maxiter=15000); assert info==0
        us.append(u)
    Pi=Bs.T@np.stack(us,axis=1); Pi=(Pi+Pi.T)/2
    C=Ji-2*Ji@Pi@Ji
    t,wt=roots_hermite(2*n+50); U=hermite(n,t)
    amp=U@v.reshape(n,n)@U.T
    prob=(wt[:,None]*wt[None,:])*amp**2; assert abs(prob.sum()-1)<3e-12
    X=J[0,0]+t[:,None]**2/wx; Y=J[1,1]+t[None,:]**2/wy; z=J[0,1]; det=X*Y-z*z
    Ginv=np.array([[np.sum(prob*Y/det),np.sum(prob*(-z)/det)],[np.sum(prob*(-z)/det),np.sum(prob*X/det)]])
    ev=la.eigvalsh(C-Ginv)
    if z==0:
        if n>=100: assert la.norm(C-Ginv)<1e-7
        else: print("coarse diagonal difference",n,la.norm(C-Ginv),flush=True)
    else: assert ev[0]>1e-5,ev
    assert la.eigvalsh(Ji-C)[0]>-1e-7
    return C,Ginv,ev


def radial(n, N, i0):
    # I0 = N*i0. O(N) singlet of N harmonic internal coordinates.
    q=np.arange(n); b=np.sqrt((q[:-1]+1)*(q[:-1]+N/2))
    I=np.diag(2*q+N/2)+np.diag(b,1)+np.diag(b,-1)
    d=np.diag(b,-1)-np.diag(b,1) # D=i*d
    Hbare=np.diag(2*q+N/2.)
    M=Hbare-(d@d)/(2*N*i0)
    e,U=la.eigh(M); v=U[:,0]
    bproj=U[:,1:].T@(d@v)
    c=1/(N*i0)-2*np.sum(bproj**2/(e[1:]-e[0]))/(N*i0)**2
    c2=v@la.solve(I+N*i0*np.eye(n),v,assume_a='pos')
    assert abs(c/c2-1)<1e-8,(N,n,c,c2)
    mean=v@I@v
    var=np.linalg.norm(I@v-mean*v)**2
    exact=1/c
    assert exact>=N*i0-1e-10
    assert exact<=N*i0+mean+1e-7
    assert N*i0+mean-exact<=var/(N*i0)+1e-7
    assert e[0]-N/2<=1/(4*i0)+1e-9
    return exact/N,(N*i0+mean)/N,e[0]-N/2,var


def gapless_external():
    # continuous harmonic dimer frequency population n(nu) = nu**s in (0,1).
    # For 1D internal oscillator, Q=x^2/2, I=1/(2 nu), transition frequency 2 nu.
    # Delta=I_total Omega^2-K; use both direct response and rescaled integral.
    from math import pi, sin
    for s in (.25,.7,1.4):
        I=1/(2*s)
        for w in (.1,.01,.001,.0001):
            # Integrate deficit via substitution x=2nu/w to isolate the small-nu contribution
            a=w/2
            # compactified variable x=t/(1-t)
            f=lambda t: t**(s-1)*(1-t)**(1-s)/((1-t)**2+t*t)
            # simpler independent integral over log frequency (no endpoint cancellation)
            # deficit / w^2 = 1/2*a^s * integral x^{s-1}/(1+x^2) dx
            integ=quad(lambda x:x**(s-1)/(1+x*x),0,1,epsabs=2e-11)[0]+quad(lambda y:y**(1-s)/(1+y*y),a,1,epsabs=2e-11)[0]
            deficit=.5*a**s*integ
            direct=quad(lambda y:.5*np.exp(s*y)*(w*w/(4*np.exp(2*y)+w*w)),-max(150/s,100),0,epsabs=1e-13,epsrel=1e-10,limit=400)[0]
            assert abs(direct/deficit-1)<1e-7
            assert 0<deficit<I
            coeff=deficit/w**s
            asym=np.pi/(2**(s+2)*np.sin(np.pi*s/2))
            if w==.0001: assert abs(coeff/asym-1)<.01
            print(f'C soft-frequency distribution s={s:.2f} Omega={w:.4g}: I={I:.9g}, (I-K/Omega^2)/Omega^s={coeff:.9g}, asymptote={asym:.9g}')
    # divergent moment case with finite number and mass density
    for s in (-.7,-.2):
        asym=np.pi/(-2**(s+2)*np.sin(np.pi*s/2))
        for w in (.01,.0001):
            a=w/2
            # K / w^(2+s) -> 2^(-s-1) integral x^{s+1}/(1+x^2) dx
            integ=quad(lambda x:x**(s+1)/(1+x*x),0,1,epsabs=1e-11)[0]+quad(lambda y:y**(-s-1)/(1+y*y),a,1,epsabs=1e-11)[0]
            coeff=.5*2**(-s)*integ
            assert coeff<asym
            print(f'C divergent moment s={s:.2f} Omega={w:.4g}: K/Omega^(2+s)={coeff:.9g}, asymptote={asym:.9g}')


def main():
    print('A: fully quantized scale and shear; resolvent vs quadrature')
    for lam,wx,wy in ((0.,1.,1.),(.15,.8,1.3)):
        for shear in (False,True):
            small=two_dim(64,.9,shear,lam,wx,wy)
            large=two_dim(80,.9,shear,lam,wx,wy)
            for k in ('e','c','harm'):
                assert abs(small[k]-large[k])<2e-5,(k,small[k],large[k])
            if not shear: assert abs(large['c']-large['harm'])<3e-7
            print('A',f'lam={lam} shear={shear}',{k:float(large[k]) for k in ('e','c','harm','defect','mean','var')},'Ieff=',1/large['c'])
            if lam==.15:
                p=.025
                e1=large['energy'](p); e2=large['energy'](p/2)
                c1=2*(e1-large['e'])/p**2; c2=2*(e2-large['e'])/(p/2)**2
                extr=(4*c2-c1)/3
                assert abs(extr-large['c'])<5e-7,(extr,large['c'])
                print('A direct momentum dispersion:',c1,c2,extr)
    print('A2: two independent coordinate deformations with bare kinetic mixing')
    for cross in (0.,.42):
        J=np.array([[.9,cross],[cross,1.2]])
        aa=two_coordinates(100,J); bb=two_coordinates(120,J)
        assert np.max(np.abs(aa[0]-bb[0]))<2e-7
        print('A2 cross=',cross,'C=',bb[0].tolist(),'pointwise inverse mean=',bb[1].tolist(),'defect eigenvalues=',bb[2].tolist())
    print('B: exact radial sector, common coordinate with N matter modes')
    for N in (1,2,4,16,64,256,1024,4096):
        a=np.array(radial(64,N,.9)); b=np.array(radial(100,N,.9))
        assert np.max(np.abs(a-b)/(1+np.abs(b)))<1e-7
        print(f'B N={N:4d}, Ieff/N={b[0]:.10f}, arithmetic/N={b[1]:.10f}, energy excess={b[2]:.10f}, Var(I)={b[3]:.8g}')
    gapless_external()
    print('All final checks passed.')

if __name__=='__main__': main()
