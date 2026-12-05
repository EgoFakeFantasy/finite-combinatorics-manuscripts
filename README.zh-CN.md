# 有限组合与大数

[English README](README.md)

这里收录十篇由中文原稿整理的英文数学稿件，讨论极值序列、有限组合问题中的大数界，以及相邻燃烧数之间的间隙。点击篇名即可阅读英文 PDF。每行还列出对应的中文原稿、LaTeX 源文件和复算程序。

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

两篇整除问题采用不同的种子约定。第 04 篇要求所有元素构成整除反链。第 09 篇将限制施加于大于 5 的元素，因此 1 至 5 可以全部加入。想先读一篇可以手算复核的证明，可以从第 03 篇的双标号树分类入手。

## 阅读与复算

九个 Python 程序只使用标准库，本次整理时均已重新运行。程序负责枚举有限分类或核对构造中的有限步骤。任意阶段的推导和巨大数值的界写在各篇 PDF 正文中。第 03 篇直接由分类推导全部计数。

在仓库根目录使用 Python 3.10 或更高版本，保持断言开启，即可运行以下命令，分别复算圆周窗口分类和检查随仓库提供的四字母自动机证书。

```sh
python code/02-circle2.py
python code/07-sqar4.py --check-only
```

[code 目录](code/)中的 JSON 文件保存有限见证或分类记录。四字母程序不带参数运行时会重新生成证书。要导出整除反链的完整枚举记录，可运行 `python code/04-hash14.py --certificate code/hash14_R2_certificates.json`。

## 编译 PDF

十篇稿件共用[一份 LaTeX 样式](tex/notes.sty)。安装 Tectonic 后，在源文件目录运行以下命令即可单篇编译。

```sh
cd tex
tectonic -X compile --outdir ../papers 03-sgap2.tex
```

各篇所用的定义和文献出处都列在对应 PDF 中。[中文原稿目录](originals/)保留了来稿正文和原附程序。
