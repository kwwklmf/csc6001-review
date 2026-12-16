# P、NP 与 NP 完全性 | P, NP, NP-hard, and NPC

## Definition | Polynomial time and complexity classes | 多项式时间和复杂度类 | 4, 14–18

A deterministic algorithm runs in polynomial time if its worst-case running time is $O(n^k)$ for some fixed constant $k$, where $n$ is the input encoding length. A complexity class groups problems according to a computational model and a resource bound. **P** consists of decision problems solvable deterministically in polynomial time.

设计一个算法通常得到复杂度上界。证明所有正确算法都至少要用多少资源，才能得到问题本身的下界。仅仅发现自己设计的算法很慢，不足以证明问题难。课件把多项式可解称为 tractable。

看输入用了多少位。若容量 $W=2^b$，写下它只用 $b+1$ 位。背包表格需要 $O(nW)$ 步的上界是伪多项式时间（pseudo-polynomial time）。排序是求输出的任务，严格说讨论 P 时要指判定版本，如是否已排序。课件还举出精确字符串匹配与素性判定。

## Example · Algorithm | Planar k-colorability | 平面图着色 | 5–8

A proper $k$-coloring assigns at most $k$ colors to the vertices of a loopless graph so that the endpoints of every edge have distinct colors.

用一个点表示一个区域，共用一段边界就在两点间连边。注意以下结论以输入保证是平面图为前提。

- $k=1$ 仅当无边。
- $k=2$ 等价于二分图。对每个未染色分量做广度优先搜索（BFS），一条边两侧用相反颜色。
- $k=3$ 并非总可行，例如四个点两两相连的平面图 $K_4$。一般平面三染色判定属于 NP-complete（补充背景，课件第 7 页只提出难度问题）。
- $k\ge4$ 总可行。课件引入 Four Color Theorem 作为背景，即每张无自环平面图都可以用至多四种颜色合法着色。原讲不展开其计算机辅助证明。

```
for each uncolored vertex s
  color[s] ← 0
  enqueue s
  while queue nonempty
    u ← dequeue
    for v adjacent to u
      if v uncolored
        color[v] ← 1 − color[u]
        enqueue v
      else if color[v] = color[u]
        return NO
return YES
```

邻接表下二染色时间 $O(|V|+|E|)$，辅助空间 $O(|V|)$。

### Proof

One color works exactly when no edge demands two different colors. With two colors, fixing a root color forces every tree neighbor to have the opposite color. Induction down the search tree fixes the entire component up to swapping the two colors. An edge joining equal colors therefore precludes every valid two-coloring. Otherwise the algorithm has checked every edge and produced a proper coloring. Each vertex enters the queue once and each adjacency entry is examined once. The example $K_4$ is planar by putting one vertex inside a triangle and joining it to all three corners. Pairwise adjacency requires four different colors.

## Method · Algorithm | Decision vs. optimization | 判定问题与优化问题 | 9–13

A decision problem has a yes/no answer. An optimization problem asks for a feasible solution of minimum or maximum value. Its threshold version asks whether some feasible solution has value at most $K$ for minimization or at least $K$ for maximization.

最小生成树（MST）问总价能否至多 $K$。背包（KNAPSACK）问总重量不超过 $C$ 时总价值能否至少为 $V$。优化算法可以直接回答阈值题。反向要先确定目标值范围和精度。以下假设有可行解，最小值为已知整数区间 $[L,U]$ 中的数。

```
while L < U
  m ← floor((L+U)/2)
  if exists a feasible value ≤ m
    U ← m
  else
    L ← m+1
return L
```

对最短路，测试路径长度能否不超过中点。最大化可以把代价取负再做。二分只找最优值，恢复具体方案还需构造步骤。

令 $d=\lceil\log_2(U-L+1)\rceil$，一次判定最多需 $T$ 时间、$S$ 工作空间。按单字整数运算计，二分总时间 $O(1+d(T+1))$，顺序调用可复用判定器的内存，总辅助空间 $O(1+S)$ 个字。

### Proof

For a minimization problem, a feasible value at most $K$ exists exactly when the minimum is at most $K$. Thus the test is monotone. Each branch preserves the minimum inside the current interval and reduces its size to at most half rounded up. The singleton remaining is the minimum. At most $\lceil\log_2(U-L+1)\rceil$ oracle calls and a constant number of additional integer registers suffice. The reverse reduction is polynomial when the bit lengths of the bounds and the cost of each call are polynomial.

## Definition | NP and certificates | 存在可验证的短证书 | 19–22, 26–28

A language $L$ is in **NP** if there are a polynomial $q$ and a deterministic polynomial-time verifier $V$ such that for every input $x$,

$$x\in L\iff\exists w,\quad |w|\le q(|x|),\quad V(x,w)=1.$$

证书（certificate）是能让验证器通过的一份候选解。Yes 输入至少有一份证书通过，No 输入不能有任何合格长度的证书通过。验证一份证书的成本和寻找一份证书的成本要分开。

**Nondeterministic polynomial time** 要求每条计算路径的长度至多为输入长度的某个多项式。接受条件是存在一条接受路径。课件的非确定性冒泡排序在逆序时允许交换或不动。

```
for i ← 1 to n
  for j ← 1 to n−i
    if A[j] > A[j+1]
      choose swap(A[j], A[j+1]) or skip
```

数组 [2,1] 分别到达 [1,2] 和 [2,1]。每条分支 $\Theta(n^2)$ 时间、原地操作。总选择交换会走普通冒泡排序的路径，逐轮固定一个剩余最大值。存在成功分支不等于随机选分支就有高成功率。

### Proof

A nondeterministic machine can guess a length at most $q(|x|)$ and the corresponding bits, then run the verifier. Every branch has polynomial length and some branch accepts exactly for yes inputs. Conversely, record the sequence of choices on an accepting branch of a polynomial-time nondeterministic machine. Each step has a fixed finite number of choices, so the record has polynomial length. A deterministic verifier simulates those choices, rejecting invalid records, and accepts exactly when the recorded branch accepts. This proves equivalence of the two definitions.

## Algorithm | Vertex Cover verifier | 路灯问题的验证器 | 23–28

A vertex cover of an undirected graph $G=(V,E)$ is a subset $S\subseteq V$ containing at least one endpoint of every edge. The decision version asks whether such an $S$ exists with $|S|\le k$.

把边看作道路，路口装灯就能照亮与之相连的所有道路。第 24 页左图选了三点，底边的两端都没选，仍有一条路暗着。右图用四点覆盖了所有边。最小化路灯数量是优化版，问预算够不够才是判定版。

```
VERIFY(G, k, w)
  reject unless w has |V| bits
  reject if sum(w) > k
  for each edge (u,v)
    if w[u] = w[v] = 0
      reject
  accept
```

非确定性算法先为每个点猜一个 0 或 1 再验证。可能有 $2^{|V|}$ 种选择，每条路径只需 $O(|V|+|E|)$ 时间和 $O(|V|)$ 位证书，验证器读取该证书的辅助空间为 $O(1)$ 个工作字。

### Proof

If a cover of size at most $k$ exists, its membership vector passes the count test and every edge test. Conversely, an accepted vector selects at most $k$ vertices and leaves no edge with two unselected endpoints, so it represents such a cover. The certificate length and verification time are polynomial. Thus the decision problem belongs to NP.

## Result | P versus NP and exhaustive search | 包含关系、穷举和构造解 | 29–34

$\mathrm{P}\subseteq\mathrm{NP}\subseteq\mathrm{EXPTIME}$. The question whether $\mathrm{P}=\mathrm{NP}$ is the open problem in this lecture.

确定性多项式算法可以自己算答案。只有验证器时，最慢可以枚举所有短证书。课件讨论的千禧年问题是能否消去这个指数级枚举。若 P = NP，甚至能逐位找出可接受证书。

### Proof

A verifier can ignore its certificate and run any deterministic polynomial-time decider, proving the first inclusion. For the second, suppose the length bound is $q(n)$. Enumerate all binary strings of lengths zero through $q(n)$, fewer than $2^{q(n)+1}$ possibilities, and run the polynomial-time verifier on each. Accept if and only if one passes. This takes $2^{\mathrm{poly}(n)}$ time.

If P equals NP, the question whether a given prefix extends to an accepted certificate within the length bound has a polynomial-time decider, since the remaining suffix can be guessed and verified. First test the empty prefix. If feasible, stop whenever the current prefix passes verification. Otherwise append a zero if it has a feasible extension and a one if it does not. Feasibility is preserved and the process ends within $q(n)$ steps.

## Definition | NP-hard and NP-complete | 难度与成员资格 | 35–38

A decision problem $B$ is **NP-hard** if every language in NP has a polynomial-time many-one reduction to $B$. It is **NP-complete** (NPC) if it is both NP-hard and in NP.

$A\le_p B$ 意味着能把 $A$ 的实例变为答案相同的 $B$ 实例。已知难题放左边。证明目标是 NPC 时，右边问题还要单独给出多项式验证器。NP-hard 本身并不要求在 NP 中。一个 NPC 问题有确定性多项式算法，就足以推出 P = NP。

**图示细节。** 第 38 页右图是示意。在通常的多对一归约下，即使 P = NP，空语言和全语言也不会变成 NP-hard，因为常量答案无法同时保持 Yes 与 No。

### Proof

Suppose an NP-hard decision problem $B$ is in P. For arbitrary $A\in\mathrm{NP}$, compute its polynomial-time transformation $f$ and run the decider for $B$ on $f(x)$. The output length of $f$ cannot exceed its running time, so the composite running time is polynomial. Since $x\in A$ exactly when $f(x)\in B$, every NP language is in P. A polynomial-time decider also verifies membership by ignoring the certificate, giving the reverse inclusion.

If P equals NP, any nontrivial language $B$ in NP has fixed yes and no strings. For any $A$ in NP, decide $A$ in polynomial time and output the corresponding fixed string of $B$. This proves hardness for nontrivial languages under that assumption.

## Theorem | The halting problem | 停机问题不可判定 | 39–42

HALT asks whether a program $p$ eventually stops on input $x$. It is recognizable by simulation but undecidable. In particular it is outside NP.

可识别（recognizable）要求所有 Yes 输入在有限步内接受，No 输入不得接受、允许永不结束。可判定（decidable）要求两种输入都停机并正确回答。第 39 页的图还区分时间、空间、随机和补语言类。coNP 收集补语言属于 NP 的问题。PSPACE 限制多项式空间，EXPTIME 限制指数时间。图上的分区不代表每处已证明严格分离。

```
g(p)
  if H(p,p) = 0
    return 0
  loop forever
```

把程序的编码也当数据。让 $g$ 的行为和预测器的回答相反，再把 $g$ 自己送进去，两方讨论的恰好是同一次执行。

### Proof open

Assume a total correct decider $H(p,x)$ returns one if $p$ halts on $x$ and zero otherwise. Construct $g$ as above and let $d$ be its code. If $H(d,d)=1$, then $g(d)$ loops, contradicting the prediction. If $H(d,d)=0$, then $g(d)$ returns, again contradicting it. No such decider exists. A simulator accepts exactly when the simulated program stops, so HALT is recognizable. Any NP language is decidable by exhaustively verifying all strings up to its finite polynomial certificate bound. Thus HALT cannot be in NP.

## Example | Which one is in P? | 八个问题怎样分类 | 43

题目涉及优化任务时按阈值判定版分类。名称相同但输入限制不同，结论可能改变。

- **Shortest Simple Path**，无权图 BFS，非负权图可用 Dijkstra。重复顶点间的环可删去而不增代价。
- **Scheduling Problem**，按单机、无释放时间、最小总加权等待的模型，正工时 $t_i$ 下按 $c_i/t_i$ 递减。
- **LCS with 2 Input Sequences**，求两个前缀的最长公共子序列，用 $O(mn)$ 动态规划。
- **Maximum Subarray Problem**，维护以当前位置结尾的最大非空连续和，线性时间。
- **Longest Simple Path、Hamiltonian Cycle、0–1 Knapsack、Clique** 的标准一般判定版是 NP-complete。任何一个在 P 都会推出 P = NP。这里不能直接断言不在 P。

### Proof

For unweighted paths, BFS explores successive distances, so the first discovery gives the least number of edges. For a single machine, two adjacent jobs $i,j$ add cross cost $t_i c_j$ in that order and $t_j c_i$ in reverse. The former is no larger when $c_i/t_i\ge c_j/t_j$. Swapping inversions never hurts. For two strings, if the last symbols agree an optimal subsequence can end with them, by extending a solution using neither or moving its last match to them. Otherwise at least one last symbol is unused, so take the better of the two shorter prefix pairs. For maximum subarray the best sum ending at $i$ is $\max(a_i,a_i+s_{i-1})$, since the segment either starts here or extends one ending just before it. These algorithms all take polynomial time.

For the four standard hard decision versions, certificates are a simple path, a cyclic permutation, selected items, and a list of distinct vertices. Check their lengths and edges, closure, weight and value, or pairwise adjacency respectively. For example, the unweighted longest path threshold $n-1$ on $n$ vertices expresses Hamiltonian Path. A subset-sum target $K$ is a knapsack instance with both weight and value equal to each item number and both thresholds $K$, forcing equality. These substitutions explain why ordinary shortest-path algorithms and a capacity-indexed table do not settle the general hard versions.
