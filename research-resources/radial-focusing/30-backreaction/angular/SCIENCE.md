# Angular propagation separates real time from the affine-area clock

In the exact Einstein–canonical-scalar cavity of checkpoint-169, the independent neutral radiation has a genuinely autonomous linear equation. Its spherical sector admits one common Killing and CT04 focusing quantization. Every higher scalar harmonic breaks conservation of the same radiative focusing even though each fixed harmonic separately admits equivalent Fock representations. Removing the angular cutoff yields a stronger obstruction. The full scalar Killing and pure focusing Fock representations are inequivalent, and no self-adjoint generator in the Killing Fock space implements the complete radiative focusing flow. The missing classical energy is measured by a second Einstein equation, the cross-null constraint. This gives a geometric completion of the Killing null flux.

[Checkpoint-169, geometry §5 and archived original](../../20-physical-time/geometry/SCIENCE.md) · [CT04 scalar coupling and Bessel quantization](../../00-ct04/SCIENCE.md) · [Chandrasekaran's vacuum null-cone construction](https://arxiv.org/abs/2611.34924)

## 1. The same physical null trace gives two quadratic forms

Use the checkpoint-169 coordinates, \(A=N^2C>0\), \(F=NC=\kappa/r\), \(ds=dr/F\), and \(z=r^2/2=z_a+\kappa s\). The walls \(a,b\) are static, with positive distance \(L=(z_b-z_a)/\kappa\). The metric and Killing field are
\[
 ds_{\rm metric}^2=A(-dt^2+ds^2)+r^2d\Omega^2,\qquad K=\partial_t .
\]
The background canonical scalar is \(\varphi(r)\). The distinct canonical massless scalar \(X\) vanishes on the background, so \(\delta X\) is gauge invariant and its stress has no linear term. Its complete autonomous linear equation is \(\Box_g X=0\) with the original local Dirichlet wall constraints. In real orthonormal sphere harmonics write \(rX=\sum_{\ell m}f_{\ell m}Y_{\ell m}\), with \(\lambda_\ell=\ell(\ell+1)\). The exact bulk equations are
\[
 (\partial_t^2-\partial_s^2+V+\lambda_\ell Q)f_{\ell m}=0,\qquad
 D=\partial_s-r_s/r,\quad V=r_{ss}/r=-\kappa^2/r^4,\quad Q=A/r^2=\kappa^2/(r^4C)>0 .
\]
With the same notation \(f\) for a single outgoing trace at \(t=t_0+s\), integrated Klein–Gordon current conservation gives
\[
 \Omega(f,g)=\int_0^L(fg_s-f_sg)\,ds .
\]
The Killing current evaluated on that trace and the direct scalar summand of the angle-averaged affine-area focusing are
\[
 H_\ell=\tfrac12\int_0^L(|Df|^2+\lambda_\ell Q |f|^2)\,ds,\qquad
 \mathcal F_{\rm rad}=\frac{2G}{\kappa}H_0,\qquad H_0=\tfrac12\int_0^L|Df|^2\,ds. \tag{1}
\]
They are both on the physical trace with the same angular labels. Wall fluxes vanish. The focusing projection is the direct null stress of \(X\) in Raychaudhuri on the shear-free background, at order \(X^2\). Indeed \(\ell_{\rm out}X=\partial_s(f/r)\) along the trace for \(\ell_{\rm out}=\partial_t+\partial_s\), and the equation for logarithmic affine expansion weights its square by the area-coordinate Jacobian. Angular derivatives drop out of \(T_{\ell_{\rm out}\ell_{\rm out}}\). The measure in (1) uses \(\int Y_{\ell m}^2d\Omega=1\) and the same sphere-average normalization of focusing as the spherical result. The angle-averaged direct stress has no mixed harmonic terms. Rewriting \(H_0\) in \(z\) gives the full Bessel potential of CT04. Background-source changes, second-order adjustments of the null geometry and wall motion are beyond the direct summand in (1).

## 2. Every higher angular sector changes the pure focusing

Set \(u=s/L\), \(v(u)=L^2V(Lu)\), \(q(u)=L^2Q(Lu)\) and \(k_{\ell n}=L\omega_{\ell n}\). The dimensionless Dirichlet operator is \(-\partial_u^2+v+\lambda_\ell q\). Its exact Killing positive-frequency null modes are
\[
 g_{\ell n}(u)=\frac{e^{-ik_{\ell n}u}y_{\ell n}(u)}{\sqrt{2k_{\ell n}}},
\]
where \(y_{\ell n}\) is real and \(L^2(du)\)-normalized with positive left slope. Their symplectic norms are normalized by current conservation. The \(\ell=0\) modes give the radiative area complex structure in each angular component.

At fixed \(\ell\), smooth bounded potentials give \(k_{\ell n}=\pi n+O(n^{-1})\) and \(y_{\ell n}=\sqrt{2}\sin(\pi n u)+O(n^{-1})\) uniformly by min-max and the sine Volterra equation. Splitting \(g_{\ell n}\) into fast and slow terms exposes an essential anchored part:
\[
 g_{\ell n}(u)=\frac{1-e^{-2i\pi n u}}{2i\sqrt{k_{\ell n}}}+O(n^{-3/2}).
\]
In particular
\[
 4 k_{\ell n}\int_0^1 q\,g_{\ell n}^2\,du\ \longrightarrow\ -\int_0^1 q\,du.
\]
Thus a real solution supported on just one sufficiently large radial Killing mode has a nonzero \(2\omega_{\ell n}\) harmonic in \(\int Qf^2 ds\). Its Killing energy is constant and (1) forces \(\mathcal F_{\rm rad}\) to vary for every \(\ell\ge 1\). The result applies even to constant positive \(Q\). The criterion is sharp within the fixed-background direct radiative problem. Conservation in all solutions of an angular sector holds exactly when \(\lambda_\ell=0\), because \(Q>0\) on every nondegenerate aligned cavity. Its origin is a transverse stress, independent of the wall-slope alignment.

For each fixed \(\ell\), the potential differs from the area problem by a smooth bounded multiplication on a compact interval, and the area/optical coordinate comparison is exactly affine. Apply the free-reference estimates and composition in checkpoint-169 §2 to get \(\sum_{m,n}(m+n)|\beta_{mn,\ell}|^2<\infty\). This supplies equivalence and a common quadratic form domain with the same boundary data for each fixed \(\ell\). The bound depends on \(\ell\).

## 3. The double high-frequency limit obstructs the full Fock equivalence

Fix a radial area mode \(g_{0m}\). Let \(\lambda=\ell(\ell+1)\to\infty\) and take radial Killing indices \(n\) proportional to \(\lambda\). Set
\[
 \bar q=\int_0^1 q(u)\,du,\quad S(u)=\bar q^{-1}\int_0^u q(x)\,dx,\quad
 p_{\ell n}=\frac{\lambda\bar q}{2k_{\ell n}} .
\]
The labels with \(\lambda\bar q/(2\pi n)\in[p_-,p_+]\), \(0<p_-<p_+\), form a band with \(\Theta(\lambda)\) modes. Uniformly there, min-max gives \(k=k_{\ell n}=\pi n+O(1)\). If \(U=v+\lambda q\), the phase derivative \(\sqrt{k^2-U}\) is \(k-U/(2k)+O(\lambda^{-1})\), and its first derivative is uniformly bounded. A standing-wave approximation is
\[
 y_{\ell n}(u)=\sqrt{2}\sin(k u-p_{\ell n}S(u))+O(\lambda^{-1}). \tag{2}
\]
To see its uniformity, first use the phase \(\theta'=\sqrt{k^2-U}\), \(\theta(0)=0\). The residual of \(\sin\theta\) in the standing-wave equation is \(\theta''\cos\theta=O(1)\). The exact solution with initial value zero and slope \(\theta'(0)\) differs from \(\sin\theta\) by a correction with zero initial data. Its Volterra equation uses a free sine kernel of size \(1/k=O(\lambda^{-1})\), with the potential term divided by \(k\) uniformly bounded. Grönwall gives a uniform \(O(\lambda^{-1})\) error. The squared norm of the standing phase is \(1/2+O(\lambda^{-1})\) by nonstationary phase. Replacing the phase by \(ku-p_{\ell n}S\) changes it by \(O(\lambda^{-1})\), which proves (2).

The symplectic overlap of two positive-frequency traces is the anomalous coefficient up to a unit phase, with magnitude \(|\beta_{mn,\ell}|=|-2\int g'_{0m}g_{\ell n}\,du|\). The fast term from (2) is \(O(k^{-1})\) under this integration. Its slow term gives, uniformly on the band,
\[
 |\beta_{mn,\ell}|=\frac{|I_m(p_{\ell n})|}{\sqrt{k_{\ell n}}}+O(\lambda^{-3/2}),
 \qquad I_m(p)=\int_0^1g_{0m}'(u)e^{-ip S(u)}du .
\]
Consequently there is a finite, strictly positive band limit
\[
 \lim_{\ell\to\infty}
 \sum_{n:\ \lambda\bar q/(2\pi n)\in[p_-,p_+]}|\beta_{mn,\ell}|^2
 =\frac1\pi\int_{p_-}^{p_+}\frac{|I_m(p)|^2}{p}\,dp>0 . \tag{3}
\]
The measure follows from the Riemann sum with \(k_{\ell n}=\pi n+O(1)\). Strictness follows because \(S\) is a smooth increasing bijection, so \(I_m\) is the entire Fourier transform of a nonzero continuous density supported on \([0,1]\). It cannot vanish on an interval. The packet of modes that enforces (3) moves to \(n\) of order \(\ell^2\), escaping any fixed radial mode examination.

The same fixed row of the anomalous matrix therefore has squared norm bounded below for every sufficiently high \(\ell\). The direct sum over all angular labels violates the necessary Hilbert–Schmidt condition for unitary equivalence on the same physical Weyl labels. This statement already follows by keeping one \(m_{\rm angular}\) for each \(\ell\). The actual \(2\ell+1\) multiplicity strengthens the divergence. [Shale's implementability theorem](https://doi.org/10.1090/S0002-9947-1962-0137504-6)

## 4. The full pure focusing flow has no self-adjoint implementation in the Killing Fock space

Inequivalent vacua do not by themselves settle implementability of a symplectic flow. Use time in units that give pure focusing frequencies \(k_{0j}\). In each fixed angular channel, let \(a\) denote the true Killing annihilators and \(b=\alpha a+\beta a^\dagger\) the pure focusing ones. Their phase flow has \(b\mapsto E(t)b\) with \(E_{jj}=e^{-ik_{0j}t}\). Its anomalous block on \(a\) is
\[
 B_\ell(t)=\alpha^\dagger E(t)\beta-\beta^T\overline{E(t)}\,\overline{\alpha}.
\]
The squared Hilbert–Schmidt norm of the coefficient of \(e^{-ik_{0j}t}\) is \(\|\alpha_j\|^2\|\beta_j\|^2=(1+\|\beta_j\|^2)\|\beta_j\|^2\), using the bosonic canonical row identity. Each fixed-\(\ell\) coefficient list is square summable in Hilbert–Schmidt norm since \(\alpha\) is bounded and \(\beta\) Hilbert–Schmidt. The frequencies \(\{\pm k_{0j}\}\) have a uniform positive separation \(d\), by the simple positive Dirichlet spectrum and its asymptotic spacing.

For the triangular probability weight \(w_T(t)=T^{-1}(1-|t|/T)_+\) on \([-T,T]\), its Fourier transform is \(\mathrm{sinc}^2(T\omega/2)\). Each off-diagonal row of the Fourier Gram matrix for these frequencies has absolute sum at most \(8\zeta(2)/(T^2d^2)\). For sufficiently large fixed \(T\), the weighted squared norm of a Fourier series of Hilbert–Schmidt coefficients is at least half the sum of the coefficient norms squared. The finite-series bound and its upper counterpart extend to the infinite coefficients in weighted \(L^2\). The limit agrees with \(B_\ell(t)\) by the convergence of the diagonal truncations applied to \(\beta\) and \(\bar\beta\) in Hilbert–Schmidt norm. In particular
\[
 \int w_T(t)\|B_\ell(t)\|_{\mathfrak S_2}^2dt\ \ge\ \tfrac12\|\beta_{1,\ell}\|^2 ,
\]
uniformly bounded away from zero for high \(\ell\) by (3).

Suppose a strongly continuous implementing unitary group existed on the global Killing Fock space. Its global anomalous block would be Hilbert–Schmidt at each time. The continuous vacuum-overlap modulus would be everywhere nonzero, with squared modulus \(\det(1+B^\dagger B)^{-1/2}\le(1+\|B\|_{\mathfrak S_2}^2)^{-1/2}\). This determinant follows by diagonalizing the squeezes of the pure quasifree transformed vacuum. Its positive compact-interval minimum bounds the full Hilbert–Schmidt norm uniformly in time there. For every fixed \(t\), the individual angular block norms must tend to zero because their squares are summable. Dominated convergence on \([-T,T]\) now contradicts the lower bound. This excludes a self-adjoint generator for the original pure focusing symplectic flow, including a construction with arbitrary scalar normal-ordering shifts.

There is a separate positive-operator statement. In the pure focusing Fock space the first one-particle area eigenvalue recurs in every angular channel, so any bounded window containing it has infinite rank. In the Killing Fock space the CT04-ground-normalized positive sector operators cannot be summed to a finite quadratic form on any nonzero vector. Let \(P_\ell\) project onto the pure focusing vacuum of one angular channel at \(\ell\). The operator in that channel dominates its fixed positive area gap times \(1-P_\ell\). Its expectation of \(P_\ell\) in the Killing vacuum is bounded by \((1+\|\beta_\ell\|_{\mathfrak S_2}^2)^{-1/2}\), hence by a constant strictly below one for every sufficiently high \(\ell\). Every Killing Fock vector can be approximated in norm by vectors exciting finitely many angular channels. For those approximants the tail channels are exactly the Killing vacuum, and boundedness of \(P_\ell\) gives the same large-\(\ell\) gap uniformly for each normalized limiting vector. The sum of its positive focusing expectations thus diverges. Finite-angular calculations do not define a common finite positive window in the full field phase space.

## 5. The second null Einstein equation supplies the positive conserved completion

The transverse stress has a direct covariant origin. On the given null foliation choose
\[
 k=\partial_t+\partial_s,\qquad n=(\partial_t-\partial_s)/(2A),\qquad
 k\cdot n=-1,\qquad K=\tfrac12 k+A n.
\]
For a minimally coupled massless scalar, \(T^X_{kk}=(kX)^2\) and
\[
 T^X_{kn}=\frac{|\nabla_\Omega X|^2}{2r^2}.
\]
The mixed radial derivatives cancel exactly in \(T^X_{kn}\). The stress energy flux through the same outgoing surface is
\[
 \int r^2 ds\,d\Omega\, T^X(k,K)
 =\int r^2 ds\,d\Omega\,[\tfrac12T^X_{kk}+A T^X_{kn}] .
\]
This is exactly \(\sum_{\ell m}H_\ell\). The direct matter source for the second term is the \(kn\) component of Einstein's equation, measuring cross-null geometry and angular stress. The \(kk\) Raychaudhuri equation measures null convergence. The decomposition of the same Killing clock vector fixes both coefficients across the entire angular spectrum.

There is a rigidity result for local quadratic completions. For smooth real weights \(w,h\), consider the class
\[
 B_{w,h}[f]=\tfrac12\int_0^L[w(s)|Df|^2+h(s)|f|^2]ds
\]
in a fixed angular sector. In that class, conservation on all reflective solutions implies \(w\) constant and \(h=w\lambda_\ell Q\). To prove the first step, use compactly supported real trace data and the true infinitesimal Killing action
\[
 A_\ell f=\tfrac12\!\left(f_s-\int_0^s(V+\lambda_\ell Q)f\,ds'\right),
\]
where the initial data obey \(\int_0^L (V+\lambda_\ell Q)f\,ds=0\). This enforces the terminal boundary and follows by integrating the field equation on the null trace. Take \(f_M=\chi\cos Ms\) and correct its moment by a fixed compact test function with a superpolynomially small coefficient when needed. The derivative of \(B_{w,h}\) has leading part \(-\frac14\int w_s|Df_M|^2 ds+O(M)\). Any \(w_s\ne0\) produces nonzero derivative for a bump \(\chi\) supported where it has strict sign. With \(w\) constant, subtract \(wH_\ell\). For the remaining pure multiplication term \(\tilde h=h-w\lambda_\ell Q\), the same test gives derivative \(-\frac14\int \tilde h_s f_M^2 ds+O(M^{-1})\), so \(\tilde h\) is constant. A nonzero constant again has a nonzero oscillatory coefficient on a single true large radial mode, as in §2 with \(q\) replaced by \(1\). These tests lie in the characteristic Killing-generator domain in the energy norm, because both \(f\) and \(A_\ell f\) are anchored \(H^1_0\). Thus the rigidity concerns actual time, including its boundary dependence.

The completed energy quantizes in the true Killing representation and has finite-rank bounded spectral windows. The operator comparison \(k_{\ell n}^2\ge k_{0n}^2+\lambda_\ell \min q\) ensures a finite number of one-particle modes of any bounded energy, including the true angular multiplicity. The positive gap bounds the total number of quanta in each energy window. This energy is a two-component matter flux on a fixed optical background. Constructing a quantum observable of the full \(kn\) geometry with dynamical source scalar, gravitational perturbations, or responding walls still requires a coupled theory. The obstruction and completion here concern the autonomous linear scalar and its direct stress contribution. They leave open nonlinear mechanisms which change the reduced data or the geometric definition of the clock.

## Replay

Run this command with NumPy and SciPy installed.

    OPENBLAS_NUM_THREADS=1 python replay.py > results.json

The script computes true curved angular and radial spectra by a sine Galerkin matrix for the exact canonical-scalar metric and evaluates the characteristic symplectic overlaps by independent Gauss quadrature. On \(p\in[0.65,2.15]\), the \(m=1\) radial area row tends to squared norm \(0.02840476\). The finite bands for \(\ell=320,640,960,1600\) give \(0.02011774,0.02480271,0.02664005,0.02794543\). The largest band is \(n=120,\ldots,395\). Increasing the Galerkin basis by 24 modes changes that band's row by about \(4.1\times10^{-10}\) in norm. An independent fixed-\(\ell=1\) calculation shows the predicted nonzero pair coefficient. The asymptotic proofs establish the unrestricted limits and the implementation obstruction.
