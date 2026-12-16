# CSC6001 · Lecture 12–14｜NP 问题定义与归约速查

按课件的判定版本整理。讲义页码对应 PDF 页序。[Lecture 12](lecture-12.html) · [Lecture 13](lecture-13.html) · [Lecture 14](lecture-14.html)

## 一、归约速查

$A\le_p B$ 表示有一个多项式时间可计算的函数 $f$，对 **每个** 实例 $x$ 都有 $x\in A\iff f(x)\in B$。箭头从原题指向构造出的新题。能解右边，就能解左边。证明 $B$ 难，从已知难的 $A$ 出发。

| 归约方向 | 构造要点 | 课件页码 |
|---|---|---|
| PARTITION → KNAPSACK（精确和） | 数列不变，目标取总和一半。总和奇数时输出固定 No 实例 | L13 pp.9–12 |
| KNAPSACK（精确和）→ PARTITION | 原总和 $S$，目标 $K$。添加 $S+2K$ 与 $2S$，迫使两数各占一边 | L13 pp.13–16 |
| CIRCUIT-SAT → SAT | 每根线一个变量，各门写双向约束，强制输出为真 | L13 pp.27–30 |
| SAT → 3-CNF-SAT | 语法树内部节点引入变量，根为真，局部约束转 CNF，短子句补到三个文字 | L14 pp.5–10 |
| 3-CNF-SAT → CLIQUE | 每个子句三个点，跨子句且不互否才连边。目标团大小等于子句数 | L14 pp.11–15 |
| CLIQUE → VERTEX-COVER | $(G,k)\mapsto(\bar G,n-k)$ | L14 pp.16–19 |
| CLIQUE → IND-SET | $(G,k)\mapsto(\bar G,k)$ | L14 pp.20–22，练习 34-1 |
| IND-SET ↔ VERTEX-COVER | $(G,k)\mapsto(G,n-k)$ | L14 p.22，等价关系直接推出 |
| HAM-CYCLE → TSP | 补成完全图。原边费用 0，新增边费用 1，预算 0 | L14 pp.23–26 |

**另有三条只标方向或在文字里提及的关系**。L14 pp.4、28 画出 3-CNF-SAT → SUBSET-SUM、VERTEX-COVER → HAM-CYCLE。p.23 还提到从 3-CNF-SAT 可归约到 HAM-CYCLE。第六节解释这些关系。L13 pp.23–24 的历史清单与路线图单列在最后。

## 二、每道题究竟问什么

### 1. 分清问题类别（L12 pp.9–13、18–29、36–38，L13 pp.7–8、19、33–34）

- **P** 里的判定问题可以用确定性算法在多项式时间内解决。
- **NP** 里的判定问题具有多项式时间验证器。每个 Yes 实例至少有一份长度为输入规模多项式的证书能通过验证，每个 No 实例都没有能通过的证书。
- **NP-hard** 要求每个 NP 问题都能多项式时间归约到该问题。它本身未必在 NP 里。
- **NP-complete（NPC）** 同时满足属于 NP 和 NP-hard。$P\subseteq NP$。任一 NPC 问题有多项式时间算法都会推出 $P=NP$。

**考试写法**　A decision problem $B$ is NP-complete if $B\in\mathrm{NP}$ and every problem $A\in\mathrm{NP}$ is polynomial-time many-one reducible to $B$.

**判定与优化**　“能否用至多 $k$ 个点覆盖所有边”是判定题。“最少用几个点”是优化题。以下 NP 完全性都针对判定版。优化器可直接与门槛比较。若最优值在已知的有界整数范围内，反过来可多次调用判定器做二分查找。这与一次多项式映射的要求不同。

### 2. 逻辑、电路与数值问题

| 问题 | 判定版定义 | Yes 证书与课件位置 |
|---|---|---|
| **CIRCUIT-SAT** 电路可满足性 | 给定由 AND、OR、NOT 组成的组合电路，是否存在输入使指定输出为 1？ | 输入比特，按拓扑顺序计算。L13 pp.21–22 |
| **SAT** 布尔可满足性 | 给定布尔公式 $\phi$，是否存在一组变量真值使整个公式为真？ | 一份赋值，代入求值。L13 p.5、pp.26–28 |
| **CNF-SAT** 合取范式可满足性 | 公式是若干子句的 AND，每个子句是若干文字的 OR。能否让每个子句至少有一个真文字？ | 一份赋值。L13 p.23、L14 p.5 |
| **3-CNF-SAT / 3-SAT** | 课件要求每个子句恰好有三个不同的文字，是否存在使全部子句成立的赋值？文字（literal）指 $x$ 或 $\neg x$ | 一份赋值。L14 pp.5–6 |
| **0–1 KNAPSACK** 0–1 背包 | 每件物品至多选一次。能否选出物品使总重量 $\le C$ 且总价值 $\ge V$？ | 选中物品的下标。L12 pp.10–11、43 |
| **KNAPSACK（L13）/ SUBSET-SUM** 精确子集和 | 给定非负整数 $a_1,\ldots,a_n$ 和整数 $K$，能否选出一组下标 $I$ 使 $\sum_{i\in I}a_i=K$？ | 下标集 $I$。相同数值的不同下标仍可分别选择。L13 pp.9–16、L14 p.4 |
| **PARTITION** 等和划分 | 能否把所有下标分成两组，使 $\sum_{i\in I}a_i=\sum_{i\notin I}a_i$？两组的元素个数可以不同 | 给出一边的下标，另一边取剩余下标。L13 pp.9–16 |

**为什么两种 KNAPSACK 有联系？** 令第 $i$ 件物品的重量和价值都为 $a_i$，容量和价值门槛都为 $K$，同一个和就必须既 $\le K$ 又 $\ge K$。这给出 SUBSET-SUM 到 0–1 KNAPSACK 的一个归约，属于补充理解。

### 3. 图问题

以下按简单无向图 $G=(V,E)$ 书写，$n$ 为顶点数。$\bar G$ 表示补图，顶点不变，两不同顶点间的有边、无边互换。

| 问题 | 判定版定义 | Yes 证书与课件位置 |
|---|---|---|
| **CLIQUE** 团 | 能否选出至少 $k$ 个顶点，使其中每两个不同顶点都有边相连？ | 顶点表，检查每一对。L12 p.43、L14 pp.11–15 |
| **INDEPENDENT-SET / IND-SET** 独立集 | 能否选出至少 $k$ 个顶点，使其中任意两个顶点之间都没有边？ | 顶点表，检查内部无边。L14 pp.20–22 |
| **VERTEX-COVER / NODE COVER** 顶点覆盖 | 能否选出至多 $k$ 个顶点，使每条边至少有一个端点被选？ | 顶点表，逐边检查。L12 pp.23–28、L14 pp.16–19 |
| **HAM-CYCLE** 哈密顿回路 | 图中能否沿已有边经过每个顶点恰好一次，最后回到起点？ | 顶点排列，检查每条相邻边及首尾边。L12 p.43、L14 pp.23–26 |
| **TSP** 旅行商 | 给定带费用的完全图和预算 $K$，是否有一条访问每个顶点恰好一次且回到起点、总费用 $\le K$ 的巡回路线？ | 顶点排列，累加费用，包括回程。L14 pp.23–26 |
| **LONGEST SIMPLE PATH** 最长简单路径 | 无权图中是否有一条不重复顶点、至少经过 $k$ 条边的路径？若题目指定起终点，还要满足端点要求 | 顶点序列，查边、长度与无重复。L12 p.43 |
| **PLANAR $k$-COLORABILITY** 平面图着色 | 给定平面图，能否用至多 $k$ 种颜色给顶点染色，使每条边两端颜色不同？ | 颜色表。$k=1$ 要求无边，$k=2$ 检查二分性，$k=3$ 是 NP 完全情形，$k\ge4$ 对平面图总可行。L12 pp.5–8 |

**读清阈值。** 当 $0\le k\le n$ 时，大小至少 $k$ 的团或独立集可缩到恰好 $k$，大小至多 $k$ 的覆盖可补到恰好 $k$。L14 pp.11、16、20 的文字若严格写成 larger than $k$ 或 smaller than $k$，就分别换成 $\ge k+1$ 或 $\le k-1$。表里按后面正式归约的门槛统一书写。

**L12 里的对照例子。** 给定加权图，MST 判定版问是否有总权重至多 $K$ 的生成树。它与无权或非负权最短路、双序列 LCS、最大连续子数组的常规判定版都属于 P，因而也在 NP 中。p.43 的 Scheduling 取决于模型，不能把所有调度题归到同一类。pp.39–42 的停机问题不可判定，因而不在 NP。

## 三、三个图问题的六个方向（L14 pp.17–22）

**把两件事分开想。**

1. **换图，点集不动。** $U$ 里的点在 $G$ 两两有边，等价于它们在 $\bar G$ 两两无边。团和独立集互换，$k$ 不变。
2. **换点集，图不动。** $U$ 内部没有边，等价于每条边都碰到 $V\setminus U$。独立集和顶点覆盖互换，$k$ 改成 $n-k$。
3. **两步连用。** 团变顶点覆盖，既取补图，又把大小换成 $n-k$。

| 原实例 | 同等答案的第一个实例 | 同等答案的第二个实例 |
|---|---|---|
| CLIQUE$(G,k)$ | IND-SET$(\bar G,k)$ | VERTEX-COVER$(\bar G,n-k)$ |
| IND-SET$(G,k)$ | CLIQUE$(\bar G,k)$ | VERTEX-COVER$(G,n-k)$ |
| VERTEX-COVER$(G,k)$ | IND-SET$(G,n-k)$ | CLIQUE$(\bar G,n-k)$ |

**课件 p.22 的六点例子。** 在 $G$ 中，$U=\{u,v,x,y\}$ 四个点两两相连。换成 $\bar G$ 后，这四点内部完全没有边，所以它们是大小 4 的独立集。补图里的每条边都只能碰到余下的 $z$ 或 $w$，因此 $\{z,w\}$ 是大小 $6-4=2$ 的顶点覆盖。

**English proof.** A set $U$ is a clique in $G$ if and only if no two vertices of $U$ are adjacent in $\bar G$. This holds if and only if every edge of $\bar G$ has an endpoint in $V\setminus U$. Hence $G$ has a clique of size at least $k$ if and only if $\bar G$ has a vertex cover of size at most $n-k$. Taking the graph complement takes $O(n^2)$ time. The same equivalences work in reverse.

## 四、两道数值归约，直接用课件数字算（L13 pp.9–16）

### PARTITION → KNAPSACK

给定 $5,6,7,8$，总和 $S=26$。等分要求每边是 13，所以交给精确子集和的输入是 $(5,6,7,8;K=13)$。取 $5+8=13$，余下 $6+7=13$。

**English proof.** Let $S$ be the sum. If $S$ is odd, output a fixed no-instance such as $([2],1)$. Otherwise keep all items and set the target to $S/2$. A subset reaches the target if and only if it and its complement have equal sums. Computing the sum and target takes polynomial time in the input bit length.

### KNAPSACK → PARTITION

现在目标是 $K=11$，而总和的一半是 13。要让和为 11 的一组与和为 15 的一组打平，前者就要多补 4。还必须保证补进去的两个数不会跑到同一边。

课件用 $H=S/2$，加入 $2H+2K$ 与 $4H$。直接用 $S$ 写就是 **$S+2K$ 和 $2S$**。新增后总和 $4S+2K$，每边必须是 $2S+K$。

- 本例 $S=26$，新增 $48,52$，每边目标为 $63$。
- 原问题有解 $5+6=11$，因此可以分成 $5+6+52=7+8+48=63$。
- 反过来，$48+52>63$，两数必须分开。拿到 52 的一组，旧数必须恰好凑出 $63-52=11$。

**English proof.** For $K<0$ or $K>S$, output a fixed no-instance $[1]$. If $S=0$ and $K=0$, output a fixed yes-instance $[1,1]$. Otherwise append $S+2K$ and $2S$. Each side must sum to $2S+K$. A subset of sum $K$ together with $2S$ reaches this value, and so does its complement together with $S+2K$. Conversely, the new items sum to $3S+2K>2S+K$, so they must be separated. The side containing $2S$ therefore contains old items of sum exactly $K$. Addition and doubling use polynomially many bit operations.

[复习站的 2022 期末第 5 题](final-2022.html#q5) 也考了这两个方向。站内真题解答使用另一组有效的大数，考试任选一种完整构造即可。

## 五、逻辑题如何变成图题，再变成带权图题

### CIRCUIT-SAT → SAT（L13 pp.27–30）

给电路每根线一个变量，输出线为 $o$。每个门写出一个双向等价约束，例如 AND 门写成 $z\leftrightarrow(a\land b)$。最后把 $o$ 与所有约束用 AND 连接。**漏写 $o$ 会允许输出为 0 的合法电路运行。**

**English proof.** An input making the circuit output one extends to a satisfying assignment by evaluating all wires. Conversely, every satisfying assignment obeys each gate equation, so induction in topological order gives the actual wire values. The output constraint forces the circuit to accept. There is one local equation per gate, of total size polynomial in the circuit description.

### SAT → 3-CNF-SAT（L14 pp.5–10）

1. 把公式画成二叉语法树，每个内部节点用新变量记录输出，要求根为真。
2. 每个新变量与原来的逻辑运算写成双向等价。例如 $z\leftrightarrow(a\land b)$ 可写成 $(\neg z\lor a)\land(\neg z\lor b)\land(z\lor\neg a\lor\neg b)$。一般做法是对局部约束列真值表，为每个使约束为假的输入行写一个恰好排除该行的子句。
3. 删掉恒真子句、合并重复文字。三文字子句保留。二文字子句 $D=a\lor b$ 改为 $(D\lor p)\land(D\lor\neg p)$。一文字子句 $a$ 改为下列四个子句的合取，$p,q$ 均为新变量。

$$
(a\lor p\lor q)\land(a\lor p\lor\neg q)
$$
$$
{}\land(a\lor\neg p\lor q)\land(a\lor\neg p\lor\neg q).
$$

**English proof.** A satisfying assignment extends to the node values given by the parse tree. Conversely, the local equations force those values, and the root must be true. Padding a true clause makes every replacement clause true. If the original clause is false, every choice of the new bits falsifies one replacement clause. Each node involves at most three variables and generates only constantly many clauses, so the construction is polynomial.

**课件勘误。** 以 L14 p.7 的语法树为准，pp.8–9 两处应保留原运算，即 $y_3\leftrightarrow(x_1\to x_2)$ 和 $y_6\leftrightarrow(\neg x_1\leftrightarrow x_3)$。直接改成 AND 会改变语义。

### 3-CNF-SAT → CLIQUE（L14 pp.11–15）

假设有 $m$ 个子句。每个子句建三个点，分别对应三个文字的这一次出现。两个点之间连边当且仅当它们来自**不同子句**且**不互为否定**。输出 $(G,m)$。

**课件 p.13 的例子。** 从 $(x_1\lor\neg x_2\lor\neg x_3)$、$(\neg x_1\lor x_2\lor x_3)$、$(x_1\lor x_2\lor x_3)$ 分别选 $x_1,x_2,x_1$。两个 $x_1$ 来自不同子句，是两个点，可以相连。$x_1$ 和 $\neg x_1$ 才是冲突。令 $x_1=x_2=1$，三句全真。

**English proof.** From a satisfying assignment choose one true literal occurrence per clause. No two chosen literals are complementary, so the chosen vertices form an $m$-clique. Conversely, a clique of size $m$ contains exactly one vertex from each clause because no two vertices in one clause are adjacent. Its literals never conflict. Set them true and assign the remaining variables arbitrarily. Every clause is satisfied. Testing all pairs of the $3m$ vertices takes $O(m^2)$ pair checks.

### HAM-CYCLE → TSP（L14 pp.23–26）

保留原顶点，补成完全图。原图中的边费用为 0，缺失的边费用为 1，预算 $K=0$。L14 p.24 的 $u\to y\to v\to w\to z\to u$ 全走原边，所以总费用是 0。

**English proof.** A Hamiltonian cycle of the original graph gives a tour of cost zero. Conversely, all costs are nonnegative, so a tour of cost at most zero can use only zero-cost edges, including the edge back to its start. It is therefore a Hamiltonian cycle in the original graph. Constructing the cost matrix takes $O(n^2)$ time.

## 六、只在路线图或一句话中出现的归约

以下是 L14 pp.4、23、28 的关系。构造提示为补充解释，课件没有逐步展开。

- **[3-CNF-SAT → SUBSET-SUM](lecture-14.html#t9)**。用十进制的不同数位分别记录变量和子句。每个变量提供“真、假”两个数，自身列都填 1，子句列记这个取值满足几个文字。每个子句另有两个只能在该列补 1、2 的数。目标数的变量列全为 1，子句列全为 4。每列最多为 6，无进位。前者强制每个变量选一个真值，后者要求每个子句至少有一个真文字，因为只能额外补 0 至 3。
- **[VERTEX-COVER → HAM-CYCLE](lecture-14.html#t10)**。把每条边替换成一段必须遍历的结构，把同一顶点对应的部分串成链。用 $k$ 个选择点把所选的链连成圈。每条边至少有一端被选，才可能经过对应结构的所有顶点。链接给出具体连边及证明。
- **3-CNF-SAT → HAM-CYCLE**。L14 p.23 提到起点与终点。沿 p.4 的路线复合 3-CNF-SAT → CLIQUE → VERTEX-COVER → HAM-CYCLE 即可。每步保持 Yes/No，常数个多项式时间映射的复合仍是多项式时间。

## 七、L13 pp.23–24 的 Karp 清单

p.23 只列题名。以下按课件原编号补充常用判定题表述，方便认题。课件没有为每个名字规定唯一的输入格式，也没有逐条证明 p.24 的箭头。

| 编号 | 英文与中文 | 判定题问什么 |
|---|---|---|
| 1 | CNF-SAT 合取范式可满足性 | 能否让每个子句至少有一个真文字？ |
| 2 | 0–1 INTEGER PROGRAMMING 0–1 整数规划 | 是否存在只含 0、1 的向量 $x$ 满足给定线性约束，例如 $Ax=b$？ |
| 3 | CLIQUE 团 | 能否找出至少 $k$ 个两两相邻的点？ |
| 4 | SET PACKING 集合打包 | 能否从给定集合族中选出至少 $k$ 个两两不相交的集合？ |
| 5 | VERTEX COVER 顶点覆盖 | 能否用至多 $k$ 个顶点覆盖每条边？ |
| 6 | SET COVERING 集合覆盖 | 能否选至多 $k$ 个给定子集，使并集等于全集？ |
| 7 | FEEDBACK ARC SET 反馈弧集 | 有向图能否删至多 $k$ 条弧，使图不再有有向环？ |
| 8 | FEEDBACK NODE SET 反馈顶点集 | 有向图能否删至多 $k$ 个点及其关联边，使图不再有有向环？ |
| 9 | DIRECTED HAMILTONIAN CIRCUIT 有向哈密顿回路 | 能否按弧的方向访问每个点恰好一次并回到起点？ |
| 10 | UNDIRECTED HAMILTONIAN CIRCUIT 无向哈密顿回路 | 无向图中是否有访问每个点恰好一次并回到起点的圈？ |
| 11 | 3-SAT 三文字可满足性 | 每个子句恰好三个文字时能否满足整个公式？ |
| 12 | CHROMATIC NUMBER 色数 | 一般图能否用至多 $k$ 种颜色正确着色？ |
| 13 | CLIQUE COVER 团覆盖 | 能否用至多 $k$ 个团覆盖全部顶点？ |
| 14 | EXACT COVER 精确覆盖 | 能否选一些给定子集，使全集中的每个元素恰好被覆盖一次？ |
| 15 | 3-DIMENSIONAL MATCHING 三维匹配 | 对三个等大的集合 $X,Y,Z$ 和给定三元组集合，能否选出若干三元组，使每个元素恰好出现一次？ |
| 16 | STEINER TREE 斯坦纳树 | 能否用总费用至多 $K$ 的树连接所有指定终端，允许使用其他点？ |
| 17 | HITTING SET 击中集 | 能否选至多 $k$ 个元素，使每个给定集合都至少含有一个被选元素？ |
| 18 | KNAPSACK 精确子集和 | 能否选出若干个给定数，使其和恰好为 $K$？ |
| 19 | JOB SEQUENCING 作业排序 | 一个常用判定版给定工时、截止时间与逾期罚金，问能否在单机上排序，使逾期作业总罚金至多为 $K$？ |
| 20 | PARTITION 等和划分 | 能否把全部给定数分成和相同的两组？ |
| 21 | MAX-CUT 最大割 | 能否将顶点分成两侧，使跨侧边数或跨侧边权之和至少为 $K$？ |

### p.24 的 20 条箭头

同一行右侧多个目标表示从左侧分别归约到各个目标。图中的 Satisfiability 对应清单首项，Node Cover 即 Vertex Cover，HCP 在这里指 Hamiltonian Circuit Problem。

| 起点 | 图中直接指向 |
|---|---|
| Satisfiability | 3-SAT、0–1 Programming、Clique |
| 3-SAT | Chromatic Number |
| Chromatic Number | Clique Cover、Exact Cover |
| Exact Cover | Steiner Tree、Hitting Set、Knapsack、3D Matching |
| Knapsack | Partition、Job Sequencing |
| Partition | Max Cut |
| Clique | Set Packing、Node Cover |
| Node Cover | Feedback Node Set、Feedback Arc Set、Directed HCP、Set Covering |
| Directed HCP | Undirected HCP |

## 八、做题时检查四件事

1. **验解。** 如果题目要求证明 NP-complete，先写新问题的证书、验证方式和多项式时间界。
2. **方向。** 从已知 NP-complete 的 $A$ 出发，给任意输入 $x$ 构造新问题 $B$ 的实例 $f(x)$。
3. **双向。** 从原题的解做出新题的解，再从新题任意一个解恢复原题的解。要否定一个候选归约，只需一个答案发生变化的反例。
4. **规模。** 说明生成的变量、数字位数、顶点或边数，以及构造时间，都是输入长度的多项式。

**English template.** A certificate for $B$ consists of …. We verify it by … in polynomial time, so $B\in\mathrm{NP}$. We reduce the known NP-complete problem $A$ to $B$. Given any instance $x$ of $A$, construct $f(x)$ as follows. …. If $x$ is a yes-instance, …. Conversely, if $f(x)$ is a yes-instance, …. The construction takes … time. Every problem in NP reduces to $A$, so composing its reduction with $f$ gives a polynomial-time reduction to $B$. Thus $B$ is NP-hard and hence NP-complete.

**与 Quiz 2 的联系。** DOUBLE-SAT 属于 [L17 p.3，Exercise 1](exercises.html#l17-exercise-1)。L12–14 提供的是验证和归约方法。给原公式加新变量时，$\phi\land(y\lor\neg y)$ 使每个旧解恰有两种扩展，$\phi\lor y$ 却会把含有变量的无解公式也变成有至少两份解的公式。
