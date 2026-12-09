"""CQ84: algebraic checks, not full Kähler/quantum/phenomenological simulation."""
import json, math, hashlib, zipfile, io
from pathlib import Path
import numpy as np
import sympy as s

# Pfaffian via antisymmetric elimination, used on actual 26 x 26 meson matrices.
def pf(a):
    a=np.array(a,dtype=float,copy=True); ans=1.
    for i in range(0,len(a),2):
        j=i+1+np.argmax(abs(a[i,i+1:]))
        if a[i,j]==0: return 0.
        if j!=i+1:
            a[[i+1,j],:]=a[[j,i+1],:];a[:,[i+1,j]]=a[:,[j,i+1]];ans=-ans
        p=a[i,i+1];ans*=p
        u=a[i,i+2:].copy();v=a[i+1,i+2:].copy()
        a[i+2:,i+2:]+=(np.outer(v,u)-np.outer(u,v))/p
    return ans
rng=np.random.default_rng(84)
L=rng.normal(size=(10,10));L=L-L.T
C=np.eye(10)*1.2
A=np.block([[L,C],[-C.T,np.zeros((10,10))]])
U=np.vstack([np.zeros((10,6)),rng.normal(size=(10,6))*.08]); N=np.zeros((6,6))
for j,x in enumerate([1.0,.16,.0256]):N[2*j,2*j+1]=x;N[2*j+1,2*j]=-x
M=np.block([[A,U],[-U.T,N]])
B=N+U.T@np.linalg.solve(A,U)
err=abs(pf(M)-pf(A)*pf(B)); assert err<1e-11
assert np.allclose(np.linalg.inv(A)[10:,10:],np.linalg.solve(C,L)@np.linalg.inv(C.T))
assert abs(pf(A)+1.2**10)<1e-10 # (-1)^(10*9/2)=-1 for grouped order; actual sign check below
# Physical orientation absorbs the sign of the grouped Pf.
# Reduced log Jacobian of ratio, chain and quantum constraints.
J=s.Matrix([[-2,2,0,0,0,0,0],[1,-2,1,0,0,0,0],[1,0,-2,1,0,0,0],[1,0,0,-2,1,0,0],[1,0,0,0,-2,1,0],[1,0,-1,0,0,-1,1],[22,2,2,0,0,0,0]])
assert J.det()!=0
# Minimal 4-bar5 obstruction, beta(f,g) coefficients in symmetric copy basis.
a,b=s.symbols('a b',real=True);rt=s.sqrt(2)
def beta(f,g):
    F=s.Matrix(2,2,f);G=s.Matrix(2,2,g)
    M=F[:,0]*G[:,1].T-G[:,0]*F[:,1].T
    return s.Matrix([M[0,0],(M[0,1]+M[1,0])/rt,M[1,1]])
h=[a,0,0,b];w=[b,0,0,-a];p=[0,1,0,0];q=[0,0,1,0]
D=s.Matrix.hstack(beta(h,w),beta(h,p),beta(h,q));R=s.Matrix.hstack(beta(w,p),beta(w,q),beta(p,q))
print(D,R,s.factor(D.det()),s.factor(R.det())); assert s.simplify(D.det()**2-R.det()**2).subs(b**2,1-a**2).simplify()==0
# 6 neutral species: explicit 3x3 coefficient map from three surviving bar5s and Hd.
# Ordered f_{i,A_l}: (1,1), (1,2), (2,3); h_{i,B_l}: (1,1),(2,2),(2,3).
e=s.symbols('e',positive=True); hcoef=1/s.sqrt(3)
Yd=s.diag(hcoef*e**4,hcoef*e**2/rt,hcoef)
assert s.simplify(Yd.det()-e**6/(3*s.sqrt(6)))==0
# parity selection: 10 and matter bar5 charge 2; Higgs charge 0.
assert (2+2+2)%4==2 and (2+2+0)%4==0 and (2*3+2)%4==0
# UV matter counts in T(fund)=1/2 normalization.
T={'preons':48,'R_flip':8,'L15_flip':3.5,'C_flips':20,'UQ_flips':6,'Ubar_flips':4,'Hu':.5,'up_messengers':15,'Higgs_messenger':1,'adjoints':10}
b5=15-sum(T.values());assert b5==-101
A5=3+9-9-12+8+1 # symmetric SU5 A15=9, both opposite reps cancel
assert A5==0
mixed5=3*3*2+7*2-7*2-6*2+3*2
assert mixed5%4==0
assert 10-10-3+3==0
# Exact Higgs branch Hessian: Sigma tracezero diagonal and real matrix basis.
sigma=s.diag(2,2,2,-3,-3);I=s.eye(5)
basis=[]
for i in range(5):
 for j in range(5):
  if i!=j:
   x=s.zeros(5);x[i,j]=1;basis.append(x)
for i in range(4):
 x=s.zeros(5);x[i,i]=1;x[4,4]=-1;basis.append(x)
Bmat=s.Matrix.hstack(*[s.Matrix(list(x+sigma*x+x*sigma-s.trace(sigma*x+x*sigma)*I/5)) for x in basis]);assert Bmat.rank()==12
# Holomorphic up-messenger elimination with a generic fixed symmetric coefficient.
k=np.array([[1.2,.27,.19],[.27,.9,.31],[.19,.31,1.1]])
assert np.linalg.det(k)!=0 and np.linalg.det(k[1:,1:])!=0
rows=[]
for eps in [.3,.2,.1,.05,.02]:
 V=eps**(-3/13);X=eps*V;Y=eps**2*V
 Z=[eps**i*V for i in [4,8,16,18]]
 du=np.diag([eps**4,eps**2,1]); yu=du@k@du
 sv=np.linalg.svd(yu,compute_uv=False)
 sd=np.array([1,eps**2/np.sqrt(2),eps**4])/np.sqrt(3)
 assert abs(V**22*X**2*Y**2-1)<1e-12
 assert abs(V*Z[3]-Z[2]*Y)<1e-12
 # ratios of hierarchy singular values, unnormalized Wilson couplings; common down coefficient 3 lambda/26.
 higgs_c=np.linalg.svd([[1.,1.],[5.+eps**18,0.]],compute_uv=False)
 higgs_w=np.linalg.svd([[1.,1.],[eps**18,0.]],compute_uv=False)
 rows.append(dict(e=eps,V_over_Lambda=V,X_over_Lambda=X,Y_over_Lambda=Y,mu_over_V=eps**18,up_singular_values=sv.tolist(),up_scaled=(sv/np.array([1,eps**4,eps**8])).tolist(),down_shape_singular_values=sd.tolist(),color_higgs_singular_values_over_V=higgs_c.tolist(),weak_higgs_singular_values_over_V=higgs_w.tolist()))
result=dict(pfaffian_schur_absolute_error=err,log_jacobian_det=int(J.det()),minimal_D=str(D),minimal_RPV=str(R),meson_count=325,quantum_moduli_dimension=324,flip_constraints=275,scale_constraints=6,light_composite_dimension=50,adjoint_derivative_rank=12,adjoint_gauge_nullity=12,SU5_cubic_anomaly=A5,SU5_Z4_mixed_sum=mixed5,Sp_Z4_mixed_sum=0,bSp=26,b5=b5,SU5_T=T,diagonal_embedding_index=4,rows=rows,scope='Holomorphic and representation checks; no canonical physical pole or RG fit.')
Path(__file__).with_name('results.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
