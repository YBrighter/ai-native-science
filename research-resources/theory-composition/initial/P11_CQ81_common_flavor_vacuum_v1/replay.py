#!/usr/bin/env python3
"""CQ81: finite mass spectra, charged currents, scalar vertices and alignment obstruction.
Requires mpmath, numpy, sympy.  No fit or integration of quantum path integral.
"""
import json, math
from pathlib import Path
import mpmath as mp
import numpy as np
import sympy as sp
mp.mp.dps=85
O=Path(__file__).parent
j=mp.j
D=mp.mpf
I=mp.eye(3)

def dag(A): return A.H

def f(x): return float(x)
def row(A):return [f(x) for x in A]
def vals(A):return [[f(abs(A[i,k])) for k in range(A.cols)] for i in range(A.rows)]
def delta(x):return (x[0]-x[1])*(x[0]-x[2])*(x[1]-x[2])
def quartet(W):return mp.im(W[0,0]*W[1,1]*mp.conj(W[0,1]*W[1,0]))
def close(a,b,rel=D('1e-60')):return abs(a-b)<rel*max(D('1e-40'),abs(a),abs(b))

def frame(sign=1):
    a,b=D('0.3'),D('0.4')*sign
    r2=mp.sqrt(1-a*a); v13=-j*b;v23=(a-a*v13)/r2
    r3=mp.sqrt(1-abs(v13)**2-abs(v23)**2)
    return mp.matrix([[1,a,v13],[0,r2,v23],[0,0,r3]])

def blocks(K,l,r,DK=None):
    A=mp.zeros(9);B=mp.zeros(9)
    for i in range(3):
        A[i,i+3]=l;A[i+3,i]=r;A[i+6,i+6]=1
        B[i,i+3]=12*l; B[i+3,i]=8*r # derivatives w.r.t. ln tau
        for k in range(3):
            A[i+3,k+6]=K[i,k];A[i+6,k+3]=mp.conj(K[k,i])
            if DK is not None:
                B[i+3,k+6]=DK[i,k];B[i+6,k+3]=mp.conj(DK[k,i])
    return A,B

def sub(A,rows,cols):return mp.matrix([[A[i,k] for k in cols] for i in rows])

def sector(V,tau,p,l,r):
    K=V*mp.diag([1,tau**p,tau**(2*p)]); DK=K*mp.diag([0,p,2*p]); A=K*K.H; dA=DK*K.H+K*DK.H
    ev,W=mp.eighe(A); ev=list(ev)[::-1]; W=W[:,::-1]
    R=K.H*W*mp.diag([1/mp.sqrt(x) for x in ev]);assert mp.norm(R.H*R-I)<D('1e-65')
    mass,dm=blocks(K,l,r,DK)
    U,S,Vh=mp.svd(mass); inds=[8,7,6]; sing=[S[i] for i in inds]; full_left=sub(U,range(9),inds); full_right=sub(Vh.H,range(9),inds)
    direct_vertex=full_left.H*dm*full_right
    small=[];all_sv=[];cl=[];cr=[];left_components=[];right_components=[]
    for mu in ev:
        k=mp.sqrt(mu);mat=mp.matrix([[0,l,0],[r,0,k],[0,k,1]])
        L,s,Rh=mp.svd(mat);lv=L[:,2];rv=Rh.H[:,2]
        if rv[1]<0:lv=-lv;rv=-rv
        assert rv[0]>0 and rv[2]<0 and lv[0]>0 and lv[1]>0 and lv[2]<0
        small.append(s[2]);all_sv.extend(s);cl.append(lv[0]);cr.append(rv[0]);left_components.append(lv);right_components.append(rv)
        assert close(s[0]*s[1]*s[2],l*r)
        approx=l*r/mp.sqrt(r*r*(1+mu)+mu*mu)
        assert abs(s[2]/approx-1)<4*(l/r)**2
    assert all(close(x,y,D('1e-58')) for x,y in zip(sing,small))
    assert all(close(x,y,D('1e-58')) for x,y in zip(S,sorted(all_sv,reverse=True)))
    assert close(mp.det(mass),-(l*r)**3,D('1e-55'))
    C=R.H*mp.diag([0,p,2*p])*R
    derived=mp.zeros(3)
    for i in range(3):
        for k in range(3):
            if i!=k:
                Li,Rk=left_components[i],right_components[k]
                derived[i,k]=C[i,k]*(Li[1]*mp.sqrt(ev[i])*Rk[2]+Li[2]*mp.sqrt(ev[k])*Rk[1])
                assert abs(derived[i,k])>0 and close(abs(derived[i,k]),abs(direct_vertex[i,k]),D('1e-50'))
    G=V.H*V; weights=[1,tau**(2*p),tau**(4*p)]; slopes=[0,2*p,4*p];coeff=[weights[i]*weights[k]*(slopes[k]-slopes[i]) for i,k in [(0,1),(1,2),(2,0)]]
    comm_pred=2*j*mp.det(G)*mp.im(G[0,1]*G[1,2]*G[2,0])*mp.fprod(coeff)
    assert close(mp.det(A*dA-dA*A),comm_pred,D('1e-50'))
    return dict(A=A,W=W,ev=ev,mass=mass,full_left=full_left,full_right=full_right,cl=cl,cr=cr,small=small,sv=list(S),vertex=derived,comm=comm_pred)

def run(eps,sign=1):
    eps=D(eps);tau=mp.sqrt(eps);l=eps**6;r=eps**4; V=frame(sign);G=V.H*V
    u=sector(V,tau,2,l,r);d=sector(V,tau,1,l,r)
    Vck=u['W'].H*d['W']; J=quartet(Vck); c12=eps*(1-eps);c23=eps**4*(1-eps);c31=-eps**2*(1-eps**2)
    pred=2*j*mp.det(G)*mp.im(G[0,1]*G[1,2]*G[2,0])*c12*c23*c31
    assert close(mp.det(u['A']*d['A']-d['A']*u['A']),pred,D('1e-55'))
    assert close(J,pred/(2*j*delta(u['ev'])*delta(d['ev'])))
    # actual left/right currents, using full finite 9x9 SVD (only Q_L or Q_R is a doublet)
    VL=sub(u['full_left'],range(3),range(3)).H*sub(d['full_left'],range(3),range(3))
    VR=sub(u['full_right'],range(3),range(3)).H*sub(d['full_right'],range(3),range(3))
    VLp=mp.diag(u['cl'])*Vck*mp.diag(d['cl']);VRp=mp.diag(u['cr'])*Vck*mp.diag(d['cr'])
    assert close(quartet(VL),quartet(VLp),D('1e-50'))
    assert close(quartet(VR),quartet(VRp),D('1e-50'))
    assert all(close(abs(VL[i,k]),abs(VLp[i,k]),D('1e-50')) for i in range(3) for k in range(3))
    return {'eps':f(eps),'tau':f(tau),'l_over_M':f(l),'r_over_M':f(r),'gram_determinant':f(mp.re(mp.det(G))),
      'gram_CP':f(mp.im(G[0,1]*G[1,2]*G[2,0])), 'J_unitary':f(J),'J_over_eps4':f(J/eps**4),'Q_WL':f(quartet(VL)),'Q_WR':f(quartet(VR)),
      'abs_WL':vals(VL),'abs_WR':vals(VR),'abs_unitary':vals(Vck),
      'sectors':{name:{'mu_over_M':row(x['ev']),'light_over_l':row([v/l for v in x['small']]),'light_over_heaviest':row([v/x['small'][-1] for v in x['small']]),'all_singular_values_over_M':row(x['sv']),'heavy_min_over_r':f(x['sv'][5]/r),'Q_L_overlap':row(x['cl']),'Q_R_overlap':row(x['cr']),'abs_offdiag_dln_tau_over_M':vals(x['vertex'])} for name,x in [('u',u),('d',d)]}}

def gauge_test():
    # Standard SU(3) basis, Tr(Ta Tb)=delta_ab/2.  L=Tr(DX)^2.
    T=[]
    for a,b in [(0,1),(0,2),(1,2)]:
        S=np.zeros((3,3),complex);S[a,b]=S[b,a]=.5;T.append(S)
        S=np.zeros((3,3),complex);S[a,b]=-.5j;S[b,a]=.5j;T.append(S)
    T.extend([np.diag([.5,-.5,0]),np.diag([1,1,-2])/(2*np.sqrt(3))]);T=np.array(T)
    def qx(X):
        C=np.array([t@X-X@t for t in T]);return np.array([[2*np.trace(c.conj().T@d).real for d in C] for c in C])
    def qphi(v):return np.array([[np.vdot(v,(a@b+b@a)@v).real for b in T] for a in T])
    G=np.array([[1,.3,-.4j],[.3,1,.3],[.4j,.3,1]],complex);V=np.linalg.cholesky(G).conj().T
    X=np.diag([1.,0,0]);Qx=qx(X);Qo=sum(qphi(v) for v in V.T)
    # Include other independent adjoints as in alternate construction
    for v in V.T[1:]:Qo+=qx(np.outer(v,v.conj()))
    Q=Qx+Qo;assert np.linalg.eigvalsh(Q).min()>0
    rows=[]
    for v in [np.array([0,1,0],complex),np.array([0,0,1],complex),np.array([0,1,1j],complex)/np.sqrt(2)]:
        P=np.outer(v,v.conj());qprime=qx(X+P)-Qx-qx(P) # exact quadratic derivative
        der=2*np.trace(Q@qprime);assert der<=-8+1e-10
        h=1e-5;F=lambda t:np.trace((Qo+qx(X+t*P))@(Qo+qx(X+t*P)))
        fd=(F(h)-F(-h))/(2*h);assert abs(fd-der)<1e-6
        rows.append({'derivative':float(der),'finite_difference':float(fd),'bound':-8})
    return rows

def symbolic():
    # exact determinant identities for all complex Gram entries
    x,y,z,xb,yb,zb=sp.symbols('x y z xb yb zb');a,b,c=sp.symbols('a b c')
    C=sp.Matrix([[0,a*x,-c*zb],[-a*xb,0,b*y],[c*z,-b*yb,0]])
    assert sp.expand(C.det()-a*b*c*(x*y*z-xb*yb*zb))==0
    l,r,M,k=sp.symbols('l r M k',positive=True)
    A=sp.Matrix([[0,l,0],[r,0,k],[0,k,M]])
    assert A.det()==-l*r*M
    R=A[1:,:];assert sp.expand((R*R.T).det()-(r*r*(k*k+M*M)+k**4))==0
    # gauge/Abelian anomaly checks in LH Weyl convention, multiplicities explicit
    # color, SU2L, SU2R, flavor dims, q, F. right conjugates carry opposite q,F
    fields=[(3,2,1,3,1,1),(3,1,2,3,-1,-1),(1,2,1,3,-3,-3),(1,1,2,3,3,3)]
    for c,l2,r2,fam,q,F in [(3,1,1,3,4,1),(3,1,1,3,-2,1),(1,1,1,3,-6,-3),(1,1,1,3,0,-3)]:
        fields.extend([(c,l2,r2,fam,q,F),(c,l2,r2,fam,-q,-F)])
    for q in (4,-2):
        for _ in range(3): fields.extend([(3,1,1,1,q,0),(3,1,1,1,-q,0)])
    for n in (1,3):
        for k in range(n+1):assert sum(c*l*r*fam*q**k*F**(n-k) for c,l,r,fam,q,F in fields)==0
    for i in range(4):
        for j in (4,5):assert sum(math.prod(x[k] for k in range(4) if k!=i)*x[j] for x in fields if x[i]>1)==0
    assert all(sum(math.prod(x[k] for k in range(4) if k!=i) for x in fields if x[i]==2)%2==0 for i in (1,2))
    return 'symbolic determinants, heavy gap, mixed Abelian anomalies and SU2 Witten counts passed; nonabelian cubic cancel by conjugate LR/vectorlike content'

if __name__=='__main__':
    sym=symbolic();data=[run(e) for e in ('0.25','0.125','0.0625','0.03125','0.015625')];conj=run('0.0625',-1)
    assert abs(data[2]['J_unitary']+conj['J_unitary'])<1e-15
    assert abs(data[2]['Q_WL']+conj['Q_WL'])<1e-15
    G=frame().H*frame();h2=G[1,1]-abs(G[0,1])**2/G[0,0]
    asym=-mp.re(mp.det(G))*mp.im(G[0,1]*G[1,2]*G[2,0])/(G[0,0]**4*h2**2)
    out={'symbolic':sym,'asymptotic_J_over_eps4':f(mp.re(asym)),'witness':data[2],'scan':data,'CP_conjugate':conj,'gauge_rank_pollution':gauge_test()}
    (O/'results.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
    print(sym)
    for x in data:print('eps',x['eps'],'u/light max',x['sectors']['u']['light_over_heaviest'],'d/light max',x['sectors']['d']['light_over_heaviest'],'J',x['J_unitary'],'Q_WL',x['Q_WL'],'J/eps^4',x['J_over_eps4'])
    print('asymptotic',out['asymptotic_J_over_eps4']);print('gauge derivatives',out['gauge_rank_pollution']);print('PASS: 85 digit full 9x9 SVD, finite currents, exact scalar vertex, CP conjugation, gauge response')
