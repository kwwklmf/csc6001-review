## L1 p31 | 四次递归与个位乘法数 | 1 | 31–32
$x,y$ are $n$-digit numbers. Multiply$(x,y)$:

- Write $x=a10^{n/2}+b$
- Write $y=c10^{n/2}+d$
- $a,b,c,d$ are $n/2$-digit numbers
- Recursively compute $ac,ad,bc,bd$: $ac=\mathrm{Multiply}(a,c)$, etc.
- Add them up (with shifts) to get $xy$
- Base case: I've memorized my 1-digit multiplication tables.

How long does this take? Better or worse than the grade-school algorithm?

$12345678\times87654321$. How many one-digit multiplies?

### Solution
**思路 · Divide-and-conquer** 四路递归先数叶子，再补上内部加法。

1. 每次把位数减半，到 1 需 $\log_2 n$ 层，叶子数 $4^{\log_2 n}=n^2$，这里按 $n$ 为二次幂计算。
2. 第 $i$ 层的加法、位移成本 $O(4^i n/2^i)=O(n2^i)$。把等比级数加到倒数第二层得 $O(n^2)$。
3. 竖式也需要 $n^2$ 对单位数字相乘，另有至多平方阶的累加操作。

**答案** Both methods take $\Theta(n^2)$ digit operations. The eight-digit example needs $4^3=64$ one-digit products.

## L2 p7 | Algorithm 5 操作计数 | 2 | 7
What is the number of basic operations executed by the maxSubArraySum algorithm in the worst case?

```text
Algorithm 5: maxSubArraySum(A, n)
1 maxSum = A[0]
2 for i = 0 to n−1
3     subSumFromI=0
4     for j = i to n−1
5         subSumFromI += A[j]
6         if subSumFromI > maxSum
7             maxSum = subSumFromI
8 return maxSum
```

### Solution
**思路 · 算基本操作** 内循环长度从 $n$ 降到 1，总迭代数 $N=n(n+1)/2$。设实际写入最大值的次数为 $u$。

1. 第 1、2、3、8 行合计 $2+(2n+2)+n+1=3n+5$。
2. 第 4 行对每个长度 $k$ 用 $2k+2$ 次，共 $2N+2n$。第 5、6 行共 $3N$。
3. 第 7 行用 $u$ 次。合计 $5N+5n+5+u$，必为 $\Theta(n^2)$。

**课件答案** 第 7 页按 $u=N$ 计，给出 $3n^2+8n+5$。

**Correction · AI 补充** 第一次比较恒为假，课件数字是逐行上界。若要求可达到的精确最大值，$n=1,2,3$ 时 $u_{\max}$ 依次为 0、2、4。对 $n\ge4$ 则 $u_{\max}=\lfloor(n+1)^2/4\rfloor+1$。以下说明这一额外结论。

令 $S_0=0$，$S_j$ 为前 $j$ 个数之和。每次刷新对应一对 $i<j$，其值为 $S_j-S_i$。把 $S_0$ 和之后每个严格小于全部前项的点称为低点，共 $L$ 个，其余有 $H=n+1-L$ 个。

- 刷新时 $i$ 必须是低点，否则更早的起点配同一终点已给出至少同样大的和。终点不是低点的刷新至多 $LH$ 次。
- 若 $j$ 是低点，必须有 $j=i+1$，否则同一起点配前一终点更好。这样的刷新为负，且 $i\ne0$。
- 若 $n$ 是低点，它无法作起点。总次数至多 $(L-1)H+L-2=(L-1)(H+1)-1$。
- 若 $n$ 不是低点且有 $r\ge1$ 次低点终止的刷新，设最后一次为 $(i,i+1)$。在此之前所有已考察的和都为负，故 $S_n<S_{i-1}$。对任何低点起点 $k<i-1$，终点 $n$ 不如 $i-1$。这样的起点至少有 $r-1$ 个，因为之前 $r-1$ 个低点刷新起点再加 0，至多一个等于 $i-1$。于是总次数至多 $LH-(r-1)+r=LH+1$。

因此 $u\le LH+1\le\lfloor(n+1)^2/4\rfloor+1$。若 $n=3$，要达到 5 必有 $L=H=2$ 且出现一次低点终止的刷新。该刷新要求起点 $i>0$、终点 $i+1$ 和 0 都是低点，与 $L=2$ 矛盾。$[-8,-2,3]$ 可以刷新 4 次。

对 $n\ge4$ 取 $L=\lceil(n+1)/2\rceil$。令 $H=n+1-L$，$D=H+1$。数组依次放 $-(L+1)D$、$L-2$ 个 $-D$、$(L-2)D+1$、$H-1$ 个 1。前 $L$ 个前缀为低点。第 0 行末尾 $H$ 个和都刷新且小于 $-D$。第 1 行第一个数 $-D$ 又刷新。第 $i$ 行（$1\le i<L$）末尾的和为 $(i-1)D+1$ 到 $(i-1)D+H$，依次刷新，恰达上述界。$n=2$ 时取 $[-2,1]$。

**答案** 按课件给上界 $3n^2+8n+5$，紧确阶 $\Theta(n^2)$。精确次数代入 $5N+5n+5+u_{\max}$。

## L2 p15 | Big-Oh 的两处误用 | 2 | 15
$f(n)=\sum_{i=1}^n 1$

Set $g_1=g_2=\cdots=g_n=1$, then $O(f(n))=O(\max(1,1,\ldots,1))=O(1)$

However, $f(n)=n\ne O(1)$. What is wrong here?

Since $2n=O(n^2)$ and $3n^2=O(n^2)$, we have $2n=3n^2$? What is wrong here?

### Solution
**思路 · Sum property** 先检查求和项数，再看等号的含义。

1. For $k$ terms, the sum is at most $k$ times the largest nonnegative term. This factor can be absorbed as a constant only for bounded $k$. Here $k=n$, and the sum equals $n$.
2. Both functions belong to the set $O(n^2)$. Membership in a common class does not imply equality. At $n=1$ they already differ.

**答案** 第一处漏掉增长因子 $n$，第二处把函数集合的成员关系当成普通等式。

## L2 p19 | 一个函数的多个上界 | 2 | 19
Prove or disprove: $g(n)=2n=O(n^2)$.

Wait a second? Isn't $g(n)=2n=O(n)$?

### Solution
**思路 · Big-Oh** 证明上界只需找一个可行常数，不要求最紧。

1. Take $c=2,n_0=1$. Then $2n\le2n^2$ for every $n\ge1$.
2. With the same constants $2n\le2n$ also holds. The two claims are compatible because a function can have multiple upper bounds.

**答案** Both are true. The tight order is $\Theta(n)$ since $2n$ is also bounded below by $2n$.

## L2 p23 | 证明与否定 Big-Omega | 2 | 23
For linear search: $g(n)=4n+4$, prove $g(n)=\Omega(n)$.

$g(n)=2n$, prove that $g(n)\ne\Omega(n^2)$.

### Solution
**思路 · Big-Omega** 第一问找一组常数；第二问要让任意候选常数失效。

1. For $n\ge1$, $4n+4\ge4n$, so $c=4,n_0=1$ suffice.
2. Given any $c,n_0>0$, pick an integer $n>\max(n_0,2/c)$. Then $2n<cn^2$, violating the required lower bound.

**答案** $4n+4=\Omega(n)$ and $2n\notin\Omega(n^2)$.

## L2 p30 | 验证三个紧界 | 2 | 30
Verify the following

- $g(n)=3n+4=\Theta(n)$
- $g(n)=n\cdot\log n+2n^2=\Theta(n^2)$
- $g(n)=(3n^2+2\sqrt n)\cdot(n\log n+n)=\Theta(n^3\cdot\log n)$

When big-Oh does not equal to big-Omega?

- $6n^2+20n=O(n^3)$, but $6n^2+20n\ne\Omega(n^3)$

### Solution
**思路 · Big-Theta** 同时夹出正的上下常数。取二为底，$n\ge2$ 时 $1\le\log_2 n\le n$，后一个不等式由 $2^n\ge n$ 取对数得到。

1. $3n\le3n+4\le7n$.
2. $2n^2\le n\log n+2n^2\le3n^2$.
3. The first factor lies between $3n^2$ and $5n^2$. The second lies between $n\log n$ and $2n\log n$. Their product lies between $3n^3\log n$ and $10n^3\log n$.
4. $(6n^2+20n)/n^3=6/n+20/n^2\to0$. The ratio is bounded above but admits no eventual positive lower bound.

**答案** The three tight bounds are correct. The last function is $o(n^3)$, hence belongs to $O(n^3)$ alone among the two stated classes.

## L3 p9 | 合并两个有序段的操作次数 | 3 | 9
The total number of primitive operations in merge function is linear to the number of elements. Please analyze this by yourself!

```java
private static void merge(int[] a, int[] tmpArray, int leftPos, int rightPos, int rightEnd){
    int leftEnd = rightPos - 1, tmpPos = leftPos;
    int numElements = rightEnd - leftPos + 1;
    while (leftPos <= leftEnd && rightPos <= rightEnd)
        if (a[leftPos] <= a[rightPos])
            tmpArray[tmpPos++] = a[leftPos++];
        else
            tmpArray[tmpPos++] = a[rightPos++];
    while (leftPos <= leftEnd)
        tmpArray[tmpPos++] = a[leftPos++];
    while (rightPos <= rightEnd)
        tmpArray[tmpPos++] = a[rightPos++];
    for (int i = 0; i < numElements; i++, rightEnd--)
        a[rightEnd] = tmpArray[rightEnd];
}
```

### Solution
**思路 · Merge** 三个 while 循环共享同一批元素，合计推进的指针数最有用。

1. 设两段合计 $m$ 个元素。每次 while 循环体恰好把一个未处理元素移入临时数组，一段用完后其余循环清空另一段。
2. 合计恰好 $m$ 次写入，另有常数次循环终止检查。最后 for 循环复制回 $m$ 次。
3. 所有基本操作都是常数时间，光复制就需要线性工作，故上下界匹配。

**答案** $\Theta(m)$ time with a temporary range of $m$ entries and $O(1)$ additional indices.

## L3 p15 | 股票曲线与跨界最大子数组 | 3 | 14–15
Find a sequence of days over which the net change is maximum.

Find the nonempty, contiguous subarray of $A$ whose values have the largest sum, which is also called the maximum subarray.

```text
Day  Price  Change
  0   100     —
  1   113    13
  2   110    −3
  3    85   −25
  4   105    20
  5   102    −3
  6    86   −16
  7    63   −23
  8    81    18
  9   101    20
 10    94    −7
 11   106    12
 12   101    −5
 13    79   −22
 14    94    15
 15    90    −4
 16    97     7
```

How to solve it using divide-and-conquer in $O(n\log n)$ time?

### Solution
**思路 · MaxCrossSubarray** 先把每日差值连续相加，得到末日价格减去起日前一天价格。递归只需要处理差值数组。

1. 单元素直接返回本身。将区间平分，递归求左右的最佳区间。
2. 从中点向左扫找最大非空后缀，从右半开头向右扫找最大非空前缀。任何跨界区间恰由这两部分组成，可独立选最优值。
3. 三种候选穷尽所有非空连续区间，取和最大者即可。每层工作量 $O(n)$，共 $O(\log n)$ 层，索引传递的栈空间 $O(\log n)$。
4. 本例左右半区间各自最好为 20 和 25。横跨分界的最优和为 $18+20-7+12=43$。

**答案** Buy on day 7 at 63 and sell on day 11 at 106. The best change interval is days 8 through 11, with gain 43.

## L4 p5 | 大 O 的阈值如何处理 | 4 | 5
Original set up: $T(n)=a\cdot T(n/b)+O(n^d)$. We're going to suppose that $T(n)\le a\cdot T(n/b)+c\cdot n^d$.

Wait a minute: Is it okay to just replace $O(n^d)$ with $c\cdot n^d$? What about $n_0$? Do we just drop that?

The proof of the Master theorem will work for larger $n_0$ too – verify this yourself!

### Solution
**思路 · Recursion tree** 把低于阈值的情况合并成新的基础区间。

1. Pick fixed $c,n_0$ giving the local bound for $n\ge n_0$. Stop the expansion once the size falls below a fixed threshold at least $n_0$ and larger than 1.
2. The finitely many positive integer base sizes have bounded cost. The resulting height is $\log_b n+O(1)$.
3. For constant $a$, the leaf count $a^h$ changes by a constant factor. Each internal level is still bounded by $cn^d(a/b^d)^i$. A constant change in the summation length preserves all three geometric-sum orders.

**答案** The threshold can be absorbed into the base cases. The replacement is an upper bound, not an identity.

## L4 p14 | 主定理的使用条件 | 4 | 14
Rethink master theorem. $T(1)=O(1),\ T(n)\le a\cdot T(n/b)+O(n^d)$. $a,b,d$ are constants such that $a\ge1,b>1,d\ge0$. Then,

- $T(n)=O(n^d\log n)$ if $a=b^d$
- $T(n)=O(n^d)$ if $a<b^d$
- $T(n)=O(n^{\log_b(a)})$ if $a>b^d$

Can master theorem solve following recurrences?

- $T(n)=aT(n-1)+c$, where $T(n)=1$ when $n=1$
- $T(n)=T(n/5)+T(7n/10)+n$, where $T(n)=1$ when $1\le n\le10$

### Solution
**思路 · 主定理** 检查各个子问题是否都缩为同一固定比例。

1. The first would need $b=n/(n-1)$, which depends on $n$. Expanding until 1 gives $a^{n-1}+c\sum_{j=0}^{n-2}a^j$. This equals $1+(n-1)c$ for $a=1$ and $a^{n-1}+c(a^{n-1}-1)/(a-1)$ for $a>1$.
2. The second has unequal children. On the base interval, $1\le10n$. Assuming $T(x)\le10x$ for both children gives $T(n)\le2n+7n+n=10n$. The root costs $n$, giving $\Theta(n)$.

**答案** Neither recurrence fits the stated theorem directly.

## L4 p25 | 加强代入法的归纳假设 | 4 | 25–28
Use substitution method to solve $T(n)=4T(n/2)+100n$, with $T(1)=O(1)$.

### Solution
**思路 · Substitution** 普通二次假设会多出线性项。课件先给出宽松的三次界，再从目标上界中预扣线性项。

1. For powers of two take $C=T(1)+100$ and claim $T(n)\le Cn^2-100n$.
2. Equality holds at 1. If the claim holds at $n/2$, then $T(n)\le4[C(n/2)^2-100(n/2)]+100n=Cn^2-100n$.
3. The same calculation preserves equality, so $T(n)=(T(1)+100)n^2-100n$. Since times are nonnegative, this is at least $50n^2$ for $n\ge2$.

**答案** $T(n)=\Theta(n^2)$.

## L4 p29 | 分支比例为三分之一和三分之二 | 4 | 29–30
Use recursion tree to make a good guess.

$T(n)=T(n/3)+T(2n/3)+cn$, and $T(n)=1$ when $n<3$.

Use the substitution method to prove it.

### Solution
**思路 · Substitution method** 假设 $c>0$。只有最上方若干层完整，每层成本 $cn$。最长分支每次乘 $2/3$，总层数 $O(\log n)$。猜测 $O(n\log n)$。

1. For $n\ge1$, claim $T(n)\le dn\log_2 n+n$, choosing $d\ge c/(\log_2 3-2/3)$.
2. The base $1\le n<3$ follows from $1\le n$. Substituting the claim for both children gives $T(n)\le dn\log_2 n+n+cn-dn(\log_2 3-2/3)\le dn\log_2 n+n$.
3. All levels through $\lfloor\log_3(n/3)\rfloor$ are complete, since even the smallest active size is at least 3. They each cost $cn$ and give a matching lower bound.

**答案** $\Theta(n\log n)$. 第 30 页的基本界补上 $+n$，可覆盖 $n=1$。

## L5 p24 | 末字符不匹配时能否一起删除 | 5 | 24
Second case: $x[i]\ne y[j]$. As symbols don't match, our solution is not improved, and the length of $\mathrm{LCS}(X_i,Y_j)$ is the same as maximum of $\mathrm{LCS}(X_i,Y_{j-1})$ and $\mathrm{LCS}(X_{i-1},Y_j)$.

Why not just take the length of $\mathrm{LCS}(X_{i-1},Y_{j-1})$?

### Solution
**思路 · LCS** 两个末字符无法配对，但其中一个可能和对方更早出现的字符配对。

1. Take $X=\mathrm{AB}$ and $Y=\mathrm{A}$. The final characters differ. The LCS is A, of length one.
2. Deleting both last positions leaves A and the empty sequence, whose LCS has length zero.
3. At least one final position must be skipped, so taking the maximum over the two single deletions covers every possible optimum.

**答案** Use $\max(C[i-1,j],C[i,j-1])$. The diagonal alone can be too small.

## L5 p26 | ABCB 与 BDCAB 的 LCS | 5 | 26–47
$X=\mathrm{ABCB}$

$Y=\mathrm{BDCAB}$

What is the Longest Common Subsequence of X and Y?

Given a DP table, what is the extra time cost to find the actual LCS?

### Solution
**思路 · Backtracking** 先定位可配对的字符，再看能否达到较短串的全部长度。

1. $X$ 的第 2、3、4 位与 $Y$ 的第 1、3、5 位都给出 BCB。
2. 若能取 4 位，则 $X$ 本身必须是 $Y$ 的子序列，然而 $Y$ 的 A 后只剩一个 B，无法再取 BCB。
3. 已有表时，字符相同就记录并走左上，不同就向上或向左走到较大邻格。每步至少减少一个下标。到边界后反转记录。

**答案** BCB has length 3. Reconstruction takes $O(m+n)$ extra time and $O(1)$ working space besides the output.

## L5 p49 | LCS 填表与恢复代码 | 5 | 49
Draw a DP table for computing the LCS between XAYBZ and CXYZW

Write the full version codes of LCS, which not only compute the LCS length but also the LCS itself

### Solution
**思路 · LCS-Length / backtracking** 每个格子只回答两个前缀的最长公共子序列有多长。字符相同就能把它接在较短前缀解后，删去这对末尾匹配也说明不能再长。不同则至少有一个末字符未用，比较上方和左方即可。

1. 空前缀一律填 0。以 XAYBZ 为行，CXYZW 为列。

```text
    ∅ C X Y Z W
∅   0 0 0 0 0 0
X   0 0 1 1 1 1
A   0 0 1 1 1 1
Y   0 0 1 2 2 2
B   0 0 1 2 2 2
Z   0 0 1 2 3 3
```

2. 从 $(5,5)$ 左移到 $(5,4)$，记录 Z。斜走到 $(4,3)$，上移到 $(3,3)$，记录 Y。再到 $(2,2)$、$(1,2)$，记录 X。反转即得 XYZ。
3. 完整 Python 实现如下。

```python
def lcs(x, y):
    m, n = len(x), len(y)
    c = [[0]*(n+1) for _ in range(m+1)]
    for i in range(1, m+1):
        for j in range(1, n+1):
            if x[i-1] == y[j-1]:
                c[i][j] = c[i-1][j-1]+1
            else:
                c[i][j] = max(c[i-1][j], c[i][j-1])
    i, j = m, n
    out = []
    while i and j:
        if x[i-1] == y[j-1]:
            out.append(x[i-1])
            i -= 1
            j -= 1
        elif c[i-1][j] >= c[i][j-1]:
            i -= 1
        else:
            j -= 1
    return c[m][n], ''.join(reversed(out))

print(lcs("XAYBZ", "CXYZW"))
```

**答案** $(3,\mathrm{XYZ})$。非空输入填表时间和空间 $\Theta(mn)$，回溯 $O(m+n)$。

## L6 p29 | 恢复背包方案、分数背包与装满 | 6 | 29
For the 0-1 knapsack problem, how to find the subset of items which result in the highest benefit?

How to solve another version of 0-1 knapsack problem, where we can take fractions of items, which is the “fractional knapsack problem” ?

In the unbounded and 0-1 knapsack problems, if we require that the pack should be fully occupied, can you give a DP solution?

### Solution
**思路 · knapsack variants** 三问分别改变输出、物品可拆性、容量约束。以下设重量为正、收益非负，整数背包中容量和重量为整数。

1. **恢复子集。** 令 $B[i,w]$ 为前 $i$ 件在容量 $w$ 内的最大收益，首行全零。逐行比较跳过的 $B[i-1,w]$ 和放得下时的 $B[i-1,w-w_i]+b_i$。从 $(n,W)$ 逆推，若值等于上一行同列，跳过即可；若更大则必选第 $i$ 件并令 $w\gets w-w_i$。每步都令 $i$ 减一。余下目标值恰是子问题最优值，所以回到第 0 行时已恢复最优子集。填表时间和空间 $O(nW)$，回溯 $O(n)$。
2. **允许分割。** 按 $b_i/w_i$ 降序，令剩余容量 $R=W$，每步取比例 $x_i=\min(1,R/w_i)$，再扣除 $x_iw_i$。任取最优解，在第一个少取高密度物品的位置，先用空余空间，再把后面低密度物品换成等重的当前物品。总价值不会减少。重复即可得到贪心方案。归并排序耗时 $O(n\log n)$、空间 $O(n)$。
3. **必须装满。** 设 $D[w]$ 为恰好重 $w$ 的最大收益。$D[0]=0$，其余为 $-\infty$。外层逐件处理，内层仅从可达的 $w-w_i$ 更新 $D[w]=\max(D[w],D[w-w_i]+b_i)$。0-1 背包从 $W$ 降到 $w_i$，来源仍是上一轮，不能重复取。完全背包从 $w_i$ 升到 $W$，来源可包含当前物品。按容量顺序归纳，每个可达解都对应跳过或加入一次当前物品，且不可达状态不会产生伪解。时间 $O(nW)$，额外空间 $O(W)$。

**答案** 第一问输出回溯选中的编号，第二问输出密度递减取到的比例，第三问取 $D[W]$，若仍为 $-\infty$ 则不可行。

## L6 p30 | NP-hard 与背包时间复杂度 | 6 | 30
The 0-1 knapsack problem is a classic NP-hard problem, so it cannot be solved in polynomial time

Is this contradictive with our conclusion that the DP solves it in $O(nW)$ time?

### Solution
**思路 · Pseudo-polynomial time** 将容量数值换算为输入长度。

1. A capacity $W=2^k$ is written in $k+1$ bits.
2. A capacity-indexed table still has $2^k+1$ columns. With even one item of weight $2^k$ and value 1, the input length is $O(k)$ and the table is exponential in $k$.
3. **Correction** An exact polynomial-time algorithm would solve the associated NP-hard threshold problem by comparing the optimum with the threshold. This would imply $P=NP$. Ruling it out requires the assumption $P\ne NP$.

**答案** No contradiction. The DP is pseudo-polynomial in the binary input model.

## L7 p5 | 单位价值贪心有效吗 | 7 | 5–6
Can we design a greedy algorithm for Unbounded Knapsack?

We have infinite copies of all the items. What’s the most valuable way to fill the knapsack?

```text
Capacity: 10
Item    Weight Value
Avocado    6    20
Magnet     2     8
Grapes     4    14
Koala      3    13
Car       11    35
```

Greedy approach? An idea: koalas have the best value/weight ratio, so keep using koalas!

### Solution
**思路 · Counterexample** 单位价值最高的物品可能留下不能利用的空间。

1. 取三只考拉重 9、值 39，余下 1 放不进任何物品。
2. 两只考拉加两块磁铁，重 $2\cdot3+2\cdot2=10$，值 $2\cdot13+2\cdot8=42$。
3. 若用 $k\le2$ 只考拉，其余物品单位价值至多 4，总值至多 $13k+4(10-3k)=40+k\le42$。三只的情况已算过。

**答案** The ratio rule fails. The optimum is 42, obtained with two koalas and two magnets.

## L7 p12 | 活动选择的三种规则 | 7 | 11–21
Input: $n$ activities with start times and finish times

Constraint: All activities are equally important, but you can only do 1 activity at a time!

Output: A way to maximize the number of activities you can do

In what order should you greedily add activities? Here are 3 ideas:

1. Be impulsive: choose activities in ascending order of start times
2. Avoid commitment: choose activities in ascending order of length
3. Finish fast: choose activities in ascending order of end times

**图示转写 · AI 按原图读取** 课件无具体时刻。活动名按开始时刻排序为 Work on homework, Section, Sit outside, Wash dishes, Talk to people, Make hats, Eat dinner, Watch TV, Piano, Sleep。下表按图中所有起止事件从左至右编号 1–20。数字表示相对先后，并非实际时刻。

~~~text
Work on homework  1–3
Section           2–5
Sit outside       4–10
Wash dishes       6–7
Talk to people    8–13
Make hats         9–11
Eat dinner       12–16
Watch TV         14–19
Piano            15–18
Sleep            17–20
~~~

### Solution
**思路 · Exchange argument** 要实现最多场次，尝试让下一场尽早获得空闲时间。以下采用首尾相接允许的半开区间。

1. 最早开始在 $[0,10),[1,2),[2,3)$ 只选 1 场。最短优先在 $[0,3),[3,6),[2,4)$ 也只选 1 场。两例都能选 2 场。
2. 按结束时刻从小到大扫描，若开始时刻不早于上个已选活动的结束时刻就取。空前缀总能扩展为最优解。假设最优解已采用前 $k-1$ 个选择，将其第 $k$ 个活动替换成贪心活动，开始时间合法、结束时间不晚，不影响后续，场次数不变。因此仍有最优解与前 $k$ 个选择相符。
3. 当没有活动可接时，上述最优解也无法再接活动，当前解最优。归并排序 $O(n\log n)$ 时间、$O(n)$ 空间，扫描线性。

**课件答案** Rule 3. Work on homework → Wash dishes → Make hats → Eat dinner → Sleep, five activities.

## L7 p23 | 三项工作的最低等待费 | 7 | 23–33
Input: A set of $n$ jobs; job $i$ takes $t_i$ hours; for every hour until job $i$ is done, pay $c_i$

Output: An order of jobs to complete s.t. you minimize the cost

A secretary invites three persons to do three jobs respectively, who arrive at the same time, and she has to assign them an order to do the jobs.

- Cleaning (Cleaner). Time: 2 hours. Cost: 1 units/hr until it’s done.
- Seminar (Professor). Time: 4 hours. Cost: 5 units/hr until it’s done.
- Maintenance (Worker). Time: 1 hour. Cost: 2 units/hr until it’s done.

What would be the “best” job to do first?

Simplified version #1. Input: A set of $n$ jobs; each job takes 1 hour; for every hour until job $i$ is done, pay $c_i$. Output: An order of jobs to complete s.t. you minimize the cost. Cost/hr for Job A, B, C, D: 5, 2, 1, 10. Which jobs should we do first? A) Do higher-cost jobs first. B) Do lower-cost jobs first.

Simplified version #2. Input: A set of $n$ jobs; job $i$ takes $t_i$ hours; for every hour until job $i$ is done, pay 1 unit. Output: An order of jobs to complete s.t. you minimize the cost. Time cost for Job A, B, C, D: 5, 2, 1, 10. Which jobs should we do first? A) Do longer jobs first. B) Do shorter jobs first.

### Solution
**思路 · Weighted completion time** 交换一对邻居，其他工作完成时间不受影响。

1. 先 A 再 B 比反过来多出的费用为 $t_Ac_B-t_Bc_A$。让它非正等价于 $c_A/t_A\ge c_B/t_B$。不断交换相邻逆序对，代价不增，最终按该比值降序。
2. 三项工作的比值为 $1/2,5/4,2$。按维修、讲座、清洁排列，完成时刻是 1、5、7，代价 $2\cdot1+5\cdot5+1\cdot7=34$。
3. 时长都为 1，按费率降序，选 A，顺序 D、A、B、C。费率都为 1，按时长升序，选 B，顺序 C、B、A、D。

**答案** Maintenance → Seminar → Cleaning, minimum cost 34. The simplified answers are A and B. Merge sorting takes $O(n\log n)$ time and $O(n)$ auxiliary space.

## L8 p10 | 前缀码的编码与解码 | 8 | 10–11
A = 0, B = 10, C = 11.

None of the above codes is a prefix of another.

So, how to encode a sequence of characters?

```text
A A A B B C C C B C B A A C C
```

How can we decode the string?

```text
0001010111111101110001111
```

### Solution
**思路 · Prefix code** 每个字符输出自己的码字。解码时第一个 0 已能确定 A，第一个 1 则需再读一位。

1. 依次替换字符，得到下列分组。去掉空格就得到原比特串。
2. 从左到右，遇 0 输出 A，遇 10 输出 B，遇 11 输出 C。因为没有一个码字是另一个码字的前缀，以上分组唯一。

```text
0 0 0 10 10 11 11 11 10 11 10 0 0 11 11
```

**答案** AAABBCCCBCBAACC，共 15 个字符、25 位。编解码用时与输出或输入比特数成正比。

## L8 p25 | 等频时 Huffman 会等于定长码吗 | 8 | 25
For uniform character distribution, the Huffman encoding will be equal to the fixed length encoding. Why?

### Solution
**思路 · Huffman coding** 先检查最小的非二次幂字母表。比较的是总长度。

1. **Correction** 三个等频字符各出现一次时，Huffman 先合并 1 和 1，再合并 1 和 2，得到长度 1, 2, 2，总计 5 位。固定编码至少每个 2 位，总计 6 位。
2. 若恰有 $k=2^h$ 个等频符号，每轮相同最小权重两两配对，全部配完后才轮到新节点。重复 $h$ 轮，所有码长恰好为 $h$。
3. 若 $2^{h-1}<k<2^h$，从深度 $h$ 的完美二叉树中选择 $2^h-k$ 对兄弟叶，各自换成父节点作为叶子。剩余 $k$ 个叶子，部分码长降到 $h-1$，总长度严格小于定长方案。

**答案** The claim needs a power-of-two alphabet size. Equal frequencies alone do not suffice.

## L9 Q1 | Closest pair of points · 最近点对 | 9 | 3–9
(1) Closest pair of points

Input: $n\ge2$ points, where $p_i=(x_i,y_i)$ for $0\le i<n$

Output: two points $p_i$ and $p_j$ that are closest

- “Closest”: smallest Euclidean distance
- Euclidean distance: $d(p_i,p_j)=\sqrt{(x_i-x_j)^2+(y_i-y_j)^2}$
- A brute-force approach takes $O(n^2)$ time

How to solve this problem efficiently?

A simplified case: 1-dimensional space.

How to compute $T(n)$?

$T(n)=\Theta(1)$ if $n\le3$, and $T(n)=2T(n/2)+\Theta(n\log n)$ if $n>3$.

### Solution
**思路 · Divide-and-conquer** 先用各半区已有的答案排除不可能改进的点对，再利用二维几何限制候选数量。

1. 一维排序看相邻间隙。非相邻距离由多个非负间隙相加，不会小于其中最小者。归并排序加扫描为 $\Theta(n\log n)$。
2. 二维按 $x$ 排序均分，重复横坐标按点的编号分配。至多三个点时直接枚举。递归得到两侧较优点对及距离 $\delta$。若为零直接返回。
3. 更好的跨界点对到中线的水平距离都小于 $\delta$，彼此纵坐标差也小于 $\delta$。把条带按 $y$ 排序。每个点向上高度 $\delta$、宽 $2\delta$ 的区域，左右各可切成四个边长 $\delta/2$ 的格子。同侧同格若有两点，距离至多 $\delta/\sqrt2$，与侧内下界矛盾。故连同自己最多 8 点，只需查后 7 个。更新最小距离及实际点对。
4. 令 $n=2^m$。深度 $i$ 的总成本为 $\Theta(n(m-i))$，合计 $\Theta(n(2+3+\cdots+m))=\Theta(nm^2)$，叶子仅线性。依次执行递归和释放临时数组，额外空间 $O(n)$。

**课件答案** $\Theta(n\log^2 n)$。**AI 补充** 若预排序两份列表并按横坐标排名稳定分配纵坐标表，每层只需线性工作，总时间 $\Theta(n\log n)$。

## L9 Q2 | Longest increasing subsequence · 最长递增子序列 | 9 | 10–14
(2) longest increasing subsequence

A sequence of numbers $a_1,a_2,\ldots,a_n$. E.g., 5, 2, 8, 6, 3, 6, 9, 7.

A subsequence: a subset of these numbers taken in order, $a_{i_1},a_{i_2},\ldots,a_{i_j}$, where $1\le i_1<i_2<\cdots<i_j\le n$.

An increasing subsequence: a subsequence in which the numbers are strictly increasing.

How to find the longest increasing subsequence?

Can we use dynamic programming?

- How to identify the optimal substructure property?
- How to identify the overlapping subproblem property?

Run this algorithm on the example 1, 3, 2, 4, 6, 5, 6. What's $\{L(j):j=1,\ldots,8\}$?

How to derive the exact solution?

### Solution
**思路 · LIS** 把最后位置固定，才能判断能否往后接另一个数。位置 $i$ 可连向 $j$ 当且仅当 $i<j$ 且 $a_i<a_j$。

1. 设 $L(j)$ 为以 $j$ 结尾的最优长度。删除最后一项后，前缀必须是以某个合法前驱 $i$ 结尾的最优解，否则可换成更长的。多个终点可能查询同一前驱，例如第一组的 9 和 7 都能接在第二个 6 后面。
2. 令 $L(j)=1+\max_{i<j,\ a_i<a_j}L(i)$，无前驱时为 1。逐个增加 $j$，枚举所有 $i<j$，更新时保存前驱。每个候选都可接上当前项，故转移可达。最后从最大值的位置按前驱回溯再反转。时间 $\Theta(n^2)$、空间 $O(n)$。
3. 第一组 $L=(1,1,2,2,2,3,4,4)$，例如 2, 3, 6, 9。第二组前四项长度依次为 1, 2, 2, 3。第五个数 6 和第六个数 5 均可接 4，长度均为 4。最后一个 6 可接 5，得到 5。
4. **Correction** 第 13 页只列了七个数，不能给出这组数据的 $L(8)$。

**答案** 第二组 $L=(1,2,2,3,4,4,5)$。一条 LIS 为 1, 3, 4, 5, 6，长度 5。

## L9 Q3 | Coin changing problem · 最少硬币 | 9 | 15–18
(3) Coin changing problem

Input: $n$ dollars and unlimited coins with value $v_i\in\{1,5,10,50\}$

Output: the minimum number of coins with total value $n$

How to solve this problem efficiently?

Cashier’s algorithm: at each iteration, add the coin with the largest value no more than the current total.

Does this algorithm return the OPT?

### Solution
**思路 · Greedy-choice property** 先说明拿走一枚币后剩余部分仍最优，再证明每一步都能拿最大币。

1. 定义 $C(i)$ 为支付 $i$ 的最小枚数。若最优方案拿走面值 $v$ 的一枚后还能改进，补回它就能改进原方案，矛盾。因此 $C(0)=0$，$C(i)=\min_{v\le i}(1+C(i-v))$。
2. 最优解最多有 4 枚 1、1 枚 5、4 枚 10，否则可把 5 枚 1 换为 1 枚 5、2 枚 5 换为 1 枚 10、5 枚 10 换为 1 枚 50。
3. $i\ge50$ 却不用 50 时至多支付 49；$10\le i<50$ 不用 10 时至多 9；$5\le i<10$ 不用 5 时至多 4。更小时只能用 1。每次取最大可用币后，由最优子结构对更小金额重复。
4. 依次对 50, 10, 5, 1 做整除，将商累加，用余数继续。固定四种面值且算术为单位成本时，求枚数耗时、额外空间均为 $O(1)$。

**答案** Yes. The cashier’s algorithm is optimal for these denominations.
