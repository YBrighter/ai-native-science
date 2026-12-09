"""Independent checks: direct finite-potential roots, limiting energy-budget rate,
integer all-transition graph Taylor expansion, and complex-flux counterexample.
No import of LEQ's code. Stored finite precision potential values are inputs only.
"""
from pathlib import Path
import math, json, itertools, collections
import numpy as np
import networkx as nx
import mpmath as mp
from scipy.linalg import expm
from scipy.integrate import quad
P=Path(__file__).parent; mp.mp.dps=100

def transfer(v,h,z,u,du):
    k=mp.sqrt(v-z); c=mp.cosh(k*h); s=mp.sinh(k*h)
    return c*u+s/k*du,k*s*u+c*du

def ratio(v,p,z):
    u,du=(mp.mpf(1),mp.mpf(0)) if p==0 else (mp.mpf(0),mp.mpf(1))
    h=mp.mpf(2)/len(v)
    for V in v: u,du=transfer(V,h,z,u,du)
    return u/du

def kr(v,p,n,e):
    # exact matching angle, independent equation from the archived root solver
    def f(k): return k*(1-2*e)+mp.atan(e*k*ratio(v,p,(e*k)**2))-n*mp.pi
    return mp.findroot(f,(n*mp.pi,n*mp.pi/(1-2*e)),tol=mp.mpf('1e-90'))

def eigen_norm_difference(v,p,k,e,n):
    # true half-interval eigenfunction normalized from independently propagated
    # (u,u') on each layer. Choose exterior sin(k(1-y)) sign to match sin(n*pi*y).
    v=list(map(float,v)); k=float(k); e=float(e); h=2/len(v)
    state=[(1.,0.) if p==0 else (0.,1.)]
    for V in v:
        q=math.sqrt(V-(e*k)**2); u,du=state[-1]; c=math.cosh(q*h); s=math.sinh(q*h)
        state.append((c*u+s/q*du,q*s*u+c*du))
    # match derivative, avoids division by small inner wavefunction
    scale=-e*k*math.cos(k*(1-2*e))/state[-1][1]
    def f(y):
        if y>=2*e:return math.sin(k*(1-y))
        j=min(len(v)-1,int(y/(e*h))); x=y/e-j*h; q=math.sqrt(v[j]-(e*k)**2); u,du=state[j]
        return scale*(math.cosh(q*x)*u+math.sinh(q*x)/q*du)
    bp=[j*e*h for j in range(len(v)+1)]+[1.]
    integ=lambda fun:sum(quad(fun,a,b,epsabs=1e-12,epsrel=1e-12)[0] for a,b in zip(bp,bp[1:]))
    norm=math.sqrt(integ(lambda y:f(y)**2)); sg=(-1)**(n+1)
    return math.sqrt(integ(lambda y:(sg*f(y)/norm-math.sqrt(2)*math.sin(n*math.pi*y))**2))

def phases():
    rows=json.loads((P/'replay004'/'checks.json').read_text()); out=[]
    for row in rows:
        m=row['m']; va=list(map(mp.mpf,row['vA'])); vb=list(map(mp.mpf,row['vB'])); delta=mp.mpf(row['delta_even_b_m']);
        for es in ['.02','.005','.001']:
            e=mp.mpf(es); results=[]
            for p in [0,1]:
                for n in range(1,6):
                    a,b=kr(va,p,n,e),kr(vb,p,n,e)
                    scale=-2*delta*(n*mp.pi)**(2*m+2)
                    ratio_actual=(b*b-a*a)*e**2/e**(2*m+3)/scale
                    results.append(dict(parity=p,n=n,relative_spectral_coefficient=float(ratio_actual),norm_error_A=eigen_norm_difference(va,p,a,e,n),norm_error_B=eigen_norm_difference(vb,p,b,e,n)))
            if es=='.001':
                assert max(abs(r['relative_spectral_coefficient']-(1 if r['parity']==0 else 0)) for r in results)<.08
                assert max(max(r['norm_error_A'],r['norm_error_B']) for r in results)<.06
            out.append(dict(m=m,eps=es,results=results))
    return out

def scaling():
    out=[]
    for m in range(4):
        power=2*m+2; rr=[]
        for exponent in range(4,25,2):
            s=10.**(-exponent); n=max(2,round((math.pi/s+1.)**(1/power))); w=1./(n*n-1.)
            # lambda_n=n^2, D_n=n^(2m+2), C=2. Two-level state.
            val=2*math.sqrt(w*(1-w))*abs(math.sin(s*(n**power-1)/2))
            bound=math.sqrt(8.)*s**(1/power)
            assert val<=bound+1e-12
            rr.append(dict(s=s,n=n,weight=w,dist_lower=val,analytic_upper=bound))
        slope=float(np.polyfit(np.log([a['s'] for a in rr[-5:]]),np.log([a['dist_lower'] for a in rr[-5:]]),1)[0]); assert abs(slope-1/power)<.003
        out.append(dict(m=m,slope=slope,expected=1/power,results=rr))
    return out

def sign_hop(S,u,v):
    # Direct annihilation then creation sign in ordered exterior basis.
    lst=list(S); i=lst.index(u); lst.pop(i); j=sum(w<v for w in lst);return (-1)**(i+j)

def hams(G,k,root,flux=False):
    n=len(G); S=list(itertools.combinations(range(n),k)); ind={s:i for i,s in enumerate(S)}; dtype=complex if flux else object
    A=np.zeros((len(S),len(S)),dtype=dtype); B=A.copy()
    for j,s in enumerate(S):
        A[j,j]=B[j,j]=len(set(s)-set(root)) if not flux else 0
        for u in s:
            for v in G[u]:
                if v in s:continue
                i=ind[tuple(sorted((set(s)-{u})|{v}))]
                z=(1j if (u,v)==(0,1) else -1j if (u,v)==(1,0) else 1) if flux else 1
                A[i,j]=z;B[i,j]=z*sign_hop(s,u,v)
    return S,A,B

def negative_length(A,B,r):
    N=len(A); q=collections.deque([(r,1,0)]); seen={(r,1)}
    while q:
        u,sg,d=q.popleft()
        for v in range(N):
            if v==u or A[v,u]==0:continue
            new=(v,sg*int(B[v,u]))
            if new==(r,-1):return d+1
            if new not in seen:seen.add(new);q.append((*new,d+1))
    return None

def coefficients(H,r,K):
    N=len(H); a=np.zeros(N,dtype=object);a[r]=1; powers=[a.copy()]
    for _ in range(K):a=H@a;powers.append(a.copy())
    return {d:np.array([sum((-1)**(d//2+j)*math.comb(d,j)*powers[j][v]*powers[d-j][v] for j in range(d+1)) for v in range(N)],dtype=object) for d in range(0,K+1,2)}

def graph_checks():
    count=0; balanced=0; negative=0; maxL=0
    for G in nx.graph_atlas_g():
        n=len(G)
        if not 2<=n<=5 or not nx.is_connected(G):continue
        for k in range(1,n):
            for r,root in enumerate(itertools.combinations(range(n),k)):
                S,A,B=hams(G,k,root);L=negative_length(A,B,r);count+=1
                if L is None:balanced+=1;K=8
                else:negative+=1;maxL=max(maxL,L);K=L+L%2
                ca,cb=coefficients(A,r,K),coefficients(B,r,K)
                for d in ca:
                    dif=ca[d]-cb[d]
                    if L is None or d<K:assert all(x==0 for x in dif)
                    else:assert dif[r]!=0
    return dict(roots=count,balanced=balanced,negative=negative,maxL=maxL,scope='all destination probabilities; exact factorial-scaled Taylor coefficients')

def magnetic():
    G=nx.cycle_graph(3);S,A,B=hams(G,2,(0,1),True);r=0;v=1
    z=lambda H: float(np.imag(np.conj(H[v,r])*(H@H)[v,r]));coeff=z(A)-z(B); assert abs(coeff)==2
    rows=[]
    for t in [.1,.05,.025,.0125]:
        diff=abs(expm(-1j*t*A)[v,r])**2-abs(expm(-1j*t*B)[v,r])**2
        rows.append(dict(t=t,ratio=diff/(coeff*t**3)))
    assert abs(rows[-1]['ratio']-1)<.002
    return dict(coefficient=coeff,transition=[S[r],S[v]],rows=rows)

if __name__=='__main__':
    out={}
    for name,func in [('spectral',phases),('rate',scaling),('graph',graph_checks),('magnetic',magnetic)]:
        out[name]=func();print(name,'PASS',flush=True)
    (P/'independent.json').write_text(json.dumps(out,indent=2));print('ALL INDEPENDENT CHECKS PASSED',flush=True)
