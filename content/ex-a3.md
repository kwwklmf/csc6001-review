## A3 Q1 | Amortized Analysis of Discounts · 单调栈 | 11 | 1–2
(25 marks) **Background.** An online shop applies a promotion to every product in a catalog. Before displaying the final prices, its system must compute the discount for every product. The catalog order is fixed: changing the order would change which discounts apply.

**Discount rule.** There are $n\ge1$ products, with positive prices $p_1,\ldots,p_n$ listed in catalog order. Let $D_j=p_k$ for the smallest index $k>j$ with $p_k\le p_j$. If no such index exists, let $D_j=0$. In words, look to the right of product $j$ and stop at the first product costing no more than it. That product's price is the amount taken off product $j$'s price.

**Efficiency goal.** A direct approach handles each product separately: scan to its right until a qualifying price is found, or the catalog ends. If prices strictly increase, no product has a match. The searches then make $(n-1)+(n-2)+\cdots+1=n(n-1)/2$ price comparisons, giving $\Theta(n^2)$ time. These repeated scans become costly for a large catalog. The shop would like the total work to grow proportionally to $n$ instead.

**Algorithm to analyse.** The procedure below shares the work across products in one left-to-right scan. Stack $S$ holds the indices of products still waiting for a discount, with the most recently added index on top. A new price may settle several waiting discounts at once. Your task is to determine the total cost of this approach, even when processing one product involves many pops.

~~~
Set every discount Dj to 0 and start with an empty stack S.
for each product i = 1,…,n, from left to right:
    while S is not empty and its top product has price ≥ pᵢ:
        j ← Pop(S)     (remove the top waiting index)
        D[j] ← pᵢ      (product i supplies product j’s discount)
    Push(S,i)          (product i now waits for its own discount)
return all discounts D
~~~

**Example trace.** For prices $(8,4,6,2,3)$, the algorithm proceeds as follows. Stack entries are indices, listed from bottom to top. Each row ends by pushing the current index $i$.

| $i$ | $p_i$ | Action before pushing $i$ | Stack $S$ afterwards |
|---|---|---|---|
|1|8|No waiting product.|[1]|
|2|4|Pop 1 and set $D_1=4$.|[2]|
|3|6|No pop: $6>4$.|[2,3]|
|4|2|Pop 3 ($D_3=2$), then 2 ($D_2=2$).|[4]|
|5|3|No pop: $3>2$.|[4,5]|

At $i=4$, price 2 gives products 3 and 2 their discounts. Products 4 and 5 remain unmatched and keep discount 0, so the returned array is $D=(4,2,2,0,0)$.

**Cost model.** Each stack operation, array access, and comparison takes constant time. Charge 1 per push, per pop, and per in-loop discount assignment. Include initialization and loop tests separately in (c).

(a) **Correctness and an expensive iteration.** Explain why the algorithm computes every discount correctly. Include the cases of equal prices and products with no qualifying product to their right. For any integer $k\ge1$, give a sequence of $k+1$ positive prices that causes $k$ pops in the final iteration. State the charged cost of that iteration. (7 marks)

(b) **Aggregate analysis.** Use the aggregate method to analyse all $n$ iterations together. Count the total number of pushes, and bound the total numbers of pops and in-loop discount assignments. Prove that the total charged cost is at most $3n$, and hence that the amortized charged cost per iteration is at most 3. Here, amortized cost means the total cost divided by $n$. No probability distribution on the input is assumed. (12 marks)

(c) **Total time and space.** Starting from the aggregate bound in (b), include initialization and all loop-condition checks to prove that the total running time is $\Theta(n)$. Give tight worst-case space bounds for the stack alone and for all auxiliary storage, including $D$ but excluding the input. Explain why the nested while loop does not make the total running time quadratic. (6 marks)
### Solution
**(a) 正确性与最贵的一轮（7 分）**

**怎么想到用单调栈？** 扫到价格 $p_i$ 时，它可以给前面所有「还在等折扣，且价格至少为 $p_i$」的商品打折。若等待的商品按价格从小到大放进栈里，要处理的就恰好是栈顶连续的一段。

**正确性。** 处理完前 $i$ 个商品后，保持下面三个条件：

1. 栈里正好是前 $i$ 个商品中，到目前为止还没找到合格右侧商品的下标。
2. 栈里的商品价格从底到顶**严格递增**。
3. 已经出栈的商品，其折扣已经设为右侧第一个合格商品的价格。

开始时 $i=0$，栈为空，三个条件成立。假设处理第 $i$ 个商品前条件成立。因为栈中价格递增，所有满足 $p_j\ge p_i$ 的待处理商品 $j$ 都在栈顶连续的一段。while 会把它们全部弹出。每个被弹出的 $j$ 先前一直在等，说明 $j+1,\ldots,i-1$ 里没有合格商品。现在 $p_i\le p_j$，所以 $i$ 就是**最靠左的合格位置**，赋值 $D_j=p_i$ 正确。价格相等时也满足 while 的条件，所以相同价格会被正常处理。

弹完后，留下的商品价格全都小于 $p_i$，因此它们继续等待。当前商品 $i$ 也要等它右边的商品，所以把 $i$ 压栈，价格仍严格递增。三个条件继续成立。

扫描结束后，栈中剩下的商品右边没有合格商品，折扣仍是初值 0。其余商品已拿到正确折扣。

**怎样让最后一轮恰好弹 $k$ 个？** 对任意 $k\ge1$，取 $k+1$ 个价格 $(2,3,\ldots,k+1,1)$。前 $k$ 个价格严格递增，都留在栈里。最后价格为 1，比栈中所有价格都低，触发 $k$ 次出栈和 $k$ 次折扣赋值，最后还要压入当前商品一次。按题目规定，这一轮计费为
$$
k+k+1=2k+1.
$$

**(b) 聚集法（12 分）**

**怎么避免把最贵的一轮乘以 $n$？** 给每个出栈动作配对到它先前的那次入栈。商品弹出以后不会再进入栈，同一次入栈最多支持一次出栈。

| 基本动作 | 全部 $n$ 轮的次数 |
|---|---:|
| 压入下标 | 恰好 $n$ 次，每个下标只在扫描到自己时压入 |
| 弹出下标 | 记为 $P$ 次，且 $P\le n$ |
| while 内写入折扣 | 恰好 $P$ 次，每次出栈对应一次赋值 |

每次动作计 1，所以任意价格序列的总计费为
$$
n+2P\le3n.
$$
因此每轮的摊还计费至多为 $(3n)/n=3$。这是对任意输入的上界，计算中没有用到价格的概率分布。

**(c) 真实总时间与辅助空间（6 分）**

设第 $i$ 轮弹了 $t_i$ 次。while 条件在每次成功进入循环前检查一次，最后再检查一次才退出，所以这一轮检查 $t_i+1$ 次。整个算法共有
$$
\sum_{i=1}^n(t_i+1)=P+n\le2n
$$
次 while 条件检查。每次检查最多做常数次栈操作、数组读取和比较。外层 for 的检查及下标更新耗时 $O(n)$，初始化 $D$ 耗时 $\Theta(n)$，(b) 中的实际栈操作与赋值合计 $O(n)$。因此总时间为 $O(n)$。又因为初始化和扫描需要 $\Omega(n)$ 时间，总时间是 **$\Theta(n)$**。while 的全部成功迭代一共只有 $P\le n$ 次，这就是嵌套循环仍为线性的原因。

栈最多存 $n$ 个下标。价格严格递增时，一次都不会出栈，最后存满 $n$ 个下标，所以**栈的最坏空间是 $\Theta(n)$**。计入 $D$ 的 $n$ 个位置和常数个临时变量，**辅助空间仍为 $\Theta(n)$**，不含输入价格数组。

## A3 Q2 | Deleting Vertices to Remove Cycles · 归约 | 12,13,14 | 3–4
(35 marks) **Background: bipartite graphs.** A graph $H=(U,F)$ is bipartite if its vertices can be split into two disjoint sets $L$ and $R$, with $U=L\cup R$, so that every edge has one endpoint in $L$ and the other in $R$. There are no edges within either set. Not every possible edge between $L$ and $R$ has to be present. The pair $(L,R)$ is called a bipartition.

**Decision problem.** In Bipartite Cycle Deletion, we are given a simple undirected bipartite graph $H=(U,F)$, its bipartition $(L,R)$, and a nonnegative integer $k$. Can we delete at most $k$ vertices so that the remaining graph has no cycles?

Deleting a vertex also removes all edges incident to it. For a deletion set $D\subseteq U$, write $H-D$ for the remaining graph. Vertices may be deleted from either side of the bipartition. A graph with no cycles is called a forest. It need not be connected.

**Example (budget $k=1$).** All edges run between the two sets, yet $H$ contains the cycle $u_1,v_1,u_2,v_2,u_1$. Deleting $u_2$ removes its three incident edges and leaves no cycles. Thus this instance has answer yes for $k=1$.

图中 $L=\{u_1,u_2,u_3\},R=\{v_1,v_2,v_3\}$，邻接表为 $u_1:v_1,v_2$，$u_2:v_1,v_2,v_3$，$u_3:v_3$。

Recall Vertex Cover: given a simple undirected graph $G=(V,E)$ and a nonnegative integer $k$, decide whether we can select at most $k$ vertices so that every edge has at least one selected endpoint. You may use the fact that Vertex Cover is NP-complete.

**Given construction.** Start with the graph $G$ and integer $k$ from a Vertex Cover input. Construct a new graph $H=(U,F)$ by keeping all vertices of $G$, but none of its edges. For each edge $e=\{u,v\}\in E$, introduce two new vertices $a_e,b_e$ and add the four edges

$$\{u,a_e\},\quad\{a_e,v\},\quad\{v,b_e\},\quad\{b_e,u\}.$$

Thus each original edge is replaced by the four-cycle $u,a_e,v,b_e,u$. The new vertices $a_e,b_e$ are used only for edge $e$. Different edges receive different new vertices. We call them the private vertices for $e$. Add no other edges. The bipartition of $H$ is $X=V,\ Y=\{a_e,b_e:e\in E\},\ U=X\cup Y$. Use the same integer $k$ in the new problem: at most $k$ vertices may be deleted from $H$.

**Figure 1: the edge gadget.** The edge $\{u,v\}$ is omitted from $H$, and both endpoints lie in $X$. The two new vertices lie in $Y$. Original vertices may occur in several gadgets, but $a_e,b_e$ belong only to this edge's gadget. The budget stays $k$.

All edges of $H$ run between $X$ and $Y$. The construction has $|V|+2|E|$ vertices and $4|E|$ edges and takes polynomial time.

**Your task.** Prove that Bipartite Cycle Deletion is NP-complete. Parts (b) and (c) establish that $G$ has a vertex cover of size at most $k$ if and only if deleting at most $k$ vertices from $H$ can remove all cycles.

(a) **Membership in NP.** Describe a certificate for a yes-instance of Bipartite Cycle Deletion and explain how to verify it in polynomial time. (4 marks)

(b) **From a vertex cover to a deletion set.** Suppose $C\subseteq V$ is a vertex cover of $G$ with $|C|\le k$. Prove that deleting $C$ from the constructed graph $H$ removes every cycle. (11 marks)

(c) **From a deletion set to a vertex cover.** Suppose $D\subseteq U$, $|D|\le k$, and $H-D$ has no cycles. Show how to construct a vertex cover $C\subseteq V$ of $G$ with $|C|\le|D|$. The set $D$ may contain both original vertices and private vertices, so your construction must handle both. Use (a), (b), and this result to conclude that Bipartite Cycle Deletion is NP-complete. (20 marks)
### Solution
**(a) 证明问题属于 NP（4 分）**

**证书**是一份删除清单 $D$。可以给每个顶点用一位记录删或不删，所以长度为 $\lvert U\rvert$ 位。拿到题目和清单后，验证器做两步：

1. 检查清单格式，并数一下被标为删除的点是否至多有 $k$ 个。
2. 对剩余图 $H-D$ 做 DFS 检测环。遍历每个未删除的连通分量。无向图的 DFS 中，若遇到已访问且不是当前顶点父节点的邻居，就检测到环。

用邻接表实现时，标记和遍历图的工作是 $O(\lvert U\rvert+\lvert F\rvert)$，计入读取和比较预算 $k$ 也仍是输入长度的多项式。合法的删除清单会通过，且只有满足预算并使剩余图无环的清单才会通过，所以问题属于 **NP**。

**(b) 从顶点覆盖得到删除集合（11 分）**

假设原图有顶点覆盖 $C\subseteq V$，大小至多 $k$。把同一批原顶点 $C$ 从 $H$ 中删掉，花费仍至多 $k$。

**为什么删掉以后所有环都没了？** 对任意原边 $e=\{u,v\}$，$C$ 至少包含 $u,v$ 中的一个。私有顶点 $a_e,b_e$ 原本各有两个邻居，恰好是 $u,v$，因此删掉 $C$ 后，每个私有顶点最多只剩一个邻居。另一方面，任何环都要经过私有顶点，因为 $H$ 中的每条边都连接一个原顶点与一个私有顶点。而一个点要处在环上，必须有两个不同的环上邻居。两条事实合在一起，说明 $H-C$ 无环。

**为什么要检查私有顶点的度数？** 几个四环能通过原顶点拼成更长的环。例如原图是三角形 $u,v,w$ 时，即使删掉每条原边的 $b_e$，使每个四环都被打断，仍然留下 $u\to a_{uv}\to v\to a_{vw}\to w\to a_{wu}\to u$ 这条六环。上面的度数证明同时排除了这种环。

**(c) 从删除集合还原顶点覆盖，并得出 NP-complete（20 分）**

已知删掉 $D\subseteq U$ 后 $H-D$ 无环，且 $\lvert D\rvert\le k$。我们需要在**原图**中造一份顶点覆盖 $C$。按 $D$ 中的点逐个处理。

- 若它是原顶点，直接加入 $C$。
- 若它是某条原边 $e=\{u,v\}$ 的私有点 $a_e$ 或 $b_e$，就在 $u,v$ 中任选一个加入 $C$。重复加入同一个点只算一次。

每个删除点最多贡献一个原顶点，所以 $\lvert C\rvert\le\lvert D\rvert\le k$。

**为什么每条原边都被覆盖？** 任取原边 $e=\{u,v\}$。它对应的四环 $u,a_e,v,b_e,u$ 必须至少有一个点在 $D$ 里，否则这四个点和四条边全都还在，$H-D$ 就仍有环。

- 如果删掉的是 $u$ 或 $v$，该端点直接进了 $C$，原边 $e$ 被覆盖。
- 如果 $u,v$ 都没删，那么 $D$ 必然删了 $a_e,b_e$ 中至少一个。处理这个私有点时，我们会把 $e$ 的一个端点加入 $C$，原边仍被覆盖。

例如，原图是 $u-v-w$，删除集合 $D=\{a_{uv},w\}$。删去 $a_{uv}$ 以后，第一条原边对应的四环只剩一条路径。删去 $w$ 以后，第二条原边的两个私有点都只连到 $v$，整个剩余图无环。将 $a_{uv}$ 换成端点 $v$，并保留 $w$，就得到原图的顶点覆盖 $\{v,w\}$。

**归约结论。** (b) 和 (c) 共同证明
$$
(G,k)\text{ 是 Vertex Cover 的 Yes 实例}
\iff
(H,k)\text{ 是 Bipartite Cycle Deletion 的 Yes 实例}.
$$
$H$ 有 $\lvert V\rvert+2\lvert E\rvert$ 个顶点与 $4\lvert E\rvert$ 条边。按原边逐条构造即可，构造时间和输出长度都是输入长度的多项式。因为 Vertex Cover 已知是 NP-complete，这个归约证明 Bipartite Cycle Deletion 是 NP-hard。结合 (a) 证明它在 NP，得到 **Bipartite Cycle Deletion 是 NP-complete**。

## A3 Q3 | Covering Points with Unit Squares · 网格近似 | 15 | 5–6
(25 marks) **Problem.** Given $n\ge1$ points in the plane, cover all of them using as few unit squares as possible. Every square must have side length 1 and sides parallel to the coordinate axes. It may be placed anywhere and may overlap other squares. A point on a square's boundary is covered. Let OPT be the minimum number of squares needed.

**Grid algorithm.** Draw vertical and horizontal grid lines at every integer coordinate. Assign each point $(x,y)$ to the cell with index $(i,j)=(\lfloor x\rfloor,\lfloor y\rfloor)$, where $\lfloor t\rfloor$ is the greatest integer no larger than $t$. Thus cell $(i,j)$ contains points with $i\le x<i+1$ and $j\le y<j+1$. This rule assigns a point on a grid line to the cell on its right or above, so every point has exactly one cell index.

For each distinct cell index $(i,j)$ assigned to at least one input point, output the closed unit square $Q_{i,j}=[i,i+1]\times[j,j+1]$.

Let ALG be the number of squares returned. The algorithm uses the fixed grid, but the optimal solution may place its squares anywhere.

**Illustration.** $A=(0.4,0.4)$, $B=(1,0.4)$, $C=(1,1)$, and $D=(1.6,1)$. On grid lines, $B$ belongs to the cell on its right, $D$ to the cell above it, and $C$ to the upper-right cell. The algorithm returns $Q_{0,0},Q_{1,0}$, and $Q_{1,1}$. The right panel shows just one returned square: its closed boundary covers $B$ and $C$, even though neither is assigned to cell $(0,0)$.

(a) **Feasibility and implementation.** Explain why the algorithm covers every input point for any input. Describe an $O(n\log n)$ implementation by sorting the cell indices. Assume that taking a floor and comparing two coordinates each take $O(1)$ time. (7 marks)

(b) **Approximation guarantee.** Prove that $\mathrm{ALG}\le4\mathrm{OPT}$. In other words, the algorithm is a 4-approximation: it always uses at most four times the minimum possible number of squares. (10 marks)

**Hint.** Consider the points covered by one square in an optimal solution. How many different grid-column indices can these points have? How many different grid-row indices?

(c) **An example attaining the bound.** Give a set of four points for which the grid algorithm uses four squares, but one suitably placed unit square covers all four points. Give the point coordinates, describe the one-square cover, and justify ALG = 4 and OPT = 1. Thus the factor 4 in (b) cannot be reduced for this algorithm. (8 marks)
### Solution
**(a) 覆盖正确性与排序实现（7 分）**

对任意输入点 $(x,y)$，令 $i=\lfloor x\rfloor$、$j=\lfloor y\rfloor$。由 floor 的定义，
$$
i\le x<i+1,\qquad j\le y<j+1.
$$
因此这个点在输出的闭方形 $[i,i+1]\times[j,j+1]$ 内。每个点都会触发其所属格子的输出，因此所有点都被覆盖。

例如，原题四个点 $(0.4,0.4),(1,0.4),(1,1),(1.6,1)$ 分别归入 $(0,0),(1,0),(1,1),(1,1)$。算法输出三个方形。闭方形 $[0,1]\times[0,1]$ 同时也盖住 $(1,0.4)$ 和 $(1,1)$，这两个点的格子编号仍由 floor 唯一决定。

**实现。** 先对每个点计算格子索引，按第一坐标、再按第二坐标排序。顺着排好的列表走，只在编号与上一个不同的时候输出方形。计算索引与扫描各花 $O(n)$，排序用 $O(n\log n)$。按照题设的常数时间取 floor 和比较模型，总时间为 **$O(n\log n)$**（$n=1$ 时为常数时间）。

**(b) 证明 $\mathrm{ALG}\le4\mathrm{OPT}$（10 分）**

**怎么把网格算法的数量和最优值连起来？** $\mathrm{ALG}$ 数的是被分入了点的格子，$\mathrm{OPT}$ 数的是最优方形。选定一个最优解，算它的**一个**方形最多能为 $\mathrm{ALG}$ 贡献几个格子。

取最优解的任意一个方形 $[a,a+1]\times[b,b+1]$。它覆盖的点满足 $a\le x\le a+1$，所以
$$
\lfloor a\rfloor\le\lfloor x\rfloor\le\lfloor a+1\rfloor
=\lfloor a\rfloor+1.
$$
因此这些点最多有两种列号。纵坐标同理最多有两种行号，所以这个方形里的所有输入点最多被分到 $2\times2=4$ 个不同格子。这一计算包含边界上的点，因为两端都允许等号。

现在把每个输入点交给一个盖住它的最优方形。每个最优方形接到的点最多贡献四个格子，所有被占用的格子都至少被某一个方形贡献。把每个方形贡献的格子数相加，可能会把同一个格子数两次，但这仍给出上界：
$$
\mathrm{ALG}\le\underbrace{4+\cdots+4}_{\mathrm{OPT}\text{ 个方形}}=4\mathrm{OPT}.
$$
结合 (a) 的可行性和多项式时间，这个网格算法是 **4-近似算法**。

**(c) 给出正好达到 4 倍的例子（8 分）**

**怎样想到四个点摆在哪里？** 找到两条整数网格线的交点，例如 $(1,1)$，在它周围四个角各放一个靠近交点的点。这样它们属于四个格子，同时彼此足够接近。

| 输入点 | floor 得到的格子编号 |
|---|---|
| $(3/4,3/4)$ | $(0,0)$ |
| $(3/4,5/4)$ | $(0,1)$ |
| $(5/4,3/4)$ | $(1,0)$ |
| $(5/4,5/4)$ | $(1,1)$ |

四个编号都不同，所以 $\mathrm{ALG}=4$。一个轴对齐单位方形 $[1/2,3/2]\times[1/2,3/2]$ 覆盖了全部四点。点集非空，至少要用一个方形，因此 $\mathrm{OPT}=1$。这个输入达到比值 $4/1=4$，所以该网格算法的保证因子 **4 是紧的**。

## A3 Q4 | A Random Stopping Time · 几何等待与尾界 | 16 | 7
(15 marks) **Background.** Imagine a simulation that needs $r$ usable input samples. A randomized sampling subroutine generates one candidate and checks whether it satisfies a fixed validity condition. If the candidate is usable, we keep it. Otherwise, we discard it and try again. We want to understand the total time needed to collect enough usable samples.

**Model and stopping rule.** Each call uses fresh randomness. Independently of all other calls, it produces a usable sample (a success) with probability $1/4$ and fails with probability $3/4$. Each complete call costs one unit, whether it succeeds or fails. Start with no samples and stop immediately upon obtaining the $r$th usable sample, where $r\ge1$ is a given integer. Count successful calls, not distinct sample values: repeated usable values count separately. Let $T$ be the total number of calls, including all failed calls and the final successful call. Thus the target $r$ is fixed, whereas the running time $T$ depends on the random outcomes.

**One possible run ($r=3$).** The 2nd, 5th, and 8th calls succeed. The third usable sample arrives on call 8, so this run costs 8 units and makes no further calls. Other runs with the same target may stop earlier or later.

~~~
Call      1 2 3 4 5 6 7 8
Outcome   F S F F S F F S
Usable    0 1 1 1 2 2 2 3
~~~

You may use the tail-sum identity $E[Z]=\sum_{j=0}^{\infty}\Pr[Z>j]$ for a positive-integer-valued waiting time, and the Chernoff bound
$$\Pr[Y\le(1-\varepsilon)\mu]\le\exp(-\varepsilon^2\mu/2),\quad0<\varepsilon<1,$$
for a sum $Y$ of independent Bernoulli variables with mean $\mu>0$.

(a) Prove $E[T]=4r$. Explain why no finite deterministic worst-case bound exists, despite this finite expectation. (8 marks)

(b) Prove $\Pr[T>8r]\le e^{-r/4}$. **Hint.** Count successes among the first $8r$ calls and relate this count to the stopping event. (7 marks)
### Solution
**(a) 证明 $E[T]=4r$，并分析确定性最坏时间（8 分）**

**怎么算期望？** 把整个过程切成 $r$ 段。第一段等到第一个成功，第二段从下次调用开始等到第二个成功，以此类推。每段都包含末尾那次成功。

令 $W_j$ 是第 $j$ 段的调用次数，则
$$
T=W_1+\cdots+W_r.
$$
对任意整数 $s\ge0$，$W_j>s$ 表示这一段的前 $s$ 次调用全都失败。之前的成功在哪一次发生不会改变之后各次调用的成功概率和独立性，所以
$$
\Pr(W_j>s)=\left(\frac34\right)^s.
$$
题目给的尾和公式把「等待超过 $s$ 次」的概率加起来，得到
$$
E[W_j]=\sum_{s=0}^{\infty}\Pr(W_j>s)
=\sum_{s=0}^{\infty}\left(\frac34\right)^s
=\frac{1}{1-3/4}=4.
$$
由期望的线性性，
$$
E[T]=\sum_{j=1}^{r}E[W_j]=4r.
$$

**为什么仍然没有有限的确定性最坏上界？** 任给一个有限整数 $M$，前 $M$ 次全部失败的概率是 $(3/4)^M>0$。一旦发生，前 $M$ 次还一次都没有成功，因而 $T>M$。所以再大的固定上界 $M$ 都可能被超过。有限的期望描述的是平均调用次数。

**(b) 证明 $\Pr(T>8r)\le e^{-r/4}$（7 分）**

**怎么算超时概率？** 期望那一问按两次成功之间的等待来分段。这一问已经给了一个固定截止点 $8r$。只需要问：**到了第 $8r$ 次，已经成功了几次？**

可以想象先生成一整串独立调用结果，程序实际只读取到第 $r$ 次成功为止。令 $X_i$ 表示预先生成的第 $i$ 次结果是否成功，成功记 1，失败记 0。令
$$
Y=\sum_{i=1}^{8r}X_i
$$
为前 $8r$ 次的成功次数。若第 $8r$ 次刚好带来第 $r$ 个成功，$T=8r$。所以**严格超时**正好对应成功数**严格少于** $r$：
$$
\{T>8r\}=\{Y<r\}.
$$

$Y$ 是 $8r$ 个独立的 0/1 随机变量之和，均值为 $\mu=8r\cdot(1/4)=2r$。题目给出的 Chernoff 下尾界是
$$
\Pr(Y\le(1-\varepsilon)\mu)\le\exp(-\varepsilon^2\mu/2),
\qquad 0<\varepsilon<1.
$$
要把阈值写成 $r=(1-\varepsilon)\cdot2r$，就取 $\varepsilon=1/2$。代入得到
$$
\begin{aligned}
\Pr(T>8r)
&=\Pr(Y<r)\\
&\le\Pr(Y\le r)\\
&\le\exp\!\left(-\frac{(1/2)^2\cdot 2r}{2}\right)\\
&=e^{-r/4}.
\end{aligned}
$$

