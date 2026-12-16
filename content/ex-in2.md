## L11 p6 | 栈操作的最坏总时间 | 11 | 6–7

**Stack operations.** Suppose that we apply a sequence of $n$ operations on a data structure. What is the time complexity of the procedure?

Implementation with an array or a linked list.

- PUSH(S, x): insert an element x into S, $O(1)$.
- POP(S): pop the top element from S, $O(1)$.
- MULTIPOP(S, k): pop top k elements from S at once, $O(\min(|S|,k))$.

```
MULTIPOP(S, k)
  while not STACK-EMPTY(S) and k > 0
    POP(S)
    k = k − 1
```

$n$ operations take $O(n^2)$ time. Can this be an over-estimation? What if only a few operations take $O(n)$ time and the rest of them take $O(1)$ time?

### Solution

**思路 · Aggregate method** 第 11–12 页数的是弹出元素总数。先考虑空栈，每次压入的实例最多出栈一次。

1. 设一共压入 $p$ 个，普通与批量出栈总共弹出 $q$ 个。最终栈高 $p-q\ge0$。
2. 因此 $p+q\le2p\le2n$。再加上 $n$ 次调用和循环检查的固定成本，总时间仍线性。
3. $n$ 次 PUSH 本身就需要线性时间，所以上界紧。若只出现常数次线性操作，其余常数时间，求和也为线性。

**课件结论** 最坏总时间 $\Theta(n)$，摊还每次 $\Theta(1)$。二次上界成立但不紧。

## L11 p19 | MULTIPOP 的摊还成本 | 11 | 19

Define $\Phi(D_i)$ to be the number of elements in the stack after the $i$-th operation. The stack is initially empty.

MULTIPOP(S, k): $\hat c_i=0$. Practice: justify why it is zero.

### Solution

**思路 · Potential method** 被弹出的每个元素同时贡献 1 单位实际成本和 1 单位势能下降。

1. 记弹出前栈高为 $h$，实际弹出 $r=\min(h,k)$ 个，弹出后为 $h-r$。
2. 只计弹出动作时 $\hat c_i=r+(h-r)-h=0$。空栈也给出相同结果。
3. 势能从零开始且非负，故前面 PUSH 储存的费用足够支付此次删除。

**答案** 按第 19 页的计费规则为 0。AI 补充，若另计调用和停止检查则为 $O(1)$。

## L11 p20 | 计数器翻转次数 | 11 | 20–25

Suppose that a counter is initially zero. We increment the counter $n$ times. How many bits are altered throughout the process?

Implementation with a $k$-bit array.

```
INCREMENT(A)
  i = 0
  while i < A.length and A[i] == 1
    A[i] = 0
    i = i + 1
  if i < A.length
    A[i] = 1
```

### Solution

**思路 · Binary counter** 按位观察，各位并不同频翻转。课件第 21–25 页提供三条路线。

1. 位 $j$ 从最低位 0 算起，在每个 $2^j$ 的正倍数翻转，总数为 $\sum_{j=0}^{k-1}\lfloor n/2^j\rfloor<2n$，其中 $n>0$。
2. 核算法给每次 0 变 1 收 2，留 1 支付未来清零。每次增加至多新设一位。
3. 势能取 1 的个数。末尾有 $r$ 个 1 且不溢出时，成本 $r+1$，势能变化 $1-r$，合计 2。若全为 1，成本 $k$，势能下降 $k$。

**答案** 总翻转 $\Theta(n)$。例如四位计数器加 8 次共 $8+4+2+1=15$ 次翻转。

## L11 pp26–28 | 动态表扩容的三种分析 | 11 | 26–28, 31–34

**Exercise: dynamic table.** Consider only insertion. When the table becomes full, double its size and reinsert all existing items. What is the time cost of running Table-Insert function $n$ times?

```
TABLE-INSERT(T, x)
 1 if size[T] = 0
 2   then allocate table[T] with 1 slot
 3        size[T] ← 1
 4 if num[T] = size[T]
 5   then allocate new-table with 2 · size[T] slots
 6        insert all items in table[T] into new-table
 7        free table[T]
 8        table[T] ← new-table
 9        size[T] ← 2 · size[T]
10 insert x into table[T]
11 num[T] ← num[T] + 1
```

Initially, num[T] = size[T] = 0.

Please use accounting method and potential method to analyze the time cost of running Table-Insert $n$ times on dynamic table, respectively.

### Solution

**思路 · Dynamic table** 只在旧表已满又来一个新元素时复制。两次扩容之间的新插入正好能为下一次搬移存钱。

1. **Aggregate.** 最终容量 $M$ 是不小于 $n$ 的最小二次幂。$n>0$ 时写入 $n$ 次，另复制 $1+2+\cdots+M/2=M-1$ 个旧项，合计小于 $3n$。
2. **Accounting.** 每次收 3。用 1 写入，存 2。首次结余足以支付第一次搬移。容量刚由 $m$ 变 $2m$ 时先复制 $m$ 个旧元素，直到再次满表要再插入 $m$ 个（含触发本次扩容的那个），存 $2m$，刚好够下次复制所有 $2m$ 个。
3. **Potential.** 设 $q$ 为元素数，$s$ 为容量。$\Phi=2q-s$ 初始为零，此后至少半满，故非负。初次为 $1+1=2$。普通插入 $1+2=3$。从满表 $q=s=m$ 扩容插入后势能为 $2(m+1)-2m=2$，故摊还成本为 $m+1+2-m=3$。

**课件结论** 总时间 $\Theta(n)$，摊还每次 $\Theta(1)$。单次仍可能搬移线性多个元素。

## L12 p7 | 平面图的四色问题 | 12 | 5–8

Given a planar graph $G$ (e.g., a map), can we color the vertices with $k$ colors such that no adjacent vertices have the same color?

- $k=1$?
- $k=2$?
- $k=3$?
- $k\ge4$?

How hard is it when $k=3$? Can we know its level of difficulty before solving it?

### Solution

**思路 · Planar k-colorability** 先分清某张图是否能染、所有图是否都能染，以及给定图如何判定。假设平面图没有自环，允许少用颜色。

1. $k=1$ 当且仅当没有边。
2. $k=2$ 当且仅当二分图。从每个分量任取根，沿边交替染色。根确定后整棵搜索树的颜色被迫确定，若同色相邻则翻转整个分量也无法补救。检查时间 $O(|V|+|E|)$。
3. $k=3$ 时三角形可行，平面 $K_4$ 需要四种颜色。AI 补充，平面三染色判定是 NP-complete，可用多项式归约比较难度。给出一组颜色后逐边验证即可证明 NP 成员资格。
4. 课件第 5–8 页引用四色定理，每张这样的图都能用至多四种颜色合法着色。

**答案** 依次为无边、二分图、一般平面三染色判定困难、总可行。

## L12 p12 | 优化转判定 | 12 | 9–13

Decision Problems v.s. Optimization Problems. Which is Easier? Why? How to convert an optimization problem to a related decision problem?

### Solution

**思路 · Threshold** 课件第 12 页给出加一个目标值上界或下界的提示。

1. 最小化问是否存在费用 $\le K$ 的可行解。最大化问是否存在价值 $\ge K$ 的可行解。
2. 若能精确求最优值，一次求解再比较门槛即得真假。因此判定版不更难。
3. 若最优值为整数且已知在 $[L,U]$，对最小化版本，从小到大判定结果由 No 变 Yes。二分寻找第一个 Yes，至多需 $\lceil\log_2(U-L+1)\rceil$ 次判定。

**答案** 课件例子是由最短路长度决定是否存在长度至多 $K$ 的路径。反向二分求出的是值，若还要路径，需要再构造。

## L12 p29 | P、NP 与确定性指数时间 | 12 | 29

$\mathrm P\subseteq\mathrm{NP}$ or $\mathrm{NP}\subseteq\mathrm P$?

Any NP problem can be solved in (deterministically) exponential time? Why?

Any NP problem can be solved in (deterministically) polynomial time?

### Solution

**思路 · Certificate** 把验证一份候选解与搜索所有候选解的成本分开。

1. P 中问题的验证器可以忽略证书，直接运行确定性多项式算法。故 $\mathrm P\subseteq\mathrm{NP}$。
2. 设证书长度至多 $q(n)$。长度从 0 到 $q(n)$ 的二进制串共有 $2^{q(n)+1}-1$ 个。依次验证，有一个通过就接受，否则拒绝。确定性时间 $2^{\mathrm{poly}(n)}$。
3. 若总可以把时间降为多项式，就有反方向包含，进而 P = NP。

**课件答案** 第一种包含成立，指数时间可以，多项式时间普遍可行与否是 P vs NP 开放问题。

## L12 p43 | 八个问题的复杂度分类 | 12 | 43

Which one is in P?

- Shortest Simple Path / Longest Simple Path
- Scheduling Problem / Hamiltonian Cycle
- LCS with 2 Input Sequences / 0-1 Knapsack Problem
- Maximum Subarray Problem / Clique Problem

### Solution

**思路 · Complexity classes** 按判定版与课堂输入条件判断。先找多项式算法，再检查是否只是按数值大小多项式。

1. 非负权最短路可删环，Dijkstra 取最小的未确定距离，非负性保证经其他未确定点绕行无法改善它。无权图用 BFS。最长简单路若要求至少 $n-1$ 条边，正是 Hamiltonian Path。
2. 单机最小加权等待费调度按 $c_i/t_i$ 递减排序。相邻交换只比较 $t_i c_j$ 与 $t_j c_i$。Hamiltonian Cycle 要验证顶点排列及闭环边。
3. 双序列 LCS 在长度 $m,n$ 的前缀上填 $O(mn)$ 个状态。0–1 背包的 $O(nW)$ 依赖数值容量，二进制编码下不是通常的多项式保证。
4. 非空最大子数组用 $s_i=\max(a_i,a_i+s_{i-1})$ 线性扫描。Clique 要求至少 $k$ 个点两两相邻。

**答案** 各行左项属于 P，右项标准判定版为 NP-complete。后者若有任意一个属于 P 就会推出 P = NP。

## L13 p6 | 用加法、除法和平方做乘法 | 13 | 6

Problem A can be reduced (in polynomial time) to Problem B. What is the complexity of Algorithm for A?

Practice: design a MULTIPLY() function by ADD(), DIVIDE(), and SQUARE().

Hint: $ab=((a+b)^2-a^2-b^2)/2$.

### Solution

**思路 · Reduction** 课件给出的平方和公式中，平方展开产生所需的交叉项 $2ab$。

1. 若变换时间 $p(n)$，输出长度至多 $p(n)$，调用 B 的非递减时间界为 $T_B$，则判定归约的总时间界为 $O(p(n)+T_B(p(n)))$。
2. 计算 $u=(a+b)^2$，$v=a^2$，$w=b^2$。用有符号加法算 $u+(-v)+(-w)$，最后除以 2。若不允许直接取负，可分别用 DIVIDE 除以常量 $-1$。
3. 展开后平方项抵消，余下 $2ab$，除 2 恰得乘积。整数情形最后一次除法整除。

**答案** 常数次子程序调用，若按位计费则还需计入各次算术运算的时间。

## L13 p8 | 归约方向的三个判断 | 13 | 8

1. If A is an NP-hard problem and B can be reduced from A in polynomial time, then B is an NP-hard problem?
2. If A is an NP-complete problem and B can be reduced from A in polynomial time, then B is an NP-complete problem?
3. If A is an NP-complete problem and B can be reduced from A in polynomial time, then B is an NP-hard problem?

### Solution

**思路 · Transitivity** 三问里 “B can be reduced from A” 都指 $A\le_p B$。任意 NP 问题 $X$ 先归约到 A，再归约到 B，两个变换都保持真假，且输出长度有多项式上界。

1. Yes。每个 $X$ 都由复合变换归约到 B。
2. Not necessarily。还未证明 B 在 NP 中。例如 B 允许前缀 0 时问 A，前缀 1 时问停机问题。加前缀 0 就能完成归约，但判定 B 会同时判定不可判定的停机问题，而 NP 问题能穷举证书判定。
3. Yes。A 为 NP-complete 就必定 NP-hard，再用第一问的构造。

**答案** Yes / Not necessarily / Yes。

## L13 pp9–16 | PARTITION 与 KNAPSACK 谁更难 | 13 | 9–16

Which one is harder?

**KNAPSACK.** Given a set $\{a_1,\ldots,a_n\}$ of non-negative integers, and an integer $K$, decide if there is a subset $P\subseteq[1,n]$ such that $\sum_{i\in P}a_i=K$.

**PARTITION.** Given a set of $n$ non-negative integers $\{a_1,\ldots,a_n\}$, decide if there is a subset $P\subseteq[1,n]$ such that $\sum_{i\in P}a_i=\sum_{i\notin P}a_i$.

If we can solve KNAPSACK, how can we use that to solve PARTITION? If we can solve PARTITION, how can we use that to solve KNAPSACK?

原图例为 5、6、7、8。反向归约指定 $K=11$。

### Solution

**思路 · 精确子集和** 第一个方向目标就是一半。反方向人为加入两个大数，把平分后的差额固定成 $K$。

1. 记总和 $S$。PARTITION 到 KNAPSACK 取 $K=S/2$。若 $S$ 为奇数则输出固定 No 实例 [2]、目标 1。偶数时恰好一半与余下一半等价。例中 $5+8=6+7=13$。
2. KNAPSACK 到 PARTITION。若 $K<0$ 或 $K>S$，返回固定 No 实例 [1]。若 $S=K=0$，返回 [1,1]。其他情形添加 $S+2K$ 和 $2S$，半和为 $2S+K$。
3. 原解与 $2S$ 放一起正好达到半和。反过来两大数之和超过半和，必须分开，含 $2S$ 的组需要原数恰好凑出 $K$。
4. 例中添加 48 和 52，各组目标 63。分为 5、6、52 和 7、8、48。只需线性次加法与拷贝，数值编码长度多项式。

**课件答案** 两题在多项式归约下等难。AI 补全了奇数和越界等边界处理。

## L13 p17 | 非多项式变换能否证明 NP 困难 | 13 | 17

Goal: prove that B is NP-hard. Known: A is NP-complete/NP-hard. Approach: construct a polynomial-time reduction algorithm to convert $\alpha$ to $\beta$. If the reduction is not p-time, does this argument hold?

### Solution

**思路 · 变换成本** 整个求解器还需要先执行实例变换。

1. 即使 B 的求解器只花常数时间，指数时间变换加上该常数仍可能是指数时间。
2. 例如先穷举公式的全部赋值，把 SAT 的真假直接编码为单个 1 或 0，再交给仅检查输入是否为 1 的判定器。它保持答案，却已经在变换中解完了难题。

**答案** No. A non-polynomial transformation does not establish the required polynomial-time reduction.

## L13 p21 | 两张电路的可满足性 | 13 | 21, 29–30

Given a Boolean combinational circuit composed of AND, OR, and NOT gates, is it satisfiable? Satisfiable: there exists an assignment s.t. outputs = 1.

原图按第 30 页导线编号转写。两图都令 $x_4=\neg x_3$，$x_5=x_1\lor x_2$，$x_6=\neg x_4$，$x_7=x_1\land x_2\land x_4$，$x_9=x_6\lor x_7$。输出为 $x_{10}=x_7\land x_8\land x_9$。左图 $x_8=x_5\lor x_6$，右图 $x_8=x_5\land x_6$。

### Solution

**思路 · CIRCUIT-SAT** 要证有解给一个赋值即可。要证无解，从最后的 AND 往回推各支路必须满足的条件。

1. 左图输入 $(1,1,0)$，则 $(x_4,x_5,x_6,x_7)=(1,1,0,1)$。两个 OR 都为真，输出为 1。
2. 右图若输出 1，则 $x_7=1$ 强迫 $x_4=1$。同时 $x_8=1$ 强迫 $x_6=1$，而 $x_6=\neg x_4$，矛盾。

**课件答案** 左图 Satisfiable，右图 Unsatisfiable。

## L13 pp27–30 | CIRCUIT-SAT 归约到 SAT | 13 | 27–30

$\mathrm{SAT}=\{\Phi\mid\Phi$ is a Boolean formula with a satisfying assignment$\}$.

Is SAT ∈ NP-Complete? To prove that SAT is NP-Complete, we show that SAT ∈ NP and SAT ∈ NP-hard (CIRCUIT-SAT $\le_p$ SAT).

1. CIRCUIT-SAT is a known NPC problem.
2. Construct a reduction $f$ transforming every CIRCUIT-SAT instance into an SAT instance.
3. Prove that $x\in\mathrm{CIRCUIT\text{-}SAT}$ iff $f(x)\in\mathrm{SAT}$.
4. Prove that $f$ is a polynomial time transformation.

### Solution

**思路 · Gate equivalence** 电路里一个门的输出可能被重复使用，递归复制整棵子式会使公式膨胀。每条线只给一个变量。

1. A certificate lists truth values. Evaluate the formula bottom up and accept iff the root is true. This proves SAT belongs to NP.
2. Give each wire a variable. For each gate include an equivalence between its output variable and its operation on input variables. Conjoin all equivalences **and the output variable**.
3. A satisfying circuit input extends to all wires by evaluation, satisfying every conjunct. Conversely, the equivalences force the true wire values in topological order. The output literal forces acceptance.
4. Each gate is described once with its incident input wires, so time and output size are polynomial.

**答案** SAT is NP-complete. 课件第 30 页使用的最后一个约束是 $x_{10}\leftrightarrow(x_7\land x_8\land x_9)$，公式还单独含 $x_{10}$。

## L14 p6 | SAT 转成恰好三个文字的子句 | 14 | 5–10

3-CNF-SAT = {Φ | Φ is a Boolean formula in 3-conjunctive normal form (3-CNF) with a satisfying assignment}. 3-CNF = AND of clauses, each of which is the OR of exactly 3 distinct literals.

Is 3-CNF-SAT ∈ NP-Complete?

1. SAT is a known NPC problem.
2. Construct a reduction $f$ transforming every SAT instance into a 3-CNF-SAT instance.
3. Prove that $x\in\mathrm{SAT}$ iff $f(x)\in\mathrm{3\text{-}CNF\text{-}SAT}$.
4. Prove that $f$ is a polynomial time transformation.

第 7 页示例为 $\phi=((x_1\to x_2)\lor\neg((\neg x_1\leftrightarrow x_3)\lor x_4))\land\neg x_2$。

### Solution

**思路 · 局部真值表** 引入变量表示小子式的输出，可以避免整式直接用分配律展开。

1. Check a proposed truth assignment clause by clause in polynomial time.
2. Build a binary parse tree. Name each internal output and assert the root. For each gate forbid every inconsistent truth-table row by a clause false exactly on that row. A zero bit gives a positive literal and a one bit gives a negated literal.
3. After simplification, pad a two-literal clause $C$ by $(C\lor p)\land(C\lor\neg p)$. For a unit clause use all four sign combinations of two fresh variables. If the original clause is false, some padded copy is false under every assignment to the new variables. If true, all copies hold.
4. Any satisfying input extends by actual gate values. Conversely, local constraints force all gate values and the asserted root forces the original formula true. Each gate uses at most three variables and constantly many clauses, so the size and time are polynomial.

**Correction.** 对原例，第 8–9 页的 $y_3,y_6$ 右侧误用 AND。按树图应写 $y_3\leftrightarrow(x_1\to x_2)$ 和 $y_6\leftrightarrow(\neg x_1\leftrightarrow x_3)$。

**答案** 3-CNF-SAT is NP-complete.

## L14 pp11/16/20 | 同一张图的团、覆盖与独立集 | 14 | 11, 16, 20

原图没有点名。为完整保留拓扑，补标 11 个点 $A$ 至 $K$。$A,B,C,D,E$ 两两相连，$F,G,H$ 两两相连。其余边为 $FD,GD,HE,CI,IJ,EK$。

- Does G contain a clique of size 4? Does G contain a clique of size 5? Does G contain a clique of size 6?
- Does G have a vertex cover of size 11? Does G have a vertex cover of size 7? Does G have a vertex cover of size 6?
- Does G have an independent set of size 1? Does G have an independent set of size 4? Does G have an independent set of size 5?

### Solution

**思路 · 先固定互不相交的子图** 中间的五点团、左边三角形、右侧边 $IJ$ 分别迫使覆盖至少取 4、2、1 个点。

1. 中间五点成团，任取四点也成团。其他点的度小于 5，不可能进入六点团。
2. 选所有 11 点是覆盖。选 $A,C,D,E,F,H,I$ 仍覆盖全部边。三组下界相加为 7，故不存在六点覆盖。
3. 未选的 $B,G,J,K$ 之间没有边，是四点独立集。任取一点也独立。若有五点独立集，其余六点将覆盖所有边，与下界冲突。

**答案** 团与覆盖两组的课件答案均为 Yes、Yes、No。第 20 页独立集的 AI 补答也是 Yes、Yes、No。

## L14 p12 | 从 3-CNF-SAT 构造团 | 14 | 12–15

CLIQUE = {⟨G, k⟩: G is a graph containing a clique of size $k$}. Is CLIQUE ∈ NP-Complete?

Construct a reduction $f$ transforming every 3-CNF-SAT instance into a CLIQUE instance, a graph $G$ s.t. $\Phi$ with $k$ clauses is satisfiable iff $G$ has a clique of size $k$.

原图公式为 $(x_1\lor\neg x_2\lor\neg x_3)\land(\neg x_1\lor x_2\lor x_3)\land(x_1\lor x_2\lor x_3)$。

### Solution

**思路 · Compatibility** 每个子句必须有一个真文字，需要阻止同组重复取点和不同组互相矛盾。

1. A certificate lists $k$ distinct vertices. Check all pairs for adjacency.
2. Create one vertex per occurrence and connect two vertices exactly when they belong to different clauses and are not complementary literals. There are $3k$ vertices and $O(k^2)$ pair tests.
3. From a satisfying assignment take one true occurrence in every clause. All chosen pairs are adjacent. Conversely, a clique of size $k$ uses exactly one vertex per clause because no pair within a clause is adjacent. Assign all chosen literals true consistently and fill in other variables arbitrarily.
4. 原例取 $x_1=x_2=1,x_3=0$。第一句取 $x_1$，后两句各取对应位置的 $x_2$，形成三点团。

**答案** CLIQUE is NP-complete. 归约保留子句数作为目标团大小。

## L14 p17 | 从团构造顶点覆盖 | 14 | 17–19, 22

VERTEX-COVER = {⟨G, k⟩: G is a graph containing a vertex cover of size $k$}.

Is VERTEX-COVER ∈ NP-Complete? Construct a reduction $f$ transforming every CLIQUE instance to a VERTEX-COVER instance (polynomial-time reduction). Compute the complement of $G$. A graph $G$ has a clique of size $k$ iff $G_c$ has a vertex cover of size $|V|-k$.

### Solution

**思路 · 补图与补集** 团的点在补图里两两不相邻。因此补图每条边必须接触团外的点。

1. Verify a proposed cover by checking its size and scanning every edge for a selected endpoint.
2. On an $n$-vertex graph with $0\le k\le n$, output $(G_c,n-k)$. Compare all distinct pairs to construct the complement in $O(n^2)$ time. Out-of-range requests for exact cardinality map to a fixed no instance.
3. If $S$ is a $k$-clique of $G$, no edge of $G_c$ lies entirely in $S$. Thus $V\setminus S$ is a cover of size $n-k$. Conversely, the $k$ vertices outside such a cover have no edges in $G_c$ and therefore form a clique in $G$.
4. 第 22 页取 $S=\{u,v,x,y\}$，补图中的覆盖为 $\{z,w\}$。

**答案** VERTEX-COVER is NP-complete. 对常用的至少与至多阈值版，同样成立。

## L14 34-1 | 独立集的 NP 完全性 | 14 | 20–22

IND-SET = {⟨G, k⟩: G is a graph containing an independent set of size $k$}.

Is IND-SET ∈ NP-Complete? Practice by yourself (textbook problem 34-1).

Hints:

- Consider the reduction from the clique problem.
- Consider the complement G’ of the graph G.
- There is an independent set of size k in graph G iff there is a clique of size k in G’ (complement graph).

### Solution

**思路 · Independent Set** 这次只换图，选的点没变，所以目标仍为 $k$。课件给出提示，以下为 AI 补证。

1. A certificate contains $k$ distinct vertices. Check that no pair among them is adjacent, in polynomial time.
2. Reduce from CLIQUE. For input $(G,k)$ output $(\overline G,k)$, including an edge for each distinct pair missing from $G$. This takes $O(|V|^2)$ time and space.
3. Every pair of a clique is an edge of $G$, hence a nonedge of $\overline G$. Conversely, every pair in an independent set of $\overline G$ must be an edge in $G$. The same vertices work in both directions.

**答案** Since CLIQUE is NP-hard, this proves hardness. Together with the verifier, IND-SET is NP-complete.

## L14 p24 | HAM-CYCLE 转旅行商 | 14 | 23–26

TSP = {⟨G, c, k⟩: $G=(V,E)$ is a complete graph, $c$ is a cost function for edges, G has a traveling-salesman tour with cost at most $k$}.

Is TSP ∈ NP-Complete? Construct a reduction $f$ transforming every HAM-CYCLE instance to a TSP instance (polynomial-time reduction).

$G$ contains a Hamiltonian cycle $h=\langle v_1,v_2,\ldots,v_n,v_1\rangle$ iff $\langle v_1,v_2,\ldots,v_n,v_1\rangle$ is a traveling-salesman tour with cost 0.

原图边集为 $\{uv,uy,vy,vw,wz,zu\}$。

### Solution

**思路 · 零成本门槛** 完全图必须补上缺边，用费用让所有补边都不能出现在合格解里。

1. Verify a permutation of all vertices and sum successive edge costs including the return to the first vertex.
2. Assign cost zero to original edges and one to all missing edges on the same vertex set. Take $k=0$. The matrix needs $O(|V|^2)$ time and space.
3. An original Hamiltonian cycle has cost zero in the complete graph. Conversely, a tour costing at most zero uses only original edges because all costs are nonnegative. It gives a Hamiltonian cycle in $G$.
4. 原例 $u,y,v,w,z,u$ 每条边的费用都为零。

**答案** Decision TSP is NP-complete, even with costs restricted to zero and one.

## L15 p10 | 最大度顶点覆盖的最坏表现 | 15 | 10–11

**Vertex cover: greedy algorithm 1.** Idea: Keep finding a vertex which covers the maximum number of edges.

- Find a vertex v with maximum degree.
- Add v to the solution and remove v and all its incident edges from the graph.
- Repeat the above two steps until all the edges are covered.

How good is this algorithm?

图中上排六个红点编号 1 至 6。两个绿点分别连 123 和 456。三个蓝点分别连 12、34、56。六个橙点各连对应的一个红点。

### Solution

**思路 · Counterexample** 让下排某一层的度数和上排同时达到最大值。优先选完这一层，上排的度数随之降到下一层的度数。

1. 课件原图可先选 2 绿，再选 3 蓝，再选 6 橙，共 11 个。选 6 红即可，且橙边互不相交，所以最优为 6。
2. 放大为 $N=k!$ 个红点。对每个 $j=1,\ldots,k$，把红点分为 $N/j$ 个大小为 $j$ 的组，每组接一个该层新点。
3. 从第 $k$ 层向下选。选第 $j$ 层时，红点度数至多 $j$，该层未选下点度数仍为 $j$，因此符合最大度规则。
4. 第 1 层给出 $N$ 条匹配边，而所有红点覆盖全图，所以 $\mathrm{OPT}=N$。贪心可能选出 $N\sum_{j=1}^k1/j$ 个点。

**答案** 比值可达调和和 $H_k\ge\ln(k+1)$，不存在对任意平局处理都成立的常数倍保证。

## L15 p15 | 城市往返与圆桌安排 | 15 | 14–15

**An example of TSP.** We have some cities and the costs of traveling between them. What is the cheapest round-trip route that visits each city exactly once and then returns to the starting city?

**An example of Hamiltonian cycle (seating assignment).** Given $n$ persons and a big round table of $n$ seats, each pair of persons may like each other or hate each other. Can we find a seating assignment so that everyone likes his/her neighbors (only two neighbors)?

### Solution

**思路 · Hamiltonian cycle** 城市需要优化费用，圆桌安排只需判断可行性。两者都需要回到起点。

1. 城市为点，路费为边权。固定首城，取其余城市的排列，费用为相邻费用之和再加末城回首城的费用。最便宜的合法排列就是 TSP 的最优解。原题没有给具体价格，所以不能得到唯一数值路线。
2. 每人建一个点，两人互相喜欢才连无向边。合法圆桌顺序的相邻关系形成遍历所有人的回路。反过来按任意哈密顿回路排列，每人两侧都是喜欢的人。
3. 枚举每对人构图只需 $O(n^2)$ 时间和空间。此时间只涵盖归约，求解本身仍可能困难。

**Correction.** 第 15 页末尾写作 Hamiltonian path，圆桌要求首尾也相邻，应使用 Hamiltonian cycle。

**答案** 第一问是最小费用哈密顿回路。第二问当且仅当喜欢关系图存在哈密顿回路时可行。

## L15 pp18–22 | 怎样沿最小生成树构造旅行商路线 | 15 | 18–25

Metric TSP: Given a complete graph with edge costs satisfying triangle inequalities, find a minimum cost cycle visiting every vertex exactly once. How to exploit the triangle inequality?

What is a good lower bound to the cost of TSP? How to formalize the idea of “following” a minimum spanning tree?

### Solution

**思路 · Double tree** 在非负、对称的成本条件下，把回路删成树可得下界，把树走成回路可得上界。

1. Removing one edge from an optimal tour leaves a spanning tree of cost at most OPT. Hence the minimum spanning tree $T$ costs at most OPT.
2. Duplicate every edge of $T$. Following each edge down and back in a depth-first traversal gives a closed walk costing $2c(T)$.
3. Retain each vertex at its first visit and close the tour. Repeated triangle inequalities imply that a direct edge costs at most the segment it replaces. These segments partition the original walk.
4. 因此输出是合法路线且 $c(C)\le2c(T)\le2\,\mathrm{OPT}$。用完全图的矩阵 Prim 及树的深度优先遍历，总时间 $O(n^2)$，另用 $O(n)$ 空间。

**课件答案** 最小生成树费用是下界，双树算法是 2-approximation。

## L16 p10 | 广告数的两个概率上界 | 16 | 8–10

One example. Suppose the average number of ads you see on a website is 25. Give an upper bound on the probability of seeing a website with 75 or more ads.

Useless example. Suppose the average number of ads you see on a website is 25. Give an upper bound on the probability of seeing a website with 20 or more ads.

What parameter of a random variable describes the tails?

### Solution

**思路 · Markov's inequality** 广告数 $X$ 非负，只给均值时，从 $X$ 至少为门槛的那些结果中计算均值贡献。

1. 对 $a>0$，$25=E[X]\ge a\Pr(X\ge a)$。
2. 代入 75 得 $\Pr(X\ge75)\le1/3$。只要以 $1/3$ 的概率取 75、其余取 0 就能达到。
3. 代入 20 得 $25/20=1.25$，结合概率不超过 1，得到 1。恒等于 25 的随机变量就会达到 1。
4. 课件接着引入方差（variance）来描述围绕均值的波动。方差提供偏离均值的上界，不会唯一确定尾概率。

**答案** 有效上界依次为 $1/3$ 和 1。课件中的 1.25 是无效于改进平凡界的计算结果。

## L16 p13 | 公平硬币至少 600 次正面 | 16 | 13

**Exercise of Chebyshev's inequality. Flipping a coin.** Consider the example of flipping a fair coin 1000 times. What is the probability of having at least 600 heads?

Why do they give different results?（比较课件中的 Chebyshev 与 Markov。）

### Solution

**思路 · Chebyshev** 题目只要正面数的上尾，先将它包含在偏离均值的双侧事件中。按独立抛币计算。

1. 设 $X$ 为正面数。每次贡献一个均值 $1/2$、方差 $1/4$ 的指示变量，故 $E[X]=500$，$\operatorname{Var}(X)=250$。
2. 当 $X\ge600$ 时，$(X-500)^2\ge100^2$。于是 $\Pr(X\ge600)\le250/100^2=0.025$。
3. 只用非负性，则 $500=E[X]\ge600\Pr(X\ge600)$，概率至多 $5/6$。第 2 步额外利用方差，所以上界不同。

**课件答案** Chebyshev 给出 0.025，Markov 给出 $5/6$，两者都是上界。

**AI 补充** 若要求确切概率，独立公平抛币的 $2^{1000}$ 种序列等可能，因此答案是 $2^{-1000}\sum_{j=600}^{1000}\binom{1000}{j}\approx1.36423\times10^{-10}$。

## L16 p22 | 多个子集同时二染色 | 16 | 22

**Exercise of Chernoff bound. 2-coloring subsets.** Consider a finite set $U$ and subsets $S_1,S_2,\ldots,S_m$ of $U$ such that each $|S_i|=\ell$ where $\ell>12\ln(m)$.

Is it possible to color each element of $U$ red or blue such that no set $S_i$ contains roughly the same number of red and blue elements?

### Solution

**Correction.** 原题有 “no set”。若按字面要求每个集合都失衡，且允许只用一种颜色，全部染红即可。课件证明实际讨论让**所有集合**都近似平衡，以下按其推导给出界。

**思路 · Chernoff 与 union bound** 对一个集合用独立指示变量求界，对所有集合用坏事件概率相加。集合之间允许重叠。

1. 每个元素独立以相同概率染成红或蓝。固定 $S_i$，红色数 $X_i$ 的均值 $\mu=\ell/2$。
2. 对 $m>1$，取 $\epsilon=\sqrt{12\ln(m)/\ell}\in(0,1)$，则 $\epsilon\mu=\sqrt{3\ell\ln m}$。
3. 对独立 Bernoulli 和，$\Pr(|X_i-\mu|\ge\epsilon\mu)\le2e^{-\epsilon^2\mu/3}=2/m^2$。
4. 对 $m$ 个集合相加，总失败概率至多 $2/m$。$m>2$ 时该值严格小于 1，故成功着色存在。

**课件结论** 所有集合的红色数都可与 $\ell/2$ 相差小于 $\sqrt{3\ell\ln m}$，课件给的概率估计对 $m>2$ 足以证明存在性。

**AI 补充** $m=2$ 时将交集、两组各自独有的部分分别尽量平分。若交集为奇数，两组独有部分的多余颜色均优先选与交集相反的颜色。这样每组红色数距一半至多 $1/2$，同样满足上界。$m=1$ 时直接尽量平分，此时对数阈值为零，不能要求严格小于零。

## L16 pp25–26 | 红球比例需要多少样本 | 16 | 25–26

**Exercise of Hoeffding's inequality. Estimating the fraction of red balls.** Suppose a bag contains an unknown number of balls (at least one red balls).

Given $0<\epsilon,\delta<1$, with failure probability at most $\delta$, we want to return an estimate of the fraction of red balls with additive error at most $\epsilon$.

i.e., if the real fraction is $p$, the algorithm returns a number $p'$ such that $|p'-p|\le\epsilon$.

Please analyze the number of random samples we need.

### Solution

**思路 · Hoeffding** 真实比例未知，选择右端不依赖均值的加性误差界。独立均匀有放回抽样。

1. 每次抽到红球记 $X_i=1$，否则记 0。输出 $p'=(\sum_{i=1}^T X_i)/T$。由于 $E[X_i]=p$，估计无偏。
2. 每个指示变量取值在 $[0,1]$，区间长度平方和为 $T$。独立性给出 $\Pr(|p'-p|\ge\epsilon)\le2\exp(-2T\epsilon^2)$。
3. 令右侧至多 $\delta$，取对数得 $2T\epsilon^2\ge\ln(2/\delta)$，向上取整。每次抽样只需更新计数器，时间 $O(T)$，工作空间 $O(1)$ 个字。

**答案** $T=\lceil\ln(2/\delta)/(2\epsilon^2)\rceil$ 次足够。课件第 26 页写出样本量的渐近阶，此处补出常数和取整。

## L17 Exercise 1 | DOUBLE-SAT 的 NP 完全性 | 17 | 3

Let DOUBLE-SAT = {⟨$\phi$⟩ | $\phi$ is a non-empty Boolean formula with at least two satisfying assignments}. Show that DOUBLE-SAT is NP-Complete.

Hint: Reduce SAT.

### Solution

**AI 补答 · 思路** 在原公式中放入一个能自由取两个值的新变量，其余条件保持不变。写 $\phi\land z$ 会把新变量固定，写 $\phi\lor z$ 会让无解实例也有解。

1. A certificate gives two assignments of the variables occurring in the formula. Verify they differ in at least one bit and evaluate the formula under both. Accept only if both evaluations are true and the formula is nonempty. This is polynomial, so DOUBLE-SAT is in NP.
2. Given an instance $\phi$ of the NP-complete SAT problem, choose a fresh variable $z$ and construct $\psi=\phi\land(z\lor\neg z)$ in polynomial time.
3. Every satisfying assignment of $\phi$ extends to two distinct assignments satisfying $\psi$ by setting $z=0$ and $z=1$.
4. Conversely, if $\psi$ has two satisfying assignments, either one restricted to the old variables satisfies the conjunct $\phi$.

**答案** $\mathrm{SAT}\le_p\mathrm{DOUBLE\text{-}SAT}$. This proves NP-hardness and, with membership, NP-completeness.

## L17 Exercise 2 | 装箱与 Next Fit | 17 | 4

Given a set $S$ with $n$ items where each item $i$ has $\mathrm{size}(i)\in(0,1]$, compute the minimum number of unit-sized (size 1) bins that can hold all $n$ items. Of course, for each bin, the summarized size of its items will be at most 1.

Question: can you design a 2-approximation algorithm?

For example, given a set $S$ of 9 items with sizes {0.5, 0.1, 0.1, 0.1, 0.5, 0.4, 0.5, 0.4, 0.4}, what is the minimum number of unit-sized bins to hold them?

### Solution

**思路 · 先找容量下界** 总大小是所有方案都绕不开的下界。逐箱分析可能遇到很空的箱子，可以利用开启新箱的原因，把相邻箱配对。

1. 课件图示将 0.5、0.4、0.1 各取一个装满一箱，共 3 箱。总大小为 3，小于 3 箱一定装不下，所以恰好最优。
2. **AI 补答 · Next Fit.** Keep only the current bin open. Process the items in order. If the next item does not fit, close the bin and open a new one. Place the item in the current bin. Every item fits an empty bin, so the result is feasible.
3. Let $B$ be the bin count and $W$ the total size. The first item in each new bin did not fit in the preceding bin, so every consecutive pair of loads sums to more than one. Pair bins $(1,2),(3,4),\ldots$ without overlap. For nonempty input, $W>\lfloor B/2\rfloor$.
4. Since $\mathrm{OPT}\ge\lceil W\rceil\ge\lfloor B/2\rfloor+1$, we get $B\le2\,\mathrm{OPT}-1$. Empty input takes zero bins. One pass costs $O(n)$ time and $O(1)$ extra space excluding the output.

**答案** 原例最优 3 箱。按题给次序执行 Next Fit，载荷为 0.8、0.9、0.9、0.4，用了 4 箱。一般保证为 2 倍近似。

## L17 Exercise 3 | 随机游走的终点分布 | 17 | 5

Given a graph G with its transition matrix P and a random walker on node i, how to estimate the probabilities that she is on each node, after walking t steps?

```
P =
  0    0  0  1
  0.5  0  0  0
  0.5  1  0  0
  0    0  1  0
```

原图有向边为 1→2、1→3 各 0.5，2→3、3→4、4→1 各 1。

Assume a walker is on node 1. After walking one step, the probabilities that the walker on nodes 1, 2, 3, and 4 are (0, 0.5, 0.5, 0).

The probability is $Pe_i$. How to estimate it?

### Solution

**AI 补答 · 思路** 课件按列写出发点。要估计恰好走完 $t$ 步的位置，每条独立路径只提供一次终点样本。

1. $P_{vu}$ 表示从 $u$ 到 $v$ 的概率。由全概率公式 $q_{s+1}(v)=\sum_uP_{vu}q_s(u)$，所以 $q_t=P^te_i$。原图从 1 走两步为 $(0,0,1/2,1/2)^\top$。
2. Restart at $i$ independently $M$ times. In each trial make exactly $t$ transitions using the current column as the distribution. Count only the endpoint. Return $\hat p_v=N_v/M$ for each vertex $v$.
3. For fixed $v$, endpoint indicators are independent Bernoulli variables of mean $p_v$. Thus $E[\hat p_v]=p_v$ and $\Pr(|\hat p_v-p_v|\ge\epsilon)\le2e^{-2M\epsilon^2}$.
4. For $n$ vertices, adding the failure probabilities gives at most $2n e^{-2M\epsilon^2}$. Requiring this to be at most $\delta$ gives the sample count below. Each trial uses $t$ transitions. With constant-time transition sampling, total time is $O(n+M(t+1))$ and counter space is $O(n)$.

**答案** 取 $M=\lceil\ln(2n/\delta)/(2\epsilon^2)\rceil$ 条独立游走，用终点频率估计 $P^te_i$，则所有坐标以至少 $1-\delta$ 的概率同时达到加性误差 $\epsilon$。
