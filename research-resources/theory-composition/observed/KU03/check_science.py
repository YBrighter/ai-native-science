"""KU03 independent rechecks of existing finite witnesses only; no original replay scripts executed.
Portable EO01 adaptation: run with the candidate initial directory as argument.
"""
import sys, json, hashlib, zipfile, io
from pathlib import Path
import mpmath as mp
import sympy as sp
import numpy as np
mp.mp.dps=65
root=Path(sys.argv[1]); out={}
# CQ81, common Gram, complete masses and both physical currents. Cholesky gives V^H V=G.
G=mp.matrix([[1,mp.mpf('.3'),-mp.j*mp.mpf('.4')],[mp.mpf('.3'),1,mp.mpf('.3')],[mp.j*mp.mpf('.4'),mp.mpf('.3'),1]])
V=mp.cholesky(G).H
I=mp.im(G[0,1]*G[1,2]*G[2,0]); assert abs(I-mp.mpf('.036'))<mp.mpf('1e-60')
def blk(eps,p,eta=0,phi=0):
    K=V*mp.diag([1,eps**(mp.mpf(p)/2),eps**p]); M=mp.matrix(9); ell=eps**6; r=eps**4
    for i in range(3):
        M[i,i+3]=ell; M[i+3,i]=r; M[i+3,i+3]=eta; M[i+6,i+6]=mp.exp(mp.j*phi)
        for j in range(3): M[i+3,j+6]=K[i,j]; M[i+6,j+3]=mp.conj(K[j,i])
    return K,M

def svd_light(M):
    U,S,Vh=mp.svd_c(M); idx=sorted(range(9),key=lambda i:S[i]);
    return [S[i] for i in idx],mp.matrix([[U[j,i] for i in idx[:3]] for j in range(3)]),mp.matrix([[mp.conj(Vh[i,j]) for i in idx[:3]] for j in range(3)])
def J(W):return mp.im(W[0,0]*W[1,1]*mp.conj(W[0,1]*W[1,0]))
def spectrum(e,phase=0):
    ks=[]; ms=[]; us=[]; vs=[]; dets=[]
    for p in [2,1]:
        K,M=blk(e,p,phi=phase); s,U,R=svd_light(M);ks.append(K);ms.append(s);us.append(U);vs.append(R);dets.append(mp.det(M))
        assert abs(mp.det(M)/((-e**10)**3*mp.exp(3*mp.j*phase))-1)<mp.mpf('1e-45')
    return ks,ms,us[0].H*us[1],vs[0].H*vs[1],mp.arg(dets[0]*dets[1])
e=mp.mpf(1)/16
ks,m,WL,WR,angle=spectrum(e)
Au,Ad=[k*k.H for k in ks]; a=[1,e**2,e**4]; bb=[1,e,e**2]
rhs=2*mp.j*mp.det(G)*I*mp.fprod([a[i]*bb[(i+1)%3]-bb[i]*a[(i+1)%3] for i in range(3)])
assert abs(mp.det(Au*Ad-Ad*Au)/rhs-1)<mp.mpf('1e-40')
source=json.loads((root/'P11_CQ81_common_flavor_vacuum_v1/results.json').read_text())['witness']
assert abs(float(J(WL))-source['Q_WL'])<1e-15
out['CQ81']={'G_det':float(mp.re(mp.det(G))),'I':float(I),'eps':float(e),'light_mass_ratios':[[float(v/q[2]) for v in q[:3]] for q in m],'J_L':float(J(WL)),'J_R':float(J(WR)),'tree_theta_plus':float(angle),'commutator_identity_relative_error':float(abs(mp.det(Au*Ad-Ad*Au)/rhs-1))}
# CP201 existing counterterm deformation, preserve original generation order by k not by deformed light pole sorting.
k=mp.svd_c(ks[0],compute_uv=False); eta=3/(16*mp.pi**2)
rr=[]
for et in [0,eta]:
    p=[]
    for ki in k:
        b=mp.matrix([[0,e**6,0],[e**4,et,ki],[0,ki,1]]); s=mp.svd(b,compute_uv=False);p.append(min(s));assert abs(mp.det(b)/(-e**10)-1)<mp.mpf('1e-45')
    rr.append([float(v/p[2]) for v in p])
out['CP201_mass_counterterm']={'eta':float(eta),'eta_over_min_schur':float(eta/min(k)**2),'original_generation_ratios':rr,'determinant_invariant':True}
assert abs(rr[1][1]-1.2295042960275304)<1e-10
# CP202 identical tree spectra and physical current magnitudes and phase.
e=mp.mpf('0.1865504385'); ph=mp.asin(mp.mpf('1e-6')); _,m0,wl0,wr0,a0=spectrum(e);_,m1,wl1,wr1,a1=spectrum(e,ph)
dm=max(abs(v-w) for mm,nn in zip(m0,m1) for v,w in zip(mm,nn)); dl=max(abs(abs(v)-abs(w)) for v,w in zip(wl0,wl1)); dr=max(abs(abs(v)-abs(w)) for v,w in zip(wr0,wr1))
assert max(dm,dl,dr,abs(J(wl0)-J(wl1)),abs(a1-a0-6*ph))<mp.mpf('1e-35')
out['CP202_phase']={'phi':float(ph),'delta_theta_plus':float(a1-a0),'max_mass_delta':float(dm),'max_abs_WL_delta':float(dl),'max_abs_WR_delta':float(dr),'J_L':[float(J(wl0)),float(J(wl1))],'J_R':[float(J(wr0)),float(J(wr1))]}
# CP201 portal positivity: 3x3 residual quadratic form, not the full scalar Hessian/integral.
rho=.30; Q=np.array([[1,0,rho],[0,1,rho],[rho,rho,1.]])
out['portal_residual_eigenvalues']=np.linalg.eigvalsh(Q).tolist();assert min(out['portal_residual_eigenvalues'])>0
# CP201/202 Cauchy exact finite rational points and determinant product.
a=[sp.Rational(1,10),0,-sp.Rational(1,10)]; d=[2,3,4]; C=sp.Matrix([[1/(sp.sympify(x)+y) for y in d] for x in a]);one=sp.ones(3,1);r=C.inv()*one;v=C.T.inv()*one
assert sum(r)==sum(v)==sum(d); assert sp.simplify(C.det()**2*sp.prod(r)*sp.prod(v))==1
out['Cauchy_identity']={'alpha':list(map(str,a)),'r':list(map(str,r)),'v':list(map(str,v)),'sum':str(sum(r)),'det_product':str(sp.simplify(C.det()**2*sp.prod(r)*sp.prod(v)))}
# CP202 PQ portal, exact polynomial identity from existing eq. (7)
x,y,z,w,t,L=sp.symbols('x y z w t L'); A=sp.Matrix([[x,y],[z,w]]); H=(t*sp.eye(2)).row_join(L*A).col_join((L*A.adjugate()).row_join(t*sp.eye(2)));assert sp.expand(H.det()-(t*t-L*L*A.det())**2)==0
out['PQ_hidden_mass_determinant_identity']=True
# CP201 and CP202 AF budgets and color bridge finite witness; use only already specified spectra.
out['SU5_one_loop_budgets']={'CQ84':15-116,'CP201_dynamic_scale':3,'CP202_PQ_two_fundamental_pairs':3-2,'CP201_link':4,'CP202_parity_compensation':4-2,'CP202_propagating_10_alternative':4-3,'CP202_compensation_plus_10_not_AF':4-2-3,'CP202_split_10_and_24':4-3-5}
# Source's dynamic parity exact stationary source elimination, no inverse small s.
S,B,f,M=sp.symbols('S B f M',nonzero=True);W=M*S*S/2+S*(B+f);Wb=W.subs(S,-(B+f)/M);assert sp.expand(Wb-Wb.subs(B,0)-(-f/M*B-B**2/(2*M)))==0
out['dynamic_parity_source_elimination']=True
# Unification source numerical published witness formula, not rerun of RG.
Vh=2e16;N=1123.36;s=1e3*N; a=b=Vh
out['CP201_bridge_relative_amplitude']=Vh*s*N/(a*b-s*s)
v=5.131e16;N=2247;s=3000*N;a=b=1.5*v
out['CP202_unification_bridge_relative_amplitude']=v*10*s*N/(a*b-10*s*s)
print(json.dumps(out,ensure_ascii=False,indent=2))
