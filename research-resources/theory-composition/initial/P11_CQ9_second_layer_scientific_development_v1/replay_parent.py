#!/usr/bin/env python3
"""CQ84/CT07 competitive parent. Algebraic checks in split-node Wilsonian chart.
Masses and Yukawas use explicitly specified diagonal leading Kahler coordinates.
Not a computation of full electric quantum spectrum.
"""
import json, math, itertools
from pathlib import Path
import mpmath as mp
import sympy as sp
mp.mp.dps=80
ROOT=Path(__file__).resolve().parent

def fmt(x):
    return mp.nstr(x,20)
def mlist(m):
    return [[fmt(m[i,j]) for j in range(m.cols)] for i in range(m.rows)]
def maxabs(m):
    return max(abs(z) for z in m)
def sv(m):
    return list(mp.svd(m,compute_uv=False))
# Gauge index / anomaly counts: multiplet counts include other gauge dimensions.
indices={"USp6": {"C_adj":4,"antisym_A_B":4,"fundamentals_12":6}, "SU5":{"C_adj":5,"P_6fund":3,"F_and_fbar_6antifund":3,"H_pair":1,"Sigma":5}, "SU2_neutral":{"C_adj":2,"4doublets":2}}
b={k:3*v['C_adj']-sum(x for n,x in v.items() if n!='C_adj') for k,v in indices.items()}
assert b=={'USp6':2,'SU5':3,'SU2_neutral':4}
assert 6-3-3-1+1==0 # SU5 cubic anomaly
assert (5-1+3*(1-1))%4==0 and (6*1+3*2)%4==0
# Neutral scale moduli: coordinates M12, M13,M14,M23,M24,V, with M34 eliminated.
x,y,z,w,h,V=sp.symbols('x y z w h V', nonzero=True)
# Pf M=x*M34-y*h+z*w=1.
M34=(1+y*h-z*w)/x
locks=sp.Matrix([x-V**2,M34-V**2,y,z,w,h]); coords=[x,y,z,w,h,V]
J=locks.jacobian(coords).subs({x:1,y:0,z:0,w:0,h:0,V:1})
assert J.det()!=0
# A/B eigenvalue locks after Gaussian B elimination; trace6 A^4=(trace6 A^2)^2/4.
a1,a2=sp.symbols('a1 a2'); a3=-a1-a2
assert sp.expand(2*sum(a**4 for a in [a1,a2,a3])-(2*sum(a**2 for a in [a1,a2,a3]))**2/4)==0
t2,t3,L2,L3,cb,c2,c30,c31,chi=sp.symbols('t2 t3 L2 L3 cb c2 c30 c31 chi')
W=-(t2**2/12+2*L3*t3+L3**2*t2)/(2*cb*V)+L2*(t2-c2*V**2)-L3*V*(c30*V+c31*chi)
H=sp.hessian(W,[t2,t3,L2,L3]).subs(L3,0)
assert sp.simplify(H.det()-1/(cb**2*V**2))==0
# Cauchy identities checked symbolically using tracelessness.
d1,d2,d3=sp.symbols('d1 d2 d3'); ds=[d1,d2,d3]; aa=[a1,a2,a3]; X=sp.symbols('X')
r=[-sp.prod(-d-a for a in aa)/sp.prod(dk-d for dk in ds if dk!=d) for d in ds]
# r_j=-P(-d_j)/D'(-d_j)
assert sp.factor(sum(r)-sum(ds))==0
# Test T_i^3 F identically vanishes: vector of Pfaffian cofactors of antisym 5.
vs=sp.symbols('a:10'); T=sp.zeros(5); p=0
for i in range(5):
  for j in range(i+1,5):
    T[i,j]=vs[p];T[j,i]=-vs[p];p+=1

def pf(A):
    if A.rows==0:return 1
    return sum((-1)**(j+1)*A[0,j]*pf(A.extract([i for i in range(1,A.rows) if i!=j],[i for i in range(1,A.rows) if i!=j])) for j in range(1,A.rows))
U=sp.Matrix([(-1)**i*pf(T.extract([k for k in range(5) if k!=i],[k for k in range(5) if k!=i])) for i in range(5)])
assert all(sp.expand(q)==0 for q in T*U)

def model(avec,ratio=mp.mpf('1e-9'),d=(2,3,4),cB=mp.mpf('1')):
    # V=Lambda_neutral=1. b_H=2 above all extra neutral messengers.
    av=list(map(mp.mpf,avec)); dv=list(map(mp.mpf,d)); assert abs(sum(av))<mp.mpf('1e-70')
    C=mp.matrix([[1/(a+dj) for dj in dv] for a in av]); one=mp.matrix([1,1,1]); rr=mp.lu_solve(C,one); vv=mp.lu_solve(C.T,one)
    rc=mp.matrix([-mp.fprod(-dj-a for a in av)/mp.fprod(dk-dj for dk in dv if dk!=dj) for dj in dv])
    assert maxabs(rr-rc)<mp.mpf('1e-60') and abs(sum(rr)-sum(dv))<mp.mpf('1e-60') and abs(sum(vv)-sum(dv))<mp.mpf('1e-60')
    lambdas=[(cB**2*ratio**2*mp.fprod(a+dj for dj in dv)/mp.fprod((a-ak)**2 for ak in av if ak!=a))**(mp.mpf(1)/3) for a in av]
    lam=mp.diag(lambdas); min_split=min(abs(a-ak) for i,a in enumerate(av) for ak in av[:i])
    M=mp.matrix(4,4)
    for i in range(3):
        for j in range(3): M[i,j]=-lambdas[i]*C[i,j]
        M[i,3]=lambdas[i];M[3,i]=1
    M[3,3]=-sum(dv)
    hu=mp.matrix([vv[i]/lambdas[i] for i in range(3)]+[1]); hd=mp.matrix(list(rr)+[1]);nu=mp.norm(hu);nd=mp.norm(hd);hu/=nu;hd/=nd
    assert maxabs(M*hd)<mp.mpf('1e-65') and maxabs(M.T*hu)<mp.mpf('1e-65')
    svw=sv(M); assert svw[-2]>0 and svw[-1]<mp.mpf('1e-65')
    Mc=M.copy();Mc[3,3]+=5
    svc=sv(Mc);assert svc[-1]>0
    # exact isolated-node Pfaffian superpotential, unit coefficient by holomorphic normalization
    Yu=mp.diag([hu[i] for i in range(3)])
    Yd=-lam*C*mp.diag(list(rr))/nd
    assert abs(mp.det(Yu))>0 and abs(mp.det(Yd))>0
    # actual heavy colored exchange block (cols bar f, rows composite H)
    inv=Mc**-1
    block=mp.matrix([[inv[j,k] for k in range(3)] for j in range(3)])
    analytic=-C**-1*lam**-1+(rr*vv.T)*lam**-1/5
    assert maxabs(block-analytic)<mp.mpf('1e-55')
    coefficients=[abs(block[j,k]*lambdas[i]*C[i,j]) for k in range(3) for j in range(3) for i in range(3) if i!=k]
    # Nonzero mixed-family color-exchange coefficient in unit V and Pf normalization.
    assert max(coefficients)>0
    sdu=sv(Yu);sdd=sv(Yd)
    return {"a_over_V":[fmt(a) for a in av],"t2_over_V2":fmt(2*sum(a*a for a in av)),"t3_over_V3":fmt(2*sum(a**3 for a in av)),"lambda_i_over_V":[fmt(z) for z in lambdas],"min_eigenvalue_separation":fmt(min_split),"max_Lambda_over_min_split":fmt(max(lambdas)/min_split),"r": [fmt(z) for z in rr],"v":[fmt(z) for z in vv],"weak_singular_values":[fmt(z) for z in svw],"triplet_singular_values":[fmt(z) for z in svc],"Yu_singular_values":[fmt(z) for z in sdu],"Yd_singular_values":[fmt(z) for z in sdd],"up_ratios":[fmt(z/sdu[0]) for z in sdu],"down_ratios":[fmt(z/sdd[0]) for z in sdd],"max_cross_family_triplet_Wilson_times_V":fmt(max(coefficients)),"weak_null_residual":fmt(max(maxabs(M*hd),maxabs(M.T*hu)))}

def aset(theta):
    a=[2/mp.sqrt(3)*mp.cos(theta+2*mp.pi*j/3) for j in range(3)];a.sort(); a[-1]=-sum(a[:-1]);return a
# Fixed microscopic coefficient c2=4; selector chi=+/- V fixes t3 values.
A=model([-1,0,1]);B=model(aset(mp.mpf('0.02')))
c30=-mp.mpf(B['t3_over_V3'])/2; c31=-c30
# + branch t3=0; - branch t3=t3_B; same d, coefficients, and two RG invariants.
# Study near-double-root family, changing dimensionless coefficients AND strong ratio to retain split control.
# Does NOT claim tuning theta is a motion in a single fixed theory.
seq=[]
for theta in [mp.mpf('0.1'),mp.mpf('0.03'),mp.mpf('0.01'),mp.mpf('0.003')]:
    rH=mp.mpf('1e-6')*theta**3
    res=model(aset(theta),rH)
    seq.append({'theta':fmt(theta),'LambdaH_over_V':fmt(rH),'up_ratios':res['up_ratios'],'down_ratios':res['down_ratios'],'control':res['max_Lambda_over_min_split']})
# Verify down hierarchy powers 2/3,1 in sequence asymptotically and two unsplit up.
slope=[float(mp.log(mp.mpf(seq[-1]['down_ratios'][i])/mp.mpf(seq[-2]['down_ratios'][i]))/mp.log(mp.mpf(seq[-1]['theta'])/mp.mpf(seq[-2]['theta']))) for i in [1,2]]
assert abs(slope[0]-2/3)<0.03 and abs(slope[1]-1)<0.03, slope
out={'gauge_indices':indices,'one_loop_gauge_b':b,'neutral_lock_det':str(J.det()),'AB_Hessian_det':str(sp.factor(H.det())), 'fixed_coefficients':{'V':1,'LambdaH_over_V':'1e-9','d':[2,3,4],'cB':1,'c2':4,'c30':fmt(c30),'c31':fmt(c31)}, 'phase_plus':A,'phase_minus':B,'near_double_root_family':seq,'down_ratio_log_slopes':slope}
(ROOT/'parent_results.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n');print(json.dumps(out,indent=2,ensure_ascii=False))
