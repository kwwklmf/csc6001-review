# 全局最小割与随机收缩 | Minimum Cut

## Definition | Cut and global minimum cut | 割、跨割边与全局最小割 | 3–7

For an undirected unweighted graph $G=(V,E)$ with at least two vertices, a cut is an unordered partition $(S,V\setminus S)$ into two nonempty parts. Its size is the number of edges with exactly one endpoint in $S$, counting multiplicities. A global minimum cut minimizes this number over all such partitions. No pair of terminals is prescribed.

画分界线时看的是两端在哪一边。线是否弯曲、每一边有多少点都不影响答案。若图不连通，取一个连通分量与其余顶点就得到大小 0 的割。无向连通图中，割值也等于断开图至少要删掉的边数。

p.5 的左侧为 `A,B,F,G`，其余为 `C,D,E,H,I`。只跨过 `BE` 与 `GE`，割值 2。单独分离 A 会切到 `AB, AF, AG`，代价 3。聚类和图像分割可把关联强的对象用大权边相连，让分割尽量少切这些边。

### Proof

Deleting all crossing edges of a cut disconnects its two sides. Conversely, after any set of deletions disconnects the graph, choose one remaining component. Every original edge from it to the remaining vertices must have been deleted. Thus the minimum deletion count equals the minimum cut size. In the example every edge lies on a cycle, so deleting one edge still leaves an alternate route between its endpoints. The size-two cut is therefore optimal.

## Definition | Las Vegas and Monte Carlo algorithms | 两类随机算法 | 8–9, 17–20

A **Las Vegas** algorithm never returns an incorrect answer, but its running time depends on random choices. A **Monte Carlo** algorithm runs within a specified time bound but may return a wrong answer with bounded probability.

随机选主元的快速排序总能排对，耗时有波动。Karger 每轮只做 $n-2$ 次收缩，始终给出合法割，却有可能漏掉最小割。所以单次收缩属于 Monte Carlo。收缩 `BE` 后，B 和 E 永远在同一侧，p.5 的特定最小割已无法返回。若存在多个最小割，这不一定意味着全部失败。

### Proof

Each contraction irreversibly replaces two nonempty groups by their union. After $n-2$ steps exactly two nonempty groups remain. Their partition is a cut. Once the endpoints of an edge crossing a particular target cut are united, no later partition into whole groups can separate them. A graph with a unique minimum cut therefore admits unsuccessful random choices whenever a crossing edge is selected first.

## Algorithm | Karger's random contraction algorithm | 随机收缩、平行边和自环 | 9–17

Assume a connected undirected graph with $n\ge2$. Choose a uniformly random **edge copy** between distinct current supernodes. Merge its endpoints, remove all newly formed loops, and keep every parallel edge. Stop when two supernodes remain. They define a cut of the original graph.

```
Karger(G):
    make a singleton supernode for each vertex
    F = all original non-loop edge copies
    while number of supernodes > 2:
        choose a uniform edge copy uv from F
        A = group(u), B = group(v)
        delete every edge copy between A and B from F
        replace A and B by A ∪ B
        for each remaining group W other than the merged group:
            edges[A ∪ B,W] = edges[A,W] ∪ edges[B,W]
    return the two groups and |F|
```

若两组之间有 4 条原边，另一对只有 1 条，前一对被抽到的概率是后一对的 4 倍。p.13 的“从原图选边”指从**仍跨不同组**的原边中抽样。

课件 p.9–15 一次成功运行的原边顺序为 `AB, HI, FG, BF, EH, CH, CD`。第 4 步合并 `AB` 和 `FG` 时，两组之间的 4 条边都变为自环，必须一并去掉。最后仅剩 `BE, GE` 两条跨组边。

**复杂度**　用重数矩阵隐式维护候选边集合，按度数抽第一个端点，按对应行的边重数抽第二个。每次抽样与合并只扫 $O(n)$ 个位置。读入 $m$ 条边并完成 $n-2$ 次收缩共需 $O(m+n^2)$ 时间、$O(n^2)$ 额外空间。简单图单次运行时间为 $O(n^2)$。

### Proof

Maintain the invariant that groups partition the original vertices and that each pair is joined by exactly its original crossing edge copies. Merging two groups turns precisely their mutual edges into loops. For every third group the two old edge collections are disjoint sets of original copies, so concatenating them preserves the invariant. Connectivity ensures a usable edge exists until two groups remain. At termination the surviving edges are exactly the crossing edges of the returned cut. The cut equals a specified target if and only if no edge of the target was contracted: otherwise its endpoints could not be separated, while avoiding every target edge keeps each group within one side and forces the final two groups to equal the two sides.

## Method | Implementing MERGE_SUPERNODES | 一次运行的时间与空间 | 16, 29

For a simple input graph, a matrix of multiplicities supports an $O(n^2)$-time trial using $O(n^2)$ space. At $r$ groups let $w_{ij}$ count the edge copies between groups and $d_i=\sum_jw_{ij}$. Write $M=\sum_i d_i/2$.

```
choose i with probability d[i]/(2M)
choose j with probability w[i,j]/d[i]
for k other than i,j:
    w[i,k] = w[k,i] = w[i,k]+w[j,k]
d[i] = d[i]+d[j]-2w[i,j]
clear the diagonal and remove group j
```

把平行边计成整数，按累计权重抽一次行、一次列即可。每轮扫描原边表的朴素实现可能花 $O(nm)$，写课件的平方时间时应说明抽样与合并方法。若输入含显式平行边，初始化还要读入 $m$ 条边。

### Proof

The probability of drawing the ordered pair $(i,j)$ is $w_{ij}/(2M)$. Summing the two orientations gives $w_{ij}/M$, exactly the probability of a uniform original crossing edge copy joining these groups. Merging sums multiplicities to third groups and drops twice the internal count from the degree sum. Both weighted scans and the row update take $O(r)$ time using a compact list of active groups. Group membership can be concatenated by linked lists. Summing over $r=n,\ldots,3$ gives $O(n^2)$, including matrix initialization for simple graphs.

## Claim | Probability of success | 一次收缩保住最小割的概率 | 22–27

For any fixed minimum cut $S^*$ of a connected undirected graph with $n\ge2$, one Karger trial returns that cut with probability at least $1/\binom n2=2/(n(n-1))$. The probability of finding **some** minimum cut is at least as large.

设割大小为 $k$。只要先前没碰到这 $k$ 条边，它们仍全部活着。要给失败概率找上界，就要给当前可选边数找下界。每个超级点单独切出来也是原图的一个合法割，因此其度数不能低于 $k$。各轮抽取依赖历史，必须乘条件概率。

**Correction · pp.25–28** $1/\binom n2$ 是下界。9 点例中至少是 $1/36\approx0.0278$。p.27 写成 `{A,B,C,D}` 的一侧与 p.15 图不同。按图中粗边应为 `{A,B,F,G}`。

### Proof open

Let $k>0$ be the size of a fixed minimum cut. Condition on any history in which it has survived until $r$ supernodes remain. Each supernode corresponds to a nonempty proper subset of original vertices. Its degree, counting multiplicities, is the size of the corresponding original cut and hence at least $k$. Summing degrees counts every edge twice, so at least $rk/2$ edges remain. Exactly $k$ cross the fixed cut. The next edge avoids them with conditional probability at least $1-k/(rk/2)=(r-2)/r$.

A crossing contraction makes the target impossible, while avoiding all crossing edges leaves one supernode on each side. By the chain rule the probability of returning the fixed cut is at least

$$\prod_{r=3}^{n}\frac{r-2}{r}
=\frac{(n-2)!}{n!/2}
=\frac{2}{n(n-1)}.$$

For $n=2$ the empty product equals one. The argument requires no independence between successive contractions.

## Result | Independent repetition and amplification | 如何反推重复次数 | 27–29

For $0<\delta<1$, run $T=\left\lceil\binom n2\ln(1/\delta)\right\rceil$ independent trials, each starting from the original graph, and keep the smallest cut. The success probability is at least $1-\delta$.

```
best = none
repeat T times:
    C = Karger(fresh copy of G)
    if best is none or size(C) < size(best): best = C
return best
```

一次找到最优，之后就不会被较大的割替换。9 个顶点要把失败概率压到 0.01 以下，取 $\lceil36\ln100\rceil=166$ 次足够。按每次 $O(n^2)$，总时间 $O(n^2\lceil n^2\ln(1/\delta)\rceil)$，固定失败容忍度时 $O(n^4)$，复用矩阵只需 $O(n^2)$ 空间。

### Proof

Fix a minimum cut of size $k$. With $r$ remaining groups and no crossing contraction so far, each group has degree at least $k$, as isolating it gives an original cut. Thus at least $rk/2$ edges survive and the next step avoids the fixed cut with probability at least $(r-2)/r$. Multiplying for $r=n$ down to 3 gives $p_0=2/(n(n-1))$ as a lower bound for one success. Since trials restart independently, all fail with probability at most $(1-p_0)^T$. For $x\ge0$, $e^{-x}-(1-x)$ starts at zero and has derivative $1-e^{-x}\ge0$. Hence the failure probability is at most $e^{-p_0T}\le\delta$. One successful trial suffices because no returned cut can be smaller than an optimum.

## Recommended reading | Karger–Stein | 从中间规模开始分支 | 30

The Karger–Stein improvement branches before the risky late contractions. For constant target error, the lecture cites $O(n^2\log^2 n)$ time. The following construction and analysis are supplementary.

```
KS(G):
    if n ≤ 6: enumerate every cut and return a best one
    r = ceil(1+n/√2)
    independently twice:
        contract a fresh G to r groups
        recurse on the resulting graph
    return the smaller lifted cut
```

早期超级点多，单步抽中目标割的风险上界 $2/r$ 小。先收缩一段再递归，能避免每次从头跑到两点。深度优先复用矩阵时，各层存储按几何级数下降，峰值 $O(n^2)$。

### Proof

With $j$ groups before a step and a surviving minimum cut of size $k$, every group has degree at least $k$ and the chance of avoiding that cut is at least $(j-2)/j$. Contracting to $r$ groups preserves it with probability at least $r(r-1)/(n(n-1))\ge1/2$. Conditional on survival it is still minimum because every contracted cut lifts to an original cut. If the next recursive success lower bound is $p$, independent branches yield at least $1-(1-p/2)^2=p-p^2/4$. Starting from one, after $h$ levels this is at least $1/(h+1)$ by induction: the function is increasing on $[0,1]$ and $1/h-1/(4h^2)\ge1/(h+1)$.

The size at level $j$ is at most $n/(\sqrt2)^j+2/(1-1/\sqrt2)$. Since the additive constant is below 7, after $2\log_2 n+O(1)$ levels the integer size is at most 6. Each level costs $O(n^2)$ across its at most $2^j$ nodes. One call takes $O(n^2\log n)$ with success $\Omega(1/\log n)$. Independently repeating $O(\log n)$ times makes the failure probability a fixed small constant, giving the claimed total.
