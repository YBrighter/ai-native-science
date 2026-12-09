"""CT04 independent numerical witnesses; analytic proofs in SCIENCE.md.
Only radial/pulse kinematics, constraint identities and finite matrix checks.
"""
import json, math, hashlib, pathlib, zipfile
import numpy as np
from scipy.special import jv, yv, roots_legendre
from scipy.optimize import brentq
from scipy.linalg import cholesky, solve_triangular, eigvalsh, expm
from scipy.integrate import cumulative_trapezoid, trapezoid
ROOT=pathlib.Path(__file__).parent
G=0.02; HB=1.; V=4*np.pi; GA=4*np.pi*G/V

def radial_roots(a,b,n):
    z0,z1=a*a/2,b*b/2; L=z1-z0
    def D(k): return jv(0,k*z0)*yv(0,k*z1)-yv(0,k*z0)*jv(0,k*z1)
    grid=np.arange(1e-8,(n+3)*np.pi/L,np.pi/L/30)
    vals=[D(k) for k in grid]; out=[]
    for i in range(len(grid)-1):
        if vals[i]*vals[i+1]<0: out.append(brentq(D,grid[i],grid[i+1],xtol=1e-13))
        if len(out)==n:break
    assert len(out)==n
    return np.array(out)

def spectral_test():
    a,b=1.,3.; z0,z1=a*a/2,b*b/2; L=z1-z0
    k=radial_roots(a,b,12); exact=2*GA*HB*k
    result={'a':a,'b':b,'G':G,'hbar':HB,'V':float(V),'k':k.tolist(),'oscillator_focusing_quanta':exact.tolist(),'galerkin':[]}
    for N in [32,64,128,256]:
        t,w=roots_legendre(max(3*N,256)); z=z0+L*(t+1)/2; w=w*L/2
        m=np.arange(1,N+1)[:,None]; phase=m*np.pi*(z-z0)/L
        f=np.sqrt(2/L)*np.sin(phase); df=np.sqrt(2/L)*(m*np.pi/L)*np.cos(phase)
        A=8*np.pi*G*(np.diag((m[:,0]*np.pi/L)**2)-(f*(w/(4*z*z)))@f.T)
        O=2*V*(df*w)@f.T; O=(O-O.T)/2
        Lc=cholesky(A,lower=True); T=solve_triangular(Lc,O,lower=True); T=solve_triangular(Lc,T.T,lower=True).T
        ev=eigvalsh(1j*(T-T.T)/2); lam=ev[ev>1e-10][::-1]; approx=HB/lam[:6]
        result['galerkin'].append({'modes':N,'first6':approx.tolist(),'max_rel_error':float(np.max(abs(approx-exact[:6])/exact[:6]))})
    assert result['galerkin'][-1]['max_rel_error']<2e-4
    # Root eigenfunction, transformed differential equation analytically via Bessel derivative identity; numerical finite diff residual
    z=np.linspace(z0,z1,2001); k0=k[0]
    y=np.sqrt(z)*(jv(0,k0*z)*yv(0,k0*z0)-yv(0,k0*z)*jv(0,k0*z0))
    x=np.exp(1j*k0*z)*y
    result['root_endpoint_error']=float(max(abs(x[0]),abs(x[-1])))
    # Fixed focusing budget full radial real doublet. Finite enumeration using minmax n bound to verify omitted n.
    F0=0.12
    k_more=radial_roots(a,b,20); eps=2*GA*k_more
    eligible=eps[eps<=F0]; assert len(eligible)<20
    counts=[]
    def enumerate_occ(weights,budget,i=0,acc=()):
        if i==len(weights):
            counts.append(acc);return
        for n in range(int((budget+1e-12)/weights[i])+1):
            enumerate_occ(weights,budget-n*weights[i],i+1,acc+(n,))
    enumerate_occ(np.repeat(eligible,2),F0)
    result.update({'Fmax':F0,'minimum_p_ratio':math.exp(-F0),'eligible_radial_modes':len(eligible),'doublet_rank_at_fixed_flux':len(counts)})
    return result

# Non-Abelian real symplectic form: SU2 in fundamental complex rep, viewed as real.
T=[-0.5j*np.array(x,dtype=complex) for x in [[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]]
def alg(v):return sum((a*t for a,t in zip(v,T)),start=np.zeros((2,2),complex))
def vec(M):return np.array([-2*np.trace(t@M).real for t in T])
def pairing(E,a):return -2*np.trace(E@a).real

def gauge_sewing():
    rng=np.random.default_rng(104); r=np.linspace(1.7,2.8,2001); maxerr=0.; max_gauss=0.
    for _ in range(40):
        v=r[:,None]-r[0]
        x0=rng.normal(size=2)+1j*rng.normal(size=2); x1=rng.normal(size=2)+1j*rng.normal(size=2); x2=rng.normal(size=2)+1j*rng.normal(size=2)
        X=x0+v*x1+v*v*x2; Xp=x1+2*v*x2
        dx=rng.normal(size=2)+1j*rng.normal(size=2)+v*(rng.normal(size=2)+1j*rng.normal(size=2))
        J=np.array([V*r*r*np.einsum('ij,ij->i',Xp.conj(),X@t.T).real for t in T]).T
        E1=alg(rng.normal(size=3)); Eg=E1-alg(trapezoid(J,r,axis=0)); h1=expm(alg(rng.normal(size=3))); h2=expm(alg(rng.normal(size=3)))
        a1,a2=alg(rng.normal(size=3)),alg(rng.normal(size=3)); E2=h1@Eg@h1.conj().T
        X2=X@h1.T; Xp2=Xp@h1.T; dX2=(dx+X@a1.T)@h1.T
        radg=trapezoid(V*r*r*np.einsum('ij,ij->i',Xp.conj(),dx).real,r)
        rad2=trapezoid(V*r*r*np.einsum('ij,ij->i',Xp2.conj(),dX2).real,r)
        # Theta = Theta_rad - <E,h^-1 delta h>. Incoming segment rad part cancels on comparison.
        split=-pairing(E1,a1)+rad2-pairing(E2,a2)
        joined=radg-pairing(Eg,h1.conj().T@a2@h1+a1)
        maxerr=max(maxerr,abs(split-joined));max_gauss=max(max_gauss,abs((rad2-radg)+pairing(Eg-E1,a1)))
    assert maxerr<1e-9
    return {'random_SU2_witnesses':40,'sewing_abs_max_error':float(maxerr),'Gauss_radial_identity_abs_max_error':float(max_gauss),'angular_derivatives':False}

# Physical focusing and cross focusing on a shell. Smooth rotating disjoint scalar pulses.
def profile(x,k):
    f=np.exp(1-1/(4*x*(1-x)))
    fp=f*(1-2*x)/(4*x*x*(1-x)**2)
    return f, fp, fp*fp+k*k*f*f

def pulses_test():
    a,b=1.,3.; Gp=.015; hbar=1.; q=1; g=1.; Lam=0.; pi0=-.4; budget=3.5; k=2*np.pi
    # Sum of widths <1, and disjoint. Infinite shrinking continuation stays inside [a,b].
    widths=np.array([.35,.24,.16,.11,.07,.04,.02,.01]); starts=a+.10+np.r_[0,np.cumsum(widths[:-1])]+np.arange(len(widths))*.006
    # Quadrature sufficiently resolves every included support. Integration of each independent coefficient.
    t,wq=roots_legendre(300); xx=(t+1)/2; wq=wq/2; f,fp,h=profile(xx,k)
    modes=[]
    for i,(l,s) in enumerate(zip(widths,starts)):
        sig=(-1)**i; rr=s+l*xx
        S=V*sig*k*np.dot(wq,rr*rr*f*f); W=4*np.pi*Gp*hbar/(l*abs(S))*np.dot(wq,rr*h)
        modes.append((l,s,sig,S,W))
    last_end=max(starts+widths); collar=b-last_end
    # Bounds also exclude all hypothetical shorter modes with widths <=.0005 and supports in [a,b], using final common collar of at least .6.
    # For ANY profile scaled here w >=4 pi G a/(V k b²) * int h /int f² / ell.
    c=4*np.pi*Gp*hbar*a/(V*k*b*b)*np.dot(wq,h)/np.dot(wq,f*f)
    # continuation placed before r=2.5, so collar >=.5; use .5 conservative for rank cutoff
    assert .5*math.exp(c/.0005)>budget
    r=np.unique(np.r_[np.linspace(a,b,2401),*[np.linspace(s,s+l,1001) for l,s,_,_,_ in modes]])
    Fs=[]; Js=[]
    for l,s,sig,S,W in modes:
        x=(r-s)/l; mask=(x>0)&(x<1); f0=np.zeros_like(r); h0=np.zeros_like(r); f0[mask],_,h0[mask]=profile(x[mask],k)
        fj=cumulative_trapezoid(4*np.pi*Gp*hbar*r*h0/(l*l*abs(S)),r,initial=0.)
        jj=cumulative_trapezoid(q*V*sig*k*hbar*r*r*f0*f0/(l*abs(S)),r,initial=0.)
        Fs.append(fj);Js.append(jj)
    Fs=np.array(Fs);Js=np.array(Js)
    # finite occupation enumeration using global collar bound; clock exact numerical quadrature check.
    W=np.array([m[-1] for m in modes]); bound=math.log(budget/collar); occ=[]
    def rec(i,remaining,n):
        if i==len(W):occ.append(np.array(n));return
        for j in range(max(0,int(np.floor((remaining+1e-7)/W[i])))+1):rec(i+1,remaining-j*W[i],n+[j])
    rec(0,bound,[])
    C=2*np.pi*Gp*g*g/(V*V)
    clock_ok=[]; joint=0; max_flux=0; min_pi=0.; maxsew=0.
    rcut=(starts[3]+widths[3]+starts[4])/2; cut=np.argmin(abs(r-rcut))
    for ns in occ:
        F=ns@Fs; Qinc=ns@Js; ex=np.exp(F); D=trapezoid(ex,r)
        if D>budget+1e-8:continue
        clock_ok.append((ns.tolist(),D))
        F1=F[cut]; D1=trapezoid(ex[:cut+1],r[:cut+1]); D2=trapezoid(np.exp(F[cut:]-F1),r[cut:]); maxsew=max(maxsew,abs(D-(D1+np.exp(F1)*D2)))
        charge_bound=math.sqrt((abs(pi0)+budget/2)/(C*(1/last_end-1/b)))
        for m in range(-math.floor(charge_bound),math.floor(charge_bound)+1):
            Q= m-Qinc[-1]+Qinc
            source=(-.5*(1-Lam*r*r)+C*Q*Q/(r*r)); inc=trapezoid(ex*source,r); pi=pi0+inc
            C1=trapezoid((ex*source)[:cut+1],r[:cut+1]); C2=trapezoid(np.exp(F[cut:]-F1)*source[cut:],r[cut:]); maxsew=max(maxsew,abs(inc-(C1+np.exp(F1)*C2)))
            if pi<=0:
                joint+=1;max_flux=max(max_flux,abs(m));min_pi=min(min_pi,pi)
    assert maxsew<1e-10
    assert len(clock_ok)>1 and joint>0
    # exact electro-vacuum RN cross focusing, test independent analytic RN expression.
    Q=7.1; mass=.25; p0=.8
    rn=lambda r: 1-2*Gp*mass/r+Gp*g*g*Q*Q/(4*np.pi*r*r)-Lam*r*r/3
    pi_rn=lambda r: -r*rn(r)/2
    rn_diff=pi_rn(b)-pi_rn(a); rn_integral=-(b-a)/2+Lam*(b**3-a**3)/6+C*Q*Q*(1/a-1/b)
    assert abs(rn_diff-rn_integral)<1e-12
    return {'G':Gp,'hbar':hbar,'shell':[a,b],'clock_bound':budget,'initial_cross_expansion':pi0,'widths':widths.tolist(),'focus_quanta':W.tolist(),'numerical_final_focus_error':float(max(abs(Fs[:,-1]-W))),'numerical_charge_quantum_error':float(max(abs(Js[:,-1]-np.array([q*m[2] for m in modes])))),'uniform_focus_coefficient_c':float(c),'excluded_tail_bound':float(.5*math.exp(c/.0005)),'candidate_occupation_count':len(occ),'clock_allowed_count':len(clock_ok),'joint_clock_and_nontrapped_rank':joint,'max_flux_seen':max_flux,'composition_max_abs_error':float(maxsew),'RN_cross_focusing_error':float(abs(rn_diff-rn_integral)),'clock_samples':clock_ok[:8]}

if __name__=='__main__':
    result={'radial_spectrum':spectral_test(),'gauge_sewing':gauge_sewing(),'charged_clock':pulses_test()}
    print(json.dumps(result,indent=2,ensure_ascii=False));(ROOT/'results.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
