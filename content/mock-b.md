**Closed book · 110 minutes · 100 marks · 7 questions**

Answer all questions. Show your reasoning and label your diagrams. Equivalent correct algorithms earn full credit when they meet the requested bounds.

**Master Theorem.** For $T(n)=aT(n/b)+\Theta(n^d)$ with constants $a\ge1$, $b>1$, $d\ge0$ and constant positive base cost, let $p=\log_b a$. Then $T(n)$ is $\Theta(n^p)$ if $p>d$, $\Theta(n^d\log n)$ if $p=d$, and $\Theta(n^d)$ if $p<d$.

## B1 | Counting nearby pairs [12 marks] | 3 | 5
An unsorted array $A[1..n]$ gives the coordinates of $n$ points on a line. Different points may have the same coordinate. Given $d\ge0$, count the pairs of indices $i<j$ such that $|A[i]-A[j]|\le d$.

**(a) [3 marks]** For $A=[6,1,4,4\mid8,4,2,7]$ and $d=2$, how many qualifying pairs have one index on each side of the bar? Show your count for each left index.

**(b) [6 marks]** Design a divide-and-conquer algorithm that splits the array into two halves by index. Give pseudocode for counting the cross pairs in linear time and explain why your algorithm counts each qualifying pair exactly once.

**(c) [3 marks]** State the running-time recurrence and solve it using the Master Theorem. You may assume that $n$ is a power of two.

### Solution
讲义定位　L3 pp. 6–10 · L4 pp. 8–11 · L9 pp. 3–5

**(a) 3 分** 按左边的原顺序，$6$ 可配 $8,4,7$，$1$ 可配 $2$，两个 $4$ 各可配 $4,2$。各位置贡献为 $(3,1,2,2)$（2 分），共 **8 对**（1 分）。距离恰为 $2$ 也符合条件。

**(b) 6 分** 递归返回两样东西，即区间内部的答案和排好序的坐标表。单点返回 $0$ 及该点。合并时设左右有序表为 $L,R$，各自已有计数 $c_L,c_R$（2 分）。

以下用从 $1$ 开始的下标。令 $m$ 为右表长度。对每个左值 $x$，在右表中找出区间 $[x-d,x+d]$ 内的所有位置（指针边界及计数 2 分）。

    lo = hi = 1
    cross = 0
    for x in L in nondecreasing order:
        while lo <= m and R[lo] < x - d:  lo = lo + 1
        while hi <= m and R[hi] <= x + d: hi = hi + 1
        cross = cross + (hi - lo)
    return (cL + cR + cross, Merge(L, R))

$lo$ 停在第一个不小于下界的位置，$hi$ 停在第一个严格大于上界的位置，无此元素时均可到 $m+1$。随 $x$ 增大两个边界只会右移，指针各走至多 $m$ 次，连同归并共花线性时间（1 分）。每对下标在首次分到两侧时计入一次（1 分）。

**(c) 3 分** $T(1)=\Theta(1)$，$T(n)=2T(n/2)+\Theta(n)$（1 分）。主定理中 $a=2,b=2$，线性项的指数为 $1$，故 $a=b^1$（1 分），得到 $\boxed{\Theta(n\log n)}$（1 分）。

**英文作答句** Each pair is counted at the unique split that first separates its two indices.

**自查** 把阈值设为零。同坐标的不同下标仍然要配对，可据此检查两个指针的等号。

## B2 | Increasing subsequences with an exact cost [15 marks] | 9 | 5
Each entry $a_i$ of a sequence $a_1,\ldots,a_n$ has a positive integer cost $c_i$. Given a positive integer $W$, find a longest strictly increasing subsequence whose total cost is **exactly** $W$, or report that none exists.

**(a) [4 marks]** Let $a=(2,5,3,3,6,4)$, $c=(1,3,2,1,2,5)$ and $W=6$. For each possible last index, give the maximum feasible length, using a dash if there is no such subsequence. Give the indices of one optimal solution.

**(b) [8 marks]** Design a dynamic programming algorithm for general inputs. Define your states, give the initialization and recurrence, and justify correctness. Use at most $O(n^2 W)$ time.

**(c) [3 marks]** Explain how to recover the selected indices. Analyze the time and space complexity of your algorithm.

### Solution
讲义定位　L5 pp. 8–10, 44–47 · L6 pp. 24–29 · L9 pp. 10–14

**(a) 4 分** 各结尾的答案依次为 **$(-,-,-,-,3,2)$**（2 分）。一组最优下标是 $(1,2,5)$，对应值 $(2,5,6)$，费用 $1+3+2=6$（2 分）。

前四项中，递增子序列最多花费 $1+3=4$。选 $a_5=6$ 时，前面恰好要花 $4$，只有下标 $(1,2)$ 符合。最后选 $a_6=4$ 时只余 $1$，可接在 $a_1=2$ 或 $a_4=3$ 后，长度为 $2$。另一个容易误选的方案是 $(1,3,4,5)$，它用完了预算，但两个 $3$ 相等，违反严格递增。

**(b) 8 分** 设 $D[i,w]$ 为以位置 $i$ 结尾、总花费恰为 $w$ 的最大长度，$0\le w\le W$（2 分）。全表初始化为 $-\infty$，若 $c_i\le W$ 则置 $D[i,c_i]=1$，表示只选自己（2 分）。

按 $i$ 从小到大填表。当 $w>c_i$ 时，转移为（2 分）
$$
D[i,w]=1+\max_{\substack{j<i\\a_j<a_i}}D[j,w-c_i].
$$
空集合最大值取 $-\infty$，并约定 $1+(-\infty)=-\infty$。返回 $\max_i D[i,W]$，若为 $-\infty$ 则无解（1 分）。

任何长度至少为 $2$ 的合法序列，去掉末项 $i$ 都会留下一个以某个合法 $j$ 结尾、花费恰为 $w-c_i$ 的前缀。反过来，每个这样的前缀都能接上 $i$，因此取最大值恰好得到最优长度（1 分）。

**(c) 3 分** 每次更新时保存达到最大值的前驱 $j$。从取得最终答案的 $(i,W)$ 出发，记录 $i$ 后跳到 $(j,w-c_i)$，直至单项状态，再反转记录（1 分）。$n(W+1)$ 个状态各检查至多 $n-1$ 个前驱，含回溯共 $O(n^2W)$ 时间（1 分）。长度表与前驱表共用 $O(nW)$ 空间（1 分）。

**英文作答句** Replacing the prefix by a longer one with the same last index and exact cost preserves feasibility.

**自查** 不可达状态若写成零，转移就可能凭空补出一段前缀。再看一次相等元素能否相接。

## B3 | A queue implemented with two stacks [12 marks] | 11 | 6
Stacks $I$ and $O$ are initially empty. Enqueue pushes an item onto $I$. Dequeue pops and returns the top of $O$. If $O$ is empty, Dequeue first transfers every item from $I$ to $O$ by repeated pops and pushes. Every Dequeue is legal. Count only stack pushes and pops, each at unit cost.

**(a) [3 marks]** Enqueue $a,b,c$ in this order, dequeue once, enqueue $d$, then dequeue twice. List the returned items and the actual cost of each of the seven queue operations.

**(b) [6 marks]** Use $\Phi=\alpha |I|$ for a constant $\alpha\ge0$. Find the smallest $\alpha$ for which the amortized cost of each operation is bounded above by a constant. Show all cases.

**(c) [3 marks]** For any sequence of $n$ queue operations, bound the total actual cost using your potential. Give an example in which a single operation costs $\Theta(n)$.

### Solution
讲义定位　L11 pp. 6–8, 16–19

**(a) 3 分** 第一次出队把三个元素搬到 $O$，每个元素先弹再压，最后弹出 $a$，共 $2\cdot3+1=7$（1 分）。新来的 $d$ 留在 $I$，后两次直接从 $O$ 取 $b,c$，故返回顺序为 $a,b,c$（1 分）。七次成本依次为 $1,1,1,7,1,1,1$，合计 $13$（1 分）。

**(b) 6 分** 摊还成本为 $\hat c=c+\Phi_{\mathrm{after}}-\Phi_{\mathrm{before}}$。观察一次出队前 $O$ 是否为空。

- 入队时，实际成本为 $1$，$|I|$ 加一，故 $\hat c=1+\alpha$（1 分）。
- 当 $O$ 非空时，出队只弹一次，$I$ 不变，故 $\hat c=1$（1 分）。
- 当 $O$ 为空且 $|I|=k$ 时，实际成本为 $2k+1$，势能减少 $\alpha k$，故 $\hat c=1+(2-\alpha)k$（2 分）。

$k$ 可以任意大，要让最后一式有常数上界，必须 $\alpha\ge2$。取最小值 $\alpha=2$ 时，入队摊还成本为 $3$，两类出队均为 $1$（2 分）。

**(c) 3 分** 初始势能为零，末态势能非负（1 分）。设 $e$ 次入队，$d$ 次出队，则（1 分）

$$
\sum_{i=1}^n c_i=\sum_{i=1}^n \hat c_i+\Phi_0-\Phi_n\le3e+d\le3n.
$$

先连续入队 $n-1$ 项，再出队一次，最后一步成本为 $2(n-1)+1=\Theta(n)$（1 分）。

**英文作答句** The potential drops by two units per transferred item, exactly paying for its pop and push.

**自查** 把一次转移拆开，每个元素弹出一次、压入一次。两份费用都要从势能中扣除。

## B4 | Complementary satisfying assignments [15 marks] | 14 | 6
For a Boolean formula $F$ on at least one variable, consider the decision problem of whether two assignments that differ on **every** variable both satisfy $F$. For example, $(1,0,0)$ and $(0,1,1)$ are complementary. You may assume that SAT is NP-complete.

**(a) [3 marks]** Give a certificate and a polynomial-time verifier for this problem.

**(b) [4 marks]** A student maps a SAT instance $\varphi$ to $\varphi\land(z\lor\neg z)$ for a fresh variable $z$. Does this work? Prove it or give a counterexample.

**(c) [8 marks]** Prove that the problem is NP-complete by giving a polynomial-time reduction from SAT and proving both directions.

### Solution
讲义定位　L13 pp. 19, 26–28 · L14 pp. 6, 28 · L17 p. 3

**(a) 3 分** 只需提交一份赋值 $a$（1 分）。逐位取反得到 $\bar a$，当且仅当 $F(a)=F(\bar a)=1$ 时接受（1 分）。证书长度等于变量个数，取反和两次求值都只需多项式时间，故问题属于 NP（1 分）。

**(b) 4 分** 取 $\varphi=x$，它可满足（1 分）。新公式的满足赋值按 $(x,z)$ 排列只有 $(1,0)$ 和 $(1,1)$（1 分）。两者在 $x$ 上相同，找不到互补的一对（1 分）。因此一个 YES 实例变成了 NO，归约失败（1 分）。

**(c) 8 分** 设原变量向量是 $x$，$\varphi(\neg x)$ 表示把每个原变量 $x_i$ 替换成 $\neg x_i$。引入新变量 $z$，让它的两种值分别检查原赋值和反向赋值（3 分）。

$$
F(x,z)=(z\land\varphi(x))\lor(\neg z\land\varphi(\neg x)).
$$

若 $\varphi(a)=1$，则 $(a,1)$ 通过左支，$(\bar a,0)$ 通过右支，因为再次取反得到 $a$。这两份赋值在每一位都相反（2 分）。

若 $F$ 有一对互补的满足赋值，其中必有一份 $z=1$。该份赋值只能通过左支，所以它的 $x$ 部分满足 $\varphi$（2 分）。

只复制两份公式并在线性数量的位置加否定，构造为多项式时间。我们已从 SAT 归约到本问题，故它是 NP-hard，结合 (a) 可知它是 NP-complete（1 分）。

**英文作答句** Of the two complementary assignments, exactly one sets $z$ to true. Its restriction to the original variables satisfies $\varphi$.

**自查** 两个赋值只在新变量上不同，足以满足课堂的双解条件，却不一定满足本题的逐位互补条件。

## B5 | Exact matching and global alignment [14 marks] | 19 | 7
**(a) [5 marks]** Search for $P=$ `AACAAG` in $T=$ `AACAAACAAG` using KMP. Let $\mathrm{next}[q]$ be the length of the longest proper prefix of $P[1..q]$ that is also a suffix of $P[1..q]$. Give the full table. Show every change in the matched length while processing $T[6]$, and report all 1-based match positions.

**(b) [6 marks]** Globally align `AAC` and `ACA`. A match scores $+2$, a mismatch $-1$, and a character paired with a gap $-1$. Two gaps cannot form a column. Give the recurrence with boundary conditions, fill in the score table, and show one optimal alignment.

**(c) [3 marks]** For strings of lengths $n$ and $m$, how can you compute just the optimal global score in $O(nm)$ time using $O(\min\{n,m\})$ extra space? Explain why the stored values suffice.

### Solution
讲义定位　L19 pp. 14–19, 23, 27–30, 45

**(a) 5 分** 模式各前缀的最长相等真前后缀长度如下（2 分）。

```
q        1  2  3  4  5  6
P[q]     A  A  C  A  A  G
next[q]  0  1  0  1  2  0
```

前五个字符已匹配。$T[6]$ 是 `A`，先与 $P[6]$ 的 `G` 失配，令 $q=\mathrm{next}[5]=2$。同一个 `A` 再与 $P[3]$ 的 `C` 失配，令 $q=\mathrm{next}[2]=1$。这时 $P[2]$ 是 `A`，匹配成功。整个变化为 $5\to2\to1\to2$（2 分）。

余下的 `CAAG` 让 $q$ 从 2 增至 6。唯一匹配起点为 $10-6+1=5$（1 分）。

**(b) 6 分** 令 $V(i,j)$ 为两串前 $i,j$ 个字符的最优全局比对分数。与空串比对只能连续填空位，故 $V(i,0)=-i$，$V(0,j)=-j$（1 分）。令 $\delta$ 对相同字符取 2，对不同字符取 $-1$。按最后一列的三种情况转移（2 分）。

$$
V(i,j)=\max\{V(i-1,j-1)+\delta(X_i,Y_j),\ V(i-1,j)-1,\ V(i,j-1)-1\}.
$$

以 $X=$ `AAC` 为行，$Y=$ `ACA` 为列，表中 `-` 表示空前缀（2 分）。

```
      -   A   C   A
-     0  -1  -2  -3
A    -1   2   1   0
A    -2   1   1   3
C    -3   0   3   2
```

从右下角回溯可得 `AAC-` 与 `-ACA`，得分 $-1+2+2-1=2$（1 分）。表中的 3 只对应某对前缀，还没有用完两个串。

**(c) 3 分** 把较短串放在列上（1 分）。按行从左向右计算，只保留上一行和当前行。左上、正上都在上一行，左边那格在当前行且已经算好（1 分）。算完一行就交换两个数组，最终返回右下角。每格常数时间，总时间 $O(nm)$，额外空间 $O(\min\{n,m\})$（1 分）。

**英文作答句** Two rows suffice for the score because each entry depends only on the previous row and the entry immediately to its left.

**自查** 模式回退时仍在处理同一个文本字符。全局比对则要读右下角，不能取整张表的最大值。

## B6 | Connectivity over time [14 marks] | 21 | 7
Six people $A,\ldots,F$ are initially isolated. Each record $(t,uv)$ adds a permanent undirected friendship between $u$ and $v$ at time $t$. The log is

$$
(1,AB),\ (2,CD),\ (3,BC),\ (4,AC),\ (5,EF),\ (6,DE),\ (6,AF).
$$

**(a) [4 marks]** For each distinct time $t$, report the number of unordered pairs of distinct people connected by a path after all records at time $t$ have been processed. When is everyone first connected?

**(b) [6 marks]** For $n$ people and $m$ records sorted by time, give a union-find algorithm that reports these counts in one pass using $O(n)$ extra space. Explain the update rule and analyze the running time. Repeated friendships are allowed.

**(c) [4 marks]** Use the timestamps as edge weights. Run Kruskal's algorithm on the given graph, breaking ties in log order. Give the selected edges and total weight. Is this minimum spanning tree unique? Justify your answer.

### Solution
讲义定位　L21 pp. 4–5, 14–18, 24–28 · L25 p. 4

**(a) 4 分** 时刻 3，$BC$ 使 $\{A,B\}$ 与 $\{C,D\}$ 连通。新增 $AC,AD,BC,BD$ 四对。

| 时刻 | 各连通分量大小 | 新增对数 | 累计对数 |
|---:|:---|---:|---:|
| 1 | 2, 1, 1, 1, 1 | 1 | 1 |
| 2 | 2, 2, 1, 1 | 1 | 2 |
| 3 | 4, 1, 1 | 4 | 6 |
| 4 | 4, 1, 1 | 0 | 6 |
| 5 | 4, 2 | 1 | 7 |
| 6 | 6 | 8 | 15 |

六个累计值共 3 分。首次全连通在时刻 6，此时共 $\binom{6}{2}=15$ 对（1 分）。

**(b) 6 分** 每人先自成一集，根上存分量大小 1，全局计数 $C=0$（1 分）。逐条读记录，先查找两人的根。若根相同，跳过合并并保持 $C$ 不变（1 分）。

若根不同，读出原大小 $a,b$。新增的点对恰好是一端在第一组、另一端在第二组的所有点对，共 $ab$ 对。原来各组内部的连通关系不变，故令 $C\gets C+ab$（2 分）。合并后在新根存入 $a+b$。每组相同时间的记录全部处理后输出一次 $C$，包括最后一组（1 分）。

使用按秩合并和路径压缩，时间为 $O(n+m\alpha(n))$，其中 $\alpha$ 是反阿克曼函数。父指针、秩和大小数组共用 $O(n)$ 额外空间，结果可逐次输出（1 分）。

**(c) 4 分** 依次接受 $AB,CD,BC$。$AC$ 两端已经连通，跳过。再接受 $EF,DE$，此时已连通，$AF$ 不再加入（2 分）。总权为 $1+2+3+5+6=17$（1 分）。最小生成树不唯一，最后将 $DE$ 换成 $AF$ 仍然连接同样两个分量，且权重不变（1 分）。

**英文作答句** Merging two distinct components of sizes $a$ and $b$ connects exactly $ab$ previously disconnected pairs.

**自查** 同一时刻的边要一起处理后再输出。遇到两端已连通的边，新增点对为零。

## B7 | Densest subgraphs and a cut test [18 marks] | 24 | 8
An undirected graph has a clique on $\{a,b,c,d\}$ and two more edges $de,ef$. There are no other vertices or edges. For nonempty $U$, let $D(U)=|E(U)|/|U|$, where $E(U)$ denotes the edges with both ends in $U$.

![The graph on six vertices](mock-dense.png)

**(a) [5 marks]** Repeatedly remove a vertex of minimum current degree, breaking ties alphabetically. List the removal order and the density before each removal. Which set does the greedy algorithm return?

**(b) [4 marks]** Prove that this set is optimal on this input. A successful run of the greedy algorithm alone is insufficient.

**(c) [6 marks]** For a simple undirected graph with $n$ vertices and $m$ edges and a guess $g\ge 0$, replace each edge by two opposite arcs of capacity 1. Add arcs $s\to v$ of capacity $m$ and $v\to t$ of capacity $m+2g-d_v$ for every vertex $v$ of original degree $d_v$. Derive the capacity of the cut with source side $\{s\}\cup U$ in terms of $n,m,g,|U|$ and $|E(U)|$.

**(d) [3 marks]** Return to the given graph. At $g=3/2$, a minimum-cut algorithm returns source side $\{s\}$. Does this prove that the optimum density is strictly below $g$? List all minimum source sides and their common cut capacity.

### Solution
讲义定位　L24 pp. 3–4, 10–16, 21–23

**(a) 5 分** 最先删除的 $f$ 只有一个邻居。删完后 $e$ 也只剩一个邻居。接着剩下四点完全图，之后按字母顺序删除（顺序 2 分）。

| 下一步删除 | $f$ | $e$ | $a$ | $b$ | $c$ | $d$ |
|:---|---:|---:|---:|---:|---:|---:|
| 当前边数 | 8 | 7 | 6 | 3 | 1 | 0 |
| 当前密度 | $8/6$ | $7/5$ | $6/4$ | $3/3$ | $1/2$ | $0/1$ |

密度序列 2 分。最大值为 $3/2$，算法返回 $U^*=\{a,b,c,d\}$（1 分）。

**(b) 4 分** 设任意非空候选集含 $r$ 个团内点、$q$ 个团外点。内部至多有 $\binom r2$ 条团边。把 $de$ 记给 $e$、$ef$ 记给 $f$，可见额外的边至多 $q$ 条（2 分）。由于 $0\le r\le4$，

$$
|E(U)|\le r(r-1)/2+q\le 3r/2+q\le 3(r+q)/2.
$$

因此密度至多 $3/2$。等号要求 $q=0$ 且 $r=4$，所以只有 $U^*$ 最优（2 分）。

**(c) 6 分** 令 $h$ 为恰有一个端点在 $U$ 的原图边数。三类跨割弧分别为 $s$ 到外部点、内部点到 $t$、内部点到外部点。最后一类每条原边只数向外的那一条弧（3 分）。

$$
C(U)=m(n-|U|)+\sum_{v\in U}(m+2g-d_v)+h
$$

$$
=mn+2g|U|-\big(2|E(U)|+h\big)+h
$$

$$
=mn+2g|U|-2|E(U)|.
$$

中间一步用了 $\sum_{v\in U}d_v=2|E(U)|+h$（2 分），化简 1 分。这个形式对空集也成立。

**(d) 3 分** $mn=48$。若 $U$ 非空，$C(U)=48+2|U|(g-D(U))\ge48$（1 分）。恰有 $\{s\}$ 和 $\{s,a,b,c,d\}$ 两个源侧达到 48（1 分）。所以不能推出严格小于，返回空集只保证最优密度不超过 $g$（1 分）。

**英文作答句** At equality the trivial cut ties with the cut induced by a densest subgraph.

**自查** 把空集单独代回割容量式。临界点处，空集可能和一个非空最优集同时给出最小割。
