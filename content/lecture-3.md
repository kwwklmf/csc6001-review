# 分治法与最大子数组 | Divide-and-Conquer
## Method | Divide, conquer and combine | 如何设计分治算法 | 2–4
Divide the instance into smaller instances of the same problem, solve them recursively with direct base cases, and combine their solutions into a solution of the original instance.

先问怎样拼回答案。例如左右已排好序，合并时只需比较两端最小元素。若要求最大连续区间，左右最优值还不够，必须另算跨界候选。独立子问题容易并行，足够小的块也可能改善缓存访问。

### Proof
Use induction on problem size. Directly verify each base instance. For a larger instance all recursive calls terminate on strictly smaller sizes and return correct results by induction. If the combine rule produces a feasible answer and no possible solution is better than its candidates, the returned answer is optimal. For decision or sorting problems replace optimality by the required output property.

## Definition | Sorting and stability | 排序、稳定性与代价 | 5
Sorting rearranges the input into a nondecreasing permutation. A stable sort preserves the relative order of equal keys. The array $[4,2,3,6,9,5]$ becomes $[2,3,4,5,6,9]$.

下面按常见实现整理原表。辅助空间不含输入，若需要输出缓冲区则计入。

- **Bubble / Insertion sort** 稳定，有序时可为 $\Theta(n)$（冒泡需提前退出），均匀随机排列的平均及最坏为 $\Theta(n^2)$，额外 $O(1)$。
- **Selection sort** 常规交换版不稳定，额外 $O(1)$。**Correction** 课件最佳列写成 $O(n)$，逐轮扫描的标准实现始终做 $n(n-1)/2$ 次比较。
- **MergeSort / HeapSort** 标准归并稳定且用线性缓冲区，原地堆排序一般不稳定。两者最坏均为 $O(n\log n)$。
- **QuickSort** 通常不稳定。均衡划分或随机主元的期望时间为 $O(n\log n)$，最坏 $\Theta(n^2)$。递归较小一边、循环处理较大一边可将栈控制在 $O(\log n)$，直接递归最坏可达 $O(n)$。
- **ShellSort** 一般不稳定，常见实现原地。课件平均列 $O(n^{1.3})$ 依赖增量选择及输入模型，不是通用定理。
- **CountingSort** 键域大小 $k$，时间 $O(n+k)$。稳定版用 $O(k)$ 计数和 $O(n)$ 输出。**BucketSort** 均匀独立分布且 $k=\Theta(n)$ 时，桶内插入排序期望 $O(n+k)$，全进同桶可达平方阶。稳定分配与桶内稳定排序可保持稳定。
- **RadixSort** 对 $k$ 位、固定基数的键，从低位到高位做稳定计数排序，时间 $O(nk)$，空间 $O(n)$。

### Proof
Bubble and insertion sort move an element across adjacent inverted pairs. A reverse ordering has $n(n-1)/2$ such pairs and a random permutation has half as many in expectation, since either order of a pair is equally likely. A sorted input requires one pass with no moves. Selection sort scans $n-1,n-2,\ldots,1$ remaining alternatives regardless of order.

Merge sort has logarithmically many levels of linear work. A heap uses at most logarithmic work per insertion or extraction because its height is at most $\lfloor\log_2 n\rfloor$. Quicksort with successive extreme pivots scans lists of lengths $n,n-1,\ldots,2$. With distinct ranks and random pivots, ranks $i<j$ are compared only when the first pivot among $i,\ldots,j$ is an endpoint. This has probability $2/(j-i+1)$, so the expected count is bounded by $2n\sum_{k=1}^n 1/k=O(n\log n)$ by grouping powers of two. Recursing only on the smaller side halves the active size at each push.

Counting sort scans the input and key range a constant number of times. Radix sort repeats it once per digit, preserving previously sorted less significant digits by stability. For bucket counts $m_i$, insertion work is bounded by a constant times $\sum m_i^2=n+2\sum\binom{m_i}{2}$. Each pair lands together with probability $1/k$, giving expectation $n+n(n-1)/k=O(n)$ when $k=\Theta(n)$.

## Algorithm | MergeSort and Merge | 归并排序与双指针 | 6–13
For $A[p..r]$, recursively sort the two halves and merge them by repeatedly taking the smaller front element. Taking from the left on ties preserves stability. Standard merge sort takes $\Theta(n\log n)$ time and $\Theta(n)$ auxiliary space.

```text
MergeSort(A,p,r)
    if p ≥ r return
    q ← floor((p+r)/2)
    MergeSort(A,p,q)
    MergeSort(A,q+1,r)
    i ← p, j ← q+1
    for k = p to r
        if j > r or (i ≤ q and A[i] ≤ A[j])
            B[k] ← A[i]
            i ← i+1
        else
            B[k] ← A[j]
            j ← j+1
    copy B[p..r] to A[p..r]
```

第 7 页输入为 24, 13, 26, 1, 2, 27, 38, 15。最后一层把 1, 13, 24, 26 与 2, 15, 27, 38 合并，按顺序取 1, 2, 13, 15, 24, 26, 27, 38。指针只前进，每个元素写入、复制各一次。

### Proof
A subarray of length at most one is sorted. By induction both halves are sorted permutations. Before each merge iteration the output prefix contains exactly the smallest consumed elements in stable order. The least unconsumed element must be at one of the two fronts. Choosing the left one on ties maintains the invariant and preserves relative order across halves. After all positions are filled, the result is a stable sorted permutation.

Merging $n$ elements costs $\Theta(n)$ including the copy. Halving gives $\lfloor\log_2 n\rfloor$ full levels with total size $n$ and at most one additional level. This gives $\Theta(n\log n)$ work. One shared array uses $n$ entries and the active recursion stack uses $O(\log n)$.

## Problem | Maximum subarray and stock profit | 股票收益如何转成连续子数组 | 14–16
Given $n\ge1$ integers, find $1\le i\le j\le n$ maximizing $\sum_{k=i}^j A[k]$. For prices $P[0..n]$ and exactly one buy followed by one sale, set $A[k]=P[k]-P[k-1]$.

第 14 页价格为 100, 113, 110, 85, 105, 102, 86, 63, 81, 101, 94, 106, 101, 79, 94, 90, 97。第 7 天以 63 买，第 11 天以 106 卖，收益 43。若先固定最高价 113，只能赚 13。反过来先固定最低价也可能错，如 3, 9, 1, 2。

**边界** 全负时必须选最大的单个数。允许空区间或允许不交易时，才把答案与 0 取最大。

### Proof
For a buy at $i-1$ and sale at $j$, summing consecutive changes cancels every interior price and leaves $P[j]-P[i-1]$. Every permitted transaction gives exactly one nonempty interval and conversely. Thus their optima coincide. For the slide data, successive running minimum prices before a sale are 100 through day 3, 85 through day 7, and 63 thereafter. The best gains in the three ranges are 13, 20 and 43 respectively.

## MaxSubarray-1 / MaxSubarray-2 | Brute force and prefix sums | 枚举与前缀和 | 17
Recomputing each interval sum from scratch takes $\Theta(n^3)$ time. With $R[0]=0$ and $R[i]=R[i-1]+A[i]$, each sum equals $R[j]-R[i-1]$, reducing the time to $\Theta(n^2)$.

```text
R[0] ← 0
for i = 1 to n
    R[i] ← R[i−1]+A[i]
best ← −∞
for i = 1 to n
    for j = i to n
        best ← max(best, R[j]−R[i−1])
return best
```

**Correction** 第 17 页第二个算法内层从 $i+1$ 开始会漏掉单元素区间，应从 $i$ 开始。保存所有区间和要 $O(n^2)$ 空间，只保留前缀和与最大值用 $O(n)$，每个起点重新滚动累加则用 $O(1)$。

### Proof
Subtracting two prefix sums cancels positions before $i$. The loops enumerate every nonempty interval exactly once, so the maximum is correct. There are $n(n+1)/2$ intervals. Direct summation uses $\sum_{\ell=1}^n \ell(n-\ell+1)$ operations up to a constant factor. It is at most cubic and at least cubic in order because a linear number of lengths between $n/4$ and $n/2$ each have linearly many intervals of linear length. Prefix sums make each evaluation constant time.

## Algorithm | MaxCrossSubarray and MaxSubarray | 跨中点的最大区间 | 18–24
For $i\le k<j$, a nonempty maximum subarray of $A[i..j]$ lies entirely on one side or crosses the split. The maximum crossing sum is the maximum nonempty suffix sum of $A[i..k]$ plus the maximum nonempty prefix sum of $A[k+1..j]$.

```text
MaxSubarray(i,j)
    if i = j return (i,j,A[i])
    k ← floor((i+j)/2)
    L ← MaxSubarray(i,k)
    R ← MaxSubarray(k+1,j)
    left ← −∞, right ← −∞, s ← 0
    for p = k down to i
        s ← s+A[p]
        if s > left then (left,x) ← (s,p)
    s ← 0
    for q = k+1 to j
        s ← s+A[q]
        if s > right then (right,y) ← (s,q)
    return greatest-sum triple among
           L, R, (x,y,left+right)
```

跨界时，左半必须吃到末尾，右半必须从开头开始。比如 $[3,-1\mid 5,-8]$，左半最佳子数组是 3，但可跨界的最佳后缀只有 $3-1=2$，跨界和为 7。时间 $\Theta(n\log n)$，用索引递归时额外栈空间 $\Theta(\log n)$。

### Proof
The singleton base is exact. Assume smaller intervals are solved correctly. Each candidate wholly on one side is covered by the corresponding recursive optimum. A crossing interval has endpoints $x\le k<y$. The two scans examine every possible left suffix and right prefix. The choices of $x$ and $y$ are independent, so combining the best of each attains the largest feasible crossing sum. The greatest of the three candidates is therefore optimal. Each level scans all its active elements once, and there are logarithmically many levels with linear work. Each active call stores only a constant number of indices and sums.

## Theorem | Two equal halves with linear overhead | 线性合并的归纳上界 | 25
If $T(1)=O(1)$ and $T(n)\le2T(n/2)+O(n)$ for powers of two $n\ge2$, then $T(n)=O(n\log n)$.

归纳假设保留 $an$，这样 $n=1$ 时右边仍能盖住正的基础成本。这里仅给上界，若还知道每层有线性下界才能断言紧界。

### Proof open
Choose $a\ge T(1)$ and $b>0$ bounding the linear overhead by $bn$ for all nonbase sizes, enlarging $b$ for finitely many exceptions. We prove $T(n)\le bn\log_2 n+an$. At $n=1$ the right side equals $a$. Assuming the claim for $n/2$ gives $T(n)\le 2[b(n/2)(\log_2 n-1)+a(n/2)]+bn=bn\log_2 n+an$. Induction proves the claim and $an\le an\log_2 n$ for $n\ge2$.

## Definition | Recurrence relation | 从代码建立递推式 | 26–28
A recurrence relation is an equality or inequality defining a function in terms of its values on smaller inputs, together with base values. Sum the costs of recursive calls and add the nonrecursive cost once.

乘法四分支为 $4T(n/2)+O(n)$，Karatsuba 理想模型为 $3T(n/2)+O(n)$，归并和跨界法为 $2T(n/2)+O(n)$。注意树高只是嵌套层数，不能单独代表总工作量。

## Theorem | Master theorem, Big-Oh version | 主定理的三种上界 | 29–31
Let $a\ge1$, $b>1$, $d\ge0$ be constants. For a nonnegative cost with bounded constant-size cases and $T(n)\le aT(n/b)+O(n^d)$ above them, the following bounds hold.

- $a=b^d$ gives $O(n^d\log n)$.
- $a<b^d$ gives $O(n^d)$.
- $a>b^d$ gives $O(n^{\log_b a})$.

从 $g(n/2)+c$ 得对数上界，从 $g(n/2)+c_1n$ 得线性上界。四路和三路乘法的 $a$ 分别为 4 和 3，都超过 $2^1$，所以看叶子数。归并恰有 $a=2^1$，多一项对数。

### Proof
Stop at a fixed size threshold. The number of expansions $h$ is $\log_b n+O(1)$. At level $i$ the total local work is bounded by $Cn^d r^i$, with $r=a/b^d$. The leaves contribute $O(a^h)=O(n^{\log_b a})$. If $r=1$, summing $h$ equal terms yields $O(n^d\log n)$. Otherwise multiplying the geometric sum by $1-r$ gives $1-r^h$. For $r<1$ the sum is bounded by $1/(1-r)$ and the leaves cost at most order $n^d$. For $r>1$ the sum is $O(r^h)$ and $n^d r^h=\Theta(a^h)$, as required.
