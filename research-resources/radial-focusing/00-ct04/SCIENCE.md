# P11-CT04 — Matter-coupled null-cone reduction, focusing spectrum and charged sewing

## 0. Scope and result map

The starting point is Chandrasekaran, *An algebraic quantization of gravity from the null cone*, arXiv:2611.34924v1 (2026-11-25), especially §§3.2–3.6, 4.1–4.3 and 5.2. This is a constructive extension of its area-coordinate reduction and corner sewing, not a proof or disproof of its full four-dimensional quantization, area entropy, or finite-dimensional causal-diamond claim. The new construction has three distinct levels:

1. A finite-G classical null radiative and gauge-edge reduction for Einstein–Yang–Mills coupled to real or complex scalars, with an exact Wilson-line sewing identity. The scalar/gauge stress sources the same Raychaudhuri constraint. We keep the gravitational cut geometry and angular frames fixed when using the radiative symplectic chart. We do not eliminate all transverse gravitational constraints in the general angular theory.
2. An exact all-radial-mode quantum kinematics of the logarithmic focusing observable in spherical symmetry and in a separate polarized toroidal sector. The focusing spectrum is a Bessel spectrum, with finite-rank bounded-focusing projections in a chosen normal-ordered Fock representation at fixed electric flux (if present). This is not a quantization of the full evolution off the null hypersurface.
3. A different, exactly solvable symplectic family of disjoint charged radial pulses. A countably infinite family permits a joint quantum clock, Gauss law and transverse expansion, with associative quantum gauge/optical sewing between pulses. A finite clock and a physical transverse corner condition together give a finite-rank sector, without imposing a finite number of radial pulse modes or a flux cutoff. This family is not the full radial field representation from level 2, nor is it an invariant subspace of the full gravitational dynamics. Its positive commuting renormalized local focusing is a special property of the family.

All claims are conditional on the stated cut data and regular area-coordinate chart. No claim about the actual full physical Hilbert space of arbitrary causal diamonds follows from the special sectors. Set c=1; retain G and hbar. Use a compact gauge group K with a positive Ad-invariant Lie algebra inner product < , > and an orthogonal real scalar representation (a complex unitary representation is viewed as real).

## 1. Physical parent action and matter-coupled focusing

Use the torsion-free Einstein sector of the original first-order action, now coupled to Yang–Mills and minimally coupled scalars. In metric notation the action is

    I = ∫ √-g [(R-2Λ)/(16πG) - <F_ab,F^ab>/(4g_YM²) - (D_a φ,D^a φ)/2 - V(φ)].

The connection convention is D=d+A, F=dA+A∧A, and under k(x)∈K, A→kAk^-1-dk k^-1, φ→kφ. There is no chiral fermion anomaly in this model. Realistic Higgs/fermion content, running couplings and anomaly cancellation are additional problems.

On a smooth null hypersurface N choose affine generators ℓ=∂_u, cut coordinates y, and write q_AB=r² qbar_AB with the determinant of qbar fixed relative to a reference area form μ0. The scale r can depend on u and y. Fix the orientation giving the scalar characteristic potential +∫ r²(D_uφ,δφ)du μ0. For a regular expanding segment r_-(y)>0 and p=∂_u r>0, use the original area coordinate v=r/r_S(y); endpoints v_-,v_+ are fixed in this chart. For ℓ-normalized shear the exact Einstein null constraint is

    r_uu = -r[(qbar_u)^AB qbar_AB,u /8 + 4πG T_uu].

Here raising the variation indices means two contractions with qbar^-1 (not differentiating its inverse). This follows from θ=2p/r, σ_AB=r² qbar_AB,u/2 and the null Einstein equation. The potential and cosmological constant make no direct contribution to T_uu. The gauge field stress on N is

    T_vv = (D_v φ,D_v φ) + g_YM^-2 q^AB <F_vA,F_vB>.

In particular the component of the electric field normal to the cut does not directly appear in this null flux: in the null frame the F_ℓn contribution drops out on contraction because F_ℓℓ=0. It will appear in the transverse constraint (section 5).

With p(v_-)=p_->0, conversion to area coordinate gives

    d log p/dv = -v[(qbar_v)^AB qbar_AB,v/8 + 4πG T_vv],
    Xi(v) = ∫_{v_-}^v s[(qbar_s)^AB qbar_AB,s/8 + 4πG T_ss] ds,
    p(v)=p_- exp[-Xi(v)],
    D(v) := p_- (u(v)-u(v_-)) = r_S ∫_{v_-}^v exp[Xi(s)] ds.

This extends original eqs. (3.25–3.27) directly and is nonperturbative in the finite classical data and G. The coordinate derivative T_ss uses v, not affine u. At fixed angles the optical data F=Xi(v_+), D=D(v_+) compose by (F1+F2,D1+exp(F1)D2), in physical r coordinate or consistently rescaled area coordinates. The rescaling of p on the intermediate cut is essential. Z05 already obtained this classical optical law; its new use below is with actual matter stress and Gauss/cross focusing, and then a specified quantum representation.

## 2. Exact gauge-edge reduction on N, including non-Abelian transport

### 2.1 Pullback of the symplectic potential

Let E and C^A denote the cut density coefficients conjugate to A_v and A_A in the oriented null potential (densities relative to μ0). For constant kinetic coupling in adapted coordinates C^A=g_YM^-2 qbar^AB F_vB. E is the signed normal electric displacement density; this definition fixes its sign, and only its squared norm enters the electric energy. The matter potential is

    Θ_m=∫ dv μ0 [<E,δA_v>+<C^A,δA_A>+r²(D_vφ,δφ)].       (1)

It follows by pulling back the covariant potential of the action, not by treating flux as an external parameter. Define the Lie algebra valued J by <J,ξ>=r²(D_vφ,ξφ). An infinitesimal gauge variation δA=-Dξ, δφ=ξφ in (1), integrated by parts in v and on closed cuts, gives

    Θ_m(δ_ξ)=-[∫ μ0<E,ξ>]_-^+ + ∫ dv μ0 <D_vE+div_A C+J,ξ>.

The null Gauss equation is D_v E+div_A C+J=0; div_A includes the density divergence with respect to μ0. The gauge direction is null after inclusion of the endpoint frames: take w_±:cut→K, transforming as w_±→k_± w_±, and add

    Θ_edge=[∫ μ0 <E,δw w^-1>]_-^+.

This is the usual gauge-edge prescription on this null surface, in the spirit of Donnelly–Freidel. It distinguishes a gauge transformation from a relative rotation of the physical cut frame.

### 2.2 Wilson transport, radiative variables and exact constraint solution

Let W(v) be the parallel transporter with initial frame w_-, i.e. W'=-A_v W, W(v_-)=w_-. Define

    X=W^-1φ,  B=W^-1 A W+W^-1 dW,  B_v=0,
    E~=Ad(W^-1)E, C~=Ad(W^-1)C, h=w_+^-1 W(v_+).

These variables are invariant under simultaneous physical gauge transformation of bulk and frames. C~^A=g_YM^-2 qbar^AB ∂_v B_B. If a=W^-1 δW then W^-1 δA W=δB-D_B a and W^-1δφ=δX+aX. Substitution in (1), and the Gauss equation, give the *exact* equality

    Θ_m+Θ_edge = Θ_rad,m -∫_{S_+} μ0 <E~_+, h^-1 δh>,             (2)
    Θ_rad,m = ∫ dv μ0 [<C~^A,δB_A>+r²(X',δX)].

At the inner endpoint W=w_- so there is no residual relative holonomy. The sign in (2) corresponds to the body momentum L=-E~_+. If the cut data include a charge on the inner boundary, it is fixed by

    E~(v)=E~_+ + ∫_v^{v_+} (div_B C~ + J~) ds,
    <J~,ξ>=r²(X',ξX).                                           (3)

This gives the precise joint radiative/edge degrees of freedom and solves this Gauss constraint, including noncommuting gauge frames. The radiative potential is not asserted to be a trivial product of Darboux coordinates; C~ depends on the physical shear qbar.

The gravitational contribution on a fixed r(y,v), fixed angular/frame chart has shear term

    Θ_rad,g=(16πG)^-1∫ dv μ0 r²/2 (qbar')^AB δqbar_AB,

as in the null potential of the original paper, in addition to gravitational corner terms. The Einstein kinetic contribution is unchanged by the matter action; the expansion/lapse are determined by the *matter-coupled* constraint in §1. Fixing the cut metric determinant and working in a fixed adapted chart removes variations of log r²; exact variations do not affect the radiative symplectic form. This is not the complete moving-cut gravitational symplectic reduction. In particular the normal-frame and angular edge terms of original eqs. (3.41–3.42) must still be retained for variable frames and cuts. No commutation of the physical time evolution with fixed-radius kinematic restrictions is assumed.

For gauge-singlet moduli with invariant gauge kinetic f(φ)>0 and topological angle θ(φ), the same derivation uses the oriented displacement f*F-θF in place of g_YM^-2 *F (and the corresponding E,C). The stress depends on f, not directly on θ. This is a direct classical interface with CQ03's effective displacement and scalar moduli, not a construction of its chiral matter or full compactification spectrum.

### 2.3 Sewing across a shared cut

Consider two consecutive segments 01 and 12 of a common regular null generator chart. Match the actual induced fields, geometry and normal displacement after gauge-frame transport at the cut. When the global transporter of 02 is used, on the second segment W_g=W_2 h_1, so

    h_02=h_2 h_1,  X_g=h_1^-1 X_2,
    B_g=h_1^-1 B_2 h_1+h_1^-1 d h_1.

Let a1=h1^-1δh1 and E_g=Ad(h1^-1)E~_2 on segment 2. Changing the frame of its radiative potential gives

    Θ_rad,2 = Θ_rad,g,2 + ∫_2 dv μ0 <div_B C_g+J_g,a1>
              = Θ_rad,g,2 - ∫ μ0 <E_g(v_2)-E_g(v_1),a1>.

Use the matching E_g(v_1)=E~_1(v_1). In the sum of (2) for both segments, the internal term cancels. Maurer–Cartan composition gives exactly the global potential

    Θ_m,ext,01+Θ_m,ext,12 = Θ_rad,g,02 - ∫ μ0 <E_g(v_2),(h2 h1)^-1δ(h2 h1)>.

The non-Abelian ordering and conjugation are essential. Thus optical composition and physical gauge-charge composition coexist in the same matter-coupled null geometry; multiplying an arbitrary radiation overlap while resetting edge flux would not be this theory. This establishes gauge-sector sewing at fixed matched geometry; it is not a proof of diffeomorphism-independent Lorentzian gravitational amplitudes on general cobordisms.

### 2.4 Quantum compact gauge gluing (finite angular group)

For a finite number of cut cells, or a single spatially constant compact K, quantize the edge as L²(K, normalized Haar). Suppose the downstream radiative Hilbert space carries an actual unitary K representation U (this is supplied explicitly for the Abelian scalar sectors below, not assumed for the full interacting continuum YM). The intermediate frame rotation changes (h1,h2)→(k^-1 h1,h2 k), and acts on the downstream radiative variables by the same gauge-frame rotation. On vector-valued wavefunctions the corresponding representation is R(k)Ψ(h1,h2)=U(k)Ψ(k^-1 h1,h2 k). Then

    (I Φ)(h1,h2)=U(h1) Φ(h2 h1)

is an isometry from L²(K;H_rad,1⊗H_rad,2) onto the invariant subspace: norm follows from Haar invariance and the change of coordinates (h1,h2)→(h1,h2 h1); invariance and surjectivity follow by undoing U(h1) in these coordinates. For three segments the corresponding factors are U_2(h1), U_3(h2 h1) and the final h3 h2 h1, independent of the grouping. This gives exact associative gauge-edge sewing and avoids inserting an unrestricted trace. It does not make an infinite-dimensional continuum Map(S,K) into a compact group with a normalized Haar measure, and does not establish the full gravitational/corner GNS representation.

## 3. A solvable full radial quantum focusing spectrum at finite G

### 3.1 Exact radial reduction, including a propagating gravitational polarization

Two distinct symmetry sectors of the same local Einstein–Maxwell–scalar type action will be useful. (a) spherical cuts q_AB=r² q_round with reference area V0=4π, a homogeneous complex scalar X=φ1+iφ2, radial U(1) electric field (no magnetic sector in this construction). The shear vanishes. (b) flat compact toroidal cuts with commuting hypersurface-orthogonal translations, q_AB=r² diag(e^{2β},e^{-2β}), homogeneous matter and radial U(1), reference area V0. This has one real propagating polarized gravitational variable β. It is a capped null slab, not a spherical cone with a regular vertex. The exact shear contribution to Xi in (b) is ∫r β_r² dr and to Θ is V0/(4πG)∫r² β_r δβ dr. Thus the field X_g=β/√(4πG) has exactly the same characteristic symplectic and log-focusing normalization as one real scalar, even for finite classical shear β (not a linearization of the metric).

Fix physical cut radii 0<a<b and fixed homogeneous frames, and set radiative real fields X_I(a)=X_I(b)=0. The phase space contains all real H^1_0(a,b) radial profiles for each I (smooth profiles are dense); no finite mode truncation at this stage. The fixed-radius characteristic radiative form and total focusing are

    Θ = V0 ∑_I ∫_a^b r² X_I' δX_I dr,
    F = log(p_a/p_b)=4πG ∑_I ∫_a^b r (X_I')² dr.                (4)

There are d=2 real scalar components in (a); in (b) d=3 including neutral shear. The radial Coulomb displacement is a separate edge degree of freedom; scalar charge is reconstructed by (3). A mass/potential would not directly contribute to the focusing but would alter the transverse equations below. We take massless potential-free scalars there.

### 3.2 Exact diagonalization (not an imposed particle cutoff)

For one real component, set x=r X and z=r²/2, z_0=a²/2,z_1=b²/2, L_z=z_1-z_0. The boundary conditions are x(z_0)=x(z_1)=0. Integration by parts (endpoint terms vanish) yields

    Ω(f,g)=2V0 ∫_{z_0}^{z_1} f' g dz,
    F[x]=4πG ∫ (|x'|²-|x|²/(4z²)) dz.                          (5)

For the second identity the original positive square becomes ∫(x'-x/(2z))². Let L=-∂_z²-1/(4z²) with Dirichlet endpoints. Its form is strictly positive: a zero of the square requires x=C√z, incompatible with both Dirichlet conditions except x=0. On the compact interval z_0>0 this form is coercive on H^1_0. Let a(f,g)=8πG∫(f'g'-fg/(4z²)) be the real Hilbert metric. The bounded compact skew-adjoint operator B defined by a(Bf,g)=Ω(f,g) is injective: Ω(f,g)=0 for all g implies f'=0 hence f=0. Compactness follows from the compact embedding H^1_0→L², the adjoint embedding and bounded derivative into L². Its complexification has an orthonormal spectral basis with nonzero eigenvalues ±iλ_n. With γ=4πG/V0, the eigenvalue equation is iλ γ Lf=f'.

Set f(z)=exp[i z/(2γλ)] y(z). Substitution gives

    L y = k² y,   k=1/(2γ|λ|),   y(z_0)=y(z_1)=0.

Conversely every Dirichlet eigenfunction of L yields the two eigenvectors of B by the phase transformation, so no radial eigenmodes have been discarded. The positive roots are determined explicitly by

    J_0(k z_0)Y_0(k z_1)-Y_0(k z_0)J_0(k z_1)=0.               (6)

Indeed y=√z times a linear combination of Bessel J_0 and Y_0. Each eigenpair defines a real two-dimensional symplectic plane: for an a-orthonormal real pair, Ω has magnitude λ_n, and F=(a_n²+b_n²)/2 in its coordinates. Rescale the pair by √λ_n with orientation so that {Q_n,P_n}=1. Then F=(Q_n²+P_n²)/(2λ_n), with focusing frequency 2γ k_n. These are frequencies for the Hamiltonian flow of the *geometrical log-focusing observable*, not the physical transverse-time Hamiltonian or graviton scattering dispersion.

Take the corresponding Fock representation of the radial Weyl algebra, with quantum vacuum chosen by these oscillator planes, and define the normal-ordered total operator

    F_hat = ∑_{I=1}^d ∑_{n≥1} 2γ hbar k_n N_{In}.               (7)

The Weyl algebra of classical finite-a-norm data is represented since the canonical rescaling by √λ_n is bounded into the one-particle completion. The normal ordering in (7) removes the divergent zero-point sum; (7) is a particular quantization of the total geometric observable, not a derivation of a covariant renormalized local T_vv or proof of its pointwise positivity. In the complex scalar case U(1) acts orthogonally on the two identical copies, hence unitarily in this Fock representation; the circular modes carry opposite charges q hbar, with an integer q in the compact edge normalization. The total current moment map is the generator of this rotation. It commutes with F_hat. The positive electric charge edge is actually signed and its integer spectrum unbounded unless separately constrained; we do not silently count it as a finite degree of freedom.

### 3.3 Finite-rank bound without finite radial cutoff

The min-max principle gives (πn/L_z)²-1/(4 z_0²) ≤ k_n² ≤ (πn/L_z)²-1/(4 z_1²), and k_1>0. Thus k_n~π n/L_z, increasing without bound. The positive operator (7), defined by its occupation basis, is self-adjoint and every fixed finite upper bound F0 gives a finite-rank spectral projection in the full radial radiative Fock space. Indeed only finitely many n have 2γ hbar k_n≤F0, and each occupation is bounded by F0/(2γ hbar k_1). Equivalently the normalized outgoing expansion operator exp(-F_hat) is compact with finite-rank projection for p_b/p_a≥δ>0. If an external flux is fixed, the charge restriction only lowers the rank. If flux is not fixed the tensor rotor leaves infinite degeneracy; a physical constraint is needed to bound it.

The relevant quantum condition here is a lower bound on the normalized outgoing expansion, not merely an upper bound on affine clock D. At the classical level, a fixed total F concentrated in a narrow interval of width ℓ near b can make D-b+a of order ℓ e^F; take ℓ shrinking exponentially with F to see that a clock cutoff does not by itself bound F for all classical profiles. For general radial Fock fields, partial focusing operators need not commute; normal ordering need not preserve positivity of every local square. We have not constructed an everywhere-defined self-adjoint original exponential clock (original eq. 4.27) on this full representation. The proof in the next section is a different restricted but exactly controllable quantum-clock construction. Neither proves the original full angular causal-diamond finiteness or area-law entropy.

## 4. Countably many localized charged quantum pulses: exact clock and composition

### 4.1 A symplectic family from the actual scalar data, not a new source action

Work in (a) and in radial U(1) gauge, q∈Z with minimal-charge normalization, with compact edge angle h. Choose pairwise disjoint intervals (a_j,b_j) with closures inside (a,b), widths ℓ_j>0, countably many allowed. Fix one real C∞ bump f supported in (0,1) (or smoothly flat at endpoints), nonzero, and k0>0. Let σ_j=±1 and

    g_j(r)= f((r-a_j)/ℓ_j) exp[i σ_j k0 (r-a_j)/ℓ_j],
    X(r)=∑_j z_j g_j(r),   z_j=A_j+iB_j.

Finite classical excitations are smooth radial scalar initial data in (4), and the finite-support symplectic subspace has the natural countable Weyl algebra. We are restricting characteristic data, not assuming this ansatz is preserved by nonlinear transverse time evolution. Disjoint supports give a product of exact two-dimensional symplectic planes. Define

    S_j(r)=V0∫_a^r s² Im(conj(g_j)g_j') ds, S_j=S_j(b),
    I_j(r)=4πG∫_a^r s |g_j'|² ds, S_j≠0.

The real doublet scalar term gives Θ_j=S_j(A_j δB_j-B_j δA_j)+exact, Ω_j=2 S_j dA_j∧dB_j. The U(1) rotation z→exp(iqθ)z has classical moment map qS_j |z_j|²; with the sign choice L=-E~, equation (3) gives L(r)=L_-+q∑ S_j(r)|z_j|². The *same* field contributes Xi(r)=∑ I_j(r)|z_j|² to Raychaudhuri. No independent radiation-source calibration is inserted.

Set canonical Q_j=√(2|S_j|) A_j, P_j=-sign(S_j)√(2|S_j|) B_j. Then |z_j|²=(Q_j²+P_j²)/(2|S_j|). In the positive oscillator representation its Weyl ordered value is hbar(N_j+1/2)/|S_j|. For countably many intervals the unsubtracted vacuum contribution to total focusing is divergent. We choose the explicit mode-vacuum subtraction |z_j|²_ren=hbar N_j/|S_j| for both focusing and current. It gives an honest compact U(1) representation (charges q sign(S_j) hbar N_j) and *positive partial focusing in this family*, since the pointwise squared derivative and current are proportional to the same radial amplitude. This is a defined reduced-sector renormalization, not a covariant stress prescription for the full theory. No transfer of this positivity to arbitrary quantum fields is asserted.

### 4.2 Exactly defined quantum observables and cut gluing

Use the occupation Fock basis of the countable pulse family and an outer rotor flux m∈Z. Write w_j(r)=hbar I_j(r)/|S_j|, j_j(r)=q hbar S_j(r)/|S_j|. All of the following are multiplication operators on this countable orthonormal basis, on their maximal spectral domains:

    Xi_hat(r)=∑ w_j(r)N_j, F_hat=Xi_hat(b),
    D_hat=∫_a^b exp(Xi_hat(r)) dr,
    L_hat(r)=hbar m - ∑ j_j(b)N_j + ∑ j_j(r)N_j.              (8)

The dense finite-support basis has finite values. In particular D_hat is a genuine positive self-adjoint operator in this representation, not just a formal exponential of a distribution. The ordering is nonperturbative within the selected family. In the vacuum sector D=b-a; pulse contributions are never negative. L_+=hbar m; L_-=hbar(m-Q_rad), where Q_rad=∑ q σ_j N_j is integer. Flux through a cut inside a pulse need not be an independent integer rotor in this truncated profile representation; we only sew at cuts between supports.

At a split with pulses in separate segments, the isometry on basis states is

    |m,n_1,n_2> ↔ |m-Q_rad,2,n_1> ⊗ |m,n_2>.

Its image is precisely the subspace with outgoing flux of segment 1 equal to incoming flux of segment 2. This is the Abelian instance of §2.4 with compatible representation convention. The two segment Hamiltonian *observables* F_i and D_i in (8) commute on this image and satisfy the exact operator relations F=F1+F2 and D=D1+exp(F1)D2. Thus the same clock spectral projection can be imposed before or after this charge sewing, provided the composed D, rather than two unrelated local clock cutoffs, is used. Repeated splits between supports are associative. Gravitational frame and cut matching beyond the fixed data are not quantized in this identity.

### 4.3 Clock bound itself selects finitely many radiative states, without assuming a common final vacuum collar

For any j and r≥a_j+ℓ_j/2, the scaled profiles give

    w_j(r) ≥ C/ℓ_j,
    C= [4πG hbar a/(V0 k0 b²)] [∫_0^{1/2}(f'^2+k0² f²) dx / ∫_0^1 f² dx] >0,

where the chosen bump has nonzero first-half derivative/field. Consequently on any joint occupation state,

    D ≥ (ℓ_j/2) exp(C N_j/ℓ_j).

For fixed D≤D0, N_j≥1 is impossible for sufficiently small ℓ_j, since ℓ exp(C/ℓ)→∞. The disjoint intervals have total length at most b-a; only finitely many have width above any positive threshold. For each eligible j its N_j is bounded by ℓ_j log(2D0/ℓ_j)/C. Hence the rank at fixed outer flux is finite *even with countably many available independent radial pulses*, and without imposing any ad hoc occupation or frequency cutoff. This is not the full radial sector of §3; it is an explicit case in which the quantum clock program itself works. Since each eligible interval ends strictly before b and the eligible set is finite, there exists r_c<b after every eligible pulse; for all allowed states Xi and L are constant on [r_c,b]. This common effective vacuum collar is a consequence of the clock cutoff for this family, rather than a uniform collar assumption.

## 5. Transverse geometry, electric flux and a joint finite-rank sector

The physical problem remaining in (8) is that clock focusing does not constrain a constant radial electric charge. Instead of fixing m by hand, use the *other* null Einstein equation. In spherical symmetry let h_ab be the 2D orbit metric; ℓ,n are null and ℓ·n=-1, ℓ affinely parametrized. Let p=ℓr>0, k=n r. Spherical symmetry implies ∇_ℓ n=0 for the normalized transverse radial null vector, so ℓ(k)=∇_ℓ∇_n r. The exact 2D Einstein projection is

    G_ℓn=(2/r) ℓ(k) + (1-(∇r)²)/r²,   (∇r)²=-2pk.

Therefore

    d(r k)/du = -(1-Λr²)/2 + 4πG r² T_ℓn.                  (9)

For a massless minimally coupled homogeneous scalar with zero potential T_ℓn=0 (the two radial derivative terms cancel against the trace). For a radial electric field with cut flux L (absolute electric displacement) and kinetic coupling g_YM²,

    T_ℓn=g_YM² L²/(2 V0² r⁴).

This normalization follows from L=±V0 r² E_phys/g_YM² and electric energy E_phys²/(2g_YM²). With Π(r)=p_a r k(r) boost invariant under the common affine renormalization, (9) becomes

    Π(b)-Π(a)=∫_a^b e^{Xi(r)}[-(1-Λr²)/2 + C_E L(r)²/r²] dr,
    C_E=2πG g_YM²/V0² >0.                                    (10)

This is a real constraint of the parent theory, not a prescribed clock-charge response. It also shows why electric flux does not vanish from the physical geometric data just because it is absent in T_ℓℓ. In the polarized flat-torus sector replace 1 by the reference curvature 0: the anisotropy contribution to G_ab on the orbit space is -2β_aβ_b+h_ab(∇β)², whose ℓn contraction vanishes. For the finite-rank construction we use the spherical sector and V0=4π. The radial equations reconstruct p(r), L(r) and k(r) for positive r; additional characteristic data on a transverse surface and equations for their actual time evolution are required for a full spacetime solution. This construction does not evolve beyond the regular null slab.

The pulse algebra (8) admits the diagonal quantization of Π(b) via (10) with prescribed Π(a); this product ordering is exact because all operators commute in this profile family. Define Π_hat(b) by its values on the occupation/flux basis. At the classical level (10) has the same normalized concatenation rule as D. Let C_i be its integral on segment i normalized with p_i,start. Then Π_out=Π_in+C1+exp(F1)C2; when changing the base normalization for the second segment its starting Π is exp(-F1) times the first outgoing normalized Π. The same identity holds on the joint diagonal algebra. Thus (F,D,C,L) are a physical set of compatible optical/transverse transfer data with exact composition and charge matching. A cutoff on Π is a restriction on the resulting combined geometry, not an artificial reset of the inner normalization at a cut.

Take any fixed finite Π(a)≥-B0, B0≥0; impose D_hat≤D0 and Π_hat(b)≤0. The second condition says the transverse expansion at the final cut is nonpositive in this expanding chart. It is a geometric admissibility restriction, not a proof that the entire interior is nontrapped. Set MΛ=max(0,sup_{[a,b]}(1-Λr²)). By (10), on the joint spectral subspace

    C_E ∫_a^b e^{Xi} L(r)²/r² dr ≤ B0+MΛ D0/2.

Use §4.3's common effective vacuum collar, where L(r)=hbar m and e^Xi≥1. Then

    (hbar m)² ≤ (B0+MΛ D0/2)/(C_E (1/r_c-1/b)).               (11)

This is a finite bound on the compact edge rotor derived from an actual second Einstein constraint and the clock, not an assumed electric-charge cutoff. Combining with the radiative bound proves finite rank of the simultaneous (D, Π(b)) spectral restriction in this specified infinitely-many-mode pulse representation with prescribed/bounded inner corner. This extends the positive finiteness mechanism to a physically charged example. It does not count angular modes or dynamical gravitational corners and cannot prove a full causal-diamond Hilbert-space dimension. In particular if Π(a) is allowed arbitrarily negative or the final geometric restriction is removed, the above charge bound no longer follows. For arbitrary angular radiation or the full radial Fock of §3, renormalized local operators may be noncommuting; (8–11) cannot simply be promoted to that representation.

Consistency check in electro-vacuum with Xi=0: RNdS has f(r)=1-2GM/r+Gg_YM² L²/(4πr²)-Λr²/3; Π(r)=-r f(r)/2. Differentiation gives exactly (10). The sign and coefficient of the electric contribution are therefore independently fixed by the physical solution. This check does not constitute an independent proof of the general quantum model.

## 6. Scientific significance and remaining problems

This directly addresses the original project's most important opportunity: quantum and gravitational observables of actual matter and geometry should use the same constrained phase space and meaningful boundary data. The exact non-Abelian Wilson/gluing identity shows which gauge degrees of freedom must accompany the gravitational edge data. The Bessel spectrum shows a positive *constructive* quantum-focusing selection mechanism in a complete radial characteristic field family; it includes a neutral gravitational polarization in the toroidal sector. The commuting pulse construction goes further in another representation and realizes exact matter/edge quantum sewing with a finite clock sector and a genuine transverse Einstein charge constraint. These are neither a repeated audit of the original paper's §5.38 nor a completion of its full finite-dimensional-diamond theorem.

Several mathematical components are mature: gauge edge modes (Donnelly–Freidel, arXiv:1601.04744), characteristic Einstein–Maxwell–scalar radial hierarchies (Mädler et al., arXiv:2503.24162 and Bridera et al., arXiv:2606.13636), Weyl/oscillator representations, Bessel eigenproblems and compact-group invariant sewing. The scientific candidate here is the precise combination in the original area-coordinate null reduction, its exact finite-G focusing spectrum, and the charged positive clock construction. We have not exhausted the literature or certified priority. Original paper's full quantum nonlinear radiative chart, normal/angle edge algebra, area spectrum, admissible physical state evolution, covariant stress renormalization, anomaly-free chiral gauge fields and complete causal-diamond gluing remain open for this extension. The distinct Fock choices in §§3 and 4 must not be identified without proving a compatible embedding/continuum construction; bounded clock projections in one are not a proof of bounded clock projections in the other. Nor should the positive-expansion chart be continued through p=0; CQ01's affine/double-null construction can guide a different patch there.

Most important next theoretical opportunity: formulate the matter-inclusive transverse physical Hamiltonian on the common constrained phase space and determine whether its quantum evolution and overlap maps carry the same physical corner/clock sectors, including noncommuting stress and genuinely variable geometry. If a realistic low-derivative compactification supplies the moduli and gauge kinetic data, §2.2 is a concrete shared boundary interface; it does not automatically supply quantum chiral fermions or a unified UV completion. This is a viable direct continuation of the Chandrasekaran theory, rather than a new isolated counterexample or a requirement to preserve all of its claims.

## 7. Actual numerical witnesses

See replay.py and results.json. These checks are separate from the proofs. Bessel roots were computed from (6), compared with the independent compact skew-form Galerkin problem using sine functions (up to 256). Forty random SU(2) finite profile/frame configurations test the actual Gauss sewing potential in the homogeneous angular case; the analytic proof allows angular dependence, the numerical check does not. The charged-clock test enumerates finitely many allowed occupation and rotor labels for specified smooth pulse shapes; it includes an analytic exclusion of a possible infinite shorter-width tail, quadrature for D and Π, and the RN electro-vacuum check. Reported enumeration is a numerical witness (not an interval-certified exact rank); finite rank itself is an analytic result. The first attempted enumeration used a loose tail bound and then too small a G producing an oversized numerical loop; the final witness uses an independently excluded sufficiently short tail and larger illustrative G, no change to analytic statements. There is no claim of real physical coupling fit or independent formal proof.
