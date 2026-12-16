**Conventions.** All logarithms are base 2 unless a base is explicitly given. Array indices start at 1. For Questions 3 and 4, assume $T(n)=1$ for $1\le n\le16$ and apply the displayed recurrence for $n>16$. Real-valued subproblem sizes are allowed in those two questions, no rounding is required. Justify your answers. Executable code is not required. Provide pseudocode only where requested.

## A1 Q1 | Finding the Two Smallest Elements · 锦标赛 | 3 | 1
(30 marks) Let $A[1..n]$ be an unsorted array of $n$ distinct numbers, where $n=2^h$ for an integer $h\ge1$. You may compare two array values to determine which is smaller. Your goal is to find both the smallest and the second-smallest values using at most $n+\log n-2$ comparisons between array values.

(a) Describe an algorithm that meets this bound without sorting the array. (15 marks)

(b) Explain why your algorithm returns the second-smallest value correctly. (5 marks)

(c) Give a recurrence for the comparisons used in the first stage (finding the smallest value). Then derive the total comparison count and analyze the worst-case running time and auxiliary space. (10 marks)

**Hint.** Compare the values in pairs, keeping the smaller value in each pair for the next round. Repeat until one value remains. Consider which values were compared directly with the smallest value.
### Solution
**(a)** 次小值只能输给最小值，所以要保留直接交手记录。每轮两两比较，较小者晋级，在它自己的记录末尾追加败者本人，不合并败者的记录。只剩一个数时取它的直接败者列表的最小值。

**(b)** 每轮胜者是对应组的最小值，故最终冠军全局最小。次小值在遇到冠军之前不会被淘汰，必在这个列表，其他候选都比它大。

**(c)** $C(1)=0,\ C(n)=2C(n/2)+1=n-1$，也可按每次淘汰一人计。冠军经历 $\log_2 n$ 轮，扫描其列表再花 $\log_2 n-1$ 次。

**答案** 恰好 $n+\log_2 n-2$ 次比较。每次记录耗常数时间，总时间和辅助空间均为 $\Theta(n)$。当 $n=2$ 直接返回这对数的大小顺序。

## A1 Q2 | Searching for a Fixed Point · 不动点 | 3,4 | 1
(15 marks) Let $A[1..n]$ be a strictly increasing array of distinct integers, which may be negative. A fixed point is an index $i$ such that $A[i]=i$.

For example, $A=[-3,0,2,4,9]$ has the fixed point $i=4$, whereas $A=[0,1,2,3]$ has no fixed point.

(a) Give pseudocode for an algorithm that returns any fixed point, or None if no fixed point exists, in $O(\log n)$ worst-case time. Explain why the half of the array discarded at each step cannot contain a fixed point. (10 marks)

(b) State a recurrence bounding the worst-case running time and solve it. (5 marks)
### Solution
**(a)** 先把要比较的两边相减。$D(i)=A[i]-i$ 满足 $D(i+1)-D(i)=A[i+1]-A[i]-1\ge0$，这里必须用严格递增的**整数**条件。若 $D(m)<0$，左边也全负。若为正，右边也全正。

~~~
l,r ← 1,n
while l ≤ r:
    m ← floor((l+r)/2)
    if A[m] = m: return m
    if A[m] < m: l ← m+1
    else: r ← m−1
return None
~~~

**(b)** 每步只递归到一侧，$T(n)\le T(\lfloor n/2\rfloor)+O(1)$，$T(0)=O(1)$。每层砍半，无解时可能一直查到底。**答案** 最坏 $\Theta(\log n)$，迭代额外空间 $O(1)$。

## A1 Q3 | Master Theorem and Transformations · 递推换元 | 4 | 2
(20 marks) For each recurrence below, give an asymptotically tight Θ bound and justify it. Each part is worth 5 marks.

You may directly use only the following version of the Master Theorem. More general versions, including the Akra–Bazzi theorem, may not be directly invoked. When this theorem does not apply directly, use a change of variables, a recursion tree, expansion, or a justified comparison argument.

**Permitted Master Theorem.** Suppose $T(n)=aT(n/b)+f(n),\ f(n)=\Theta(n^d)$, where $a\ge1,b\ge2$, and $d\ge0$ are constants, with positive constant base-case costs. Then

- $\Theta(n^d)$ if $a<b^d$,
- $\Theta(n^d\log n)$ if $a=b^d$,
- $\Theta(n^{\log_b a})$ if $a>b^d$.

(a) $T(n)=3T(n/4)+\sqrt n$.

(b) $T(n)=2T(n/4)+\sqrt n\log n$.

(c) $T(n)=2T(n/2+1)+n$.

(d) $T(n)=3T(\sqrt n)+(\log n)^2$.
### Solution
**思路** 先查子问题是否等比缩小，再查非递归项是否为单项幂。只有 (a) 直接满足。

**(a)** $a=3>4^{1/2}=2$，每层工作量按 $3/2$ 放大，叶子数为 $\Theta(n^{\log_4 3})$，总成本同阶。

**(b)** 第 $j$ 层的非递归成本 $2^j\sqrt{n/4^j}\log(n/4^j)=\sqrt n(\log n-2j)$。令 $h=\lceil\log_4(n/16)\rceil$。括号中从 $\log n$ 递减到常数量级，共 $\Theta(\log n)$ 项，前半项每项至少为 $\Theta(\log n)$ 量级。叶数 $2^h=\Theta(\sqrt n)$。**答案** $\Theta(\sqrt n\log^2 n)$。

**(c)** 找固定点 $a=a/2+1=2$。置 $F(m)=T(m+2)$，则 $F(m)=2F(m/2)+m+2$。每层合计 $\Theta(m)$，深度 $\Theta(\log m)$。**答案** $\Theta(n\log n)$。

**(d)** 开方变为对数减半。置 $m=\log_2 n$，$F(m)=T(2^m)$，得 $F(m)=3F(m/2)+m^2$。每层成本乘 $3/4$，和为 $\Theta(m^2)$，叶子 $\Theta(m^{\log_2 3})$ 更小。**答案** $\Theta((\log n)^2)$。

**Correction** 手写解的中间式应读作 $3F(m/2)$，因为 $\sqrt{2^m}=2^{m/2}$。最终阶不变。

## A1 Q4 | Recursion Tree and Substitution · 两种证明 | 4 | 2
(15 marks) Consider the recurrence $T(n)=2T(n/4)+T(n/2)+n$.

(a) Draw the root and the next two levels of a recursion tree, labeling subproblem sizes and the work at each node. Use the tree to establish the tight bound $T(n)=\Theta(n\log n)$. Include the contribution of the leaves. (10 marks)

(b) Independently verify the upper bound by substitution (induction). You may use the hypothesis $T(n)\le Cn\log n+Dn$ for suitable positive constants $C,D$. Address both the base cases and the induction step. (5 marks)

**Hint for (a).** Compare the shortest and longest root-to-leaf paths. On a level where no branch has terminated, what is the sum of the subproblem sizes?
### Solution
**(a)** 只要还没到基础区间，每个节点的规模就是自身工作量，三个孩子规模之和等于父节点。对充分大的 $n$，前三层如下。

~~~
n
├ n/4 → n/16, n/16, n/8
├ n/4 → n/16, n/16, n/8
└ n/2 → n/8,  n/8,  n/4
~~~

最短路径长 $\lceil\log_4(n/16)\rceil$，最长为 $\lceil\log_2(n/16)\rceil$。前者之前每层工作量为 $n$，以后每层至多为 $n$。每片叶规模在 $(4,16]$，所有叶规模和为 $n$，因此叶子总成本 $\Theta(n)$。**紧界** $\Theta(n\log n)$。

**(b)** 取 $C=D=1$，$1\le n\le16$ 时 $1\le n\log_2 n+n$。按剩余最大深度归纳，分别代入三个孩子的上界，合并得到

$$T(n)\le Cn\log_2 n+Dn+n(1-3C/2).$$

两个四分支贡献 $-Cn$，一个二分支贡献 $-Cn/2$。$C\ge2/3$ 就够，所选常数成立。故 $T(n)=O(n\log n)$。

## A1 Q5 | Counting Experiment Schedules · 计数 DP | 5,6 | 3
(20 marks) A laboratory runs experiments one after another, with no idle time. Each experiment lasts 1, 2, or 3 hours. To allow equipment to recover, two experiments of duration 3 hours may not occur consecutively.

Given a nonnegative integer $S$, count the ordered sequences of experiment durations whose total duration is exactly $S$. Two schedules differ if their duration sequences differ. Experiments with the same duration are otherwise indistinguishable. For $S=0$, count the empty schedule as one valid schedule.

**Examples.** $S=3$: the answer is 4, corresponding to $(1,1,1),(1,2),(2,1)$, and $(3)$. $S=6$: the answer is 23. The sequence $(3,3)$ is not allowed.

(a) Define suitable states and derive recurrence relations and base cases for the count. Explain how the restriction on consecutive experiments is enforced. (10 marks)

(b) Give DP pseudocode using $O(S)$ arithmetic operations for $S\ge1$, and analyze its space complexity. Count each arithmetic operation as $O(1)$. (10 marks)
### Solution
**(a)** 下一步能否放 3 只取决于上一步是否为 3。令 $A_s$ 计空串或末项非 3，$B_s$ 计末项为 3，$F_s=A_s+B_s$。$A_0=F_0=1,B_0=0$，负下标全为零。删去末项，1 或 2 之前可任意，3 之前只能是 $A$ 类，因此 $A_s=F_{s-1}+F_{s-2}$，$B_s=A_{s-3}$。三类末项互斥且完整。

**(b)**

~~~
A[0] ← F[0] ← 1
for s = 1..S:
    A[s] ← F[s−1]
    if s ≥ 2: A[s] += F[s−2]
    F[s] ← A[s]
    if s ≥ 3: F[s] += A[s−3]
return F[S]
~~~

**答案** $F_0,\ldots,F_6=1,1,2,4,7,13,23$。表长 $O(S)$，时间 $O(S)$，仅保留最近三项可用常数个计数器。
