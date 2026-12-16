## L19 Q1 | 字符互异时的 KMP | 19 | 17
Question: if all the characters of P are distinct, will KMP algorithm beat the brute force algorithm?

### Solution
**思路** 题目限定模式串内字符互不相同。重新计算这个特例里暴力法实际能成功比较多少次，比直接套一般最坏上界更有用。

1. 所有非空真前后缀都要求首字母再出现一次，所以 next 表全为 0。
2. 若某次暴力尝试成功匹配了 $q>0$ 个字符，其中除了首位都不可能等于 $P[1]$。因此紧接的 $q-1$ 个候选起点全会在第一次比较失败。
3. 各候选的成功匹配区间互不重叠，总成功比较至多 $n$ 次。每个起点还至多一次失败，总计至多 $2n$ 次。KMP 还要做 $O(m)$ 预处理。

**答案** No asymptotic improvement is guaranteed. For a pattern with pairwise distinct letters and $1\le m\le n$, even brute-force matching uses $O(n)$ comparisons. KMP also runs in linear time.

## L19 Q2 | 手算 next 表 | 19 | 45
Can you compute the values of the next function for the following string?

`xyzwyzwxy`

### Solution
**思路** 可能的非空重合部分必须从 `x` 开始。留意第一个字符何时再次出现。

1. 第 1 位的真前后缀只能为空。第 2–7 位之前再也没有 `x`，所以前 7 个值全为 0。
2. 第 8 位又是 `x`，此时最长真前后缀是 `x`，长度 1。
3. 第 9 位是 `y`，把重合扩展到 `xy`。第二个 `x` 只出现在第 8 位，无法得到更长真前后缀。

**答案** `next[1..9] = 0 0 0 0 0 0 0 1 2`。

## L19 Q3 | 全局比对的线性空间方案 | 19 | 45
Can we solve the global string alignment problem in linear space?

### Solution
**思路** 先区分“只求最优分数”和“还要打印一组最优比对”。保存最后一行能给出分数，但通常不能直接回溯。

1. 令较短的串作列。用上一行和本行算 Needleman–Wunsch。每格只读取左、上、左上三个位置，故保留两行就能得到右下角的全局最优分。
2. **AI 补充 · Hirschberg 分治** 若需恢复比对，把行串从中间切开。令 $F[j]$ 为上半与列前缀的最优分，用正向滚动求得。令 $B[j]$ 为下半与列后缀的最优分，用反向滚动求得。
3. 选使 $F[j]+B[j]$ 最大的切点。任一完整比对路径必经过中间行某个格子，经过该格子的最优值等于前后两段最优值之和，故此切点位于一条最优路径。释放两行后分别递归，任一段为空时补空位，长度 1 时直接解。
4. 两个子问题的列宽之和等于原列宽，行高至多为原来的一半向上取整。各层总矩阵面积按几何级数下降。

**答案** Yes. The optimal score takes $O(nm)$ time and $O(\min(n,m))$ auxiliary space. A full alignment can be recovered in $O(nm)$ time and $O(n+m)$ total space including output.

## L19 Q4 | 局部比对的线性空间方案 | 19 | 45
Can we solve the local string alignment problem in linear space?

### Solution
**思路** 局部比对的终点未定。所以滚动时要同时记住全表最大值。若要恢复路径，还要确定起点。

1. 首行和首列置 0。每格取 0、左、上、左上四种候选分数的最大值，并保存全表最大值与位置。
2. **AI 补充** 为滚动数组的每个格子另存起点坐标。若选 0，起点为本格。否则继承所选前驱的起点。按递推归纳，每个记录都确实对应达到本格分数的一条路径。
3. 在全表最佳格保存该路径的两个端点。若分数为 0，可返回空比对。否则取端点之间的两段子串，用全局比对还原，因为若存在更高分的全局比对就会超过局部最优。
4. 还原时沿中间行计算从两端分别到各列的最佳分，选两分之和最大的列并分治。任一路径都要穿过中间行，故不丢最优解。每层总面积约为上一层的一半。

**答案** Yes. Two rows and endpoint tracking suffice for scoring in $O(nm)$ time and $O(\min(n,m))$ auxiliary space. Recovering an alignment by divide and conquer keeps $O(nm)$ time and $O(n+m)$ total space.

## L20 Q1 | 后缀树与全部匹配位置 | 20 | 11, 18
Given a long string $S$ and a pattern $P$, is it possible to find all the occurrences of $P$ in $O(|P|+\mathrm{occ})$ time?

课件例图给出 `S = acacag$`，`P = aca`。

### Solution
**思路** 一个位置上出现了 $P$，等价于从这个位置开始的后缀以 $P$ 开头。先为固定文本建立后缀树。

1. 从根出发，逐字匹配边标签。任何一步失败都返回空集。若在边中间耗尽 $P$，从这条边的下端点开始遍历。
2. 子树叶子恰好是具有此前缀的全部后缀。例图先匹配 `a`，再匹配 `ca`，下方两片叶子编号为 1、3。
3. 对 $r$ 片叶子的压缩子树，若有 $b$ 个内部节点，则边数 $r+b-1\ge2b$。所以总节点至多 $2r-1$，报告成本为 $O(r)$。

**答案** Yes, after indexing with constant-time transitions. The query takes $O(|P|+\mathrm{occ})$ time. The example returns **1 and 3**. A one-off query must also account for building the index.

## L20 Q2 | 最长重复子串与最优性 | 20 | 11, 19
Given a long string $S$, is it possible to find its longest repeated substring in $O(n)$ time?

Given a string $S$ (say, human genome), how to find its longest repeated substring efficiently? What is the time cost? Is it the optimal?

课件例图给出 `S = acacag$`。

### Solution
**思路** 重复意味着它是两个不同后缀共同的前缀。路径有多长要按字符计数。

1. 固定字母表下用线性建树算法建立后缀树。一次 DFS 沿边累加边标签长度。
2. 记录字符深度最大的内部节点。该节点下有至少两片叶子，因此其路径标签出现至少两次。反之，每个重复串都是某两片叶子共同祖先标签的前缀，不能更长。
3. 例中从 1 和 3 开始的两个后缀最长公共前缀是 `aca`，没有更深的分支。
4. 在全为同一字符的长度 $n$ 的输入上，最长重复长 $n-1$。任一未检查字符若改变，两个长 $n-1$ 的子串就不再相同，因此最坏情况需线性检查。

**答案** `aca`，长度 3，允许重叠。固定字母表下总时间 $\Theta(n)$、空间 $O(n)$，最坏时间最优。若逐条从根插入后缀，建树本身可能达到平方时间。

## L20 Q3 | 一次性检索与多次查询 | 20,19 | 22
For the pattern matching problem, is the suffix tree-based method is faster than KMP algorithm?

The answer seems to be no, why?

In which scenario, the suffix tree-based method outperforms KMP algorithm?

### Solution
**思路** 两种算法预处理的对象不同。KMP 处理模式，后缀树处理文本。先问哪一项会重复使用。

1. 只有一次查询时，KMP 处理 $m$ 个模式字符再扫 $n$ 个文本字符。后缀树即使用线性建树法也要先读 $n$ 个字符，再用 $O(m+\mathrm{occ})$ 回答。两者总时间同阶。
2. 固定长文本，有 $q$ 个短模式。分别跑 KMP 需 $O(qn+\sum_i m_i)$ 时间。共享一棵树则为 $O(n+\sum_i(m_i+\mathrm{occ}_i))$，但要存 $O(n)$ 的索引。命中极多时也要计入输出成本。

**课件答案 · p.22** “When we have a fix long document and many short patterns, the suffix tree-based method performs better.”

**答案** The advantage comes from reusing the text index over many short queries, especially when the total output is small.

## L21 Q1 | Kruskal 贪心法的正确性 | 21 | 24–25
Start with each vertex being its own component.

Repeatedly merge two components into one by choosing the minimum-weight edge that connects them.

Scan the set of edges in increasing order by weight.

Kruskal’s algorithm is a greedy algorithm, whose greedy strategy yields a globally optimum solution.

Prove it by yourself (refer to the slides of CSC3100)

![课堂加权无向图，按原图重绘](figures/l21-mst.svg)

图中边与权重为 `hg 1, ci 2, gf 2, ab 4, cf 4, ig 6, cd 7, ih 7, ah 8, bc 8, de 9, ef 10, bh 11, df 14`。

### Solution
**思路** 贪心选了某条边，最优树却没有选它，就想办法把它换进去而不增重。

1. Maintain that some MST contains the accepted forest. This holds initially with the empty forest.
2. When accepting $e=(u,v)$, let $C$ be the current component of $u$. The edge $e$ is lightest among edges leaving $C$. Any lighter crossing edge would have joined two different components when scanned, so it could not have been skipped.
3. If the chosen MST omits $e$, add $e$. Its unique cycle contains a different crossing edge $f$, and $f$ is not already accepted. Removing $f$ keeps a spanning tree of cost no greater because $w(e)\le w(f)$. Thus an MST containing all accepted edges still exists.
4. On connected input the final forest spans and is connected, since every scanned edge then has its endpoints in the same component. It must be that MST.

**课件示例 · p.25** 按序收 `hg, ci, gf, ab, cf`，跳过 `ig`，收 `cd`，跳过 `ih`，收 `ah`，跳过 `bc`，收 `de`。剩余边都成环。

**答案** Kruskal's accepted forest extends to an optimum after every step. The example tree has weight $1+2+2+4+4+7+8+9=37$.

## L22 Q1 | 随机收缩求最小割 | 22 | 21
Use Karger’s algorithm to find a “minimum” cut

Show your steps of edge selection and edge contraction

![八个顶点的无向图，按原图重绘](figures/l22-karger.svg)

What is the minimum cut?

原图边集为 `AB, AC, AF, AG, BC, BF, BG, CD, CE, CH, DG, DH, EG, FG, GH`。交叉位置没有额外顶点。

### Solution
**思路** E 只有两条边，先猜隔离 E。展示一条抽样概率为正的运行路径，再证明不可能只切一条边。真正随机运行不会提前排除与 E 相邻的边。

1. 选 `AB`，并为 `AB`。原来的 `AC, BC` 现在是两条通向 C 的平行边，均保留。
2. 选 `AF` 并成 `ABF`，`AF, BF` 成为自环，一并删除。
3. 选 `FG` 并成 `ABFG`，删除内部的 `AG, BG, FG`。
4. 选 `CD` 合并成 `CD`。此时余下 `ABFG, CD, E, H`。
5. 选 `DH` 合并成 `CDH`，删除 `CH, DH`。
6. 选 `AC` 合并两大组，`AC, BC, DG, GH` 都变为内部边。最后只剩 `CE, EG`。

**最优性** 原图连通且每条边都在某个环上，例如 `ABFA, ABGA, AFGA, ABCA, CDHC, DGHD, CEGDC` 这些环已覆盖全部边。删任意一条边仍可沿对应环绕行，所以不存在值为 1 的割。

**答案** $\{E\}$ 与 $\{A,B,C,D,F,G,H\}$，割值 **2**。一次运行能返回该割，不保证每次都返回。

## L22 Q2 | 从容忍的失败率求次数 | 22 | 28–29
Question: How many times should we run Karger’s algorithm to succeed with probability $\ge 1-\delta$?

Here, $\delta$ represents an upper bound on the probability of failure we’re willing to tolerate (it’s a parameter we can choose, e.g., it can be some small constant like 0.01).

### Solution
**思路** 至少一次成功的补事件是全部失败。轮与轮之间要从原图独立重启。

1. 固定一个大小为 $k$ 的最小割。此前未切中时，剩 $r$ 组，每组至少有 $k$ 条出边，总边数至少 $rk/2$。下次保住目标的条件概率至少为 $1-2/r$。
2. 连乘 $r=n,\ldots,3$ 得 $p_0=2/(n(n-1))$，是单次成功概率下界。
3. 独立 $T$ 次全失败的概率至多 $(1-p_0)^T\le e^{-p_0T}$。使其不超过 $\delta$，两边取对数得 $T\ge\ln(1/\delta)/p_0$。

**答案** For $0<\delta<1$, $\left\lceil\binom{n}{2}\ln(1/\delta)\right\rceil$ independent trials suffice. Return the smallest cut. For $n=9,\delta=0.01$, this gives **166 trials**.

## L23 Q1 | 增广路中的反向边 | 23 | 27–38
Exercise

![初始有向网络，首条增广路按课件用红色标出](figures/l23-residual.svg)

**原图转写** 原页仅给网络和逐步演示，没有独立文字题干。各弧容量为 $s\to2:3$，$s\to4:2$，$s\to3:3$，$2\to5:4$，$4\to2:1$，$5\to4:1$，$3\to4:1$，$5\to t:1$，$4\to t:2$，$3\to t:2$。

**AI 还原题意** 按图中第一条红色路径开始，用 Ford–Fulkerson 更新残量网络，求最大流。

### Solution
**思路** 原图没有 $4\to3$。第一次送过 $3\to4$ 后，残量网络就能沿 $4\to3$ 退掉这次安排。

**课件路径 · pp.27–38，逐步说明为 AI 补充**

1. $s\to3\to4\to t$ 增广 1。弧 $3\to4$ 饱和，出现反向残量 $4\to3$，容量 1。
2. $s\to4\to3\to t$ 增广 1。中间走反向弧，原流 $f(3,4)$ 从 1 减回 0。累计 2。
3. $s\to4\to t$ 的剩余容量分别为 1、1，再送 1。累计 3。
4. $s\to3\to t$ 的剩余容量分别为 2、1，再送 1。累计 4。
5. $s\to2\to5\to t$ 的剩余容量分别为 3、4、1，再送 1。累计 5。

**答案** 沿上、中、下三条路径最终分别送 1、2、2。割 $V\setminus\{t\}$ 对 $\{t\}$ 的容量也为 $1+2+2=5$，故最大流为 **5**。

## L23 Q2 | 学生与物品的二分匹配 | 23 | 40
Problem statement

- We have a group of students and some items
- Each student only would want certain items
- I only have one copy of each item
- How can we make as many students as possible happy?

Turn this problem into a max-flow problem!

原图按左右两列从上到下分别编号 1–5。五名学生的意向集合依次为 $\{1,2\},\{1\},\{1,4\},\{3,4,5\},\{2\}$。

### Solution
**思路** 同一学生不能拿两件，同一件不能给两人。这两个限制分别交给源边与汇边。

1. 加源点到每名学生，学生到自己想要的物品，每件物品到汇点。所有边容量均为 1。
2. 求整数最大流。零流出发，每次瓶颈均为整数，故最后每条中间弧流量是 0 或 1。流守恒及两端单位容量保证选中弧构成匹配。反向也成立，每对匹配可从源到汇送 1。
3. **课件图示分配** 为 $(1,1),(3,4),(4,5),(5,2)$。物品 3 和 5 都只可能给学生 4，所以至多使用其中一件。

**答案** The maximum matching size equals the integral maximum flow value, which is **4** in the figure.

## L23 Q3 | 多源多汇最大流 | 23 | 41
Given a network $F$ with a set of sources $S=\{s_1,s_2,\ldots,s_n\}$ and a set of sinks $T=\{t_1,t_2,\ldots,t_m\}$, how to find the maximum flow across $F$?

原图 (a) 中间列从上到下记为 $a,b,c,d$，汇合点记为 $e$。弧与容量为 $s_1\to a:3$，$s_2\to a:4$，$s_2\to b:6$，$s_3\to c:11$，$s_4\to c:2$，$s_4\to d:3$，$a\to t_1:9$，$a\to e:5$，$b\to e:6$，$c\to e:2$，$c\to t_2:1$，$d\to t_2:4$，$e\to t_1:11$，$e\to t_2:2$。

### Solution
**思路** 先把多个供给点和接收点的净流量集中起来。

1. **课件图 (b)** 增加超级源 $s$ 与超级汇 $t$。对所有原源点加 $s\to s_i$，原汇点加 $t_j\to t$，容量取原边容量总和即可。
2. 每个原源点的净流出由新增边供给，原汇点的净流入由新增边带走。反过来删掉新增弧即可恢复原网络的流。两个问题流值相同。
3. **AI 补充算例** $a$ 从 $s_1,s_2$ 收 3、4，全部送 $t_1$。$b$ 从 $s_2$ 收 6 送 $e$。$c$ 从 $s_3$ 收 3，送 2 给 $e$ 和 1 给 $t_2$。$d$ 从 $s_4$ 收 3 给 $t_2$。$e$ 收到的 8 全部给 $t_1$。总流量 $7+6+3+3=19$。
4. 将超级源、四个原源及 $c$ 放源侧，其余放汇侧。割值 $3+4+6+3+2+1=19$。

**答案** One ordinary max-flow computation on the augmented network suffices. The pictured instance has maximum value **19**.

## L23 Q4 | Ford–Fulkerson 手算最大流 | 23 | 42
Can you compute the max-flow using Ford-Fulkerson algorithm for the following flow network?

![按题图重绘，斜边方向为 f 到 b](figures/l23-flow.svg)

图中弧容量为 $s\to a:4$，$s\to b:2$，$s\to c:6$，$a\to b:2$，$b\to c:2$，$a\to d:3$，$a\to e:6$，$b\to e:3$，$f\to b:3$，$c\to f:10$，$d\to e:6$，$e\to f:6$，$d\to t:3$，$e\to t:2$，$f\to t:4$。

### Solution
**思路** 先看三条汇边，容量总和是 9。尝试把它们全部送满，就能同时得到可行解和最优性证明。注意这里汇边的容量与 p.8 示例不同。

1. 零流开始，$s\to a\to d\to t$，送 $\min(4,3,3)=3$。
2. $s\to b\to e\to t$，送 $\min(2,3,2)=2$，累计 5。
3. $s\to c\to f\to t$，送 $\min(6,10,4)=4$，累计 9。
4. 三条路径互不共边。各中间点守恒，其余边流量为 0。三条入汇弧均饱和，不再有增广路。

**答案** The flow value is **9**. The cut $(V\setminus\{t\},\{t\})$ has capacity $3+2+4=9$, proving optimality.

## L24 Q1 | 构造密度判定网络并求最稠密子图 | 24,23 | 19
Can you draw the flow network for the graph below and also find its DS?

![三角形 BCD 外接叶子 A，按原图重绘](figures/l24-ds.svg)

原图为无向图，边集 $\{AB,BC,BD,CD\}$。

### Solution
**思路** 先照课件的容量公式构图。最后检查删去度数只有 1 的 A 是否会严格提高密度。

1. $n=m=4$。按 $A,B,C,D$ 排列，度数为 $1,3,2,2$。
2. 加源和汇。每条无向边变成两条相反方向的单位容量弧。其余容量如下。

```
s → A,B,C,D     each 4
A → t           3+2g
B → t           1+2g
C → t           2+2g
D → t           2+2g
A ↔ B, B ↔ C, B ↔ D, C ↔ D
                each direction 1
```

3. 三角形 $BCD$ 的密度为 $3/3=1$。保留 A 时密度为 $4/4=1$，两者相同。其余三点集至多 2 条边，两点集至多 1 条边，单点为 0。
4. 用割复核。选定集合 $X$ 的割费用是 $16+2g|X|-2|E(X)|$。在 $g=1$ 时，空集、三角形和整图都得到 16，无割更小。

**答案** $D_{\mathrm{opt}}=1$。Both $G[\{B,C,D\}]$ and the whole graph are densest subgraphs.
