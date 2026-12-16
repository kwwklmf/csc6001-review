# 最近点对、最长递增子序列与换硬币 | More Examples of Design Paradigms
## (1) Problem | Closest pair of points | 最近点对与一维情形 | 3
Given $n\ge2$ indexed points $p_i=(x_i,y_i)$, return two distinct indices minimizing Euclidean distance $d(p_i,p_j)=\sqrt{(x_i-x_j)^2+(y_i-y_j)^2}$. In one dimension it suffices to compare neighbors after sorting.

暴力枚举每对点，共 $n(n-1)/2$ 次，时间 $\Theta(n^2)$、额外空间 $O(1)$。只需比较大小时可使用平方距离。一维排序后只要做 $n-1$ 次比较。二维按横坐标相邻的点却可能相距极远。

```text
sort coordinates, keeping original indices
best ← first two points
for i = 2 to n
    compare points i−1 and i with best
return best
```

### Proof
For sorted one-dimensional coordinates $x_i\le x_j$ with $i<j$, the distance $x_j-x_i$ equals the sum of nonnegative gaps between them. At least one adjacent gap is no larger. Thus an adjacent pair attains the minimum, even if coordinates coincide. Merge sorting takes $\Theta(n\log n)$ time and $O(n)$ auxiliary space. The scan is linear. In the plane, points $(0,0),(1,100),(2,0)$ have a closest pair that is nonadjacent in horizontal order.

## (1) Algo 1–3 | Strip and seven successors | 跨界点对为什么只查七个 | 4–7
Split by horizontal rank into balanced left and right groups. Let $\delta$ be the smaller within-group minimum distance. If $\delta>0$, any improving cross pair lies in the strip of horizontal distance less than $\delta$ from the split line. In the strip sorted by $y$, comparing each point to its next seven successors suffices.

课件图左右最短距离分别为 10 和 13，故 $\delta=10$。跨界距离 7 会改写答案。Algo 1 将所有左右点配对，需要约 $n^2/4$ 次比较。Algo 2 只看条带，最坏仍可能保留全部点。Algo 3 再用纵坐标限制邻居数量。若 $\delta=0$ 可直接返回已有点对。

### Proof
Both endpoints of a crossing pair at distance below $\delta$ must lie less than $\delta$ horizontally from the separating line, and their vertical gap must be below $\delta$. Fix the earlier point in strip order. It and every intervening point through the later endpoint lie in a rectangle of width $2\delta$ and height $\delta$ starting at its $y$-coordinate.

On each side partition the $\delta$ by $\delta$ half into four squares of side $\delta/2$, assigning boundary points consistently and respecting the side chosen by rank. Two points in a single square on the same side would have distance at most $\delta/\sqrt2<\delta$, contradicting the within-side minimum. Thus there are at most eight points in the rectangle including the first, leaving at most seven successors. This works with equal coordinates by keeping distinct point identities.

## (1) Algorithm | Closest-Pair and the sorting cost | 课件版本的分治递推 | 8–9
The slide implementation spends $\Theta(n\log n)$ local work per size-$n$ call for sorting and division. With $T(n)=\Theta(1)$ for $n\le3$, the recurrence $T(n)=2T(n/2)+\Theta(n\log n)$ gives $\Theta(n\log^2 n)$ total time.

```text
Closest-Pair(P)
    if size(P) ≤ 3 return best pair by enumeration
    sort P by x and split evenly by rank
    let L be a vertical line between the groups
    best ← better of recursively solved halves
    δ ← distance(best)
    if δ = 0 return best
    S ← points at horizontal distance < δ from L
    sort S by y
    for i from 1 to size(S)
        for j from i+1 to min(i+7,size(S))
            update best with S[i],S[j]
    return best and its distance
```

注意每个点只查常数个邻居只说明扫描线性，不能省掉每层的排序成本。深度优先执行并复用排序数组时，额外空间 $O(n)$，栈深 $O(\log n)$。

### Proof
Enumeration is exact on the base cases. Inductively, any better pair than the two recursive answers must cross the split. Its endpoints are both within $\delta$ of the line and within vertical distance $\delta$ of each other. The strip region between their heights fits in two adjacent squares of side $\delta$. Dividing each side's square into four equal smaller squares gives at most one point per cell, since its diagonal is less than the minimum on that side. Thus at most eight points lie between and including the endpoints in strip order, so the scan considers the pair. This proves correctness.

For $n=2^m$, the $2^i$ calls on level $i$ cost $\Theta(n(m-i))$ together. Summing over the internal levels gives $\Theta(n(2+3+\cdots+m))=\Theta(nm^2)$. Constant-cost leaves contribute $O(n)$. Rounding the halves changes sizes by at most one per level relative to equal division and does not change this order. The live arrays along one recursive path occupy $O(n+n/2+n/4+\cdots)=O(n)$ space.

## (1) Method | Presorting by both coordinates | 改进为线性合并 | 8–9
**AI 补充** Presorting once by both coordinates and maintaining the two orders reduces the time to $\Theta(n\log n)$ and uses $O(n)$ auxiliary space.

把点按横坐标排好，记录唯一排名。再按纵坐标排一份。分割时按排名把纵向表稳定分到两边，合并时直接过滤已有纵向表即可。重复横坐标按点的身份分组，不能只用严格小于中线来分。

```text
X,Y ← points sorted by x and by y
record rank of each point in X
at each recursive split
    split X by median rank
    stably partition Y by the same ranks
    recurse on each pair of lists
    δ ← smaller recursive distance
    filter Y into the strip without sorting
    test next seven points per entry
    return best pair found
```

### Proof
Stable filtering preserves vertical order and selects exactly the points of each rank block. Any improving cross pair differs by less than $\delta$ in each coordinate. Between its two endpoints in vertical strip order there are at most eight points including the endpoints. Indeed each side has a $\delta$-square covering this height range, and its four half-size cells each contain at most one point because same-side distances are at least $\delta$. Thus filtering and testing seven successors finds every improvement. With direct enumeration at sizes up to three and immediate return for distance zero, induction yields the true minimum. Each split, filter and scan is linear. Logarithmically many levels each process at most $n$ points, and initial comparison sorting by merge sort costs $\Theta(n\log n)$. Sequential recursive calls with reusable buffers occupy a geometric sum of linear storage.

## (2) Definition | Longest increasing subsequence (LIS) | 严格递增子序列与有向无环图 | 10–12
An increasing subsequence has indices $i_1<\cdots<i_k$ and values $a_{i_1}<\cdots<a_{i_k}$. The longest such subsequence corresponds to a longest path counted in **vertices** in the graph with one vertex per index and edge $i\to j$ iff $i<j$ and $a_i<a_j$.

课件例子 5, 2, 8, 6, 3, 6, 9, 7 中，两个 6 是不同位置，应画两个点。两条最优序列 2, 3, 6, 7 和 2, 3, 6, 9 共用以第二个 6 为结尾的子问题，体现了重叠。

### Proof
Every edge increases the index, so a directed cycle is impossible. Along any directed path both indices and values strictly increase, giving a valid subsequence. Conversely consecutive terms of every strictly increasing subsequence satisfy both edge conditions. The correspondence preserves the number of selected elements when path length counts vertices.

## (2) Algorithm | LIS ending at an index | 以某个位置结尾的动态规划 | 12–14
Let $L(j)$ be the longest strictly increasing subsequence length **ending at** $j$. Then $L(j)=1+\max\{L(i):i<j,\ a_i<a_j\}$ with empty maximum 0. The answer is $\max_j L(j)$ for nonempty input and 0 for empty input.

```text
for j = 1 to n
    L[j] ← 1, parent[j] ← none
    for i = 1 to j−1
        if a[i] < a[j] and L[i]+1 > L[j]
            L[j] ← L[i]+1
            parent[j] ← i
if n = 0 return empty
j ← index maximizing L[j]
while j exists
    append a[j] to output
    j ← parent[j]
return reversed output
```

前一例 $L=(1,1,2,2,2,3,4,4)$。第 13 页另一组 1, 3, 2, 4, 6, 5, 6 得 $L=(1,2,2,3,4,4,5)$。**Correction** 原问写 $j=1,\ldots,8$，实际只有七个数。时间 $\Theta(n^2)$，按需比较即可用 $O(n)$ 空间，显式建图最坏要 $O(n^2)$。

### Proof
Every singleton is feasible. A longer subsequence ending at $j$ has an immediate predecessor $i<j$ with $a_i<a_j$. Its prefix cannot exceed $L(i)$, and a longest such prefix can always be extended by $a_j$. Thus the recurrence is both an upper bound and attainable. Increasing $j$ makes every dependency available, proving correctness by induction. Every nonempty optimum ends somewhere, so the maximum over all $j$ is required. Each parent decreases the index and the stored length by one, yielding an optimal sequence in reverse. The loops check $n(n-1)/2$ pairs and recovery needs at most $n$ steps.

## (3) Steps 1–2 | Coin changing and optimal substructure | 最少硬币的通用递推 | 15–17
With unlimited copies of positive integer denominations $v_1,\ldots,v_k$, let $C(i)$ denote the minimum number of coins totaling exactly $i$. Set $C(0)=0$ and $C(i)=\min_{j:v_j\le i}(1+C(i-v_j))$, using $+\infty$ for unreachable amounts.

这里假设币值和金额都是非负整数，币值严格为正。先固定最后一枚，枚举其面值即可。若找不到合法来源就保留无穷大。通用算法用 $O(kn)$ 时间、$O(n+1)$ 额外空间。

```text
C[0] ← 0
for i = 1 to n
    C[i] ← ∞
    for v in denominations
        if v ≤ i
            C[i] ← min(C[i],1+C[i−v])
return C[n]
```

### Proof open
A zero total needs zero coins. Removing any selected coin of value $v$ from an optimal payment of $i$ leaves a payment of $i-v$. A better remainder would improve the original payment when the removed coin is restored, a contradiction. Conversely any finite candidate pays exactly $i$ after adding its coin. This proves the recurrence by induction on the amount. Each state tests at most $k$ denominations.

## (3) Step 3 | Cashier’s algorithm | 最大面值优先的完整证明 | 15–18
For denominations $\{1,5,10,50\}$ and unlimited copies, repeatedly selecting the largest coin not exceeding the remaining nonnegative integer amount minimizes the coin count. This need not hold for arbitrary denominations.

```text
count ← 0
for v in (50,10,5,1)
    count ← count + floor(n/v)
    n ← n mod v
return count
```

课件证明 $10\le i<50$ 的一段。其余情形都问同一个问题，如果不用最大可用面值，最优解的小币最多能付多少？例如 68 得 $50+10+5+1+1+1$。若换成 $\{1,3,4\}$，金额 6 的贪心解 $4+1+1$ 比 $3+3$ 多一枚。

### Proof open
An optimum has at most four ones, one five and four tens, since five ones, two fives or five tens can each be replaced by one larger coin. If $i\ge50$ and no fifty is used, these smaller coins total at most $4+5+40=49$. For $10\le i<50$, omitting a ten leaves at most $4+5=9$. For $5\le i<10$, omitting a five leaves at most 4. Below 5 only ones fit. Thus every positive remainder admits the greedy choice in an optimum. Removing it leaves an optimal payment of the residual amount, since otherwise a cheaper remainder would improve the original. Induction from amount zero proves optimality. Four quotient-remainder operations use constant time and space in the unit-cost model. Listing coins individually instead takes time proportional to the output count.
