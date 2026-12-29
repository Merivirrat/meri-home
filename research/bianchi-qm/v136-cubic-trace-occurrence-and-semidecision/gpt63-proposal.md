## 结论

这轮得到两个可以独立审查的新推导。

1. **利用普通素位和代数整数性，可以去掉 v84 投影出现判据中的 Mumford–Tate 猜想及等素数 crystalline 相容性假设。**
2. **对 v129 的秩八补空间，可以用一个三次迹恒等式检测秩四 Asai 表示的出现。** 结合有限群代数、类域论和 \(S\)-单位方程，可以将固定数域、固定坏素集合上的反构造做成真正终止的有限算法，不需要预先找到额外四个除子，也不需要预先知道目标四元数代数。

这两个结论都尚待独立复核。它们没有证明任意 Bianchi 形式必定通过这个有限测试。剩余的存在性问题可以更明确地表述为一个受控的算术参数问题。

---

## 一、去掉 v84 的附加猜想

### 命题 1：有理普通 Frobenius 的张量消去引理

设 \(K\) 为数域，\(\rho\) 是二维绝对不可约的权一纯 \(\ell\)-adic 表示，满足：

- 行列式为 cyclotomic character。
- 几乎处处的 Frobenius 多项式为 \(X^2-a_vX+q_v\)，其中 \(a_v\in\mathbf Z\)。
- 投影几何单值群为 \(\mathrm{PGL}_2\)，在任意有限扩张上保持这一性质。

设 \(A/L\) 为某个有限扩张上的阿贝尔簇。如果

\[
\operatorname{Ad}^0\rho|_{G_L}
\]

出现于 \(V_\ell(A)\) 生成的张量范畴中，则经过有限扩张，\(\rho\) 本身出现在 \(V_\ell(A)\) 中。

这里不要求 \(A\) 满足 Mumford–Tate 猜想，也不要求在辅助系数素数上拥有 crystalline Frobenius 比较。

### 证明

经过有限扩张使 \(V_\ell(A)\oplus\rho\) 的联合代数单值群 \(G\) 连通。由 Faltings 半单性，\(G\) 约化。

联合群的导群有一个简单因子 \(J\)，在 \(\rho\) 上通过标准二维表示作用。由于 \(\operatorname{Ad}^0\rho\) 属于 \(V_\ell(A)\) 生成的张量范畴，\(J\) 必须在 \(V_\ell(A)\) 的某个不可约成分 \(U\) 上非平凡作用。

于是存在 \(m\ge1\) 和一个 \(J\) 作用平凡的代数表示 \(Z\)，使

\[
U\simeq \operatorname{Sym}^m\rho\otimes Z.
\]

例如可以直接取

\[
Z=\operatorname{Hom}_{J}(\operatorname{Sym}^m\rho,U).
\]

这一步不需要给 \(Z\) 构造相容系统。

取绝对次数一的普通良素位 \(v\)，记 \(q_v=p\)，并令

\[
X^2-a_vX+p=(X-\alpha)(X-\beta).
\]

对于充分大的次数一素位，由 Weil 界，

\[
p\mid a_v\Longleftrightarrow a_v=0.
\]

投影单值群的假设及代数 Chebotarev 说明零迹素位密度为零。因此这类普通素位具有密度一，在连通联合单值群中 Zariski 稠密。

设 \(z\) 是 \(Z(\mathrm{Frob}_v)\) 的任一特征值。由于 \(U\) 是阿贝尔簇 \(H^1\) 的成分，

\[
\alpha^m z,\qquad \beta^m z
\]

均为代数整数，且所有复嵌入下的绝对值均为 \(\sqrt p\)。

另一方面，\(\alpha,\beta\) 互素。事实上，任何共同素因子必须在 \(p\) 上方，同时整除 \(a_v\)，与普通性矛盾。

所以 \(z\) 自身是代数整数，而且

\[
|\sigma z|=p^{(1-m)/2}
\]

对每个复嵌入 \(\sigma\) 成立。

若 \(m>1\)，其绝对范数严格小于 1，不可能。故 \(m=1\)。此时 Kronecker 定理说明 \(z\) 是单位根。

再注意

\[
[\mathbf Q(z):\mathbf Q]\le 4\dim A,
\]

因为 \(z\) 是一个阿贝尔簇 Frobenius 特征值除以一个二次代数数。因此所有这些单位根来自同一个有限集合。

由 Zariski 稠密性和连通性，\(Z\) 的特征多项式恒为

\[
(X-1)^{\dim Z}.
\]

约化群的代数表示半单，故 \(Z\) 平凡。由于 \(U\) 不可约，得到 \(U\simeq\rho\)。证毕。

### 含义

这一步实质上加强了 [v84 §2](https://github.com/Merivirrat/meri-home/tree/0473ada057651e7357a8d898d269b78f61fc31f0/research/bianchi-qm/v84-arithmetic-tensor-and-synthetic-cohomology)。

对于这里的有理 Bianchi 系统，只需证明其投影代数单值因子出现在某个阿贝尔簇的张量范畴中。之后可以无条件消除额外张量因子，再沿用已有的 Weil restriction、有理中心投影和 Schur 指数分类。

特别是，**不需要依赖 2026 年 12 月的 Mumford–Tate 预印本完成这一消去步骤。**

---

## 二、秩八空间的单一三次迹判据

这是本轮最有希望用于实际反构造的结果。

设 \(L/K\) 为有限扩张，取

\[
W=(\rho\otimes\rho^c)\chi^{-1},
\]

假设两个投影因子在有限限制下仍独立，因此 \(W\) 强绝对不可约。

设 \(X/L\) 是 [v129](https://github.com/Merivirrat/meri-home/tree/a6fa0222aec8134e5cf62136f5c36e0196e7dbac/research/bianchi-qm/v129-universal-quaternionic-double-plane-family) 的正则两圆锥两直线双平面，记

\[
M=\langle H,E_1,\ldots,E_{13}\rangle^\perp
\subset H^2_{\mathrm{et}}(X_{\bar L},\mathbf Q_\ell)(1).
\]

它是秩八正交表示。

经过至多二次扩张使 \(\det M=1\)。定义

\[
d_j(g)=\operatorname{tr}M(g^j)-\operatorname{tr}W(g^j).
\]

### 命题 2

在上述假设下，

\[
\boxed{
d_1(g)^3-3d_1(g)d_2(g)+2d_3(g)-6d_1(g)=0
}
\tag{★}
\]

对整个 \(G_L\) 成立，当且仅当 \(W\) 出现在 \(M\) 中。

充分性甚至不需要先知道 \(M\) 有四维代数补空间。

### 必要性

若 \(M=W\oplus C\)，则 \(C\) 为秩四、行列式为 1 的自对偶表示。

因此

\[
\operatorname{tr}\wedge^3C=\operatorname{tr}C.
\]

Newton 恒等式就是（★）。

### 充分性——关键的最高 Hodge 权提取

将（★）写成虚表示的特征标恒等式：

\[
\operatorname{tr}\lambda^3(M-W)
=\operatorname{tr}(M-W).
\]

取联合代数单值群 \(G\)，以及一个 Hodge–Tate 余特征 \(\mu\)。在系数扩张后，

\[
\begin{array}{c|ccc}
&-1&0&1\\ \hline
M&1&6&1\\
W&1&2&1
\end{array}
\]

令 \(P_M,P_W\) 为权 1 的秩一投影。对 \(g\in G\)，设

\[
x(g)=\operatorname{tr}(M(g)P_M),\qquad
y(g)=\operatorname{tr}(W(g)P_W).
\]

在（★）中代入 \(g\mu(t)\)。

由于两个最高权空间均是一维，

\[
\operatorname{tr}\bigl(M(g\mu(t))^j\bigr)
=x(g)^jt^j+\text{低次项},
\]

\(W\) 同理。比较 \(t^3\) 系数得到

\[
\begin{aligned}
0&=(x-y)^3-3(x-y)(x^2-y^2)+2(x^3-y^3)\\
&=6y^2(x-y).
\end{aligned}
\]

在恒等分支上 \(y\) 不恒为零，因为 \(y(1)=1\)。其他分支也不恒为零，因为 \(W|_{G^\circ}\) 不可约，其矩阵张成整个矩阵代数。

故

\[
\boxed{x(g)=y(g)\quad\text{对所有 }g\in G.}
\]

这是 \(M\) 和 \(W\) 的一个非零公共矩阵系数。

由不可约表示矩阵系数空间的线性独立性，\(W\) 必出现在 \(M\) 中。证毕。

这个证明的关键是最高权空间的一维性。它没有从形式商的虚特征标直接假定虚表示有效。

### 几何后果

由 [v82 §4](https://github.com/Merivirrat/meri-home/tree/0473ada057651e7357a8d898d269b78f61fc31f0/research/bianchi-qm/v82-motivic-occurrence) 的秩刚性及已发表的 K3 型 Tate 比较，

\[
\rho_{\mathrm{geom}}(X)=18,\qquad
T_X(1)\simeq W
\]

在适当有限限制上成立。

也可直接使用 André 的 Kuga–Satake motivated correspondence，将 \(M\) 放入阿贝尔张量范畴。因为

\[
\operatorname{Ad}^0\rho\subset\operatorname{End}(W),
\]

命题 1 随即给出所求的二维阿贝尔出现。

---

## 三、化为完全显式的点数条件

对于良素位 \(v\) 且 \(q=Nv\)，设

\[
S_j(v)=\sum_{P\in\mathbf P^2(\mathbf F_{q^j})}
\chi_{q^j}\big(C(P)D(P)L_1(P)L_2(P)\big).
\]

十三个节点的分辨贡献与基本除子表示抵消，故

\[
\operatorname{tr}M(\mathrm{Frob}_v^j)=q^{-j}S_j(v).
\]

设 \(A_j,B_j\) 为目标和共轭目标在该素位的二维 Frobenius 幂迹，可由原始 Hecke 系数递推求出。例如

\[
A_1=a,\qquad A_2=a^2-2q,\qquad A_3=a^3-3qa.
\]

令

\[
D_j=S_j-A_jB_j.
\]

则（★）等价于纯整数条件

\[
\boxed{
D_1^3-3D_1D_2+2D_3-6q^2D_1=0.
}
\tag{1}
\]

只需要一次、二次、三次扩域点数，不需要预先找出半旋量、额外除子或秩八完整 Euler 因子。

有限多个偶然满足（1）的素位当然不够。下一步给出严格的有限覆盖办法。

---

## 四、一个明确终止的有限证书

这里给出保守上界。其规模仍然很大，优点是无需预先知道目标的 Schur 代数。

### 1. 虚表示的有限维界

令

\[
\Theta=\lambda^3(M-W)-(M-W).
\]

展开为

\[
\begin{aligned}
\Theta={}&\wedge^3M
-(\wedge^2M)\otimes W
+M\otimes\operatorname{Sym}^2W\\
&-\operatorname{Sym}^3W-M+W.
\end{aligned}
\]

六个实际表示的维数依次为

\[
56,\ 112,\ 80,\ 20,\ 8,\ 4.
\]

选择系数素数 2。即使二维 \(\rho_2\) 有局部 Schur 障碍，\(W_2\) 仍有四维 \(\mathbf Q_2\) 形式，因为共轭两个二维表示具有同一局部 Schur 类，而四元数类之和为零。

取六个表示的稳定整格，令 \(R\) 为其联合群像张成的 \(\mathbf Z_2\)-代数。则

\[
\operatorname{rank}_{\mathbf Z_2}R
\le56^2+112^2+80^2+20^2+8^2+4^2
=\boxed{22560}.
\]

### 2. 初始剩余扩张

固定分歧集合 \(S\)，包括 2、3、目标分歧和模型坏素位。

先考虑十三个节点已经逐个定义的模型。

基本格的饱和由四个分歧分量的提升给出，二元码维数为 3，故判别式阶为

\[
2^{14-6}=2^8.
\]

这里可用双覆盖 involution 的不变格严格说明饱和性。一个不变线丛可以线性化，再通过扭入四条固定曲线消去惯性特征，从而下降至吹起十三点的平面。于是整个不变格正由基本类和四个分歧曲线类生成。

所以 \(M^\vee/M\simeq M/2M\)，判别式粘合使已标记的 \(M\) 模 2 作用平凡。

对目标，二维表示在 2 处分裂时其剩余群包含于

\[
\mathrm{GL}_2(\mathbf F_2)=S_3,
\]

非分裂时最大序单位群具有 \(C_3\) 商和 pro-2 核。

因此可先取 \(L_1/L\) 为最大 \(S\)-外不分歧初等二次扩张，再取 \(L_2/L_1\) 为相应最大初等三次扩张。两者均可用类域论构造。在 \(G_{L_2}\) 上，联合像为 pro-2，且 \(\det M\) 已平凡。

### 3. 十五层初等二次扩张足够

在 \(G_{L_2}\) 上重新定义上述代数 \(R\)。其模 2 代数是有限二群群代数的商，增广理想的像 \(I\) 幂零，满足

\[
I^{22560}=0.
\]

在特征 2 下，

\[
\Phi(1+I^a)\subseteq1+I^{2a},
\]

因为平方和交换子均提高至至少双倍深度。

由于

\[
2^{15}=32768>22560,
\]

从 \(L_2\) 开始，再做十五层最大初等二次扩张，就能消去联合像在 \(R/2R\) 上的作用。

记最终扩张为 \(D/L_2\)。

对 \(\operatorname{Gal}(D/L_2)\) 每个共轭类取一个良 Frobenius 素位，检验（1）。

若全部通过，则 \(\operatorname{tr}\Theta\) 恒零。证明是：若该整线性泛函不为零，将其除以在 \(R\) 上的最大公因 2 次幂。所得非零模 2 泛函必在某个群像元素上非零，而测试素位已覆盖对应的有限商共轭类，矛盾。

于是命题 2 适用。

**这是实际有限比较定理。** 这里的十五层界非常保守，尚不能称为实用规模。它的意义在于可以在不知道四元数判别式、剩余定向和实际半旋量的情况下，统一处理整个 v129 家族。

---

## 五、固定 \(L,S\) 时，连候选参数也可以有限枚举

这一点可以避免把算法表述成“先假设找到一个合适的 K3”。

设两圆锥的四个交点已经标记且在 \(S\) 外保持一般位置。通过射影坐标变换将它们置为

\[
(1:0:0),\ (0:1:0),\ (0:0:1),\ (1:1:1).
\]

经过四点的圆锥束写为

\[
C_\lambda:\quad YZ+\lambda ZX-(1+\lambda)XY=0.
\]

两条圆锥分别由 \(\lambda,\mu\) 给出。正则约化要求

\[
\lambda,\ 1+\lambda,\ \mu,\ 1+\mu,\ \lambda-\mu
\in\mathcal O_{L,S}^{\times}.
\]

令

\[
\mathcal U_S=
\{t\in L:t,1-t\in\mathcal O_{L,S}^{\times}\}.
\]

则 \(-\lambda,-\mu\in\mathcal U_S\)。

对第一条圆锥，设

\[
d_t=\lambda-(1+\lambda)t.
\]

其参数化为

\[
P_t=(-t:td_t:d_t).
\]

两个参数 \(u,v\) 对应的割线为

\[
\boxed{
L_{u,v}:\quad
d_ud_v X+\lambda Y-(1+\lambda)uvZ=0.
}
\]

直接代入 \(P_u,P_v\) 即可验证。

若这四个割点也逐个定义，而且在 \(S\) 外不与圆锥束的基点碰撞，则两条割线对应的四个参数

\[
u_1,v_1,u_2,v_2\in\mathcal U_S.
\]

还需检验各 \(d_t\)、相应的参数差、第二个圆锥上的切触判别式及全部三重交点条件。

由经典有效 \(S\)-单位方程定理，\(\mathcal U_S\) 是可有效枚举的有限集合。参见 Győry–Yu，[*Bounds for the solutions of S-unit equations and decomposable form equations*](https://doi.org/10.4064/aa123-1-2)，Acta Arith. 123 (2006)。

故固定 \(L,S\) 后，最多先枚举

\[
\boxed{|\mathcal U_S|^6}
\]

组有序参数，再筛掉退化和不满足局部整性的组合。

这产生了完全具体的有限反构造问题：

\[
y^2=C_\lambda C_\mu
L_{u_1,v_1}L_{u_2,v_2}.
\]

对每个候选应用（1）及第四节的有限测试。若只追求潜在出现，整体平方类扭曲可在有限扩张后消去。若要求指定数域上的精确等式，则进一步枚举允许的 \(S\)-平方类。

这比任意高度的 Hilbert 枚举更强。**固定数域和坏素集合后，候选集与证明测试集均有限且可计算。**

---

## 六、近期原始文献实际提供了什么

我检查了以下原文的定理陈述。

- [Poon 2504.08270v2](https://arxiv.org/pdf/2504.08270v2)，Theorem 3.1.4、5.0.2、Remark 5.0.6。给出相关 K3 模空间到确定四元数乘法阿贝尔八维簇模空间的映射，以及分裂秩四特化的椭圆因子分解。它没有从抽象 Bianchi Galois 表示产生算术 PEL 点。
- [Berger–Dembélé–Pacetti–Şengün，Theorem 4.1](https://arxiv.org/pdf/1404.5142#page=8)。在其假设下得到 \(GSp_4\) 全局 theta 提升和所有位置的诱导参数，权二时为全纯离散系列极限。尚需解决从该自守对象到所需阿贝尔 \(H^1\) 的出现。
- OpenAI [9 月 30 日特殊二次轨迹稿](https://github.com/openai/math/tree/main/preprints/Algebraic-Kuga-Satake-correspondences-and-Hodge-conjectures-on-a-K3-quadratic-locus-September-30-2026) 的 `main:theorem` 确实涉及给定 K3 的标准 even-Clifford 对应。其输入已经包含实际的 K3。这里未使用被撤回的一般证明，也未把特殊稿当成已验证定理。
- [Arithmetic tensor geometry](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026)、[Adelic comparison](https://github.com/openai/math/tree/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026)、[Monodromy and algebraic relations among periods](https://github.com/openai/math/tree/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026) 都需要已有张量、比较数据或几何上同调系统。没有找到从抽象 \(\rho\) 直接产生所需 Hodge 对象的定理。
- Synthetic Arithmetic Cohomology [I](https://github.com/openai/math/tree/main/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026)、[II](https://github.com/openai/math/tree/main/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026)、[III](https://github.com/openai/math/tree/main/preprints/Synthetic-arithmetic-cohomology-III-Periods-heights-and-regulators-December-25-2026)、[IV](https://github.com/openai/math/tree/main/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026)。第二篇的 `main:cc` 和 `main:int` 可以用于有限系数局部化及紧支撑上同调的恢复。第四节需要的初等扩张也正由这类 \(H^1\) 控制。不过经典类域论已经足够，因而上述证明无需依赖该系列。第三、四篇的主要定理以已有阿贝尔簇或几何同源为输入。

本轮提出的两个命题及有限化论证均不使用这些近期预印本作为成立前提。

---

## 七、下一步真正值得攻克的问题

按照上述推导，一般问题现在可以集中在三个方向。

1. **控制 \(S\) 和定义域。** 从目标导子、局部单值和四元数 Schur 数据，证明存在经过标记的 v129 模型，其坏约化集合和定义域满足可预先计算的限制。这是使第五节成为统一反构造算法的关键。
2. **压缩三次迹证书。** 利用 v129 的特殊模 2 格、剩余投影群和 v133 的首差异技术，将十五层通用上界降至实际可计算的少数初等扩张。
3. **寻找投影出现的独立来源。** 命题 1 已经消除了额外张量因子带来的困难。若能从非正则自守诱导、theta 或其他几何载体直接建立 \(\operatorname{Ad}^0\rho\) 的阿贝尔张量出现，就可以绕开秩四 K3 的显式恢复。

**最终判断：** 本轮没有获得任意 genuine Bianchi 形式的无条件几何出现。但得到了一个不依赖新猜想的投影消去论证，以及一个可以从六个 \(S\)-单位参数和有限点数直接认证 Asai 出现的候选定理。建议优先独立审查命题 2 的最高权矩阵系数提取，以及第四节的有限群代数界。这两步最可能实质改变下一阶段的研究路径。

未写入 GitHub，未发布或联系第三方。
