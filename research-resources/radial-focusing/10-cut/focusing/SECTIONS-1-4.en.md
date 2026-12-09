### Source B — checkpoint 167, focusing §§1–4 (English translation)

*Editorial translation of the following Chinese source passage. The mathematical expressions, equation labels and original scope are retained; this is not a new derivation or independent validation.*

#### 1. Three quantizations of the same radiation field

Take \(z=r^2/2\) and the physical radial field \(x=rX\), for which one may use the neutral nonlinear torus shear from CT04, \(X=\beta/\sqrt{4\pi G}\). A neutral scalar of the same form may also be used. The Weyl probes below therefore require no gauge-charge source. Fix \(0<A<C<B\) and let the full interval be \(I=(A,B)\), the left interval \(I_L=(A,C)\), and the right interval \(I_R=(C,B)\). On each interval impose zero Dirichlet endpoint values for \(x\) and fix the symplectic corner frame. Following CT04 §3, the actual classical integrated focusing and its Hessian on each interval are

\[
 \Omega(f,g)=2V_0\int f'(z)g(z)\,dz,\qquad
 a(f,g)=8\pi G\int [f'g'-f g/(4z^2)]\,dz.
\tag{1}
\]

\(a(f,f)/2=4\pi G\int|f'-f/(2z)|^2 dz\), with the boundary term in integration by parts vanishing by the Dirichlet conditions. \(V_0\) is the angular area factor. Define the compact, injective, \(a\)-skew-adjoint operator \(K\) by \(a(K f,g)=\Omega(f,g)\). The polar decomposition gives the complex structure \(J=K|K|^{-1}\) and the vacuum covariance

\[
 \mu(f)=a(f,|K|f)=\Omega(f,Jf).
\tag{2}
\]

We use \(\hbar=1\) in the Weyl algebra, with \(W(f)W(g)=e^{-i\Omega(f,g)/2}W(f+g)\), so the vacuum characteristic function is \(\exp(-\mu(f)/4)\). In physical units the Weyl parameters can be scaled consistently; the orders of the results are unchanged. Write \(\widehat F=d\Gamma(|K|^{-1})\) for the normal-ordered total focusing on the full interval in this representation. In the \(a\)-spectrum, the positive quanta of \(|K|^{-1}\) are \(\epsilon_n=(8\pi G/V_0)k_n\). The exterior gauge-electric flux may be fixed. The actual classical cut matching gives

\[
 \mathcal S=\{ f\in H^1_0(I): f(C)=0\}
            =H^1_0(I_L)\oplus H^1_0(I_R),
\tag{3}
\]

under identification by zero extension. Both \(\Omega\) and \(a(f,f)\) are exactly additive over the two intervals. The physical question is whether this classical additivity also allows the vacua and Hilbert spaces defined separately on the two intervals to be sewn into those of the full interval. The polar decomposition depends on the selected endpoints and phase space, so (3) does not directly permit interchanging these two operations.

#### 2. Rigorous comparison of covariance norms

Temporarily set \(1/(4z^2)\) to zero solely to define a comparison norm; the actual physical potential is retained throughout the conclusions. Use \(a_0(f,g)=8\pi G\int f'g'\) as the reference. For any fixed subinterval \((u,v)\subset(0,\infty)\), let \(w=f/\sqrt z\). Then \(\int|f'-f/(2z)|^2=\int z|w'|^2\). The common zero endpoint values, Poincaré's inequality and \(0<u\le z\le v<\infty\) give \(c_0 a_0\le a\le C_0 a_0\). The constants depend on the actual endpoints and may become uncontrolled near the cone tip. Set \(a(f,g)=a_0(Mf,g)\), so \(c_0 I\le M\le C_0 I\), and on the common \(a_0\) space we have \(K=M^{-1}K_0\). Transferring (2) back to the reference space gives

\[
 \mu(f)=a_0(f,G_M f),\qquad
 G_M=M^{1/2}|M^{-1/2}K_0 M^{-1/2}|M^{1/2}
     =M\#(K_0^*M^{-1}K_0).
\]

The positive-operator geometric mean \(P\#Q=P^{1/2}(P^{-1/2}QP^{-1/2})^{1/2}P^{1/2}\) is monotone in each argument. For invertible operators one may first use operator monotonicity of the square root and symmetry of \(\#\), then add a positive scalar and take the limit. Consequently,

\[
 \sqrt{c_0/C_0}\,\mu_0(f)\le\mu(f)\le\sqrt{C_0/c_0}\,\mu_0(f).
\tag{4}
\]

For an interval of length \(L_z\), use \(t=(z-u)/L_z\) to express \(f\), treating it as a periodic representative with the common endpoint value zero. The symplectic form is invariant under this change of variable; the nonzero Fourier components satisfy \(J_0 f_m=i\,\operatorname{sgn}(m) f_m\), with the constant adjusted to preserve the anchor. Thus

\[
 \mu_0(f)=4\pi V_0 \sum_{m\ne0}|m|\,|\widehat f(m)|^2.
\tag{5}
\]

The circle here is a mathematical space used to express \(\dot H^{1/2}\) after fixing the endpoints. No periodic geometry is assumed for the physical radial coordinate.

#### 3. Incompatibility of cut probes and independent vacua

In normalized coordinates on the full interval, set \(q=(C-A)/(B-A)\in(0,1)\). Fix an auxiliary frequency count \(N\) and let \(H_N=\sum_{n=1}^N 1/n\). Define the following probe of finite classical energy, supported entirely in the left interval:

\[
 h_N(t)=\frac{1}{H_N}\sum_{n=1}^N\frac{1-\cos(2\pi nt/q)}{n},
 \quad 0<t<q,\qquad h_N=0\quad(q<t<1).
\tag{6}
\]

The physical field values at both endpoints are zero. For the left-interval comparison covariance, (5) gives \(\mu_{0,L}(h_N)=2\pi V_0/H_N\), and (4) yields the physical limit \(\mu_L(h_N)\to0\). By contrast, on the full interval \(h_N\to1_{(0,q)}\) in \(L^2\), since the squared coefficients of the remaining oscillatory terms on the left are \(O(H_N^{-2})\). The step function has divergent full-interval \(\dot H^{1/2}\) norm. Taking a lower bound on each fixed Fourier truncation and then increasing the truncation already gives \(\mu_I(h_N)\to\infty\).

The growth rate of this family in the flat comparison norm can also be calculated explicitly. Write \(E_0=\sum|m||\widehat h(m)|^2\). Express it as

\[
 E_0=\frac14\int_{0}^{1}\int_0^1
 \frac{|h(t)-h(s)|^2}{\sin^2(\pi(t-s))}\,ds\,dt
\]

The contribution from pairs of points both inside the left interval is bounded by the interval's own periodic energy norm times a finite constant depending on \(q\), and is therefore \(O(1/H_N)\). The contribution across the two intervals is

\[
 \frac1{2\pi}\int_0^q h_N(t)^2
 [\cot(\pi t)+\cot(\pi(q-t))]\,dt .
\]

At either endpoint let \(s\) be the distance relative to the left interval. For \(s<1/N\), the inequality \(1-\cos(2\pi n s)\le 2\pi^2 n^2 s^2\) gives \(h_N=O((Ns)^2/H_N)\). On \(1/N\le s\le s_0<1/2\), Abel summation gives \(\sum_{n=1}^N \cos(2\pi ns)/n=-\log(2\sin\pi s)+O((Ns)^{-1})\). Hence \(\int_0^{s_0} h_N^2(s)\,ds/s=(\log N)/3+O(1)\), so

\[
 \frac{\mu_{0,I}(h_N)}{4\pi V_0}=\frac{\log N}{3\pi^2}+O(1).
\tag{7}
\]

For the actual physical spectrum, \(\mu_I(h_N)\) is therefore also \(\Theta(\log N)\); the coefficient of the comparison spectrum is not asserted to be the proven exact physical coefficient. The expectation of the same Weyl probe in the independent left and right Fock vacua tends to \(1\), while its expectation in the actual full-interval Bessel vacuum tends to \(0\). In the independent Fock representation, \(W(h_N)\) converges strongly to \(I\) on every vector. Thus no unitary equivalence can align the Weyl operators labelled by the same test functions. A matrix mapping at finite resolution does not change this continuum-limit fact.

##### The two representations are disjoint

The full-interval representation remains irreducible when restricted to (3). Construct another real profile in normalized full-interval coordinates:

\[
 b_N(t)=H_N^{-1}\sum_{n=1}^N\cos(2\pi n(t-q))/n,\qquad
 d_N(t)=\frac{b_N(t)-b_N(0)}{1-b_N(0)} .
\]

\(d_N(0)=d_N(1)=0\) and \(d_N(q)=1\), while \(b_N(0)\to0\) and (5) imply \(\mu_I(d_N)\to0\). For any full-interval \(f\in H^1_0(I)\), we have \(f-f(C)d_N\in\mathcal S\), converging to \(f\) in the full-interval covariance norm. Therefore the weak closure of the Weyl operators generated on both sides of the cut in the full-interval representation already contains all full-interval Weyl operators, namely the full-interval \(B(\mathcal F_I)\). The algebra generated by \(\mathcal S\) in the independent representations of the two intervals is also irreducible. The two irreducible, inequivalent representations are disjoint. More generally, if the independent-vacuum state were normal in the full-interval representation, its purity on the abstract cut Weyl algebra would require its GNS representation to be equivalent to the full-interval irreducible representation, a contradiction. The remaining cut point value \(f(C)\) is discontinuous in the completion defined by (2). Adding an ordinary spectator tensor factor that leaves the original radiation Weyl action unchanged cannot resolve the contradiction. Actual modifications of the radiation representation or of the constraints at the cut remain possible subjects of research.

#### 4. Full-interval focusing cost of simulating the two vacuum readings

Any normal mixed state of the full interval can be constrained directly: the sole condition is to maintain nonzero contrast for the expectation of one Weyl probe (6), without assuming a Gaussian state. Let \(j\) denote the complex one-particle embedding for the full interval, with \(\|jf\|^2=\mu_I(f)\) and \(jJ=i j\). Set \(f=h_N\), \(g=J f\) and \(A_N=\|\epsilon^{-1/2}jg\|^2\), where \(\epsilon=|K|^{-1}\) is the single-quantum focusing. For \(\Phi(g)=(a(jg)+a^\dagger(jg))/\sqrt2\) and any full-interval state \(\rho\) with \(E=\operatorname{Tr}(\rho\widehat F)<\infty\), we obtain

\[
 \operatorname{Tr}(\rho\,\Phi(g)^2)\le 4 A_N E+\mu_I(f).
\tag{8}
\]

This follows from the energy bound on annihilation, the vacuum term of creation, and the triangle inequality. Since \(jJ=i j\), in \(a\)-coordinates one can calculate \(A_N=\|K h_N\|_a^2\). Using \(a(Kh,l)=\Omega(h,l)=-2V_0\int h l'\) and coercivity of \(a\) gives the uniform bound \(A_N\le C_I\|h_N\|_{L^2(I)}^2\le C'_I\).

The Weyl operator \(W(f)\) translates the conjugate reading \(\Phi(g)\) by \(s=\Omega(f,g)=\mu_I(f)\) (the overall sign is immaterial). For \(P=1_{(-|s|/2,|s|/2)}(\Phi(g))\), \(P W(f)P=0\). By purifying the density matrix or expanding into vector states and applying Cauchy–Schwarz, we obtain

\[
 |\operatorname{Tr}(\rho W(f))|\le 2\sqrt{\operatorname{Tr}(\rho(1-P))}
 \le \frac{4}{|s|}\sqrt{\operatorname{Tr}(\rho\,\Phi(g)^2)}.
\]

Consequently, provided a normal state maintains a fixed \(|\operatorname{Tr}(\rho W(h_N))|\ge\eta>0\) for this probe, (8) requires

\[
 E\ \ge\ \frac{\eta^2\mu_I(h_N)^2/16-\mu_I(h_N)}{4 A_N}
 \ \ge\ c_\eta(\log N)^2 \quad\text{for large }N .
\tag{9}
\]

The final inequality gives a strictly positive lower-bound order for large \(N\), with constants depending on the actual interval and \(\eta\); optimality is not claimed. \(g\) can be realized by smooth approximations in the full-interval Weyl completion. The proof only requires measuring \(W(h_N)\); \(\Phi(g)\) is the legitimate conjugate operator used in the lower bound. The proposed independent vacua of the two intervals have expectation of \(W(h_N)\) close to \(1\), while each interval's own normal-ordered total focusing is exactly zero. Hence, even when both intervals have finite-rank focusing cutoffs, the independent initial states cannot continue to belong to a bounded full-interval focusing sector at arbitrarily fine cut resolution. This numerical order depends on the probe; \(N\) is not claimed to be the unique ultraviolet regulator of any material detector.
