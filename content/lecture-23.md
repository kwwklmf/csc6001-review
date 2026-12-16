# 最大流与最小割 | Maximum Flow

## Definition | Directed minimum s–t cut | 有向网络中的源汇割 | 3–6

Let $G=(V,E)$ be a finite directed network with nonnegative capacities $c(e)$ and distinct terminals $s,t$. An $s$–$t$ cut is a partition $(S,T)$ with $s\in S$ and $t\in T$. Its capacity is $c(S,T)=\sum_{u\in S,v\in T}c(u,v)$, taking absent capacities as zero. A minimum $s$–$t$ cut minimizes this sum.

只数**从源侧到汇侧**的边。反向边不计入容量，也不从容量中扣掉。课件 p.4 的割值 $4+2+10=16$。p.5 有两个不同的割，容量分别是 $4+3+4=11$ 和 $3+4+4=11$。最小割可以不唯一。给定两侧标记后，扫描所有弧即可算割值，时间 $O(|E|)$，累计只需一个变量。

## Definition | Feasible flow and maximum flow | 容量约束、流守恒与流值 | 7–10

A feasible flow assigns each arc $e$ a value $0\le f(e)\le c(e)$. At every vertex other than $s,t$, total inflow equals total outflow. Its value $|f|$ is the net outflow at $s$, equivalently the net inflow at $t$. A maximum flow has largest value among all feasible flows.

图上标的容量是上限，方框数字是本次实际经过的流量。源点若也有入边，必须算净流出。p.7 送出 4 单位，p.8 送出 $4+2+5=11$，汇点收到 $3+4+4=11$。已知存在容量 11 的割，后者就有了最优性证据。

### Proof

Sum outflow minus inflow over every vertex. Each arc appears once with each sign, so the sum is zero. All intermediate terms vanish by conservation. The source's net outflow must therefore equal the sink's net inflow. A maximum exists because the feasible region is a nonempty closed bounded subset of a finite-dimensional space, and the objective is continuous.

## Lemma 1 | Flow is bounded by every cut | 任意割都给出流值上界 | 11–14

For every feasible flow $f$ and every $s$–$t$ cut $(S,T)$,

$$|f|=f(S,T)-f(T,S)\le c(S,T).$$

In particular the maximum flow value is at most the minimum cut capacity. Equality for a specific pair holds exactly when every forward crossing arc is saturated and every backward crossing arc carries zero flow.

把源点一侧视作整体。内部边在一端流出、另一端流入，会完全抵消。净送出去的量等于正向流减去反向流。要证明一个流最优，最方便的是找到同值的割。

### Proof open

Sum net outflow over the vertices in $S$. This equals $|f|$ because $s\in S$, $t\notin S$ and every other vertex in $S$ conserves flow. Internal arcs cancel, leaving $f(S,T)-f(T,S)$. Each forward flow is at most its capacity and each reverse flow is nonnegative. Thus $|f|\le c(S,T)$. The slack is the sum of unused forward capacities and reverse flows, all nonnegative, so equality holds exactly when each is zero. The inequality holds for every flow and cut, including the maximizing and minimizing pair.

## Definition | Residual graph and augmenting path | 残量网络与增广路 | 15–19

Given a feasible flow, each original arc $e=(u,v)$ induces a forward residual arc $u\to v$ of capacity $c(e)-f(e)$ and a reverse residual arc $v\to u$ of capacity $f(e)$. Keep only positive capacities. An augmenting path is a simple directed $s$–$t$ path in this residual graph. Its bottleneck $\Delta$ is the smallest residual capacity along the path.

向前表示还能多送多少，向后表示原来的安排最多能撤回多少。若原图中两个方向本来都有边，要给残量弧记上原边编号和正反方向。在同一方向总容量可相加，更新时仍须知道究竟增加或撤销了哪条边。

```
for each original arc e=(u,v):
    if f[e] < c[e]: add (u,v,c[e]-f[e],e,forward)
    if f[e] > 0: add (v,u,f[e],e,reverse)
```

例图 $s\to x$ 容量 4、流量 3，产生向前 1、向后 3。$x\to t$ 容量与流量均为 2，只剩 $t\to x$ 的残量 2。每条原弧最多产生两条残量弧，构图时间和空间均为 $O(|V|+|E|)$。

### Proof

The largest feasible increase on a single arc is its unused capacity. The largest feasible decrease is its current flow. Decreasing the original flow affects endpoint balances exactly like sending the same amount in reverse. These are precisely the two residual possibilities.

## Example 1–2 | Reading the direction of an augmentation | 同一路径为何一次减、一次加 | 20–23

In both examples the path $s\to x\to y\to t$ has bottleneck 1. Its effect on the middle original arc depends on its orientation.

- **Example 1 · pp.20–21** 原弧 $y\to x$ 的流为 1。残量路上走 $x\to y$，所以撤销这 1。$s\to x$ 从 1 增至 2，$y\to t$ 从 2 增至 3。
- **Example 2 · pp.22–23** 原弧为 $x\to y$，流从 1 增至 2。$s\to x$ 从 3 增至 4，$y\to t$ 从 2 增至 3。

两图原流值均为 4。更新后均为 **5**，可直接检查两条入汇弧的容量。

### Proof

The first path uses residual capacities $3,1,1$, the second $1,5,1$. Both changes preserve the balance at $x$ and $y$ and respect capacities. Each new flow sends 2 units through $x\to t$ and 3 through $y\to t$. These are the only arcs entering the sink and their capacities sum to 5, so neither network can carry a larger flow.

## Algorithm | Ford–Fulkerson and UPDATE_FLOW | 增广算法与更新符号 | 15–24

Start from any feasible flow, usually zero. While a residual $s$–$t$ path exists, push its bottleneck along it. If the method stops, the resulting flow is maximum. Starting from zero with integral capacities it terminates and returns an integral maximum flow.

```
f = zero flow
loop:
    build residual graph R
    find a simple s-t path P in R by DFS or BFS
    if none: return f and vertices reachable from s in R
    Δ = minimum residual capacity on P
    for each residual arc a on P:
        e = original edge associated with a
        if a is forward: f[e] += Δ
        else: f[e] -= Δ
```

**Correction · p.24** 课件 UPDATE_FLOW 框将原流量增减方向写反。按 pp.20–23 图示，走原边就加，走反边就在对应的**原边**上减。正向残量反而会减少，不要混淆这两个数组。

设最大流值为 $F$。邻接表实现需 $O((|V|+|E|)(F+1))$ 时间、$O(|V|+|E|)$ 空间。忽略孤点并设 $F\ge1$ 时即课件 $O(|E|F)$。该界依赖数值大小，属于伪多项式时间。容量为一般实数时，任意选路不保证有限步终止。

### Proof

Each increase is at most the available capacity, and each decrease is at most the old flow. Traversing a reverse arc has the same balance effect as sending additional flow in the direction traversed. Every internal path vertex therefore receives and sends the same net increment. The value rises by exactly $\Delta>0$.

With integral capacities and zero initial flow, all residual capacities and bottlenecks stay integral, so at most $F$ augmentations occur. Each search and update costs $O(|V|+|E|)$ including one final failed search. At termination let $S$ be the vertices reachable from $s$ in the residual graph. The sink lies outside $S$. A forward original arc leaving $S$ must be full and an arc entering $S$ must have zero flow, or a positive residual arc would leave $S$. Summing net outflow on $S$ cancels internal edges and gives $|f|=c(S,V\setminus S)$. Any other feasible flow has net outflow at most this capacity. Thus $f$ is maximum.

## Lemma 2 | A reachable-set cut achieves equality | 从残量可达集构造最小割 | 14, 25–26

If there is no residual $s$–$t$ path for $f$, then $S=\{v:s\leadsto v\text{ in }G_f\}$ gives a cut of capacity $|f|$. In particular the maximum flow value is at least the minimum cut capacity.

从源点做一次 BFS 或 DFS，只走正残量边。访问到的点在源侧，其余点在汇侧。正向满流与反向零流两件事都要证明，缺少后者不能从容量相等推出净流量相等。

### Proof open

For every original arc from $S$ to $T=V\setminus S$, any unused capacity would make its endpoint reachable, so the arc is saturated. For every original arc from $T$ into $S$, any positive flow would create a reverse residual arc leaving $S$, also impossible. As $t\notin S$, summing conservation on $S$ now gives $|f|=f(S,T)-f(T,S)=c(S,T)$.

A maximum flow exists because feasible flows form a nonempty closed bounded set and the objective is continuous. It has no augmenting path: pushing the positive bottleneck along such a path respects all capacities, preserves every internal balance and increases its value. Applying the preceding construction to this maximum flow gives a cut of the same value, which is at least the minimum cut capacity.

## Theorem | Max-flow min-cut theorem | 最大流最小割定理 | 10–14, 25–26

In a finite directed network with nonnegative finite capacities, the maximum $s$–$t$ flow value equals the minimum $s$–$t$ cut capacity. For a feasible flow $f$, the following are equivalent.

1. $f$ is maximum.
2. There is no augmenting path in $G_f$.
3. There exists an $s$–$t$ cut whose capacity equals $|f|$.

考试若要求证明定理，可以一段证明上界，另一段从最优流的残量图造出达到上界的割。该论证适用于实容量，无需依赖某种选路规则一定停机。

### Proof open

For every feasible flow and cut $(S,T)$, summing net outflow over $S$ cancels all internal arcs. Conservation gives $|f|=f(S,T)-f(T,S)\le c(S,T)$. Thus any flow equaling a cut capacity is maximum, and that cut is minimum.

If $f$ is maximum, a residual path would allow us to add its positive bottleneck on forward arcs and subtract it on the corresponding original arcs for reverse steps. All bounds and internal balances would remain valid while the value increased, a contradiction. Hence no residual path exists.

Conversely, if no such path exists, let $S$ be the vertices reachable from $s$ in $G_f$. Then $t\notin S$. All original arcs out of $S$ are saturated and all original arcs into $S$ carry zero flow, since either violation supplies a positive outward residual arc. Consequently $|f|=c(S,V\setminus S)$. This proves the equivalences. A maximum exists by compactness of the nonempty feasible flow set and continuity of its value, so the two optimal values are equal.

## Example | Augmenting path selection | 坏选路如何拖慢增广 | 27–39

Even with integer capacities the number of augmentations may depend on the numerical capacity bound. Consider arcs $s\to1$, $s\to2$, $1\to t$, $2\to t$ of capacity $M$ each and $1\to2$ of capacity 1, with $M$ a positive integer.

p.27–38 先练习利用反向边撤销一次分配，最终流值 5。p.39 把这种来回撤销用在一条容量 1 的边上。若走两条直达路径，只需 2 次。若交替绕行，要 **$2M$ 次**。输入写下 $M$ 只用约 $\log_2 M$ 位，按数值计的耗时可以很大。

### Proof

Push one unit along $s,1,2,t$, then one along $s,2,1,t$ using the reverse of $1\to2$. After each pair the middle flow returns to zero and each outer arc has gained one unit. The middle residual arc limits every augmentation to one. Repeating $M$ pairs fills all outer arcs, reaching the source capacity $2M$. In contrast the two paths $s,1,t$ and $s,2,t$ can each carry $M$ at once.

## Application | Maximum cardinality bipartite matching | 学生与物品的最大匹配 | 9, 40

Given a bipartite graph $(L,R,E)$, maximize the number of disjoint allowed pairs. Add a source, a sink and unit-capacity arcs as follows.

```
for u in L: add s → u
for (u,v) in E: add u → v
for v in R: add v → t
compute an integral maximum flow
return all middle arcs carrying 1
```

每人最多得一件，每件只能给一人，所以两端接容量 1。按 p.40 从上到下编号，课件给出的分配为 $(1,1),(3,4),(4,5),(5,2)$，共 4 对。右侧第 3、5 件都只能给第 4 人，因此不可能同时分出 5 件。

建图时间与空间 $O(|L|+|R|+|E|)$。用整数增广时，至多 $\min(|L|,|R|)$ 次成功，每次线性扫描新网络。

### Proof

A matching of size $k$ routes one unit through the source, the endpoints of each selected edge and the sink. Disjointness makes this feasible. Conversely, starting at zero with integer capacities, every positive bottleneck is integral and at least one, so augmentations remain integral and terminate. At termination, the source-reachable residual set has saturated outgoing arcs and zero incoming flow, certifying a cut equal to the flow value. The integral flow is therefore maximum. Unit capacities at the two outer layers and conservation ensure that no two used middle arcs share an endpoint. Their number equals the flow value, proving optimality in both directions.

## Application | Multi-source multi-sink maximum flow | 多源多汇与超级源汇 | 9, 41

Given disjoint source and sink sets with unrestricted nonnegative supplies and demands, maximize the total net amount transferred. Add a supersource $s$ and supersink $t$. Connect $s$ to each source and each sink to $t$. Use the corresponding supply or demand limit if specified, otherwise use a capacity at least the sum of all original capacities.

```
B = sum of original capacities
for x in sources: add s → x of capacity B
for y in sinks: add y → t of capacity B
solve single-source single-sink maximum flow
discard the added arcs
```

超级源点把每个起点的净供应记成一条入边，汇点同理。这里的大容量只需保证不形成新瓶颈。加点建图耗时和空间 $O(|V|+|E|)$，再加一次最大流计算。

### Proof

Extend any feasible multi-terminal flow by assigning each added source arc its vertex's net supply and each added sink arc its net demand. Each is bounded by the sum of original capacities and the new flow conserves at all old vertices. Its value equals the total transfer. Conversely, removing the artificial arcs leaves exactly their flows as supplies or demands, by conservation at the original terminals. Values are preserved in both directions, so the two maxima agree.

## Method · AI 补充 | Further flow reductions | 顶点容量、独立路径、路径覆盖与闭包 | 9

p.9 另列航空排班、棒球淘汰与带需求的循环流。下面补充同页几种常见建模方式，每种均先在线性规模内建网，再调用一次最大流或最小割。

- **Vertex capacities**. Split a constrained vertex into in and out copies. Direct incoming arcs to the former, outgoing arcs from the latter, with a single arc of the given vertex capacity between them.
- **Edge-disjoint paths**. Give every directed edge capacity one. An integral maximum flow counts the largest family of edge-disjoint $s$–$t$ paths. 内部顶点不能重复时再拆点限流。
- **Minimum vertex-disjoint path cover of a DAG**. Make a left and right copy of each vertex. For each original arc $u\to v$ add $u_L\to v_R$. The minimum number of paths covering each vertex exactly once, allowing singleton paths, is $|V|$ minus the maximum matching size.
- **Maximum-weight closure**. A selected vertex forces selection of all its successors. Connect the source to positive-weight vertices with capacity their weight, negative-weight vertices to the sink with capacity their absolute weight, and use implication arcs with capacity exceeding all positive weights combined. Take the original vertices on the source side of a minimum cut.

### Proof

Every unit passing a split vertex must cross the unique in-to-out arc. Conversely any original through-flow within the limit can be sent along it unchanged.

With unit capacities, zero-start augmentations preserve integrality and terminate because the value increases by at least one and source capacity is finite. When no residual path remains, reachable vertices give a cut with full outgoing and zero incoming flow, so the result is optimal. Delete positive-flow cycles without changing the value. In the remaining acyclic flow, follow one positive unit from source to sink and subtract it repeatedly. Conservation prevents an internal dead end and unit capacities prevent shared edges. Conversely disjoint paths yield a feasible flow.

A DAG path cover with $k$ paths uses $|V|-k$ arcs. Their copies form a matching since each vertex has at most one predecessor and one successor. A matching reverses to such arcs and acyclicity prevents cycles, yielding exactly $|V|-|M|$ paths. A matching itself is obtained by unit-capacity source-to-left, left-to-right and right-to-sink arcs: an integral flow selects disjoint middle arcs and each matching routes one unit per pair.

Finally, the empty closure costs the sum $W$ of all positive weights as a cut. A minimum cut cannot pay an implication capacity greater than $W$. Its source side is closed. For any closed set $X$ the only crossing costs are unselected positives and selected negative magnitudes, totaling $W-\sum_{v\in X}w(v)$. Minimizing that cost maximizes the closure weight.
