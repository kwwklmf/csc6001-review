**Closed book · 110 minutes · 100 marks · 6 questions**

Answer all questions. Show your reasoning and label your diagrams. Equivalent correct algorithms earn full credit when they meet the requested bounds.

**Master Theorem.** For $T(n)=aT(n/b)+\Theta(n^d)$ with constants $a\ge1$, $b>1$, $d\ge0$ and constant positive base cost, let $p=\log_b a$. Then $T(n)$ is $\Theta(n^p)$ if $p>d$, $\Theta(n^d\log n)$ if $p=d$, and $\Theta(n^d)$ if $p<d$.

## A1 | Asymptotic notation and recurrences [15 marks] | 4 | 1
**(a) [4 marks]** For positive functions $f$ and $g$, give the formal definitions of $f(n)=O(g(n))$ and $f(n)=o(g(n))$.

**(b) [4 marks]** Write two $n$-digit integers as $x=aB+b$ and $y=cB+d$, where $B=10^{n/2}$ and $n\ge2$ is a power of two. Express $xy$ using only the three products $P=ac$, $Q=bd$ and $R=(a-b)(c-d)$, additions, subtractions and decimal shifts. For each recursive call, pad the magnitude of each operand to half the parent length. Splitting and recombining take $\Theta(n)$ time in total at a node of size $n$. Is the resulting recursive running time $o(n^2)$? Justify your answer.

**(c) [7 marks]** For powers of two $n$, let $T(n)=1$ for $1\le n\le 8$ and
$$
T(n)=T(n/2)+2T(n/8)+n \qquad (n>8).
$$
Give a tight asymptotic bound on $T(n)$. Justify the upper bound by substitution with an explicit constant.

### Solution
讲义定位　L1 pp. 36–38 · L2 pp. 9, 20 · L3 p. 31 · L4 pp. 18–22

**(a) 4 分** 两个定义各 2 分，重点是常数的量词和次序。

- $f(n)=O(g(n))$ 当且仅当存在 $c>0$ 和 $n_0>0$，使所有 $n\ge n_0$ 都满足 $f(n)\le c g(n)$。
- $f(n)=o(g(n))$ 当且仅当对每个 $c>0$，都存在 $n_0>0$，使所有 $n\ge n_0$ 都满足 $f(n)<c g(n)$。这里的 $n_0$ 可以随 $c$ 改变。

**(b) 4 分** 展开第三个乘积得到 $R=P+Q-(ad+bc)$，所以
$$
xy=PB^2+(P+Q-R)B+Q.
$$
交叉项和完整拼接式各 1 分。差的绝对值小于 $B$，符号可单独处理。补零后有$M(n)=3M(n/2)+\Theta(n)$（1 分）。主定理给出 $M(n)=\Theta(n^{\log_2 3})$。指数小于 2，故 $M(n)=o(n^2)$（1 分）。

**(c) 7 分** 子问题规模之和为 $3n/4$。试用 $T(n)\le Cn$，留给当前层的余量为 $Cn/4$，取 $C=4$ 即可（2 分）。

基础情形满足 $1\le4n$（1 分）。假设更小的 $2$ 的幂都满足该界，代入得（2 分）
$$
T(n)\le4(n/2)+2\cdot4(n/8)+n=4n.
$$
当 $n>8$ 时，根节点本身已花费 $n$，故 $T(n)\ge n$（1 分）。合并得 $\boxed{T(n)=\Theta(n)}$（1 分）。

**英文作答句** Big O requires one positive constant to work eventually. Little o requires every positive constant to work eventually.

**自查** 主定理要求同一规模的递归项。遇到不同规模，先算一层子问题的总规模。

## A2 | Shipping with a transfer limit [15 marks] | 5 | 1
Each edge $e$ of a directed graph has a positive weight limit $w(e)$. A truck must travel from $x$ to $y$ using at most $k$ edges. Its load cannot exceed the limit of any edge it uses. The graph has $n$ vertices and $m$ edges, $x\ne y$ and $1\le k<n$.

**(a) [8 marks]** Design an algorithm that returns the heaviest feasible load and one route attaining it, or reports that no route exists. Explain why it is correct. Use $O((n+m)\log(m+2))$ time.

**(b) [5 marks]** Write pseudocode. Make clear how the limit on the number of edges is enforced and how the route is recovered.

**(c) [2 marks]** Analyse the running time for an adjacency-list representation.

### Solution
讲义定位　L24 pp. 9, 18（对答案二分） · L23 pp. 15, 19（路径搜索） · 2022 年卷第 2 题变式

**(a) 8 分** 例如直达边限重 4，绕行两段分别限重 9 和 7。允许走两条边时选绕行，能载 7。若只许走一条边，最大载重就降到 4。判断能不能运走指定重量比直接挑路线容易。

固定重量 $W$，只走满足 $w(e)\ge W$ 的边（2 分）。在这些边上从 $x$ 做广度优先搜索（BFS），计算到 $y$ 的最少边数。能到达且距离不超过 $k$ 就可行（2 分）。重量降低只会增加可用边，可行性随重量增大从真变假（2 分）。每条路线的最大载重等于沿途某条边的限重，所以只需在排好序的不同限重里找最后一个可行值（2 分）。

**(b) 5 分** 下标从 1 开始，0 表示还没有可行重量。用 $m$ 个限重排序去重得到数组 $W$。

~~~
WidestRoute(G, x, y, k):
    W = sorted distinct edge limits
    lo = 0
    hi = length(W) + 1
    while hi - lo > 1:
        mid = floor((lo + hi) / 2)
        dist, parent = BFS(x, allow e iff w(e) >= W[mid])
        if dist[y] <= k: lo = mid
        else: hi = mid
    if lo == 0: return NO ROUTE
    dist, parent = BFS(x, allow e iff w(e) >= W[lo])
    return W[lo], reverse(chain from y to x using parent)
~~~

父指针记录具体入边，不可达时距离记为 $+\infty$。二分与边界 2 分，过滤边和判距离 1 分，无解处理 1 分，按最终阈值重跑并回溯 1 分。最后一次二分试探可能失败，不能直接用它留下的父指针。

**(c) 2 分** 排序去重耗时 $O(m\log(m+2))$（1 分）。每次 BFS 扫描至多 $n$ 个点和 $m$ 条边，含最后一次恢复路线，共耗时 $O((n+m)\log(m+2))$（1 分）。

**英文作答句** For a fixed load, BFS minimizes the number of edges among all routes that support that load. Feasibility is monotone in the load.

**自查** 把所有边权都设为相同数值，检查你的算法是否仍会拒绝超过边数上限的路线。

## A3 | Compressed tries and suffix trees [15 marks] | 20 | 2
**(a) [4 marks]** Draw the compressed trie for the words `go`, `gold`, `golf`, `gone` and `gut`. Mark the end of every word.

**(b) [4 marks]** Draw the suffix tree of `abbabb$`. The symbol `$` is a unique end marker. Label each leaf with the starting position of its suffix, counting from 1.

**(c) [7 marks]** Given a nonempty string $S$ of length $n$, use a suffix tree to find a shortest nonempty substring that occurs exactly once in $S$. Return its starting position and length. Give the result for `abbabb` and justify your algorithm. You may assume that a suffix tree with interval edge labels can be built in $O(n)$ time. Your algorithm must also run in $O(n)$ time.

### Solution
讲义定位　L20 pp. 5, 9–10, 12–15, 18–19 · L25 p. 6

**(a) 4 分** 实心圆标出单词结束处。沿边读字符，空心圆表示根或分叉点。

![压缩字典树](mock-trie.png)

`go` 是完整单词，也是另外三个词的前缀，所以内部节点也要标成实心。分叉 2 分，压缩 1 分，词尾标记 1 分。

**(b) 4 分** 根到叶读出的字符串应恰好等于对应后缀。例如叶 3 的路径是 `b` 接 `abb$`，合起来得到 `babb$`。

![后缀树](mock-suffix.png)

分叉和压缩边标签 2 分，七个后缀及其起点 2 分。

**(c) 7 分** `a` 和 `b` 各出现至少两次，`ba` 只在第 3 位开始，因此返回 $(3,2)$（1 分）。在图中读完 `b`，沿通往叶 3 的边读第一个 `a` 就够了。

给 $S$ 加唯一终止符后建树。从根遍历，累加边标签长度得到每个节点的字符深度 $d$。对起点为 $i$ 的叶子，设其父节点为 $p$，取 $\ell=d(p)+1$（2 分）。仅在 $i+\ell-1\le n$ 时保留候选 $(i,\ell)$，最后选 $\ell$ 最小的一项（1 分）。这个条件排除了包含终止符的候选。

一个子串的出现次数等于对应位置下方的叶子数。到达父节点时还有多个后缀可选，沿叶边走一个字符就只剩这一个后缀。因此上式给出从 $i$ 开始的最短唯一长度，若已读到终止符则该起点无解（2 分）。边长由区间端点相减得到，每条边花常数时间，总时间 $O(n)$（1 分）。

**英文作答句** The first character on a leaf edge distinguishes that suffix from every other suffix. Discard the candidate if it includes the end marker.

**自查** 用所有字符都相同的串试一遍。只有整个原串是唯一子串，终止符不能算进去。

## A4 | Maximum flow and changes in capacity [25 marks] | 23 | 3
All labels are capacities. Each change in parts (c) and (d) is made to the original network, one edge at a time.

![Network with source s and sink t](mock-network.png)

**(a) [5 marks]** Find a maximum flow with $f(b,c)=2$. Give the flow on each edge and exhibit a cut certifying optimality.

**(b) [5 marks]** Draw its residual graph, showing all positive residual capacities.

**(c) [5 marks]** List the source sides of **all** minimum cuts. Which edges would increase the maximum flow value if their capacity were increased by one? Justify both answers.

**(d) [5 marks]** Which edges would decrease the maximum flow value if their capacity were reduced by one? Is every edge saturated by your flow such an edge? Justify your answers.

**(e) [5 marks]** In a general directed network with integral capacities, you are given an integral maximum flow and a saturated edge $(u,v)$ of positive capacity. Give an $O(|V|+|E|)$ test for whether reducing its capacity by one decreases the maximum flow value. Prove the test.

### Solution
讲义定位　L23 pp. 10–11, 16–19, 25 · L25 p. 7 · 2022 年卷第 4 题变式

**(a) 5 分** 按图从左到右列出流量。先让 $s$ 的两条出边都满，再用 $f(b,c)=2$ 和各点流量守恒补全。

| 边 | $sa$ | $sb$ | $ac$ | $ad$ | $bc$ | $bd$ | $ct$ | $dt$ |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| 容量 | 5 | 4 | 3 | 2 | 2 | 4 | 5 | 6 |
| 流量 | 5 | 4 | 3 | 2 | 2 | 2 | 5 | 4 |

可行流值为 $9$（3 分）。源侧 $\{s\}$ 的割容量也是 $5+4=9$，给出相同的上界，故流与割都最优（2 分）。

**(b) 5 分** 每条原边正向剩 $c_e-f_e$，反向可退 $f_e$。只有 $bd,dt$ 有正向余量，各为 2（2 分）。其余只保留反向弧，图中共 10 条弧（反向及标注 3 分）。

![Positive residual capacities](mock-residual.png)

**(c) 5 分** 最小割的源侧不能有正残量弧通向外部，否则割容量超过流值。反过来也成立，因为割容量减流值恰等于所有向外残量之和。从 $b,c,d$ 都能沿残量弧到 $t$，它们只能在汇侧。$a$ 可放任一侧，故源侧恰为 $\{s\},\{s,a\}$（3 分）。两组割边分别为 $\{sa,sb\}$ 和 $\{sb,ac,ad\}$。扩容必须提高每个最小割，只有交集中的 $sb$ 有效。非最小割的容量原本都大于 9 且为整数（2 分）。

**(d) 5 分** 减容只要影响任一最小割。因此取并集 $\{sa,sb,ac,ad\}$，每次使流值降到 8。其他边减容后所有割仍至少为 9（3 分）。例如 $bc$ 已满，仍能把 1 单位流从 $bct$ 改送到 $bdt$，总流量不变（2 分）。

**(e) 5 分** 在原残量图从 $u$ 做一次 BFS，若能到 $v$，值不变，否则下降 1。建图和搜索共 $O(|V|+|E|)$（2 分）。可达时，将原边上的 1 单位改沿残量路径发送，整数残量足够，流值不变（1 分）。若不可达，令 $R$ 为从 $u$ 可达的点集。没有残量弧离开 $R$，所以原图出边全满、入边零流。出边 $uv$ 的流为正，故 $R$ 净流出为正，由守恒知 $s\in R,t\notin R$。这是包含 $uv$ 的最小割，减容后它的容量降 1，其他割至多降 1，故最大流恰降 1（2 分）。

**英文作答句** Increasing one capacity raises the flow value only if the edge crosses every minimum cut. For a decrease, one minimum cut suffices.

**自查** 先列出全部最小割的割边集，再区分“每个割都被改变”和“至少一个割被改变”。

## A5 | Complexity classes and reductions [15 marks] | 14 | 4
**Independent Set.** Given a simple undirected graph $G=(V,E)$ and an integer $k$, are there at least $k$ vertices no two of which are adjacent?

**Set Packing.** Given an explicitly listed family $S_1,\ldots,S_m$ of finite nonempty sets and an integer $k$, can we select at least $k$ distinct indices whose sets are pairwise disjoint?

**(a) [5 marks]** Define P and NP and explain why $\mathrm P\subseteq\mathrm{NP}$. Assuming $\mathrm{P}\ne\mathrm{NP}$, draw the relationship between P, NP, NP-hard and NP-complete.

**(b) [5 marks]** Give a polynomial-time reduction from Set Packing to Independent Set. Prove that it preserves the answer.

**(c) [5 marks]** Give a polynomial-time reduction in the other direction. Prove correctness, including the case of isolated vertices.

### Solution
讲义定位　L12 pp. 18–19, 29 · L13 pp. 7, 19, 23–24 · L14 pp. 20–22

**(a) 5 分** P 是能在输入编码长度的多项式时间内由确定性算法判定的问题类（1 分）。NP 是具有确定性多项式时间验证器的判定问题类。对任意输入，答案为 YES 当且仅当存在一份能使验证器接受的证书，其长度以输入规模的某个多项式为上界（1 分）。对 P 中的问题，验证器可忽略证书，直接运行判定算法，因此 $\mathrm P\subseteq\mathrm{NP}$（1 分）。

图中让 P 严格包含于 NP 并与 NP-hard 分离，把 NP 与 NP-hard 的交集标为 NP-complete（2 分）。若交集中出现 P 问题，所有 NP 问题都能先归约到它再多项式时间解决，与假设矛盾。

![复杂度类的关系](mock-classes.png)

**(b) 5 分** 每个下标建一个点，保持 $k$ 不变。当且仅当 $i\ne j$ 且 $S_i\cap S_j\ne\varnothing$ 时连边 $ij$（2 分）。若所选集合两两不交，对应顶点就两两无边。反过来，独立集中的任意两点没有边，故对应集合没有公共元素。两边选取的数量相同（2 分）。至多检查 $\binom m2$ 对集合，每次直接比较两个列表的元素，耗时为输入长度的多项式（1 分）。

**(c) 5 分** 为每条边 $e$ 创建唯一标记 $x_e$，为每个顶点 $v$ 另建私有标记 $p_v$。保持 $k$ 不变，令每个点对应如下集合（2 分）

$$
S_v=\{p_v\}\cup\{x_e:e\text{ is incident to }v\}.
$$

孤立点仍有非空集合 $\{p_v\}$，与任何其他集合都不相交（1 分）。不同顶点的集合相交当且仅当两点间有边，所以任意至少 $k$ 个点独立当且仅当对应集合两两不交（1 分）。共写入 $|V|+2|E|$ 个标记，构造耗时为多项式（1 分）。

**英文作答句** Each edge contributes one shared element to its two endpoints. Private elements keep all sets nonempty without creating any new conflicts.

**自查** 用一个含孤立点的图检查构造。若一个集合为空，就已经违反了目标问题的输入条件。

## A6 | Minimum-cost vertex cover [15 marks] | 15 | 4
In a simple undirected graph, each vertex costs either 1 or 2. A vertex cover contains at least one endpoint of every edge. Its cost is the sum of its vertex costs.

**(a) [3 marks]** Consider the path $a-b-c-d-e$ with vertex costs $(2,1,2,1,2)$ in that order. Give a minimum-cost cover and justify optimality.

**(b) [4 marks]** An algorithm repeatedly picks any uncovered edge and adds both endpoints to the cover. It stops when all edges are covered. Run it on the path, picking $ab$ first and $cd$ second. Is the algorithm always optimal? Give the ratio of its cost to the optimum on this input.

**(c) [6 marks]** Determine the smallest constant $\rho$ such that the algorithm always costs at most $\rho$ times the optimum. Prove your answer for every choice of edges.

**(d) [2 marks]** Does any constant guarantee remain if the costs may be arbitrary positive integers? Justify your answer.

### Solution
讲义定位　L15 pp. 8–9, 12–13

**(a) 3 分** 取 $\{b,d\}$，覆盖全部四条边，总费用为 $2$（1 分）。边 $ab$ 与 $cd$ 没有公共端点，任何覆盖都得至少选两个点（1 分）。每个点至少花 $1$，所以 $\mathrm{OPT}=2$（1 分）。

**(b) 4 分** 先选 $a,b$，覆盖 $ab,bc$。再选 $c,d$，覆盖 $cd,de$（1 分）。总费用 $2+1+2+1=6$（1 分），比值 $6/2=3$（1 分）。这次合法运行已经推翻了“总能最优”的说法（1 分）。

**(c) 6 分** 记每轮主动选取的边组成集合 $M$。一旦选了某条边，其两个端点上的所有边都已覆盖，故 $M$ 中的边两两没有公共端点（2 分）。对每条 $uv\in M$，最优解至少支付 $\min(w_u,w_v)$，且这些费用不会重复算到同一个点（1 分）。两端费用只有 $(1,1),(1,2),(2,2)$ 三种组合，故 $w_u+w_v\le3\min(w_u,w_v)$（1 分）。逐边相加得（1 分）

$$
\mathrm{ALG}=\sum_{uv\in M}(w_u+w_v)
\le3\sum_{uv\in M}\min(w_u,w_v)\le3\,\mathrm{OPT}.
$$

由 (b) 存在取等的运行，最小常数为 $\rho=3$（1 分）。

**(d) 2 分** 只放一条边，两端费用为 $1$ 与正整数 $K$（1 分）。算法花 $1+K$，最优花 $1$，比值随 $K$ 无界（1 分）。

**英文作答句** The selected edges form a matching, so we can charge each edge to a distinct vertex in an optimal cover.

**自查** 一个坏例子只给出最坏比值的下界。要证明这个常数最小，还要对所有实例给出上界。
