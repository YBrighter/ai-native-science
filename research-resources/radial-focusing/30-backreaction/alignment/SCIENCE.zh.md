# 可随辐射反作用保持的光锥聚焦

2026-11-30 UTC。沿用 checkpoint-169 的实际面积坐标与完整径向 CT04 聚焦。首先得到非线性局域判据，解释前一检查点的正则标量源为什么只能在测试场层次精确对齐。随后构造四维 Einstein–O(3) sigma–无质量标量的临界球对称部门：有限幅辐射改变真实度规和外侧准局域能量，实际面积传播与原 CT04 Bessel 方程仍精确一致。整张零面的聚焦等于两端真实几何的对数比。固定反射边界的约化可量子化为完整 Bessel 场，外壁固有时间的物理 Hamiltonian 是该聚焦的有界单调函数。[checkpoint-169](../../20-physical-time/geometry/SCIENCE.md) · [CT04](../../00-ct04/SCIENCE.md)

## 1. 纯由径向压强差决定的非线性判据

在未被困开的球对称环域，把面积半径取为空间坐标，极面积规范为
\[
 ds^2=-N^2 C\,dt^2+C^{-1}dr^2+r^2d\Omega_2^2,\qquad
 C=1-2Gm/r>0,\qquad F=NC>0 .
\]
面对一般径向能流，定义 \(\rho,p_r\) 为法向切片观测者的能量和径向正交压强。时间依赖的两个径向 Einstein 约束是
\[
 (rC)_r=1-8\pi G r^2\rho,\qquad
 (\log N)_r=4\pi G r(\rho+p_r)/C .
\]
因而有精确恒等式
\[
 \boxed{\ (rNC)_r=N[1-4\pi G r^2(\rho-p_r)]\ }.       \tag{1}
\]
没有静态或弱场假设。全区 \(rNC\) 与 \(r\) 无关当且仅当 \(\rho-p_r=1/(4\pi G r^2)\)。时间坐标的整体重标只乘共同因子。恒等式解释了为何自由径向标量的动能可以强烈改变质量，仍从这个导数中抵消。二端匹配比局域对齐弱，只约束 (1) 的径向积分。

对于正则实源 \(\varphi\) 及另一个或多个最小耦合无质量标量 \(Y^I\)，有 \(\rho-p_r=2V(\varphi)\)。若在开时空区保持精确对齐，则 \(V(\varphi(t,r))=1/(8\pi G r^2)\)。径向导数严格不为零，故 \(V'(\varphi)\ne0\)，\(\varphi_t=0\)。写 \(rF=\kappa(t)\)。真实源的 Klein–Gordon 方程随即给
\[
 (r\varphi_r)_r=\frac{r V'(\varphi)}{C}.
\]
于是 \(C\) 局部固定。若在 checkpoint-169 反求势的同一平滑分支，\(\varphi=\varphi_0(r)\)、\(C=C_0(r)\) 被锁定。换到同一面积时间使 \(N=N_0\)。将正的 \(\sum_I[(Y_r^I)^2+F^{-2}(Y^I_t)^2]\) 代入剩余径向约束，得到该区 \(Y^I\) 只能为常数。这个刚性结果允许源场和引力响应，也适用于固定或移动的外部壁，只需要共同开区内的同一物质作用。

还可计算局域脱离的首项。取初片上的真实中性数据 \(w=Y_r^2+(Y_t/F)^2\) 局域非零，源数据先取 \(\varphi_0,\varphi_t=0\)，在内侧选择同一初始质量。解约束给
\[
 \delta m'+4\pi G r(\varphi_0'^2+w)\delta m=2\pi r^2 C_0 w.
\]
因此 \(\delta m>0\) 在波后沿及其外部。初片精确 \(rF=\kappa\)，而
\[
 \varphi_{tt}=\frac{\kappa^2}{r^2}V'(\varphi_0)(C_0^{-1}-C^{-1}),\qquad
 [(rF)_r]_{tt}=8\pi G N\kappa^2(V'(\varphi_0))^2(C^{-1}-C_0^{-1})>0 .
 \tag{2}
\]
对振幅 \(\lambda\) 的光滑小扰动，这给出固定内部开区中的 \(O(\lambda^2 t^2)\) 首项。式 (2) 是局部 Cauchy 陈述。若真把固定值源和原静态壁完全保留，外墙须另做高阶初边值相容，不能在外端无条件套用初片数据。刚性结论本身不依赖这项初片选择。

## 2. 临界角向拓扑源与完整非线性波

改取单位球面值的 sigma 场 \(n^A\) 与实标量 \(Y\)，体作用为
\[
 S=\int \sqrt{-g}\,d^4x\,\left[\frac{R}{16\pi G}
   -\frac{f^2}{2}\partial_\mu n\cdot\partial^\mu n
   -\frac12\partial_\mu Y\,\partial^\mu Y\right],\qquad n\cdot n=1 .
\]
环域的相应旋转共同作用中取度数一 hedgehog \(n^A=\widehat r^A(\theta,\phi)\)。它对任意球对称度规满足 sigma 方程，因为 \(\Delta_{S^2} n=-2n\) 与 \(|\nabla_{S^2}n|^2=2\)。其正能应力为
\[
 \rho_\Sigma=f^2/r^2,\qquad p_r^\Sigma=-\rho_\Sigma,\quad p_\theta^\Sigma=p_\phi^\Sigma=0 .
\]
采用临界耦合 \(8\pi G f^2=1\)。式 (1) 对所有允许径向 \(Y\) 精确给 \(rNC=\kappa(t)\)。拓扑和球对称性给 \(1/r^2\) 与零径向光强，耦合的数值等于临界值是额外输入。若用同一 hedgehog 但耦合偏离，\((rF)_r=N(1-8\pi G f^2)\) 有固定符号，正宽的任何区间都失去两端匹配，独立的质量零标量不能补偿。这个有局域真实作用的临界环域，与通常全局单极子远区应力的来源相同，此处的场严格受单位模约束。[Barriola–Vilenkin 的全局单极子](https://doi.org/10.1103/PhysRevLett.63.341)

取面积时间 \(d\tau=\kappa(t)dt\) 与 \(z=r^2/2\)。令 \(A=a^2/2,\ B=b^2/2,\ K=rC\)，并在面积时间使用 \(N=1/K,\ F=1/r\)。实际 Klein–Gordon 方程及 Einstein 约束化为
\[
 \begin{split}
 Y_{\tau\tau}&=Y_{zz}+z^{-1}Y_z,\\
 (\log K)_z&=-4\pi G r^2(Y_z^2+Y_\tau^2),\\
 (\log K)_\tau&=-8\pi G r^2Y_zY_\tau .
 \end{split}                                                    \tag{3}
\]
末式来自 \(m_\tau=4\pi r^2 T_\tau{}^r=4\pi r^2 C Y_\tau Y_r\)。约束完全兼容。由波方程得
\(\partial_\tau[r^2(Y_z^2+Y_\tau^2)]=2\partial_z(r^2Y_zY_\tau)\)。
若两端 \(Y=0\) 为理想 Dirichlet 反射，则 \(K_a=K(\tau,A)>0\) 与 \(K_b=K(\tau,B)>0\) 都恒定，且
\[
 K(\tau,z)=K_a\exp\!\left[-4\pi G\int_A^z r(\zeta)^2
       (Y_\zeta^2+Y_\tau^2)d\zeta\right].                         \tag{4}
\]
源场没有额外的球对称目标转动自由度。连续的球对称等变单位场在每个球面只能取同一手征的径向单位图。角向扰动属于不同部门。

(3) 是同一四维物理系统的精确解。作为独立的 Einstein 角向方程核查，度规现在写成
\[
 ds^2=(rK)^{-1}(-d\tau^2+dz^2)+r(z)^2d\Omega_2^2 .
\]
球纤维的 Einstein 张量 \({G^\theta}_\theta=\Box_h r/r-R[h]/2\)，其中 \(h=(rK)^{-1}(-d\tau^2+dz^2)\)。把 \(r_z=1/r\) 代入，\(r\) 的两项恰好抵消，余下
\[
 {G^\theta}_\theta=-\tfrac12 rK(\partial_z^2-\partial_\tau^2)\log K
                 =4\pi G rK(Y_\tau^2-Y_z^2),
\]
等于实际 \(8\pi G{T^\theta}_\theta\)。最后等号由 (3) 直接微分得到，sigma 的角压强为零。

令 \(X=rY\)，完整面积方程为
\[
 X_{\tau\tau}-X_{zz}-X/(4z^2)=0,\qquad X(A)=X(B)=0 .               \tag{5}
\]
空间算子的正型为 \(\int |X_z-X/(2z)|^2\,dz\)。固定 \(A>0\) 的零端值使它强制且有谱隙。所有相容光滑的反射数据由线性波全时演化。能量
\[
 {\cal E}=\frac{V_0}{2}\int_A^B r^2(Y_\tau^2+Y_z^2)dz,\qquad
 V_0=4\pi,\qquad \gamma=8\pi G/V_0=2G
\]
守恒。由 (4) 有 \(K_a e^{-\gamma{\cal E}}\le K(\tau,z)\le K_a\)。有限振幅改变光面的仿射几何和质量，整个反射进程仍保持无被困面。线性方程是这个受限部门的精确约化，不是把度规冻结。

## 3. 整段真实聚焦与三种时钟

沿实际出射零面 \(\tau-z=\mathrm{const}\)，取导数 \(\partial_z+\partial_\tau\)。式 (3) 给
\[
 -\frac{d}{dz}\log K=4\pi G r^2(Y_z+Y_\tau)^2 .
\]
例如在仿射参数 \(\lambda\) 下，同一出射片的 \(\dot r\propto K\)，可由二维保角度规的零测地线方程验证。Raychaudhuri 的真实对数聚焦因此是
\[
 {\cal F}_{\rm ray}=\log\frac{K_a}{K_b}
     =4\pi G\int_A^B\left|\frac{dX}{dz}-\frac{X}{2z}\right|^2 dz
     =\gamma{\cal E}.                                             \tag{6}
\]
这里 \(dX/dz\) 沿该零面。sigma 没有在这些零方向上的导数。式 (6) 使同一端点量同时等于每张完整出射片的物理聚焦与整个系统的面积能量。它也注明了边界控制假设：固定墙半径和完美反射。移动墙会有真正的能量交换。

固定边界控制量 \(a,b,K_a\)，在所用极面积规范中扰动三度规只有 \(h_{rr}\) 分量，外挠曲率也只有径向分量。引力 ADM 共轭动量 \(\pi^{rr}\propto K^{rr}-K_{\rm tr}h^{rr}=0\)，角向三度规变分为零。固定墙半径和时间参考、固定端点荷，sigma 无时变动量。因此体相空间在该约化部门为
\[
 \Omega_{\rm red}=V_0\int_A^B\delta X_\tau\wedge\delta X\,dz .
\]
\({\cal E}\) 生成面积时间的式 (5)。壁固有时间在 \(r_j\) 的间隔为 \(d\sigma_j=d\tau/\sqrt{r_jK_j}\)。内壁生成元为 \(\sqrt{aK_a}\,{\cal E}\)。外壁有 \(\frac{d\tau}{d\sigma_b}=\sqrt{bK_a}e^{-\gamma{\cal E}/2}\)，为真正的轨道依赖重标。在固定 \(K_a\) 的物理相空间，积分 Hamiltonian 关系给
\[
 H_b({\cal E})=\frac{\sqrt{bK_a}}{G}\,(1-e^{-G{\cal E}})
             =E_{\rm BY}(b)-E_{\rm BY}(b)\big|_{{\cal E}=0},\qquad
 E_{\rm BY}(b)=\frac bG(1-\sqrt{K_b/b}) .                          \tag{7}
\]
第二等号直接用球面 Brown–York 能，选平坦参考，使用外壁内侧、与极面积切片正交的世界管。它校验积分得到的 Hamiltonian 是实际几何能。非线性指数生成元与 Einstein–Rosen 约化的思想相通，此处来源是四维球对称的真实终端聚焦及其物质条件。[Brown–York](https://doi.org/10.1103/PhysRevD.47.1407) · [Ashtekar–Pierri](https://arxiv.org/abs/gr-qc/9606085)

在固定反射的正则约化中，采用 CT04 的真空归零，令 \(k_n>0\) 是 (5) 的实际 Dirichlet 波数，\(\widehat{\cal E}=\sum_n\hbar k_n N_n\)。由完整特征数据的辛等价，真正波的正频及零面 CT04 Bessel 正频完全相同。由谱函数定义 \(\widehat{\cal F}=\gamma\widehat{\cal E}\)、\(\widehat H_b=H_b(\widehat{\cal E})\)、\(\widehat K_b=K_a e^{-\gamma\widehat{\cal E}}\)。共同谱窗由两壁的物理时间保持。若观测跃迁是在同一给定总能 \({\cal E}\) 上增加第 \(n\) 模的一个量子，外壁时钟读出的能隙是
\[
 \Delta H_b=\frac{\sqrt{bK_a}}G\, e^{-G{\cal E}}(1-e^{-G\hbar k_n}).
\]
高能量下的压缩为具体预测，外壁 Hamiltonian 有上界 \(H_\star=\sqrt{bK_a}/G\)，每个离上界正距离的谱窗仍有限秩。这是守恒端点量的精确约化量子化；局部 \(K(\tau,z)\) 算符及实体墙的量子压力未量子化。

理想壁部门还可量化上界附近的谱堆积。由 \(k_n=\pi n/(B-A)+O(1/n)\)，对任意固定小相对误差，舍去有限个低模后用等间距玻色分拆夹逼计数，低模只乘多项式。这给 \(\log\operatorname{rank}1_{\widehat{\cal E}\le E}\sim\sqrt{2\pi(B-A)E/(3\hbar)}\)。将 \(E=G^{-1}\log(H_\star/\varepsilon)\) 代入，得
\[
 \log\operatorname{rank}1_{\widehat H_b\le H_\star-\varepsilon}
 \sim\sqrt{\frac{2\pi(B-A)}{3G\hbar}\log(H_\star/\varepsilon)} .
\]
这个 \(\varepsilon\downarrow0\) 极限针对理想反射的约化部门。若只给出饱和上限 \(H_b\le H_\star\)，所有光学态都满足它，且 \(\operatorname{Tr}e^{-\beta\widehat H_b}=\infty\) 对任意 \(\beta>0\) 成立。有限态数要求阈值低于饱和值。下面具体带壳的外部几何只覆盖其中一段能量范围。

### 边界固有时间下的场对易尾

共同谱窗并不直接给定局部因果性。保持这个约化的全部光学模式，以外壁固有时间 \(T\) 及固定面积半径定义带边界参考的场 \(X_b(T,f)\)。设 \(\mathscr A=-\partial_z^2-1/(4z^2)>0\) 为 (5) 的实际 Dirichlet 算子，\(f,g\) 为内部光滑实试函数，在其 \(L^2(dz)\) 本征模中的分量为 \(f_n,g_n\)。由 \(\Omega_{\rm red}\) 的振子归一化和 (7) 的真实一量子能量，
\[
 i\langle0|[X_b(T,f),X_b(0,g)]|0\rangle
 =\frac{\hbar}{V_0}\sum_n\frac{f_ng_n}{k_n}
   \sin\!\left(\frac{H_\star T}{\hbar}(1-e^{-G\hbar k_n})\right).
\]
对非零、非负且互不相交的 \(f,g\)，零时差的导数严格为正：
\[
 \frac{H_\star}{V_0}
 \left\langle f,\int_0^{G\hbar}e^{-s\sqrt{\mathscr A}}\,ds\,g\right\rangle>0 .       \tag{8}
\]
Dirichlet 区间的热半群对有界实势保正并严格改善正性，由 Poisson 子化公式传给 \(e^{-s\sqrt{\mathscr A}}\)。相同支持在无波经典度规中的跨区传播需要正时差。因此任意小的外壁时差已有非零关系场对易尾。自由面积时间的真正波方程在对应无波光锥外仍给严格零。有界 Weyl 读出的混合二阶小探针系数就是上述场对易子，关联差也能用有界读出来表达。这里的算符使用共同边界时间，激发量子本身改变墙和面积时间的速率。该计算并未构造两个独立局域仪器，也未建立可超光速传信。

对固定分开的光滑 \(f,g\)，小 \(G\) 的首项可由 (8) 展开，因 \(\langle f,g\rangle=0\)，得到
\[
 -\frac{G\hbar^2\sqrt{bK_a}}{2V_0}\langle f,\mathscr A^{1/2}g\rangle+O(G^2)>0
\]
在充分小正 \(G\) 时成立。半幂的非局域矩阵元严格为负，可由热半群积分直接证明。这种关系时钟的量子光锥效应与圆柱 Einstein–Rosen 波的场对易现象相联系；此处的算符、边界和完整 Bessel 波数由本四维球腔给定。[Barbero、Mena Marugán 与 Villaseñor](https://arxiv.org/abs/gr-qc/0405075)

## 4. 正能壳、正规中心与外部 ADM 时间

可把上述真实反射腔连接到 Minkowski 核和带电 Reissner–Nordström 外部。sigma 场只在壳围成的环域内，取自然法向零通量，其绕数无需延伸到中心。外壳带固定球对称电荷，腔内 Maxwell 场为零。在几何长度单位取 \(Q=b\)，外部 \(C_{\rm out}=1-2M/r+b^2/r^2\)。对一个能量轨道取
\[
 x_b=\sqrt{K_b/b},\quad d_b=4\pi G b\sigma_b>0,\quad
 y_b=x_b-d_b>0,\quad M=b(1-y_b^2/2).
\]
外壳密度 \(\sigma_b\) 固定，外部 ADM 质量随真实内部能量而改变。外部 \(M<Q=b\)，保留部分从 \(r=b\) 开始，给无视界、渐近平坦的外部。内壳取 \(x_a=\sqrt{K_a/a}<2/3\)。壁的本征时由两侧诱导度规匹配，质量及端点 \(K_j\) 对每条轨道恒定。

对向外的法向，Israel 公式用两侧 \(x=\sqrt{C_-},\, y=\sqrt{C_+}\)：\(\sigma=(x-y)/(4\pi G r)\) 和 \(P=([K^\tau{}_\tau]+[K^\theta{}_\theta])/(8\pi G)\)。在腔侧 \(\sqrt C\,\partial_r\log[N\sqrt C]=-\sqrt C/(2r)+2\pi G r\sqrt C\,Y_r^2\) 于两壁，因 \(Y_\tau=0\) 在边界。Minkowski 核的相应二项和为 \(1/a\)。外面 \(Q=b\) 恰使 Reissner–Nordström 的二项和在壁为 \(y_b/(2b)\)。于是
\[
 \begin{split}
 \sigma_a&=(1-x_a)/(4\pi G a),&
 P_a&=\frac{x_a/2-1}{8\pi G a}+\frac{a x_a}{4}Y_r(a)^2,\\
 \sigma_b&=d_b/(4\pi G b),&
 P_b&=-\sigma_b/4-\frac{b x_b}{4}Y_r(b)^2 .
 \end{split}                                                     \tag{9}
\]
无波时两壁压力均有负号且严格在主导能量条件内。足够小的光滑波保证全时 \(|P_j|\le\sigma_j\)。例如有限谱模可由明确振幅界控制所有时刻。两侧没有切向功率流，固定半径使连续变化的环向压强不改变表面能量。可在球对称部门以不可伸展的表面材料给出这个理想约束：表面粒子数固定，用材料数密度的乘子钉住单位面积密度，允许压力随反射而变。\(Y\) 的 Dirichlet 反射可用独立表面乘子承担法向导数跳变。外壳的固定 Maxwell 电流承担电场跳变。这里壁是理想约束系统，有限声速材料和角向稳定性仍须检验。[Israel 壳体公式](https://doi.org/10.1007/BF02710419)

最后，外部无穷远规范的实际时间 \(t_\infty\) 满足 \(d\sigma_b=y_b\, dt_\infty\)，所以 \(d\tau/dt_\infty=b x_b y_b\)。在 \(0\le{\cal E}<G^{-1}\log(x_b(0)/d_b)\) 的类时分支，
\[
 \frac{d(M/G)}{d{\cal E}}=b x_b y_b .
\]
因此对固定壳静质和电荷，外部 ADM 能与真实传播同时给出同一非线性生成元；它的量子谱关系可在该能量区按谱函数检查。经典的严格表面应力界还依赖相应平滑波的导数，能量窗本身不足以证明量子材料的局部能量条件。刚性壳的全局构造说明临界 bulk 对齐可在有真实引力匹配的非静态时空中实现。普适耦合选择、可移动实体镜、角向场和局部量子几何仍不由此完成。

## 复演

同目录脚本对三支物理 Bessel 波的传播、完整出射片聚焦、两端质量、有限振幅引力约束、表面主导能量与三个时钟的生成元关系作独立复演。样例的内部 \(K\) 在 \(0.35619\) 与 \(0.35866\) 之间变化，完整聚焦恒为 \(0.0197680\)，61 张实际出射片与解析值最大差为 \(2\times10^{-15}\)。真实外壳的全时 \(P_b/\sigma_b\) 下界为 \(-0.77460\)。在另一个真空核验中，两个分离读区的经典最早到达时差为 \(0.40846\)。外壁时间 \(0.10\) 时，关系对易子乘 \(i\) 的真空期望为 \(3.2783\times10^{-4}\)，自由光锥参考在数值误差内为零。代码使用固定球对称单位，浮点迹及有限模仅供核验，全部径向模和任意相容有限能反作用的结论来自上述解析方程。
