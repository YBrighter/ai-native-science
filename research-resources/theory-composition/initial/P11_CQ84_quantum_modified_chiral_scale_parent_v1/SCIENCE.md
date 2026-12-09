# P11-CQ84｜由同一个量子形变介子空间产生手征物质、味层级和尺度

2026-12-01，第九批独立基础理论科研 v1。核心增量：以一个有明确电场内容与全部可重整超势的 N=1 辛规范母体替代 SU(8) 非 SUSY 路线与 CT06/189 的独立尺度路线。强部门的同一个量子约束直接参与三代复合手征场的 Yukawa 和多尺度锁定。最小中性内容有不可分离的 RPV，增加有真实荷的中性物质后可用 Z4/规范中心的物质奇偶与分级中性介子绕过；新增真实传播媒介产生上型质量并在同一背景上给出 Higgs 双重态与三重态的树级分裂。可见规范群的 Landau 问题很严重；不宣称现实统一完成或优先权。

## 1. 原件如何改变问题

实际读取第九批 launch.md，核对八个 ZIP 的 SHA-256 与 launch 锁一致。第八批原 CQ70 通过 SU8 的 56+28+9bar8 得净三代，以真实矢量混合取轻核。第二层的 rank-one 上型被189纠正：漏掉高背景 epsilon PP'Phi 导致错误的轻嵌入，完整四维外积约化表明可分解二形式使有限 EW 上型至少一零模；不可分解扰动恢复三阶，普通线性内禀对称却允许实际重媒介生成破坏层级的维六阈值。190改用锁定味荷与隐藏瞬子，191真实右嵌入的动力学 Gram 矩阵将隐藏相位传入弱流而树有色行列式仍实；192证明规范圈取向反项将相位传入强角。193用旧载体质量的相位引入 PQ，194用真实无反常规范组合 11P+12Q 使解析局域品质首阶升至14维，完整可见父群 b0=-22/3，仍有短瞬子与真实 QCD 匹配限制。

CT06-H 的精确强阈值与乘子链能从一个 Lambda 得多个尺度，但在 rank 质量偏移 deltaV 下层级受损；CT06-R 是独立模块。CT06 §9 的两个边界尤重要：从 singlet tensor 分裂同质可见味基本场不能只靠中性配对让一个 block 有手征而另一 block 全中性；Sp(6) 旧复合三代母体的可见手征介子在 SU5 对称背景全部为零，s-confining W 对其至少三次，因此不直接提供中性量子尺度选择。第二层给出 CT06-R 的真实高阶阈值反例及有正荷方向的解析超势保护（未覆盖逆重质量）。189 用不同 SU2 电母体的量子变形得到尺度锁与保护；190 的可观测质量比证明共同全纯质量载体并不保证同一量子软响应，191 冻结 N=2 短态可保护比值，促动后有不同费米和玻色响应。这里不能使用那些数值、轴子质量、谱或软响应作为本理论结论。

我的绕行：让带可见荷的基本物质为 vectorlike，却让受同一量子约束的双线性介子含三个 10；其共轭方向由反常一致的 elementary flips 真实配掉。可见中性、可有非零 VEV 的 cross 介子来自同一批带荷基本场。强量子约束在可见未破缺（对角群）背景非零。这与 CT06 的同质 block 或 5+1 复合母体不是同一个假设，因此不违反其禁阻。

## 2. 电父作用与精确强量子约束

四维 global N=1 SUSY，规范群 USp(24)×SU(5)_v，前者按 Intriligator–Pouliot 记号 Sp(Nc), Nc=12。26 个强 fundamental chiral：Q_i^a (5), B_{i,a} (bar5), i=1,2, a=1..5，另六个可见 singlet r_{A_l},r_{B_l}, l=1,2,3。Nf=13=Nc+1。注意 B 在此为 anti5 preon，后面的 messenger 使用不同记号。所有场有传播正动能；电超势只含以下列出的三次项。Λ 是强全纯 RG 不变量，吸收原论文 Eq.(7) 的 2^(Nc-1) 及固定取向相位。以弱规范 SU5 先作 spectator / 微扰 gauging；不声称两个规范群的非微扰效应同时精确已解。

在标准 SQCD 量子修改模空间上 M_{IJ}=q_I J_s q_J (质量维数2)，M=-M^T，Pf M=Λ^26。对 singlet/弱 gauged source tree W(M,S)，使用同一 holomorphic constrained description：W_eff = W_tree + A0(Pf M-Λ^26)，A0 是约束表示的辅助乘子，不是新增传播基本场。该量子约束的原始出处实际读 Intriligator–Pouliot, hep-th/9505006, §§2–3 Eq.(7)，见参考。带传播 flips 的超势可视为动态质量源，按全纯积分入/出，约束只用于非奇异局部图；物理 K 不是该精确关系的一部分。强群 b_h=3(12+1)-13=26，偶数 fundamental 无 Witten 异常。

把强味顺序写为 Q(10), B(10), r(6)，

```
M = [[A,U],[-U^T,N]], A=[[L,C],[-C^T,R]]
L=QQ, R=BB, C=QB, U=(U_Q;U_B), N=rr.
```

各块在可见 SU5 下：L=3·10+15，R=3·bar10+bar15，C=4·(24+1)，U_Q=12·5，U_B=12·bar5，N=15 singlets。L 的三个 10 来自 Sym²(二维 copy)⊗∧²5，不是添加三份 elementary 10 作为轻谱假设。325 个反对称分量减一个量子约束，局部复维324。

定义实际 chiral singlets V,X,Y,Z1,Z2,Z3,Z_mu，六个 ratio flips。W_scale=

```
P1 (X^2-e^2 V^2) + P2 (VY-X^2)
+ P3 (V Z1-Y^2) + P4 (V Z2-Z1^2)
+ P5 (V Z3-Z2^2) + P6 (V Z_mu-Z3 Y).
```

0<e<1 是裸无量纲参数，不声称由动力学决定。正支 V,X,Y,Z_j 非零。另加下述 275 个 meson flips：对每个待锁 meson 分量 m，取共轭可见表示的传播场 T_m 与 W_flip = ∑ T_m(m-m_ref)。配对使用可见规范不变量。m_ref 非零处均可见 singlet 分量，且是 V,X,Y 的二次；此为实际可重整电超势 T_m(q q - quadratic)，不是有效质量表。

- L 中 15 置零，保留三个 10；R 的45维全置零。
- C 的100维取 V² I_10（所有非对角 copy、adjoint 都为零）。
- U_Q 60维全置零。U_B 60维仅保留下列 4 个 bar5（20维），其正交补40维为零：F1=U_{B1,A1}/V0，F2=U_{B1,A2}/V0，F3=U_{B2,A3}/V0；H_d 方向为 (U_{B1,B1}+U_{B2,B2}+U_{B2,B3})/(sqrt(3) V0)，即沿该三分量单位向量。这里 B1/B2 位于 B preon copy、B_l 位于 r 的第二种中性 flavor；V0 为真空值，仅是低能坐标归一，不出现在电作用的投影系数中。
- N 的15维取 diag(V² ε2, X² ε2, Y² ε2)，顺序 (A1,B1,A2,B2,A3,B3)；其余零。

最后加入 W_source=λ VY²（λ 是固定可取小的无量纲数，不是任意额外能标）。该三次项与 flips 一起是同一电作用，不能把 flips 错当无动力学的手写条件。F_T=0 精确锁定上述分量，F_P=0 锁定比例。F_base=0 决定实际翻转场的非零 VEV。下节证明在非零支这些方程有解；在未规范化可见对称背景，非单态 VEV 为零，singlet flip VEV 可非零。

## 3. 单强尺度、真空及完整手征核

参考点 L=R=U=0，C=V² I_10，Pf A 的固定取向符号并入 Λ，故

Pf M=V^20 V² X² Y²=V^22 X²Y²=Λ^26.

在同一作用的正支，X=e V, Y=e² V, Z1=e⁴ V, Z2=e⁸ V, Z3=e¹⁶ V, Z_mu=e¹⁸ V，且

```
V = Λ e^(-3/13)
X = Λ e^(10/13)
Y = Λ e^(23/13).
```

此处 e 是数学变量，不是自然常数 exp(1)。若换 e 是换裸耦合，不是扫描一个固定作用内任意的真空。正支存在而未要求唯一物理世界。Λ 是唯一显式维度转变；可见弱 gauge coupling、e、λ、后述 messenger 耦合都是裸无量纲数据，弱可见的 Landau 尺度和 UV 截止不是已从 Λ 预测的基本量。

局部满秩证明：275 个 meson 线性锁对固定 V,X,Y 的独立方向是单位矩阵。留下的七个尺度变量的六个 ratio 方程加一个 Pf 方程，按真空单项式归一后作对数线性化，在 (V,X,Y,Z1,Z2,Z3,Z_mu) 上的行依次为

```
[-2,2,0,0,0,0,0]
[1,-2,1,0,0,0,0]
[1,0,-2,1,0,0,0]
[1,0,0,-2,1,0,0]
[1,0,0,0,-2,1,0]
[1,0,-1,0,0,-1,1]
[22,2,2,0,0,0,0]
```

det=52。约束模空间非奇异，剩下 324+7-275-6=50 个局部 light composite chiral 坐标，即 3×10+4×bar5；引入 elementary H_u:5 后为 55 维。取坐标 (ell,z)，ell 是轻 charged 字段、z 是全部281个可独立锁的重 base 坐标。非奇异 Jacobian J 使 F_z = W_source,z + J^T T=0 解出真实 T；F_ell 在 ell=0 时因 SU5 不变量没有线性项严格零。W_source 在参考支非零，故是 global SUSY 真空，不是 SUGRA Minkowski 证明。重 chiral Hessian 具有 [A,J^T;J,0]，J 可逆即无重平坦（在正则正定 K 假设下重 scalar Hessian 正）；不等于已经求得全部物理质量，更不证明所有重态都在统一尺度。下文的精确全纯有效作用从这些重场的 F 方程消去，不把其零能静态消元当成所有能量的传播。

弱 Higgs chart：20个 charged preon 指向10个 strong symplectic pair，每个 cross V²，r 第一对在另一个 pair 产生 V²，第二对在最后一个 pair 产生 X²；第六对的 Y² 是量子项，不能用 rank26 的电经典矩阵假装实现。强规范群被前22个 rank 完全 Higgs；若 gauge SU5_v，则 charged preon VEV 由 strong 变换补偿，保留对角 SU5_D。其嵌入 fundamental 分解为 2(5+bar5)+4singlet，指数4。规范 tree matching 1/g_D²=1/g_v²+4/g_h²（相同生成元迹归一），不能将旧 SU8 耦合带来。D-flat 参考取 Q,B 匹配等幅正交，neutral 高 V、X pair 各自等幅，singlet flips 不产生可见 D；后续 adjoint 对角 Hermitian。量子修正沿 SU5 invariant chart，不生成可见 adjoint D 期望。强阈值匹配：先去 11 对高 Higgs，残余 Sp(1) Nf=2 的 Λ_2^4=Λ^26/V^22=X²Y²。X/Λ_2=sqrt(X/Y)=e^(-1/2)。W_source 使最后一对电质量的量级 m3=3λV/26；若其先解耦，Sp(1),Nf=1 的 Λ_1^5=m3 Λ_2^4，X/Λ_1=(X³/(m3 Y²))^(1/5)∼(λ e)^(-1/5)。因此同一全纯支存在逐级弱 Higgs 的形式控制窗口（需电 Yukawa 与弱 gauge 在有限区间可控），不能在 e=.2 的有限示例自动宣称很弱。Kähler 与实际 pole/软响应仍需推导。

## 4. Pfaffian 直接生成味，而非从外部装上三代

精确恒等式 Pf M=Pf A Pf(N+U^T A^-1 U)。在锁面 R=0,C=V²I、U_Q=0 时，Pf A=±V^20，与任意保留的 L 无关；(A^-1)_{BB}=V^-4 L，故

```
N_eff = N + U_B^T L U_B / V^4.
```

这就是同一个强量子约束对三代复合物的非线性依赖。以低场坐标 L=V0 t，U_B=V0 f 定义归一化的外积 copy basis；t_12 采用 1/sqrt(2) 的 offdiagonal 计数，与 t11,t22 正交；f 的 flavor 坐标为4维选定方向。n_l=(V²,X²,Y²)。在真空展开 Pf(N_eff)，一阶于 cubic invariant ΔN_l：Pf=Pf N[1+∑ ΔN_{A_l,B_l}/n_l+O(ell^6)]。DeltaN_l=(1/V0)∑_{ij} f_{i,A_l,a} t_{ij}^{ab} f_{j,B_l,b}。其余 offdiagonal l 不贡献 cubic。以 t_i 按 (11,12,22) 排序。保持 e 与全部裸参数固定，隐式函数给出

δV/V0=-(1/26)∑ ΔN_l/n_l+O(ell^6)，
W_source|lock=λ e⁴ V³，
W_d^(3)= -(3λ/26) ∑ (Y0²/n_l) ∑_{ij} f_{i,A_l,a} t_{ij}^{ab} f_{j,B_l,b}。

这里明确使用实际非零 W_source；若 λ=0，不能仅由量子约束宣称 Yukawa。参考 H_d unit vector 含三个各 1/sqrt(3) 的分量，选定 F1、F2、F3 后得到裸 Wilson 矩阵（总体号可再相位）

```
Y_d = -(3λ/26)/sqrt(3) diag(e^4, e²/sqrt(2), 1).
```

三代 t,F 来自同一个 L、U_B 空间。SU5 级别带电轻子共享 Y_e=Y_d^T（取常规 SU5 Yukawa 归一），不是现实质量关系已解决。对 e>0 满秩，层级 e⁴:e²:1。未算完整 K；在各轻子空间的规范化 Gram 及其逆相对 e 一致有界的条件下，奇异值幂律不变；仅凭 holomorphic 结果不能宣称物理极点比例。λ 的绝对量仍是输入。

### 4.1 为什么最小的中性内容真实失败

若仅两个 neutral flavors，Nc=10，Nf=11，同样两个 vectorlike 5 copies；U_B 仅四个 bar5，若全保留为三代与 H_d，Pf 诱导的 trilinear 是 β: ∧²(C²⊗C²)→Sym² C²，β(f,g)=sym(f_col1 g_col2^T−g_col1 f_col2^T)。它投影到 Sym² copy×∧² neutral。选任一 unit H_d，按 leading canonical flavor metric 用 U2×U2 Schmidt 分解为 (a,0,0,b)，a,b≥0,a²+b²=1；正交三维 matter 用 w=(b,0,0,-a),p=(0,1,0,0),q=(0,0,1,0)。在正交 t11,t12,t22 中，Y_d 列 β(h,w),β(h,p),β(h,q) 的奇异值为 {a,b,1/sqrt(2)}，RPV 列 β(w,p),β(w,q),β(p,q) 为同一集合。全秩 down 当且仅当 ab≠0；此时三种 trilinear RPV 通道同阶且满秩，甚至最小层级也无法同时给出两个很小的 down ratios。即使 ab=0，RPV 仍 rank2。此等式限定规范的 leading metric；任意可逆的场归一不能把非零 tensor 变成零。若另行引入独立 Yukawa 或不同 neutral 内容，这不是普遍 RPV 定理。最小母体若用此 Pf 源产生真实 down，不是可行的现实物质机制。

### 4.2 新母体的奇偶保护来自基本场与规范中心

给 Q +1，B -1，r_A -1，r_B +1 的 global Z4 荷，所有 scale singlet neutral。flips 取负的介子荷。所有实际非零被锁介子均为 0 mod4；L 中三个 10 为2，F1–3为−2，H_d 为0。H_u 与 Higgs/adjoint sector 为0，up messengers 的 10/bar10 各为2（可用 ±2 整数提升）。此 Z4 的平方在强基本场上就是 USp(24) 中心−1，其余基本场全偶；所以在强 gauge invariant 物理场上是 Z2 物质奇偶。参考真空所有非零期望均保有该奇偶；singlet flip VEV 也只对应中性锁。不是预设复合体奇偶后再赋予不可能的 preon 荷。

USp mixed unit instanton 和10−10−3+3=0。SU5 mixed sum 按 2T(5,10,15)=(1,3,7)：preons cancel；R flips 3×10(2)+15(2)，L15 flip bar15(-2)，U_Q odd flips six bar5(-2)，U_B odd flips three 5(+2)，合计 12≡0 mod4；其余零或成对。两个动态规范群的 unit instantons 不破坏此离散选择。未检查所有背景的 't Hooft 或引力 anomaly，未 gauging 离散群，不宣称 quantum gravity protection。所有可重整作用及其遵守此对称的解析 Wilson 修正禁止 10·bar5_m·bar5_m、bar5_m·H_u；实际重阈值也须守此荷。维五 10³·bar5_m 偶荷，明确未禁止。最小母体的 RPV 障碍在扩展母体里被消除，而非仅调整 RPV 系数；三个 neutral pairs 同时产生三个不同的 down 权重。

## 5. 真正的上型媒介、轻 Higgs 与同一参考真空

Pf 源在 R=0,U_Q=0 的锁面不产生 TT H_u；不应把非零 down 外推为上型。新增可传播 vectorlike SU5 10+bar10 chiral 对 A_i,bar A_i (i=1,2,3) 与 B'_i,bar B'_i (i=1,2)，都不带强群色。取三个 L_i 为 L 中正交 10 投影。W_up=

```
Σ_{i=1,2} [bar B'_i (V B'_i+L_i)+bar A_i(V A_i - z_i B'_i)]
+bar A_3(V A_3+L_3) + (1/4) k_ij ε_{abcde} A_i^{ab} A_j^{cd} H_u^e,
z_1=Z1, z_2=Y.
```

这些场的荷为2，所有项 invariant。所有重载体质量由 V 产生，非额外裸尺度。真空 matter=0 时其 F 全零，故原参考真空及 Λ 关系保持。F_bar 对 A,B' 的方程精确非奇异，A_i∝-D_i L_i/V，D=(Z1/V,Y/V,1)=(e⁴,e²,1)。重场的共轭方程亦能解，代入 W 时线性约束项为零，给

Y_u=D k D,

k 为固定对称复矩阵。若 k33、下2×2主子式和 det k 都非零，先做有界的 Schur 变换消去第三方向，后两维领先为 e⁴ 和 e⁸，故最大到最小奇异值 Θ(1,e⁴,e⁸)。亦可由二阶外平方和 det 证明。真实轻坐标含 A,B' 成分；leading 弱 chart 中这些线性组分的比例有界。K 和阈值 RG 未算；k 相位不是实际 CKM 预测。物理上上型相较下型具有更强的层级，无需从不同理论取得两套谱。e=.2 时仅作为 holomorphic texture 数字示例，不能当作现实味拟合。

为给 H_u、H_d 一个共同生成的 µ 并去除轻色伙伴，加入 actual adjoint chirals Σ,J（后者为传播 flip），

W_break=Tr[J(VΣ+Σ²−I TrΣ²/5)]+(η/2)V Tr J²，η≠0。

选 J=0, Σ=V diag(2,2,2,-3,-3)；其 F 和 D 条件成立，W_break=0，F_V 无反馈。线性算符 B δΣ=VδΣ+ΣδΣ+δΣΣ−(2/5)I Tr(ΣδΣ)；12个 broken complex gauge 方向为核，剩余12方向可逆（8+3+1）；重 J 的12个 broken components 由 ηV 非零质量配掉，其余 J-Σ 配对。弱 gauging 时12个Σ Goldstone chiral 方向被向量吞入。没有把高尺度 SU5 gauge-orbit 当作额外物理零模。

另加一对 elementary D_H:5,bar D_H:bar5，U_d 为前述 H_d 的 meson 投影 (dim2)，

W_H=V D_H bar D_H+D_H U_d+H_u(3V I+Σ+ζ Z_mu I)bar D_H。

H_u 直接是上型 Yukawa 中的场；H_d 仍来自 U_B。所有项可重整、偶荷。高真空三类新增 chiral fields 均为零（Σ 除外），不改变尺度方程。消去 D_H,bar D_H 得 -H_u(3V+Σ+ζ Z_mu)U_d/V。U_d=V0 H_d；按弱/色方向的真空值，色 µ_c=(5V+ζZ_mu)，弱 µ_w=ζZ_mu。在指定 leading canonical 两对质量块，分别为 [[V,V],[5V+ζZ_mu,0]] 和 [[V,V],[ζZ_mu,0]]（行 D_H,H_u）；前者满秩且两个 O(V) 奇异值；后者仅一个 O(V)，另一个 Θ(Z_mu)。没有宣称全物理 pole 值。ζ=1,e=.2 时 Z_mu/V=e¹⁸=2.62144e-13；若外部指定 V=10^16 GeV 则 holomorphic µ∼2.6 TeV。这个量纲示例不是从观测反解、不是 EW 自发破缺或现实超对称谱。3V 和 Σ 的精确系数关系是选定耦合（调谐），未给出全阶选择。SUSY holomorphic nonrenormalization 不保证 generic UV matching、K 或破缺以后保持。普通允许的 V³ 和直接 Higgs 项会改变指定机制；这是有限明确作用的结果，不是一般 Wilson 自然性。完整父作用是本节及§2所有项的和，并非把不同理论的成功结果拼接。

## 6. 规范一致性、实际代价与科学判断

在未破缺对角 SU5 上，带荷轻 chiral 为 3×(10+bar5) 与 5+bar5 Higgs。Adjoint 破缺与 Higgs 分裂后，轻 matter 是三代 SM chiral supermultiplets 和两弱 doublet。未包含三代右手中微子、EW breaking、软 SUSY breaking、现实规范匹配、质子寿命、完整 CKM、轴子/强CP、引力、宇宙学。分裂后的实际弱谱不能移植非 SUSY SU8 的45 Weyl 结果。电 SU5 cubic anomaly：preons vectorlike；R/L flips 的 15 与 bar15 cancel，3×10 给+3；U_Q 12×bar5 给−12，U_B 8×5 给+8，H_u +1，总0；messengers vectorlike、adjoints real。SU5、USp 局部规范理论反常一致；未作完整非平凡背景全局 anomaly 分类（已核对 usual Sp Witten 与 SU5 π4）。

**高能实质障碍**：全部阈值以上，N=1 SU5 b_v=3C2−∑T，计算表：

| 部门 | ∑T |
|---|---:|
| 4 copies strong fundamental(24) 中的 5/bar5 preons | 48 |
| R flips | 8 |
| L15 flip | 3.5 |
| C flips 四 adjoints | 20 |
| U_Q flips | 6 |
| U_B flips | 4 |
| H_u | .5 |
| 上型5个10+bar10 messenger pairs | 15 |
| Higgs messenger pair | 1 |
| Σ,J | 10 |
| 总计 | 116 |

故 b_v=−101，强 b_h=26。UV 一圈形式 Landau 比 μ_L/V=exp(8π²/(101 g_v²(V)))；只在阈值以上且弱微扰时作估算，不拿 Landau pole 当真实物理结果。甚至在更广的一类 m 个 vectorlike (5+bar5) copy、n 个 neutral pairs、Nf=Nc+1 的母体，Nc=5m+n−1，单是 preons 的 ∑T=2m(5m+n−1)。要用 ∧²(5⊗C^m) 的 symmetric-copy 生成≥3个10，m≥2；n≥1 则 ∑T≥40>15，SU5_v 不可能一圈 AF，无论怎样减少 flips。这里的禁阻明确适用这一类强母体+独立可见弱 gauging，不是所有复合物或 UV 完成的禁阻。且 g_D≤g_h/2，e→0 的完全弱 Higgs 极限使 g_D 也趋弱；不能把该渐近和实测统一耦合直接拼接。要达到更真实的物理，需要高能可见群的不同母体（例如 gauge dual/compositeness 或更经济的混合三代），而不只是缩减 messenger。194轴子品质与 AF 代价的认识在此有实质呼应：新自由度的真实规范荷会改变完整高能动力学，不能把其益处独立相加。

进一步，统一的 scale-generation 与 down coupling 来自同一个 Pf，并使新增 V/X/Y 等是真实传播方向。无全 K，尚不知最轻尺度场质量、物理极点/引力软响应、危险阈值及真实弱真空。W_source 非零的 SUSY 真空不能直接放入 SUGRA 而称零真空能。强CP 方面只保有强 Λ 的相位与裸可见角、complex k 等，未构造动力学 PQ，不导入194的维14机制；无理由默认真实强角小。物质奇偶也不禁止维五质子破坏，色 Higgs 的实际交流须另算。

**科学裁定**：本轮给出一个新的条件性正面机制：同一强量子模空间中，非零可见中性 cross、真实三代手征复合场、尺度与 down 味来自共同的基本物质与量子约束，消除最小母体中与 down 同阶的 RPV；同一可重整作用的真传播媒介给上型更强层级和可低于统一尺度的 µ。与较早理论的主要障碍并非相同。绝非最终统一：弱可见 UV 高负 beta 是本类母体的结构性缺陷，轻谱是 SUSY，完整量子物理响应未闭合。可继续竞争，但不应把现模型直接升格为现实理论。以上证明/数值系内部科研，未作独立同行审查或穷尽查新。

## 7. 复演与原始资料

`OPENBLAS_NUM_THREADS=1 python replay.py` (Python3, NumPy, SymPy) 实际执行。包括真实26×26 antisym Pf 数值约化误差、解析尺度 log Jacobian det、最小模型两个 flavor 矩阵、满秩三中性对纹理、混合异常及 beta、adjoint 切向秩、上/下 holomorphic singular values、Higgs 2×2 leading blocks。results.json/replay.log 为实得输出，不是 pole spectrum；解析约束及 flavor 推导不依赖有限样本扫描。source_pins.json 记录实际读取 ZIP 与成员锁。未修改任何原件。

成熟物理依据：K. Intriligator & P. Pouliot, *Exact Superpotentials, Quantum Vacua and Duality in Supersymmetric SP(N_c) Gauge Theories*, Phys.Lett.B353 (1995) 471–476, https://arxiv.org/abs/hep-th/9505006 （实际看原文 Eq.(1)–(7)，尤其量子变形与 Higgs 匹配；其精确 SQCD 结果非 CQ84 新发现）。CT06 原有 Sp(6) 复合代引用 Csáki, Skiba, Schmaltz hep-th/9607210；本轮从 CT06 原件读取该机制的边界，不主张重读此论文全部证明。新结果限于本文实际构造/禁阻，未证明相对全部已有复合家族文献的新颖性。
