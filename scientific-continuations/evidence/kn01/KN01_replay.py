#!/usr/bin/env python3
"""KN01: finite checks of existing scientific formulas, not a new physical theory.
Python 3.13.5; mpmath 1.3.0; sympy 1.14.0. No internet or random sampling.
Sources: P10-R01 Part IV.2, OP01 section 4, Aldous–Fill section 3.5;
GT04-08 sections 1–2.1 and GT02-19 sections 1–3.
"""
import csv, json, itertools
from pathlib import Path
import mpmath as mp
import sympy as sp
mp.mp.dps=80
root=Path(__file__).resolve().parent
one=mp.matrix([1,1,1]); pi=one.T/3; I=mp.eye(3); J=one*pi
S=mp.matrix([[0,1,0],[0,0,1],[1,0,0]])
R=mp.mpf(8); a=(R+4*mp.pi/mp.sqrt(3))/2; b=R-a
G=a*(S-I)+b*(S.T-I)
Q=R/2*(S+S.T-2*I) # exact alias null at integer times
# Another reversible CTMC, distinct rates, same stationary distribution.
Q2=mp.matrix([[-3,1,2],[1,-5,4],[2,4,-6]])
E=mp.matrix([['0.2','0.8'],['0.5','0.5'],['0.8','0.2']]); e=E[:,0]
mu=(pi*e)[0]; f=e-mu*one; V=(f.T*f)[0]/3
Ds=[mp.diag(E[:,i]) for i in range(2)]
assert V==mp.mpf('0.06') or abs(V-mp.mpf('0.06'))<mp.mpf('1e-78')
def cov(K): return (f.T*K*f)[0]/3
def p(K,w):
    out=one.copy()
    for j in reversed(w): out=Ds[j]*K*out
    return (pi*out)[0]
def max_rev(K):
    return max(abs(p(K,w)-p(K,w[::-1])) for n in range(1,6) for w in itertools.product(range(2),repeat=n))
def max_gap(K,L):
    return max(abs(p(K,w)-p(L,w)) for n in range(1,6) for w in itertools.product(range(2),repeat=n))
def fmt(x): return mp.nstr(x,18)
rows=[]
for t in map(mp.mpf,['0.02','0.5','1','1.02','1.25','1.5','2']):
    K=mp.expm(t*G); K2=K*K; c1=cov(K); c2=cov(K2)
    defect=V*c2-c1**2
    ex1=V*mp.exp(-12*t)*mp.cos(2*mp.pi*t)
    ex2=V*mp.exp(-24*t)*mp.cos(4*mp.pi*t)
    exd=-V**2*mp.exp(-24*t)*mp.sin(2*mp.pi*t)**2
    assert max(abs(c1-ex1),abs(c2-ex2),abs(defect-exd))<mp.mpf('1e-74')
    # The two positive-lag covariances are directly visible from length 2/3 words.
    assert abs(c1-(p(K,(0,0))-mu**2))<mp.mpf('1e-74')
    assert abs(c2-(sum(p(K,(0,j,0)) for j in range(2))-mu**2))<mp.mpf('1e-74')
    for L in (mp.expm(t*Q),mp.expm(t*Q2)):
        cL1=cov(L); cL2=cov(L*L)
        assert cL1>0
        assert V*cL2-cL1**2>-mp.mpf('1e-73')
    if t in (1,2):
        assert max_gap(K,mp.expm(t*Q))<mp.mpf('1e-74')
        assert abs(defect)<mp.mpf('1e-74')
        decision='exact alias; neither test separates'
    elif t in (mp.mpf('0.5'),mp.mpf('1.5')):
        assert c1<0 and max_rev(K)<mp.mpf('1e-74')
        decision='negative lag-one covariance; reversal zero'
    else:
        assert defect<0
        decision='calibrated moment determinant negative'
    rows.append(dict(t=fmt(t),latent_calibrated_V=fmt(V),cov_lag1=fmt(c1),cov_lag2=fmt(c2),moment_determinant=fmt(defect),normalized_defect_c2_minus_c1_sq_over_V=fmt(defect/V),max_word_reversal_length_le5=fmt(max_rev(K)),decision=decision))
with (root/'KN01_clock_checks.csv').open('w',newline='') as h:
    w=csv.DictWriter(h,fieldnames=rows[0]); w.writeheader(); w.writerows(rows)
# GT04-08 external potential flow vs GT02-19 autonomous phase connection.
x,y,j=sp.symbols('x y J',real=True); xvec=sp.Matrix([x,y]); coords=(x,y)
shape={}
for name,A in [('dilation',sp.eye(2)),('trace_zero_shear',sp.diag(1,-1))]:
    v=A*xvec; q=(xvec.T*A*xvec)[0]/2; inertia=sp.expand((v.T*v)[0]); den=j+inertia
    conn=v/den
    curl=sp.factor(sp.diff(conn[1],x)-sp.diff(conn[0],y))
    assert sp.Matrix([sp.diff(q,k) for k in coords])==v
    assert inertia==x*x+y*y
    shape[name]={'A':str(A),'I':str(inertia),'v_curl':str(sp.diff(v[1],x)-sp.diff(v[0],y)),'connection_curl':str(curl)}
    if name=='dilation':
        assert curl==0
        assert all(sp.simplify(sp.diff(sp.log(den/j)/2,k)-conn[i])==0 for i,k in enumerate(coords))
    else:
        assert sp.simplify(curl-4*x*y/den**2)==0
        assert curl.subs({x:1,y:1,j:1})==sp.Rational(4,9)
result={'precision_decimal_digits':mp.mp.dps,'status':'passed','clock_rows':len(rows),'word_marginal_checks':'passed','two_reversible_CTM_controls':'passed','integer_alias_controls':'passed','half_integer_reversal_controls':'passed','shape':shape,'scope':'finite algebra/numerical checks of inherited models, not full proof or experimental data'}
(root/'KN01_checks.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(result,indent=2));print((root/'KN01_clock_checks.csv').read_text())
