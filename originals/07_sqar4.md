# sqar(4)：计数层构造与自动机覆盖上界

## 0. 定义与主定理

采用曹知秋《大数理论》2026-08-30 版 §19.23 定义19.26（纸面页780）：字母表 {1,2,3,4}，最大化长度 m，要求存在词列 w_1,...,w_m，逐项 |w_i|≤i，且对所有 i<j 有 w_i 不为 w_j 的子序列。子序列可以不连续，空词允许（出现后必终止）。Higman 引理和有限分支树论证保证最大值存在。

取 $G(0)=4$、$g(x)=3↑^x3$、$G(n)=g^n(4)$，其中上标 $n$ 表示函数迭代。

一般的剩余分解方法可参见 [Schmitz–Schnoebelen, *Multiply-Recursive Upper Bounds with Higman’s Lemma*](https://arxiv.org/abs/1103.4399)。

定义 $F_1(s)=2s+2$、$F_{d+1}(s)=F_d^{s+1}(0)$。

**主定理。** 从 t=34 开始，按 k=29,28,...,0 更新 t←k+2+F_{k+1}(t-k-3)，最终值记 I_*，L_*=I_*-10。定义 h(x)=(x+2)^4，

- U_0(x)=x，U_{q+1}(x)=(h∘U_q)^{x+1}(x)，q∈N；
- R(x)=h(U_x(x))；
- J(x)=R^{x+1}(x)；
- W(x)=J(h(x))；
- P=R^4(18)。

则

    g(G(G(L_*))) < sqar(4) ≤ W^2(P)-1.

并且 2↑^29 4 < L_* < 2↑^29 11。

## 1. 下界的有限前导

前十项依次为：

    4, 33, 322, 3112, 31211, 223121, 2113121,
    11213121, 1213121, 213121.

第 i=11,...,17 项为 1^(17-i)23121；第 i=18,...,32 项为 1^(32-i)3121。尺寸限制逐项成立。第1项禁止未来的4；第2项禁止未来的两个3。第3项及以后都写作 u3v（u,v 二元词）。在恰含一个3的词之间，子序列关系恰等价于左右因子的子序列关系。第3、4、5项的右因子为22、112、1211，互不嵌入，且不嵌入后续的121；第6至17项的左因子为22、211、1121、121、21、1^6 2、...、2，其中2数、右侧1数、左侧1数依次形成下降的障碍。第18至32项的左因子纯1且长度递减；之前第6至17项都含2。故前32项坏性成立。实际独立复算全部496对。

每个第3至32项的右因子都含22、112、121之一。因此后续任意左因子配右因子12、2 1^b、1^d（b,d≥0）都不可能被此前的词嵌入：这些右因子不含那三个禁模式。第33项取 2^30 312，长度33，合法。它排除同一右因子下未来左侧2数≥30，但不影响右因子2 1^b或1^d。

## 2. 固定字母计数的精确下降块

恰含 k 个2的二元词唯一写成 1^{a_0}2 1^{a_1}2...2 1^{a_k}。固定2数时，子序列当且仅当每个1计数逐坐标不减。严格字典序下降的向量序列因此是坏序列。

设 d=k+1，开始的自由总长度预算为 s，每输出一项预算+1。d=1 时输出 s,s-1,...,0。d>1 时首坐标依次 s,s-1,...,0；每个固定首坐标 a 下递归输出 d-1 维下降块，开始时自由预算为当前总预算−a。严格字典序下降、总和约束由归纳立即成立。

宏块结束后的下一可用自由预算恰为 F_d(s)-1：d=1 为2s+1；高维时首坐标起始 s，第一子块初始自由预算0，每结束一个子块从 b 变为 F_{d-1}(b)-1，首坐标减1使下一个初始自由预算成为 F_{d-1}(b)。共 s+1 个子块，最后首坐标为0，结论成立。

所以固定外部标记长度 c、当前全局位置 t、固定2数 k 时，取 s=t-c-k≥0，可合法推进到下一位置

    t'=c+k+F_{k+1}(s)-1.

宏块至少输出一项。内部及边界尺寸都由此精确计算，无需展开大数。

## 3. 箭头比较与下界

记 A_r(n)=2↑^r n，r,n≥1。使用通常右结合 Knuth 递推 A_r(1)=2，A_1(n)=2^n，A_{r+1}(n+1)=A_r(A_{r+1}(n))。这些函数严格随 n 增大，并且对 n≥1 关于 r 不减。特别 A_r(n)≥2^n（n≥1）。这些性质可由箭头秩和参数的双重自然数归纳证明。

### 3.1 夹逼 F

对 d≥2,s≥0 有

    A_{d-1}(s+1) ≤ F_d(s) ≤ A_{d-1}(2s+2).

d=2 时 F_2(s)=2^{s+2}-2，直接成立。所有 d 有 F_d(0)=2。归纳下界：F_{d+1} 第一次迭代给2，随后 s 次 F_d(y)≥A_{d-1}(y+1)≥A_{d-1}(y)，故至少 A_d(s+1)。归纳上界：第一次迭代值2≤A_d(2)=4；若第 j 次迭代值 y≤B=A_d(2j) 且 j≥1，则 2y+2≤2B+2≤A_{d-1}(B)（B≥4）。故下一值 F_d(y)≤A_{d-1}(A_{d-1}(B))=A_d(2j+2)。进行 s+1 次即得上界。

对 r,n≥1，3↑^r n≤2↑^r(2n)。证明：r=1 为3^n≤4^n；r≥2 时对 n 归纳，若 A=3↑^r n≤B=A_r(2n)，则

    3↑^r(n+1)=3↑^{r-1} A≤A_{r-1}(2A)≤A_{r-1}(2B)
    ≤A_{r-1}(A_r(2n+1))=A_r(2n+2),

因为 A_{r-1}(B)≥2B 对 B≥2 成立。n=1 的基例为3≤4。

所以对 z≥4，

    F_{z+2}(3) ≥ A_{z+1}(4) > A_z(6) ≥ g(z).

中间严格不等式来自 A_{z+1}(3)=A_z(4)≥16。另有 g(z)>2z+20（A_z(3)≥2^{z+2}，由箭头秩归纳；z≥4 时已足够）。

### 3.2 全部固定2数层

在第 33 项后保持右标记 312，依次运行 $k=29,28,\ldots,0$ 的全部计数层。每层自由预算为 $t-3-k$。跨层的 2 的数量严格下降，所以早层不能嵌入晚层；第 1 节说明前 33 项也不能嵌入任何一层。精确的位置更新式为

    t ← k+2+F_{k+1}(t-k-3).

处理 $k=29$ 后 $t=31+F_{30}(2)$；处理 $k=28$ 后 $t=30+F_{29}(F_{30}(2))≥30+A_{29}(4)$，因为 $F_{30}(2)≥A_{29}(3)$ 且 $A_{28}(A_{29}(3))=A_{29}(4)$。其余块继续严格增大位置，故 $L_*>A_{29}(4)$。

**种子的上界。** 令 A=A_29。由3.1，k=29 后 t≤31+A(6)<A(7)。k=28 后 t≤30+A_28(2A(7)+2)≤30+A(9)<A(10)。剩余 k=27,...,0 共28块。若当前 t≤B 且 B≥100，每步更新值≤29+A_27(2B+2)≤A_27^3(B)；k=0 的线性 F_1 也被该界控制。令 B_0=A(10)。最终 t≤A_27^84(B_0)≤A_28(B_0)=A(11)，其中最后不等式来自 A_28(B_0-84)≥2^{B_0-84}≥B_0。因而 L_*<A(11)。

### 3.3 两个 Graham 放大阶段与末块

对任意外部标记长 c，当前 t 若 z=t-c-4≥4，选左词2数 k=z+1、自由预算 s=3，运行第2节宏块。若下一个外部标记长 c'≤c（或最后一步仍用 c'=c 记账），则下一有效参数

    z'=t'-c'-4 ≥ z+F_{z+2}(3)-4 > g(z).

第一组固定右因子依次为 2 1^b，其中 b=L_*,L_*-1,...,0。初始 t=I_*，c=b+2，z=4。该组共有 L_*+1 块，每次参数至少严格超过 g 的输出，结束位置 J_*>G(L_*+1)+6。组内右因子1数递减，前面的312右因子12不能嵌入2 1^b，原前缀也不能嵌入。

第二组右因子依次 1^d，d=G(L_*)+2,...,0。初始标记长度 d+1，初始有效参数 z=J_*-d-5>G(L_*+1)-G(L_*)-1≥4。第一组和前缀的右因子都含2，不能嵌入这一组；组内 d 严格下降保护跨块关系。共有 G(L_*)+3 块，结束位置 K_*>G(G(L_*)+3)+5。

最后去掉3，运行一次 c=0 的二元下降宏块，其初始 z=K_*-4>G(G(L_*))。所有早词都含3或4，不能嵌入新词。最后位置减1的实际长度严格大于 g(G(G(L_*)))（由 t'=z+F_{z+2}(3) 及 z≥4）。这证明主定理的下界。可追加空词，但本界不依赖它。

## 4. 上界基础：有限类型与剩余分解

B 代表二元字母表上的有限词（子序列偏序）。类型 (p,q) 表示 B^p×N^q，按逐坐标序，允许每个 B 的字母表不同。各类型的不同副本视为不交且不可比。我们只要求序反射：若编码的前项≤后项，则原词可嵌入；不要求反向。故原坏序列变为编码坏序列。

二元非空禁词 a_1...a_l 的避禁词可以按贪心匹配分解为 v_0 a_1 v_1 ... a_j v_j (j<l)，其中 v_i 不含下一待匹配字符，只能是另一字符的幂。按 j 标记并按各幂次数编码到 N^{j+1}。逐坐标比较推出原嵌入，各次数不超过词长。若禁词为空则无剩余词。

任意被选中的类型 (p,q) 副本的后续项，必须在至少一坐标上不支配当前选中项。选择第一个失败坐标：若自然数坐标值为 a，则按失败值 0,...,a-1 产生 a 个 (p,q-1) 副本；若二元词坐标长 l，则按上述分解产生 l 个 (p-1,q+j) 副本 (j=1,...,l)。未选中的其他副本不变。空积(0,0)被直接删除。这些替换保持序反射，且各坐标大小≤原全局位置 t。所有新类型字典序严格小于被消耗类型。

取预算 b=t+Σ_M(1+p+q)。一次替换最多产生 (p+q)t≤b² 个副本，每个权重≤1+p+q+t≤2b+1，同时位置+1。因此 b'≤b+1+b²(2b+1)≤(b+2)^4=h(b)。预算可以包含暂时不参与操作的更高等级类型，不影响证明。

## 5. 处理前四、五项的全部剩余语言

如果前五项内出现空词，则总长度至多5，可直接放入最后上界。否则首项是单字母，经重命名为4，其余词只用123。对第二项进一步重命名（保持4），可取 u∈{1,11,12}。第三、四项 v,w 分别遍历全部非空长度≤3、≤4 的词，保留 u 不嵌入 v,w 且 v 不嵌入 w 的组合。若序列不足四项，结论直接成立。

### 5.1 精确贪心禁词自动机

固定非空禁词 p_1,...,p_r。状态是各禁词已贪心匹配的前缀长度 (i_1,...,i_r)，其中 0≤i_j<|p_j|。读取字符 a 时，所有下一待匹配字符恰为 a 的坐标同时+1，其余不变；一旦任一坐标达到相应禁词长度就拒绝。所有非拒绝状态接受，初态全0。标准子序列贪心匹配性质保证接受语言正好是同时避开所有禁词的词。

对每个状态，自环字符集 A_s 等于123减去所有下一待匹配字符；因至少有一个禁词未匹配完成，|A_s|≤2。任何非自环边至少增加一个状态坐标，总共有界。枚举所有非自环接受路径（允许在任意接受状态结束），每条路径产生一个正则表达式

    A_0^* c_1 A_1^* ... c_l A_l^*.

这里 c_i 是非自环边的固定字符。有限个表达式的并恰好覆盖剩余语言，且每个表达式都可按其固定连接符与可变星号因子分解。星号因子若为二字母则贡献一个 B，若为单字母则贡献一个 N；空字母表星号只表示空词。选择某一覆盖表达式及一个合法分解（任取固定规则），编码的大小不超过原词长；同一表达式内，因子逐坐标子序列嵌入推出整体子序列嵌入。

### 5.2 安全化简与覆盖验证

化简允许扩大表达式语言，不需要相等：删去空字母表星号；若相邻的某个星号的字母集包含另一个星号的字母集或相邻固定字母，则吸收后者；删除被另一表达式语言包含的表达式。前两类规则直接由字符串连接得到包含关系。最后一种包含关系可通过有限 NFA 的子集乘积遍历精确判定。

生成器输出每个前缀的最终覆盖表达式列表（JSON 中 `*13` 表示 {1,3}^*，`1` 表示固定字符1）。另一个独立的检查过程不依赖上述化简或包含算法的正确性：直接将禁词贪心自动机与证书中所有表达式的并 NFA 做可达状态乘积。每次读取非拒绝字符后，检查并 NFA 是否接受。若存在任何未覆盖的避禁词，就有可达状态使贪心自动机接受、并 NFA 拒绝。遍历全部可达状态无此情况，即证明对所有有限长度词的覆盖；不是有限长度截断检查。

### 5.3 有限分类

第4项后，按上述字母重命名归约，恰有4056个合法非空禁词三元组。每个证书的最大含B类型≤(1,1)，纯自然数类型维度≤6。令 H 为 (1,1) 副本数，l 为 (1,0) 副本数。预算 b=5+Σ(1+p+q)。分类为：

| H | 最大预算 b |
|---:|---:|
| 0 | 194 |
| 1 | 27 |
| 2 | 20 |
| 3 | 16 |

恰有56个三元组的覆盖取 H=3。对这些三元组继续枚举第5项 z（非空，长度≤5，避开全部三个禁词），恰有8736个四元组。新的预算起始位置为6；覆盖仍仅含 p≤1，p=1时q≤1，p=0时q≤6；H≤2。分类为：

| H | 最大预算 b |
|---:|---:|
| 0 | 202 |
| 1 | 42 |
| 2 | 21 |

合并第4项的 H≤2 情形与上述第5项的全部情形。凡 H=2，(l,b) 必被以下三对中的某一对逐坐标支配：

    (3,18), (2,19), (1,21).

这是证书类型的 Pareto 前沿，不声称是原问题最优剩余语言分解。若 H=3 的前缀没有第五项（或第五项为空），总长度至多5。因而分类对任意坏序列全称有效。

实际执行的独立并 NFA 验证器在第4项覆盖检查中遍历60687个乘积状态，第5项覆盖检查中遍历333287个乘积状态，全部通过。完整证书 `sqar4_R2_cover_certificates.json`、生成和验证脚本 `sqar4_R2_verify.py`、实际输出 `sqar4_R2_verification.txt` 同包提供。可以仅验证现成证书：`python sqar4_R2_verify.py --check-only`。

## 6. 全称预算递推及最终上界

### 6.1 纯自然数低等级段

对 q≥0 定义 U_0(x)=x，U_{q+1}(x)=(h∘U_q)^{x+1}(x)。每个函数单调、≥x；U_q 关于 q 亦不减，证明直接归纳。

如果一段只操作纯自然数类型(0,j), j≤q，从 b≤x 开始，则末预算≤U_q(x)。q=0 时消耗一个(0,0)，t+1、总权重−1，预算不变。归纳：最高维 q+1 的副本起初至多 x 个，不能由较低维产生，因此最多 x 次操作，其间至多 x+1 个低等级操作段。各低段用 U_q，高步用 h，末段额外使用一次 h 只放宽界。证明完成。此证明允许状态中存在未参加操作的更高类型。

### 6.2 不使用 B×N 副本的段

R(x)=h(U_x(x))。在预算≤x 的状态中，纯自然数维数≤x；若只操作纯自然数类型，则由 U_x(x) 控制。R 单调、严格大于 x。若段中还允许选 (1,0)=B 型但不选 (1,1)=B×N 型，初始只有 l 个 B 副本，这些 B 副本无法由纯自然数类型或 B 型本身重新产生。因此最多 l 次 B 型操作，其间至多 l+1 个纯自然数段。每段之后再用 h（包括最后一次额外放宽）给出末预算≤R^{l+1}(x)。特别 l≤x，通用界为 J(x)=R^{x+1}(x)。J 单调且≥x。

### 6.3 高等级段与分类常数

若初始有 H 个 B×N 副本，最高类型操作至多 H 次，因为动态替换不生成同等级或更高等级。令 W=J∘h。一旦第一段低等级操作已经用某个 P_0 控制，每一次高操作及其后全部低操作的预算≤W(P_0)，依此迭代 H 次即可控制整个过程。

令 P=R^4(18)。第5节的所有情形分三种。

- H=2：初始 (l,b)≤(3,18) 或 (2,19) 或 (1,21)。因此初始低段的界为 R^4(18)、R^3(19)、R^2(21) 三者之一，均≤P（R(18)≥h(18)>21，且 R 单调）。两次高操作及其后低段后，预算≤W^2(P)。
- H=1：初始预算≤42，初始低段≤J(42)，此后一次高操作及低段≤W(J(42))。因为 P>42 且 W(P)=J(h(P))≥J(42)，这也≤W^2(P)。
- H=0：初始预算≤202，全部低段≤J(202)≤W(P)≤W^2(P)，因为 P>202。

最后下一可用位置为 m+1≤b，所以 sqar(4)≤W^2(P)-1。若序列较短，显然也满足此式。

## 附录：可复算程序

将下面的代码保存为独立的 Python 3.10+ 文件，不加 `-O` 运行。只需标准库，无需下载数据。程序只展开证明所需的有限证书，不展开超大整数。

```python
from itertools import product, combinations
from collections import Counter
from functools import lru_cache
from pathlib import Path
import json, sys

A = '123'
BASE = Path(__file__).resolve().parent
CERT = BASE / 'sqar4_R2_cover_certificates.json'

def sub(u, v):
    it = iter(v)
    return all(c in it for c in u)

def words(n):
    return [''.join(v) for k in range(1,n+1) for v in product(A, repeat=k)]

def normalize(e):
    # '*' is an empty alphabet star (epsilon). An adjacent literal or star
    # can be absorbed by a star whose alphabet contains all its symbols.
    e = [x for x in e if x != '*']
    while True:
        for k, (x, y) in enumerate(zip(e,e[1:])):
            if y.startswith('*') and set(x.lstrip('*')) <= set(y[1:]):
                del e[k]; break
            if x.startswith('*') and set(y.lstrip('*')) <= set(x[1:]):
                del e[k+1]; break
        else:
            return tuple(e)

def exprs(patterns):
    out = set()
    def walk(state, e):
        nexts = tuple(w[j] for w,j in zip(patterns,state))
        f = e + ('*'+''.join(sorted(set(A)-set(nexts))),)
        out.add(normalize(f))  # stop at this state (after arbitrary loops)
        for c in sorted(set(nexts)):
            nxt = tuple(i+(c==a) for i,a in zip(state,nexts))
            if all(i<len(w) for i,w in zip(nxt,patterns)):
                walk(nxt,f+(c,))
    walk((0,)*len(patterns),())
    return sorted(out)

def ty(e):
    return (sum(x.startswith('*') and len(x)==3 for x in e),
            sum(x.startswith('*') and len(x)==2 for x in e))

@lru_cache(None)
def close(e,m):
    for j,x in enumerate(e):
        if m>>j&1 and x.startswith('*'): m |= 1<<(j+1)
    return m

@lru_cache(None)
def nxt(e,m,c):
    new=0
    for j,x in enumerate(e):
        if m>>j&1:
            if x.startswith('*'):
                if c in x[1:]: new |= 1<<j
            elif c==x: new |= 1<<(j+1)
    return close(e,new)

@lru_cache(None)
def incl(e,f):
    end1=1<<len(e); end2=1<<len(f)
    todo=[(close(e,1),close(f,1))]; seen=set(todo)
    while todo:
        u,v=todo.pop()
        if u&end1 and not v&end2: return False
        for c in A:
            uu=nxt(e,u,c)
            if uu:
                vv=nxt(f,v,c); p=(uu,vv)
                if p not in seen: seen.add(p); todo.append(p)
    return True

def reduce_cover(es):
    kept=[]
    for e in sorted(es,key=lambda e:(ty(e),-len(e),e),reverse=True):
        if any(incl(e,f) for f in kept): continue
        kept=[f for f in kept if not incl(f,e)]
        kept.append(e)
    return kept

def allowed_prefixes():
    for u in ('1','11','12'):
        for v in words(3):
            if sub(u,v): continue
            for w in words(4):
                if not sub(u,w) and not sub(v,w):
                    yield (u,v,w)

def stats(patterns, es):
    assert es
    assert all(x in A or (x.startswith('*') and 1<=len(x[1:])<=2 and
               len(set(x[1:]))==len(x[1:]) and set(x[1:])<=set(A))
               for e in es for x in e)
    ts=Counter(map(ty,es))
    assert max(ts) <= (1,1)
    assert max(q for p,q in ts if p==0) <= 6 if any(p==0 for p,q in ts) else True
    b=len(patterns)+2+sum((1+p+q)*v for (p,q),v in ts.items())
    return ts,b

def build():
    c4=[]; c5=[]
    for p in allowed_prefixes():
        es=reduce_cover(exprs(p));ts,b=stats(p,es)
        c4.append([p,es])
        if ts[(1,1)]==3:
            for w in words(5):
                if any(sub(u,w) for u in p): continue
                q=p+(w,); fs=reduce_cover(exprs(q))
                stats(q,fs);c5.append([q,fs])
    CERT.write_text(json.dumps({'alphabet':A,'after4':c4,'after5':c5},ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf-8')

# Independent check of entire residual language against supplied union.
# The NFA here uses frozensets of (expression index, token position), not the
# bitmask representation of the cover generator.
def check_union(patterns, es):
    def eps(states):
        result=set(states); todo=list(states)
        while todo:
            i,j=todo.pop();e=es[i]
            if j<len(e) and e[j].startswith('*') and (i,j+1) not in result:
                result.add((i,j+1));todo.append((i,j+1))
        return frozenset(result)
    @lru_cache(None)
    def step(states,c):
        dest=set()
        for i,j in states:
            e=es[i]
            if j==len(e):continue
            token=e[j]
            if token.startswith('*'):
                if c in token[1:]:dest.add((i,j))
            elif token==c:dest.add((i,j+1))
        return eps(dest)
    start=((0,)*len(patterns),eps([(i,0) for i in range(len(es))]))
    todo=[start];seen={start}
    while todo:
        s,r=todo.pop()
        assert any(j==len(es[i]) for i,j in r), (patterns,es,s,r)
        for c in A:
            ns=tuple(i+(c==w[i]) for i,w in zip(s,patterns))
            if any(i==len(w) for i,w in zip(ns,patterns)):continue
            nr=step(r,c);state=(ns,nr)
            if state not in seen:seen.add(state);todo.append(state)
    return len(seen)

def verify():
    data=json.loads(CERT.read_text(encoding='utf-8'))
    assert data['alphabet']==A
    c4={tuple(p):tuple(map(tuple,es)) for p,es in data['after4']}
    c5={tuple(p):tuple(map(tuple,es)) for p,es in data['after5']}
    assert len(c4)==len(data['after4'])==4056
    assert set(c4)==set(allowed_prefixes())
    def audit(cases):
        maxb={};hists=Counter();top=[];states=0
        for p,es in cases.items():
            ts,b=stats(p,es);h=ts[(1,1)];maxb[h]=max(maxb.get(h,0),b)
            hists[max(ts)]+=1
            if h==3:top.append(p)
            states+=check_union(p,es)
        return maxb,hists,top,states
    b4,h4,top,s4=audit(c4)
    assert b4=={0:194,1:27,2:20,3:16}, b4
    assert len(top)==56
    expected={p+(w,) for p in top for w in words(5) if all(not sub(u,w) for u in p)}
    assert len(c5)==len(data['after5'])==8736 and set(c5)==expected
    b5,h5,top5,s5=audit(c5)
    assert b5=={0:202,1:42,2:21}, b5
    assert not top5
    pairs2=set()
    for cases in (c4,c5):
        for p,es in cases.items():
            ts,b=stats(p,es)
            if ts[(1,1)]==2: pairs2.add((ts[(1,0)],b))
    frontier={(l,b) for l,b in pairs2 if not any((l,b)!=(a,c) and l<=a and b<=c for a,c in pairs2)}
    assert frontier=={(3,18),(2,19),(1,21)},frontier
    print('Two B*N copies: Pareto frontier (number of B copies, budget):',sorted(frontier))
    print('After 4: 4056 cases; max budgets by number of B*N copies:',dict(sorted(b4.items())))
    print('After 4: maximum-type histogram:',dict(sorted(h4.items())))
    print('After 4: 56 cases with three B*N copies; all-language cover product states:',s4)
    print('After 5 (only these 56 cases): 8736 cases; max budgets:',dict(sorted(b5.items())))
    print('After 5: maximum-type histogram:',dict(sorted(h5.items())))
    print('After 5: all-language cover product states:',s5)
    print('All residual-language covers checked by independent union automata: PASS')

def finite_lower_checks():
    W=['4','33','322','3112','31211','223121','2113121','11213121','1213121','213121']
    W+=['1'*(17-i)+'23121' for i in range(11,18)]
    W+=['1'*(32-i)+'3121' for i in range(18,33)]
    assert len(W)==32 and all(len(w)<=i for i,w in enumerate(W,1))
    assert all(not sub(a,b) for a,b in combinations(W,2))
    assert all(w.count('3')==1 and any(sub(p,w.split('3')[1]) for p in ('22','112','121')) for w in W[2:])
    assert all(not sub(w,'2'*30+'312') for w in W)
    print('Repaired 32-term prefix and 33rd entry: PASS (496 prefix pairs)')
    def F(d,s):
        if d==1:return 2*s+2
        x=0
        for _ in range(s+1):x=F(d-1,x)
        return x
    def vecs(d,s):
        if d==1:return [(i,) for i in range(s,-1,-1)]
        out=[]
        for a in range(s,-1,-1):
            out.extend((a,)+v for v in vecs(d-1,s+len(out)-a))
        return out
    for d,s in [(1,6),(2,4),(3,0),(3,1),(3,2),(4,0),(4,1)]:
        vs=vecs(d,s)
        assert all(sum(v)<=s+j for j,v in enumerate(vs))
        assert all(x>y for x,y in zip(vs,vs[1:]))
        assert s+len(vs)==F(d,s)-1
    # An analogous multi-count binary suffix block small enough to expand.
    t=6;prefix=['22312'];allwords=prefix[:]
    # At global index 5, word 22312; next index 6; descend k=1,0.
    for k in (1,0):
        s=t-3-k
        vs=vecs(k+1,s)
        xs=['2'.join('1'*a for a in v)+'312' for v in vs]
        assert all(len(w)<=t+j for j,w in enumerate(xs))
        allwords+=xs;t+=len(xs)
        assert t==3+k+F(k+1,s)-1
    assert all(not sub(u,v) for u,v in combinations(allwords,2))
    print('Finite lexicographic and descending-count block tests: PASS')

if __name__=='__main__':
    finite_lower_checks()
    if '--check-only' not in sys.argv:build()
    verify()
    print('PASS. Giant-number inequalities rely on the general proofs in the audit, not expansion.')
```
