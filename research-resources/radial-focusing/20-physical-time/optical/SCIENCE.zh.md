# 有真实曲率散射的完整径向聚焦与 Killing 量子化

在四维静态球对称反射腔的全部径向模中，聚焦与物理反射时间可共用一个量子表示的条件是
\[
a f(a)=b f(b),\qquad ds^2=-f(r)dt^2+f(r)^{-1}dr^2+r^2d\Omega^2 .
\]
若端点失配，两种纯 Fock 表示在同一全段 Weyl 标记上互不相交，Killing 正规序的瞬时整段聚焦无下界。若匹配，Killing 真空下的聚焦正规序等于同一表示内的 CT04 Bessel 聚焦减去一个有限的真空常数，完整保留谱隙和有限秩谱窗。普通 Schwarzschild 外部必失配。带正宇宙常数的 Schwarzschild–de Sitter 腔可满足匹配，同时具有真实的径向散射和满足严格主导能量条件的有效静态反射壳。这个正例的聚焦在 Killing 真空中有有限平均和无穷方差。有限聚焦与真实时间演化的表示相容，聚焦谱窗一般随时间移动。

## 1. 真实反射演化及完整零面相空间

令 \(0<a<b\)、\(f\in C^\infty[a,b]\)、\(f>0\)。在固定几何上量子化无质量、实、中性、最小耦合的球对称测试标量 \(X\)。两壁施加 Dirichlet 反射。取 \(x=\int_a^r f^{-1}ds\)、\(L=x(b)\)、\(u=t-x\)，再取 \(\psi=\sqrt{4\pi}rX\)。撇号用在 \(x\) 函数时表示 \(\partial_x\)。\(p(x)=f/r\) 及 \(V=p'+p^2=ff_r/r\)。从四维物质作用、球面积分及固定墙条件得到
\[
I=\frac12\int dt\,dx\left[(\partial_t\psi)^2-|\partial_x\psi-p\psi|^2\right],\quad
\partial_t^2\psi-\partial_x^2\psi+V\psi=0 .\tag{1}
\]
所以 \(V\) 是四维传播的径向 Regge–Wheeler 势。Dirichlet 算符 \(A_x=-\partial_x^2+V=(\partial_x-p)^*(\partial_x-p)\) 严格正。其零核方程 \(\psi'=p\psi\)、\(\psi(0)=0\) 只有零解，紧区间上有正谱隙。即使 \(V\) 变号，\(A_x\) 的闭能量型也等价于 \(H_0^1(0,L)\) 范数。

写零面实际剖面为 \(y(u,x)=\psi(u+x,x)\)。方程 (1) 成为 \(2y_{ux}=y_{xx}-Vy\)。能量流和 Klein–Gordon 辛流在固定 Dirichlet 墙无通量。将它们沿完整出射段积分，得到真实 Killing Hamiltonian 与同一个零面辛式
\[
H_K^{\mathrm{cl}}=\frac12\int_0^L[(y')^2+Vy^2]dx
 =\frac12\|y'-py\|_2^2,\qquad
\Omega(y_1,y_2)=\int_0^L(y_1 y_2'-y_1'y_2)dx .\tag{2}
\]
能量也可直接用 \(dH_K^{\mathrm{cl}}/du=\int y_u A_x y\,dx=-\int \partial_x(y_u^2)dx=0\) 核查，其中 \(y_u=0\) 于两壁。此处取 \(\hbar=1\)，辛式方向使下面的负指数 Killing 模具有 \(\Omega(q_n,\bar q_m)=i\delta_{nm}\)。

设 \(A_xh_n=\omega_n^2h_n\)，\(h_n\) 为实、\(L^2\) 归一 Dirichlet 特征函数，初端导数取正。全反射解的正频模式限制到出射段为
\[
q_n(x)=\frac{e^{-i\omega_n x}h_n(x)}{\sqrt{2\omega_n}},\qquad A_xq_n=2i\omega_n q_n' .\tag{3}
\]
这并非只把一组驻波投影到不明维数的特征子空间。以 \(a_x(f,g)=\int (f'g'+Vfg)dx\) 为实能量内积，在 \(H_0^1\) 定义 \(a_x(f,Kg)=\Omega(f,g)\)。从 \(\Omega(f,g)=-2\int f'g\) 和 Rellich 紧嵌入得到 \(K\) 紧斜自伴。它无核，因为 \(g'=0\) 的 Dirichlet 数据为零。其全部非零特征函数满足 (3) 及共轭式，代入 \(q=e^{-i\omega x}h\) 回到正 Dirichlet 特征方程。紧斜自伴谱定理给出 \(q_n,\bar q_n\) 在零面能量空间的完备性。\(a_x(\bar q_n,q_m)=\omega_n\delta_{nm}\)、\(a_x(q_n,q_m)=0\) 由式 (3) 及辛归一得到。于是式 (2) 在相空间上确为真实横向时间的生成元，量子正规序为 \(H_K=d\Gamma(\omega)\)。其任一有界谱窗有限秩。

第一 Einstein 零约束在面积图给 \(\mathcal F=4\pi G\int_a^b r(\partial_r X|_u)^2dr\)。这是完整光学约束中的标量源，外加几何固定时，用此量考察真空背景上的首阶聚焦响应。令 \(w(x)=1/(rf)\)，\(s=z-z_a\)，\(z=r^2/2\)。在同一 \(y\) 上有
\[
\mathcal F=G\int_0^L w|y'-py|^2dx
    =G\int_{z_a}^{z_b}\left|\partial_z y-\frac{y}{2z}\right|^2dz .\tag{4}
\]
后一因子分解给出 \(A_z=-\partial_z^2-1/(4z^2)\) 的正 Dirichlet 算符。依前述谱论，将 \((x,A_x,\omega_n)\) 换为 \((s,A_z,k_j)\) 获得 CT04 Bessel 正频模 \(Q_j\)。\(\Omega\) 在坐标替换下不变。Bessel 正规序的完整聚焦为 \(\hat F_B=d\Gamma(E)\)，\(E_j=2Gk_j\)。因素 2 来自 \(\mathcal F\) 为 \(z\) 能量 \(\frac12a_z(y,y)\) 的 \(2G\) 倍。第 2 节给出此表示何时与真正的 \(H_K\) 相容。[CT04 科学档案](../../00-ct04/SCIENCE.md) · [Chandrasekaran 原论文](https://arxiv.org/abs/2611.34924v1) · [球对称零约束的四维母体](https://arxiv.org/abs/2503.24162)

更一般的正静态线元 \(ds^2=-N(r)^2C(r)dt^2+C(r)^{-1}dr^2+r^2d\Omega^2\) 也可直接使用下面的证明。取 \(dx/dr=(NC)^{-1}\) 后，二维度规成为共形平坦，无质量标量的二维导数动作消去共形因子。式 (1) 至 (4) 仍成立，其中 \(p=r'/r\)、\(V=r''/r\)、\(w=(rNC)^{-1}\)。端点条件相应为 \(aN(a)C(a)=bN(b)C(b)\)，对同一 Killing 时间的常数重标不变。

## 2. 曲率势只能给端点判据一个可实现的变换

先在任一长度 \(L\) 的坐标中比较正的光滑 Dirichlet 势 \(-\partial_x^2+V\) 与无势圆。这里「正」指算符，允许势变号。两端锚定的无势模是常数倍 \(n^{-1/2}(1-e^{-2\pi inx/L})\)，取去常数的圆 \(\dot H^{1/2}\) 作为共同一粒子实空间。\(H_0^1(0,L)\) 以首尾函数值为零给每个能量数据固定常数代表，在该空间稠密。

**曲率模的符号估计。** 极小极大原理给 \(\omega_n=\pi n/L+O(n^{-1})\)。在大的实 \(\omega\) 下解 \(h''+(\omega^2-V)h=0\)，取复近似解
\(e^{i\omega x}\sum_{j=0}^{J}(2i\omega)^{-j}v_j(x)\)，\(v_0=1\)、\(v_{j+1}'=Vv_j-v_j''\)、\(v_{j+1}(0)=0\)。残差为 \(O(\omega^{-J})\)。用近似解的初值生成真正解。其差满足带核 \(\sin[\omega(x-s)]/\omega\) 的 Volterra 方程，差的 \(C^0\) 范数为 \(O(\omega^{-J-1})\)。求导一次用余弦核，继续用微分方程，导数阶 \(k\) 的差为 \(O(\omega^{k-J-1})\)。取固定足够大的 \(J\)，去掉振荡相位后的真实符号为 \(1+O(\omega^{-1})\) 于 \(C^2\)。实势的共轭解给另一个符号。取虚部得到在左端为零的实解，右端条件选择 \(\omega_n\)。\(L^2\) 归一的振幅趋于 \(\sqrt{2/L}\)，误差 \(O(n^{-1})\)。因此可写（振幅常数并入 \(c_n\)）
\[
q_n=\frac{c_n}{\sqrt{\omega_n}}[a_n(x)-b_n(x)e^{-2i\omega_n x}],\quad
c_n=\frac1{2i\sqrt L}+O(n^{-1}),\quad a_n,b_n=1+O_{C^2}(n^{-1}).\tag{5}
\]
有 \(a_n(0)=b_n(0)\)、\(a_n(L)=b_n(L)e^{-2i\omega_n L}\)。有限低模可单独写成光滑系数且保持这两个端点恒等式。该估计适用于 (1) 及面积势 \(-1/(4z^2)\)。

式 (5) 给与同编号无势模式的差在 \(L^2\) 为 \(O(n^{-3/2})\)，差的导数为 \(O(n^{-1/2})\)。两者的差两端为零，圆 Sobolev 插值得到 \(\dot H^{1/2}\) 差 \(O(n^{-1})\)。由模式对应定义的实变换 \(T\) 在此空间满足 \(T-I\) Hilbert–Schmidt。它在稠密模式和上保持 \(\Omega\)，连续延拓后因非退化而单射，又因 \(I+\) 紧算子指数零而满射。两表示由 Shale 判据等价。由式 (2)、(3) 的能量正交性及 \(\omega_n\asymp n\)，\(T\) 及逆映射也在系数的能量范数 \(\|\sqrt n\,c_n\|_{\ell^2}\) 有界。这里 \(c_n\) 泛指模式坐标；与式 (5) 中的归一常数无关。[Shale 原判据](https://doi.org/10.1090/S0002-9947-1962-0137504-6)

**更强的有限能量实现。** 设 \(\beta_{jn}\) 为势模 \(q_n\) 相对于第 \(j\) 个无势圆反频模的系数。取 \(k_j^0=\pi j/L\)，它正比于 \(\sqrt{j}\int e^{-2ik_j^0 x}q_n(x)dx\)。两个相位分别分部积分一次。由锚定，它们的分子端差都是 \(a_n(L)-a_n(0)=O(n^{-1})\)，故相减后分母差为 \(O(\omega_n/[j(j+\omega_n)])\)。对导数项再分部积分，使用 \(a_n',b_n',a_n'',b_n''=O(n^{-1})\)。得到全指标估计
\[
|\beta_{jn}|\lesssim\frac1{\sqrt{jn}(j+n)}+\frac1{(jn)^{3/2}},\qquad
\sum_{j,n}(j+n)|\beta_{jn}|^2<\infty .\tag{6}
\]
有限低模保持相同估计，只需扩大常数。第一个平方和可按 \(s=j+n\) 分组，用 \(\sum_{j=1}^{s-1}[j(s-j)]^{-1}=2H_{s-1}/s\)。反向变换的反频块为共轭或符号约定下的转置，亦满足双侧能量加权平方可和。势曲率本身因此没有留下不可消除的全段不相容。

**面积重标的端点项。** 通过两个无势圆比较 CT04 和 Killing，用同一物理 \(x\) 并写 \(v=x/L\) 及 \(\phi(v)=s(Lv)/(z_b-z_a)\)。严格单调的光滑区间映射给双 Lipschitz 的圆重标，保持 \(\dot H^{1/2}\) 拓扑及 \(\Omega\)，且在 \(H_0^1\) 有界可逆。\(d_0=\phi'(0)=L a f(a)/(z_b-z_a)\)，\(d_1=\phi'(1)=L b f(b)/(z_b-z_a)\)。反频块为
\[
\sqrt{m/n}\int_0^1 e^{-2\pi i[mv+n\phi(v)]}dv
 =\frac{\sqrt{m/n}}{-2\pi i}\left[\frac1{m+nd_1}-\frac1{m+nd_0}\right]
   + O\left(\frac{\sqrt{mn}}{(m+n)^3}\right).\tag{7}
\]
两次非驻相分部积分给一致余项，因 \(\phi'\) 有正下界、\(\phi''\) 及 \(\phi'''\) 有界。若 \(d_0\ne d_1\)，则 \(m,n\in[N,2N)\) 的端点主项至少 \(c/N\)，互不重合的倍频带给平方和发散。势变换的反频块为 Hilbert–Schmidt，故不改变这个结论。若 \(d_0=d_1\)，主项恰好取消。余项满足 \(\sum(m+n)|\beta_{mn}|^2<\infty\)，因为在 \(m+n=s\) 上 \(\sum mn=O(s^3)\)。

式 (6) 与匹配时的 (7) 在复合后仍有双侧能量加权平方可和。对目标权，公式 \(\beta_{21}=\alpha_2\beta_1+\beta_2\bar\alpha_1\) 的第一项用 \(\alpha_2\) 在能量范数有界，第二项用 \(\alpha_1\) 在一粒子范数有界。逆变换同理，再取反频转置获得源权。由此得到判据的充要性及匹配时的强化结论。同样的比较也给出内部紧弧上的正规性：在未读的外端领口内将面积重标光滑延拓为圆微分同胚，在已读弧上保留同一个物理 Weyl 标记。(7) 的无跳结果与两次势变换在该弧上适用。全段不相交来源于首尾锚定后合为同一圆接点。checkpoint-168 平坦版比较 (historical reference; not included in this selection)

## 3. 未匹配时的实际聚焦无半有界正规序

在 Killing 表示中令 \(g_n=q_n'-p q_n\)。有限模矢量之间，Wick 聚焦的数目块与配对块为
\[
\mathsf A_{mn}=2G\int_0^L w\bar g_mg_n\,dx,\qquad
\mathsf B_{mn}=2G\int_0^L w g_mg_n\,dx .\tag{8}
\]
数目项为 \(a^\dagger\mathsf A a\)，配对项为 \(\tfrac12(a^T\mathsf B a+\mathrm{h.c.})\)。由 (5)，\(g_n=\sqrt{\omega_n}S_n(x)e^{-2i\omega_nx}+\omega_n^{-1/2}R_n(x)\)，其中 \(S_n=L^{-1/2}+O_{C^1}(n^{-1})\)，\(R_n\) 一致 \(C^1\) 有界。\(S_n\) 可取一致 \(C^2\) 有界，用更高一阶固定 WKB 展开即可。快快项两次分部积分，使用 \(e^{-2i\omega_n L}=1+O(n^{-1})\)。在 \(m,n\in[N,2N)\) 一致给出
\[
\mathsf B_{mn}=\frac{iG}{L}\frac{\sqrt{\omega_m\omega_n}}{\omega_m+\omega_n}
                  [w(L)-w(0)] +O(N^{-1}).\tag{9}
\]
快慢项分部积分一次即为 \(O(N^{-1})\)，慢慢项自带 \(N^{-1}\)。真散射势不改变端点主项。由 (2) 的能量正交性，实际数目块满足 \(2G\min w\,\omega\le\mathsf A\le 2G\max w\,\omega\)。因此同带数目块算子范数至多 \(CN\)。

若端点失配，用该带的配对块对真空产生的二粒子向量并归一为 \(\xi_N\)。以合适相位，\(\langle\Omega,\hat F_K\xi_N\rangle=\|\mathsf B_{[N,2N)}\|_{\mathrm{HS}}/\sqrt2\ge cN\)。\(\xi_N\) 的对角期望只来自数目块，至多 \(C'N\)。故归一化 \(\Omega-\epsilon\xi_N\) 用固定足够小的 \(\epsilon>0\) 给聚焦期望 \(\le-c'N\)，改变常数即可。任何有限标量正规序平移均无法恢复半有界式。此结论直接使用完整曲率散射的 Killing 模，无需先比较两个真空。

## 4. 匹配时的精确谱与物理时间

设端点匹配。以第 2 节的 Fock 幺正实现把 Bessel 湮灭算符 \(b_j\) 写入 Killing 空间，\(b_j=\sum_n(\alpha_{jn}a_n+\bar\beta_{jn}a_n^\dagger)\)。令 \(\hat F_B\) 为这个空间中的正 Bessel 二次量子化。式 (6)、(7) 给有限常数
\[
C_B=\langle\Omega_K,\hat F_B\Omega_K\rangle_{\mathrm{form}}
      =\sum_{j,n}E_j|\beta_{jn}|^2<\infty .\tag{10}
\]
上标说明只需真空在形式域。对有限模有限占据矢量的闭式定义为 \(\sum_j E_j\langle b_j\psi,b_j\eta\rangle\)。把 \(b_j\) 代入并用 CCR 正规序后，正是 (8) 的全部 Wick 矩阵元加上 \(C_B\langle\psi,\eta\rangle\)。二次部分可由经典式 (4) 与 Bessel 能量 Parseval 恒等式逐项辨认。有限模 Wick 矩阵元因此有闭的、半有界的实现
\[
\boxed{\hat F_K=\hat F_B-C_B I .}\tag{11}
\]
形式域与 \(D(H_K^{1/2})\) 相同。具体地，\(\|\sqrt E\,\alpha\omega^{-1/2}\|\)、\(\|\sqrt E\,\beta\omega^{-1/2}\|\) 有界，而加权产生项在交换次序时只多出 (10) 乘以 \(\|\psi\|^2\)。故 \(\sum E_j\|b_j\psi\|^2\lesssim\langle H_K\rangle_\psi+\|\psi\|^2\)。对逆变换重复证明，得到反向不等式。对两边各自的有限模核心取闭包，即得形式域同一及相对强制界。由于原始 \(\hat F_B=d\Gamma(2Gk_j)\) 且 \(k_j\asymp j\)，(11) 的谱为 \(-C_B+\sum_j E_jN_j\)，紧预解，每个有界聚焦谱窗有限秩。将谱底设为零的物理排序可以用同一个空间的 Bessel 正规序；以 Killing 真空将平均值设为零则有式 (11) 的有限底移。二者提供相同的谱隙。

任一出射时刻的式 (11) 由真正的 \(e^{iuH_K}\) 共轭得到，底移和谱不依赖 \(u\)。但若 \(w\) 非常数，则 \(H_K\) 与聚焦不强对易。对固定正整数 \(d\)，(5) 代入 (8) 给
\[
\lim_{n\to\infty}\frac{\mathsf A_{n,n+d}}{\sqrt{\omega_n\omega_{n+d}}}
 =\frac{2G}{L}\int_0^L w(x)e^{-2\pi i d x/L}dx .\tag{12}
\]
非恒定实函数至少有一个非零的正傅立叶模。Dirichlet 谱简单，使这些一粒子矩阵元连接不同的 Killing 能量，故完整聚焦的全体谱投影无法同时由 Killing 演化保持。任一有限 Killing 能谱窗仍不变，且在其中由形式界得到对所有出射时刻一致的聚焦期望上界。

**匹配的 Schwarzschild–de Sitter 真空具有无穷聚焦二阶矩。** 令 \(w_*=w(0)=w(L)\)、\(\Delta w'=w'(L)-w'(0)\)、\(J=\int_0^L(w_*-w)p^2 dx\)。式 (9) 的首项消失，下一阶在 \(m,n\in[N,2N)\) 一致为
\[
\mathsf B_{mn}=\frac{G}{2L}\left[
 \frac{J}{\sqrt{\omega_m\omega_n}}
 + \frac{\Delta w'\sqrt{\omega_m\omega_n}}{(\omega_m+\omega_n)^2}
 \right]+O(N^{-2}).\tag{12a}
\]
具体地，置 \(v_1(x)=\int_0^x V\)。式 (5) 的两个符号为 \(a_n=1-i v_1/(2\omega_n)+O_{C^2}(\omega_n^{-2})\)、\(b_n=\bar a_n\)。\(g_n\) 的快项除以 \(2ic_n\sqrt{\omega_n}\) 后的符号为 \(1+i(v_1-p)/(2\omega_n)+O_{C^2}(\omega_n^{-2})\)，慢项首系数为 \(-c_n p/\sqrt{\omega_n}\)。从右端锚定得到 \(e^{-2i\omega_nL}=1-i v_1(L)/\omega_n+O(\omega_n^{-2})\)。快快项的第一、第二边界项分别给 \(w_*[v_1(L)+p(L)-p(0)]\) 与 \(\Delta w'\) 的贡献。两个快慢项和慢慢项在前者的同一分母下分别加上 \(-2w_*[p(L)-p(0)]\) 与 \(-\int w p^2 dx\)。使用 \(v_1(L)=p(L)-p(0)+\int p^2 dx\)，即得 (12a)。\(C^3\) 余项界由提高固定 WKB 展开阶获得。按不同相位分别做足够次数的分部积分就给一致的带内余项。

对第 5 节的严格凹 \(rf\)，两端匹配迫使内部 \(rf\) 高于端点，且左端 \((rf)_x>0\)、右端相反。因此 \(J>0,\Delta w'>0\)。式 (12a) 给所有充分高的倍频带一个正的配对 Hilbert–Schmidt 范数下界。各带不重合，完整配对块的平方和发散。若 \(\Omega_K\) 属于 \(\hat F_K\) 的算符域，其两粒子分量将按 (8) 具有有限平方和，产生矛盾。在同一 Killing 真空中总聚焦平均有限且由选定正规序置零，二阶矩仍发散。式 (11) 的自伴实现由形式给出，Killing 真空属于其形式域。

## 5. 实际 Schwarzschild 和 Schwarzschild–de Sitter 腔

取 \(f=1-2M/r-\Lambda r^2/3\)，其中 \(M\) 是长度单位的质量参数，\(G\) 在聚焦中保留。Schwarzschild 外部的 \(rf=r-2M\) 严格单调，任何 \(a<b\) 都失配。取 \(\Lambda=3/(a^2+ab+b^2)>0\) 时恰好端点匹配。\(rf\) 严格凹，只要端点为正，整段都在同一个静态正区域。取 \(M=1,a=7/2,b=5,\Lambda=4/73\)，两端 \(rf=157/219\)，且实际散射势 \(V=ff_r/r\) 从正变负。

这个谱正例的墙可在经典背景上满足主导能量条件。取内邻接区域及外邻接区域为相同 \(\Lambda\)、质量 \(49/50\) 及 \(51/50\) 的局部 Schwarzschild–de Sitter 段。各壁按固有时匹配诱导度规，径向法向统一朝向增大的 \(r\)。令 \(x_s=\sqrt{f_-}>y_s=\sqrt{f_+}\)。外曲率 \(K^\theta{}_{\theta}=\sqrt f/r\)、\(K^\tau{}_{\tau}=f_r/(2\sqrt f)\) 给 Israel 应力
\[
\sigma=\frac{x_s-y_s}{4\pi G r},\qquad \frac P\sigma=\frac14\left[\frac{1-\Lambda r^2}{x_s y_s}-1\right].\tag{13}
\]
两壁 \(\sigma>0\)，\(P/\sigma\) 分别约为 \(0.14053,-0.91369\)，均有严格余量。标量墙使用指定的反射边界。式 (13) 只确立经典有效壁匹配，标量与墙材料的微观动力学及其量子反作用仍开放。[Israel 的薄壳原方程](https://doi.org/10.1007/BF02710419)

## 6. 复演及适用域

在本目录运行 `OPENBLAS_NUM_THREADS=1 python replay.py > results.json`。程序分别用真实 Schwarzschild 与 Schwarzschild–de Sitter 势，按 Dirichlet 正弦 Galerkin 求解 Killing 问题和面积 Bessel 问题。使用高阶 Gauss–Legendre 网格直接积分共同相空间辛式、配对块及数目块。Schwarzschild 的 \(128\le m,n<256\) 配对块边界估计相对误差为 \(9.83\times10^{-4}\)，二粒子试验期望上界除以带首编号为 \(-2.70\times10^{-4}\)。匹配例同带配对块的 Hilbert–Schmidt 范数为 \(0.006625\)，其非零次项 (12a) 的相对误差为 \(2.35\times10^{-3}\)。取 \(G=1\) 时能量加权反频平方和的 255 模截断为 \(6.26455\times10^{-5}\)，格点和基同时精化改变量 \(8.23\times10^{-13}\)，该有限截断直接给非零底移的数值佐证。匹配例首个 Bessel 聚焦量子为 \(0.97944056\)，首个 Killing 频率因势从无势值偏移 \(-0.00259129\)。其第一条非对角数目块的高模极限相对误差为 \(3.90\times10^{-6}\)。这些为有限数值复演，连续谱定理、端点分类及谱底移有限性由解析证明给出。

这里的结果保留了同一个四维球面对称时空的全部径向振幅及真实反射演化。外部固定几何、严格正 \(f\)、固定半径 Dirichlet 墙、单个中性最小测试标量是设定。具体切口间跨越视界、角向自由度的总和、引力与壁的量子反作用、逐半径的非线性仿射钟、以及使用四维全场的协变应力正规序均需额外建设。
