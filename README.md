# Finite combinatorics and large numbers

[中文说明](README.zh-CN.md)

Ten English research manuscripts on extremal sequences, large finite bounds, and the gap between consecutive fusible numbers. Each title opens the paper as a PDF. The original Chinese notes, editable LaTeX, and computational companions are linked alongside it.

| No. | English manuscript (PDF) | Main result | Supporting files |
| --- | --- | --- | --- |
| 01 | [Extremal bad sequences for FFF(4)](papers/01-fff4.pdf) | With exact sizes, $E(4)=16$ and 16 sequences attain it. Under an upper size limit, $A(4)\ge 3\cdot 2^{48}-8$. | [TeX](tex/01-fff4.tex) · [Chinese original](originals/01_FFF4.md) · [Python](code/01-fff4.py) |
| 02 | [Extremal windows for Circle(2)](papers/02-circle2.pdf) | The longest bad sequence has 19 circles. Length 20 forces a good pair. One unlabelled shape sequence gives 240 labelled window systems. | [TeX](tex/02-circle2.tex) · [Chinese original](originals/02_circle2.md) · [Python](code/02-circle2.py) |
| 03 | [Strong-gap embeddings on two labels](papers/03-sgap2.pdf) | $\operatorname{sgap}(2)=9$. Of the 134 nonempty bad sequences, two attain length 9 and 67 are maximal under extension. | [TeX](tex/03-sgap2.tex) · [Chinese original](originals/03_sgap2.md) |
| 04 | [The divisibility-antichain number #(14)](papers/04-hash14.pdf) | The exact maximum is 2,621,482 when the seeds and all later numbers form one divisibility antichain. | [TeX](tex/04-hash14.tex) · [Chinese original](originals/04_hash14.md) · [Python](code/04-hash14.py) |
| 05 | [Optimal degenerative cloning of circles](papers/05-rmdc3.pdf) | An exact recurrence for three concentric circles follows from an optimal schedule for every star forest. | [TeX](tex/05-rmdc3.tex) · [Chinese original](originals/05_rmdc3.md) · [Python](code/05-rmdc3.py) |
| 06 | [Seven-arrow bounds for B(11)](papers/06-b11.pdf) | $2\uparrow^7 5<B(11)<2\uparrow^7 7$ for sequences of real numbers in the unit interval. | [TeX](tex/06-b11.tex) · [Chinese original](originals/06_B11.md) · [Python](code/06-b11.py) |
| 07 | [Bad sequences of words over four letters](papers/07-sqar4.pdf) | Explicit two-sided bounds for $\operatorname{sqar}(4)$ from binary-word layers and finite automata. | [TeX](tex/07-sqar4.tex) · [Chinese original](originals/07_sqar4.md) · [Python](code/07-sqar4.py) |
| 08 | [Norm bounds for lattice paths from (2,2,2)](papers/08-w222.pdf) | The fifth binary logarithm of the maximum vertex count lies in $(520,521)$ for ℓ¹, $(190,198)$ for ℓ², and $(173,181)$ for both. | [TeX](tex/08-w222.tex) · [Chinese original](originals/08_W222.md) · [Python](code/08-w222.py) |
| 09 | [Bounds for the special-above-five function a(5)](papers/09-a5.pdf) | $2^{527\cdot2^F}<a(5)<2^{6602\cdot2^F}$ with $F=5\cdot2^{45}$. | [TeX](tex/09-a5.tex) · [Chinese original](originals/09_a5.md) · [Python](code/09-a5.py) |
| 10 | [The fusible gap above three](papers/10-fusible3.pdf) | Upper bounds for $1/m(3)$ from unrooted trees and a fixed ordinal recursion, alongside the published meek-number lower bound. | [TeX](tex/10-fusible3.tex) · [Chinese original](originals/10_fusible3.md) · [Python](code/10-fusible3.py) |

In the two divisibility papers the seed convention matters. In paper 04 all elements must form an antichain. In paper 09 the restrictions start above five, so the five smaller integers may all be included. For a short proof by hand, paper 03 gives the complete classification of the two-label case.

## Reading and reproducing the computations

The nine Python companions use the standard library. Their finite checks were rerun for this edition. The scripts enumerate the classifications or check the finite parts of the longer constructions. The arguments for arbitrary stages and the enormous bounds are in the PDFs. Paper 03 derives its counts directly from the case split.

From the repository root, with Python 3.10 or later and assertions enabled, the following commands reproduce the circle classification and check the stored four-letter automata certificate.

```sh
python code/02-circle2.py
python code/07-sqar4.py --check-only
```

The JSON files in [code/](code/) contain finite witnesses or classification records. Running the four-letter program without a flag also regenerates its certificate. For the full divisibility-antichain frontier, use `python code/04-hash14.py --certificate code/hash14_R2_certificates.json`.

## Building a PDF

All ten papers share [the LaTeX style](tex/notes.sty). With Tectonic installed, build an individual paper from its source directory.

```sh
cd tex
tectonic -X compile --outdir ../papers 03-sgap2.tex
```

The definitions and bibliographic references used by each paper appear in that PDF. The [Chinese originals](originals/) preserve the supplied text, including its program listings.
