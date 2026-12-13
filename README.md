# The maximum pentahex fence encloses 597 hexagons

**Computer-assisted research preprint · v0.1 · 2026-12-13**

[Read the paper (PDF)](paper.pdf) · [LaTeX](paper.tex) · [中文证明：上界 598](proof-zh/sector_proof_zh.md) · [中文证明：排除 598](proof-zh/exclude598_zh.md) · [Prior work](PRIOR-WORK.md) · [Citation](CITATION.cff)

## Theorem

Use each of the **22 free pentahexes** once on the regular hexagonal tiling. Rotations and reflections are allowed, the pieces must be pairwise disjoint, and their union must be edge-connected. The largest attainable **single bounded connected region of empty cells contains exactly 597 unit hexagons**. Separate holes are not added together.

![A 597-cell hole surrounded by 22 distinct colored pentahexes](figures/layout597.svg)

## Proof in brief

- **597 is attained.** The listed [placement coordinates](layout597.json) use all 22 distinct pieces without overlap. A six-neighbor flood fill finds one bounded empty component, of size 597.
- **At most 598 interior lattice points.** Replace the occupied center cycle by a polygon between contact midpoints. Pick's theorem, a six-sector area-loss inequality, and finite integer dynamic programming give a bound on its interior lattice points. The only case that might have 598 has maximal total chord length 178, total sector load 36, all normal contacts, and a net turn count of 6 modulo 12.
- **At most 597 empty cells.** The remaining case forces the path through a specific U-shaped pentahex, and its fifth occupied cell lies strictly inside the center cycle. At least one of the interior lattice points is occupied, so 598 interior points do not yield 598 empty cells.

This resolves the pentahex-fence instance explicitly listed as open in [Langlois-Rémillard et al., *Optimal Polyomino Fences*, §8](https://arxiv.org/html/2611.16883v1#S8). It does not address the separate heptiamond instance. We did not find a prior exact determination in the sources checked; this is not a proof of priority.

## 中文摘要

**五连六边形最大围栏的精确值是 597 格。**在正六边形网格上，22 种自由五连六边形各用一次，允许旋转、翻转，拼块互不重叠且合起来按边连通。所计面积是最大的单个连通空区，不是所有孔洞的面积之和。已有 597 格的明确坐标；上界证明先用六扇区的面积损失、奇偶约束和整数动态规划把格点数压到 598，再证明临界情形中 U 形块必有一格占据围栏内部，故空格最多 597。

**Keywords / 关键词:** maximum pentahex fence, polyhex fence, 22 free pentahexes, hexagonal tiling, largest enclosed region, 597 hexagons, Pick's theorem, computer-assisted proof; 五连六边形围栏、最大空腔、蜂窝格、组合几何。

## Reproduce the finite checks

Python 3 standard library only. Keep assertions enabled (do not use `-O`).

```sh
python3 -B verify597.py
python3 -B sector_ub.py --json > regenerated-sector.json
python3 -B exclude598.py --json > regenerated-exclusion.json
cmp regenerated-sector.json sector_dp.json
cmp regenerated-exclusion.json exclude598.json
```

The scripts check the explicit placement, the finite upper-bound table, and the final forced-piece options. The mathematical reduction and the inside-versus-outside argument are given in the paper. The two tables and the witness are intentionally usable without a solver or network connection. `midpoint_ub.py` supplies lattice-enumeration helpers; its earlier numerical estimate is not used in this proof. The SVG above can be regenerated with `python3 -B render_layout.py`.

## Citation and provenance

Destopirow (research coordination and release). *The maximum pentahex fence encloses 597 hexagons*. Research preprint v0.1, 13 December 2026. [CITATION.cff](CITATION.cff).

Prepared with GPT-6.3 Astra and ChatGPT at Destopirow's request. The finite computations were independently re-implemented and reproduced. Not peer reviewed.
