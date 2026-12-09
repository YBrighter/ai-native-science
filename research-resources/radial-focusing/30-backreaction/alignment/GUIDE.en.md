# Nonlinear radial alignment and physical clocks (CP170 alignment)

Later English scientific reading of the [original Chinese manuscript](SCIENCE.zh.md), with selected equations and proof steps translated. The exact equation numbers below refer to that manuscript. It is not a new derivation, a claim of novelty or an independent verification of the continuum proof. Read [CP169 geometry §5](../../20-physical-time/geometry/SCIENCE.md) for the static antecedent; read [CT04 §3](../../00-ct04/SCIENCE.md) for the complete radial focusing spectrum.

## §1. The pressure-difference criterion and the failure of the earlier matter model

In an untrapped spherical annulus use polar-areal gauge

\[
 ds^2=-N^2 C\,dt^2+C^{-1}dr^2+r^2d\Omega_2^2,\qquad
 C=1-2Gm/r>0,\quad F=NC>0.
\]

Here `F` is the optical speed, not the focusing operator. Let `ρ` and `p_r` be the energy density and radial pressure measured by the normal observers of the time slice. The time-dependent radial Einstein constraints are

\[
 (rC)_r=1-8\pi G r^2\rho,\qquad
 (\log N)_r=4\pi G r(\rho+p_r)/C.
\]

Combining them gives the exact identity

\[
 (rNC)_r=N[1-4\pi G r^2(\rho-p_r)].\tag{1}
\]

There is no assumption of staticity or weak fields. Full radial alignment holds exactly when `ρ−p_r=1/(4πGr²)`; equality at the two endpoints is only an integral condition. The overall time reparametrization multiplies a common factor.

For a canonical source scalar `φ` with potential `V(φ)` and independent minimally coupled massless scalars `Y^I`, `ρ−p_r=2V(φ)`. On an open region, alignment forces `V(φ)=1/(8πGr²)`. The radial derivative is nonzero, hence `V'(φ)≠0` and `φ_t=0`. Writing `rF=κ(t)`, the scalar equation becomes `(rφ_r)_r=rV'(φ)/C`. This fixes `C` locally. On the same smooth inverse-potential branch as CP169, `φ=φ₀(r)` and `C=C₀(r)` are locked; in the same area-time gauge `N=N₀`. Substituting the positive additional scalar kinetic terms `Σ[(Y_r^I)²+F⁻²(Y_t^I)²]` into the other radial constraint forces the neutral scalar to be constant there. This rigidity is local, not a statement that all possible source actions fail.

The historical source also computes a departure for actual neutral initial data `w=Y_r²+(Y_t/F)²`, with the original source initially at rest and the same inner mass. The added mass satisfies

\[
 \delta m'+4\pi G r(\varphi_0'^2+w)\delta m=2\pi r^2 C_0 w.
\]

It is positive beyond a nonzero pulse. On the aligned initial slice the source acceleration and the alignment-gradient acceleration obey Eq. (2):

\[
 \varphi_{tt}=\frac{\kappa^2}{r^2}V'(\varphi_0)(C_0^{-1}-C^{-1}),\qquad
 [(rF)_r]_{tt}=8\pi G N\kappa^2(V'(\varphi_0))^2(C^{-1}-C_0^{-1})>0.
\tag{2}
\]

The first departure is of order `amplitude² × time²` for smooth small disturbances in an interior open region. At fixed external wall values, higher-order initial/boundary compatibility is an additional requirement. The code's `canonical_source_detuning()` checks the local coefficient, not a global reflecting evolution of that earlier source.

## §2. A different physical source, with finite-amplitude response

Take the action

\[
 S=\int d^4x\sqrt{-g}\left[\frac{R}{16\pi G}
 -\frac{f^2}{2}\partial_\mu n\cdot\partial^\mu n
 -\frac12\partial_\mu Y\,\partial^\mu Y\right],\qquad n\cdot n=1.
\]

The degree-one rotationally equivariant hedgehog `n = r̂(θ,φ)` solves the sigma equation in any spherical metric. Its positive energy has `ρ_Σ=f²/r²`, `p_r^Σ=−ρ_Σ`, and zero angular pressure. With the **specified critical coupling** `8πGf²=1`, Eq. (1) makes `rNC=κ(t)` for every allowed spherical neutral wave. The topology explains the radial dependence, not the numerical critical coupling. With a noncritical value the derivative has a fixed sign and no nonzero-width interval of this model is endpoint-matched; radial massless scalars cannot compensate.

Use area time `dτ=κ(t)dt`, `z=r²/2`, `A=a²/2`, `B=b²/2`, and `K=rC`. Then `N=1/K`, `F=1/r`. The actual equations, including both radial constraints, become

\[
 \begin{split}
 Y_{\tau\tau}&=Y_{zz}+z^{-1}Y_z,\\
 (\log K)_z&=-4\pi G r^2(Y_z^2+Y_\tau^2),\\
 (\log K)_\tau&=-8\pi G r^2 Y_zY_\tau.
 \end{split}\tag{3}
\]

The wave equation gives the integrability of the two constraints. With ideal fixed-radius Dirichlet reflection `Y(A)=Y(B)=0`, both endpoint values `K_a,K_b>0` are constant. The actual reconstructed geometry is

\[
 K(\tau,z)=K_a\exp[-4\pi G\int_A^z r(\zeta)^2(Y_\zeta^2+Y_\tau^2)d\zeta].\tag{4}
\]

The original also checks the angular Einstein equation explicitly in the metric `(rK)⁻¹(−dτ²+dz²)+r(z)²dΩ²`. It gives `G^θ_θ = −(rK/2)(∂_z²−∂_τ²)log K = 4πG rK(Y_τ²−Y_z²)`, matching the actual angular stress. There is thus a time-dependent four-dimensional metric in the reduction, not only a null constraint or a linearized frozen background. Within this symmetric sector the sigma field has no further spherical equivariant target rotation degree of freedom; other angular disturbances are not included.

With `X=rY` the exact wave equation is

\[
 X_{\tau\tau}-X_{zz}-X/(4z^2)=0,\qquad X(A)=X(B)=0.\tag{5}
\]

The spatial operator is the very same CT04 Bessel operator. Its form `∫|X_z−X/(2z)|² dz` is positive with a spectral gap since `A>0` and the endpoints vanish. The conserved area-time energy and normalization are

\[
 {\cal E}=\frac{V_0}{2}\int_A^B r^2(Y_\tau^2+Y_z^2)dz,\qquad
 V_0=4\pi,\qquad \gamma=8\pi G/V_0=2G.
\]

Here `γ` is **twice** CT04's `γ` convention; compare the actual focusing quantum `8πGℏ k_n/V₀`, not the bare symbol. For finite energy, `K_a exp(−γℰ)≤K≤K_a`, so the fixed reflected spherical evolution remains untrapped in this chart.

## §3. Global focusing and the actual two wall clocks

Along an outgoing null surface `τ−z=constant`, the derivative is `∂_z+∂_τ` and Eq. (3) gives `−d(log K)/dz=4πG r²(Y_z+Y_τ)²`. The complete ray focusing in this geometry is therefore

\[
 {\cal F}_{\rm ray}=\log\frac{K_a}{K_b}
 =4\pi G\int_A^B |dX/dz-X/(2z)|^2dz=\gamma{\cal E}.\tag{6}
\]

The derivative inside the integral is along the null surface. The fixed walls forbid energy flux; moving walls do not share this premise. In the polar-areal reduced phase space at fixed radii and inner reference `K_a`, the radial ADM momentum term vanishes (`π^{rr}=0`), the angular metric variations vanish, and the fixed sigma source contributes no varying conjugate momentum. The reduced symplectic form is `Ω_red=V₀∫ δX_τ ∧ δX dz`, so `ℰ` generates area time.

The proper time at wall `j` obeys `dσ_j=dτ/√(r_j K_j)`. Thus inner-wall energy is `√(aK_a)ℰ` and the outer-wall rate is `dτ/dσ_b=√(bK_a) exp(−Gℰ)`. Integrating the rate as a Hamiltonian derivative yields

\[
 H_b({\cal E})=H_\star(1-e^{-G{\cal E}}),\qquad H_\star=\frac{\sqrt{bK_a}}G.\tag{7}
\]

It equals the vacuum-subtracted Brown–York energy of the exterior wall's **interior side** with flat reference, since `E_BY(b)=b/G(1−√(K_b/b))`. This is not an arbitrary reparametrization of a formal focusing generator; it arises from the reconstructed metric and physical clock rate at specified boundary control quantities.

In this fixed reflecting reduction, define `ℰ̂=Σ ℏk_n N_n`, `F̂=γℰ̂`, `K̂_b=K_a exp(−γℰ̂)` and `Ĥ_b=H_b(ℰ̂)` by spectral calculus. Their common spectral windows are preserved by both wall times. A one-quantum outer gap on total area energy `ℰ` is `H_* exp(−Gℰ)(1−exp(−Gℏk_n))`. Hence the bounded outer Hamiltonian has finite-rank windows **strictly below** `H_*`. The full bounded interval through saturation contains all infinitely many states and does not yield finite rank; its Gibbs trace diverges for every positive inverse temperature. The original asymptotic count close to saturation is

\[
 \log\operatorname{rank}1_{\widehat H_b\le H_\star-\varepsilon}
 \sim\sqrt{\frac{2\pi(B-A)}{3G\hbar}\log(H_\star/\varepsilon)}.
\]

This follows in the source from the linearly growing Bessel wave numbers and bosonic partition counting; it describes the ideal reflected reduced sector, not the spectrum of all possible material walls. The code illustrates gaps and conserved focusing for three Bessel modes. It does not prove the partition asymptotic.

### Boundary-referenced commutators

For the field measured relative to outer proper time `T` and fixed area radius, the vacuum commutator of disjointly supported interior test functions is given by the source as

\[
 i\langle0|[X_b(T,f),X_b(0,g)]|0\rangle=
 \frac{\hbar}{V_0}\sum_n\frac{f_ng_n}{k_n}
 \sin[H_\star T(1-e^{-G\hbar k_n})/\hbar].
\]

Writing `𝒜=−∂_z²−1/(4z²)>0`, for nonzero nonnegative separated `f,g` the initial derivative is (8)

\[
 \frac{H_\star}{V_0}\left\langle f,\int_0^{G\hbar}e^{-s\sqrt{\mathscr A}}ds\,g\right\rangle>0.
\tag{8}
\]

The proof uses positivity-improving heat kernels and Poisson subordination. It gives a relation-clock commutator tail outside the **classical vacuum reference cone**, whereas the free area-time wave obeys its strict cone. The boundary time itself responds to the excitation; the result does not specify two independent local instruments or a faster-than-light communication experiment. See `boundary_time_commutator()` in the replay for the finite smeared comparison.

## §4. An actual exterior matching example, within a restricted energy range

The source joins the annulus to a Minkowski core and an exterior RN region using fixed ideal constrained reflecting shells. It takes exterior geometric charge `Q=b`, with `C_out=1−2M/r+b²/r²`; the cavity has no Maxwell field. Define `x_b=√(K_b/b)`, `d_b=4πGbσ_b>0`, `y_b=x_b−d_b>0`, and `M=b(1−y_b²/2)`. At the inner wall `x_a=√(K_a/a)<2/3`. Israel matching yields the actual density and pressure formulas (9):

\[
 \begin{split}
 \sigma_a&=(1-x_a)/(4\pi Ga),& P_a&=(x_a/2-1)/(8\pi Ga)+(a x_a/4)Y_r(a)^2,\\
 \sigma_b&=d_b/(4\pi Gb),&P_b&=-\sigma_b/4-(b x_b/4)Y_r(b)^2.
 \end{split}\tag{9}
\]

There are strict dominant energy margins in vacuum, and sufficiently small smooth finite-mode waves can preserve them for all time by a uniform derivative bound. The fixed-radius surface material is an ideal constrained system, with multipliers for area density and reflection; it is not a proof of a finite-sound-speed dynamical wall. At fixed shell rest density and charge, the exterior proper-time relation gives `dτ/dt_∞=b x_b y_b` and `d(M/G)/dℰ=b x_b y_b` on `0≤ℰ<G⁻¹ log(x_b(0)/d_b)`. This timelike branch does not cover the entire ideal outer Hamiltonian spectrum. Local surface stresses still require the separate smooth derivative bound.

## Use the science, not only the historical result

Use Eqs. (1)–(4) to specify exactly which source stress controls radial alignment, and (5)–(7) to distinguish actual time from the focusing representation. Read the original for the detailed reduction and wall junction reasoning. A researcher can now examine a different source stress or boundary model without treating a prescribed critical coupling or ideal boundary as an automatic physical law. The historical script and its stored numerical results are supplied unchanged. The still-open questions of critical-coupling selection, dynamical material walls, angular excitations of this nonlinear model, local quantum geometry and independent measurement operations remain separate.
