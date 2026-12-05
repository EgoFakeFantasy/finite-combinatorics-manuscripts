# RMDC(3)：精确递推值与星形森林最优调度

## 1. 定义

采用曹知秋《大数理论》（20260830 版）§20.11，印刷页812（PDF第832页）定义20.18–20.21。一个配置是有限个两两不交的平面圆周。一步选择某圆及全部被它包围的圆，复制为 q>=2 个同构的并列副本（q 包含原件），每份各删恰好一个圆周；删除外圆不删除其内部圆。限制只施加在退化完成后的总圆数 N'，要求 N'<=2N。不同副本可删除不同位置。RMDC(3) 为从三个同心圆出发所有合法有限操作序列长度的最大值，计操作次数而非配置数。

上述约束及下界 $A_4(64000)$ 出自 [Friedman, FOM 106](https://fomarchive.ugent.be/2001-May/004892.html)。[同作者的后续帖](https://fomarchive.ugent.be/2001-May/004900.html) 描述的是指定的确定性策略；这里对所有合法调度取最大值。

## 2. 完整森林模型与所有转移

圆的包含关系给出有限无序有根森林，父节点是直接包围它的圆；任意有限无序有根森林可用相应层层缩小的互不相交圆实现。选中一部分就是选中一个根子树，复制成为同一父节点下的并列子树，退化删除节点并把其直接孩子接到原父节点下。删除顶层根则产生新的顶层根。因此模型与圆周操作双向对应。

记 S_k 是含 k 个叶子的星形树，共 k+1 个顶点（k=0 为单圆）。星形森林任一步仅可能是：

- 单独 S_0：克隆后各删其唯一节点，净删一圆。
- S_k 的内部叶子（k>=1）：复制的叶子都删除，净效果 S_k -> S_{k-1}，N'=N-1。
- S_k 顶层根（k>=1）：q>=2 份，m 份删叶子、q-m 份删根，0<=m<=q；净结果 m 个 S_{k-1} 及 k(q-m) 个 S_0。N'=N-k-1+kq；可行恰为 q<=floor((N+k+1)/k)。k=1 时两种删除得到相同的 S_0。

这些转移穷尽全部合法操作。每步使星形计数 (c_K,...,c_0) 严格按字典序下降，其中 K 是初始最高等级；该序良基。故每个过程终止，且任何有限前缀都可以继续到空森林。无须引入一般的 PA 独立性定理。

### 单圆删除推迟引理

对任意终止过程，暂时跳过独立 S_0 删除，将这些本来被删的圆保留作独立组件；以后复制和删除其他部分时按原过程操作。若额外保留 d 个单圆，则 N'+d<=2(N+d) 由原 N'<=2N 推出。操作的正等级部分保持不变。完成原过程的所有正等级操作后再把全部独立单圆删除，删除次数与原过程完全相同。因此最大值可在“先只做正等级操作，最后删全部单圆”的策略类中求出，且该类仍覆盖每个原过程的长度。这里正等级操作包括选中 S_k 的内部叶子，即使所选子树本身只有一个节点。

## 3. 精确宏函数（没有最大值运算）

对 n>=k+1, k>=1 定义

$q_k(n)=\left\lfloor\frac{n+k+1}{k}\right\rfloor,\qquad d_k(n)=n-k-1+kq_k(n)=2n-((n+1)\bmod k).$

定义 G_0(n)=n, H_0(n)=0。对 k>=1 令 n_0=d_k(n), n_{j+1}=G_{k-1}(n_j) (0<=j<q_k(n))，然后

$G_k(n)=n_{q_k(n)},\qquad H_k(n)=1+\sum_{j=0}^{q_k(n)-1}H_{k-1}(n_j).$

该递推对 k 归纳定义；每层有限迭代，没有任何分支搜索。其真实实现是将指定 S_k 最大复制为 q_k(n) 个副本、各删一个叶子，随后依次完成每个子 S_{k-1} 的全部正等级操作，始终保留独立圆；不改变外部组件。G_k 是宏结束后的整个森林节点数，H_k 是宏执行次数。k=0 宏是空操作。每一步合法，且在真实配置中 n>=k+1。

低阶闭式：

$G_1(n)=2n,\quad H_1(n)=1,$

$G_2(n)=(2n-((n+1)\bmod2))2^{\lfloor(n+3)/2\rfloor},\quad H_2(n)=1+\lfloor(n+3)/2\rfloor.$

## 4. 二元宏变换的交换定理

以 z=(n,t) 表示当前圆数及已执行的正等级操作次数，采用分量偏序。定义

$T_k(n,t)=(d_k(n),t+1),\quad M_k(n,t)=(G_k(n),t+H_k(n)),\quad M_0=\mathrm{id}.$

于是 $M_k(z)=M_{k-1}^{q_k(n)}(T_k(z))$。这里每个宏在 n>=k+1 的域上使用。

**基本性质。** q_k,d_k 均不减，q_k>=2，n<=d_k(n)<=2n。对 k 归纳，M_k 对分量序单调且 M_k(z)>=z；k>=1 时第一分量至少2n、第二分量至少t+1。k=1 直接成立；k>=2 由至少两次 M_{k-1}、T_k(z)>=z 推出第一分量至少4n。单调性由 T_k 单调及 q_k 不减、M_{k-1} 不收缩得到。特别对 k>=2 有 M_{k-1}(z)>=T_k(z) 以及 M_k(z)>=M_{k-1}(z)。对任意 i>=1，若 n>=k+1 且宏有定义，则 q_k(G_i(n))>=q_k(n)+1，因为 G_i(n)>=2n 且 n>=k+1。

**交换定理。** 对 1<=i<=j，n>=j+1，

$M_i(M_j(z))\ \le\ M_j(M_i(z))$

（均为分量比较）。这意味着先低等级、后高等级的宏不会更差。

证明：i=j 为等号。对 j 归纳，设 i<j，q=q_j(n)。反复使用已证的 i 与 j-1 的交换式（i=j-1 时只是等号），得到

$M_i M_j(z)\le M_{j-1}^q M_i T_j(z).$

由基本性质 T_j(z)<=M_{j-1}(z) 和单调性、交换式，

$M_i T_j(z)\le M_i M_{j-1}(z)\le M_{j-1}M_i(z).$

合并得到 $M_iM_j(z)\le M_{j-1}^{q+1} M_i(z)$。另一方面 M_i(z) 第一分量为 G_i(n)，此时 q_j(G_i(n))>=q+1；又 T_j(M_i(z))>=M_i(z)。故

$M_{j-1}^{q+1} M_i(z)\le M_j M_i(z).$

归纳结束。比较整个二元结果，而非只比较最终节点数，是计步正确性的关键。

## 5. 任意星形森林的最优调度与精确值

设正等级多重集为 C，按非降顺序 k_1,...,k_m 排列，定义二元势

$\Phi(z,C)=M_{k_m}\circ\cdots\circ M_{k_1}(z).$

空多重集的势为 z。较低等级先执行。所有函数对分量序单调且不收缩，所以保持等级有序插入更多正等级宏不能降低势。

**定理。** 对任意星形森林，先保留单圆，然后每一步选最低正等级的顶层星形组件，取最大 q，并在各副本删一个叶子；最后逐个删除单圆。此策略达到全部合法操作序列的最大长度。若 $\Phi((N,0),C)=(N_*,T_*)$，最大长度恰为 $N_*+T_*$。

证明：由推迟引理只需考虑正等级操作。设此步处理 S_k。记 L 为全部严格低于 k 的现存正等级宏的有序复合；R 为除所选 S_k 外等级>=k 的宏的有序复合。操作前势是 $R M_k L(z)$。

先考虑最大复制且全删叶的转移。令 q=q_k(n)。操作后势恰为

$R M_{k-1}^{q} L T_k(z),$

其中 k=1 时 M_0=id。顺序正确：新产生的宏全是 k-1，属于旧低等级宏的最后一级（相同等级可任意排列）。

若 L=id，操作后势恰等于操作前势。这也是最低正等级优先的情形。

若 L 非空，则 k>=2。反复使用交换定理将一个 M_{k-1} 越过 L 的各个因子，有 $L M_{k-1}(z)\le M_{k-1}L(z)$。利用 $T_k(z)\le M_{k-1}(z)$，得到

$L T_k(z)\le M_{k-1}L(z).$

L(z) 的第一分量至少 2n，因此 q_k(\pi_1L(z))>=q+1。利用 T_k(L(z))>=L(z)，可得

$R M_{k-1}^{q}L T_k(z) \le R M_{k-1}^{q+1}L(z) \le R M_k L(z).$

所以最大复制、全删叶的任意等级操作都不增加势。

余下需要覆盖真正的原始规则：若选内部叶子，n'=n-1，产生一个 S_{k-1}；若选根但少复制，n'<=d_k(n)，产生至多 q 个 S_{k-1}；若部分副本删根，则正等级新星数减少，但总节点数仍由 q 决定。所有这些情况均与最大复制、全删叶相比有较小或相等的当前节点数、相同已用正等级操作次数，以及较少或相等的新正等级宏（k=1 时新宏都为空）。由单调性和插入宏不减势，它们的操作后势不超过已控制的最大复制转移。故每个真正的正等级操作都不增加势。

最终所有正等级组件消失，势就是 (N_end,t_end)，全部剩余单圆可以逐个删除。总步数为 N_end+t_end<=N_*+T_*。另一方面最低等级优先、最大复制、全删叶在每一步保持势，且字典序良基保证终止，因此达到 N_*+T_*。这给出匹配上下界，不需要假设任何未证的贪心最优性。证毕。

## 6. 三同心圆起点的全部首步比较

首步只能选内侧一圆、内侧二圆或全部三圆。

1. 选最内单圆：结果两同心圆 S_1。由宏公式其最大剩余步数 G_1(2)+H_1(2)=5；总步数6。
2. 选内侧二圆：退化后的每份剩一个圆，均在原外圆内；得到 S_q，2<=q<=5，N=q+1。最大剩余步数为 G_q(q+1)+H_q(q+1)。由 M_k 单调及 M_k>=M_{k-1}（在公共域上），这个量在 q=5 时达到最大。事实上 k>=2 时第一分量严格大于 M_{k-1}，所以较低 q 不可能更优。
3. 选全部三圆：每份无论删哪一圆都剩两个同心圆，所以结果 q 个 S_1，q=2,3。总步数为 1+q+2q*2^q，最大52。

对于 q=5 的第二类，第一步得到 S_5,N=6；第二步最大复制 q_5(6)=2，d_5(6)=10，得到两棵 S_4。由基本性质 G_4(n)>=4n，其最终单圆数 G_4(G_4(10))>=160>52，故该类严格优于第一、三类。

综上，

$\boxed{\mathrm{RMDC}(3)=G_4(G_4(10))+H_4(10)+H_4(G_4(10))+2.}$

其中最后的2是最初两个真实操作。公式中没有取最大值、没有枚举配置、没有调用 RMDC 或其他未求值的组合极值。它是精确的有限自然数递推表达式（不是十进制展开）。

## 附录：可复算程序

将下面的代码保存为独立的 Python 3.10+ 文件，不加 `-O` 运行。只需标准库，无需下载数据。程序只展开证明所需的有限证书，不展开超大整数。

```python
from functools import lru_cache
from itertools import product


def size(c):
    return sum((k+1)*a for k,a in enumerate(c))


def successors(c):
    n=size(c)
    out=set()
    if c[0]:
        a=list(c); a[0]-=1; out.add(tuple(a))
    for k in range(1,len(c)):
        if not c[k]:
            continue
        # Select a leaf (its cloned copies all vanish).
        a=list(c); a[k]-=1; a[k-1]+=1; out.add(tuple(a))
        # Select the root. Total q copies, of which m lose a leaf.
        for q in range(2,(n+k+1)//k+1):
            for m in range(q+1):
                a=list(c); a[k]-=1
                a[k-1]+=m
                a[0]+=k*(q-m)
                a=tuple(a)
                assert size(a)==n-(k+1)+q*k<=2*n
                out.add(a)
    for a in out:
        assert tuple(reversed(a))<tuple(reversed(c))
    return out

edges=0
@lru_cache(None)
def exact(c):
    global edges
    moves=successors(c)
    edges+=len(moves)
    return max((1+exact(a) for a in moves),default=0)


@lru_cache(None)
def macro(k,n):
    if k==0:
        return n,0
    assert n>=k+1
    q=(n+k+1)//k
    n2=n-(k+1)+k*q
    t=1
    for _ in range(q):
        n2,a=macro(k-1,n2)
        t+=a
    return n2,t


def potential(c):
    n=size(c); t=0
    for k in range(1,len(c)):
        for _ in range(c[k]):
            n,s=macro(k,n)
            t+=s
    return n,t


# Complete enumeration of all small initial star forests. Restrict initial
# size rather than artificially truncating a reachable state or transition.
cases=0
for c in product(range(5),range(3),range(2)):
    if size(c)>4:
        continue
    n,t=potential(c)
    v=exact(c)
    assert v==n+t,(c,v,n,t)
    cases+=1
    print(f'forest {c}: exact={v}, macro N={n}, steps before singleton deletion={t}')
print(f'Full exhaustive cases: {cases}; distinct reachable states={exact.cache_info().currsize}; distinct edges counted={edges}')

# Nontrivial rank-2/1 interleaving: evaluate every positive operation
# (all q, all mixtures, interior deletion); singleton steps can be postponed
# by the independently proved postponement lemma. At rank 1, use its simple
# exact formula, which is also checked above against full enumeration.
positive_edges=0
@lru_cache(None)
def exact_positive(c):
    global positive_edges
    if not any(c[2:]):
        return size(c)*2**c[1]+c[1]
    moves=successors(c)
    if c[0]:
        a=list(c); a[0]-=1; moves.discard(tuple(a))
    positive_edges+=len(moves)
    return max(1+exact_positive(a) for a in moves)

extra=0
for c in product(range(4),range(3),range(2)):
    if c[2]!=1 or size(c)>9:
        continue
    n,t=potential(c)
    v=exact_positive(c)
    assert v==n+t,(c,v,n,t)
    extra+=1
print(f'Additional interleaving cases (rank-1 exact terminal formula): {extra}; cached states={exact_positive.cache_info().currsize}; edges={positive_edges}')

# Arithmetic identities and rank-1/2 exchange, using closed form rather than
# iterating q copies of rank 1 in this check.
def m2(n):
    q=(n+3)//2
    return (2*n-(n+1)%2)*2**q,1+q
for n in range(3,1001):
    q=(n+3)//2
    N,H=m2(n)
    N2,H2=m2(2*n)
    assert 2*N<=N2 and H+1<=H2+1
    if n<=30:
        assert macro(2,n)==m2(n)
print('Rank-1/2 exchange and closed formula: 998 inputs PASS.')

# Original warm-up, via direct arithmetic only.
c=[0,0,0,0,2]
t=2
for k,expected in [(4,(3,17)),(3,(7,34)),(2,(18,67))]:
    n=size(c);q=(n+k+1)//k
    c[k]-=1;c[k-1]+=q;t+=1
    assert (q,size(c))==expected
for _ in range(18):
    n=size(c);c[1]-=1;c[0]+=n+2;t+=1
    assert size(c)==2*n
assert t==23 and size(c)==17563648
print('R1 warm-up verified: N=17563648, positive steps including initial chain move=23.')
# Finite comparison of first alternatives; no G4 evaluation attempted.
assert max(1+q+2*q*2**q for q in (2,3))==52
assert 1+1+4==6
assert 4*4*10>52
print('First-move alternative bounds: 6 and 52; S5 route has final N>=160.')
print('PASS. All huge-rank claims rely on the exact symbolic potential proof, not enumeration.')
```
