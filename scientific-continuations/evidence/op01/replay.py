#!/usr/bin/env python3
"""OP01: independent numerical illustration of two-clock observation.
Requires Python 3 and mpmath 1.3.0. No external data/network.
Closed-form circle model from P10-R01 Part IV.2; independently evaluated
with matrix exponentials. These finite checks are not a theorem proof.
"""
import csv, itertools, json
from pathlib import Path
import mpmath as mp
mp.mp.dps=80
ROOT=Path(__file__).resolve().parent
n=3
one=mp.matrix([1,1,1]); pi=one.T/3
J=one*pi; I=mp.eye(3)
S=mp.matrix([[0,1,0],[0,0,1],[1,0,0]])
R=mp.mpf(8); omega=2*mp.pi
ab=2*omega/mp.sqrt(3)
a=(R+ab)/2; b=(R-ab)/2
G=a*(S-I)+b*(S.T-I)
Q=R/2*(S+S.T-2*I)
E=mp.matrix([['0.2','0.8'],['0.5','0.5'],['0.8','0.2']])
D=[mp.diag([E[i,j] for i in range(n)]) for j in range(2)]
assert a>0 and b>0 and mp.norm(G*one)<mp.mpf('1e-75')
assert mp.norm(pi*G)<mp.mpf('1e-75')
assert mp.det(E[:2,:])!=0
assert len(set(str(E[i,0]) for i in range(n)))==3

def maxnorm(A):
    return max(abs(A[i,j]) for i in range(A.rows) for j in range(A.cols))

def p(K,w):
    f=one.copy()
    for a in reversed(w): f=D[a]*K*f
    return (pi*f)[0]

def words(L):
    return [w for l in range(1,L+1) for w in itertools.product(range(2),repeat=l)]

def gap(K,V,L,reversal=False):
    ws=words(L)
    g,w=max((abs(p(K,w)-p(V,tuple(reversed(w)) if reversal else w)),w) for w in ws)
    return g,''.join(str(x) for x in w)

def fmt(x): return mp.nstr(x,16)

def circle_row(t):
    K=mp.expm(t*G); V=mp.expm(t*Q)
    # Independent analytic form: normalized skew J0=(S-S^T)/sqrt(3).
    J0=(S-S.T)/mp.sqrt(3)
    expected=J+mp.exp(-3*R*t/2)*(mp.cos(omega*t)*(I-J)+mp.sin(omega*t)*J0)
    assert maxnorm(K-expected)<mp.mpf('1e-74')
    comp3,w3=gap(K,V,3); comp5,w5=gap(K,V,5)
    rev4,wr=gap(K,K,4,True); rev5,wr5=gap(K,K,5,True)
    # Stationarity identity: compare with adjoint under common pi.
    for w in words(5): assert abs(p(K.T,w)-p(K,tuple(reversed(w))))<mp.mpf('1e-75')
    # Exact spectral norm formulas for circulant matrices (not estimated from words).
    norm_gap=2*mp.exp(-3*R*t/2)*abs(mp.sin(omega*t/2))
    skew_gap=2*mp.exp(-3*R*t/2)*abs(mp.sin(omega*t))
    return dict(t=fmt(t),delta=fmt(t-1),comparison_transition_norm=fmt(norm_gap),sampled_skew_norm=fmt(skew_gap),comparison_L3=fmt(comp3),comparison_L3_word=w3,comparison_L5=fmt(comp5),comparison_L5_word=w5,reversal_L4=fmt(rev4),reversal_L4_word=wr,reversal_L5=fmt(rev5),reversal_L5_word=wr5)

rows=[circle_row(t) for t in [mp.mpf('0.02'),mp.mpf(1),*[1+mp.mpf(d) for d in ['0.001','0.005','0.01','0.02','0.04','0.1','0.25','0.5','1']],mp.sqrt(2)]]
assert mp.mpf(rows[1]['comparison_L5'])<mp.mpf('1e-70')
assert mp.mpf(rows[5]['comparison_L3'])>mp.mpf('1e-12') # t=1.02
assert mp.mpf(rows[5]['reversal_L4'])>mp.mpf('1e-20')
assert mp.mpf(rows[9]['reversal_L5'])<mp.mpf('1e-70') # t=1.5
assert mp.mpf(rows[9]['comparison_L3'])>mp.mpf('1e-12') # symmetric but non-PSD
# Reconstruct small-time transition without taking a fractional matrix power.
t=mp.mpf('1.02'); u=mp.mpf(1); d=t-u
K=mp.expm(t*G); B=mp.expm(u*G)
Kd=K*B**-1
assert maxnorm(Kd-mp.expm(d*G))<mp.mpf('1e-68')
# Series logarithm, explicit small-norm regime guaranteed by rate bound.
X=Kd-I; term=X.copy(); L=mp.zeros(n)
for k in range(1,201):
    L+=(-1)**(k+1)*term/k
    term=term*X
err=maxnorm(L/d-G)
assert err<mp.mpf('1e-60')
# Check the algebra and norm bound for two noncommuting generators G1 and G2.
# Both have uniform stationary measure; asymmetric cycle + symmetric edge perturbation.
H=mp.matrix([[-1,1,0],[1,-1,0],[0,0,0]])
G1=G/2+H; G2=G.T/2+H
assert maxnorm(G1*G2-G2*G1)>1
assert all(-Gx[i,i]<=R for Gx in (G1,G2) for i in range(3))
A1,A2=mp.expm(t*G1),mp.expm(t*G2)
B1,B2=mp.expm(u*G1),mp.expm(u*G2)
C1,C2=mp.expm(d*G1),mp.expm(d*G2)
res=maxnorm((C1-C2)-(A1-A2-C2*(B1-B2))*B1**-1)
assert res<mp.mpf('1e-72')
# Uniform stationary distribution: weighted operator norm equals Euclidean spectral norm.
def op(A): return max(mp.svd(A,compute_uv=False))
rho=mp.exp(2*d*R)-1
bound=mp.exp(2*u*R)*(op(A1-A2)+op(B1-B2))/(d*(1-rho))
assert op(G1-G2)<=bound
out={'precision_decimal_digits':mp.mp.dps,'a':fmt(a),'b':fmt(b),'R':fmt(R),'stationary_generator_skew_norm':fmt(2*omega),'t':fmt(t),'u':fmt(u),'delta':fmt(d),'rho':fmt(rho),'difference_clock_error_max_entry':fmt(maxnorm(Kd-mp.expm(d*G))),'reconstructed_generator_error_max_entry':fmt(err),'explicit_log_series_bound_factor':fmt(mp.exp(2*u*R)/(d*(1-rho))),'noncommuting_pair_residual_max_entry':fmt(res),'noncommuting_pair_generator_distance':fmt(op(G1-G2)),'noncommuting_pair_upper_bound':fmt(bound),'assertions':'passed','note':'Numerical residuals near 1e-80 indicate roundoff, not exact nonzero probabilities. Exact statements follow from algebra.'}
with (ROOT/'clock_scan.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
(ROOT/'results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2));print((ROOT/'clock_scan.csv').read_text())
