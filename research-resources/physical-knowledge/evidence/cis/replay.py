"""CIS-FINAL independent finite-matrix cross checks, not 3D continuum certification.
Run: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python replay.py
"""
import json, math, pathlib
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import eigsh
from scipy.linalg import eigh
from numpy.polynomial.legendre import leggauss
OUT=pathlib.Path(__file__).resolve().parent

def spatial(n, plateau, edge, U, dx=1.):
    # Three moving distinguishable particles; one-dimensional periodic lattice.
    # A hop moves both relative coordinates, B and C each move one.
    S=sp.csr_matrix((np.ones(n),(np.arange(n),(np.arange(n)+1)%n)),shape=(n,n))
    I=sp.eye(n,format='csr'); I2=sp.eye(n*n,format='csr')
    shifts=[sp.kron(S,I,format='csr'),sp.kron(I,S,format='csr'),sp.kron(S,S,format='csr')]
    T=sum((2*I2-P-P.T)/(2*dx*dx) for P in shifts).tocsr()
    d=np.minimum(np.arange(n),n-np.arange(n))*dx
    shape=np.where(d<=plateau,1.,np.where(d<edge,(edge-d)/(edge-plateau),0.))
    f=np.repeat(shape,n); h=np.tile(shape,n)
    F=sp.diags(f,format='csr'); G=sp.diags(h,format='csr'); K=T+U*(F+G)
    return T,F,G,K

def father(F,G,K,gaps,a,c):
    # g_j^2=a_j*Delta_j. Common low state, two high states per gap.
    n=K.shape[0]; I=sp.eye(n,format='csr'); zero=sp.csr_matrix((n,n),dtype=complex)
    m=1+2*len(gaps); blocks=[[zero for _ in range(m)] for _ in range(m)]
    blocks[0][0]=K
    for j,(D,b,z) in enumerate(zip(gaps,a,c)):
        g=math.sqrt(b*D); B=[g*(F+z*G),g*math.sqrt(1-abs(z)**2)*G]
        for k, X in enumerate(B):
            i=1+2*j+k; blocks[i][i]=K+D*I; blocks[i][0]=-X; blocks[0][i]=-X.conjugate().T
    return sp.bmat(blocks,format='csr')

def dense_low_propagator(H,n):
    e,v=eigh(H.toarray() if sp.issparse(H) else H)
    V=v[:n,:]
    return lambda t:(V*np.exp(-1j*t*e)[None,:])@V.conj().T,e

def norm(A): return float(np.linalg.norm(A,2))

results={}
# Exact analytical 3D certificate: only evaluation of explicit constants.
a=1.; U=1.5; dl=.01; dh=100.; c=.8; L=8.; eta=.1
Etrial=2*math.pi**2/L**2+2*U+dh/2-math.sqrt(dh**2/4+2*a*dh*(1+c))
margin=U-a/(1-eta)-math.sqrt(a*dl)
static_trial=2*math.pi**2/L**2+2*U-4*a-2*a*c
assert Etrial<0 and margin>0
results['analytic_constants']={'a_each':a,'U':U,'Delta_low':dl,'Delta_high':dh,'c':c,'L':L,'eta':eta,'no_binding_margin':margin,'3D_full_high_trial_upper':Etrial,'3D_bare_static_trial_upper_both':static_trial,'one_edge_negative_bound_h':math.sqrt(a*(dl+dh))-U}
# Finite lattice: both parent Hamiltonians computed with all 5 internal channels.
T,F,G,K=spatial(25,8,10,U)
n=K.shape[0]
Hlo=father(F,G,K,[dl,dh],[a,a],[c,0]); Hhi=father(F,G,K,[dl,dh],[a,a],[0,c]);
Es=[]; residuals=[]
for H in (Hlo,Hhi):
    E,V=eigsh(H,k=1,which='SA',tol=1e-10,v0=np.ones(H.shape[0])); e=float(E[0]); v=V[:,0]; Es.append(e); residuals.append(float(np.linalg.norm(H@v-e*v)))
assert Es[0]>-1e-9 and Es[1]<0
bare1=K-a*(F@F+G@G+2*c*F@G)-a*(F@F+G@G)
bare2=K-a*(F@F+G@G)-a*(F@F+G@G+2*c*F@G)
assert norm((bare1-bare2).toarray())<1e-12
results['finite_lattice_binding']={'dimension':int(Hlo.shape[0]),'spatial_dimension':n,'energies_low_high':Es,'residuals':residuals,'bare_static_difference_norm':norm((bare1-bare2).toarray()),'warning':'1D relative periodic finite lattice, not a 3D continuum binding proof'}
# Complex spectrum, genuine full matrix projected resolvent and unitary.
T,F,G,K=spatial(5,0,2,.9); n=K.shape[0]; F=F.toarray(); G=G.toarray(); K=K.toarray()
gaps=np.array([.7,2.3]); a=np.array([.22,.35]); g2=a*gaps
c=np.array([.55+.18j,.20-.26j]); d=np.array([.2-.11j,.45+.07j]); dc=c-d
Hc=father(sp.csr_matrix(F),sp.csr_matrix(G),sp.csr_matrix(K),gaps,a,c).toarray(); Hd=father(sp.csr_matrix(F),sp.csr_matrix(G),sp.csr_matrix(K),gaps,a,d).toarray()
Uc,ec=dense_low_propagator(Hc,n); Ud,ed=dense_low_propagator(Hd,n); ek,vk=eigh(K)
free=lambda t:(vk*np.exp(-1j*t*ek)[None,:])@vk.T

def dM(t):
    x=np.sum(g2*dc*np.exp(-1j*gaps*t)); y=np.sum(g2*dc.conj()*np.exp(-1j*gaps*t)); W=free(t)
    return x*(F@W@G)+y*(G@W@F)

def sigma(z,E):
    return sum(g*(F@R@F+G@R@G+q*(F@R@G)+q.conjugate()*(G@R@F)) for D,g,q in zip(gaps,g2,z) for R in [np.linalg.inv(K+(D-E)*np.eye(n))])
E=min(ec[0],ed[0],0)-.8
Sc=K-E*np.eye(n)-sigma(c,E); Sd=K-E*np.eye(n)-sigma(d,E)
Gc=np.linalg.inv(Hc-E*np.eye(Hc.shape[0]))[:n,:n]; Gd=np.linalg.inv(Hd-E*np.eye(Hd.shape[0]))[:n,:n]
res_identity=norm(Gc-Gd-Gd@(sigma(c,E)-sigma(d,E))@Gc)
schur_err=max(norm(Gc-np.linalg.inv(Sc)),norm(Gd-np.linalg.inv(Sd)))
# A directly integrable (triangle) upper bound, no quadrature certification needed.
epsilon_bound=float(2*np.sum(g2*np.abs(dc)/(gaps-E)))
assert norm(sigma(c,E)-sigma(d,E))<=epsilon_bound+1e-10
assert res_identity<1e-10 and schur_err<1e-10
results['finite_complex_resolvent']={'E':float(E),'E_c':float(ec[0]),'E_d':float(ed[0]),'schur_error':schur_err,'difference_identity_error':res_identity,'sigma_difference_norm':norm(sigma(c,E)-sigma(d,E)),'simple_integral_upper_bound':epsilon_bound}
# Double convolution identity. Compare exact full unitary block to independent quadrature.
x,w=leggauss(20); time=2.2; Q=np.zeros((n,n),complex); B=0.
for xi,wi in zip(x,w):
    tau=(xi+1)*time/2; wt=wi*time/2; lim=time-tau
    M=dM(tau)
    ell_plus=np.sum(g2*dc*np.exp(-1j*gaps*tau)); ell_minus=np.sum(g2*dc.conj()*np.exp(-1j*gaps*tau)); B+=wt*lim*(abs(ell_plus)+abs(ell_minus))
    for xj,wj in zip(x,w):
        s=(xj+1)*lim/2; ws=wj*lim/2
        Q+=wt*ws*(Ud(time-tau-s)@M@Uc(s))
err=norm(Uc(time)-Ud(time)+Q); actual=norm(Uc(time)-Ud(time))
assert err<1e-10 and actual<=B+1e-9
results['finite_complex_time']={'t':time,'convolution_residual':err,'full_projected_unitary_difference_norm':actual,'integral_upper_bound_quadrature':float(B),'quadrature_order':20}
# Exact binomial analytic bounds, not simulation of n-channel scattering.
rows=[]
for k in [4,8,16,32,64]:
    d0=1.; W=1.; A=.08; delta=.2; h=W/k
    # integral e^{-d0 t} (1-e^{-h t})^k / 2^k, times A delta
    logI=math.log(A*delta)-k*math.log(2)-math.log(h)+math.lgamma(d0/h)+math.lgamma(k+1)-math.lgamma(d0/h+k+1)
    I=math.exp(logI); tmax=1.; alpha=math.pi*.7
    rows.append({'n':k,'TV':A*delta,'bound_ground_gap_difference':2*I,'bound_low_unitary_t_le_1':A*delta*tmax*tmax*min(1.,W*tmax/(2*k))**k,'bound_low_unitary_t_le_0p7_pi_n':A*delta*(alpha*k/W)**2*math.sin(alpha/2)**k,'high_probe_probability_difference_at_pi_n':delta**2})
results['alternating_exact_bounds']=rows
with open(OUT/'results.json','w') as f: json.dump(results,f,indent=2,ensure_ascii=False)
print(json.dumps(results,indent=2,ensure_ascii=False)); print('ALL ASSERTIONS PASSED')
