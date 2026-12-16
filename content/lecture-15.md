# 近似算法 | Approximation Algorithms

## Method | Strategies for NP-hard problems | 难题的求解取舍 | 3–7, 26

For an NP-hard optimization problem, a polynomial-time exact optimizer would also solve its NP-hard threshold version whenever the latter is obtained by comparing the optimum with a bound. Assuming P differs from NP, we must give up some combination of exactness, polynomial worst-case time and unrestricted inputs.

- **Approximation algorithm** 要交出可行解，并证明与最优值之间的最坏差距。
- **Randomized algorithm** 在运行中使用随机数，分析期望或失败概率。随机化本身不保证近似比。
- **Exhaustive search / backtracking / branch and bound** 保留精确性，最坏时间可能指数级。最小化时，仅当一个分支的有效下界不小于已有最好可行值，才可据此安全剪掉该分支。
- **Local search / heuristic** 例如模拟退火、遗传算法，经验效果要和有证明的界分开。
- **Pseudo-polynomial algorithm** 如 0–1 背包按容量开表，时间依赖数值大小。
- **Restriction** 限定输入后重新求解，例如课件举圆图上的最大独立集。

### Proof

Suppose an exact optimizer is available in polynomial time. Run it and compare its optimum with the threshold in the correct direction. This decides the corresponding threshold language in polynomial time. If the language is NP-hard, every NP language can first be transformed into it in polynomial time and then decided, implying P equals NP. For pruning in minimization, if every solution below a search node has cost at least $L$ and a feasible solution of cost $U\le L$ is known, discarding that subtree cannot increase the best achievable value.

## Definition | Approximation ratio and additive error | 近似比与加性误差 | 8, 26

A polynomial-time $\rho(n)$-approximation returns a feasible solution of value $C$ on every instance of size $n$. For nonnegative objectives with optimum $C^*$ and $\rho(n)\ge1$ it guarantees:

- Minimization: $C^*\le C\le \rho(n)C^*$.
- Maximization: $C\le C^*\le \rho(n)C$.

若两值均正，统一写作 $\max(C/C^*,C^*/C)\le\rho(n)$。出现零时直接写乘法不等式，例如最小化且最优值为 0，有限倍近似也必须输出 0。

**Additive error** 限制两者相差多少。最小化要求 $C\le C^*+c$，最大化要求 $C\ge C^*-c$。最优成本 8、算法成本 10 的一次运行，加性差 2，倍数 1.25。要宣称 1.25 近似，必须对所有实例证明。普通 Yes/No 判定没有可供比较的目标值。

## Example | Minimum Vertex Cover | 给最优值找可证下界 | 9

A vertex cover includes at least one endpoint of every edge. The minimum vertex cover problem minimizes the number of selected vertices in an unweighted undirected graph.

先找一批互不共享端点的边，最优解再聪明也要为每条边分别选一个点。其他可用下界包括边数除以最大度后向上取整。课件三图的最优值分别是 1、3、4。

### Proof

A nonempty star requires at least one vertex and its center suffices. In a five-cycle, each vertex covers at most two edges, so five edges require at least three vertices. Selecting vertices 1, 3 and 5 in cyclic order covers all five. In the complete graph on five vertices, omitting two vertices would leave their edge uncovered, whereas any four vertices suffice. More generally a matching of size $m$ gives a lower bound of $m$ because its edges have disjoint endpoints.

## Algorithm 1 | Maximum-degree greedy | 最大度贪心的无界反例 | 10–11

Repeatedly taking a vertex of largest residual degree produces a cover, but with arbitrary tie-breaking its approximation ratio is unbounded.

```
C ← empty
while an uncovered edge remains
  v ← a vertex of maximum current degree
  add v to C
  delete v and all incident edges
return C
```

重新计算每轮度数的实现至多 $O(|V|(|V|+|E|))$ 时间，含图空间 $O(|V|+|E|)$。每次删除的边都被所选顶点覆盖。

课件第 10 页上排有 6 个红点。下排绿色按每组三个红点分组连边，蓝色按每组两个，橙色各接一个。红、绿起初都为度 3。平局先选完 2 绿，再选完 3 蓝，再选 6 橙，共 11。只选 6 红足够，且 6 条橙边不共端点，不能更少。

### Proof

For any integer $k\ge1$, take $N=k!$ top vertices. For each $j=1,\ldots,k$, partition them into groups of size $j$ and connect each group to a distinct bottom vertex of layer $j$. Each top vertex has one neighbor per layer. The top vertices cover all edges, and layer one supplies $N$ disjoint edges, so the optimum is $N$.

Process the bottom layers from $k$ down to one. At the beginning of layer $j$, every top vertex has degree $j$. While this layer is processed, unchosen layer-$j$ vertices retain degree $j$ and top degrees only decrease. Thus each choice obeys the rule. The algorithm can select $N\sum_{j=1}^k 1/j$ vertices. The ratio is at least $\int_1^{k+1}dx/x=\ln(k+1)$, which is unbounded. A bad legal sequence of tie choices suffices to refute a guarantee for arbitrary ties.

## Algorithm 2 | APPROX-VERTEX-COVER | 极大匹配的两倍近似 | 12–13

Choose an uncovered edge, include both endpoints, and remove all edges incident to either endpoint. Repeat until no edge remains. This is a 2-approximation for unweighted minimum vertex cover.

```
C ← empty marked set
for each edge (u,v)
  if neither endpoint is marked
    mark u and v
    insert u and v into C
return C
```

一趟扫边跳过已覆盖的边，等价于即时删除。时间 $O(|V|+|E|)$，辅助空间 $O(|V|)$。选中的边只需构成极大匹配（maximal matching，无法再添一条），无需找到边数最多的最大匹配（maximum matching）。

第 12 页原图边为 $ab,bc,cd,ce,de,df,ef,dg$。取 $bc$ 后还剩 $de,df,ef,dg$。再取 $ef$ 剩 $dg$。最后取 $dg$，共选 6 个点。最优解 $\{b,d,e\}$ 有 3 个点，恰好达到两倍。

### Proof

Each edge is either covered at inspection or causes both endpoints to be marked. Marks persist, so the final set is feasible. Let $D$ consist of the edges causing insertions. No two share an endpoint, since both endpoints of an earlier edge remain marked. Every cover must select a distinct endpoint for each edge of $D$, so $|D|\le\mathrm{OPT}$. The algorithm selects exactly $2|D|$ vertices. Therefore $|C|\le2\,\mathrm{OPT}$. The single scan and initial marking array give the stated bounds.

## Definition · Algorithm | Hamiltonian cycle, Eulerian trail and TSP | 顶点、边与往返路线 | 14–15

A Hamiltonian cycle visits each vertex once before returning to the start. An Eulerian trail uses each edge exactly once and may repeat vertices. A closed Eulerian trail is an Eulerian tour. TSP minimizes Hamiltonian tour cost in a complete graph with nonnegative edge costs.

圆桌每人左右都有邻座，最后一个人必须也喜欢第一个人。把两人相互喜欢画成无向边，合法排座等价于哈密顿回路。

**Correction.** 第 15–17 页部分文字写作 Hamiltonian path。圆桌与 TSP 都要回到起点，证明中应使用 cycle。链 $A-B-C-D$ 有遍历所有点的路径，却不能闭环。

**AI 补充。** 无向图去掉孤立点后连通且有边，存在欧拉回路当且仅当所有度数为偶数。恰有两个奇度点时有开口欧拉迹。可用栈在线性时间内实现。

```
push the start vertex
while stack nonempty
  u ← top
  if u has an unused edge uv
    mark the edge used
    push v
  else
    append pop() to output
return reversed output
```

邻接表保留当前下标和边编号，时间与空间均为 $O(|V|+|E|)$。开口情形选一个奇度点为起点。

### Proof

In a closed traversal each arrival is paired with a departure, forcing even degrees. In an open traversal only the two endpoints have unpaired incidences. Conversely, in a connected even-degree graph, following unused edges from a start cannot get stuck elsewhere, since every arrival elsewhere leaves an unused departure until balanced. This forms a closed trail. If edges remain, connectivity gives a visited vertex incident to an unused edge. Splice a new closed trail there and repeat. The stack realizes these splices by recording vertices only when no unused departure remains. Each edge is consumed once. With two odd vertices, temporarily joining them makes all degrees even. Cutting the resulting tour at that extra edge gives an open trail.

## Theorem | Inapproximability of general TSP | 一般旅行商无法常数倍近似 | 16–17

Unless $\mathrm P=\mathrm{NP}$, general symmetric TSP with positive edge costs has no polynomial-time approximation algorithm with a fixed constant ratio.

先设原边成本 1，缺边 2。有回路时最优值为 $n$，无回路时至少 $n+1$，这个差距不足以区分常数倍近似。把缺边成本改为 $nk$，让一次走错边就连同其余边超过 $nk$。这里 $k$ 是至少为算法保证的固定整数。

### Proof

Assume a polynomial algorithm has ratio at most a fixed integer $k\ge1$. Take an undirected HAM-CYCLE instance on $n\ge3$ vertices. Form the complete graph on the same vertices, assigning cost one to original edges and $nk$ to missing ones. The construction requires $O(n^2)$ time and space in words, and the costs have polynomial bit length.

If there is a Hamiltonian cycle, the optimum is $n$ since all $n$ edges cost at least one and the original cycle attains this value. The algorithm returns a tour costing at most $kn$. Otherwise every tour must use at least one added edge, so even the optimum costs at least $nk+n-1>kn$. Comparing the returned cost with $kn$ decides the NP-complete Hamiltonian cycle problem in polynomial time, which would decide every NP language by polynomial transformation. Thus P would equal NP.

## Lemma | Metric TSP and MST lower bound | 三角不等式和生成树下界 | 18–21

Metric TSP uses a complete undirected graph with nonnegative symmetric costs satisfying $c(u,w)\le c(u,v)+c(v,w)$ for every triple. A minimum spanning tree $T$ satisfies $c(T)\le\mathrm{OPT}$.

一棵树通常不是回路，但删掉最优回路的一条边就能得到树。课件第 20–21 页的星形树有五条辐条，成本依次为 $a,b,c,d,e$。两片叶子间直达不贵于绕中心走两条辐条，沿叶子顺序访问，总价至多 $2(a+b+c+d+e)$。

### Proof

Deleting one edge from an optimal tour leaves a spanning path, hence a spanning tree. The removed cost is nonnegative, so the path costs at most the optimum. The minimum spanning tree costs no more than this path. The lower bound itself needs no triangle inequality. For shortcutting, repeatedly apply $c(u,w)\le c(u,v)+c(v,w)$ to eliminate intermediate vertices of a walk, bounding the direct edge by the entire walk cost.

## Algorithm | Double-tree approximation | 加倍生成树再抄近路 | 21–25

For metric TSP, the tour in first-visit order of a traversal of a minimum spanning tree, closed back to its start, costs at most twice the optimum.

```
T ← MST(G)
duplicate every edge of T
W ← Eulerian tour of the doubled tree
C ← vertices in order of first occurrence in W
append the first vertex to close C
return C
```

等价实现是深度优先遍历树，只记第一次到达的点，再闭环。每条树边在原始遍历中走两次。抄近路后的边可以根本不在树上。对完全图的成本矩阵用朴素 Prim，每轮找最轻跨边，时间 $O(n^2)$，输入外空间 $O(n)$，后续树遍历 $O(n)$。

### Proof

At each stage of Prim, a minimum crossing edge is safe. If a minimum spanning tree containing the edges chosen so far omits that edge, adding it creates a cycle containing another crossing edge. Remove the latter, which is no lighter and is not previously chosen. The resulting tree is still minimum and contains the enlarged choice. Induction yields an MST $T$.

Removing one edge from an optimal tour gives a spanning tree of no greater cost, so $c(T)\le\mathrm{OPT}$. Walking each tree edge down and back gives a closed walk of cost $2c(T)$ visiting every vertex. Keep each vertex's first appearance and the final return. Between successive retained vertices, repeated triangle inequalities show the direct edge is no more expensive than the omitted subwalk. These subwalks partition the walk. The resulting tour visits each vertex exactly once before returning and costs at most $2c(T)\le2\,\mathrm{OPT}$.

## Supplement · Algorithm | Christofides' algorithm | 奇度点配对的 1.5 倍近似 | 25

**Correction / AI 补充。** 第 25 页灰框提到 “maximum matching”。标准的 $3/2$ 保证需要对生成树的奇度点找 **minimum-weight perfect matching**，只要求覆盖尽量多的点不足以控制费用。

```
T ← MST(G)
U ← odd-degree vertices of T
M ← minimum-weight perfect matching on U
walk an Eulerian tour of T plus M
shortcut repeats and close the tour
```

给每个奇度点再接一条边，用一次配对替代把整棵树再走一遍。若采用稠密图三次时间、二次空间的加权配对实现，总时间 $O(n^3)$，空间 $O(n^2)$。本节补充结论与证明，课件没有要求实现配对算法。

### Proof

Deleting an edge of an optimal tour yields a spanning tree of cost at most $\mathrm{OPT}$, so the MST has cost at most $\mathrm{OPT}$. The sum of degrees is twice the number of edges, hence $|U|$ is even. If $U$ is empty the matching costs zero. Otherwise retain the vertices of $U$ in their cyclic order on an optimal tour. Replacing intervening paths by direct edges cannot increase cost by repeated triangle inequalities. Alternating edges of this even cyclic sequence form two perfect matchings, counting the same edge twice for two vertices. The cheaper costs at most $\mathrm{OPT}/2$, and the minimum-weight matching costs no more.

Adding the matching to the tree preserves connectivity and makes all degrees even. Following unused edges gives closed trails since arrivals and departures pair up. Splicing these trails at shared vertices until all edges are used yields an Eulerian tour. Shortcutting repeated vertices again cannot increase cost. Hence the final Hamiltonian tour costs at most $\mathrm{OPT}+\mathrm{OPT}/2$.
