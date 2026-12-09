# 复合三代、双重态保护与质子衰变的共同物理代价

P11 checkpoint-201，四维全局 \(\mathcal N=1\) SUSY。将第九批第二层的可见伴随场换成 \(SU(5)_v\times SU(4)_x\) 的秩三联接场。这个可重整电父作用同时保留 \(USp(6)\) 禁闭产生的三个 \(10\)、满秩的上型和下型 Yukawa，以及由微观离散对称保护的轻双重态。色 Higgs 授予的维五重子破坏系数由一个小质量 \(s\) 控制，允许在所有参与交换的色 Higgs 均有质量时严格消失。保持弱 Higgs \(\mu\) 固定时，实际抑制由复合阈值决定。实现无规范 instanton 破缺的离散保护带来实际带荷伙伴，最小谱在明确的分层一圈近似下与树级规范耦合匹配发生定量冲突。

## 1. 原件与原来障碍

实际读取 CQ84 的 `SCIENCE.md` 与第九批第二层 A 的 `SECOND_LAYER.md`（原包内正文与外层 `documents/SECOND_LAYER.md` 逐字相同）。外层 `SHA256SUMS` 核验的原包为 `P11_CQ84_quantum_modified_chiral_scale_parent_v1.zip`，21705 B，SHA-256 `6764586f09c655c619f9ff0b6ef9d8d3ac44b9db385a9925a17efdf692af22de`，及 `P11_CQ9_second_layer_scientific_development_v1.zip`，39464 B，SHA-256 `4161e609a5276c3efd465af9d26436334af4cfd09ff10482a56ab7926f494fd5`。两包各自内部清单的 6 项、11 项成员也通过校验。

CQ84 在 \(USp(24)\) 的量子修改空间 \(\operatorname{Pf}M=\Lambda^{26}\) 上，有三个来自两个相同电基本副本的 \(10\)，并用同一 Pfaffian 的隐式真空响应产生下型层级。其同一批基本场已使独立可见 \(SU(5)\) 的规范渐近自由失败。此类向量样 \(5+\bar5\) 副本的基本场指数 \(2m(5m+n-1)\) 在 \(m\ge2,n\ge1\) 已大于 15，固定 CQ84 电模型的可见 \(b_0=-101\)。已建立的物质奇偶允许 \(10^3\bar5_m\)。这里继承强动力学可共同生成手征和味的物理问题，不移植 CQ84 的单一尺度或 Pfaffian 味张量。

第二层 A 的三个 \(SU(2)_i\) 各产生 \(T_i=10\) 与 \(H_i=5\)。原色质量阵对复合 \(H_i\) 与承载下型源的 \(\bar h_j\) 的传播块为

\[
B_c=\left(-C^{-1}+\frac{rv^T}{5}\right)L^{-1},\qquad
C_{ij}=(a_i/V+d_j)^{-1},\ r=C^{-1}{\bf1},\ v=C^{-T}{\bf1},\ L=\operatorname{diag}(\Lambda_i).
\]

重色伴侣来自右下角的 \(5V\) Schur 差，第二项秩至多一，所以 \(B_c\) 秩至少二。进一步 \(\det B_c=(-1)^3\det(C^{-1} L^{-1})(1-\sum d_j/5)\)，原例 \(\sum d_j=9\) 中其实满秩。在 \(\mathcal U_k\sim T_kT_k\) 与 \(T_iF_j\) 的实际色投影，混合代 \(i\ne k\) 给出非恒零 \(U^c_k U^c_i E^c_k D^c_j\) 和相应的左手通道。这个全纯张量证实危险相互作用存在，物理衰变率还涉及味旋转和软破缺。原双重态零仅由指定 Wilson 质量阵的 Cauchy 留数恒等式产生，微观谱轻并不自动保护色源之间的传播。新的构造让两个源属于不同的物理奇偶扇区。

## 2. 同一渐近自由电作用

取单个可重整父作用，规范群为 \(USp(6)_H\times SU(5)_v\times SU(4)_x\)。\(J\) 是强基本表示的辛形式，\(A\) 为辛自伴的无迹 \(6\times6\) 反对称张量表示。

| 超场 | \(USp(6)_H\) | \(SU(5)_v\) | \(SU(4)_x\) | \(D\) mod 2 | \(M\) mod 4 |
|---|---|---|---|---:|---:|
| \(A\) | 14 | 1 | 1 | 0 | 0 |
| \(P^a, S\) | 6, 6 | 5, 1 | 1 | 0, 0 | 1, −1 |
| \(p_\ell,\tilde p_\ell\), \(\ell=1,2\) | 6, 6 | 1 | 1 | 0, 0 | 1, −1 |
| \(r_j,\tilde r_j\), \(j=1,2,3\) | 6, 6 | 1 | 1 | 1, 1 | 1, −1 |
| \(F_j\), \(j=1,2,3\) | 1 | \(\bar5\) | 1 | 1 | 2 |
| \(\bar h_b\), \(b=0,1,2\) | 1 | \(\bar5\) | 1 | 0 | 0 |
| \(H_0,\bar H\) | 1 | \(5,\bar5\) | 1 | 0, 1 | 0, 0 |
| \(Q,\bar Q\) | 1 | \(5,\bar5\) | \(\bar4,4\) | 0, 0 | 0, 0 |
| \(X\) | 1 | 1 | 15 | 0 | 0 |
| \(C,\bar C\) | 1 | 1 | \(4,\bar4\) | 1, 0 | 0, 0 |
| \(E,\bar E\) | 1 | 1 | \(4,\bar4\) | 1, 0 | 2, 2 |

所有场均有传播动能。\(V,m_Q,m_X\) 是非零质量参数，\(V\) 代表共同高阈值，\(m_Q,m_X\) 与 \(V\) 同阶是下文主要匹配窗口。小质量 \(s\) 是电输入；将其记为 \(D\) 奇、\(M\) 偶的 spurion。取 \(E,\bar E\) 的精确矢量整体荷 \(\pm1\)，其他场零荷。这个荷无 \(SU(4)\) 混合规范异常，并约束其与物质的混合。

写 \(D_\ell=d_\ell VI+A\)、\(D'_j=e_jVI+A\)，下列超势定义所计算的作用，邻接的群指标取不变量收缩。无质量因子的项可带独立无量纲耦合。式中取 1 的地方用于下文展示，渐近自由见证可取这些耦合为非零小值并相应重定质量参数和阈值。

\[
\begin{aligned}
W_{\rm lift}={}&\bar h_0(P^TJS)+VH_0\sum_{b=0}^2 h_b\bar h_b\\
 &+\sum_{\ell=1}^2 [p_\ell^TJD_\ell\tilde p_\ell+Vp_\ell^TJS+(P\bar h_\ell)^TJ\tilde p_\ell],\\
W_d^{\rm el}={}&\sum_{j=1}^3[r_j^TJD'_j\tilde r_j+r_j^TJ(PF_j)+(P\bar H)^TJ\tilde r_j],\\
W_V={}&m_Q\operatorname{Tr}(\bar Q Q)+\lambda\operatorname{Tr}(X\bar Q Q)+\frac{m_X}{2}\operatorname{Tr}X^2,\\
W_C={}&\lambda_u H_0\bar Q\bar C+\lambda_d\bar H Q C+\mu_H H_0\bar H+\mu_C C\bar C+m_E E\bar E,\\
\mu_H={}&\kappa_Hs,\qquad \mu_C=\kappa_Cs,\qquad m_E=\kappa_Es.
\end{aligned}
\]

\(\mathbb Z_4^M\) 的平方在电基本强场等于强群中心，在其他场为一。它在规范不变轻场上给出通常物质奇偶，\(T_i,F_j\) 奇而两个 Higgs 偶。\(D\) 是独立的非 R \(\mathbb Z_2\)。在 \(s=0\)，电作用和两个规范 Higgs 过程的真空背景均保留它。对分别单位拓扑荷的 \(USp(6),SU(5),SU(4)\) 规范场，instanton 测度 \(\sum 2T(R)q\) 为 \(D=(6,4,2)\)，\(M=(4,12,4)\)。表中 \(E,\bar E\) 让 \(SU(4)\) 的 \(D\) 荷从奇变偶。父群采用单连通直接乘积，以上检验针对动力学规范场，未将这两个整体离散对称规范化，未计算全部背景或量子引力异常。\(D\) 允许 \(TTH_u,TFH_d\)，同时禁止 \(H_uH_d, T^3F\)。\(M\) 禁止通常的 \(TF F\) 和 \(FH_u\)，在 \(s\ne0\) 仍保留。

局域规范异常相消。\(SU(5)\) 中六份基本 \(P\) 抵消三个 \(F\) 和三个 \(\bar h\)，其他可见场向量样。\(SU(4)\) 荷成对或为实表示。\(USp(6)\) 有十六个基本双组分 flavor，通常 Witten 条件成立。以 \(T(\mathrm{fund})=1/2\) 计算，全阈值上一圈 \(b_0=(2,4,1)\)。三组场指数分别为 \(2+8,3+3+1+4,5+4+1+1\)。

**弱 UV 的全维数零耦合可同时渐近自由。** 无纯 singlet cubic。令 \(t=\log(\mu/\mu_0)\)，在弱 UV \(g_a^2\sim8\pi^2/(b_a t)\)，最低阶的 Yukawa 规范项为 \(\beta_y=-p_y y/t\)，\(p_y=\sum_{a,\text{legs}}C_a/b_a\)。本作用的五类三次顶点的最小值为 \(59/20\)，其余 \(13/4,99/20,179/20\)。取 \(1/2<p<59/20\)。若初始 \(t_0^{2p}\|Y(t_0)\|^2\) 足够小，Frobenius 范数平方满足

\[
\frac{d\|Y\|^2}{dt}\le -\frac{2(p+\delta)}t\|Y\|^2+O(\|Y\|^4+t^{-2}\log t\,\|Y\|^2)
\]

对某个 \(\delta>0\) 成立。比较积分得到 \(\|Y(t)\|=O(t^{-p})\)，从而回代规范 beta 保持所有规范主导系数正。相关质量相对于 UV 能量趋零，不妨碍该弱流域。这是一个非零 Yukawa 的开放微扰渐近自由域，数值见证的阈值耦合没有从该域跑流拟合。维数为一的高尺度和小对称破缺量作为输入，放弃第二层 A 的中性动态尺度源与两真空秩锁。渐近自由的论证使用超场波函数重整化和一圈反常维数。[Martin–Vaughn，式 (2.7) 与 (2.10)](https://arxiv.org/abs/hep-ph/9311340)

## 3. 真实高能联接和强分裂图

令 \(Q\) 为 \(5\times4\) 矩阵，\(M=\bar Q Q\) 为 \(4\times4\)。积分出 \(X\) 给出

\[
W_V^{\rm red}=m_Q\operatorname{Tr}M-\frac{\lambda^2}{2m_X}
 \left[\operatorname{Tr}M^2-\frac{(\operatorname{Tr}M)^2}{4}\right].
\]

选择实正 \(m_Q,m_X,\lambda\) 的支，\(Q_0=\bar Q_0^\dagger\) 的前三个对角元为 \(v\)，其余为零。取 \(v^2=4m_Qm_X/\lambda^2\) 和 \(X_0=(m_Q/\lambda)\operatorname{diag}(-1,-1,-1,3)\)。F 方程中对 \(M\) 的导数等于 \(\operatorname{diag}(0,0,0,4m_Q)\)，故和 D 平坦条件一同满足。\(SU(5)\times SU(4)\) 的稳定群为 \(S(U(3)\times U(2))\)，其中 \(U_3\) 对角嵌入，\(U_2\) 来自 \(SU(5)\)，\(SU(4)\) 最后一项为 \((\det U_3)^{-1}\)。标准模型超荷是

\[
Y=Y_5+Y_4,\quad Y_5=\operatorname{diag}(-1/3,-1/3,-1/3,1/2,1/2),\quad
Y_4=\operatorname{diag}(-1/3,-1/3,-1/3,1).
\]

消去 \(X\) 后的 40 个复坐标中，27 个是被吃掉的复规范切向。物理 \(\delta M_3\) 有 \(-\lambda^2[\operatorname{Tr}\delta M_3^2-(\operatorname{Tr}\delta M_3)^2/4]/(2m_X)\) 的非退化二次项（八重态和一中性态），而 \(Q_{w4},\bar Q_{4w}\) 得到 \(4m_Q\) 质量项（四个复方向）。连同 \(X\) 积回，物理质量 Hessian 秩 28，全部联接物质获得质量。这个论证说明秩三 VEV 可由真正传播的场实现，双重态缺少色伴侣方向来自联接场的零作用支，不需要调两个弱质量项相消。已知的乘积群与缺伙伴思路提供比较，本构造的高能伴群是单个非阿贝尔 \(SU(4)\)。[Dine–Nir–Shadmi](https://arxiv.org/abs/hep-ph/0206268) · [Ibe–Watari](https://arxiv.org/abs/hep-ph/0303123)

强支取 \(A\) 双重特征值 \(a_i\)，互异且 \(\sum_i a_i=0\)。它是本电超势在物质原点的中性模量。保持 \(\Lambda_i\ll|a_i-a_k|,|d_\ell V+a_i|,|e_j V+a_i|\)。\(USp(6)\) Higgs 至三个 \(SU(2)_i\)，在适用的先弱破缺后禁闭图，每节点留下五个 \(P_i\) 和一个 \(S_i\)。全纯匹配为

\[
\Lambda_i^3=\frac{\Lambda_H^2\prod_{\ell=1}^2(d_\ell V+a_i)\prod_{j=1}^3(e_jV+a_i)}{\prod_{k\ne i}(a_i-a_k)^2}.
\]

重基本对将全纯 beta 增加五，破缺矢量和一个反对称张量给出分母的四个质量幂。每个六双态节点有精确 s-confining \(W_i=\operatorname{Pf}M_i/\Lambda_i^3\)。定义 \(T_i=P_iP_i/\Lambda_i, H_i=P_iS_i/\Lambda_i\)，其成熟 Pfaffian 定理给 \(W_i=\mathcal U_i(T_i)H_i\)，\(\mathcal U_i\) 为两个 \(T_i\) 的 \(\bar5\) 收缩。当可见群为弱 spectator，该作用在物质原点不会给 \(A\) 秩分裂支产生 F 源。未建立一般可见强耦合修正或动力学选择 \(A\) 的作用。实际电 VEV 由 D 平坦对角矩阵实现，重中性 p/r 只需 Gaussian 完全平方，\(S\) 的质量混合在移位后仍留下一个强基本。这里的 \(\bar5_m\) 三代 \(F_j\) 是 elementary，三代 \(10\) 才是复合。未添加 \(SO(10)\) 的完整自旋表示。[Csáki–Skiba–Schmaltz，分裂和复合代](https://arxiv.org/abs/hep-th/9607210) · [Intriligator–Pouliot，精确辛 SQCD](https://arxiv.org/abs/hep-th/9505006)

## 4. 真实双重态与色交换匹配

设 \(\alpha_i=a_i/V\) 和

\[
G_{i,:}=\big(1,-(d_1+\alpha_i)^{-1},-(d_2+\alpha_i)^{-1}\big),\qquad R_{ib}=\Lambda_i G_{ib}.
\]

对 \(W_{\rm lift}\) 完全平方产生 \(H_i R_{ib}\bar h_b\)，而 \(W_d^{\rm el}\) 产生下型源 \(\mathcal D=\sum_{ij}y^d_{ij}T_i F_j\)，只耦合到 \(\bar H\)，\(y^d_{ij}=-\Lambda_i/[V(e_j+\alpha_i)]\)。\(G\) 可逆，因为有理函数 \(c_0+c_1/(d_1+x)+c_2/(d_2+x)\) 的分子最高两次，不能在三个不同非极点有零而不恒为零。\(y^d\) 是对角可逆矩阵乘 Cauchy 阵，\(e_j\) 互异时满秩。

在弱双重态行 \((H_i,H_0)\)、列 \((\bar h_b,\bar H)\)，质量阵为

\[
M_w=\begin{pmatrix}R&0\\ Vh^T&\mu_H\end{pmatrix},\qquad
u=-V R^{-T}h,\qquad N=\sqrt{1+u^\dagger u}.
\]

\(s=0\) 时恰有一对轻双重态，\(H_{u,\mathrm{light}}\) 的全纯方向为 \((u,1)\)，\(\bar H\) 提供下型。\(H_i,H_0\) 偶，\(\bar H\) 奇，完整规范匹配保持该手征核的质量选择规则。正则 leading K 下，\(Y_{u,i}=u_i/N\)（\(\mathcal U_i\) 采用单位上型系数的惯例），而 \(Y_d=y^d\)。取 \(h=(1,0,0)\) 时 \(u_i\ne0\) 可直接由 \( (G^T)^{-1} h\) 的留数式验证，其第 \(i\) 项为 \(\prod_\ell(\alpha_i+d_\ell)/\prod_{k\ne i}(\alpha_i-\alpha_k)\)。若 \(|\mu_H|\) 小于弱重阵最小质量 \(m_g\)，轻极点在树级正则图为

\[
\mu_{\rm weak}=|\mu_H|/N\,[1+O(|\mu_H|^2/m_g^2)] .
\]

例如在 \(M_w M_w^\dagger\) 中 \(\mu_H\) 只加 \(|\mu_H|^2 e_0 e_0^T\)。它的零向与 \(e_0\) 重叠为 \(1/N\)，而其余方向的 resolvent 使相对修正至多 \(O(|\mu_H|^2/m_g^2)\)。\(N\) 是该 Higgs 的反 elementary 重叠。由于颜色和双重态在禁闭之前已区分，完整强 K 可以改变数值，不能用全纯阵直接宣称全物理极点。若两图正则 K 与逆在层级族中一致有界，则质量阶数与 spurion 任意小性的结论保持。

**顺序匹配。** 先在高阈值积分出基本 \(H_0^c, C^c\) 与 \(\bar H^c,\bar C^c\)，避免把复合 \(H_i\) 外推到 \(V\)。该高色阵为

\[
M_{c,V}=\begin{pmatrix}\mu_H &a\\ b&\mu_C\end{pmatrix},\qquad a=\lambda_u v,\quad b=\lambda_d v.
\]

\(\bar H^c\) 的源是仍由电 preon 表达的 \(\mathcal D\)，而 \(H_0^c\) 的源为 \(Vh^T\bar h^c\)。高阵在 \(s=0\) 的两个特征质量由 \(a,b\) 产生，传播到 \(\bar h\) 的下型耦合却正比于 \(\mu_C/(ab-\mu_H\mu_C)\)。到达真禁闭阈值后，剩余色阵 \(R\) 连接 \(H_i^c\) 与 \(\bar h_b^c\)。等价全纯块与两个源为

\[
M_c=\begin{pmatrix} R&0&0\\ Vh^T&\mu_H&a\\0&b&\mu_C\end{pmatrix},\qquad
J_{\rm row}=(\mathcal U_i,0,0),\quad J_{\rm col}=(0,\mathcal D,0).
\]

写 W 的二次项为行场转置乘 \(M_c\) 乘列场，消去传播场给 \(-J_{\rm col}^T M_c^{-1}J_{\rm row}\)。对色投影的两个维五 SUSY 张量（按同一群论惯例）得到

\[
(C_5)_{k;ij}=\frac{\mu_C N}{ab-\mu_H\mu_C}\,(Y_u)_k(Y_d)_{ij} .
\tag{1}
\]

这里展示的是正则可见味图中的色源，包括 \(QQQL\) 和 \(U^cU^cD^cE^c\) 两种收缩。\(s=0\) 时两个源奇偶相异，\(M_c\) 仍可逆。用分母近似 \(ab\) 需要 \(|\mu_H\mu_C|\ll |ab|\)，与保持 \(s\ll\Lambda_i\) 相容。有限 K 的独立味矩阵和标准模型跑流会改变两种张量与弱 Yukawa 的数值关系，无法生成 \(s=0\) 的项。

**轻伙伴的核查。** \(C_4,\bar C_4\) 与 \(E_4,\bar E_4\) 是电荷 \(\pm1\) 的弱、色单态，质量分别为 \(\mu_C,m_E\)。\(E_3,\bar E_3\) 是一对超荷 \(\mp1/3\) 的色三重态，质量 \(m_E\)。这些是实际额外轻于禁闭的场，会在 \(s\to0\) 失去质量，不能从对称选择直接推断没有 \(1/s\)。在 \(|s|\ll\mu_{\rm Wilson}\ll \min\Lambda_i\) 的图保留它们，只有高质量态被消去，系数在 \(s=0\) 解析并服从 \(D\)。随后积分出 \(E\) 不会产生四物质超势交换，因为精确矢量荷禁止任何单 \(E\) 的轻物质源。\(C_4\) 系为物质奇偶偶的色弱单态，带电物质双线性中只有两轻子双重态的 singlet 可用；它缺少携带重子数的双线性，不能在这一步产生同一重子破坏四超场。微扰超势非重整化排除这一层的环路逆质量补偿。于是零点和至少线性抑制可延伸至服从两种奇偶、矢量荷，且保持所用质量隙的解析微扰。式 (1) 的单一味系数属于写下的作用，允许的 \(O(s)\) 新顶点可改变这一比例。未采用低能强规范的直接非微扰重子矩阵元或未指定的引力算符。

## 5. 固定弱质量时的可观测压低

同一个小 \(s\) 控制两处，\(\mu_H=\kappa_Hs,\mu_C=\kappa_Cs\)。由式 (1) 定义 \(|C_5|=|Y_uY_d|/M_{5,\rm eff}\)，则

\[
M_{5,\rm eff}^{-1}\simeq \left|\frac{\kappa_C}{\kappa_H}\right|\frac{\mu_{\rm weak} N^2}{|ab|}.
\tag{2}
\]

若把高 GUT 阈值 \(V\) 当作单色 Higgs 参考而比较相同的轻 Yukawa 且 \(|a|,|b|\sim V\)，实际振幅压低因子为 \(\Theta(\mu_{\rm weak}V/R_*^2)\)，其中 \(R_*=V/N\) 是轻 Higgs 的复合投影尺度。当 lift 条件数有界且三个 \(\Lambda_i\) 同阶，\(R_*\) 随禁闭尺度走。减小 \(R_*\) 在固定弱 \(\mu\) 下会削弱保护，分层窗口要求 \(R_*^2\gg\mu_{\rm weak}V\)。若保留同一匹配后线性 Wilson RG、wino/higgsino dressing、sfermion 谱和强子矩阵元，整个维五张量的共同抑制使各纯维五部分宽度按此因子的平方降低。全率仍有独立维六交换和可能的干涉，未预报绝对寿命或支化比。[Evans–Ibe–Yanagida 的独立乘积群分析](https://doi.org/10.1103/PhysRevD.103.035009) · [Kim–Lee–Sim 的 SUSY 维五 dressing 计算](https://doi.org/10.1103/PhysRevD.109.075035)

数值见证取 \(V=2\times10^{16}\) GeV、\(v=2V\)、\(\lambda_u=\lambda_d=1/2\)、\(d=(1.25,-1.5)\)、\(e=(-1.25,0.25,1.25)\)、\(\alpha=(-1,0,1)\)、\(\Lambda_H/V=10^{-4}\)、\(\kappa_H=\kappa_C=\kappa_E=1\)。\(|\Lambda_i|/V\) 为 \(8.70\times10^{-4},1.94\times10^{-3},1.26\times10^{-3}\)，末端最小电重媒介质量为 \(0.25V\)。leading K 中 \(N=1123.36\)，在 \(\mu_{\rm weak}=1\) TeV 时 \(s\simeq1.12\times10^6\) GeV，\(M_{5,\rm eff}\simeq3.17\times10^{23}\) GeV。与同一尺度上质量 \(V\) 的普通色载体、同相味张量相比较，振幅因子约 \(6.31\times10^{-8}\)，纯维五宽度因子约 \(3.98\times10^{-15}\)。这是固定低能映射的对照算例，\(Y_{u,i}\) 的模为 \((0.320,0.859,0.399)\)，明确缺少现实上型层级。\(Y_d\) 奇异值为 \((0.00844,0.00469,0.00347)\)，EWSB、软谱、现实味和复合 K 仍待建立。

## 6. 同一保护机制导致的规范匹配代价

树级规范动能给出

\[
\alpha_2^{-1}=\alpha_5^{-1},\qquad \alpha_3^{-1}=\alpha_5^{-1}+\alpha_4^{-1},\qquad
\alpha_1^{-1}=\alpha_5^{-1}+\tfrac85\alpha_4^{-1},\qquad \alpha_1=\tfrac53\alpha_Y.
\]

超荷附加系数来自 \(2\operatorname{Tr}(Y_4^2)=8/3\)，而 \(2\operatorname{Tr}(Y_5^2)=5/3\)。需要同时满足 \(\mathscr D=\alpha_1^{-1}+\tfrac35\alpha_2^{-1}-\tfrac85\alpha_3^{-1}=0\) 和 \(\Delta_{32}=\alpha_3^{-1}-\alpha_2^{-1}>0\)。二者都能由同一额外粒子谱检验。

设两个低弱重 Higgs 对质量 \(w_1,w_2\)，三个低色 Higgs 对质量 \(t_1,t_2,t_3\)，另一个重弱对在 \(O(V)\)。定义 \(R_{\rm th}=\prod_i t_i/\prod_j w_j\)。在低色 K 中 \(\bar h\) 从高色解继承 \(K_{c,\bar h}=I+V^2hh^\dagger/|a|^2\)（按实见证相位）；故 \(\prod_i t_i=|\det R|/\sqrt{\det K_{c,\bar h}}\)。另一方面三条非零弱奇异值乘积在正则图为 \(|\det R|N\)。若 \(w_V=\Theta(V)\) 为最大弱奇异值，得到

\[
R_{\rm th} = \frac{w_V}{N\sqrt{\det K_{c,\bar h}}}=\Theta(V/N) .
\]

这个式子忽略高质量消元的 \(\Lambda_i^2/V^2\) 相对误差和未知复合 K 阈值。色与弱的未知 K 及逆若有一致有界的特征值，层级对数只受有界改变。采用一圈近似、弱 spectator 跑流和集中禁闭阈值，其他预子及其对应轻家族在差分 beta 上属完整表示。在两种规范耦合差中记录实际不完整谱。若 \(\kappa_{H,C,E}\) 固定为有界非零常数，两个超荷 singlet 对加一个 spectator 色三重态对的总差分 \(\Delta b_{\mathscr D}=6/5\) 与 \(\Delta(b_3-b_2)=1\) 出现在 \(O(s)\)。每个低色对的 \((\Delta b_\mathscr D,\Delta(b_3-b_2))=(-6/5,1)\)，每个低弱对为 \((+6/5,-1)\)。相对仅有 MSSM 内容的参考，两条一圈修正为

\[
2\pi\delta\mathscr D=-\tfrac65\log(R_{\rm th}/|s|)+O(1),\qquad
2\pi\delta\Delta_{32}=-\log\frac{V^2}{|s|R_{\rm th}}+O(1) .
\]

\(O(1)\) 记与主层级无关的集中 GUT 阈值、固定的质量比例和低能参考差。在理想 MSSM 曲线于 \(V_0\) 共交的基准，未加模型阈值时 \(2\pi\mathscr D=-12\log(V/V_0)\) 且 \(2\pi\Delta_{32}=4\log(V/V_0)\)。在分层窗口 \(|s|\ll R_{\rm th}\ll V\)，用 \(\mathscr D=0\) 解去 \(\log(V/V_0)\) 后得到

\[
2\pi\Delta_{32}\big|_{\mathscr D=0}
=-\tfrac75\log(R_{\rm th}/|s|)-2\log(V/R_{\rm th})+O(1) .
\tag{3}
\]

相同的小 \(|s|/R_{\rm th}\) 能把维五振幅压低，式 (3) 同时使所需 \(\alpha_4^{-1}\) 为负。复演中取理想参考 \(V_0=2\times10^{16}\) GeV，固定 \(s\) 与无量纲阈值比，\(\mathscr D=0\) 位于 \(V\simeq4.57\times10^{15}\) GeV，\(\Delta_{32}\simeq-5.63\)。这是分层、最小阈值谱与一圈近似下的结构性不匹配。增添完整 \(5+\bar5\) 无法改变式 (3) 的两个差分，独立的不完整阈值或另一种嵌入才改变主对数关系。实际弱规范两圈、全 K、软阈值和强阈值仍未计算，数值不能作为全部参数区的实验排除。额外稳定 \(E\) 多重态的实际宇宙史也没有建成。

## 7. 科学裁定与复演

在单个经济的可重整非阿贝尔父作用中，复合手征三代的 \(10\) 与保护双重态、切断维五色交换可以相容，且有非零三次耦合的弱渐近自由流域。关键是传播源的分离、其微观异常检查及实际弱 Higgs 重叠，式 (2) 给出资源尺度的实质条件。把抑制做强会放大规范耦合匹配的已量化困难，因此本构造是一个可以传递的机制见证与阈值反例。\(A\) 的秩分裂支未动态选定，\(V,s\) 尚为电输入，现实上型谱、软破缺与绝对质子寿命开放。未移除历史母体或声称穷尽文献中的乘积群模型。

运行 `OPENBLAS_NUM_THREADS=1 python replay.py`（NumPy 与 SymPy）生成 `results.json`。代码核对电异常、superpotential UV 指数、联接的 F 平坦与真 Hessian、规范切向和超荷、秩三禁闭匹配、源间色逆元以及色/弱物理阈值的 leading 对照。显式数值检查还复现全部相关色 Higgs 在 \(s=0\) 有质量、维五色传播严格零和 \(\mathscr D=0\) 的负 \(\Delta_{32}\)。解析结论所用的全纯图、一圈近似或一致 K 有界条件见各节。
