# 并查集与最小生成树 | Union-Find Data Structure

## Definition | Disjoint sets and representatives | 不相交集合与代表元 | 3–4

A disjoint-set structure maintains pairwise disjoint nonempty dynamic sets. Each set has a representative that is one of its members. Two elements have the same representative exactly when they belong to the same set.

- **Make-Set(x)** creates the singleton containing a previously absent element $x$.
- **Find-Set(x)** returns the representative of the set containing $x$.
- **Union(x,y)** replaces the two sets containing $x,y$ by their union if they differ. A representative of the merged set is selected.

设 $m$ 为总操作数，$n$ 为其中的 Make-Set 次数。代表元只需在同一时刻保持一致，无须是最小元素。合并后可以变，普通查找不改变集合。

**Correction · p.4** 课件写 “at least $n-1$”。成功合并次数至多为 $n-1$。只有最终恰为一个集合时才达到该数。允许对同一集合重复调用 Union 时，调用次数可以更多。

### Proof

Each Make-Set increases the number of sets by one. Every successful Union decreases it by one, and every Find or redundant Union leaves it unchanged. With $n>0$ insertions and $k$ final sets, there were exactly $n-k\le n-1$ successful unions.

## Algorithm | Connected components | 连通分量与在线查询 | 5

In an undirected graph, make one set per vertex and unite the endpoints of each edge. Two vertices are connected exactly when their representatives agree.

```
for v in V: Make-Set(v)
for (u,v) in E:
    if Find-Set(u) ≠ Find-Set(v):
        Union(u,v)
Same-Component(u,v):
    return Find-Set(u) = Find-Set(v)
```

只问一次连通性可用 BFS 或 DFS。若边逐条到达、过程中反复查询，保留并查集即可。普通并查集不能直接处理删边后分裂。使用按秩合并与路径压缩，$e$ 条边和 $q$ 个查询总计 $O((n+e+q)\alpha(n))$ 时间，额外空间 $O(n)$。

### Proof

Initially each vertex is an isolated component. Adding an edge within a component changes nothing. Adding one between distinct components joins exactly those two, just as Union does. Induction on the processed edges proves the invariant and hence the query result. Each edge and each query uses a constant number of set operations. Each vertex occupies a constant number of words.

## Example | Linked-list implementation | 链表实现与平方代价反例 | 6–8

Each set is a linked list with head and tail pointers. Every node stores a value, a next pointer and a pointer to the representative, taken to be the head. Make-Set and Find-Set take $O(1)$ time. Appending the list of $x$ to the list of $y$ costs $\Theta(|S_x|)$ for distinct sets.

```
A = list(x), B = list(y)
if A = B: return
B.tail.next = A.head
B.tail = A.tail
for z in A: z.rep = B.head
```

在 p.7 把 `c,h,e` 接到 `f,g` 后面，必须重写 3 个指针。若每次都把已经很长的一串接到新单点之后，接链动作虽快，重写指针会非常慢。存储 $O(n)$，遍历只需常数额外变量。

### Proof

Only members of the appended list change representatives, and each must receive the new head pointer. Starting with $n$ singletons, perform Union$(x_i,x_{i+1})$ for $i=1,\ldots,n-1$. The first argument then belongs to the growing set of size $i$. The total number of updates is $\sum_{i=1}^{n-1} i=n(n-1)/2$. The $2n-1$ operations cost $\Theta(n^2)$, or $\Theta(n)$ on average.

## Result | Weighted-union heuristic | 小链表接到大链表 | 9–11

With list sizes maintained and the shorter list always appended to the longer, a sequence of $m$ operations including $n$ Make-Set operations costs $O(m+n\log n)$ time and $O(n)$ space.

```
if size(A) > size(B): swap(A,B)
append A to B and redirect every member of A
size(B) += size(A)
```

p.10 改把 `f,g` 接在 `c,h,e` 后，只改两个代表指针。摊还证明不要盯着一次合并，改为问一个元素一生能改多少次代表元。

### Proof open

Fix an element $x$. Whenever its representative pointer is rewritten, its current list is appended to a list at least as large. Its new set size is therefore at least twice its previous size. Starting at one, after $k$ updates its set contains at least $2^k$ elements. Since the size is at most $n$, $k\le\lfloor\log_2 n\rfloor$. Summing over all elements gives at most $n\lfloor\log_2 n\rfloor$ rewrites. All remaining work costs constant time per operation, proving the bound.

## Algorithm | Disjoint-set forests | 父指针森林与退化链 | 12–13

Represent each set by a rooted tree whose root is its representative. Each root points to itself. A basic Find walks to the root. Linking two known distinct roots takes constant time.

```
Make-Set(x): p[x] = x
Find(x):
    while x ≠ p[x]: x = p[x]
    return x
Union(x,y):
    a = Find(x), b = Find(y)
    if a ≠ b: p[a] = b
```

一次 Find 访问深度加一个节点。p.13 的 $O(1)$ 指已知两棵树的根时改一条父指针。若输入是任意元素，Union 还要找两次根。Make-Set 用时 $O(1)$，树高为 $h$ 时 Find 和 Union 最坏用时 $O(h+1)$，退化可达 $O(n)$。父指针数组 $O(n)$，迭代查找额外空间 $O(1)$。

### Proof

Every path ends at exactly one root, so root equality tests membership. Linking distinct roots creates no cycle and makes precisely the members of both trees reach the same root. Repeatedly linking the current root under a fresh singleton gives height $n-1$. Without compression, $n$ searches from the deepest node then cost $\Theta(n^2)$.

## Algorithm | Union by rank and path compression | 按秩合并与路径压缩 | 14–18

Rank is initially zero and upper-bounds subtree height. Link a smaller-rank root under a larger-rank root. When the ranks tie, choose one root as parent and increment only its rank. During Find, redirect every visited nonroot directly to the root.

```
Make-Set(x):
    p[x] = x
    rank[x] = 0
Find-Set(x):
    if x ≠ p[x]:
        p[x] = Find-Set(p[x])
    return p[x]
Union(x,y):
    a = Find-Set(x), b = Find-Set(y)
    if a = b: return
    if rank[a] > rank[b]: swap(a,b)
    p[a] = b
    if rank[a] = rank[b]: rank[b] += 1
```

按秩控制新树高度，压缩则让以后查找沿途节点更快。p.17 的 `9→6→3→1→0`，查找 9 后，9、6、3、1 均直接指向 0。未在路径中的 8 仍指向 6。压缩后不重算秩。Make-Set 用时 $O(1)$。Find 和 Union 单次最坏时间 $O(\log n)$。两种优化合用，含 $n$ 次建集的 $m$ 次操作总时间 $O(m\alpha(m,n))$，总存储 $O(n)$，递归栈至多 $O(\log n)$，两次迭代走路径可只用常数变量。

### Proof

Inductively, parent ranks strictly exceed child ranks. Linking unequal ranks preserves this, and increasing the winner's rank on a tie establishes it. A higher ancestor therefore has strictly larger rank, so compression also preserves the inequality. Redirecting a node to the same tree's root changes neither membership nor representative. Every root of rank $r$ has at least $2^r$ members: the claim starts with singleton trees and an increase from $r$ to $r+1$ requires merging two trees of rank $r$. Thus the highest rank is at most $\lfloor\log_2 n\rfloor$ and strictly increasing ranks bound every path length.

## Optional · Properties 1–7 | Rank invariants | 秩的七条性质 | 19

For union by rank with path compression, with a fixed tie-breaking rule:

1. Compression leaves the roots, ranks and set memberships unchanged relative to the same operations without compression.
2. A nonroot has strictly smaller rank than its parent.
3. A nonroot's rank never changes again.
4. Whenever a parent pointer changes, the new parent has strictly greater rank than the previous parent.
5. A rank-$k$ root has at least $2^k$ elements in its tree.
6. No rank exceeds $\lfloor\log_2 n\rfloor$.
7. For integer $r\ge0$, at most $n/2^r$ nodes have rank $r$.

课件单列 union-by-rank 的 Properties 1–5 对应上表 2–6。第 5 条谈的是根所在的整棵树，压缩后不能据此断言任意非根仍有这么多后代。p.19 的指数应读作 $2^k$ 和 $2^r$。

### Proof

Compression changes only paths within a tree, preserving the root. The next link therefore sees the same roots and ranks with or without compression. Only a winning root can gain rank. A link gives the losing root a strictly higher-ranked parent, increasing the winner's rank on a tie. A shortcut skips at least one strictly increasing rank step whenever the pointer actually changes. This proves the first four assertions.

In the uncompressed forest, rank zero starts with one member and gaining a rank combines two equally ranked trees, doubling the guaranteed size. No descendants are lost in that forest. Hence a rank-$r$ node there has at least $2^r$ descendants including itself. The root size bound transfers because set membership and ranks agree, giving the logarithmic maximum. Two equal-rank nodes cannot be ancestors of one another. Their uncompressed subtrees are disjoint, so there are at most $n/2^r$ such nodes. Compression preserves the rank count.

## Optional · Definition | Iterated logarithm and inverse Ackermann function | 迭代对数与反阿克曼函数 | 3, 18–20

$\log^* n$ is the number of times base-2 logarithm must be applied until the value is at most 1. It is zero for $n\le1$ and $1+\log^*(\log_2 n)$ otherwise.

课件表给出 $\log^*16=3$，因为 $16\to4\to2\to1$。同理 $\log^*17=4$，$\log^*65536=4$，$\log^*65537=5$。反阿克曼函数增长得更慢。课件的双参数约定如下。

```
A(0,y) = y+1
A(x,0) = A(x-1,1)  if x>0
A(x,y) = A(x-1,A(x,y-1))  if x,y>0
```

$\alpha(m,n)$ is the least $i\ge1$ satisfying $A(i,\lfloor m/n\rfloor)\ge\log_2 n$ for $m\ge n\ge1$. 常用单参数写法 $\alpha(n)$ 表示取操作数与元素数同阶的上界。不同教材的起始值略有差别。课件 p.3 另提到在每字 $O(\log n)$ 位的存储访问模型下的摊还下界，这是历史背景。

## Optional · Result | Amortized cost of union-find | 反阿克曼时间界 | 18–20

A sequence of $m$ Make-Set, Union and Find-Set operations, with $n\ge1$ Make-Set operations, takes $O(m\alpha(m,n))$ time with union by rank and path compression.

注意这是整串操作的最坏总时间。个别查找仍可能走过对数长度的路径。下面是 **AI 补充推导**。把父节点的秩增长分为若干层，同一路径内每层至多一个点不能靠本次压缩获得可计数的进展。

### Proof

Write $d=\lfloor m/n\rfloor$, $a=\alpha(m,n)$ and $A_k(t)=A(k,t)$ with the lecture recurrence. The identity $A_{k+1}(t)=A_k^{(t+1)}(1)$ follows by expanding the recurrence, where the exponent means repeated application. Starting with $A_0(t)=t+1$, induction shows each function is strictly increasing, exceeds its argument and, for positive arguments, increases strictly with $k$.

Parent ranks strictly increase along paths because links favor the higher rank, incrementing the winner on ties. Compression preserves this. A nonroot's own rank never changes. The uncompressed forest has the same ranks and sets: compression never changes a root. In that forest each rank increase joins two equally ranked trees, so a rank-$r$ node has at least $2^r$ descendants including itself. Equal-rank subtrees are disjoint. Consequently ranks are at most $\log_2 n$ and their sum is at most $\sum_{r\ge0} rn/2^r=2n$.

Consider a Find path before compression. Charge the root and its immediate child to the operation. For any other node $x$, its parent rank $p$ strictly increases during compression. Write $b=\max(d,\mathrm{rank}(x))$. While $p\le b$, these visits cost at most $b+1$ per node over the sequence. For $p>b$ define the level $k$ as the largest integer with $A_k(b)\le p$. It exists since $A_0(b)=b+1$ and is at most $a$ since $A_{a+1}(b)>A_a(d)\ge\log_2 n$. Define the index $j$ as the largest integer with $A_k^{(j)}(b)\le p$. Then $1\le j\le b$, because $A_k^{(b+1)}(b)\ge A_{k+1}(b)>p$.

Charge the highest node of each level on this path to the Find, at most $a+1$ charges. Every other classified node $x$ has a proper ancestor $z$ of the same level. The rank of $z$ is at least the old parent rank $p$ of $x$. The new parent is the root, whose rank is at least the rank of the parent of $z$, hence at least $A_k(p)$. Thus either the level increases or the index increases at that level. Neither pair can decrease lexicographically. Each node therefore pays $O((a+1)b)$ charges in total. Summing $b$ over nodes gives at most $nd+2n=O(m)$. There are $O(m)$ Finds including those inside unions, each with $O(a+1)$ direct charges. The total is $O(ma)$.

## Definition | Minimum spanning tree and spanning forest | 最小生成树与森林 | 21–23

For a connected undirected weighted graph $G=(V,E)$, a spanning tree is a connected acyclic subgraph containing all vertices. An MST minimizes $w(T)=\sum_{e\in T}w(e)$ among spanning trees. For disconnected input, a minimum spanning forest contains one MST per component.

连接城镇时要让总造价最低，两个指定地点之间的路程未必最短。所有生成树恰有 $|V|-1$ 条边。权重可以相同，也可为负。p.22 的 “MST is not unique” 应理解为可能不唯一。所有边权互异时最小生成树必唯一。

### Proof

Starting with isolated vertices, every edge in an acyclic set joins two different components, otherwise a cycle forms. Reaching one component takes exactly $|V|-1$ edges. A triangle with three equal weights has three MSTs. Conversely, suppose two different MSTs exist with distinct edge weights. Choose the lightest edge in their symmetric difference, say $e$ belongs to the first tree. Adding it to the second creates a cycle containing an edge $f$ outside the first, since the first is acyclic. Then $w(e)<w(f)$. Removing $f$ leaves a strictly cheaper spanning tree, a contradiction.

## Algorithm | Kruskal's greedy algorithm | 按边权合并与交换证明 | 24–25

Scan edges in nondecreasing order of weight. Accept an edge exactly when its endpoints belong to different current components. The accepted edges form a minimum spanning forest.

```
R = empty
make each vertex a separate component
sort edges by nondecreasing weight
for edge (u,v) in sorted edges:
    if components of u and v differ:
        add (u,v) to R
        merge the two components
return R
```

p.25 依次收下 `hg(1), ci(2), gf(2), ab(4), cf(4)`。跳过 `ig(6)`，收 `cd(7)`，跳过 `ih(7)`，收 `ah(8)`，跳过 `bc(8)`，收 `de(9)`。此时已有 8 条边，总重 **37**。其余 `ef(10), bh(11), df(14)` 均成环。实现时排序加并查集在连通图且至少两条边时为 $O(E\log E)$ 时间，另用 $O(V)$ 集合空间。

### Proof open

Maintain that some minimum spanning forest contains all accepted edges. Initially this is vacuous. For an accepted edge $e=(u,v)$ let $C$ be the current component of $u$. If an optimal forest containing the accepted set already uses $e$, nothing changes. Otherwise adding $e$ creates a cycle on the unique path between its endpoints. That path contains an edge $f$ crossing from $C$ to its complement. No previously accepted edge crosses this cut. No lighter crossing edge could have been skipped, since its endpoints would also have been separated when scanned. Therefore $w(e)\le w(f)$. Replacing $f$ by $e$ preserves connectivity and acyclicity without increasing weight, proving the invariant. At termination all input edges have endpoints in the same output component, so every original component is spanned. The accepted forest is optimal.

## Algorithm 1 | A naive method | 直接重写集合数组 | 26

Store a component pointer at every vertex. When two components merge, build their union and update the pointer of every member. The lecture gives $O(VE)$ for the edge scan under $E\ge V$. A tighter upper bound for this implementation is $O(E+V^2)$ before sorting.

```
R = empty
setArray[v] = singleton(v) for each vertex
sort edges by nondecreasing weight
for (u,v) in sorted edges:
    A = setArray[u], B = setArray[v]
    if A = B: continue
    add (u,v) to R
    C = concatenate(A,B)
    for w in C: setArray[w] = C
return R
```

每条边看两个指针，只有成功合并才重写。按课件逐边取最坏值可得较松上界。若使用原地堆排序，总时间 $O(E\log(E+1)+V^2)$。回收旧集合后，除输入边表外只需 $O(V)$ 额外空间。

### Proof

Initially every pointer is correct. Updating precisely the merged members preserves equality of pointers exactly within components. Every accepted edge is lightest across its current component cut. In an optimal forest containing earlier choices, adding this edge creates a cycle if it was absent. Removing another crossing edge on that cycle preserves a forest and cannot increase weight, since the removed edge is no lighter. The final forest spans each component and is optimal. There are $O(E)$ tests and at most $V-1$ merges, each updating at most $V$ vertices. Sorting adds $O(E\log E)$ time.

## Algorithm 2 | Kruskal using union-find | 用并查集实现 | 27–28

Use Find-Set to test whether an edge would create a cycle, and Union to merge its endpoints after accepting it.

```
R = empty
for v in V: Make-Set(v)
sort E by nondecreasing weight
for (u,v) in E:
    if Find-Set(u) ≠ Find-Set(v):
        add (u,v) to R
        Union(u,v)
return R
```

比较排序与并查集总时间为 $O(V+E\log E+E\alpha(V))$，连通且至少两条边时简写 $O(E\log E)$。原地堆排序时，并查集与结果合计占 $O(V)$ 额外空间。按大小合并的链表也能做到 $O(V\log V+E)$ 的集合维护开销。若整数权值只覆盖 $K$ 个连续可能值，可用计数排序 $O(E+K)$ 时间，另用 $O(E+K)$ 空间。只有范围足够小时，整体才接近线性。

### Proof

After processing each edge the sets coincide with the components of the accepted forest, since a link occurs exactly when a new edge joins distinct sets. When an edge crosses a current component, it is a minimum-weight crossing edge because any earlier crossing edge would already have merged across that cut. If an optimum containing the previous choices omits it, add it and remove a different crossing edge on the resulting cycle. That edge was not previously accepted and is no cheaper. An optimum containing all choices thus persists until the forest is complete. Each edge incurs a constant number of set operations, and the rank and parent arrays take $O(V)$ words beyond the edge list.
