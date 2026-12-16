# 资格考试选题 | Exercises · PhD qualifying exams
## Question 1 · Method | Square-root recurrence | 平方根递推 | 2
**Result.** Let $T(n)=T(\sqrt n)+\Theta(1)$ above a fixed cutoff $b>1$, with positive constant base cost. Then $T(n)=\Theta(\log\log n)$.

开方使**指数**减半。比如 $65536\to256\to16\to4\to2$ 只需四层。若硬要等到实数恰好等于 1，就不会停，所以要先说明基础区间。

~~~
levels ← 0
while n > b:
    n ← sqrt(n)
    levels ← levels + 1
return levels
~~~

每层开方按常数时间计，迭代计层用常数额外空间。保留每层递归栈则用 $\Theta(\log\log n)$ 空间。
### Proof
After $k$ steps the argument is $n^{1/2^k}$. For $n>b$, the stopping condition is $2^k\ge\log_b n$, so the number of steps is $\lceil\log_2\log_b n\rceil$. Upper and lower positive constant costs per step give the stated tight bound.

## Question 2 · Algorithm | Longest zig-zag subsequence | 最长交替子序列 | 3
**Definition.** Adjacent differences in a zig-zag (dancing) subsequence are nonzero and alternate in sign. Either sign may come first. Positions may be skipped but must remain ordered.

只记长度不够。要接一个更大的值，之前的最后一步必须向下，或者前面只有一个数。用 $U_i,D_i$ 分别表示以 $i$ 结尾、末步向上或向下的最优长度，单个元素两种状态都是 1。相等时不转移。

~~~
if n = 0: return 0
for i = 1..n:
    U[i] ← D[i] ← 1
    for j = 1..i−1:
        if a[j] < a[i]: U[i] ← max(U[i], D[j]+1)
        if a[j] > a[i]: D[i] ← max(D[i], U[j]+1)
return max over i of max(U[i],D[i])
~~~

时间 $\Theta(n^2)$，空间 $\Theta(n)$。记录每次改进用的前驱索引及方向即可回溯。
### Proof
A nontrivial sequence ending in a rise at $i$ has a penultimate index $j<i$ with $a_j<a_i$. Removing $i$ leaves a singleton or a sequence ending in a fall, of length at most $D_j$. Conversely, appending $i$ to any such optimal sequence is legal and yields $D_j+1$. Reversing the inequalities proves the falling case. Singletons supply the base case. Processing indices increasingly makes every predecessor optimal by induction, and taking the maximum over all endpoints and signs covers every answer.

## Question 3 · Algorithm | Earliest connectivity | 首次全连通 | 4
**Result.** With undirected, persistent friendships in chronological order, the first record after which the number of connected components is one gives the earliest connectivity time.

先看能不能把 $N$ 个分量并成一个。重复边不会减少分量数。若只有一人，初始即连通。

~~~
if N ≤ 1: return INITIAL
if M < N−1: return NEVER
make N singleton sets
count ← N
for (t,a,b) in log:
    x,y ← find(a),find(b)
    if x ≠ y:
        link smaller tree under larger root
        count ← count − 1
        if count = 1: return t
return NEVER
~~~

按大小合并使节点每下降一层，所属树规模至少翻倍。高度至多 $\lfloor\log_2 N\rfloor$。预检后初始化成本可被扫描界吸收，最坏 $O(M\log N)$ 时间、$O(N)$ 空间。若事先不知道 $M$，写 $O(N+M\log N)$。
### Proof
Initially the sets are the connected components of the empty graph. A new edge either joins two different components or stays within one. The update performs exactly this change, so the invariant and count hold after every prefix. Connectivity never disappears. Thus the first prefix with one set is both sufficient and necessary, including records with identical timestamps.

## Question 4 · Algorithm | Median deletion in a BST | 删除搜索树中位数 | 5
**Result.** In a nonempty BST with odd size $n$ and distinct keys, the median is key number $(n+1)/2$ in inorder. Without stored subtree sizes it can be found and removed in $O(n)$ time and $O(h)$ stack space, where $h$ is the height in nodes.

根不一定是中位数。例如一路向右的 1、2、3，根是 1，中位数是 2。先计数再中序遍历，保留指向父节点对应子树的链接，方便连回新根。

~~~
n ← countNodes(T)
p ← link to the ((n+1)/2)-th inorder node
answer ← p.node.key
if p.node has two children:
    q ← link to its right child
    while q.node.leftChild exists:
        q ← link to q.node.leftChild
    p.node.key ← q.node.key
    p ← q
replace p.node by its only child, or nil
return (answer,T)
~~~

若允许重复键，按中序位置删除一次，并按树原有重复键约定选取后继或前驱。
### Proof
Every key on the left of a node precedes it, and every key on the right follows it, so inorder lists sorted keys by induction on subtree size. The selected rank has equally many predecessors and successors. Splicing out a node with at most one child preserves all ancestral bounds. For two children, the minimum in the right subtree is greater than every left key and less than every other right key. It has no left child. Copying it up and splicing it out therefore preserves the BST order and removes exactly the original key. Two traversals visit at most $2n$ nodes and the successor search follows at most $h$ links.

## Question 5 · Algorithm | Frequent substrings | 高频子串与压缩边 | 6
**Result.** Build the suffix tree of $S$ with a fresh terminator. A nonempty substring occurs at least $c$ times (overlaps allowed) iff the subtree below its locus contains at least $c$ suffix leaves. On an edge $(u,v)$ this test is shared by **every** depth from $d(u)+1$ through $d(v)$.

例如 `aaaa` 中 `a` 有 4 次，`aa` 有 3 次。只看分叉点可能漏掉压缩边中间的短串。深度用边上字符数累加。

~~~
postorder(v):
    if leaf: return (1, suffixStart)
    visit all children
    count ← sum of child counts
    pos ← any descendant suffixStart
    if v ≠ root and count ≥ c:
        emit(pos, depth(parent(v))+1, depth(v))
    return (count,pos)
~~~

固定字母表、线性建树、边标签存区间时，压缩表示用 $O(n)$ 时间空间。逐个输出 $K$ 个不同子串的起点和长度需 $O(n+K)$ 时间，直接打印还要计入总字符数。
### Proof
A start position is an occurrence exactly when its suffix has the substring as a prefix. These suffixes are precisely the descendant leaves, one per starting index. No branching takes place inside a compressed edge, hence all its interior loci share the lower endpoint's descendants. The depth intervals enumerate every qualifying nonempty path prefix exactly once. A path containing the unique terminator has only one leaf and cannot pass $c>2$. A compressed tree with $n+1$ leaves and branching internal nodes has $O(n)$ edges, so one postorder suffices.

## Question 6 · Algorithm | Unit capacity increase | 单边扩容一单位 | 7
**Result.** Increasing one capacity by one raises the maximum flow value by at most one. With an **integral maximum flow** on an integer-capacity network, one search in the updated residual graph suffices.

旧流仍合法。用每条原边的剩余容量和可退回流量建正反两弧，扩容只增加一条正向残量。反向弧是撤销旧流，不能一律加一。

~~~
c[u,v] ← c[u,v]+1
R ← positive residual arcs of f under c
P ← BFS path from s to t in R
if P exists:
    for arc in P:
        add 1 on a forward original edge
        subtract 1 on a reverse original edge
return f
~~~

时间和空间均为 $O(|V|+|E|)$。**条件辨析** 题面仅明说容量整数。由零流逐次按整数瓶颈增广会得到整数流。若任给的旧流可能含分数，一次搜索仍能判断新最优值是否增 1，但单条路径未必能直接送 1。
### Proof
Before the change, let $A$ be the vertices reachable from $s$ in the positive residual graph. If $t$ were reachable, a positive augmentation would contradict maximality. All arcs leaving $A$ are full and all arcs entering it carry zero. Conservation makes the cut capacity equal to the old value $F$. The same cut now costs at most $F+1$, which bounds every new flow. If search fails, the new reachable set likewise certifies optimality. Otherwise integral residuals on the path are at least one, so sending one unit is feasible, conserves flow internally, and attains the bound.

With fractional input flow, reachability still proves strict improvement. For integer capacities, an integral optimum exists because augmenting from zero with integer bottlenecks raises the value by at least one per iteration, is bounded by the outgoing capacity of the source, and terminates at a cut of equal value. Thus the improved optimum value is $F+1$ even if the discovered path has a smaller bottleneck.
