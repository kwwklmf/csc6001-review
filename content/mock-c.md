**Closed book · 110 minutes · 100 marks · 8 questions**

Answer all questions. Show your reasoning and label your diagrams. Equivalent correct algorithms earn full credit when they meet the requested bounds.

**Master Theorem.** For $T(n)=aT(n/b)+\Theta(n^d)$ with constants $a\ge1$, $b>1$, $d\ge0$ and constant positive base cost, let $p=\log_b a$. Then $T(n)$ is $\Theta(n^p)$ if $p>d$, $\Theta(n^d\log n)$ if $p=d$, and $\Theta(n^d)$ if $p<d$.

## C1 | Loops inside a recursion [12 marks] | 4 | 9
Let $n=2^{2^h}$ for an integer $h\ge0$. Evaluate both recursive calls independently. Assume that arithmetic, including the exact square root, takes constant time.

    F(x):
        if x == 2: return 1
        i = 1
        s = 0
        while i < x:
            s = s + 1
            i = 2 * i
        return s + F(sqrt(x)) + F(sqrt(x))

**(a) [3 marks]** For $n=256$, how many times is the line that increments $s$ executed over the entire call tree? What value does $F(256)$ return?

**(b) [6 marks]** Give the running-time recurrence and solve it in $\Theta$ notation as a function of $n$. Show your steps.

**(c) [3 marks]** Suppose each distinct argument is evaluated only once, with subsequent calls returning the stored value in constant time. The cache is initially empty. Give the new tight running time and justify it.

### Solution
讲义定位　L1 pp. 32–34 · L2 pp. 3–7 · L4 pp. 6–11 · L5 pp. 14–16 · L25 p. 2

**(a) 3 分** 参数依次为 $256,16,4,2$，各层调用数为 $1,2,4,8$。前三层每次调用分别循环 $8,4,2$ 次，所以累计执行 $1\cdot8+2\cdot4+4\cdot2=24$ 次（2 分）。还有 $8$ 个叶子各返回 $1$，故 $F(256)=24+8=\boxed{32}$（1 分）。

**(b) 6 分** 每次循环让 $i$ 翻倍，恰好执行 $\log_2 x$ 次。于是 $T(2)=\Theta(1)$，且（2 分）
$$
T(n)=2T(\sqrt n)+\Theta(\log_2 n).
$$
令 $m=\log_2 n$，定义 $S(m)=T(2^m)$。因 $\sqrt{2^m}=2^{m/2}$，有 $S(m)=2S(m/2)+\Theta(m)$（2 分）。每层工作量为 $\Theta(m)$，共 $\log_2 m$ 个内部层，叶子合计 $\Theta(m)$。所以 $S(m)=\Theta(m\log m)$（1 分），代回得 $\boxed{T(n)=\Theta(\log n\log\log n)}$（1 分）。

**(c) 3 分** 每层只有一个新参数（1 分）。各层循环次数相加为 $m+m/2+\cdots+2=2m-2$（1 分）。查询缓存还需 $O(1+\log m)$ 时间，而根调用本身就有 $m$ 次循环。因此新时间为 $\boxed{\Theta(\log n)}$（1 分）。

**英文作答句** All calls at a given depth have the same argument, so only one of them executes the loop after memoization.

**自查** 循环执行次数与函数返回值相差叶子贡献。算运行时间时还要计入基础情形的常数成本。

## C2 | Scheduling with a changeover time [14 marks] | 7 | 9
All $n$ jobs are ready at time zero. One machine processes them one at a time without preemption. Job $i$ takes $p_i>0$ time and has weight $w_i>0$. Between consecutive jobs the machine must spend a fixed time $s>0$ on a changeover. There is no changeover before the first job. The objective is to minimize $\sum_i w_i C_i$, where $C_i$ is the time at which job $i$ finishes.

**(a) [4 marks]** A proposed rule orders jobs by decreasing $w_i/p_i$. For $s=1$ and jobs $A,B,C$ with $(p_i,w_i)=(4,9),(1,3),(2,5)$ respectively, compute the cost of this rule. Is it optimal? Support your answer with a schedule.

**(b) [7 marks]** Derive a greedy ordering rule for arbitrary inputs and prove that it is optimal.

**(c) [3 marks]** Give pseudocode for constructing a schedule and computing its cost. State the running time.

### Solution
讲义定位　L7 pp. 21–24, 29–33

**(a) 4 分** 原规则按 $3,5/2,9/4$ 降序排出 $B,C,A$，完成时刻为 $1,4,9$，成本 $3\cdot1+5\cdot4+9\cdot9=104$（2 分）。改排 $A,C,B$，完成时刻为 $4,7,9$，成本 $9\cdot4+5\cdot7+3\cdot9=98$，可知原规则并非最优（2 分）。

**(b) 7 分** 权重均为正，额外空闲只会增加成本，可设机器从时刻零开始连续工作，只留必要的切换时间。设相邻两项从时刻 $t$ 开始处理。先做 $i$ 再做 $j$ 时，这两项的成本为
$$
K_{ij}=w_i(t+p_i)+w_j(t+p_i+s+p_j).
$$
互换后，这一段的总长度仍为 $p_i+s+p_j$，故其余任务的完成时刻不变（列式和说明局部性共 2 分）。相减得（2 分）
$$
K_{ij}-K_{ji}=w_j(p_i+s)-w_i(p_j+s).
$$
因此 $i$ 排在 $j$ 前面不更差，当且仅当 $w_i/(p_i+s)\ge w_j/(p_j+s)$。按此比值降序排列，平局任选（1 分）。任取一个最优排程，反复交换相邻逆序对，每次都不增加成本，最终得到上述顺序。等比值的任务互换也不改变成本，故该规则最优（2 分）。

**(c) 3 分** 排序 1 分，正确累计时间和成本 1 分。

    sort jobs by decreasing w[i] / (p[i] + s)
    t = cost = 0
    for i in the sorted order:
        t = t + p[i]
        cost = cost + w[i] * t
        t = t + s
    return (sorted order, cost)

切换在计入当前任务成本后发生，最后一次增加的 $s$ 不参与任何成本。排序用 $O(n\log n)$ 时间，扫描用 $O(n)$ 时间，总时间为 $O(n\log n)$（1 分）。

**英文作答句** Swapping an adjacent inversion preserves every other completion time and never increases the total cost.

**自查** 交换相邻两项时，后面的任务为什么不变？把这一段的总时长写出来即可。

## C3 | Randomized assignment [12 marks] | 16 | 10
**Probability bounds.** If $X$ is a sum of independent Bernoulli variables, $\mu=\mathbb E[X]>0$ and $0<\varepsilon<1$, then

$$
\Pr(|X-\mu|\ge\varepsilon\mu)\le2e^{-\varepsilon^2\mu/3}.
\qquad
\Pr\!\left(\bigcup_i A_i\right)\le\sum_i\Pr(A_i)\quad\text{for any events } A_i.
$$

Each student independently chooses one of three lab sessions uniformly at random. There are 20 courses, each with 360 distinct students. A student may take several courses but makes only one choice for all of them. A course is balanced if **each** session receives strictly more than 60 and strictly fewer than 180 of its students.

**(a) [3 marks]** For a fixed course and a fixed session, define a sum of indicator variables for the number assigned to that session. Find its expectation.

**(b) [4 marks]** Use the two-sided Chernoff bound to bound the probability that this count violates the requirement.

**(c) [5 marks]** Prove that a single assignment balancing all 20 courses exists. Explain why overlapping enrolments do not invalidate your proof. You may use $e^{10}>20{,}000$.

### Solution
讲义定位　L16 pp. 5, 18, 22

**(a) 3 分** 固定一门课和一个时段。若该课第 $i$ 名学生选中该时段，则 $X_i=1$，否则 $X_i=0$（1 分）。同一门课的 360 名学生互不相同，故这些变量独立且成功概率均为 $1/3$（1 分）。人数 $X=\sum_{i=1}^{360}X_i$ 的期望为 $\mu=360/3=120$（1 分）。

**(b) 4 分** 恰好 60 人或 180 人也算失败。坏事件为 $X\le60$ 或 $X\ge180$，即 $|X-120|\ge60$（1 分）。相对偏差 $\varepsilon=60/120=1/2$（1 分），因此（2 分）

$$
\Pr(|X-120|\ge60)\le 2\exp\!\left(-\frac{(1/2)^2\cdot120}{3}\right)=2e^{-10}.
$$

**(c) 5 分** 共有 $20\cdot3=60$ 个“课程、时段”组合（1 分）。由并集界，至少有一个组合失败的概率满足下式（2 分）。

$$
\Pr(\text{at least one violation})\le 60\cdot 2e^{-10}<0.006.
$$

所有要求同时满足的概率大于 $0.994$，故至少存在一种可行分配（1 分）。选课重叠会让不同课程的坏事件相关，但并集界允许这种相关性（1 分）。

**英文作答句** The union bound does not require independent events. Since the failure probability is below one, a balanced assignment exists.

**自查** 先在固定课程和时段内检验独立性，再合并坏事件。两个步骤用到的条件不同。

## C4 | Random walks [12 marks] | 17 | 10
Let $X_t$ denote the position of a walker at time $t$. She starts at vertex $A$ at time 0. From $A$ she moves to $B$ with probability $1/3$ and to $C$ with probability $2/3$. From either $B$ or $C$ she returns to $A$ with probability 1.

**(a) [4 marks]** Write the transition matrix $P$ in the order $(A,B,C)$, using column vectors $p_{t+1}=Pp_t$. Find $p_1$ and $p_2$.

**(b) [3 marks]** To estimate $\Pr(X_t=A)$, a student reports the fraction of times the walker is at $A$ among steps $1,\ldots,t$ of a single walk. For even $t\ge2$, calculate the reported value and the true probability. Is this estimator unbiased?

**(c) [5 marks]** For a general graph and a fixed start vertex, design an unbiased simulation estimator for $\Pr(X_t=v)$. Use $N$ independent walks. Justify your answer and give the running time if sampling one transition takes constant time. Assume $t\ge1$.

### Solution
讲义定位　L17 p. 5 · L16 pp. 23–26

**(a) 4 分** 列向量约定下，第 $j$ 列给出从顶点 $j$ 出发一步后的分布。第一列是从 $A$ 出发，后两列都回到 $A$（2 分）。第一步只能到 $B,C$（1 分），第二步一定回到 $A$（1 分）。

$$
P=\begin{pmatrix}0&1&1\\ 1/3&0&0\\ 2/3&0&0\end{pmatrix},
\qquad
p_1=\begin{pmatrix}0\\1/3\\2/3\end{pmatrix},
\qquad
p_2=\begin{pmatrix}1\\0\\0\end{pmatrix}.
$$

**(b) 3 分** 每个奇数步都离开 $A$，每个偶数步都回到 $A$。在第 $1$ 至第 $t$ 步中，恰好 $t/2$ 次位于 $A$，所以报告值恒为 $1/2$（1 分）。第 $t$ 步位于 $A$ 的概率为 $1$（1 分）。估计量的期望是 $1/2$，有偏，增加偶数步数也消不掉偏差（1 分）。

**(c) 5 分** 每轮从指定起点重新出发，独立模拟恰好 $t$ 步，只在终点为 $v$ 时把计数加一（2 分）。设 $I_j$ 表示第 $j$ 轮是否满足这一条件，返回 $\hat p=N^{-1}\sum_{j=1}^N I_j$（1 分）。每个 $I_j$ 的期望都是 $\Pr(X_t=v)$，由期望线性性，$\mathbb E[\hat p]=\Pr(X_t=v)$（1 分）。共模拟 $Nt$ 次转移，时间 $\Theta(Nt)$（1 分）。

**英文作答句** Average the indicators of ending at $v$ after exactly $t$ steps over independent runs.

**自查** 把终点时刻改为奇数，回到起点的概率变成零。时间平均仍统计了之前所有偶数时刻。

## C5 | Deleting the median in a binary search tree [12 marks] | 25 | 11
Each node $v$ stores a distinct key and the number $\mathrm{size}(v)$ of nodes in its subtree, including itself. An empty subtree has size 0. Sizes are omitted from the drawing.

![Binary search tree](mock-bst.png)

**(a) [4 marks]** Find the median using subtree sizes. Show the search path and the 1-based rank sought within each visited subtree. Delete the median using its in-order successor. Give the new keys and sizes along the affected path.

**(b) [6 marks]** For any such tree with an odd number of nodes and height $h$ (measured in nodes), give an $O(h)$ algorithm that returns the median key, deletes it and maintains all subtree sizes. Justify your algorithm.

**(c) [2 marks]** If the original tree has $n$ nodes, does this algorithm always take $O(\log n)$ time? Explain.

### Solution
讲义定位　L25 p. 5（在课堂题上增加子树大小字段）

**(a) 4 分** 11 个节点的中位数排第 6。每到一个节点，把当前目标排名和左子树大小加 1 比较。

| 当前键 | 左子树大小 | 当前目标排名 | 下一步 |
|---:|---:|---:|:---|
| 20 | 8 | 6 | 进入左子树，仍找第 6 |
| 9 | 3 | 6 | 进入右子树，找第 $6-4=2$ |
| 13 | 1 | 2 | 找到中位数 13 |

路径和排名 2 分。用后继 16 替换 13，再把原先 16 的右孩子 18 接到替换后节点的右边（1 分）。从根往下，受影响的节点按 $(\text{key},\text{size})$ 记为 $(20,10),(9,7),(16,3)$。节点 18 自身大小仍为 1（1 分）。

**(b) 6 分** 从根开始，令 $k=(\mathrm{size}(\mathrm{root})+1)/2$。在当前节点 $v$，令 $r=1+\mathrm{size}(v.\mathrm{left})$。根据搜索树的顺序，当前子树内恰有 $r-1$ 个比它小的键。若 $k<r$，向左找第 $k$ 小。若 $k>r$，向右找第 $k-r$ 小。若相等，保存当前键作为返回值（2 分）。

若该节点至多有一个孩子，直接用孩子或空指针替代它，并更新父节点的指针或树根。有两个孩子时，找到右子树最左节点，把它的键复制到当前节点，再用它的右孩子替代它。后继没有左孩子，替换后仍满足左小右大的顺序（2 分）。

递归返回时，对保留的路径节点自底向上重算 $\mathrm{size}(v)=1+\mathrm{size}(v.\mathrm{left})+\mathrm{size}(v.\mathrm{right})$，路径以外的子树大小不变（1 分）。查找并继续向下删除后继，至多沿一条根到叶的路径往返，每个节点常数工作，时间 $O(h)$（1 分）。

**(c) 2 分** 不保证。若每个节点只有右孩子或没有孩子，树高为 $n$（1 分），找到中位数就要访问 $(n+1)/2$ 个节点，耗时 $\Theta(n)$（1 分）。

**英文作答句** Moving right skips the left subtree and the current node, so the desired rank decreases by the size of the left subtree plus one.

**自查** 删除有两个孩子的节点时，真正移走的是后继所在的节点。别漏掉后继的右子树。

## C6 | A randomized minimum cut [12 marks] | 22 | 11
An undirected graph on $a,b,c,d$ has exactly the five edges $ac,ad,bc,bd,cd$. Karger's algorithm repeatedly contracts a uniformly random remaining edge until two supervertices remain. Keep parallel edges and discard self-loops.

![The five edges of the graph](mock-diamond.png)

**(a) [3 marks]** List every global minimum cut, counting a cut and its reverse only once. Justify completeness.

**(b) [6 marks]** Compute the exact probability of returning any minimum cut in one run. Show how the probability depends on the first edge contracted.

**(c) [3 marks]** Keep the smallest cut found in $r$ independent runs. What is the smallest $r$ giving success probability at least $0.95$ on this graph?

### Solution
讲义定位　L22 pp. 3–6, 9–16, 20–28

**(a) 3 分** 四个单点割按 $a,b,c,d$ 排列，大小依次为 $2,2,3,3$（1 分）。把四个点分成两对还有三种可能。$ab\mid cd$ 有 4 条跨边，$ac\mid bd$ 和 $ad\mid bc$ 各有 3 条（1 分）。所以最小割值是 2，只有单独隔开 $a$ 或 $b$ 两种（1 分）。

**(b) 6 分** 每次运行只收缩两次。先固定第一次的结果，再数第二次可选的原边。

- 第一次选 $cd$ 的概率为 $1/5$。收缩后新点与 $a,b$ 各有两条边。第二次无论选哪一条，都会留下 $a$ 或 $b$ 作为单点，条件成功率为 1（2 分）。
- 其余四条边对称，合计概率 $4/5$。以先选 $ac$ 为例，新点 $X=\{a,c\}$ 与 $d$ 有两条边，与 $b$ 有一条边，另有 $bd$。要保住单点 $b$，第二次只能收缩 $Xd$。所以条件成功率为 $2/4$（3 分）。

按第一步分情况求和（1 分）。

$$
p=\frac15\cdot1+\frac45\cdot\frac24=\frac35.
$$

**(c) 3 分** 取历次最小值，只在每次均失败时失败。独立性给出失败概率 $(2/5)^r$（1 分）。$r=3$ 时为 $0.064$，$r=4$ 时为 $0.0256$（1 分）。所以最少做 4 次（1 分）。

**英文作答句** Parallel edges count separately. After contracting $ac$, two of the four remaining edges preserve the cut isolating $b$.

**自查** 区分保住指定割和返回任意最小割。通用成功率下界无法直接给出这个实例的精确值。

## C7 | Assigning students to projects and mentors [14 marks] | 23 | 12
Each project needs one student and one mentor. A student may join at most one project, a project may run at most once, and a mentor may supervise at most one project. Each project has a list of eligible students and a separate list of eligible mentors. Any pair from the two lists is allowed.

**(a) [4 marks]** Give a largest feasible assignment for the instance below and prove its optimality.

| Project | Eligible students | Eligible mentors |
|:---|:---|:---|
| $P$ | $a,b$ | $x,y$ |
| $Q$ | $a,c$ | $z$ |
| $R$ | $b,c$ | $z$ |

**(b) [4 marks]** A proposed flow network has one vertex per student, project and mentor. It has arcs from the source to students, students to eligible projects, projects to eligible mentors and mentors to the sink. All capacities are 1. Exhibit a flow on this instance showing why this model can overestimate the answer.

**(c) [6 marks]** Correct the model for arbitrary input. Explain how to recover an assignment and prove that the maximum flow value equals the maximum number of projects that can run.

### Solution
讲义定位　L23 pp. 9, 15–19, 24, 40–41

**(a) 4 分** 安排 $a$ 做 $P$，由 $x$ 指导。安排 $c$ 做 $Q$，由 $z$ 指导。两组没有冲突，可以开 2 个项目（2 分）。$Q$ 和 $R$ 都只有导师 $z$，最多开一个。即使再开 $P$ 也只有 2 个，所以该方案最优（2 分）。

**(b) 4 分** 沿以下三条路径各送 1 单位流（2 分）。

$$
s\to a\to P\to x\to t,\quad
s\to b\to P\to y\to t,\quad
s\to c\to Q\to z\to t.
$$

三条路径没有共用任何弧，每条弧的容量限制都满足，$P$ 处流入和流出也都是 2（1 分）。但这相当于重复开了 $P$。模型给出 3，超过真实最优值 2（1 分）。

**(c) 6 分** 把每个项目 $j$ 拆成 $j_{\mathrm{in}}$ 和 $j_{\mathrm{out}}$，中间连容量为 1 的有向边。学生只连到入口，出口只连向导师。源到学生、导师到汇的容量仍为 1，资格边也保持容量 1（2 分）。

每个合法三元组可沿 $s\to i\to j_{\mathrm{in}}\to j_{\mathrm{out}}\to h\to t$ 送 1 单位流。不同三元组不重复使用学生、项目或导师，因此任意 $k$ 项安排都给出值为 $k$ 的可行流（1 分）。

从零流开始用整数容量增广，可得到整数最大流（1 分）。对每条流量为 1 的项目内部边，按守恒找到唯一送入 1 的学生和唯一接收 1 的导师，输出这组三元组。两端单位容量保证学生和导师也各用至多一次（1 分）。每单位流恰好经过一条项目内部边，所以能恢复同样多的项目，两个最优值相等（1 分）。

**英文作答句** A unit capacity on each incident arc still allows two units through a project. Splitting the vertex gives all assignments to that project a single shared capacity.

**自查** 从学生到导师的两条路径即使没有共用边，也可能都经过同一个项目。

## C8 | Ties in Huffman coding [12 marks] | 8 | 12
Four symbols $A,B,C,D$ have frequencies $2,3,5,5$, respectively. Use binary Huffman coding. Ties may be broken arbitrarily.

**(a) [5 marks]** Construct two Huffman codes in which the length of the codeword for $A$ is different. Show the merges and give all codewords for each code.

**(b) [3 marks]** Compute the total number of bits in each encoding. Can a binary prefix code for these frequencies use fewer bits? Justify your answer.

**(c) [4 marks]** For general positive frequencies, prove that the weighted path length of a Huffman tree equals the sum of all merge weights. Explain why tie-breaking cannot change that sum.

### Solution
讲义定位　L8 pp. 10–12, 16–26, 33–36

**(a) 5 分** 先合并 $A,B$ 得到 $X$，权重 $2+3=5$。现在 $X,C,D$ 都是 5，可以任选两个（1 分）。

- 方案一合并 $C,D$ 得到权重 10，再把 $X$ 和它合并。四个字符的深度都是 2（2 分）。
- 方案二合并 $X,C$ 得到权重 10，再与 $D$ 合并。$A$ 的深度变成 3（2 分）。

| 方案 | $A$ | $B$ | $C$ | $D$ |
|:---|:---|:---|:---|:---|
| 一 | 00 | 01 | 10 | 11 |
| 二 | 100 | 101 | 11 | 0 |

每行任一完整码字都不会成为另一完整码字的前缀。左右子树互换后得到的码字也可以。

**(b) 3 分** 方案一需要 $(2+3+5+5)\cdot2=30$ 位（1 分）。方案二需要 $2\cdot3+3\cdot3+5\cdot2+5\cdot1=30$ 位（1 分）。两次都遵守合并最小两项的规则。由 Huffman 最优性定理，没有使用更少位的二进制前缀码（1 分）。

**(c) 4 分** 先把每个字符看成一棵深度为 0 的树。每次合并权重为 $p,q$ 的两棵树时，内部所有叶子的深度恰好加一。加权路径长度增加了两棵树全部叶子的频率之和 $p+q$（2 分）。把每次增加量相加就是最终的加权路径长度（1 分）。

每轮都移除权重多重集合中最小的两个数，再插入它们的和。同权时无论选中哪棵树，这个多重集合的变化都相同，因此往后每一步的合并权重也相同（1 分）。本题可用 $5+10+15=30$ 交叉验算。

**英文作答句** The multiset of remaining weights is independent of tie-breaking, even though the depths of individual symbols may change.

**自查** 两棵最优树的叶子深度可以不同。把每轮合并的权重相加，能快速校验编码的总位数。
