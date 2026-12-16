# 动态规划与最长公共子序列 | Dynamic Programming
## Definition | Optimal substructure and overlapping subproblems | 最优子结构与重叠子问题 | 3–6
Dynamic programming (DP) solves a family of smaller states whose stored values determine larger states. **Optimal substructure** means that an optimal solution can be decomposed into optimal solutions of suitable subproblems. **Overlapping subproblems** means the same states are requested repeatedly by the recursive formulation.

例如不同路径都经过同一节点时，从起点到该节点的最短距离只用算一次。最优子结构说明为什么可以用较小问题的最优值，重叠说明缓存能节省多少重复劳动。课件还列举矩阵链乘法、背包、最长递增子序列、最大子数组、最大独立集和最长锯齿子序列。实际效率取决于状态数与转移成本。

## Algorithm | Shortest distance in a DAG | 有向无环图的最短距离 | 7–8
Let vertices $0,\ldots,n-1$ be in topological order, with every edge pointing to a larger index. Set $f(0)=0$ and $f(x)=\min_{(j,x)\in E}(f(j)+c(j,x))$ for $x>0$. An empty minimum is $+\infty$. This gives shortest distances from 0, even with negative edges.

第 7 页边为 $0\to1,0\to2,1\to2,1\to3,2\to3,2\to4,3\to4$。只需考虑最后一步从哪里来。例如 $f(2)=\min(c(0,2),f(1)+c(1,2))$，$f(3)=\min(f(1)+c(1,3),f(2)+c(2,3))$，$f(4)=\min(f(2)+c(2,4),f(3)+c(3,4))$。没有给具体边权，保留符号即可。

```text
f[0] ← 0, other entries ← ∞
for j = 0 to n−1
    for each edge j → x
        if f[j]+c(j,x) < f[x]
            f[x] ← f[j]+c(j,x)
            parent[x] ← j
return f, parent
```

邻接表时间 $\Theta(|V|+|E|)$，辅助空间 $\Theta(|V|)$。从可达终点沿前驱逆走再反转即可恢复一条路径。节点有环时不能直接按编号做一遍。

### Proof
The empty path to 0 has cost zero and no incoming edge can improve it. When $x$ is processed, all predecessors have been processed and have their correct distances by induction. Every path to $x$ uses a final edge $(j,x)$. Replacing its prefix by a cheapest path to $j$ cannot increase its cost. Conversely, extending any finite predecessor optimum by that edge gives a valid path. The algorithm takes exactly the minimum of these candidates. An unreachable vertex stays infinite. Each vertex and each edge is processed once.

## Method | Top-down memoization and bottom-up tabulation | 记忆化、填表与分治 | 8–12
A state transition expresses a state as a function of smaller states. Memoization evaluates a requested state recursively and caches its result. Tabulation fills states in dependency order. With constant-time table access and acyclic dependencies, total work is the sum of transition costs over evaluated states, including initialization.

分治常把任务分成独立部分，动态规划把重复出现的部分合并。自顶向下只探索所需状态，需算递归栈。自底向上易于压缩空间，但可能计算用不到的状态。设计时依次写出状态含义、转移、边界、填表顺序、输出位置。要输出具体方案，再存取到最优值的选择。

```text
Solve(s)
    if s is cached return memo[s]
    if s is a base state return its base value
    for each smaller dependency t
        evaluate Solve(t)
    memo[s] ← combine the results
    return memo[s]
```

### Proof
Order the states so that every dependency comes earlier. The base values are correct directly. If earlier entries are correct and the recurrence enumerates all feasible alternatives and constructs only feasible candidates, its best candidate equals the optimum. The same induction applies to recursive calls because they decrease in this order. A cache hit returns a previously established result. Each nonbase state is expanded at most once and each dependency inspection can be charged to its calling state.

## Example | Fibonacci numbers | 重复递归变为线性计算 | 13–17
The lecture uses $F(0)=F(1)=1$ and $F(k)=F(k-1)+F(k-2)$ for $k\ge2$. Under unit-cost arithmetic, memoization and tabulation take $\Theta(n)$ time for $n\ge1$.

求 $F(5)$ 时，裸递归会算两遍 $F(3)$、三遍 $F(2)$。表从 0 开始依次为 1, 1, 2, 3, 5, 8。可以用 0 表示尚未求值，因为所有合法结果都为正。下面两种写法分别用 $O(n)$ 和 $O(1)$ 额外机器字。

```text
MemoFib(k)   // M initially empty
    if k < 2 return 1
    if M[k] absent
        M[k] ← MemoFib(k−1)+MemoFib(k−2)
    return M[k]
BottomUp(n)
    a ← 1, b ← 1
    for i = 2 to n
        (a,b) ← (b,a+b)
    return b
```

### Proof
At $k=0,1$ both functions return 1. For larger $k$, correct smaller results sum to $F(k)$, so memoization is correct by induction. Before iteration $i$ the pair is $(F(i-2),F(i-1))$ and the simultaneous update gives $(F(i-1),F(i))$. Thus the loop returns $F(n)$. The recursive version fills at most $n-1$ nonbase slots, each with two requests and one sum. It reaches every index from $n$ down to 2. The loop performs one sum per such index. Without caching, the binary recursion tree has height at most $n$ and at most $2^{n+1}-1$ nodes, yielding the slide's $O(2^n)$ bound.

## Definition | Subsequence and longest common subsequence (LCS) | 子序列与最长公共子序列 | 18–21
A subsequence is obtained by deleting zero or more symbols while preserving order. An LCS of $X,Y$ is a subsequence of both whose length is maximal. It need not be contiguous or unique.

BDFH 是 ABCDEFGH 的子序列。ABDFGH 是 ABCDEFGH 与 ABDFGHI 的一个 LCS。文件差异、序列比对与词形比较都要保留顺序。暴力法可枚举较短串的每个位置保留或删除，再扫描另一个串检查。设 $1\le m=|X|\le n=|Y|$，时间 $O(n2^m)$，逐个生成候选时额外空间 $O(m)$。

### Proof
Each of $m$ indices is kept or deleted, giving $2^m$ index choices even if some strings coincide. For each candidate, greedily match each symbol to its earliest available occurrence in $Y$. That position is no later than the corresponding match in any feasible embedding, by induction on the candidate length. Hence the scan succeeds exactly for common subsequences. Taking a longest success is optimal. In the example, only A, B, D, F, G, H occur in both strings and they already appear in that order, so no longer common subsequence exists.

## Algorithm | LCS-Length | 前缀状态与递推证明 | 21–25, 43
Let $C[i,j]$ be the LCS length of $X[1..i]$ and $Y[1..j]$. Set $C[i,0]=C[0,j]=0$. If $X_i=Y_j$, use $C[i-1,j-1]+1$. Otherwise use $\max(C[i-1,j],C[i,j-1])$. Return $C[m,n]$.

末字符不同，最优解仍可能保留其中一个。比如 AB 和 A，删去两个末字符会得到空串，实际可保留 A。只有匹配时才直接走左上角并加一。

```text
C[0..m,0..n] ← 0
for i = 1 to m
    for j = 1 to n
        if X[i] = Y[j]
            C[i,j] ← C[i−1,j−1]+1
        else
            C[i,j] ← max(C[i−1,j], C[i,j−1])
return C[m,n]
```

非空输入的完整表耗时、空间均为 $\Theta(mn)$。空串可直接返回 0。

### Proof
An empty prefix has no nonempty subsequence. Suppose the final symbols agree. Appending this symbol to an LCS of the two shorter prefixes gives the diagonal value plus one. For the upper bound, delete the last symbol of any nonempty common subsequence. All remaining matches lie before the final position in each string, so its remaining length cannot exceed the diagonal value. If the final symbols differ, a common subsequence cannot use both final positions, since both would represent its last symbol. Thus it belongs to at least one of the two one-sided shorter problems. Conversely every sequence feasible for either is feasible for the original prefixes. This proves both cases. Row order evaluates each prerequisite first, and every entry takes constant work.

## Example (0)–(15) | Filling the LCS table | 逐行计算 ABCB 与 BDCAB | 26–43
For $X=\mathrm{ABCB}$ and $Y=\mathrm{BDCAB}$, $C[4,5]=3$. One LCS is BCB.

```text
    ∅ B D C A B
∅   0 0 0 0 0 0
A   0 0 0 0 1 1
B   0 1 1 1 1 2
C   0 1 1 2 2 2
B   0 1 1 2 2 3
```

先看 A，直到第 4 列才出现 1。第二行最后的 B 与列 B 匹配，左上角为 1，因此填 2。第三行 C 与第 3 列 C 匹配，得到 2。右下角的 B 与 B 匹配，在 2 上加一。

### Proof
Matching positions $2,3,4$ of $X$ with $1,3,5$ of $Y$ gives BCB. A length-four common subsequence would have to equal all of $X$, but the only A in $Y$ has just one symbol after it and cannot be followed by BCB. Hence three is optimal.

## Method | Backtracking an LCS | 回溯恢复一条最优序列 | 44–47
Starting at $(m,n)$ in the full table, record a matching pair and move diagonally. On a mismatch move to a larger neighbor among up and left, breaking ties arbitrarily. Reverse the recorded symbols at a boundary.

```text
i ← m, j ← n, out ← empty
while i > 0 and j > 0
    if X[i] = Y[j]
        append X[i] to out
        i ← i−1, j ← j−1
    else if C[i−1,j] ≥ C[i,j−1]
        i ← i−1
    else
        j ← j−1
return reverse(out)
```

**Correction** 第 45 页的“比上、左都严格大”是充分条件，不能当作字符相等的必要条件。例如 AA 与 A，右下格与上格同为 1，也可直接记录 A。已有表时最多走 $m+n$ 步，除输出外可用常数个指针。

### Proof
When two terminal symbols agree, a diagonal LCS followed by the shared symbol is feasible. Removing the final match of any common subsequence leaves a subsequence of the shorter prefixes, so this step attains the current optimum. On a mismatch one terminal position must be unused and a neighbor with unchanged optimal length exists. Thus each diagonal move accounts for one unit of the current length and each other move preserves it. A boundary has length zero. The recorded symbols occur in decreasing index order in both strings, so their reversal is a common subsequence of exactly the required length.

## Method | Rolling rows and Four Russians | 空间压缩与分块加速 | 48
For length alone, two rows give $O(\min(m,n))$ space and $O(mn)$ time on nonempty inputs. For a fixed finite alphabet, blocking the recurrence can also save a logarithmic time factor. The slide names the Method of Four Russians.

每行只读上一行和本行左侧，把较短串放在列上。直接沿原表回溯需要保留之前各行。分块是课件拓展方向，下面给出两串长度均为 $N$ 时的一种推导。

```text
previous ← zero row
for each symbol x of longer string
    current[0] ← 0
    fill current left to right using
    previous and current[j−1]
    swap(previous,current)
return last entry of previous
```

### Proof
Each cell depends only on its left, upper and upper-left values. Once a row is finished, rows preceding it will never be read again, which proves the rolling-row claim.

For the optional block speedup, neighboring lengths differ by 0 or 1 because extending a prefix permits at most one new match. Split the table into squares of side $t=\lfloor c\log_2 N\rfloor$ for small fixed $c>0$. A block is determined up to addition of its top-left value by its two strings of length $t$ and the $2t$ boundary differences on its upper and left edges. Adding a constant to all inputs adds that constant to every computed cell. For alphabet size $s$, at most $(4s^2)^t$ patterns arise. Choose $c$ so this is at most $N$. Precomputing each block and retaining the output boundaries takes $O(Nt^2)$ time and at most that much space. Row-by-row block processing needs $O(t)$ time per block to form the lookup key and copy boundaries, giving $O(N^2/\log N)$ total time. A final partial strip can be computed cell by cell in $O(Nt)$ time. Only the current block row and the lookup table are needed.
