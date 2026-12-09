# 三代复合手征物质的渐近自由父作用与动态尺度

2026-12-01 · P11 checkpoint-201 · 主统筹直接推导

同一个四维 \(N=1\) 电作用中，两个真实规范凝聚与带荷秩锁的反馈共同固定两个中性尺度。三个渐近自由 Sp 子部门随后产生三个复合 10。这个父作用去掉了第九批竞争模型中阻止弱 UV 完成的纯 singlet 三次项。可见群和隐藏因子的耦合可以连同全部 Yukawa 一起趋于高斯点。由同一尺度比产生的下型层级在匹配中为 \(1:\tau:\tau^2\)，并伴随可计算的低质量颜色伙伴与重子破坏代价。上型保持同阶，绝对下型偏小，仍缺现实味谱。

## 1. 两种高能障碍

实际使用 CQ84 §§2–6、第二层 A §§2.1–2.6 与 CT07 §§2–5 原件。CQ84 指定可见群有 \(b_v=-101\)，减少若干媒介无法挽救同类独立可见群。第二层 A 的三个一圈 \(b_a>0\) 回避了该指数障碍，但原电超势有 \(Z_{12}V^2,Z_{34}V^2,U\chi^2,L_2V^2\) 等纯规范单态三次项。

在正则动能、弱耦合物理归一，将三次张量写成 \(W=Y_{ijk}\Phi_i\Phi_j\Phi_k/6\)，\(t=\log\mu\)。在 singlet 子空间 S，一圈 \(16\pi^2\gamma_S=Y_{S,pq}Y_{S,pq}^\dagger/2\succeq0\)，任意规范耦合都没有直接负项。令 \(A_S=Y_{S,S,S}Y_{S,S,S}^\dagger\)（后两腿收缩），\(N=\|Y_{S,S,S}\|_F^2\)。超势 beta 全来自三腿 \(\gamma\)。于是
\[
\dot N=6\operatorname{Tr}(\gamma_S A_S)
 \ge \frac{3}{16\pi^2}\operatorname{Tr}A_S^2
 \ge \frac{3N^2}{16\pi^2\dim S}.
\]
包括其余三次张量对 \(\gamma_S\) 的正贡献。高斯邻域内高阶相对小，因为任一 singlet 外腿需以 Yukawa 接入 \(\gamma_S\)，二次型修正含同一外腿 Yukawa 与额外小耦合。对受控趋向高斯点的轨道，非零纯 singlet 张量无法收敛至零。判据限定弱 UV 渐近。质量阈值以上使用无质量 RG。N=1 anomalous dimension 与 beta 约定见 Martin–Vaughn (2.3)–(2.10)。[一手文献](https://arxiv.org/html/hep-ph/9311340v4)

以下重新选择作用。两个凝聚块提供不同的尺度齐次性，带荷场的实际反馈提供第三个幂次，去掉全部微观纯 singlet 三次项。沿用 Sp 分裂禁闭与手征外态的成熟机制。[Csáki、Skiba、Schmaltz 原文](https://arxiv.org/pdf/hep-th/9607210)

## 2. 电作用、选择规则与全部弱 UV 轨道

规范群 \(USp(6)_H\times SU(5)_v\times SU(2)_1\times SU(2)_2\)。USp 与 SU5 的带荷内容继承第二层 A，保留两个 14 维无迹辛自伴矩阵 \(A,B\)，\(P:({\bf6},{\bf5})\)，\(S:({\bf6},{\bf1})\)，三对 \(p_j,\tilde p_j:({\bf6},{\bf1})\)，各三份 \(F_j,f_j:\overline{\bf5}\)，\(H_u,H_d:{\bf5},\overline{\bf5}\) 和一个可见伴随 \(\Sigma\)。删去全部原尺度和秩 flip。两个真实规范单态 \(V,X\) 在经典原点无显式质量。隐藏 \(SU(2)_1\) 有四对基本表示，\(SU(2)_2\) 有五对，共轭与基本在 SU2 中等价。前四对质量 \(y_1 V\)，后组的三对质量 \(y_2 V\)、两对 \(z_2 X\)，均来自实际规范不变的三次超势 \(W_Q\)。各组可用向量味对称保持所给块结构。

取 \(h,s>0\)，其余固定实无量纲数。记 \(D_p=\sum_j d_j\)，\(J\) 为辛型，彩色场的规范收缩省写。完整三次超势在 \(W_Q\) 外为
\[
\begin{aligned}
W_{AB}&=s\{\,aX\operatorname{Tr}A^2/2
          +bX\operatorname{Tr}B^2/2+\ell\operatorname{Tr}(A^2B)
          +\kappa\operatorname{Tr}B^3/3\,\},\\
W_\Sigma&=s[\,\sigma X\operatorname{Tr}\Sigma^2/2+\operatorname{Tr}\Sigma^3/3\,],\\
W_p&=h\sum_j[p_j^TJ(d_jV+A)\tilde p_j+p_j^TJ(VS+PF_j)+(P f_j)^TJ\tilde p_j],\\
W_{\rm ew}&=h[(P^TJS)H_d+XH_u(\textstyle\sum_j f_j-D_pH_d)+(3\sigma X+\Sigma)H_uH_d].
\end{aligned}
\]
没有外加小质量项。裸超势的数值关系定义此模型，最后一行需保持指定的全纯匹配。微观 \(X^3,V^2X\) 取零。它们在受控高斯 UV 边界上必为零，Wilsonian 微扰非重整化保持此子空间。有效作用可以从真实带荷物理重新产生 \(X^3\)，必须计入非微扰匹配后的反馈。

一个可取的 \(\mathbb Z_4^R\) 给 \(V,A,H_u,H_d,F_j,f_j\) 荷 0，\(X,B,\Sigma\) 荷 2，所有 USp 基本场荷 1。质量用 \(V\) 的 SU2 对取两场荷 1，用 \(X\) 的对取荷 0。超势荷 2。四个规范 instanton 荷（包括 gaugino，以 \(2T_{\rm fund}=1\) 计）依序为 \(8,12,4,0\)，均为 0 mod 4。普通可见立方反常相消，USp 与 SU2 的模 2 全局指标为偶。可沿用第二层 A 的非 R 物质奇偶，保持三次 \(TFF\) 禁戒。维五 \(TTTF\) 允许。这里没有动态引力下的离散 gauging 结论。

四组 \(b_a=2,3,2,1\)。在弱 UV 且 Yukawa 子领先的轨道上 \(g_a^2\simeq8\pi^2/(b_at)\)。三次 \(Y_I\) 的负项给 \(Y_I\sim t^{-p_I}\)，\(p_I=\sum_{a,\text{三腿}} C_a(R)/b_a\)。每一项至少有两条实际带荷腿。USp 基本 \(C=7/4\)、14 维 \(C=3\)，SU5 基本 \(C=12/5\)，SU2 基本 \(C=3/4\)。整个允许非零张量的最小 \(p_I=3/4>1/2\)。

存在性可作小比率 bootstrap。选足够高的共同弱匹配点 \(t_0\)，全规范耦合比率在其一圈渐近值附近，\(\|Y(t_0)\|^2t_0\) 足够小。导数估计 \(\dot{\|Y\|}\le-(p_{\min}-o(1))\|Y\|/t+O(\|Y\|^3)\)。以 \(1/2<p'<p_{\min}\) 为约束 \(\|Y(t)\|\le C t^{-p'}\)，正项包络相对 \(1/t\) 趋零，二圈规范改动相对一圈可积至 \(g_a^{-2}=b_at/(8\pi^2)+O(\log t)\)。小比率区域严格向内，全部耦合奔赴高斯点。其 UV 完成含义是受控 Wilsonian RG 的渐近自由轨道，限定通常微扰 RG 的适用范围。在向任意深层级取极限时，可同步减小匹配点的 Yukawa 来保持小比率。固定非零 Yukawa 只在有限弱规范窗口见证。

## 3. 真正的秩锁和真实凝聚反馈

### 3.1 带荷秩

在 \(X\ne0\) 的图中，以重数二的 \(A_i/X=(\alpha,0,-\alpha)\)，\(B_i/X=(\beta,-2\beta,\beta)\)。无迹 F 方程给
\[
\beta=-a/(2\ell),\qquad \alpha^2=3(\kappa\beta^2-b\beta)/\ell.
\]
例如 \((a,b,\ell,\kappa,\sigma)=(1,2,1,1/2,1)\) 时 \(\beta=-1/2,\alpha^2=27/8\)。对角实图 D-flat，USp6 破至三个 Sp2。每对 \(i,j\) 的 Hessian 除共同 \(sX\) 因子为
\[
\begin{pmatrix}a+\ell(B_i+B_j)/X & \ell(A_i+A_j)/X\\
\ell(A_i+A_j)/X & b+\kappa(B_i+B_j)/X\end{pmatrix}.
\]
其核正是规范轨道 \((A_i-A_j,B_i-B_j)\) 的方向。两端的物理系数 \(b+2\kappa\beta\ne0\)。沿对角的迹零模式 \(t=(1,0,-1)\)、\(u=(1,-2,1)\) 归一化后，两个 2×2 块行列式为 \(-4\ell^2\alpha^2/3\) 与 \(6a\kappa\beta\)，均非零。共有 12 个 Goldstone chiral，其余 16 维 Hessian 非奇异。可见群同时取 \(\Sigma=\sigma X\operatorname{diag}(2,2,2,-3,-3)\)，去掉规范轨道后，octet/triplet/singlet 二次系数 \(5,-5,-1\) 乘 \(s\sigma X\)。

沿重场 F 解，\(W_{AB}+W_\Sigma = D X^3\)。带荷场的质量双线性部分与三次部分在驻点满足 \(2W_2+3W_3=0\)，故
\[
D=s[(2a\alpha^2+6b\beta^2)/3+5\sigma^3]=33s/4
\]
（给定见证）。这个项由秩锁和可见破缺产生。删掉它会改变两个凝聚的联合 F 方程。可见 \(P,S,p,\tilde p,F,f,H_u,H_d\) 零背景，\(A,B,\Sigma\) 对 \(F_X\) 的作用仍完整计入。

### 3.2 两个非零主尺度来自联合 F 方程

隐藏各组重 quark 以上是同一电作用。当 \(m\) 矩阵满秩时，\(\Lambda_{\rm pure}^{6}=\Lambda_i^{6-N_f}\det m\)，每组两 gaugino 枝 \(W=\pm2\Lambda_{\rm pure}^3\)。可用质量形变移去每一对，最终用 pure SU2 的两个真空和规范源验证。沿本弱重阈值图使用 holomorphic decoupling。在固定慢 \(V,X\) 源的 Wilson 匹配中，两纯规范扇区独立，可加两个源超势。[Intriligator–Seiberg 原文 §1.2、§4.1](https://arxiv.org/pdf/hep-th/9509066)

写 \(\mathcal A=+2\Lambda_1 y_1^2>0\)，\(\mathcal C=-2(\Lambda_2 y_2^3 z_2^2)^{1/2}<0\)。固定两支后
\[
W_{\rm red}=\mathcal A V^2+\mathcal C V^{3/2}X+D X^3.
\]
两个带动能尺度的 F 方程 \(2\mathcal A\sqrt V+(3/2)\mathcal C X=0\)、\(\mathcal C V^{3/2}+3DX^2=0\) 得
\[
X_*={64D\mathcal A^3\over9\mathcal C^4},\quad
V_*={256D^2\mathcal A^4\over9\mathcal C^6},\quad
\tau={X_*\over V_*}={\mathcal C^2\over4D\mathcal A}.
\]
比例来自两个独立的 RG 不变量及无量纲电耦合，可以从弱规范 UV 边界得到指数分离。令 \(D=0\) 会使 \(F_X\) 在此非零图无解。消元后 Hessian 的 \(VV\) 元素为 \(\mathcal A\)，\(XX=6DX\)，\(VX^2=9\mathcal A DX\)，\(\det=-3\mathcal A DX\)。对正则正定 K，SUSY 标量质量平方非负，规范商后中性锁无平坦。低频 Schur 质量 \(W_{VV}-W_{VX}^2/W_{XX}=-\mathcal A/2\) 给极轻方向，物理极点需用实际 K。沿真空 \(W_1=(9/4)DX^3,\ W_2=-3DX^3,\ W_{\rm tot}=DX^3/4\)。两个凝聚实际同阶，固定全纯源的比 \(W_2/W_1=-4/3\)。

两者强尺度皆 \(\sim D^{1/3}X\)。选 \(D\ll z_2^3\)、\(\tau\ll1\)，可把最后 quark 阈值放在强尺度之上。带荷锁的二次尺度 \(sX\) 比凝聚尺度低。另选 \(\Lambda_H,\Lambda_5\) 保持分裂与弱可见匹配。平直 global SUSY 的非零 \(W_{\rm tot}\) 使嵌入超引力后存在独立的真空能问题。可见群及跨所有阈值的最终量子动力学仍需研究。

## 4. 同一个尺度比的实际手征与味后果

在 \(\Lambda_i\ll sX,\ g_H X\) 且 \(hV\gg X\) 的分裂窗口，三个低能 Sp2 都留一个 \(S_i\) 和五个 \(P_i\)，得到实际 \(N_f=3\) 的 s-confinement。每个基元的 \(PP\) 是 10，\(PS\) 是 5。每个 Pfaffian 给 \(U_i(T_i)H_i\)，\(U_i\) 为 Pfaffian cofactor，\(T_i=P_iP_i/\Lambda_i,H_i=P_iS_i/\Lambda_i\)。基本的三个 \(F_j\) 提供三代 bar5。Sp2 低能闭合与全纯尺度权重来自成熟精确动力学。[Intriligator–Pouliot 原文](https://arxiv.org/abs/hep-th/9505006)

在 \(A\) 对角 holomorphic gauge 中，物理 \(B_{ik}\) 质量 \(m_{ik}=s[bX+\kappa(B_i+B_k)]\)。一圈 Wilson 匹配给
\[
\Lambda_i^3=\Lambda_H^2\prod_{j}h(d_j V+A_i)
                \prod_{k\ne i}{m_{ik}\over(A_i-A_k)^2},
\]
吸收 scheme 常数。三个 heavy p 对给 \(+3\)，断裂规范与 A 给 \(-4\)，两个 B 交叉给 \(+2\)，从 \(b_H=2\) 到 \(b_i=3\)。也可先在 \(B\) 重窗口用标准单 \(A\) 分裂式，再对非零物理阈值全纯延拓。未求 SU5 强效应或所有物理规范化阈值。在 \(\tau\to0\)，三个 \(\Lambda_i\) 比均有非零有限极限。见证的中心与端点比趋 \(6^{1/3}\)。

令 \(\tilde a_i=A_i/V=\tau(\alpha,0,-\alpha)_i\)，\(C_{ij}=1/(\tilde a_i+d_j),\, L=\operatorname{diag}(\Lambda_i)\)，\(r=C^{-1}{\bf1}, v=C^{-T}{\bf1}\)。实际消去重的 \(p,\tilde p\) 后，弱双重态块为 \(h\begin{pmatrix}-LC&L{\bf1}\\X{\bf1}^T&-X D_p\end{pmatrix}\)，色块右下加 \(5h\sigma X\)。Cauchy 恒等式 \({\bf1}^T r={\bf1}^T v=\sum_j d_j\) 保证恰一个轻双态对。原设计的全纯耦合关系仍需给定，Higgs \(\mu\) 无对称保护。重可见组合可先以 F 消去再禁闭。块式给零动量匹配，只在相应有效域解释为 pole。

在明确的 unit composite leading K 图，上型相对系数 \(Xv_i/\Lambda_i\)，下型矩阵 \(-(h/V)L C\,\operatorname{diag}(r)/\sqrt{1+r^\dagger r}\)。这里三行合并，第二层仅两行接近。对三行作有界常数变换，得到阶 \(1,\tau,\tau^2\) 的值、一阶、二阶差商。极限三列是 \(d_j^{-1},-d_j^{-2},d_j^{-3}\)，Vandermonde 非奇异，\(r_j\) 极限非零。相对下型奇异值为 \(1:\Theta(\tau):\Theta(\tau^2)\)。物理归一只在实际 flavor K 与逆一致有界时保留这些幂阶。\(v_i\) 都 \(\sim\tau^{-2}\)，上型全部同阶，见证中心/端点约 \(2/6^{1/3}=1.10\)。实际下型总代理 \(\sim h\Lambda_i/V\)。分裂要求 \(\Lambda_i\ll sX\)，给最大下型 \(y_b\ll hs\tau\)（有界 K）。这是受控极限中的实质压低。现实 QCD、软破缺和电弱边界独立。

同一尺度比有可计算的颜色代价。色交换系数含
\[
(M_c^{-1})_{jk}=\frac{r_jv_k}{h\Lambda_k}
     \left(\frac1{5\sigma}-\frac1{d_j+\tilde a_k}\right),\qquad 1\le j,k\le3 .
\]
由 \((C^{-1})_{jk}=r_jv_k C_{kj}\) 得到。连接 \(U_k(T_k)\) 与其它代 \(T_iF_j\) 的独立色算符（\(i\ne k\)）系数再乘 \(h\Lambda_i C_{ij}/V\)。取 \(d=(2,3,4)\)、\(\sigma=1\)，有未抵消的通道 \(|C_5|V=\Theta(\tau^{-2})\)，以可见破缺尺度计则 \(|C_5|\sigma X=\Theta(\tau^{-1})\)。这两个无量纲代价不能换算成改变整体尺度时质子寿命的单调性。实际 soft dressing 和强子矩阵元未算。层级增大时色交换代价与下型益处由同一尺度比控制。

## 5. 科学状态

这个重构把真正规范凝聚、全部 Yukawa 的弱 UV 轨道与三代禁闭子部门放进同一个可重整电作用。秩锁同时提供了尺度选择所需的反馈。手征数在这个真空实现，允许其它历史。共用尺度比对下型层级和色传播的不同影响是实际匹配关系。上型和绝对下型、荷保护色交换、实际 K、超对称破缺、非微扰可见群与引力仍需新物理。CQ84 的单 Pfaffian 与这一路的两 RG 尺度属于不同电作用。chiral_parent 的两可见群实现也是另一电作用。若在新母体中同时采用这些机制，耦合、场内容及 Ward/反常需从头推导。

复演重建完整辛矩阵 Hessian、带荷零模、隐群阈值、凝聚反馈和符号 Hessian，再以 90 位精度检验味层级和颜色交换阶。数值只复核指定 Wilson 见证与解析结果。
