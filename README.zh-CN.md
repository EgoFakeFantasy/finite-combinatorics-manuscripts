# 有限组合与大数

[English README](README.md)

[第四批（第 31–40 题）：十项精确结果、完整证明与复算程序](batch-04/)。第 41–50 题暂未有正式编号的定稿。

这里收录 30 篇有限组合与大数的英文稿件。点击篇名即可打开英文 PDF；每行还列出 LaTeX 源文件、中文原稿及对应的复算程序。

| 编号 | 英文论文 PDF | 主要结论 | 配套文件 |
| --- | --- | --- | --- |
| 01 | [FFF(4) 的极值坏序列](papers/01-fff4.pdf) | 精确尺寸下 $E(4)=16$，恰有 16 条极值序列。尺寸取上限时，$A(4)\ge 3\cdot2^{48}-8$。 | [TeX](tex/01-fff4.tex) · [中文原稿](originals/01_FFF4.md) · [Python](code/01-fff4.py) |
| 02 | [Circle(2) 的极值窗口](papers/02-circle2.pdf) | 最大坏长度为 19，最小强制长度为 20。极值窗口的无标号形状序列唯一，带编号的窗口系统有 240 种。 | [TeX](tex/02-circle2.tex) · [中文原稿](originals/02_circle2.md) · [Python](code/02-circle2.py) |
| 03 | [sgap(2) 与双标号强间隙嵌入](papers/03-sgap2.pdf) | $\operatorname{sgap}(2)=9$。134 条非空坏序列中，2 条达到长度 9，67 条不能继续延长。 | [TeX](tex/03-sgap2.tex) · [中文原稿](originals/03_sgap2.md) |
| 04 | [#(14) 与整除反链](papers/04-hash14.pdf) | 种子和后续各项共同构成整除反链时，最大基数恰为 2,621,482。 | [TeX](tex/04-hash14.tex) · [中文原稿](originals/04_hash14.md) · [Python](code/04-hash14.py) |
| 05 | [RMDC(3) 与圆周退化克隆的最优调度](papers/05-rmdc3.pdf) | 从任意星形森林的最优调度推出三个同心圆起点的精确递推值。 | [TeX](tex/05-rmdc3.tex) · [中文原稿](originals/05_rmdc3.md) · [Python](code/05-rmdc3.py) |
| 06 | [B(11) 的七箭头界](papers/06-b11.pdf) | 对单位区间内的实数序列，$2\uparrow^7 5<B(11)<2\uparrow^7 7$。 | [TeX](tex/06-b11.tex) · [中文原稿](originals/06_B11.md) · [Python](code/06-b11.py) |
| 07 | [sqar(4) 与四字母表上的坏词列](papers/07-sqar4.pdf) | 用二元词计数层构造下界，用有限自动机和剩余类型递推给出上界。 | [TeX](tex/07-sqar4.tex) · [中文原稿](originals/07_sqar4.md) · [Python](code/07-sqar4.py) |
| 08 | [W(2,2,2) 在三种范数条件下的界](papers/08-w222.pdf) | 最大顶点数的五重二进对数分别落在 $(520,521)$（ℓ¹）、$(190,198)$（ℓ²）和 $(173,181)$（两条件同时成立）。 | [TeX](tex/08-w222.tex) · [中文原稿](originals/08_W222.md) · [Python](code/08-w222.py) |
| 09 | [a(5) 与只约束大于 5 各项的整除问题](papers/09-a5.pdf) | $2^{527\cdot2^F}<a(5)<2^{6602\cdot2^F}$，其中 $F=5\cdot2^{45}$。 | [TeX](tex/09-a5.tex) · [中文原稿](originals/09_a5.md) · [Python](code/09-a5.py) |
| 10 | [3 之后的燃烧数间隙](papers/10-fusible3.pdf) | 用无根树函数和固定序数递推分别控制 $1/m(3)$ 的上界，并与文献中 meek 燃烧数给出的下界比较。 | [TeX](tex/10-fusible3.tex) · [中文原稿](originals/10_fusible3.md) · [Python](code/10-fusible3.py) |
| 11 | [二色图的 Paris–Harrington 数](papers/11-d22.pdf) | **双侧界。** $58\le D_{22}(1,2)\le255$，等价于 $60\le R(4)\le257$。 | [TeX](tex/11-d22.tex) · [中文原稿](originals/11-d22.md) · [复算](code/11-d22/) |
| 12 | [Friedman 五维向量的约化步数](papers/12-vector5.pdf) | **精确递推。** $N=n(2,0,0,0,0)$ 的最小超越塔高恰为 $2X+7$，$X$ 由种子递推确定。 | [TeX](tex/12-vector5.tex) · [中文原稿](originals/12-vector5.md) · [复算](code/12-vector5/) |
| 13 | [回归 Ramsey 数的双行容量界](papers/13-km2.pdf) | **双侧界。** $327677\le\mathrm{KM}_2(6)\le1{,}529{,}008{,}095{,}229$。 | [TeX](tex/13-km2.tex) · [中文原稿](originals/13-km2.md) · [复算](code/13-km2/) |
| 14 | [两个变量的单项式理想坏序列](papers/14-im7.pdf) | **双侧界。** 非零理想版本满足 $t_*-7\le\mathrm{IM}(7)\le U_{1,2}(12)-7$。36 个条带阶段给出 $t_*$，上界递推使用 $2x^3+4x^2+x+1$。 | [TeX](tex/14-im7.tex) · [中文原稿](originals/14-im7.md) · [复算](code/14-im7/) |
| 15 | [无序回归 Ramsey 端点与极值投影](papers/15-ukm5.pdf) | **精确端点。** $\mathrm{uKM}(5)=14$。四点投影恰有 42 种，均可扩张；带标号极值着色至少有 3,386,880 个。 | [TeX](tex/15-ukm5.tex) · [中文原稿](originals/15-ukm5.md) · [复算](code/15-ukm5/) |
| 16 | [有限鸽巢密度及其极值划分](papers/16-php33.pdf) | **精确递推。** $\mathrm{PHP}(3,3)=P_3(3)$。恒等参数下，最大坏区间的划分在颜色重命名意义下唯一。 | [TeX](tex/16-php33.tex) · [中文原稿](originals/16-php33.md) · [复算](code/16-php33/) |
| 17 | [弱递增子序列的强制端点](papers/17-isp15.pdf) | **精确值。** 严格回归、子序列非减的讲义版本满足 $\mathrm{ISP}(1,5)=341$，最大坏区间上恰有 8 个极值函数。 | [TeX](tex/17-isp15.tex) · [中文原稿](originals/17-isp15.md) · [复算](code/17-isp15/) |
| 18 | [三个同色的极大真因子](papers/18-mf233.pdf) | **精确值。** 讲义定义下 $\mathrm{MF2}(3,3)=3127$；325 个三进制色值覆盖三个中间层。 | [TeX](tex/18-mf233.tex) · [中文原稿](originals/18-mf233.md) · [复算](code/18-mf233/) |
| 19 | [第五棵前序树的顶点数](papers/19-t5.pdf) | **精确复合式。** 顶点数为 $G^{\circ X}(X+1)-1$，严格介于高度 $X+5$ 与 $X+6$ 的二进制指数塔之间。 | [TeX](tex/19-t5.tex) · [中文原稿](originals/19-t5.md) · [复算](code/19-t5/) |
| 20 | [指定表示次数的平面代数集下降链](papers/20-l22.pdf) | **精确值。** 最大链长在 $\mathbb F_2$ 上为 1，在 $\mathbb F_3,\mathbb F_4$ 上为 2，在至少五元的域上为 3。$\mathbb F_5$ 上有 114,000 条三项链。 | [TeX](tex/20-l22.tex) · [中文原稿](originals/20-l22.md) · [复算](code/20-l22/) |
| 21 | [坐标有界的相邻 Ramsey 数](papers/21-ar2.pdf) | **双侧界。** 坐标有界、取最小强制端点时，$F_S(S)\le\mathrm{AR}_2(2)\le B(2,\{(1,1),(1,1)\})+1$。 | [TeX](tex/21-ar2.tex) · [中文原稿](originals/21-ar2.md) · [复算](code/21-ar2/) |
| 22 | [交集包含数](papers/22-rng2.pdf) | **双侧界。** $264\le\mathrm{RNG}(2)\le R^3_{\rm reg}(6)-1$。下界反例有 263 个正顶点。 | [TeX](tex/22-rng2.tex) · [中文原稿](originals/22-rng2.md) · [复算](code/22-rng2/) |
| 23 | [正弦原理的行着色界](papers/23-sp24.pdf) | **双侧界。** $\ell_9\le\mathrm{SP}(2,4)\le H^{\circ6}(192153584101141149)$，其中 $H(t)=t+1+2\cdot4^t$。 | [TeX](tex/23-sp24.tex) · [中文原稿](originals/23-sp24.md) · [复算](code/23-sp24/) |
| 24 | [两种节点计数下的二叉梳树](papers/24-btree.pdf) | **下界。** 内部节点预算 3 给出坏长度至少 $2^{65537}-5$；全部节点预算 9 给出至少 71,126。 | [TeX](tex/24-btree.tex) · [中文原稿](originals/24-btree.md) · [复算](code/24-btree/) |
| 25 | [Mahler 范数下降的精确递推](papers/25-cwfm8.pdf) | **精确递推。** $\mathrm{CWFM}(8)=D_{10}(1023)-9$，取从零计的最大下标。 | [TeX](tex/25-cwfm8.tex) · [中文原稿](originals/25-cwfm8.md) · [复算](code/25-cwfm8/) |
| 26 | [弱间隙字嵌入的构造下界](papers/26-wps92.pdf) | **下界。** 严格权重预算下，用正字母的四层构造得 $\mathrm{WPS}(9,2)\ge2i_2+7$。 | [TeX](tex/26-wps92.tex) · [中文原稿](originals/26-wps92.md) · [复算](code/26-wps92/) |
| 27 | [前缀闭稠密数的塔下界](papers/27-s2-1-16.pdf) | **严格下界。** $S_2(1,16)>25+E^{\circ9}(2^{70})$，其中 $E(x)=2^x$。 | [TeX](tex/27-s2-1-16.tex) · [中文原稿](originals/27-s2-1-16.md) · [复算](code/27-s2-1-16/) |
| 28 | [从四开始的夹逼 Goodstein 下降](papers/28-gsw4.pdf) | **精确归约与递推。** 首步后恰为从基 3 的 $3^{27}-1$ 开始的经典遗传 Goodstein 下降。另有长度下界 $F_{K-1}(K)-2$。 | [TeX](tex/28-gsw4.tex) · [中文原稿](originals/28-gsw4.md) · [复算](code/28-gsw4/) |
| 29 | [二叉树内部截断的层计数障碍](papers/29-ifte1-2-5.pdf) | **下界。** 存在坏的五色满二叉树，高度至少为 $2\uparrow\uparrow(2^U+1)$，其中 $U=520+2^{520}$。 | [TeX](tex/29-ifte1-2-5.tex) · [中文原稿](originals/29-ifte1-2-5.md) · [复算](code/29-ifte1-2-5/) |
| 30 | [向外线段嵌入数](papers/30-lf1.pdf) | **精确值。** 对定义完整的倍增窗口，$\mathrm{LF}(1)=12$。11 条线段的坐标反例达到坏长度。 | [TeX](tex/30-lf1.tex) · [中文原稿](originals/30-lf1.md) · [复算](code/30-lf1/) |

两篇整除问题采用不同的种子约定。第 04 篇要求所有元素构成整除反链。第 09 篇将限制施加于大于 5 的元素，因此 1 至 5 可以全部加入。想先读一篇可以手算复核的证明，可以从第 03 篇的双标号树分类入手。

第 11–30 篇中，五篇给出明确的精确值，五篇给出精确递推或归约，十篇给出可证明的界。各篇分别说明端点口径，极值对象的个数下界与强制端点的精确值分开标注。这些逐题结果的历史优先权尚未确认。

## 阅读与复算

第 01–10 篇有九个标准库 Python 程序。第 11–30 篇每篇各有一个标准库 Python 核查程序，第 20 篇还提供一个 C++17 完整枚举程序。程序负责枚举有限分类或核对构造中的有限步骤。任意阶段的推导和巨大数值的界写在各篇 PDF 正文中。第 03 篇直接由分类推导全部计数。

在仓库根目录使用 Python 3.10 或更高版本，保持断言开启，即可运行以下命令，分别复算圆周窗口分类和检查随仓库提供的四字母自动机证书。

```sh
python code/02-circle2.py
python code/07-sqar4.py --check-only
```

[code 目录](code/)中的 JSON 文件保存有限见证或分类记录。四字母程序不带参数运行时会重新生成证书。要导出整除反链的完整枚举记录，可运行 `python code/04-hash14.py --certificate code/hash14_R2_certificates.json`。

各篇复算均须开启断言。以下命令分别穷举第 22 篇的三元组和第 20 篇在五元域上的代数集链。C++ 命令使用 C++17 编译器，生成的可执行文件位于当前目录。

```sh
python code/22-rng2/verify.py
c++ -std=c++17 -O2 code/20-l22/verify_F5.cpp -o verify-f5
./verify-f5
```

## 编译 PDF

三十篇稿件共用[一份 LaTeX 样式](tex/notes.sty)。安装 Tectonic 后，在源文件目录运行以下命令即可单篇编译。

```sh
cd tex
tectonic -X compile --outdir ../papers 03-sgap2.tex
```

各篇所用的定义和文献出处都列在对应 PDF 中。[中文原稿目录](originals/)收录第 11–30 篇经勘订的数学正文，定义口径与文献出处亦列在英文 PDF 中。
