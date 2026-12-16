# 最稠密子图发现 | Densest Subgraph Discovery

## Definition | Graph density and the DSD problem | 密度、平均度与最稠密子图 | 3–7

Let $G=(V,E)$ be a finite undirected simple graph with $n=|V|\ge1$ and $m=|E|$. For nonempty $X\subseteq V$, let $E(X)$ consist of the edges with both ends in $X$. Define $D(X)=\rho(G[X])=|E(X)|/|X|$. Densest subgraph discovery (DSD) asks for a set maximizing this quantity. Denote the optimum by $D_{\mathrm{opt}}$ and an optimum subgraph by DS.

课件把边数除以点数，分母不是所有可能的点对数。p.3 圈出的 $S_1$ 有 7 个点和 11 条边，密度 $11/7$、平均度 $22/7$。应用包括社区检测、近团、实体共现和相关性挖掘。通常先用顶点表示对象、边表示强关系，再找内部关系密集的一组。密度高不要求每对顶点都相连。

### Proof

For a fixed vertex set, adding any missing available internal edge increases the numerator without changing the denominator. Thus it suffices to consider induced subgraphs. Every internal edge contributes one to the internal degree at each endpoint. Hence $\sum_{v\in X}d_X(v)=2|E(X)|$. Dividing by $|X|$ gives average degree $2D(X)$, so the same sets maximize both objectives.

## Method | Goldberg's flow network | 把密度猜测变为最小割 | 8–12

For a nonnegative guess $g$, create a directed network $G_N$ with $n+2$ vertices and $2m+2n$ arcs. Here $d_v$ is the degree in the input graph used for this construction.

```
add source s and sink t
for each undirected edge {u,v}:
    add u → v and v → u, each of capacity 1
for each vertex v:
    add s → v of capacity m
    add v → t of capacity m+2g-d[v]
```

目标是判断是否有子图密度严格大于 $g$。每个顶点放在源侧就算入候选集合。把所有原顶点都放在汇侧时只切断 $n$ 条源边，费用为 $mn$。若有更便宜的割，就找到了密度超过猜测的集合。建网耗时与空间 $O(n+m)$。

### Proof

Since $d_v\le m$ and $g\ge0$, all capacities are nonnegative. For a cut with original source-side vertices $X$, the source arcs cost $m(n-|X|)$, the sink arcs cost $m|X|+2g|X|-\sum_{v\in X}d_v$, and the unit arcs cost the number of undirected boundary edges. The degree sum contains those boundary edges once and the internal edges twice. Thus the capacity is $mn+2g|X|-2|E(X)|$. It is strictly below $mn$ exactly when $X$ is nonempty and $D(X)>g$.

## Result | Capacity of a cut in the DSD network | 割公式逐项推导 | 12–13

For any cut $[S,T]$, write $V_1=S\setminus\{s\}$, $V_2=T\setminus\{t\}$. If $V_1$ is empty, its cost is $mn$. Otherwise, for $D_1=|E(V_1)|/|V_1|$,

$$c[S,T]=mn+2|V_1|(g-D_1).$$

最容易漏的是跨边。每条原图跨边变成两条反向弧，实际只计从 $V_1$ 指向 $V_2$ 的一条。它恰好抵消 $V_1$ 度数和里那一次跨边贡献。

### Proof

Let $b$ count the undirected boundary edges. The only arcs charged are from $s$ to $V_2$, from $V_1$ to $t$, and from $V_1$ to $V_2$. Hence

$$c[S,T]=m|V_2|+\sum_{u\in V_1}(m+2g-d_u)+b.$$

Each edge internal to $V_1$ contributes twice to its degree sum and each boundary edge once. Thus $\sum_{u\in V_1}d_u=2|E(V_1)|+b$. Substitution gives $mn+2g|V_1|-2|E(V_1)|$. For $V_1=\varnothing$ this is $mn$. Otherwise factor out $2|V_1|$ to obtain the stated expression.

## Theorem 1 | Testing a density guess | 判断二分方向与平局 | 14–16

Let $[S,T]$ be any minimum cut in $G_N$ and $V_1=S\setminus\{s\}$. If $V_1\ne\varnothing$, then $g\le D(V_1)\le D_{\mathrm{opt}}$. If $V_1=\varnothing$, then $g\ge D_{\mathrm{opt}}$.

有点留在源侧，就保存这一组并提高下界。只剩源点，就降低上界。恰好 $g=D_{\mathrm{opt}}$ 时，空集合与最优集合都能产生费用 $mn$ 的割，两种返回都合理。想判定严格大于，应直接看最小割费用是否小于 $mn$。

### Proof open

For any original source-side subset $X$, sum the cut contributions $m(n-|X|)$ from source arcs, $\sum_{v\in X}(m+2g-d_v)$ from sink arcs, and one per boundary edge. Since the degree sum counts internal edges twice and boundary edges once, the total is $mn+2g|X|-2|E(X)|$. The empty choice costs $mn$.

If $V_1$ is nonempty, its minimum cut costs at most $mn$, so $2|V_1|(g-D(V_1))\le0$. Hence $g\le D(V_1)\le D_{\mathrm{opt}}$. If $V_1$ is empty but some nonempty $X$ has $D(X)>g$, its cut costs strictly less than $mn$, contradicting minimality. Thus in the second case $D_{\mathrm{opt}}\le g$.

## Lemma 1 | Separation of distinct densities | 两个不同密度相隔多远 | 17

Any two **distinct** subgraph densities in an $n$-vertex graph differ by at least $1/n^2$. For $n\ge2$, the stronger bound $1/(n(n-1))$ also holds.

**Correction · p.17** 必须限定密度不同。两片互不相交的三角形就具有相同密度。虽然猜测值是连续的，真密度只能是分母不超过 $n$ 的有理数。这才使有限次二分能得到精确答案。

### Proof open

Write the larger and smaller densities as $m_1/n_1$ and $m_2/n_2$, with positive denominators at most $n$. Their difference is $(m_1n_2-m_2n_1)/(n_1n_2)$. The numerator is a positive integer, hence at least one. This gives $1/n^2$. For different denominators the product is at most $n(n-1)$. For equal denominators, the difference is at least $1/n_1\ge1/n$, also sufficient.

## Corollary 1 | Exact stopping criterion | 从间隔得到停止条件 | 17–18

The slide states that if $G'$ is a densest subgraph then no subgraph has density greater than $D(G')+1/n^2$. For algorithmic use, a stronger sufficient test is this: if $D(X)\le D_{\mathrm{opt}}\le U$ and $U-D(X)<1/n^2$, then $X$ is optimal. For $n\ge2$, the strict threshold $1/(n(n-1))$ is also valid.

原句由最优定义立即成立。用于停止二分时，要从“已找到的解距离上界足够近”推出“已经最优”。区间宽度恰好等于可行的最小差时还要继续。

### Proof

By definition every density is at most the optimum, so the stated slide corollary follows. For the stopping test, if a better density existed, subtracting the candidate fraction from it would give a positive integer divided by the product of two vertex counts, at most $n^2$ in the denominator. The gap would be at least $1/n^2$. If the vertex counts differ the product is at most $n(n-1)$, and if they coincide the gap is at least $1/n$. Either strict stopping test therefore excludes a better solution.

## Algorithm | Exact DSD by binary search | 精确二分与保存可行解 | 17–19

For $n\ge2$ use a density interval and remember a nonempty witness of density at least its lower bound. A min-cut computation can be implemented by maximum flow followed by residual reachability.

```
if n = 1 or m = 0: return G
L = 0, U = m, best = V
while U-L ≥ 1/(n(n-1)):
    g = (L+U)/2
    construct the network for g
    (S,T) = minimum s-t cut
    if S = {s}: U = g
    else:
        L = g
        best = S minus {s}
return G[best]
```

课件 p.18 初始化候选集为空。上面额外处理无边图和单点图，避免空解或除零。不能把最后一次割直接当答案，因为最后一次可能只是在降低上界。分数容量可以统一乘相同的正分母再求割，避免浮点误判。若一次最大流的时间和空间分别为 $T_{\mathrm{flow}}$、$S_{\mathrm{flow}}$，总时间为 $O((n+m+T_{\mathrm{flow}})\log n)$，复用建图空间后占 $O(n+m+S_{\mathrm{flow}})$。

### Proof

Initially $0\le D_{\mathrm{opt}}\le m$ and the whole graph has nonnegative density. For a source-side set $X$, the cut counts $m(n-|X|)$ from the source, $m|X|+2g|X|-\sum_{v\in X}d_v$ to the sink and one per crossing edge. The crossing terms cancel, giving $mn+2g|X|-2|E(X)|$. A nonempty minimum-cut witness costs at most $mn$ and has density at least $g$. An empty minimum-cut witness rules out density above $g$, since that would give a cheaper cut. The invariant $L\le D(\mathrm{best})\le D_{\mathrm{opt}}\le U$ is preserved.

For two distinct densities with different vertex counts, cross multiplication gives a positive integer numerator over a denominator at most $n(n-1)$. With equal counts the gap is at least $1/n$. At termination the interval is narrower than either possible positive gap. Therefore best is optimal. After $k$ iterations the width is $m/2^k$. Since a simple graph has $m\le n(n-1)/2$, it takes $O(\log n)$ iterations. Total time is $O((n+m+T_{\mathrm{flow}})\log n)$ and space is $O(n+m+S_{\mathrm{flow}})$ by reusing the network.

## Algorithm | Greedy peeling | 每次删除当前度数最小的点 | 20–21

Start with $H_n=G$. Repeatedly remove a vertex of minimum **current** degree to form $H_{i-1}$ from $H_i$. Return the densest among all $H_n,\ldots,H_1$.

```
H = G, bestStep = 0
record the initial density
while H has at least two vertices:
    v = a current minimum-degree vertex
    remove v and update its remaining neighbors
    record v in the removal order
    if density improved: save step and density
append the last live vertex to the removal order
return the graph induced by the order after bestStep
```

把最后存活的点也补在顺序末尾。密度用当前边数除以当前点数。删点时只需减去它的当前度数。不要只保留最后一个图，也不要每轮完整复制图。用按度数分桶的双向链表可达 $O(n+m)$ 时间和空间。

### Proof

A bucket contains exactly the live vertices of its degree. Deleting a vertex affects only its live neighbors, moving each down one bucket in constant time using stored handles. Every edge causes one such update. The minimum bucket can fall by at most one per deletion, since no remaining degree decreases by more than one. Its total downward motion is at most $n$, hence its total upward motion is also $O(n)$ as indices lie between 0 and $n-1$. Thus finding all minima costs linear time. The running edge count is exact because every edge disappears when its first endpoint is removed. Keeping the best ratio and its step therefore returns the best graph visited.

## Lemma 2 | Minimum degree in a densest subgraph | 最优子图的最低度数 | 22

If $D=(V_D,E_D)$ is a densest subgraph, every $v\in V_D$ has internal degree $t(v,V_D)\ge D_{\mathrm{opt}}$. Since degrees are integral, the bound can be rounded up.

删一个点会少一个分母单位。如果它带走的边比当前每个点分摊的边数还少，剩余图会更稠密。最优子图里不能有这种点。

### Proof open

Write $h=|V_D|$, $e=|E_D|$ and $d=t(v,V_D)$. If $h=1$ both sides are zero. Otherwise removing $v$ leaves $e-d$ edges and $h-1$ vertices. Optimality gives $e/h\ge(e-d)/(h-1)$. Multiplying through by $h(h-1)>0$ yields $hd\ge e$, hence $d\ge e/h=D_{\mathrm{opt}}$.

## Lemma 3 | Two-approximation by peeling | 为什么能保住一半最优密度 | 23

If $H$ is the densest graph visited by minimum-degree peeling, then $D(H)\ge D_{\mathrm{opt}}/2$. This is a factor-2 approximation for a maximization problem.

抓住第一次删到最优子图中的点之前那一刻，记剩余点集为 $W$。此时最优子图还完整，正要删除的点又是当前度数最小者，可以给所有剩余点的度数一起设下界。

**Correction · p.23** 逐点度数下界适用于这个 $W$。对返回图 $H$ 应再用 $D(H)\ge D(W)$，不能直接假设 $H$ 中每个点都达到该度数。

### Proof open

If the optimum is zero the result is immediate. Fix an optimum with $h>1$ vertices and $e$ edges. For any of its vertices of internal degree $d$, optimality implies $e/h\ge(e-d)/(h-1)$, so $d\ge e/h=D_{\mathrm{opt}}$.

Let $W$ be the live set immediately before deleting the first vertex $v$ of this optimum. It contains the entire optimum. Therefore $d_W(v)\ge D_{\mathrm{opt}}$. Since $v$ has minimum current degree, every $u\in W$ has $d_W(u)\ge D_{\mathrm{opt}}$. Summing counts each internal edge twice. Thus $2|E(W)|\ge |W|D_{\mathrm{opt}}$. The algorithm returns the best visited graph, giving $D(H)\ge D(W)\ge D_{\mathrm{opt}}/2$.

## Definition | k-core and core decomposition | 核、核数及线性分解 | 24–25

The $k$-core $C_k$ is the maximal induced subgraph in which each vertex has at least $k$ neighbors within that subgraph. The core number of a vertex is the largest $k$ for which it lies in $C_k$. Let $k_{\max}$ be the largest nonempty core index.

固定 $k$ 时，反复删去内部度数低于 $k$ 的点，直至没有可删点。删点可能导致邻居也不达标，因此不能只筛一遍原图度数。不同核满足 $C_{k+1}\subseteq C_k$。课件左侧七点子图就是该图的 3-core。

```
put every vertex in its current degree bucket
level = 0
while vertices remain:
    v = vertex of minimum current degree
    level = max(level, current degree of v)
    core[v] = level
    delete v and decrease the degrees of live neighbors
```

一次剥离就可算出所有点的核数。取 `core[v] ≥ k` 可恢复相应顶点集。时间与空间 $O(n+m)$，这里存储的是核数，无需逐份复制所有嵌套的核。

### Proof

Fix $k$. A vertex of degree below $k$ in the remaining graph cannot belong to any still-contained subgraph of minimum degree at least $k$. Therefore the deletions before the first minimum degree at least $k$ preserve every eligible subgraph. The remaining graph then qualifies itself and contains all such subgraphs, so it is the unique maximal core. If no such step occurs the core is empty. In the full peeling order, a vertex belongs to $C_k$ exactly when the running maximum minimum degree has reached $k$ by its removal. This proves the assigned core number. Bucket updates cost constant time per removed incidence. The minimum bucket falls at most one step per deletion, hence total scanning is $O(n)$.

## Theorem 2 | Density bounds of a k-core | 核密度的上下界 | 26, 30–33

For every nonempty $k$-core, $k/2\le D(C_k)\le D_{\mathrm{opt}}\le k_{\max}$.

左端从核内的最低度数推平均度，右端从最优子图本身必须有足够大的最低度数来推。p.26 的结论在 p.33 附录给出证明。

### Proof open

Let $C_k$ have $q$ vertices. Each internal degree is at least $k$. Every edge is counted twice, so $2|E(C_k)|\ge kq$ and $D(C_k)\ge k/2$. Its density is at most $D_{\mathrm{opt}}$ by definition.

Take an optimal subgraph with $h$ vertices and $e$ edges. When $h=1$, the optimum is zero. Otherwise for every internal degree $d$, deleting that vertex gives $e/h\ge(e-d)/(h-1)$, implying $d\ge e/h$. Thus every vertex in the optimum has at least $\lceil D_{\mathrm{opt}}\rceil$ internal neighbors. A subgraph meeting this threshold survives repeated deletions of lower-degree vertices, so the corresponding core is nonempty. Hence $D_{\mathrm{opt}}\le k_{\max}$.

## Algorithm | Core-based exact search | 利用核缩小精确搜索范围 | 27

Core numbers yield three improvements. Start with a tighter interval, build the flow network on a smaller core and shrink that core as the lower bound increases.

```
if n = 1 or m = 0: return G
compute all core numbers
best = highest nonempty core
L = D(best), U = maximum core number
while U-L ≥ 1/(n(n-1)):
    H = core with threshold ceil(L)
    g = (L+U)/2
    test g by a min cut on H
    if source has no other vertex on its side: U = g
    else:
        best = original vertices on the source side
        L = g
return the subgraph induced by best
```

单点图直接返回。每次建网都用当前图 $H$ 的点数、边数和度数。保留下界对应的候选集。若只知道某个核很密，不能直接断言这个核就是精确最优解。以各轮最大流的最大时间、空间开销为 $T$、$S$，计入分解和每轮筛图后，总时间 $O((n+m+T)\log n)$，空间 $O(n+m+S)$。

### Proof

For any optimum with $h>1$ vertices and $e$ edges, deleting a vertex of degree $d$ gives $e/h\ge(e-d)/(h-1)$ and thus $d\ge D_{\mathrm{opt}}$. For zero optimum the bound also holds. Consequently an optimum survives deletion below $\lceil L\rceil$ whenever $L\le D_{\mathrm{opt}}$, and $D_{\mathrm{opt}}\le k_{\max}$. The initial witness is feasible and restricted search retains the true optimum.

On a restricted graph with $n'$ vertices and $m'$ edges, the source and sink terms contribute $m'n'+2g|X|-\sum_{v\in X}d_v$ for a selected set $X$. Crossing unit arcs cancel the boundary part of the degree sum, leaving $m'n'+2g|X|-2|E(X)|$. A nonempty minimum-cut witness therefore has density at least $g$, while an empty one excludes density above $g$. Halving preserves the bounds. Distinct densities with denominators at most $n$ differ by at least $1/(n(n-1))$ by cross multiplication for unequal denominators, and by at least $1/n$ for equal ones. The final witness must be optimal. Preprocessing costs $O(n+m)$, followed by $O(\log n)$ restricted constructions and flow calls. Peak space is linear plus the workspace of one flow call.

## Lemma 4 | Highest-core approximation | 直接返回最高非空核 | 28

The $k_{\max}$-core is a factor-2 approximation for DSD. It can be returned after $O(n+m)$ core decomposition time using $O(n+m)$ space.

**Correction · p.28** 正确关系为 $D(C_{k_{\max}})\ge k_{\max}/2\ge D_{\mathrm{opt}}/2$。最后一个比较一般不能写等号。例如三角形的最大核数为 2，最优密度为 1。

### Proof open

Every vertex in the highest nonempty core has at least $k_{\max}$ neighbors there. Summing internal degrees counts edges twice, giving density at least $k_{\max}/2$. If the optimum is positive, deleting any vertex of degree $d$ from an optimal $h$-vertex, $e$-edge subgraph gives $e/h\ge(e-d)/(h-1)$, so $d\ge D_{\mathrm{opt}}$. Thus a core of index $\lceil D_{\mathrm{opt}}\rceil$ is nonempty. Therefore $k_{\max}/2\ge D_{\mathrm{opt}}/2$. The zero optimum case is immediate.

## Appendix · Lemma 5 | Removing a vertex subset | 最优子图删去一批点的损失 | 30–31

For any subset $U$ of the vertices of a densest subgraph $G_D=(V_D,E_D)$, deleting $U$ removes at least $D_{\mathrm{opt}}|U|$ edges from $G_D$.

统计所有至少一个端点属于 $U$ 的边。内部边只计一次，与外部相连的边也要计入。p.31 用反证时，若删掉的边**严格少于**阈值，则剩余密度应**严格大于**原密度。

### Proof open

Let $h=|V_D|$, $e=|E_D|$, $r=|U|$ and $b$ be the number of edges lost. If $r=h$, then $b=e=D_{\mathrm{opt}}r$. Otherwise the remaining graph is nonempty, so $(e-b)/(h-r)\le D_{\mathrm{opt}}=e/h$. Rearranging gives $b\ge e-(h-r)D_{\mathrm{opt}}=rD_{\mathrm{opt}}$. This includes the empty subset.

## Appendix · Lemma 6 | Optimum versus maximum core number | 最优密度不会超过最大核数 | 32–33

For every nonempty input graph, $D_{\mathrm{opt}}\le k_{\max}$. This bounds **all** subgraph densities, regardless of whether a particular optimum equals a core.

若最优密度能超过最大核数，那么最优子图里每个点都必须至少有 $k_{\max}+1$ 个内部邻居，从而出现一个更高的非空核。

### Proof open

Suppose $D_{\mathrm{opt}}>k_{\max}$. In particular an optimal graph has $h>1$ vertices. For any of its vertices with internal degree $d$, deleting it loses $d$ edges. Writing $e$ for the original edge count, $(e-d)/(h-1)\le e/h$ yields $d\ge e/h>k_{\max}$. As degrees are integers, all are at least $k_{\max}+1$. While deleting vertices below this threshold from the original graph, no first vertex of the optimum can be deleted because it retains all its neighbors in the optimum. Hence the $(k_{\max}+1)$-core is nonempty, contradicting maximality.
