# Circle(2)：精确求值与极值窗口分类

## 1. 精确定义、文献与结论

令 $C_1,\ldots,C_n$ 为平面中两两不交的非退化欧氏圆周（不是圆盘；允许嵌套）。称之为 $k$-好序列，当且仅当存在整数 $k\le i<j\le\lfloor n/2\rfloor$ 和平面同胚 $h$，满足

$h\left(\bigcup_{r=i}^{2i}C_r\right)\subseteq\bigcup_{r=j}^{2j}C_r.$

令 $B_k$ 为存在非 $k$-好序列的最大长度，$T_k$ 为所有该长度序列均 $k$-好的最小正整数。坏性对取前缀封闭，所以 $T_k=B_k+1$。奇数末项不进入任何比较；一个长度 $2j$ 的坏序列总可添一个不相交的圆变成长 $2j+1$ 的坏序列。

圆周窗口和同胚采用 [Friedman, *Enormous Integers in Real Life*, 定理 12.1](https://bpb-us-w2.wpmucdn.com/u.osu.edu/dist/1/1952/files/2014/01/EnormousInt.12pt.6_1_00-23kmig3.pdf)。曹知秋《大数理论》定义 20.17 所用的强制长度是 $T_k$。

**主定理：** $B_2=19$, $T_2=20$。进一步，令 $F_i$ 为 $[i,2i]$ 的包含森林；任意 19 圆坏序列，其八个窗口无标号形状必为下列唯一类型序列：

$P_3,\ S_4,\ S_3+S_2,\ 3S_2,\ 2S_2+3S_1,\ S_3+5S_1,\ S_2+7S_1,\ 10S_1.$

$P_r$ 表示 $r$ 节点链，$S_r$ 表示 $r$ 节点星（根加 $r-1$ 叶），加号表示不交并。若保留窗口顶点的原编号，在每一窗口记录其完整诱导祖先关系，则实际可实现的八窗口系统恰有 240 种。这不是完整 19 节点全局带编号森林的数目；窗口之外的关系可能不同。

## 2. 拓扑归约

任意两个两两不交的欧氏圆周，其有界内部或者严格嵌套，或者互不相交。每一圆周的外圆组成线性包含链，取最近外圆为父节点就得到有限无序有根森林。相反，每个此类森林都可用欧氏圆周实现：先置互不相交的根闭圆盘，再在各父圆盘内部布置互不相交的孩子闭圆盘，递归完成。

**引理 1。** 对有限圆周集合 $A,B$，存在将 $\bigcup A$ 映入 $\bigcup B$ 的平面同胚，当且仅当存在从 $A$ 的祖先偏序到 $B$ 的祖先偏序的诱导嵌入（保持并反映祖先关系的单射）。

必要性：每个源圆的像连通，必须包含于某个目标圆；若为该圆的真子集，去掉一个不在像中的点后，该像是实直线的紧连通子集，不可能同胚于圆。故像正好为一个目标圆。不同源圆的像不同。平面同胚保持有界内部（闭圆盘的像紧致），因而保持并反映包含关系。

充分性：只取嵌入选定的目标圆周。两个集合的包含森林同构。各内圆区域（除去其直接内圆的闭圆盘后的闭区域）是紧致有边界的零亏格曲面；在单点紧化的球面上，外部区域也是此类曲面。同构对应这些区域及边界分量。为每个对应边界预选保持圆周方向的同胚。由带边界零亏格曲面的分类及边界 collar 延拓，可选区域同胚实现相应边界对应及指定边界映射：先取具有正确边界分量对应的定向保持区域同胚，差异是各边界圆上的定向保持同胚；这些同胚各自同痕于恒等映射，可在互不相交的 collar 内延拓并在 collar 内边界为恒等。外部区域同胚可再在内部移动一点，使无穷远点固定。沿公共边界粘合得到球面同胚，限制到去掉无穷远点的平面即为所求。未选中的目标圆周无需满足额外条件。

因此，对全集森林 $F$，取窗口编号集合 $I_i=\{i,\ldots,2i\}$ 上的诱导偏序 $F_i$。删去中间祖先后，保留顶点接到最近保留祖先；不存在保留祖先则为根。原坏性等价于所有 $k\le i<j\le\lfloor n/2\rfloor$ 均有 $F_i\not\preceq F_j$。**不是保最近公共祖先的嵌入**，也不是在原森林中逐边保持的子图嵌入；数字编号仅决定窗口，不作为嵌入时必须保持的标号。

## 3. 匹配下界：十九圆的单一全局构造

父映射以 0 为无父，按编号 1 至 19 排列如下：

```
0,3,4,0,10,9,8,0,4,4,0,0,8,0,0,0,0,0,0
```

圆 4 直接包含 3、9、10；3 包含 2、9 包含 6、10 包含 5。圆 8 包含 7、13。其余 1、11、12、14、15、16、17、18、19 为孤立根。其窗口为：

| i | F_i |
|---|---|
| 2 | P_3 |
| 3 | S_4 |
| 4 | S_3+S_2 |
| 5 | 3 S_2 |
| 6 | 2 S_2+3 S_1 |
| 7 | S_3+5 S_1 |
| 8 | S_2+7 S_1 |
| 9 | 10 S_1 |

三链不能嵌入任何后续高度至多 2 的森林。后面的森林都是星的并；一个非平凡源星的根必须映到非平凡目标星的根，所需叶子数不能增加不足，不同非平凡源星必须映到不同目标星。$S_4$ 要求一个有三个叶子的星，后续无此类星；$S_3+S_2$ 要求同时存在两个非平凡星且一个至少三节点，后续均不满足；$3S_2$ 要求至少三个非平凡星；$2S_2+3S_1$ 要求至少两个；$S_3+5S_1$ 要求至少一个三节点星；$S_2+7S_1$ 要求至少一个可比对。故全部 28 个早晚窗口对均不能嵌入。得到 $B_2\ge19$。

实际有理圆证书也已生成。对任何父映射，将根依次置于 $(4j,0)$、半径 1。父圆中心 $(x,0)$、半径 $r$ 且有 $d$ 个孩子时，第 $j$ 个孩子 ($1\le j\le d$) 中心为

$(x+r(2j-d-1)/(2(d+1)),0),$

半径为 $r/(4(d+1))$。孩子位于父圆内部，兄弟之间中心距离至少 $r/(d+1)$，大于两者半径之和 $r/(2(d+1))$。父映射正好对应圆周包含偏序。附录程序生成见证的有理坐标并以精确分数验证。

## 4. 全称上界：完整有限归约

若存在 20 圆坏序列，则存在九个节点数依次为 3、4、…、11 的无序森林构成诱导嵌入坏序列。忽略窗口重叠只会放宽条件。因此只需排除这一有限的抽象坏序列问题。

### 4.1 首项的四类结构

三节点森林只有四种。避开首项后的候选分别具有如下必要且充分的结构：

- 避开三链：高度至多 2，故为星形树的并。
- 避开三叉：没有两个不可比的后代属于同一祖先，故为链的并。
- 避开二链加孤点：每个非叶节点都与所有顶点可比（反之，若非叶节点与某顶点不可比，则选其一个孩子，得到所禁的三个点）。故是单条主链接一个叶簇，或完全反链；节点数为 $n$ 时恰 $n$ 种。主链这里计非叶节点数，可以为 0，叶簇至少一个点。
- 避开三反链：宽度至多 2；宽度等于叶数（每个顶点有后代叶，不可比顶点的后代叶不相交），故只有一个链或两条链可有一段公共主链。后一类由 $s\ge0$ 与 $1\le a\le b$ 表示，$s+a+b=n$，$s=0$ 表示两条独立链。

这给出很小的候选域：前两类是整数分拆，第三类有 $n$ 种，第四类有 $1+\sum_{m=2}^{n}\lfloor m/2\rfloor$ 种。

### 4.2 独立的全森林生成与嵌入判定

使用排序括号串作为规范表示：一棵树的串为左括号、按字典序排列的孩子树串拼接、右括号；森林是按字典序排列的根树串拼接。空串表示空森林。

从全部 $(n-1)$ 节点森林出发，添加一个独立根，或在任一已有节点下添加一个叶子，再规范化去重。由于每个非空森林存在叶子，删除它得到一个较小森林，故生成法完整。

嵌入判定：直接解析目标森林的父映射，列出祖先链；对目标每个大小等于源的顶点子集，将每个保留点的父节点设为其最近的保留祖先（若无则为根），检查所得规范串是否等于源。由引理 1 与诱导偏序定义，这是充要判定。四类候选域还对全部生成森林的三点诱导子集进行交叉检查。

实测 0 至 11 节点森林数：

```
1,1,2,4,9,20,48,115,286,719,1842,4766
```

### 4.3 坏前缀完整递推

令 $\mathcal F_m$ 为所有 $m$ 节点无标号森林，固定三节点首项 $A$。令 $\mathcal P_3(A)=\{(A)\}$，并取

$\mathcal P_{m+1}(A)=\{(Q,G):Q\in\mathcal P_m(A),\ G\in\mathcal F_{m+1},\ \forall H\in Q\;H\not\preceq G\}.$

每个坏序列的删末前缀仍坏；反之，只有通过所有早晚检查的末项才进入递推。故按 $m$ 归纳，该递推不重不漏。可以事先用四类结构排除接纳首项的森林，等价于递推中的首项检查。程序实际得到：

| 首项 |3|4|5|6|7|8|9|10|11|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|三链|1|5|19|52|82|76|31|4|0|
|三叉|1|5|23|92|198|198|88|12|0|
|二链加孤点|1|4|12|18|8|0|0|0|0|
|三反链|1|5|20|55|83|73|30|4|0|

最后一列均为 0，因此不存在 20 圆坏序列。与第 3 节合并，得 $B_2=19$, $T_2=20$。本上界是证明穷尽性的有限计算，不是有限随机测试，也不要求列举所有 20 节点带编号森林。

## 5. 无标号极值窗口序列唯一

在放宽问题中，最后大小为 10 的抽象坏前缀共有 $4+12+0+4=20$ 条。它们的规范括号串按程序固定顺序全部保存在 JSON 的 `abstract_maxima` 字段。按其中从 1 开始编号，第 3 节的见证对应第 4 条。

实际的窗口必须来自同一个带编号森林。相邻窗口 $I_i=[i,2i]$ 和 $I_{i+1}=[i+1,2i+2]$ 的公共集合是 $[i+1,2i]$。其诱导祖先偏序必须完全相等（不是只要求无标号同构）。下面恢复这一必要条件。

### 5.1 全部相邻转移的独立穷尽构造

带编号森林用父数组表示（-1 表示无父）；窗口内部编号按原编号递增重编号为 0 起始。对每一抽象首窗口，枚举其 3 个顶点的所有编号排列并去重，得到全部实际首窗口。

若当前带编号窗口为 $p$，则先删除最小编号（取公共部分的诱导偏序），再添加两个新编号。添加一个新顶点的所有可能方式有如下精确描述：选其父节点 $u$（可为虚根），选 $u$ 原来所有直接孩子的任意子集，使该子集改为新顶点的孩子，其他关系不变。若父为虚根，该子集为原森林根的子集。必要性：从任意较大森林删除新顶点时，它的孩子都会提升至其父；逆向过程恰是此操作。充分性：每种操作给出一个森林，删除新顶点恢复原森林。因此添加两点即可穷尽所有带编号的下一窗口，且没有遗漏原编号的任意排列。中间只保留其形状为目标形状某个删一顶点的诱导形状的状态，是安全的必要条件过滤。最终要求新窗口规范形状等于指定目标。

### 5.2 计数动态规划

令 $c_i(p)$ 为从指定抽象类型序列开始的、截至第 $i$ 个窗口的带编号局部一致路径数，其中最后窗口为 $p$。首层每个不同编号排列的父数组计 1；后续令

$c_{i+1}(q)=\sum_{p\,\to\,q}c_i(p).$

转移条件正是 5.1 的重叠一致性及下一形状。归纳可知，表中路径计数为全部局部一致带编号窗口系统数量（可能存在更远窗口间的全局障碍，因此正数仍需构造证明）。不同前缀可合并到同一末窗口但计数相加，故不丢失路径，也不会重复计数。

下表为 20 条抽象类型的各窗口前缀计数；列标为全局窗口起点 $i$。

|编号|2|3|4|5|6|7|8|9|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|1|6|6|42|24|288|288|96|0|
|2|6|6|42|24|168|0|0|0|
|3|6|6|42|96|0|0|0|0|
|4|6|6|42|96|96|192|1488|240|
|5|3|24|48|0|0|0|0|0|
|6|3|24|48|0|0|0|0|0|
|7|3|24|48|96|0|0|0|0|
|8|3|24|48|96|96|0|0|0|
|9|3|24|24|0|0|0|0|0|
|10|3|24|24|0|0|0|0|0|
|11|3|1|18|48|0|0|0|0|
|12|3|1|18|48|0|0|0|0|
|13|3|1|24|192|1920|23040|0|0|
|14|3|1|24|192|576|0|0|0|
|15|3|1|24|144|2880|0|0|0|
|16|3|1|24|144|0|0|0|0|
|17|1|2|4|48|528|576|0|0|
|18|1|2|4|48|144|4320|0|0|
|19|1|2|4|0|0|0|0|0|
|20|1|2|4|0|0|0|0|0|

所以只有第 4 条可能实现。它已由第 3 节见证实现，因而无标号极值窗口形状序列唯一。其他 19 条均被局部条件排除，不依赖任意局部窗口系统是否能全局拼合的一般命题。

## 6. 恰有 240 个实际带编号极值窗口系统

第 4 条的局部一致路径恰有 240 条，但必须再证明它们都可以来自同一个全局森林。程序枚举这 240 条完整路径，分别构造全局见证如下。

只需在全局顶点 2,…,18 上实现全部窗口；1、19 可以另加为孤立根。将每个窗口指定的祖先关系放入正约束 $P$，窗口内所有非祖先关系放入负约束 $N$。按以下方法完成：

1. 对 $P$ 取传递闭包。若出现自环或违反任何负约束，则当前分支失败。
2. 若某个点存在两个在当前闭包中不可比的祖先 $a,b$，那么任何森林完成都必须让二者可比。因此分别尝试 $a$ 祖先于 $b$ 或反向，重新执行第 1 步；排除违反约束的方向。
3. 若无此类冲突，则闭包已经是一个有限严格偏序，且每个点的祖先集合为链。取其最近祖先为父即可得到森林；无祖先的点为根。

每次分支都增加一个原来未决定的有序对，所以完成过程终止；正、负约束检测及分支规则都必要。对于本定理的充分性，甚至不需要假定该完成算法对任何输入都成功：实际输出的每个见证都另外逐点核对无环、每个窗口精确带编号父数组、所有 28 个非嵌入对及有理圆坐标的不相交关系。

**实际结果：** 全部 240 个局部一致路径均产生一个全局见证。JSON 的 `labeled_window_witnesses` 字段保存每条路径的 8 个局部父数组及对应的全局 19 点父数组，全部去重确认。故 240 既是全称上界，又有匹配的全部见证。请注意这不等于完整带编号 19 点森林数：编号 1、19 永不参与窗口，窗口从不同时包含的其他编号之间也可能存在未约束关系。

## 7. Circle(1) 的求值

讲义式 (20.353) 给出 1，与定义 20.17 冲突。实际上 $B_1=5$, $T_1=6$。取 5 圆，使 1 包含 2，且 3、4、5 与前两圆外部互不相交。第一个窗口为二链，第二个为三反链，故 5 圆可坏。反之 6 圆时若第一窗口是二链，则第二、三窗口为了避开它都必须为反链，三反链必嵌入四反链；若第一窗口是二反链，则第二、三窗口都必须为链，三链必嵌入四链。矛盾。

## 附录：可复算程序

将下面的代码保存为独立的 Python 3.10+ 文件，不加 `-O` 运行。只需标准库，无需下载数据。程序只展开证明所需的有限证书，不展开超大整数。

```python
from functools import lru_cache
from itertools import combinations, permutations
from collections import Counter
from fractions import Fraction
import json
from pathlib import Path
HERE=Path(__file__).resolve().parent

def canon_parent(parent):
    """Canonical parenthesis forest string; -1 denotes no parent."""
    n=len(parent); children=[[] for _ in range(n+1)]
    for i,p in enumerate(parent): children[p if p>=0 else n].append(i)
    def tree(v): return '('+''.join(sorted(tree(c) for c in children[v]))+')'
    return ''.join(sorted(tree(r) for r in children[n]))

@lru_cache(None)
def parent_of(s):
    p=[]; stack=[]
    for a in s:
        if a=='(': p.append(stack[-1] if stack else -1); stack.append(len(p)-1)
        else: stack.pop()
    assert not stack
    return tuple(p)

@lru_cache(None)
def forests(n):
    # Every nonempty forest has a leaf. Inserting one leaf generates ALL types.
    if n==0: return ('',)
    ans=set()
    for s in forests(n-1):
        p=parent_of(s)
        for i in range(-1,n-1): ans.add(canon_parent(p+(i,)))
    return tuple(sorted(ans))

@lru_cache(None)
def ancestors(p):
    out=[]
    for v in range(len(p)):
        a=[]; u=p[v]
        while u>=0:
            assert u not in a and u!=v
            a.append(u); u=p[u]
        out.append(tuple(a))
    return tuple(out)

def induced(p,vertices):
    # Direct ancestral-order restriction, not iterative node deletion.
    idx={v:i for i,v in enumerate(vertices)}
    aa=ancestors(p)
    return canon_parent(tuple(next((idx[a] for a in aa[v] if a in idx),-1) for v in vertices))

@lru_cache(None)
def subtypes(s,k):
    p=parent_of(s)
    return frozenset(induced(p,c) for c in combinations(range(len(p)),k))

def emb(a,b): return a in subtypes(b,len(a)//2)

FIRST={'chain':'((()))','fork':'(()())','edge+isolated':'(())()','antichain':'()()()'}

def kind_avoids(s,kind):
    p=parent_of(s); aa=ancestors(p); nonleaf=set(p)-{-1}
    if kind=='chain':return all(len(a)<=1 for a in aa)
    if kind=='fork':return all(p.count(i)<=1 for i in range(len(p)))
    if kind=='antichain':return len(p)-len(nonleaf)<=2
    if kind=='edge+isolated':
        return all(i==j or i in aa[j] or j in aa[i] for i in nonleaf for j in range(len(p)))
    raise AssertionError(kind)

def search():
    counts=[len(forests(n)) for n in range(12)]
    assert counts==[1,1,2,4,9,20,48,115,286,719,1842,4766]
    assert set(FIRST.values())==set(forests(3))
    print('Forest counts:',counts)
    rows={}; maxima=[]
    for kind,a in FIRST.items():
        domains={n:[s for s in forests(n) if kind_avoids(s,kind)] for n in range(4,12)}
        # Check all four hereditary classifications against all induced triples.
        assert all(kind_avoids(s,kind)==(not emb(a,s)) for n in range(4,12) for s in forests(n))
        current=[(a,)]; sizes=[1]; end=[]
        for n in range(4,12):
            current=[q+(s,) for q in current for s in domains[n] if all(not emb(b,s) for b in q)]
            sizes.append(len(current))
            if n==10: end=current[:]
        assert not current
        maxima.extend(end)
        rows[kind]={'counts':sizes,'domains':[len(domains[n]) for n in range(4,12)]}
        print(kind, rows[kind])
    assert len(maxima)==20
    print('All relaxed extremal sequences:',len(maxima))
    for i,q in enumerate(maxima,1):print(i,' '.join(q))
    return rows,maxima

P=(0,3,4,0,10,9,8,0,4,4,0,0,8,0,0,0,0,0,0)
p=tuple(x-1 for x in P)
def windows(p):return tuple(induced(p,tuple(range(i-1,2*i))) for i in range(2,10))

def verify_witness(p):
    assert len(p)==19
    ancestors(p)
    q=windows(p)
    assert [len(s)//2 for s in q]==list(range(3,11))
    assert all(not emb(a,b) for a,b in combinations(q,2))
    return q

def restrict(p,vs):
    aa=ancestors(p); idx={v:i for i,v in enumerate(vs)}
    return tuple(next((idx[a] for a in aa[v] if a in idx),-1) for v in vs)

def extend(p):
    n=len(p)
    for par in range(-1,n):
        kids=[i for i,x in enumerate(p) if x==par]
        for bits in range(1<<len(kids)):
            q=list(p)+[par]
            for j,k in enumerate(kids):
                if bits>>j&1:q[k]=n
            yield tuple(q)

@lru_cache(None)
def next_windows(p,target):
    overlap=restrict(p,tuple(range(1,len(p))))
    if canon_parent(overlap) not in subtypes(target,len(overlap)):return ()
    mid=subtypes(target,len(overlap)+1)
    out=[]
    for q in extend(overlap):
        if canon_parent(q) not in mid:continue
        for r in extend(q):
            if canon_parent(r)==target:out.append(r)
    assert len(set(out))==len(out)
    return tuple(out)

def initial(s):
    p=parent_of(s);n=len(p)
    out=set()
    for perm in permutations(range(n)):
        q=[-1]*n
        for j,x in enumerate(p):q[perm[j]]=perm[x] if x>=0 else -1
        out.add(tuple(q))
    return sorted(out)

# Completion of positive and negative comparisons on all active/forgotten labels.
# Index labels 2..2i by 0..2i-2.  p(v) = closest ancestor.
def add_constraints(pos,neg,w,i):
    offset=i-2;n=2*i-1
    p=list(pos)+[0]*(n-len(pos));m=list(neg)+[0]*(n-len(neg))
    aa=ancestors(w)
    mask=((1<<len(w))-1)<<offset
    for v,a in enumerate(aa):
        vv=v+offset;yes=sum(1<<(x+offset) for x in a)
        p[vv]|=yes;m[vv]|=mask^yes
    return tuple(p),tuple(m)

@lru_cache(None)
def complete(pos,neg):
    n=len(pos);a=list(pos)
    # least transitive extension of required ancestor relation
    for k in range(n):
        for v in range(n):
            if a[v]>>k&1:a[v]|=a[k]
    if any((a[v] & (neg[v]|(1<<v))) for v in range(n)):return None
    # all ancestors of each v must form a chain; branch if an orientation not forced.
    for v in range(n):
        aa=[i for i in range(n) if a[v]>>i&1]
        for x,y in combinations(aa,2):
            if (a[x]>>y&1) or (a[y]>>x&1):continue
            for child,par in ((x,y),(y,x)):
                if neg[child]>>par&1:continue
                b=a[:];b[child]|=1<<par
                r=complete(tuple(b),neg)
                if r is not None:return r
            return None
    return tuple(max((i for i in range(n) if a[v]>>i&1),key=lambda i:a[i].bit_count(),default=-1) for v in range(n))

def circle_coordinates(p):
    """Realize any labeled forest by strictly nested/disjoint rational circles."""
    n=len(p);coords=[None]*n
    def place(v,x,r):
        coords[v]=(x,r)
        kids=[i for i,a in enumerate(p) if a==v];d=len(kids)
        for j,u in enumerate(kids,1):
            place(u,x+r*Fraction(2*j-d-1,2*(d+1)),r/Fraction(4*(d+1)))
    for j,v in enumerate(i for i,a in enumerate(p) if a==-1):
        place(v,Fraction(4*j),Fraction(1))
    aa=ancestors(p)
    for i,j in combinations(range(n),2):
        x,r=coords[i]; y,s=coords[j];dist=abs(x-y)
        if i in aa[j]: assert dist+s<r
        elif j in aa[i]: assert dist+r<s
        else: assert dist>r+s
    return [{'label':i+1,'x':str(x),'y':'0','radius':str(r)} for i,(x,r) in enumerate(coords)]

def classify_overlap(maxima):
    table=[]
    for seq in maxima:
        cur={p:1 for p in initial(seq[0])}
        counts=[sum(cur.values())];states=[len(cur)]
        for target in seq[1:]:
            nxt=Counter()
            for p,c in cur.items():
                for w in next_windows(p,target): nxt[w]+=c
            cur=nxt;counts.append(sum(cur.values()));states.append(len(cur))
        table.append({'compatible_paths':counts,'current_states':states})
    for i,row in enumerate(table,1): print('Overlap',i,row['compatible_paths'], 'states',row['current_states'])
    viable=[i for i,row in enumerate(table) if row['compatible_paths'][-1]]
    assert viable==[3]
    seq=maxima[viable[0]]
    certs=[]
    def visit(path,pos,neg):
        i=len(path)+1
        if i==9:
            g=complete(pos,neg)
            assert g is not None, 'a locally consistent path has no global witness'
            full=(-1,)+tuple(x+1 if x>=0 else -1 for x in g)+(-1,)
            # Verify every exact labeled window independently from the completion.
            assert all(restrict(full,tuple(range(j-1,2*j)))==w for j,w in enumerate(path,2))
            assert verify_witness(full)==seq
            circle_coordinates(full)
            certs.append({'window_parents_zero_based':path,'global_parent_1based':[x+1 for x in full]})
            return
        for w in next_windows(path[-1],seq[i-1]):
            p,m=add_constraints(pos,neg,w,i+1)
            visit(path+(w,),p,m)
    for w in initial(seq[0]):
        p,m=add_constraints((),(),w,2)
        visit((w,),p,m)
    assert len(certs)==table[viable[0]]['compatible_paths'][-1]==240
    assert len({tuple(c['window_parents_zero_based']) for c in certs})==240
    print('Overlap classification: exactly 1 of 20 abstract types is realizable.')
    print('All 240 locally consistent labeled window systems have checked global forest witnesses.')
    return table,certs

if __name__=='__main__':
    q=verify_witness(p)
    print('Round 1 witness:',q,'all 28 pairs PASS')
    rows,maxima=search()
    assert q in maxima
    overlap,certs=classify_overlap(maxima)
    (HERE/'circle2_R2_certificates.json').write_text(json.dumps({'upper':rows,'abstract_maxima':maxima,'overlap':overlap,'witness_parent_1based':P,'witness_windows':q,'witness_rational_circles':circle_coordinates(p),'labeled_window_witnesses':certs},indent=2),encoding='utf-8')
    print('Rational-circle geometry checked for the original witness and all 240 global witnesses.')
    print('PASS: B_2=19; T_2=20; unique extremal window shape sequence; 240 labeled window systems')
```
