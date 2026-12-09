# Positive-energy geometry aligns radial focusing with Killing time

On a static spherical cavity, the true Killing and CT04 focusing quantizations of the same physical null Weyl data are Fock-equivalent precisely when the products of radius and optical radial speed agree at the reflecting endpoints. An Einstein–Maxwell example with two positive-energy, linearly stable spherical thin shells meets that endpoint criterion. A second example with canonical scalar matter makes the product constant throughout the cavity. In the second geometry the complete radial CT04 focusing spectrum is proportional to the true energy spectrum, and the actual linear Killing evolution preserves every finite focusing sector.

## 1. Two generators on the same physical null data

Use \(c=1\), signature \((-+++)\), and a static spherical cavity \(0<a\leq r\leq b\), with \(a<b\):
\[
 ds_{\rm metric}^2=-N^2C\,dt^2+C^{-1}dr^2+r^2d\Omega^2,\qquad
 F=NC>0,\qquad s(r)=\int_a^r\frac{dr'}{F(r')},\qquad L=s(b).
\]
Bulk coefficients are smooth up to the cavity side of both walls. The real, neutral, minimally coupled massless spherical scalar \(X\) obeys Dirichlet reflection. It may be a second canonical scalar vanishing on a classical matter background. Set \(f=rX\). Its actual propagation is
\[
 (\partial_t^2-\partial_s^2+V)f=0,\qquad V=r_{ss}/r=FF_r/r .
\]
The Dirichlet operator \(-\partial_s^2+V\) is strictly positive. Its form is \(\int|f_s-(r_s/r)f|^2ds\) by integration by parts. Writing this as \(\int r^2|(f/r)_s|^2ds\) proves coercivity by the ordinary Poincaré estimate.

Use \(f\) also for the outgoing trace at \(t=t_0+s\). The conserved Klein–Gordon and Killing currents identify the spacelike-slice symplectic form and energy with
\[
 \Omega(f,g)=V_0\int_0^L(fg_s-f_sg)ds,\qquad V_0=4\pi ,
\]
\[
 H_K[f]=\frac{V_0}{2}\int_0^L(f_s^2+V f^2)ds
       =\frac{V_0}{2}\int_0^L |Df|^2ds,\qquad D=\partial_s-r_s/r . \tag{1}
\]
Integrate over the triangle between the slice and the null trace. Both wall fluxes vanish under Dirichlet conditions. In the reduced variables the energy density on the slice is \(V_0(f_t^2+f_s^2+Vf^2)/2\) and the outward flux is \(-V_0 f_t f_s\). Their combination on the null surface gives (1), including its full curvature potential. We use the simultaneous conjugation of CT04's symplectic orientation and its mode phases.

The scalar summand of logarithmic affine focusing in Raychaudhuri's equation is
\[
 \mathcal F_X[f]=4\pi G\int_a^b\frac{|f_r-f/r|^2}{r}\,dr
       =4\pi G\int_0^L W\,|Df|^2ds,\qquad W=(rF)^{-1}. \tag{2}
\]
Here field derivatives are along the outgoing surface. A background source with nonzero \(T_{\ell\ell}\) contributes its own focusing. Put \(A=a^2/2,\ B=b^2/2,\ z=r^2/2,\ L_z=B-A\). Then (2) is the CT04 area quadratic \(4\pi G\int_A^B(|f_z|^2-|f|^2/(4z^2))dz\). The neutral scalar has no Abelian edge charge. [CT04 §3](../../00-ct04/SCIENCE.md) · Checkpoint-168, flat cavity (historical reference; not included in this selection).

## 2. Full curvature potential and the endpoint criterion

Let \(y_n\) be real \(L^2\)-normalized eigenfunctions of a smooth real bounded Dirichlet potential \(V\) on \([0,L]\) with strictly positive frequencies \(\omega_n\), choosing \(y_n'(0)>0\). The actual positive-frequency null traces are
\[
 g_n(s)=\frac{e^{-i\omega_n s}y_n(s)}{\sqrt{2V_0\omega_n}} .
\]
The same formula in \(z-A\), with \(V_B=-1/(4z^2)\) and frequencies \(k_n\), gives the CT04 modes. For \(V=0\) the modes are proportional to \((e^{-2\pi i n s/L}-1)/\sqrt n\). Their completion is the real circle \(\dot H^{1/2}\) space modulo constants, with the circle formed by identifying the ends. Smooth representatives may be anchored at the seam.

The exact trace map is a bounded symplectic isomorphism onto this completion. Min-max gives \(\omega_n-n\pi/L=O(n^{-1})\). The solution initialized with slope \(\omega_n\) satisfies the Volterra equation
\[
 y(s)=\sin(\omega_ns)+\omega_n^{-1}\int_0^s\sin(\omega_n(s-t))V(t)y(t)\,dt .
\]
Uniform bounds and normalization show that the exact \(L^2\)-normalized eigenfunction differs from \(\sqrt{2/L}\sin(n\pi s/L)\) in supremum norm by \(O(n^{-1})\), and its derivative differs by \(O(1)\). Thus \(g_n-g_n^{(0)}\) has \(L^2\) norm \(O(n^{-3/2})\) and circle \(H^1\) norm \(O(n^{-1/2})\). Interpolation gives circle \(\dot H^{1/2}\) norm \(O(n^{-1})\), so the real trace map is Hilbert–Schmidt close to the free isomorphism. The current identity makes it symplectic, hence injective, and the Fredholm index is zero. In the stronger one-particle norm \(\ell^2(n)\), defined by \(\sum_n n|c_n|^2<\infty\), the same argument with the \(H^1\) columns divided by \(\sqrt n\) proves a bounded isomorphism onto anchored \(H^1_0\). These arguments apply to the area potential as well.

An estimate stronger than ordinary implementability controls the two vacuum-energy subtractions. Set \(G_n=\sqrt{2V_0\omega_n}g_n\) and \(p=2\pi m/L>0\). The equation \(G_n''+2i\omega_nG_n'=VG_n\) with zero endpoints gives
\[
 (p^2+2\omega_n p)\int_0^L e^{-ips}G_n(s)\,ds
 =G_n'(L)-G_n'(0)-\int_0^L e^{-ips}V(s)G_n(s)\,ds . \tag{3}
\]
The right side is uniformly \(O(1)\). Indeed \(e^{-i\omega_nL}=(-1)^n+O(n^{-1})\), \(y_n'\) is \(O(n)\), and \(y_n'(L)-(-1)^n y_n'(0)=O(1)\) by the Volterra estimate. The normalized free-mode extraction factor is \(O(\sqrt{m/n})\), so
\[
 |\beta^{V,0}_{mn}|\le \frac{C}{\sqrt{mn}(m+n)},\qquad
 \sum_{m,n}(m+n)|\beta^{V,0}_{mn}|^2<\infty . \tag{4}
\]
For the row-energy sum, for example, use \(\sum_m(m+n)^{-2}=O(1/n)\). The inverse has the transposed anomalous block up to sign and complex convention, giving the same weighted bound.

Define the coordinate comparison by
\[
 u=s/L,\qquad \phi(u)=(z(r(s))-A)/L_z,\qquad
 \phi'(u)=\frac{L}{L_z}rF .
\]
This positive bi-Lipschitz circular reparametrization preserves the symplectic form and acts boundedly with bounded inverse on \(\dot H^{1/2}\) and anchored \(H^1_0\). The estimates follow from the fractional circle difference quotient and the ordinary chain rule. The free anomalous matrix is \(\sqrt{m/n}\int_0^1 e^{-2\pi i(mu+n\phi(u))}du\). On \(m,n\in[M,2M]\) its endpoint term is
\[
 \frac{\sqrt{m/n}}{-2\pi i}
 \left(\frac1{m+n\phi'(1)}-\frac1{m+n\phi'(0)}\right)+O(M^{-2}).
\]
If the slopes differ this term gives a uniform lower bound of order \(1/M\) on each large band. The sum of its squared norms over disjoint dyadic bands is infinite. If the slopes agree the term vanishes, and the second integration by parts gives the global bound \(C\sqrt{mn}/(m+n)^3\). Its squared sum weighted by \(m+n\) is finite.

By Shale's implementability criterion and (4),
\[
 \boxed{\quad\text{Killing and CT04 are equivalent on the same null Weyl labels}
       \ \Longleftrightarrow\ aN(a)C(a)=bN(b)C(b).\quad} \tag{5}
\]
A constant Killing-time rescaling preserves this equality. In geometric terms each quantity is \(r\sqrt C\) times the static wall proper-time rate relative to the same Killing clock. A mismatched coordinate comparison cannot be corrected by the two individually implementable bounded potential changes, since implementable symplectic maps are closed under products and inverses. [Shale](https://www.jstor.org/stable/1993745).

For matched slopes the weighted bound is also preserved under composition. Write \(D_0=\operatorname{diag}(n)\) in the normalized coefficients. Each constituent satisfies \(D_0^{1/2}\beta,\ \beta D_0^{1/2}\in\mathfrak S_2\). Each map and its inverse is bounded in \(\ell^2(n)\), and the inverse diagonal block is the forward diagonal block's adjoint. Thus \(D_0^{1/2}\alpha D_0^{-1/2}\) and \(D_0^{-1/2}\alpha D_0^{1/2}\) are bounded. Apply the product rule \(\beta_{12}=\alpha_1\beta_2+\beta_1\bar\alpha_2\). In particular each vacuum has finite expectation of the other normal-ordered generator.

In the matched Killing representation, transported CT04 total focusing is self-adjoint with compact resolvent. It agrees with Killing Wick ordering of (2) after a finite scalar shift. Write its form as \(\sum_j 2\gamma\hbar k_j\|a_{B,j}\psi\|^2\), where \(\gamma=4\pi G/V_0\), and expand each annihilator in the Killing operators. Weighted boundedness controls the annihilation terms by the Killing energy form. Moving the creation terms through their adjoints contributes only \(\sum_{j,n}2\gamma\hbar k_j|\beta_{jn}|^2\|\psi\|^2\) in addition to the energy form bound. The reverse inequality follows with the inverse. The form domains coincide, and on the core of finite-mode, finite-particle states the expansion gives the Killing Wick quadratic plus the finite Killing vacuum expectation. The argument concerns total focusing and places the Killing vacuum in its form domain. A sharp-prefix focusing operator or inclusion of the vacuum in the operator domain is unnecessary.

## 3. Conservation requires alignment throughout the cavity

If \(rF=\kappa>0\) throughout, (1)–(2) give \(\mathcal F_X=(2\gamma/\kappa)H_K\). Conversely a smoothly varying \(W\) prevents conservation for all reflective evolutions. For compactly supported smooth \(f\) with \(\int Vf\,ds=0\), the true Killing generator on the null trace is
\[
 A_K f=\tfrac12\left(f_s-\int_0^sV(t)f(t)\,dt\right).
\]
It is compactly supported and satisfies \(2(A_K f)_s=f_{ss}-Vf\), the null restriction of the wave equation. Equivalently, \(\Omega(A_K f,g)=dH_K(f)[g]\) by integration by parts. Testing against the exact modes identifies its coefficients with those of the true generator. Since \(A_K f\in H^1_0\), such \(f\) lies in the energy-space generator domain. Finite sums of exact modes are a core in that graph norm.

Take \(f_M=\chi\cos(Ms)\) with smooth \(\chi\) supported where \(W_s\) has one strict sign. When needed, correct \(\int V f_M=0\) by \(O(M^{-k})\) times a fixed interior test function for every fixed \(k\). Then \(D A_K f_M=\tfrac12(D f_M)_s+O(1)\) uniformly. The derivative of (2) is
\[
 -2\pi G\int W_s|D f_M|^2\,ds+O(M).
\]
Dividing by \(M^2\) gives a limit \(-\pi G\int W_s\chi^2 ds\ne0\). The derivative extends continuously in the generator graph norm, so a finite smooth mode sum also violates conservation. Thus constant \(rF\) is necessary and sufficient for conservation of total focusing for every smooth linear evolution. Equal endpoint slopes only guarantee representation equivalence.

Under exact alignment \(s=(z-A)/\kappa\), and the physical potential is \(r_{ss}/r=-\kappa^2/(4z^2)\). Thus \(\omega_n=\kappa k_n\) and the full normalized null modes coincide, including their anchored parts. The two vacuum complex structures coincide. The normal-ordered operators obey
\[
 \widehat{\mathcal F}_X=(2\gamma/\kappa)\widehat H_K .
\]
The gap is positive and the frequencies grow linearly, so each bounded focusing spectral window has finite rank and is preserved by actual Killing time. A fixed background focusing contribution adds a constant.

## 4. Endpoint matching in Einstein–Maxwell with stable positive-energy walls

In a Reissner–Nordström annulus, \(C=1-2m/r+Q^2/r^2\) and \(N\) is constant. The Maxwell-supported term in \(rC=r-2m+Q^2/r\) balances the linear term at \(a,b\) exactly when \(Q^2=ab\). The product \(rF\) has a strict minimum at \(\sqrt{ab}\), hence this case meets (5) while \(\mathcal F_X\) varies with Killing time.

Use geometric masses and charge, in length units with \(a=1\). Set
\[
 b=400/361,\quad Q=20/19,\quad m=2683/2888,\qquad
 y_b=499/10000,\quad m_{\rm ext}=190000999/180500000 .
\]
Use a Minkowski core, charged inner shell, RN cavity, neutral outer shell and RN exterior with the same charge and mass \(m_{\rm ext}\). The cavity has \(m<Q\), the exterior has \(m_{\rm ext}>Q\), \(b>m_{\rm ext}\), and \(C_{\rm ext}(b)=y_b^2>0\). Thus the kept exterior is above its outer horizon and the composite spacetime is untrapped, asymptotically flat and regular at the center. Choosing \(N_{\rm ext}=1\), \(N_{\rm cav}=y_b/(19/40)\), \(N_{\rm in}=N_{\rm cav}/2\) matches the induced wall times. The standard Maxwell field has positive energy and is sourced by the inner surface charge.

For the normal to increasing \(r\), write \(x=\sqrt{C_-}\), \(y=\sqrt{C_+}\) at a shell. The Israel conditions are
\[
 \sigma=\frac{x-y}{4\pi Gr},\quad P=\frac{[K^\tau{}_\tau]+[K^\theta{}_\theta]}{8\pi G},
 \qquad K^\theta{}_\theta=\sqrt C/r,\quad
 K^\tau{}_\tau=\sqrt C\,\frac{d}{dr}\log(N\sqrt C).
\]
The inner shell has \(x=1,\ y=1/2\), \(P/\sigma=-1239/1444\). The outer shell has \(x=19/40,\ y=y_b\), \(P/\sigma=((1-Q^2/b^2)/(xy)-1)/4=29519/37924\). Both give \(\sigma>0\) and \(|P|<\sigma\). A surface perfect fluid with conserved number density \(\nu\) and surface energy \(\sigma(\nu)\) realizes \(P=\nu\,d\sigma/d\nu-\sigma\). Given the static value \((\sigma_*,P_*)\), solve this equation with \(P=P_*+\eta(\sigma-\sigma_*)\) for a local constitutive law. A comoving current supplies the Maxwell jump. Dirichlet reflection of the neutral test scalar is enforced by a local multiplier on each wall. Its tangential stress vanishes on the constrained background. [Israel junction conditions](https://doi.org/10.1007/BF02710419).

Radial thin-shell perturbations at fixed masses and charges see no bulk matter flux in the wall rest frame, since the Maxwell radial pressure is \(-\rho\). Write \(D_{\rm sh}=4\pi Gr\sigma\), \(S=\sqrt{C_-}-\sqrt{C_+}\). Surface conservation gives \(D_{\rm sh}'/D_{\rm sh}=-(1+2P/\sigma)/r\) and \(D_{\rm sh}''/D_{\rm sh}=2(1+P/\sigma)(1+2\eta)/r^2\). The moving junction equation is \(\sqrt{C_-+\dot r^2}-\sqrt{C_++\dot r^2}=D_{\rm sh}\). At equilibrium \(S=D_{\rm sh},\ S'=D_{\rm sh}'\); expansion gives the curvature of the radial effective potential \(\dot r^2+U(r)=0\):
\[
 U''=\frac{2xy}{x-y}(D_{\rm sh}''-S'') .
\]
With \(\eta=19/20\), the inner and outer curvatures are respectively \(6.1749219\) and \(0.02478624\), strictly positive. The exact rational calculations are in the replay. The radial stability refers to the classical wall and Maxwell modes with no scalar radiation. Positivity, horizon safety and radial stability are strict, hence persist under small deformations. Exact endpoint matching still imposes \(Q^2=ab\).

## 5. An exactly aligned positive-energy cavity from a canonical scalar

Add a static real canonical scalar \(\varphi\) with smooth positive potential \(\mathcal V\). The radiative field \(X\) is an independent canonical scalar and vanishes on the background. In the cavity set \(\Lambda=0\), \(q=\log(r/a)\), \(C=x(q)^2\), \(u=\log C\), \(N=\kappa/(r C)\), and define
\[
 x_{qq}=k^2x,\qquad k^2 x^2-x_q^2=1,\qquad
 \varphi_q=\sqrt{-\frac{1+u_q}{4\pi G}},\qquad
 \mathcal V(\varphi(r))=\frac1{8\pi G r^2}.                         \tag{6}
\]
On a compact interval with \(x>0\) and \(u_q<-1\), the scalar is monotone, so (6) defines a smooth potential on its range with a smooth positive extension. Its kinetic energy density is \(K_\varphi=C\varphi_q^2/(2r^2)>0\), and \(\rho=K_\varphi+\mathcal V,\ p_r=K_\varphi-\mathcal V,\ p_t=-\rho\) obey the dominant energy condition. These solve the static radial Einstein equations
\[
 8\pi G r^2\rho=1-C-rC_r,\qquad N_r/N=4\pi Gr(\rho+p_r)/C .
\]
The scalar equation reduces to \(C\varphi_{qq}/r^2=\mathcal V_{,\varphi}\). It follows by differentiating the scalar slope and using \(u_{qq}=2/C\), a consequence of the equations for \(x\). Stress conservation and the Bianchi identity then supply the angular Einstein equation.

For an explicit example take \(a=1,\ b=51/50,\ k^2=61/16,\ x(0)=4/5,\ x_q(0)=-6/5\). Then
\[
 x(q)=\tfrac45\cosh(kq)-\tfrac{6}{5k}\sinh(kq).
\]
On \(0\le q\le \log(51/50)<.02\), positivity of \(x\) follows from \(|6/(5k)|<4/5\). Convexity gives \(x\ge.776\), and \(u_{qq}=2/x^2\) gives \(-3\le u_q<-2.933\), ensuring \(x\le .8\) and positive scalar kinetic energy. Match a Minkowski core to the cavity and a Schwarzschild exterior with \(y=\sqrt{C_{\rm ext}(b)}=9/20\), \(m_{\rm ext}=319b/800\). Choose \(\kappa=b x(q_b)y\) and \(N_{\rm in}=\kappa/(a x(0))\) for the induced metric. The exterior Killing clock is normalized at infinity, and the Schwarzschild horizon of the extended branch lies below the kept region. Both surface densities are positive. Their Israel pressure ratios are
\[
 \frac{P_a}{\sigma_a}=\frac{-x(0)u_q(0)/2-1}{2[1-x(0)]}=\frac12,\qquad
 \frac{P_b}{\sigma_b}=\frac{1/y+y+x(q_b)u_q(q_b)}{4[x(q_b)-y]}
       \in(.19,.31).
\]
Thus both have strict dominant energy margins. Each can be represented by the local surface-fluid energy law above. The cavity scalar lives on the annular domain. A local wall multiplier enforces \(\varphi=\varphi(a)\) or \(\varphi(b)\), and a second one enforces \(X=0\). Varying the bulk fields fixes the multipliers by the corresponding normal derivatives. Their tangential stress vanishes at the imposed values, with the normal force balance fixed by the junctions and bulk equations. This supplies a distributional Einstein solution with a regular center, local canonical scalar matter and idealized thin reflecting walls. Coupled radial stability of these Einstein–scalar walls has not been derived.

The test-field calculation is also the autonomous linear equation of the second scalar about \(X=0\), since its stress starts at quadratic order. Hence (6) realizes section 3 for an actual linear perturbation without changing the CT04 Weyl labels. The focusing of the background \(\varphi\) is a separate fixed contribution. Full response of the background, the walls and the quantum geometry, dynamical selection of alignment, and general angular families remain open. In particular the preserved spectral windows concern radial radiation at fixed geometry, not a finite-dimensional quantization of the composite spacetime.

## 6. Replay

With NumPy and SciPy, run

    OPENBLAS_NUM_THREADS=1 python replay.py > results.json

The replay checks rational Einstein–Maxwell wall stresses and curvatures, the Einstein and scalar residuals of (6), and the expected frequency relation by independent optical integration and Dirichlet shooting. From the true curved or flat modes and their characteristic symplectic integrals, the maximum absolute anomalous coefficient in the first \(24\times24\) block is respectively \(0.03873\) in the flat reference, \(2.8228\times10^{-4}\) for endpoint-matched RN, and \(7.11\times10^{-12}\) in the exact Einstein–scalar case, at the quadrature and ODE comparison floor. The canonical background constraint residual is below \(9\times10^{-16}\). In the independent free-circle comparison the \([256,512)\) band contributes \(8.38\times10^{-4}\) to the mismatched squared norm and \(2.92\times10^{-13}\) to the RN matched squared norm. These finite comparisons illustrate the analytic full-spectrum claims above.
