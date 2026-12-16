# NP 完全性证明 | Proving NP-Completeness

## Method | Roadmap for NP-completeness | 先写证书，再从已知难题归约 | 4, 6, 28

A decision problem is NP-complete precisely when it admits a polynomial-time verifier with polynomial-length certificates and every problem in NP reduces to it in polynomial time.

课件中的 $A\to B$ 表示 $A\le_p B$。主线是 CIRCUIT-SAT → SAT → 3-CNF-SAT → CLIQUE → VERTEX-COVER → HAM-CYCLE → TSP。支线有 3-CNF-SAT → SUBSET-SUM 和 CLIQUE → IND-SET。课件第 6 页红字强调，即便课堂只展开构造，试卷也要写出所有条件。

**答卷顺序。** 先交证书并说明两向验证，再写源问题、目标参数和构造。证明原实例有解当且仅当新实例有解，最后界定构造规模。若题面用严格大于 $k$，整数阈值换成至少 $k+1$。严格小于同理换成至多 $k-1$。

### Proof

Given a known NP-hard source $A$, any NP language reduces to $A$. Composing that map with a polynomial-time answer-preserving construction from $A$ to the target yields a reduction from the arbitrary NP language. The intermediate output length is at most polynomial, so the composition remains polynomial. This proves hardness, and the verifier proves membership.

## Definition | Literal, clause and 3-CNF-SAT | 文字、子句和三合取范式 | 5–6

A literal is a variable or its negation. A clause is a disjunction of literals. A conjunctive normal form (CNF) is a conjunction of clauses. Here a 3-CNF has exactly three distinct literals in every clause. 3-CNF-SAT asks whether such a formula has a satisfying assignment.

$x_1$ 与 $\neg x_1$ 是不同文字。第 5 页三个子句为

- $x_1\lor\neg x_1\lor\neg x_2$
- $x_3\lor x_2\lor x_4$
- $\neg x_1\lor\neg x_3\lor\neg x_4$

赋值 $(0,0,1,1)$ 时依次有 $\neg x_1,x_3,\neg x_1$ 为真，合取式成立。判定只需存在一个这样的赋值。

## Theorem · Algorithm | SAT to 3-CNF-SAT | 用局部约束避免公式膨胀 | 6–10

3-CNF-SAT is NP-complete. The transformation preserves satisfiability, allowing fresh auxiliary variables.

直接套分配律可能产生指数个项。按语法树给每个内部节点一个变量，根必须为真，局部连接词最多涉及三个变量，只需枚举至多八行真值表。

```
parse the formula with unary and binary gates
name each gate output with a fresh variable
emit a unit clause requiring the root to be true
for each gate
  for each inconsistent local truth-table row
    emit a clause false only on that row
remove duplicate literals and tautological clauses
pad every short clause with all sign combinations of fresh variables
return the conjunction of all resulting clauses
```

**补齐规则。** 两文字子句 $C$ 改成 $(C\lor p)\land(C\lor\neg p)$。单文字 $\ell$ 配新变量 $p,q$，将 $\ell$ 分别与 $p,q$ 的四种正负组合做 OR，再将四句合取。新变量要避开已有变量。

设语法树有 $N$ 个节点。每个节点至多检查八行，每个短子句至多扩成四句。按变量编号为一字计，构造时间和含输出的空间均为 $O(N)$。

### Proof open

A truth assignment is a polynomial certificate checked by scanning all clauses. To prove hardness, start with any SAT formula. Its Boolean syntax tree can use fan-in at most two. Each gate constraint uses at most three distinct variables. For every forbidden row form a disjunction containing the positive literal at each zero position and the negative literal at each one position. It excludes exactly that row. Their conjunction thus enforces the gate relation.

A true short clause satisfies all its padded copies. If false, every assignment of the padding variables falsifies the copy using the signs opposite to that assignment. Padding therefore preserves satisfiability. If the original formula is true, evaluate each gate and assign that value to its output variable. The root and all local constraints hold. Conversely, any satisfying assignment to the constructed formula obeys all gate relations. Induction up the tree forces the root to equal the original formula, and the root is required true.

Each node creates constantly many literals, clauses and auxiliary variables. Construction and storage are linear in the number of tree nodes in the indexed-symbol model, polynomial in bits. The source SAT is NP-hard since a polynomial verifier can be written as a polynomial sequence of local Boolean transitions with free certificate bits, one variable per wire, constraints for every gate and a true output. This proves the claim.

## Example | Truth table to CNF | 真值表手算和课件勘误 | 7–10

The clause for a forbidden truth-table row contains the complement of each bit assignment. Conjoining all such clauses is equivalent to negating the disjunction of all forbidden rows.

第 7 页原式为 $((x_1\to x_2)\lor\neg((\neg x_1\leftrightarrow x_3)\lor x_4))\land\neg x_2$。要求 $y_1=1$，再逐层约束。

- $y_1\leftrightarrow(y_2\land\neg x_2)$
- $y_2\leftrightarrow(y_3\lor y_4)$
- $y_3\leftrightarrow(x_1\to x_2)$
- $y_4\leftrightarrow\neg y_5$
- $y_5\leftrightarrow(y_6\lor x_4)$
- $y_6\leftrightarrow(\neg x_1\leftrightarrow x_3)$

**Correction.** 第 8–9 页右侧把 $y_3,y_6$ 内层运算都排成了 $\land$。按第 7 页原题与树图，前者应为 $\to$，后者应为 $\leftrightarrow$。例如 $x_1=x_2=0$ 时蕴含为真，合取为假。

### Proof

For $(y_1,y_2,x_2)$, the equality $y_1=y_2\land\neg x_2$ fails on exactly $111,101,100,010$. Negating the disjunction of those four conjunctions gives the following four clauses to be conjoined.

- $\neg y_1\lor\neg y_2\lor\neg x_2$
- $\neg y_1\lor y_2\lor\neg x_2$
- $\neg y_1\lor y_2\lor x_2$
- $y_1\lor\neg y_2\lor x_2$

Each clause is false on just its corresponding forbidden row. Thus their conjunction accepts exactly the four legal rows.

## Theorem · Algorithm | 3-CNF-SAT to CLIQUE | 从每个子句选一个相容的文字 | 11–15

A clique is a set of pairwise adjacent vertices. CLIQUE asks whether an undirected graph has a clique of size at least $k$. It is NP-complete.

每个子句都得贡献一个真文字。把一个文字的每次出现看成单独的点。同一句内不连边，跨句只要不互相否定就连边。将目标设为子句数，迫使团从每句恰取一点。

```
k ← number of clauses
create one vertex per literal occurrence
for each unordered pair of vertices
  if clauses differ and literals are not complementary
    add an edge
return (G, k)
```

原图子句依次为 $x_1\lor\neg x_2\lor\neg x_3$、$\neg x_1\lor x_2\lor x_3$、$x_1\lor x_2\lor x_3$。赋值 $(1,1,0)$ 时选第一句的 $x_1$，后两句各选 $x_2$，三个点成团。保留重复出现的位置十分重要。

共有 $3k$ 个点。按已编号的变量与符号作常数时间比较，枚举点对用 $O(k^2)$ 时间，输出邻接矩阵用 $O(k^2)$ 空间。

### Proof open

A certificate lists $k$ distinct vertices. Verify every pair is adjacent in polynomial time. For hardness start from a 3-CNF-SAT instance with $k$ clauses, a standard NP-hard source obtained by encoding SAT gates with constant-size truth-table constraints and padding short clauses with all sign combinations of fresh variables.

If the formula is satisfiable, select one true occurrence in each clause. They come from distinct clauses and two simultaneously true literals cannot be complementary. Thus all selected pairs are edges. Conversely, a clique of at least $k$ vertices uses at most one vertex per clause, hence exactly one from each. No pair of selected literals has opposite signs of the same variable. Assign each selected literal true and choose remaining variables arbitrarily. Every clause is satisfied. There are $3k$ vertices, $O(k^2)$ pair tests and $O(k^2)$ graph storage.

## Theorem · Algorithm | CLIQUE to VERTEX-COVER | 补图与顶点补集 | 16–19, 22

A vertex cover contains at least one endpoint of every edge. For a simple undirected graph on $n$ vertices and $0\le k\le n$, a clique of size at least $k$ in $G$ exists iff a cover of size at most $n-k$ exists in its complement $\overline G$. VERTEX-COVER is NP-complete.

取补图只翻转不同顶点间的邻接关系。取得到的团外顶点才是要交的覆盖，所以阈值也要换。第 22 页中 $u,v,x,y$ 在原图两两相邻。补图边为 $uw,vw,xw,vz,yz$，每条都碰到 $w$ 或 $z$。

```
if k > n, return (one edge, 0)
H ← empty graph on V
for all pairs u < v
  include uv in H exactly when uv is absent from G
return (H, n−k)
```

采用邻接矩阵，转换时间与含输出的空间均为 $O(n^2)$。当 $k>n$ 时输出一条边、预算为零的固定 No 实例。

### Proof open

A membership vector is a certificate. Count its selected bits and check that every edge has a selected endpoint. This takes $O(n+|E|)$ time. Reduce from the NP-complete CLIQUE problem, where a yes instance has at least $k$ mutually adjacent vertices. A clique $S$ contains no internal edge of the complement, so all complement edges touch $V\setminus S$, a cover of size at most $n-k$. Conversely, if $C$ covers the complement with at most $n-k$ vertices, no complement edge can join two vertices outside $C$. Thus those at least $k$ vertices are pairwise adjacent in $G$. Complementation takes $O(n^2)$ time and storage using a matrix. For $k>n$ output a fixed no instance. The equivalence and membership prove completeness.

## Theorem · 34-1 · Algorithm | CLIQUE to INDEPENDENT-SET | 独立集与三种等价表述 | 20–22

An independent set contains no adjacent pair. IND-SET asks whether there are at least $k$ such vertices. It is NP-complete.

对同一批点 $S$，下面三句话等价。① $S$ 在 $G$ 中是团。② $V\setminus S$ 在 $\overline G$ 中是顶点覆盖。③ $S$ 在 $\overline G$ 中是独立集。归约到独立集时只换图，参数仍为 $k$。

**原图小问。** 第 11、16、20 页的图有一个五点团、一个三角形、一条独立于这两组的边和一个剩余点。跨组边见习题页。最大团为 5，最小覆盖为 7，最大独立集为 4。

```
CLIQUE-TO-IND-SET(G, k)
  H ← empty graph on the same vertex set V
  for each unordered pair {u,v} with u ≠ v
    if uv is absent from G
      add uv to H
  return (H, k)
```

用邻接矩阵检查 $n(n-1)/2$ 对顶点，构造时间和含输出的空间均为 $O(n^2)$，其中 $n=|V|$。

### Proof

Given a set of $k$ distinct vertices, check the absence of every internal edge in polynomial time. Reduce the known NP-hard CLIQUE problem by returning $(\overline G,k)$ in $O(n^2)$ time and space. A pair is adjacent in $G$ exactly when it is nonadjacent in the complement. Thus a clique becomes an independent set and vice versa with identical vertices. Further, a set is independent exactly when every edge has an endpoint outside it, which says its complement is a cover. Both equivalences and the verifier establish the result.

In the eleven-vertex figure, any cover needs at least four vertices of the five-clique, two of the triangle and one of the separate edge. The seven marked vertices cover all edges, giving equality. Their four unmarked vertices form a largest independent set. All vertices outside the five-clique have degree below five, so none can belong to a six-clique.

## Theorem · Algorithm | HAM-CYCLE to TSP | 哈密顿回路与旅行商 | 23–27

A Hamiltonian cycle visits every vertex exactly once and returns to its start. Decision TSP asks whether a complete graph with encoded edge costs has such a tour costing at most $K$. It is NP-complete even for costs in $\{0,1\}$.

在源图中不存在的边，到了必须完全的目标图里，改成“一走就超预算”的边。构造如下。

```
for every unordered pair {u,v} of distinct vertices
  cost[u,v] ← 0 if uv is in G, else 1
return the complete cost graph with K = 0
```

第 24 页的原边为 $uv,uy,vy,vw,wz,zu$，走 $u,y,v,w,z,u$ 费用为零。第 23 页地图红线从 School 经 Gym、Planter's Farm、Snell's Farm、Movies 再回 School，合计 $10+8+20+7+10=55$。仅按图上道路，Snell's Farm 的两条路都必走，剩余两种次序费用为 28 和 39，故红线最优。

使用邻接矩阵判断原边是否存在，填入 $n(n-1)/2$ 个费用，时间和含输出的空间均为 $O(n^2)$。

### Proof open

A vertex permutation is a certificate. Check distinctness and all costs including the return edge, then compare the sum to $K$. This takes polynomial time. Reduce from HAM-CYCLE, the decision problem of whether an undirected graph contains a cycle through all vertices exactly once. On the same vertices assign cost zero to existing edges and one to all missing edges. An original Hamiltonian cycle uses only zero-cost edges and gives a feasible tour. Conversely, a tour of cost at most zero uses only zero-cost edges because every cost is nonnegative. Its edges, including the closing edge, therefore form a Hamiltonian cycle in the original graph. Filling the cost matrix takes $O(n^2)$ time and space, proving hardness from the given NP-complete source.

## Supplement · Algorithm | 3-CNF-SAT to SUBSET-SUM | 路线图支线的无进位构造 | 4, 28

**AI 补充。** 课件路线图列出该箭头，以下给出构造。A 3-CNF formula with $n$ variables and $m$ clauses reduces to a subset-sum instance with $2n+2m$ integers of $n+m$ decimal digits each.

前 $n$ 列要求每个变量真、假二选一，后 $m$ 列检查每个子句至少有一个真文字。第 $i$ 个变量的两行都在自身列填 1。在每个子句列，分别填入该取值能满足的文字个数。其余位置填零。每句另给两个只在本列取 1、2 的数。目标为前面全 1，后面全 4。

```
create 2n+2m rows of n+m zero digits
for each variable i
  set column i of both rows (i,true) and (i,false) to 1
for each clause j
  for each literal on variable i in clause j
    b ← truth value making this literal true
    increment digit n+j of row (i,b)
  set digit n+j of the two slack rows for j to 1 and 2
target ← n copies of digit 1 followed by m copies of digit 4
return (all rows interpreted as decimal integers, target)
```

以十进制数位为单位，初始化和写出所有行需要 $O((n+m)^2)$ 时间与空间。大整数不能当成一个固定长度的机器字。

### Proof

A variable column sums to at most two. A clause has three literal occurrences, each credited on only one of the two rows of its variable, so even with both slack rows its column sums to at most six. Thus no carry is possible. A satisfying assignment picks one row per variable and contributes one, two or three to each clause column. The slack digits can add three, two or one to reach four. Conversely, a subset hitting the target picks exactly one truth value per variable. A clause with zero true literals could receive at most three slack units and cannot reach four. Thus every clause is true. Writing the digits costs $O((n+m)^2)$ time and space with indexed occurrences. Addition verifies a proposed subset in polynomial time.

## Supplement · Algorithm | VERTEX-COVER to HAM-CYCLE | 路线图的边组件构造 | 4, 23, 28

**AI 补充。** 第 4 页和第 28 页列出归约方向，课件第 23 页直接使用 HAM-CYCLE 的 NP 完全性。这里补出连接两者的证明。A vertex cover of at most $k$ vertices can be encoded by $k$ paths in an undirected Hamiltonian cycle.

先去掉孤立点。无边或 $k\le0$ 或 $k$ 至少为剩余顶点数时，可直接判断并输出固定 Yes 图（三角形）或 No 图（三点链）。其余情况把至多 $k$ 的覆盖补成恰好 $k$ 个点。

1. 每条边 $xy$ 建两个横排 $x_1,\ldots,x_6$ 和 $y_1,\ldots,y_6$，排内相邻点连边。另连 $x_3y_1,x_4y_6,y_3x_1,y_4x_6$。每条边的编号独立。
2. 对原图每个点 $x$，将它参与的所有横排任意排序，从一排的 6 连到下一排的 1，串成一条链。
3. 新增 $k$ 个选择点，每个选择点都连到每条链的首尾。选入覆盖的点对应走过的链。未选端点那一排，借另一排绕过去走完。

```
if E is empty, return a triangle
remove isolated vertices
if k ≤ 0, return a three-vertex path
if k ≥ number of remaining vertices, return a triangle
H ← empty graph
for each edge e = {x,y}
  add two disjoint six-vertex paths X and Y to H
  add edges X3–Y1, X4–Y6, Y3–X1, Y4–X6
  append X to chain[x] and Y to chain[y]
for each remaining vertex v
  join position 6 to position 1 of each next row in chain[v]
add k selector vertices to H
for each selector and each chain
  connect the selector to both ends of the chain
return H
```

原图有 $n$ 个点、$m$ 条边。用邻接表时先花 $O(n+m)$ 时间删去孤立点，剩余 $n'$ 个点。每条边产生常数个点与边，选择点共接 $2kn'$ 条边。总时间与含输出的空间均为 $O(n+m+kn')$。

### Proof

A cyclic ordering verifies membership by checking uniqueness and all consecutive edges, including closure. For hardness, use the NP-hard decision problem asking for at most $k$ vertices incident to all edges. Given such a cover padded to $k$, traverse its $k$ chains in sequence, separated cyclically by the $k$ selectors. Where both endpoints are chosen, traverse each row straight. Where only $x$ is chosen, replace its middle edge by the detour from $x_3$ through $y_1,\ldots,y_6$ to $x_4$. Use the symmetric detour if only $y$ is chosen. Every gadget is visited exactly once per vertex.

Conversely, degree two at positions 2 and 5 forces both three-vertex end segments in each row. If the middle edge $x_3x_4$ is absent from a Hamiltonian cycle, $x_3y_1$ and $x_4y_6$ are forced. The other middle edge must then be present, since omitting it would close separate cycles on the two halves. This gives precisely the detour through the entire other row. The symmetric case is identical. With both middle edges present both rows run straight. Thus at least one row per edge is traversed end to end with outside connections. The links between successive rows propagate that choice along the whole chain. Each selected chain uses two selector incidences, and each selector has degree two on the cycle, so exactly $k$ chains are selected. Their original vertices cover every edge. The construction takes $O(|E|+k|V|)$ time and space with adjacency lists.
