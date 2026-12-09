"""Independent local rechecks of previously specified finite witnesses only.
Usage: python recheck.py PATH_TO_EXTRACTED_KU04_ENTRY
Dependencies: numpy, mpmath, sympy. No network, no original code execution.
"""
import numpy as np
import mpmath as mp
import sympy as sp
import json, pathlib, sys, hashlib
src=pathlib.Path(sys.argv[1]); out={}
cp=json.loads((src/'sources/202/cp/results.json').read_text()); sc=json.loads((src/'sources/201/strongcp/results.json').read_text())
G=np.array([[1,.3,-.4j],[.3,1,.3],[.4j,.3,1]],complex)
V=np.linalg.cholesky(G).conj().T
I=np.eye(3,dtype=complex); O=np.zeros((3,3),complex)

def M(e,p,phase=0,eta=0):
    K=V@np.diag([1,e**(p/2),e**p]); l=e**6;r=e**4
    return np.block([[O,l*I,O],[r*I,eta*I,K],[O,K.conj().T,np.exp(1j*phase)*I]])
def light(m):
    u,s,vh=np.linalg.svd(m); ix=np.argsort(s)[:3]; return s[ix],u[:3,ix],vh.conj().T[:3,ix]
def currents(mu,md):
    su,ul,ur=light(mu);sd,dl,dr=light(md)
    return su,sd,ul.conj().T@dl,ur.conj().T@dr

def quartet(W): return float((W[0,0]*W[1,1]*W[0,1].conj()*W[1,0].conj()).imag)
# full nine-dimensional, same CP202 point, exact biunitary equivalence
b=cp['CQ81_independent_local_mass_phase']; e=b['epsilon']; phi=np.arcsin(b['c5_M_over_cutoff']);
U_L=np.kron(np.diag([1,np.exp(-1j*phi),1]),I); U_R=np.kron(np.diag([np.exp(-1j*phi),1,np.exp(-1j*phi)]),I)
ma=[M(e,p) for p in (2,1)]; mb=[M(e,p,phi) for p in (2,1)]
a=currents(*ma); bb=currents(*mb)
rephase=max(np.max(np.abs(U_L.conj().T@q@U_R-p)) for p,q in zip(ma,mb))
pole_diff=max(np.max(np.abs(np.linalg.svd(p,compute_uv=False)-np.linalg.svd(q,compute_uv=False))) for p,q in zip(ma,mb))
angle=float(np.angle(np.prod([np.linalg.slogdet(x)[0] for x in mb])/np.prod([np.linalg.slogdet(x)[0] for x in ma])))
assert rephase<1e-14 and pole_diff<1e-13 and abs(angle-6*phi)<1e-13
assert abs(quartet(a[2])-b['J_left'][0])<1e-11 and abs(quartet(bb[2])-quartet(a[2]))<1e-11
assert abs(quartet(a[3])-b['J_right'][0])<1e-11 and abs(quartet(bb[3])-quartet(a[3]))<1e-11
out['same_tree_spectrum_different_theta']={'epsilon':e,'phi':phi,'rephasing_max_error':rephase,'max_all_singular_value_difference':pole_diff,'J_L':[quartet(a[2]),quartet(bb[2])],'J_R':[quartet(a[3]),quartet(bb[3])],'theta_displacement':angle,'abs_current_element_difference':[np.max(np.abs(np.abs(x)-np.abs(y))) for x,y in zip(a[2:],bb[2:])]}
# actual original generation labels: eigenvalues K Kdagger descending, precision for tiny poles
mp.mp.dps=70
Gm=mp.matrix([[1,mp.mpf('.3'),-mp.mpc(0,'.4')],[mp.mpf('.3'),1,mp.mpf('.3')],[mp.mpc(0,'.4'),mp.mpf('.3'),1]])
Vm=mp.cholesky(Gm).H; e=mp.mpf(1)/16; residue=3/(16*mp.pi**2); l=e**6; r=e**4
out['real_mass_direction']={}
for f,p in [('u',2),('d',1)]:
    K=Vm*mp.diag([1,e**(mp.mpf(p)/2),e**p]); ev=sorted(list(mp.eighe(K*K.H,eigvals_only=True)),reverse=True)
    cases=[]
    for eta in [mp.mpf(0),residue]:
        m=[min(mp.svd(mp.matrix([[0,l,0],[r,eta,mp.sqrt(v)],[0,mp.sqrt(v),1]]),compute_uv=False)) for v in ev]
        ratios=[float(x/m[-1]) for x in m]; cases.append({'eta':float(eta),'light_poles':[float(x) for x in m],'ratios_original_labels':ratios})
        orig=sc['additive_mass_witness']['flavors'][f]['light_poles_computed_from_deformed_tree_matrix'][str(float(eta)) if eta==0 else '0.018997721932938333']['relative_to_third_original_generation']
        assert np.allclose(ratios,orig,rtol=1e-8,atol=1e-12)
    out['real_mass_direction'][f]={'eta_over_smallest_original_Schur_eigenvalue':float(residue/ev[-1]),'cases':cases}
# exact determinant independence of eta and k in each block
ls,rs,ks,ms,es=sp.symbols('l r k M eta'); mat=sp.Matrix([[0,ls,0],[rs,es*ms,ks],[0,ks,ms]])
assert sp.expand(mat.det()+ls*rs*ms)==0
out['real_mass_direction']['determinant']=str(mat.det())
# residual portal positivity at the original rho; loop integral itself not rerun
out['CP201_scalar_portal']={}
for key in ['baseline','matched_quartet']:
    k=sc['cases'][key]; z=sc['cases'][key+'_with_portal']; rho=z['portal_rho']; H=np.array([[1,0,rho],[0,1,rho],[rho,rho,1]])
    assert np.min(np.linalg.eigvalsh(H))>0
    out['CP201_scalar_portal'][key]={'residual_quadratic_eigenvalues':np.linalg.eigvalsh(H).tolist(),'zero_momentum_mass_indicator_ratio_from_saved_data':abs(z['total_zero_momentum_diagnostic']/k['total_zero_momentum_diagnostic']),'same_J_in_saved_data':k['weak_charged_current_quartet']==z['weak_charged_current_quartet'],'direct_theta_saved_18_nodes':[k['total_direct_theta']['18'],z['total_direct_theta']['18']],'direct_theta_abs_ratio_from_saved_data':abs(z['total_direct_theta']['18']/k['total_direct_theta']['18']),'saved_grid_12_to_18_relative_change':[abs(q['total_direct_theta']['18']-q['total_direct_theta']['12'])/abs(q['total_direct_theta']['18']) for q in (k,z)]}
# Cauchy full holomorphic color product in CP202 (up to real sign). Work high precision with actual stated alpha,d,tau points; use L ratios from CP201 threshold.
out['Cauchy_color_matching']={}; ds=[mp.mpf(2),mp.mpf(3),mp.mpf(4)]; alpha=mp.sqrt(mp.mpf(27)/8); signs=[alpha,mp.mpf(0),-alpha]; B=[mp.mpf('-.5'),mp.mpf(1),mp.mpf('-.5')]; one=mp.matrix([1,1,1]);
for key,c in cp['three_generation_color_thresholds'].items():
    # rational angle at pi/2, 2pi/3 exactly, not truncated float
    ang={'color_aligned_input':2*mp.pi/3,'exact_CP_hidden_pi_branch':mp.pi/2}.get(key,mp.mpf(str(c['arg_tau'])))
    tau=mp.mpf('.04')*mp.exp(1j*ang); X=mp.exp(1j*mp.mpf(str(c['arg_X']))); V0=X/tau
    a=[q*tau for q in signs]; C=mp.matrix([[1/(ai+dj) for dj in ds] for ai in a]); r=C**-1*one; v=C.T**-1*one
    # Common positive factor of Lambda_i irrelevant to mixing ratios and invariant; cube root of exact threshold ratio.
    A=[X*q for q in signs]
    LL=[]
    for i in range(3):
        z=mp.fprod([dj*V0+A[i] for dj in ds])*mp.fprod([X*(2+(B[i]+B[j])/2)/(A[i]-A[j])**2 for j in range(3) if i!=j])
        LL.append(mp.root(z,3))
    L=mp.diag(LL); h=mp.mpf(1); sigma=1
    trip=mp.matrix(4); 
    for i in range(3):
        for j in range(3): trip[i,j]=-h*L[i,i]*C[i,j]
        trip[i,3]=h*L[i,i];trip[3,i]=h*X
    trip[3,3]=h*X*(5*sigma-sum(ds))
    Y_u=mp.diag([X*v[i]/LL[i] for i in range(3)]);Y_d=-(h/V0)*L*C*mp.diag(r)
    identity=mp.det(C)**2*mp.fprod(v)*mp.fprod(r)
    color=mp.det(trip)*mp.det(Y_u)*mp.det(Y_d)/(X*mp.fprod(LL))
    # exact real positive factor 5 sigma h^7 for this convention
    assert abs(identity-1)<mp.mpf('1e-56')
    assert abs(color/(5*sigma*h**7*tau**3)-1)<mp.mpf('1e-55')
    # normalize phase, leading K; eigenvectors use up ascending mass indices.
    uu=np.array([complex(Y_u[i,i]) for i in range(3)]); dd=np.array([[complex(Y_d[i,j]) for j in range(3)] for i in range(3)]); d_u=np.argsort(abs(uu)); dl,sv,_=np.linalg.svd(dd); ck=dl[d_u,:][:,np.argsort(sv)]
    deg=abs(np.sort(abs(uu))[0]-np.sort(abs(uu))[1])<1e-10*max(abs(uu))
    J=None if deg else quartet(ck)
    if c['unit_K_CKM_quartet'] is not None: assert abs(J-c['unit_K_CKM_quartet'])<1e-11, (key,J,c['unit_K_CKM_quartet'])
    assert deg==c['unit_K_up_degenerate']
    out['Cauchy_color_matching'][key]={'Cauchy_identity_abs_error':float(abs(identity-1)),'relative_color_product_error':float(abs(color/(5*sigma*h**7*tau**3)-1)),'theta_principal':float(mp.arg(color)),'J_unit_K':J,'up_degenerate':bool(deg)}
# PQ portal symbolic determinant and supplied finite soft amplitude, AF bookkeeping.
a,b,c,d,t,lam=sp.symbols('a b c d t lambda'); m=sp.Matrix([[a,b],[c,d]]); H=(t*sp.eye(2)).row_join(lam*m).col_join((lam*m.adjugate()).row_join(t*sp.eye(2)))
assert sp.expand(H.det()-(t*t-lam*lam*m.det())**2)==0
soft=cp['explicit_allowed_soft_portal_witness']; eta=.1*(1e12/2.4e18)**2; w=33*.001/4*1e36/4; chi=.0755**4; height=2*1e3*w*(9/2)*eta
assert np.isclose(height/chi,soft['independent_soft_harmonic_height_over_chi'])
out['PQ_portal']={'symbolic_det':str(sp.factor(H.det())),'soft_height':height,'chi':chi,'ratio':height/chi,'degree_budget_201_b5_positive':3-1,'after_two_5_pairs_b5':3-2}
# Independent checks of existing CP202 dynamic-parity finite anchors; no new model.
N=1123.36; V0=2e16; mu=1e3; s=N*mu; z=(s/V0)**2; ang=mp.mpf('.62'); zmp=mp.mpf(str(z)); small=mp.arg(1-zmp*mp.exp(1j*ang));
out['dynamic_parity']={'s_GeV':s,'Lambda4_GeV':s/(2*.03),'Lambda2_GeV':np.sqrt(s/(2*.03)*V0),'hidden_mass_proxy_GeV':.03*s,'C5_amplitude_ratio_vs_1_over_V':mu*N*N/V0,'M5_eff_GeV':V0*V0/(mu*N*N),'theta_uncompensated':float(-ang+small),'theta_two_compensating_pairs':float(small),'winding_before':(1-3)//2,'winding_after':(3-3)//2,'b5_before':4,'b5_after_two_5_pairs':2,'b5_if_also_one_10_pair':-1}
# Existing common-heavy-flavor projection (families eq. 7) checked by linear algebra at equal-mass witness only.
# This is a generic identity check, not a new parent theory or a numerical fit.
n=np.array([1.,2.,3.]); n/=np.linalg.norm(n); row=np.r_[n,1.]; _,sval,vh=np.linalg.svd(row.reshape(1,4),full_matrices=True); ker=vh[1:].T; P=ker@ker.T; projected=P[:,3]; unit=projected/np.linalg.norm(projected)
assert np.linalg.norm(row@ker)<1e-14 and abs(P[3,3]-.5)<1e-14
out['families_projection_identity']={'dimension_light_kernel':ker.shape[1],'U_overlap_squared_at_equal_mass':float(P[3,3]),'top_over_chi':float(unit[3]**2),'bottom_over_y':float(abs(unit[3])),'both_source_directions_same':True}

def cast(x):
    if isinstance(x,np.generic):return x.item()
    raise TypeError(str(type(x)))
out['scope']='Finite matrix, algebra and saved numerical-data crosschecks only. No fresh loop integration, no strong K, no new model.'
print(json.dumps(out,ensure_ascii=False,indent=2,default=cast))
