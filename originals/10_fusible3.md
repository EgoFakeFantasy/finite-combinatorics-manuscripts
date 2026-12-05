# 真燃烧数 m(3)：树函数上界与固定序数递推上界

## 0. 定义与来源

F 是含 0、且对 |x-y|<1 时的 (x+y+1)/2 封闭的最小集合。s(n)=min{z∈F:z>n}，m(n)=s(n)-n，D=-log₂ m(3)。精确求值要求给出 d∈N，证明 3+2^(-d)∈F，且不存在 z∈F 满足 3<z<3+2^(-d)。

外部依据：Erickson–Nivasch–Xu, *Fusible numbers and Peano Arithmetic*, LMCS 18(3), 2022, DOI 10.46298/LMCS-18(3:6)2022, https://lmcs.episciences.org/9850/pdf 。采用其已发表的 F 良序、闭性（Lemmas 2.3, 2.4）、表示高度及分母的关系（Cor. 2.7）、最大表示高度存在性和紧邻后继公式（Lemma 2.12）。这些文献定理是本稿外部前提，不采用 Conjecture 7.1。

定义 tree_u(c)（讲义 §21.14, Defs. 21.46, 21.48）为非空有限无标号无根树的坏序列最大长度：第 i 项至多 c+i 个顶点，且所有 i<j 均没有早项向晚项的拓扑嵌入。拓扑嵌入等价于删叶、压缩二度点。具体是顶点单射及边的不交内部路径，边内部不含任一顶点像。等价性：取所有像路径的并为连通子树，先删掉其外所有叶枝，再压缩每条像边路径的内部顶点；反向追踪删除操作给出像路径。Kruskal 定理及有限分支树引理保证最大值存在。

另记 tree_r(c) 为讲义 §21.24, Defs. 21.76, 21.77(3), 21.84 的无标号有根版本（根可移动、保持最近公共祖先 inf）。保 inf 嵌入蕴涵忘根后的拓扑嵌入：两条源边的目标路径内部相交将违反源祖先关系、分支 inf 或单射。因此把任一无根坏序列逐项任意定根即可得有根坏序列，tree_u(c)≤tree_r(c)。两函数不可混称。

## 1. 文献下界的准确比较

2022 原论文 §7.2 的 meek 间隔指数是 L=1+v_11(1)。设 l_i,y_i,j_i,u_i,v_i 按该节定义：

- l_1(k)=y_1(k)=k+2，v_1(k)=2k+8。
- i≥2：l_i(k)=l_(i-1)^(i+k)(1)，y_i(k)=1+Σ_(t=0)^(i+k-1) y_(i-1)(l_(i-1)^t(1))。
- j_i(k)=l_(i-1)^(i+k+1)(1)，u_i(k)=1+Σ_(t=0)^(i+k) y_(i-1)(l_(i-1)^t(1))，v_i(k)=u_i(k)+v_(i-1)(j_i(k))。

这里上标是迭代；k≥1。由 meek⊆F 得 D≥L。未使用 F=meek。

比较早期 OEIS A188545 所载 D>2↑^9 16：l_2(k)=2k+5，l_3(k)=6·2^(k+3)-5>2^(k+3)。对 i≥3 归纳有 l_i(k)>2↑^(i-2)(k+3)。事实上 i≥4 时，l_(i-1)(1)>2↑^(i-3)4=2↑^(i-2)3，而 l_(i-1)(x)>2↑^(i-3)x，每次额外迭代至少使右侧更高一阶计数加一，故 l_i(k)>2↑^(i-2)(i+k+2)。又 l_i(k)>k，v_i(k)>l_i(k)：后者对 i 归纳，由 j_i(k)>l_i(k) 及 v_(i-1)(j)>j 即得。特别 j_11(1)=l_10^13(1)>2↑^9 15；v_11(1)>v_10(j_11(1))>l_10(j_11(1))>2↑^8(2↑^9 15)=2↑^9 16。故 L 严格强于早期九箭头阈值。

## 2. 有限网格完备性与第一失败网格

记 G_k=2^(-k) N，k≥1。根据上述引理，每个真间隔为 (a,a+g)，g=2^(-d)，且 a 是 g 的整数倍（a 的最简分母指数≤h_max(a)=d-1）。若 G_k 的点不是 F 元素，由 F 的闭性、无界性及良序，它属于某个真间隔的内部。该间隔必有 g>2^(-k)：否则网格点也是 g 网格上的点，不可能严格落在相邻 g 网格点间。于是两间隔端点也在 G_k。故每个含 F 元素的开 G_k 网格单元，两端都属于 F；若有一个端点非 F，其所在间隔会覆盖整个开单元，矛盾。

引理 2.1：z∈F∩G_k 当且仅当 z 有一个全树节点均在 G_k 的合法融合表示。

非平凡方向：对 j=2^k z 作自然数归纳。j=0 用叶子 0。z=x~y>0，x≤y，|x-y|<1；合法融合保证 x,y<z。若 x,y 同在网格，由归纳结束。否则两者同时不在网格（x+y=2z-1∈G_k）。取 δ=2^(-k)，X=δ⌈x/δ⌉，Y=δ⌊y/δ⌋。由单元端点性质 X,Y∈F∩G_k，且 X+Y=x+y。若 X≤Y，间距不增；若 X>Y，则 x,y 原在同一开网格单元，间距为 δ<1。故 X~Y=z 合法，X,Y<z，再归纳即得。反向由 F 定义直接成立。

引理 2.2：令 D=h_max(3)+1，则对所有 k≥1，3+2^(-k)∈F 当且仅当 k≤D。k>D 时落入真间隔；k=D 为后继；k<D 时后继在开单元 (3,3+2^(-k))，单元右端点属于 F。因此 D=min{k≥1:3+2^(-k)∉F}-1。这一判定保留所有量词，不仅检查某个子类。

引理 2.3（最小网格步）：合法表示的每条从父到子边的值严格下降；在 G_k 上至少下降 δ。设 j=3·2^k+1，合法网格表示 T_k 的高度≤j，节点数≤2^(j+1)-1。令 e_k=j+1，C_k=2^e_k，则 |T_k|≤C_k-1，e_(k+1)=2e_k-2，C_(k+1)=C_k²/4。

## 3. 有限网格证书

用内部顶点数最小化，而非复用旧全节点代码。令 Q=2^k，f(0)=0，其余无法表示则 f=∞。对于 j>0，所有合法分解（排序两子值）恰为 a=j-Q/2-r，b=j-Q/2+r，其中 0≤r≤min(j-Q/2,Q/2-1)。当上界为负时无分解。两子指标均严格小于 j，故

f(j)=min_r(1+f(a)+f(b)).

其正确性由对 j 的强归纳及引理 2.1。回溯时保存每个选定的 (a,b)；DAG 仅压缩存储，节点数按展开树计算，共享子项重复计数。独立使用 Fraction 计算每个节点真实值、检查合法间距并计数。实际运行得到：

| k | j | 内部节点数 | 全节点数 | DAG 非零项 |
|---|---|---|---|---|
| 7 | 385 | 64 | 129 | 11 |
| 8 | 769 | 65 | 131 | 13 |
| 9 | 1537 | 67 | 135 | 15 |
| 10 | 3073 | 70 | 141 | 16 |

此处 f 最小化仅在 G_k 网格表示类中进行，不断言全局最小表示也一定在 G_k 中。新主证明只需 k=7,8 两个见证及 D≥9；后者也由 k=9 的见证独立得到，不必使用巨大公开下界。`fusible3_R2_grid_certificates.json` 保存实际证书；`fusible3_R2_verify.py` 重算递推和验证证书。

## 4. 嵌入保持性与行构造

合法全二叉融合树间的有根保 inf 嵌入使值不减：对子树归纳。源叶值0。源根若有两个孩子，它们的像位于目标像根的不同孩子分支；用归纳及合法融合父值严格大于子值，再用融合的代数单调性即可。根可以移到真后代。故 T_k 的值严格随 k 下降时，早 T_k 不能嵌入晚 T_l。

补充稿包装 W(A,B)：相邻两个度5、度4标记点；度5点连接 B 根和3个新叶，度4点连接 A 根和2个新叶。A,B 非平凡有根二叉树，额外7个点。任意拓扑嵌入保持分叉度数不减，故锁定两标记点（唯一度5；唯一剩下度≥4）。标记间边的像占用共同方向，非平凡负载不能进入单点叶支，只能进入对应负载分支。沿被占用的入边方向，负载的每个父子边都映向下方，且不同孩子进入不同子方向，因此限制给出有根保 inf 嵌入。反向可以拼合两个这样的嵌入，用负载根上方的连接路径，不产生内部相交。故 W 产品反射成立。

Y(a,b) 为根两条边长分别 1≤a≤b 的路径臂。其大小1+a+b；有根嵌入等价于两个坐标分别不减。

统一行引理：设一个树族由 (a,b) 参数化，大小为 S+a+b，且早项可嵌入晚项必有 a≤a',b≤b'。初预算 t≥S+2A，依次取 a=A,A-1,...,1。在行首预算 u 时，从 b=u-S-a 降到 a。该行长度 ell=u-S-2a+1；输出后 u'=u+ell，因此下一行 ell'=2ell+2。总长度恰为 (ell_0+2)(2^A-1)-2A，且至少2^A-1。行内 b 降，跨行 a 降，保证坏序列。每项节点预算每步加一。

## 5. 内部节点编码与单一度4标记

从全二叉表示 T 删除全部原始叶子，保留内部顶点及其父子关系，记 A(T)。这是有根二叉树（允许一元节点）。|A(T)|=(|T|-1)/2。每个内部节点的值等于 (1+已有内部孩子的值之和)/2，缺少的孩子补0；所以此编码准确恢复 T 及 v(T)。

引理 5.1：对合法表示的内部树，A(T)≤_r A(U) 蕴涵 v(T)≤v(U)。对子树归纳，源孩子分别进入不同目标孩子分支；相应值由归纳不减，缺失孩子源值0；目标分支内向上值严格增加。若源内部节点没有内部孩子，值为1/2，任何目标内部节点值≥1/2。对融合取平均即得。根可移动。

引理 5.2：v(T)>3 的内部树至少有两个二叉顶点（两个内部孩子）。无二叉顶点时为一元链，值<1；只有一个二叉顶点时，其两条下行链值<1，该点值<3/2，而上方一元链迭代 (x+1)/2 仍<3/2。因此这两类都不能达到3。

新包装 P(A,B)：取一个新中心 p，连接 A 的根、B 的根以及两个新叶。A 为 v>3 的合法表示内部树，B=Y(a,b)。额外3个顶点，总大小 |A|+4+a+b。中心是唯一无根度4点，其余度≤3。

引理 5.3：任何 P(A,B)≤_u P(A',B') 蕴涵 A≤_r A' 且 B≤_r B'。中心固定。源各支边的像起始方向不同，进入目标去掉中心的不同组件；由入边锁定，整个源支限制为保 inf 的有根嵌入（递归沿父子边向外走，不能返回已占的入方向；不同孩子沿不同下降方向）。A 有至少两个二叉点，不能进入只有一个二叉点的 B'，也不能进入单点支；故 A 只能进入 A'。B 非平凡，也不能进入剩余的两个单点支，只能进入 B'。反向同样可沿各支连接路径拼合。

所以在同一 k 阶段取 A=A(T_k) 固定时，可以应用行引理（S=|A|+4）；跨 k 阶段严格下降的燃烧值阻止嵌入。注意这不是假设无根树本身的融合值单调，而是用标记导出有根嵌入后才使用单调性。

## 6. 从 tree_u(6) 开始的真实前导树序列

目标不是直接在七顶点预算中放置燃烧表示，而是先构造合法的高分叉坏序列积累预算。

定义 P_d(a,b) 为度 d≥5 的唯一中心，连接 d-2 个长1臂与长度 a,b（1≤a≤b）的两臂，大小 d-1+a+b。同一 d 中拓扑嵌入锁定中心，排序臂长必须逐坐标不减。

定义 Q_j(a,b)（j=2,3）为 j 个度4中心组成一条路径，每端点另接3片叶，内部中心接2片叶；在选定的一端，将其中两条叶臂延长到 a,b。大小3j+a+b。同一 j 家族之间嵌入必须在两组 j 个度4顶点之间双射；每相邻中心的像路径不能经过别的中心像，故只能保持或反转中心路径。若选定端映到未延长的一端，则其所有臂长必为1；否则排序后的两可变臂长不减。两种情况均给出 a≤a',b≤b'。故行引理适用。

初预算 t=6+1=7。按以下次序输出：

| 族 | 初预算 | S | 初短臂 A | 输出数 | 新预算 |
|---|---|---|---|---|---|
| 度6星形（单项） |7|—|—|1|8|
| P_5(a,b)|8|4|2|5|13|
| Q_3(a,b)|13|9|2|5|18|
| Q_2(a,b)|18|6|6|177|195|

各族内部坏性由行引理。跨族：先按最大度6、5、4下降，随后按度4节点个数3、2下降；拓扑嵌入保持顶点单射及度数不减，故前树不能嵌入后树。以后 P(A,B) 只有一个度4点，所有这些前导树也都不能嵌入任何以后包装树。总共188项，下一可用预算195。

## 7. tree_u(6) 上界的完整闭合

k=7 的核心64点，包装 S=68。以 t=195,A=63 开始，首行 ell=2，行总长度=2^65-130，故下一预算为 2^65+65。

k=8 核心65点，S=69。取 A=1540=2e_8，初预算显然≥S+3080；至少输出2^1540-1，之后预算≥C_9+4e_9+8，因为 e_9=1538，2^1540-1≥2^1538+6160。

从 k=9 起，对每个 k≤D 取引理2.1给出的任一网格表示，S=|A(T_k)|+4≤C_k+3（实际上≤C_k/2+3）。若当前 t≥C_k+4e_k+8，取 A=2e_k，则 t≥S+2A，行引理输出≥C_k²-1。由于 $C_{k+1}=C_k^2/4$、$e_{k+1}=2e_k-2$ 且 $C_k^2/4+8e_k≤C_k^2-1$（$e_k≥4$），达到下一阶段预算阈值。因此归纳完成到 k=D。全部阶段（包括188项前导）在预算 c+i, c=6 下均合法，且早项不嵌入晚项。最后一个阶段单独输出至少 C_D²-1=2^(6·2^D+4)-1，故

**定理 A：**

    tree_u(6) ≥ 2^(6/m(3)+4)-1,
    m(3)^(-1) ≤ (log₂(tree_u(6)+1)-4)/6.

无需假设 D 的精确值或 meek 主猜想。tree_r(6) 上界由 tree_u(6)≤tree_r(6) 同时得到。对任意 c，tree_u(c+1)≥tree_u(c)+1：在最长 c 坏序列前加其首树延长一叶所得的树。它大于原首树，不能嵌入原首树；若能嵌入原后树则原首树也能。新预算足够。故 tree_u(6)<tree_u(140)<tree_u(295)，数值上界严格改进。

## 8. 固定序数递推上界

此节不依赖前导树或定理A。使用完整 T_k（k≥2），其值<3.5。

### 8.1. 双重控制：Strahler 等级与网格大小

全二叉树 Strahler 等级：叶0，两子等级相等时加1，否则取最大。等级≥r 时，高度r的完全二叉树可保 inf 嵌入：对子树归纳，若某子已有r则向下取，否则双子各有r-1，在根拼合。完全二叉树合法，值r/2。由合法表示嵌入单调性，v(T_k)<3.5 蕴涵 Strahler≤6。

在每个内部节点，给两条孩子边中的较小子值边标为轻边，另一条为重边（相等任选）。轻边上的值至少下降1/2，因为 v(parent)-min(x,y)=(1+|x-y|)/2≥1/2；任意边至少下降 δ_k=2^(-k)。因此任何根到顶点路径至多 j_k=3·2^k+1 条边，且至多6条轻边（7条将下降≥3.5）。每个顶点由路径上的轻重二进制词唯一编码，故

    |T_k| ≤ Σ_(ell=0)^j_k Σ_(r=0)^6 binom(ell,r)
           = Σ_(r=0)^6 binom(j_k+1,r+1)
           ≤ 7(j_k+1)^7.

使用 binom(ell,r)=0 (ell<r)。这是基于最小网格步的新统一尺寸上界，不要求计算最小树。

### 8.2. 迭代词偏序与剩余秩

X_0 为单位偏序，X_(r+1)=X_r^*（Higman 子序列，字母按 X_r 比较）。对等级≤r 的二叉树，r=0 仅叶；r≥1 沿等级最大的孩子走到叶，将未走的侧树逐次编码为 X_(r-1) 的字母，得到一个词。侧树等级≤r-1：相等时双子等级比父小1，不等时较小者也比父等级小。词匹配给出有根保 inf 嵌入：匹配主链节点及其侧分支，末叶映末叶，侧分支之间的公共祖先在主链并被保持。因此这是顺序反射，保坏序列。

规范类型 E 为有限带标签不交并，每个分支 P 是有限乘积，每个因子是 A^*，其中 A 为严格较小语法的同类表达式。空乘积是单位，空和为空集。定义语法大小 σ 计和、积、星构造节点。元素大小 ν 为外层和标签1、积1，以及各星号词的1加字母元素大小总和。X_0 语法2，X_(r+1) 增3；X_6 语法20。上述主链编码的 ν≤3|T|：r=0 或叶时成立；一般主链开销3，侧树递归编码总和≤3乘以侧树总点数，足以得界。

用自然和 # 定义 γ(P)=#_{A^* in P} ω^{α(A)}，α(E)=#_{P in E} ω^{γ(P)}。均<ε0。令 N(β) 为 β 的 Cantor 正规式树中 ω 符号总数，系数以重复项计，N(0)=0。则 N(α(E))≤σ(E)，由语法归纳。

给定 x∈E，剩余 E/x={y:x≰y} 有显式反射到新类型 R(E,x)，秩严格下降，星深度不增加。独立证明如下。

不同和分支原样保留；同一分支 P 内至少一乘积坐标失败，取最小失败坐标。该坐标为 A^*，x 的词 a_1...a_l 非空。对 y 词作贪心匹配，匹配 p<l 个字母，分解 w_0 b_1 w_1 ... b_p w_p，其中 w_q 的所有字母属于 A/a_(q+1)，b_i 为 A 中匹配字母。对每个 w_q 字母递归用 R(A,a_(q+1)) 的反射，得到替代因子 (R(A,a_(q+1)))^*；b_i 用原 A 因子；其他坐标不动。对 j,p 及匹配字母所选 A 分支打标签、分配乘积与和，得到规范类型。若原分支为空乘积则该分支无剩余。

反射：若两个输出可比，它们具有同一分支标签，其他坐标原比较成立；块中逐字母比较由递归反射提升为原 A 比较，匹配字母比较也成立，按块拼接即为原词比较。故可比输出推出可比输入。

秩下降：失败因子的原权重为 ω^{α(A)}，新的块星号权重均严格更小；匹配字母所选 A 分支的权重 γ(P')<ω^{γ(P')}≤α(A)<ω^{α(A)}。其有限自然和仍小于原权重。由自然和对参数严格单调，所有替代乘积的总权重 γ 均严格小于原 γ(P)，故有限多个替代分支的秩之自然和严格小于原分支秩；未变分支不影响严格下降。空积删除也严格降秩。深度显然不增加。

量化元素界：取 M(E,x)=4+4 max({1}∪{M(A,a):a 是选中分支任一星号词中的字母})，按语法递归。在失败坐标的分解中，各剩余字母新大小≤M(A,a)(旧大小+1)≤2M(A,a)·旧大小；匹配字母原样保存（分配后只删除外包装）。新增块星号数≤原词长+1；其他坐标原样。设 M_*=递归最大值，O 为其他因子总大小，S 为原失败词的字母总大小；新大小≤3+O+(2M_*+1)S，而原大小为3+O+S，故 ≤M(E,x)(ν(y)+1)。未变分支亦成立。

### 8.3. 显式控制函数

定义 R_0(B)=B+8，R_(d+1)(B)=2^{(B+R_d(B)+10)^4}。当 σ(E),ν(x)≤B，星深度≤d 时，σ(R(E,x)),M(E,x)≤R_d(B)。深度0只删一个单位分支；d+1 时失败坐标数≤B、匹配前缀长≤B，每匹配字母有≤B 个 A 分支选择，故新增正规分支数≤B^{B+2}。每分支语法大小≤1+B+(B+1)(1+R_d(B))+B²≤10(B+R_d(B)+1)²；旧未变分支总大小≤B。故总大小≤1+B+10B^{B+2}(B+R_d(B)+1)²，由 K=B+R_d(B)+10，B^{B+2}≤2^{K²}、10(B+R_d(B)+1)²≤2^{K²}，整体≤2^{K^4}。M 的递推也直接满足此上界。

新函数 f(b)=21(3·2^b+2)^7，b≥1；第8.1节和编码界给出 k≥2 时 ν(code(T_k))≤f(k)。设 B(b)=b+b f(b)+10，q(b)=b+1+2b R_6(B(b))。在处理原第 i 个元素前，保持 b≥max(σ(E),p,i)，所有未来第 j 个元素的当前编码大小≤p f(j)。初 E=X_6,p=1,i=2,b=20。选中元素大小≤b f(b)≤B(b)。剩余反射后令 p'=2M(E,x)p、i'=i+1、b'=q(b)。由控制估计，b'≥max(σ(R),p',i')，且未来编码大小≤p'f(j)，N(α(R))≤b'。归纳维持。

定义 U^new_α(b)=max({0}∪{1+U^new_β(q(b)):β<α,N(β)≤q(b)}), α<ε0。由于 N 计重复项，给定有限 N 的 CNF 只有有限多个；该递归全定义。令 α_0=1，α_(r+1)=ω^{ω^{α_r}}；α(X_6)=α_6。每处理一个实际坏序列元素即严格降低秩并满足控制，故 D-1≤U^new_(α_6)(20)。

**定理 B：** m(3)^(-1)≤2^{1+U^new_(α_6)(20)}。



**结论。** 对第 1 节的 $L=1+v_{11}(1)$，有 $2^L≤m(3)^{-1}≤\min\{(\log_2(\mathrm{tree}_u(6)+1)-4)/6,\ 2^{1+U^{\mathrm{new}}_{\alpha_6}(20)}\}$。

## 附录：可复算程序

将下面的代码保存为独立的 Python 3.10+ 文件，不加 `-O` 运行。只需标准库，无需下载数据。程序只展开证明所需的有限证书，不展开超大整数。

```python
from functools import lru_cache
from fractions import Fraction
import json
from pathlib import Path

# Independent recurrence in the symmetric splitting variable r.
# f[z] counts internal vertices, rather than the full node count in the prior code.
def min_core_grid(k, zmax):
    q=1<<k
    f=[None]*(zmax+1); pairs=[None]*(zmax+1); f[0]=0
    for z in range(q//2,zmax+1):
        mid=z-q//2
        best=None
        for r in range(min(mid,q//2-1)+1):
            a,b=mid-r,mid+r
            assert 0<=a<=b<z and a+b==2*z-q and b-a<q
            if f[a] is None or f[b] is None: continue
            w=1+f[a]+f[b]
            if best is None or w<best:
                best=w; pairs[z]=(a,b)
        f[z]=best
    return f,pairs

def certificate(k):
    q=1<<k; target=3*q+1
    f,pairs=min_core_grid(k,target)
    assert f[target] is not None
    dag={}
    def add(z):
        if z==0 or z in dag:return
        a,b=pairs[z]; dag[z]=(a,b); add(a);add(b)
    add(target)
    # Independent arithmetic and size evaluation of actual expression (sharing counts twice).
    @lru_cache(None)
    def evaluate(z):
        if z==0:return Fraction(0),0
        a,b=dag[z]
        x,s=evaluate(a);y,t=evaluate(b)
        assert abs(x-y)<1
        v=(x+y+1)/2
        assert v==Fraction(z,q)
        return v,1+s+t
    val,size=evaluate(target)
    assert size==f[target]
    return {'k':k,'q':q,'target':target,'core_size':size,'full_size':2*size+1,
            'dag':{str(z):list(pair) for z,pair in sorted(dag.items())}}

certs={k:certificate(k) for k in range(7,11)}
assert [certs[k]['full_size'] for k in certs]==[129,131,135,141]
print('Exact independent grid minima and legal witness DAGs:')
for c in certs.values(): print(c['k'],c['target'],c['core_size'],c['full_size'],len(c['dag']))
Path(__file__).with_name('fusible3_R2_grid_certificates.json').write_text(json.dumps(list(certs.values()),indent=2)+'\n')

# Each generic row family has size S+a+b, and 1<=a<=b.
# Compute count independently by running all rows, and check the closed form.
def row_count(t,S,a):
    assert a>=1 and t>=S+2*a
    first=t-S-2*a+1
    start=t; prev=None
    for r in range(a,0,-1):
        b=t-S-r
        ell=b-r+1
        assert b>=r and S+r+b==t
        if prev is not None:assert ell==2*prev+2
        t+=ell;prev=ell
    assert t-start==(first+2)*((1<<a)-1)-2*a
    return t

# Audit the four stages of the supplied 140 candidate: S=full size+8.
t=141
print('Supplied tree(140) schedule:')
for k,a in [(7,2),(8,3),(9,12),(10,8187)]:
    old=t;t=row_count(t,certs[k]['full_size']+8,a)
    print(k,a,old if old.bit_length()<50 else 'large', 'next bits',t.bit_length())
assert t==(1<<8189)+146
assert t >= (1<<6146)+4*6146+8

# Improved prefix: degrees 6,5,4,4; in degree 4 stages 3 then 2 such vertices.
t=7
prefix=[]
prefix.append(('degree6_star',1));t+=1
for name,S,a in [('degree5_spider',4,2),('three_degree4_chain',9,2),('two_degree4_chain',6,6)]:
    old=t;t=row_count(t,S,a);prefix.append((name,t-old))
assert prefix==[('degree6_star',1),('degree5_spider',5),('three_degree4_chain',5),('two_degree4_chain',177)]
assert t==195
print('New tree(6) prefix:',prefix,'next budget',t)
# Start at k=7,8. New single marker wrapper size=core size+4+a+b.
t=row_count(t,certs[7]['core_size']+4,63)
assert t >= certs[8]['core_size']+4+2*1540
print('after k=7, bits',t.bit_length())
t=row_count(t,certs[8]['core_size']+4,1540)
e9=3*(1<<9)+2
assert t >= (1<<e9)+4*e9+8
print('after k=8, bits',t.bit_length(), 'next required bits',((1<<e9)+4*e9+8).bit_length())
# Symbolic inequalities for the general step are proved in the text.
for e in range(4,25):
    C=1<<e; Cnext=C*C//4; enext=2*e-2
    assert C*C-1>=Cnext+4*enext+8
print('All finite arithmetic and witness checks passed.')

# Independent graph-level check of all 188 prefix trees (not used in the theorem).
# Root a source at a maximum-degree vertex. Under an unrooted topological embedding
# its image must be one of the target vertices of at least this degree. For each
# such vertex test root-preserving inf embedding by matching child branches.
def tr(*children): return tuple(sorted(children))
@lru_cache(None)
def rooted_any(s,t):
    return rooted_fixed(s,t) or any(rooted_any(s,c) for c in t)
@lru_cache(None)
def rooted_fixed(s,t):
    if len(s)>len(t):return False
    # Enumerate all injective branch matches; arbitrary root movement below the root.
    opts=[tuple(j for j,c in enumerate(t) if rooted_any(a,c)) for a in s]
    opts.sort(key=len)
    def match(i,used):
        if i==len(opts):return True
        return any(not (used>>j)&1 and match(i+1,used|(1<<j)) for j in opts[i])
    return match(0,0)
def make_graph(d,j,a,b):
    # j=1: spider center of degree d; j>=2: chain of degree-four centers.
    g=[[] for _ in range(j)]
    def edge(u,v):g[u].append(v);g[v].append(u)
    def arm(u,L):
        for _ in range(L):
            v=len(g);g.append([]);edge(u,v);u=v
    for i in range(j-1):edge(i,i+1)
    if j==1:
        arm(0,a);arm(0,b)
        for _ in range(d-2):arm(0,1)
    else:
        arm(0,a);arm(0,b);arm(0,1)
        for i in range(1,j):
            for _ in range(3 if i==j-1 else 2):arm(i,1)
    return g

def root_graph(g,r,p=-1):return tr(*(root_graph(g,c,r) for c in g[r] if c!=p))

def graph_rows(t,S,A,d,j):
    result=[]
    for a in range(A,0,-1):
        u=t
        for b in range(u-S-a,a-1,-1):
            g=make_graph(d,j,a,b)
            assert len(g)==S+a+b<=t
            result.append(g);t+=1
    return result,t

G=[make_graph(6,1,1,1)]
t=8
for S,A,d,j in [(4,2,5,1),(9,2,4,3),(6,6,4,2)]:
    new,t=graph_rows(t,S,A,d,j);G.extend(new)
assert len(G)==188 and t==195
roots=[root_graph(g,0) for g in G]
maxdeg=[max(map(len,g)) for g in G]
# Source root is a max-degree marker by construction.
assert all(len(g[0])==m for g,m in zip(G,maxdeg))
targets=[[(len(adj),root_graph(g,r)) for r,adj in enumerate(g) if len(adj)>=4] for g in G]
checks=0
for i,g in enumerate(G):
    for j in range(i+1,len(G)):
        if len(g)<=len(G[j]):
            assert not any(d>=maxdeg[i] and rooted_fixed(roots[i],T) for d,T in targets[j]),(i,j)
        checks+=1
print('Independent unrooted topological nonembedding checks of prefix:',checks)
```
