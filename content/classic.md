## 01A | Alternating running times　·　10 marks | 2 | 2
An algorithm takes $f(n)=n$ steps for odd $n$ and $f(n)=n^2$ steps for even $n$.

**(a) [4 marks]** For positive functions, define $f(n)=O(g(n))$ and $f(n)=\Omega(g(n))$ using constants and quantifiers.

**(b) [6 marks]** For each $g(n)$ in $n,n^{3/2},n^2$, decide whether $f=O(g)$ and whether $f=\Omega(g)$. Justify all six decisions. Which of these functions, if any, gives a $\Theta$ bound?

### Solution
**怎么想到** 分别观察奇数和偶数上的 $f/g$。只要有一列任意大的输入违反某个界，就能否定它。

**(a) 4 分** $O$ 要求存在常数 $c>0,n_0>0$，对每个 $n\ge n_0$ 都有 $f(n)\le c g(n)$。$\Omega$ 要求存在常数 $c>0,n_0>0$，对每个 $n\ge n_0$ 都有 $f(n)\ge c g(n)$。两次选的常数可以不同。

**(b) 6 分** 按奇、偶两列计算比值，每行两个判断各 1 分。

| $g$ | 奇数时 $f/g$ | 偶数时 $f/g$ | $O$ | $\Omega$ |
|:---|:---:|:---:|:---:|:---:|
| $n$ | $1$ | $n$ | 否 | 是 |
| $n^{3/2}$ | $1/\sqrt n$ | $\sqrt n$ | 否 | 否 |
| $n^2$ | $1/n$ | $1$ | 是 | 否 |

第一行比值始终至少为 1，第三行始终至多为 1。某一列无界就找不到统一的常数上界，某一列趋于零就找不到统一的正常数下界。没有一行同时满足两者，故三个候选都不能给出 $\Theta$ 界。

## 01B | Changing one update　·　10 marks | 2 | 2
Let $n=2^h$ for a positive integer $h$. Count calls to Tick, which takes constant time.

    for i = 1 to n:
        j = i
        while j <= n:
            Tick()
            j = j + i

**(a) [5 marks]** Give the exact number of calls for $n=8$. Write a sum for general $n$ and derive a tight asymptotic bound.

**(b) [5 marks]** Replace the last line by $j=2j$. Find the exact number of calls for general $n$ and its tight asymptotic order.

### Solution
**怎么想到** 第一版固定 $i$ 数倍数。第二版可以反过来问，有多少个起点能执行到内层的第 $k+1$ 次？

**(a) 5 分** 固定 $i$ 后，访问 $i,2i,3i,\ldots$。当 $n=8$，次数是 $8+4+2+2+1+1+1+1=20$。一般有
$$
C(n)=\sum_{i=1}^{n}\lfloor n/i\rfloor,\qquad
\tfrac n2 H_n\le C(n)\le nH_n.
$$
这里 $x\ge1$ 时有 $\lfloor x\rfloor\ge x/2$。调和和 $H_n=\sum_{i=1}^n 1/i$ 按 $[2^k,2^{k+1})$ 分组，每个完整组之和介于 $1/2$ 和 $1$，故 $C(n)=\Theta(n\log n)$。

**(b) 5 分** 第 $k+1$ 次访问的值是 $2^k i$，只有 $i\le n/2^k$ 的起点能执行这一次。因 $n$ 是 $2$ 的幂，逐轮计数得
$$
\sum_{k=0}^{h} n/2^k=n+n/2+\cdots+1=2n-1=\Theta(n).
$$
例如 $n=8$ 时只执行 $15$ 次。用最长内层循环乘以 $n$ 会高估总量。

**这一组的关键** 渐近界要对所有充分大的输入成立。循环求和时，也必须把所有轮次的成本算进去。

**讲义与练习** L2 pp. 3–7, 9, 14–15, 20, 22, 29–30

## 02A | Equal-size recurrences and multiplication　·　11 marks | 4 | 3
**Master Theorem.** For $T(n)=aT(n/b)+\Theta(n^d)$ with $a\ge1$, $b>1$, $d\ge0$ and constant positive base cost, put $p=\log_b a$. The result is $\Theta(n^d)$ if $d>p$, $\Theta(n^d\log n)$ if $d=p$, and $\Theta(n^p)$ if $d<p$.

Let $n$ be a power of three. Each recurrence has base value 1 at $n=1$.

**(a) [6 marks]** Give tight bounds for the following recurrences. Identify the relevant Master Theorem case each time.
$$
A(n)=3A(n/3)+n^2,\quad B(n)=3B(n/3)+n,\quad C(n)=9C(n/3)+n.
$$

**(b) [2 marks]** Which recurrences have the same asymptotic order? In each, where is most of the work done?

**(c) [3 marks]** A different algorithm multiplies $aH+b$ by $cH+d$, with $H=10^{n/2}$. Recover $ad+bc$ using $ac$, $bd$ and $(a+b)(c+d)$. Assuming three half-size recursive products and linear extra work, give the tight running time.

### Solution
**怎么想到** 算出从一个内部层到下一层的总成本倍数，就知道哪一层主导。

**(a) 6 分** 对 $aT(n/b)+n^d$，每层工作是上一层的 $a/b^d$ 倍。$A$ 的比值为 $1/3$，几何递减，得 $\Theta(n^2)$。$B$ 的比值为 $1$，每层花 $n$，得 $\Theta(n\log n)$。$C$ 的比值为 $3$，几何递增，得 $\Theta(n^{\log_3 9})=\Theta(n^2)$。

**(b) 2 分** $A,C$ 同阶。$A$ 的根节点已经要花 $n^2$，而 $C$ 单是叶子就有 $9^{\log_3 n}=n^2$ 个。

**(c) 3 分** 由分配律，$ad+bc=(a+b)(c+d)-ac-bd$。于是 $T(n)=3T(n/2)+\Theta(n)$，得 $\Theta(n^{\log_2 3})$。与前面的 $3T(n/3)$ 相比，子问题的个数没变，规模却变了。

## 02B | A split into unequal parts　·　9 marks | 4 | 3
Let $T(x)=1$ for $0<x\le1$. For real $x>1$, let $T(x)=T(x/4)+T(3x/4)+x$.

**(a) [4 marks]** Starting at $n>1$, find the depths of the shallowest and deepest leaves. The root is at depth zero.

**(b) [5 marks]** Prove a tight bound on $T(n)$ using the recursion tree. Account for leaf costs.

### Solution
**怎么想到** 最快缩小的分支决定有多少层一定完整，最慢缩小的分支限制总高度。

**(a) 4 分** 一直乘 $1/4$ 最先降至不超过 1，最浅深度为 $l=\lceil\log_4 n\rceil$。一直乘 $3/4$ 最慢，最深深度为 $h=\lceil\log_{4/3}n\rceil$。

**(b) 5 分** 每次拆分都保持规模之和。深度 $0$ 到 $l-1$ 的节点全部是内部节点，每层花 $n$，给出下界 $nl$。后续层有分支停止，故全部内部成本至多 $nh$。所有叶子的规模之和仍是 $n$，每片叶子的父节点规模大于 1，所以叶子的规模大于 $1/4$。叶子少于 $4n$ 个，合计得 $T(n)=\Theta(n\log n)$。

## 02C | A square-root recurrence　·　8 marks | 4 | 3
Let $T(2)=1$ and $T(n)=4T(\sqrt n)+\log_2 n$ for $n=2^{2^h}$ with integer $h\ge1$.

**(a) [4 marks]** Transform the recurrence into one with a constant shrink factor. Give a tight bound in terms of $n$.

**(b) [4 marks]** Find constants $u,v$ such that $T(n)=u(\log_2 n)^2+v\log_2 n$. Prove your formula by induction.

### Solution
**怎么想到** 开平方恰好将指数减半。换元后保留低阶项，观察它如何抵消本层的加法成本。

**(a) 4 分** 令 $m=\log_2 n$，$S(m)=T(2^m)$，得 $S(1)=1$，$S(m)=4S(m/2)+m$。由 $4>2^1$，$S(m)=\Theta(m^2)$，即 $T(n)=\Theta((\log n)^2)$。

**(b) 4 分** 设 $S(m)=um^2+vm$，初值得 $u+v=1$，比较一次项得 $2v+1=v$，故 $u=2,v=-1$。$m=1$ 时成立。假设公式对 $m/2$ 成立，则
$$
S(m)=4\big[2(m/2)^2-m/2\big]+m=2m^2-m.
$$
由归纳法结论对所有允许的 $m$ 成立，代回 $m=\log_2 n$ 即得。

**这一组的关键** 先识别子问题的规模。规模相同可比较每层成本，规模不齐要区分最浅和最深的叶子，开方递归可先换元。

**讲义与练习** L1 pp. 36–38 · L3 pp. 27–31 · L4 pp. 6–15, 27–30 · L25 p. 2

## 03A | Maximum nonempty subarray　·　10 marks | 3 | 4
**Master Theorem.** For $T(n)=aT(n/b)+\Theta(n^d)$ with $a\ge1$, $b>1$, $d\ge0$ and constant positive base cost, put $p=\log_b a$. The result is $\Theta(n^d)$ if $d>p$, $\Theta(n^d\log n)$ if $d=p$, and $\Theta(n^p)$ if $d<p$.

Split the array $[-4,3,-2,5\mid -1,4,-7,2]$ at the bar. A subarray must be nonempty and contiguous.

**(a) [4 marks]** Give the maximum sums for subarrays lying wholly on the left, wholly on the right, and crossing the split. Report the optimal subarray.

**(b) [6 marks]** Give a divide-and-conquer algorithm for a general array. Explain why the crossing case can be solved in linear time, including when all entries are negative. Derive the total running time.

### Solution
**怎么想到** 任何跨界连续段都必须经过分界线两侧紧邻的元素。固定这两个元素后，左右端点可以独立选择。

**(a) 4 分** 左半取 $[3,-2,5]$ 得 $6$，右半取 $[4]$ 得 $4$。从中点向左累加依次得 $5,3,6,2$，向右得 $-1,3,-4,-2$。最优跨界和为 $6+3=9$，故全局最优段为 $[3,-2,5,-1,4]$。

**(b) 6 分** 单元素直接返回自身。否则平分，递归求两半最优值。跨界段恰由左边的非空后缀和右边的非空前缀组成，任取这样两段都能拼成合法解。因此各自取最大值再相加即可。

从中点向两端各扫一次，每步维护累加和及其最大值。两个最大值都从 $-\infty$ 开始，若从零开始会错误地允许空段。返回左、右、跨界三者中的最大值。合并花 $\Theta(n)$，故 $T(n)=2T(n/2)+\Theta(n)=\Theta(n\log n)$，取整不影响阶。

## 03B | Counting strict inversions　·　10 marks | 3 | 4
An inversion is a pair $i<j$ with $A[i]>A[j]$. Consider $A=[7,2,5,2\mid4,2,6,1]$.

**(a) [4 marks]** Count inversions within each half and across the split. Show the contribution of each right-half element to the cross count.

**(b) [6 marks]** Modify merge sort to count inversions in $O(n\log n)$ time. Give pseudocode for the key comparison, explain how ties are handled, and prove that each inversion is counted once.

### Solution
**怎么想到** 归并时如果右首元素严格小于左首元素，它和左表中尚未取出的每一个数都构成逆序。

**(a) 4 分** 左半中 $7$ 贡献 3 对，$5$ 贡献 1 对。右半中 $4,2,6$ 分别贡献 $2,1,1$ 对。对照已排序的左半 $[2,2,5,7]$，右半按原顺序 $4,2,6,1$ 分别贡献 $2,2,1,4$ 对跨界逆序。共 $4+4+9=17$ 对。

**(b) 6 分** 递归返回有序表与逆序数，单元素计零。用从 1 开始的下标归并两个有序表 $L,R$，初始 $i=j=1$，$c$ 为两半内部计数之和。当两表均未耗尽时重复下列操作。

    if L[i] <= R[j]:
        emit L[i]
        i = i + 1
    else:
        c = c + length(L) - i + 1
        emit R[j]
        j = j + 1

相等时先取左项，它不会与剩余右项构成严格逆序。取右项时，已经输出的左项都不大于它，剩余左项都严格大于它，因此加入的数量恰好正确。某一表耗尽后直接接上余项。每对下标只在首次被拆到两侧的节点统计一次。归并线性，递归共 $O(\log n)$ 层，总时间 $O(n\log n)$。

**这一组的关键** 先把答案按左、右、跨界分成互斥的三类。求最大值时压缩候选，求数量时把一批候选一次计入。

**讲义与练习** L3 pp. 6–13, 16–25 · L9 pp. 3–8

## 04A | Longest common subsequence　·　9 marks | 5 | 5
Let $X=\mathtt{ABAC}$ and $Y=\mathtt{AABC}$.

**(a) [4 marks]** Define a dynamic programming state for the longest common subsequence of two strings. Give the boundary conditions and recurrence.

**(b) [5 marks]** Fill the entire table for $X,Y$ with $X$ indexing the rows. Trace back one optimal subsequence. Is it unique?

### Solution
**怎么想到** 看两个前缀的末字符。它们不同时，公共子序列至少要跳过其中一个。

**(a) 4 分** $L[i,j]$ 表示前 $i,j$ 个字符的最长公共子序列长度。第 0 行和第 0 列为 0。若 $X_i=Y_j$，可用两串末尾的字符作为最后一次匹配。前缀最优解能接上它，任何解删去最后一项也只能留下这两个较短前缀的公共子序列，故取 $L[i-1,j-1]+1$。否则取 $\max(L[i-1,j],L[i,j-1])$。

**(b) 5 分** 从右下角开始，匹配 $\mathtt C$ 后到 $(3,3)$。上移到 $(2,3)$ 可再匹配 $\mathtt{B,A}$，逆序读得 $\mathtt{ABC}$。若先左移到 $(3,2)$，可得 $\mathtt{AAC}$，故不唯一。

    -  - A A B C
    -  0 0 0 0 0
    A  0 1 1 1 1
    B  0 1 1 2 2
    A  0 1 2 2 2
    C  0 1 2 2 3

## 04B | Longest common substring　·　8 marks | 5 | 5
Now a match must be contiguous in both strings.

**(a) [4 marks]** For strings of lengths $m$ and $n$, give an $O(mn)$ dynamic programming algorithm for finding a longest common substring. Explain what happens at a mismatch.

**(b) [4 marks]** Apply it to $X=\mathtt{ABAC}$ and $Y=\mathtt{AABC}$. Give the maximum length, an occurrence in each string and the value of your state at the last pair of positions. Is returning only that last value correct?

### Solution
**怎么想到** 连续要求一个匹配段紧贴当前两个末尾，失配时原来的连续段无法延长。

**(a) 4 分** 设 $D[i,j]$ 为在 $i,j$ 同时结束的最长公共后缀长度，边界为零。匹配取 $D[i-1,j-1]+1$，失配只能取 0。逐格记录全表最大值及对应终点，共 $O(mn)$ 时间。

**(b) 4 分** $D[2,3]=2$，对应 $X[1..2]=Y[2..3]=\mathtt{AB}$。两串没有相同的三字符连续段，故最优为 2。$D[4,4]=1$，只有末尾的 $\mathtt C$ 匹配，只返回最后一格会漏解。

## 04C | Strictly alternating subsequences　·　9 marks | 5 | 5
A subsequence may start in either direction. Its consecutive differences must be nonzero and alternate in sign.

**(a) [5 marks]** Design an $O(n^2)$ dynamic programming algorithm to find the maximum possible length. Explain why your recurrence is correct.

**(b) [4 marks]** For $[3,8,8,4,9,2,6]$, give all state values and one optimal subsequence.

### Solution
**怎么想到** 尝试加入当前数时，能否接上取决于前一个数以及上一步的方向。

**(a) 5 分** $U_i,D_i$ 分别表示以 $i$ 结尾、末步上升或下降的最优长度。单项可作两种起点，初值均为 1。按 $i$ 递增枚举 $j<i$，比较后更新。
$$
a_j<a_i:\ U_i\gets\max(U_i,D_j+1),\qquad
a_j>a_i:\ D_i\gets\max(D_i,U_j+1).
$$
相等时跳过。末步上升时前一步只能下降或尚无前一步，反向同理。枚举所有前驱无遗漏，取两列最大值，耗时 $O(n^2)$。

**(b) 4 分** $U=(1,2,2,2,4,1,6)$，$D=(1,1,1,3,1,5,5)$。最优长度为 6，可取 $3,8,4,9,2,6$。

**这一组的关键** 允许跳过字符时，前缀可以继承较小问题的答案。要求在指定位置结束时，必须记录结尾条件，并在所有可能的终点中找最优值。

**讲义与练习** L5 pp. 19–25, 43–48 · L9 pp. 10–14 · L25 p. 3

## 05A | At most one of each item　·　10 marks | 6 | 6
Items $A,B,C$ have (weight, value) pairs $(2,6),(3,5),(4,8)$. Each is available once. The weight limit is 7.

**(a) [5 marks]** Give a dynamic programming recurrence, including base cases, for maximizing value subject to a weight limit $W$. Justify the two choices in your recurrence.

**(b) [5 marks]** Show the table for capacities 0 through 7 after processing each item. Trace back an optimal subset. What is the best value if the weight must equal 7?

### Solution
**怎么想到** 先按最后一件物品是否入选分类。两个分支都要把这件物品从以后的选择中移除。

**(a) 5 分** 令 $F[i,w]$ 为前 $i$ 件中总重量至多 $w$ 的最大价值。允许空选，故 $F[0,w]=F[i,0]=0$。若第 $i$ 件重 $w_i$、值 $v_i$，当 $w_i\le w$ 时有
$$
F[i,w]=\max\{F[i-1,w],\,v_i+F[i-1,w-w_i]\}.
$$
第一项跳过它，第二项取它并从前 $i-1$ 件填剩余容量。若过重只保留第一项。两类穷尽所有选择，各类剩余部分若能改进，整体也能改进。

**(b) 5 分** 按 $A,B,C$ 顺序填表。

    w      0  1  2  3  4  5  6  7
    A      0  0  6  6  6  6  6  6
    A,B    0  0  6  6  6 11 11 11
    A,B,C  0  0  6  6  8 11 14 14

$14>11$，故取 $C$，余量 3。此时跳过 $B$ 仍可得 6，最后取 $A$。总重 6，价值 14。恰好重 7 时只可选 $B,C$，价值为 13。

## 05B | Unlimited copies and exact weight　·　10 marks | 6 | 6
There are unlimited copies of each item type. Weights and the target $W$ are positive integers. The total weight must equal $W$.

**(a) [6 marks]** Give a one-dimensional dynamic programming algorithm with $O(nW)$ time and $O(W)$ space for $n$ types. Explain how to detect infeasibility and why the same type may be reused.

**(b) [4 marks]** For types $A,B,C$ with (weight, value) pairs $(2,6),(3,5),(4,8)$ and $W=7$, show every entry and one optimal selection. What would go wrong if every entry started at zero?

### Solution
**怎么想到** 选择最后装入的一件，考察拿走它以后是否能恰好凑出剩余重量。

**(a) 6 分** $D[w]$ 表示恰好重 $w$ 的最大价值。只让 $D[0]=0$，其他位置初设为 $-\infty$。按 $w=1,\ldots,W$ 递增，枚举所有 $w_i\le w$ 且 $D[w-w_i]$ 可达的类型，更新
$$
D[w]\gets\max\{D[w],\,D[w-w_i]+v_i\}.
$$
剩余重量严格更小，已经算好，且仍可用所有类型。每个可行解都有最后一件。若 $D[W]=-\infty$ 则无解。每格查 $n$ 种物品，时间 $O(nW)$，空间 $O(W)$。

**(b) 4 分** 依次为 $(0,-\infty,6,5,12,11,18,17)$，取两个 $A$ 和一个 $B$。若全置零，重量 1 会被误当成可达，于是可能把三个 $A$ 和这份虚构的重量 1 拼成价值 18 的假解。

**这一组的关键** “恰好装满”改变哪些初态可达，“每件限用一次”改变取走一件后还能从哪些物品里选。两个条件要分别处理。

**讲义与练习** L5 pp. 6–10 · L6 pp. 7–11, 18–26, 29–30

## 06A | Selecting compatible activities　·　10 marks | 7 | 7
Each activity occupies a half-open interval $[s_i,f_i)$ with $s_i<f_i$. Select as many pairwise nonoverlapping activities as possible.

**(a) [4 marks]** Give an optimal selection from the following activities and state the greedy rule you use.
$$
[0,4),\ [1,2),\ [2,5),\ [3,6),\ [5,7),\ [6,10),\ [7,9).
$$

**(b) [6 marks]** Prove your rule correct for all inputs by an exchange argument. State its running time on unsorted input.

### Solution
**怎么想到** 任选一份最优日程，尝试只换掉第一项，检查第二项是否仍然来得及开始。

**(a) 4 分** 按结束时刻升序扫描，遇到开始时刻不早于上一个已选活动结束时刻的活动就选。可取 $[1,2),[2,5),[5,7),[7,9)$，共 4 项。半开区间允许端点相接。

**(b) 6 分** 若剩余活动非空，设可选活动中最早结束者为 $g$，取一份最优安排，其首项为 $a$。因 $f_g\le f_a$，后续活动原本都在 $f_a$ 时或之后开始，也就都能接在 $g$ 后面。若已有选好的活动，$g$ 本来就与它们相容。把 $a$ 换成 $g$ 后数量不变，仍然最优。

固定 $g$ 后，剩余安排必须在所有 $s_i\ge f_g$ 的活动中最优，否则可替换得到更多活动。对剩余问题重复以上论证，直至无活动可选，即证贪心最优。排序 $O(n\log n)$，扫描 $O(n)$。

## 06B | Ordering records on a tape　·　10 marks | 7 | 7
A tape contains one copy of each of $n$ records. Each request starts at the beginning and reads up to and including the requested record. Record $i$ has length $p_i>0$ and receives $w_i>0$ requests. Minimize the total length read over all requests.

**(a) [4 marks]** For $A,B,C$ with $(p_i,w_i)=(6,12),(2,8),(1,3)$ respectively, compare shortest-first and most-requested-first. Give an order better than both and compute its total cost.

**(b) [6 marks]** Derive an optimal ordering rule by comparing two adjacent records. Prove global optimality and state the running time.

### Solution
**怎么想到** 每项记录的终点就是一次读取的成本。交换相邻两项后，只有这两项的终点会改变。

**(a) 4 分** 每项的终点位置乘以请求次数，再对三项求和。最短优先 $C,B,A$ 花 $3+24+108=135$。请求最多优先 $A,B,C$ 花 $72+64+27=163$。排成 $B,C,A$ 花 $16+9+108=133$。

**(b) 6 分** 设前面记录总长为 $t$。先 $i$ 后 $j$ 的局部成本为 $K_{ij}=w_i(t+p_i)+w_j(t+p_i+p_j)$。交换后其他项的终点不变，故总成本差为
$$
K_{ij}-K_{ji}=w_jp_i-w_ip_j.
$$
这个差非正恰好等价于 $w_i/p_i\ge w_j/p_j$。因此按单位长度的请求次数降序排列。任一最优排列都能通过相邻逆序交换变成该顺序，每步都不增加成本。比值相同任意排序不影响结果。总时间 $O(n\log n)$。

**这一组的关键** 当目标是活动数量时，交换必须保住后续的可行性。当目标是带权总成本时，交换还要比较目标值的增减。

**讲义与练习** L7 pp. 11–21, 23–33

## 07A | An optimal binary prefix code　·　10 marks | 8 | 8
A file contains symbols $A,B,C,D,E$ with frequencies $2,4,7,10,11$, respectively. Ignore the cost of storing the codebook.

**(a) [5 marks]** Construct a binary Huffman code. Show each merge and give the five codewords.

**(b) [5 marks]** Compute the encoded length and the saving compared with the shortest fixed-length binary code. Explain why a decoder can identify the end of each codeword without separators.

### Solution
**怎么想到** 把每个字符看成一棵只有根的树。每轮合并后，新树要和其余树重新比较频率。

**(a) 5 分** 先合并 $A,B$ 得 $6$，再与 $C$ 合并得 $13$。此时剩余权重为 $10,11,13$，故合并 $D,E$ 得 $21$，最后合并 $13,21$ 得 $34$。每次把较小的树放在左侧，左边记 0，右边记 1，可得
$$
A=000,\quad B=001,\quad C=01,\quad D=10,\quad E=11.
$$

**(b) 5 分** 编码长度为 $3(2+4)+2(7+10+11)=74$ 位，也可用合并权重之和 $6+13+21+34=74$ 核对。五个字符需至少 $\lceil\log_2 5\rceil=3$ 位定长码，共 $34\cdot3=102$ 位，节省 28 位。字符只放在叶子，没有码字是另一码字的前缀。解码时读到叶子即可输出字符并回到根。

## 07B | Must the most frequent symbol get one bit?　·　11 marks | 8 | 8
**(a) [6 marks]** For any alphabet of at least two symbols with positive frequencies, prove that some optimal binary prefix tree has the two least frequent symbols as sibling leaves at maximum depth. Ties may be resolved arbitrarily.

**(b) [5 marks]** For frequencies $(2,4,7,10,11)$ of $A,B,C,D,E$, require the codeword for $E$ to be $0$. Find the minimum possible length under this condition. Must some unconstrained optimum give $E$ a one-bit codeword? You may use Huffman's optimality theorem.

### Solution
**怎么想到** 先在固定树形上比较交换标签的代价。再看强制一个字符占用整条根分支，会让其他字符多付多少位。

**(a) 6 分** 取最优前缀树。若某内部节点只有一个孩子，去掉该节点会缩短下方所有码字，正频率保证总成本严格减少，矛盾。故最深叶子的兄弟也一定是叶子。

设目标低频字符 $a$ 的深度为 $d$，最深位置 $D$ 上是 $x$。交换后成本变化为 $(f_a-f_x)(D-d)\le0$。把最低频的两个字符依次换到选定的最深兄弟位置，第二次避开已固定的位置。若某个目标已在这对位置中，可先保留它。两次都不增成本，因此得到所求最优树。

**(b) 5 分** $E=0$ 后，其他码字必须以 1 开头。每次出现都要付一位，合计 34 位。其余四个字符去掉首位后仍需构成前缀码，最少再用 $6+13+23=42$ 位，故最小总长为 76 位。无约束时只用 74 位。若 $E=1$，左右对调就回到相同限制，因此任何无约束最优码中 $E$ 都不能只用一位。

**这一组的关键** 低频字符可以交换到最深的一对兄弟叶子上。高频字符应尽量靠近根，但占据整棵树的一侧可能让其他字符付出更大的代价。

**讲义与练习** L8 pp. 10–16, 24–32, 34–39

## 08A | Doubling a table　·　10 marks | 11 | 9
An empty array has capacity 1. An append to a full array doubles its capacity and copies all old entries before writing the new one. Each copy or write costs 1.

**(a) [3 marks]** Give the cost of the seventeenth append and the total cost of the first 17 appends.

**(b) [7 marks]** Let $s$ be the size and $c$ the capacity. Use a potential of the form $\Phi=as-c+1$ to prove an amortized cost of at most 3 per append. Justify your choice of $a$.

### Solution
**怎么想到** 满表时要复制 $c$ 个元素，先让扩容前积累的势能足够支付这笔成本。

**(a) 3 分** 第 17 次复制 16 项再写 1 项，花 $17$。共写入 17 项，前后五次扩容复制 $1+2+4+8+16=31$ 项，总成本为 $48$。

**(b) 7 分** 满表时 $\Phi=(a-1)c+1$，要预留约 $c$，可取 $a=2$。初始势能为零，非空时 $s>c/2$，故一直非负。不扩容时摊还成本为 $1+2=3$。若原表已满，扩容并写入后状态为 $(c+1,2c)$，势能从 $c+1$ 降到 $3$。摊还成本为 $(c+1)+3-(c+1)=3$。求和后中间势能抵消，实际总成本为 $3n-\Phi_n\le3n$。

## 08B | Shrinking at half capacity　·　10 marks | 11 | 9
An initially empty array has capacity 1. It doubles when an append finds it full. After a deletion, if the size equals half the capacity, it immediately halves the capacity, never below 1. Each append or deletion costs 1 plus 1 per entry copied in a resize.

**(a) [4 marks]** Start with a full array of capacity $m=2^k$. Append once and delete once. Give the cost and final state.

**(b) [6 marks]** From an empty array, give a sequence of $n$ operations costing $\Theta(n^2)$ for infinitely many $n$. Can any potential prove a constant amortized upper bound for this policy?

### Solution
**怎么想到** 找一小段能回到原状态的操作，再检查它每次回来要花多少钱。

**(a) 4 分** 插入花 $m+1$，状态变为 $(m+1,2m)$。删完剩 $m$ 项，正好半满，复制这 $m$ 项缩容，再花 $m+1$。两步共 $2m+2$，回到 $(m,m)$。

**(b) 6 分** 先插入 $m$ 次达到满表，再重复上述两步 $m$ 轮。令 $n=3m$，仅后段就花 $m(2m+2)=\Omega(n^2)$，而每步最多复制 $n$ 项，故总成本为 $\Theta(n^2)$。任何有效的常数摊还上界都会推出总成本为 $O(n)$，与该序列矛盾。

**这一组的关键** 扩容后留下的空位给下一次复制留出了时间。若一次删除就能触发反向复制，这段时间也就消失了。

**讲义与练习** L11 pp. 8–10, 16–19, 26–28, 31–34

## 09A | Reading a reduction chain　·　10 marks | 12 | 10
Suppose $X\le_p\mathrm{CLIQUE}\le_p Y$, where $\le_p$ denotes polynomial-time many-one reduction, CLIQUE is NP-complete and $Y\in\mathrm{NP}$.

**(a) [4 marks]** Define P and NP. Why is $X$ in NP?

**(b) [6 marks]** Classify $Y$. Would a polynomial-time algorithm for $Y$ imply $\mathrm P=\mathrm{NP}$? Would one for $X$ yield the same conclusion from these facts? Justify both answers.

### Solution
**怎么想到** 把箭头读作“左边的问题可以交给右边的求解器”。

**(a) 4 分** P 是可由确定性算法在多项式时间内判定的问题类。对 NP 中的问题，输入为 YES 当且仅当存在多项式长度的证书，能让确定性多项式时间验证器接受。对 $X$ 先做归约，再用 CLIQUE 的验证器检查变换后图中的候选团。图和证书长度均受原输入长度的多项式约束。

**(b) 6 分** 所有 NP 问题都能经 CLIQUE 归约到 $Y$，故 $Y$ 为 NP-hard，又因它在 NP 中，故为 NP-complete。若 $Y$ 可多项式时间求解，则 $\mathrm{NP}\subseteq\mathrm P$，结合 $\mathrm P\subseteq\mathrm{NP}$ 得两者相等。只知 $X$ 可高效求解则无法推出该结论。例如 $X$ 可恒答 NO，把每个输入都映到一个固定的 CLIQUE 否实例即可。

## 09B | Partition with equal group sizes　·　10 marks | 12 | 10
PARTITION asks if a list of nonnegative binary integers can be split into two groups of equal sum. BALANCED PARTITION additionally requires equal cardinalities. Every position belongs to exactly one group.

**(a) [4 marks]** Reduce PARTITION to BALANCED PARTITION. Illustrate your construction on $[2,3,5]$.

**(b) [6 marks]** Reduce BALANCED PARTITION to PARTITION. Prove both directions and justify polynomial time.

### Solution
**怎么想到** 第一问要补足人数，第二问要让人数差产生原数总和都抵消不了的差额。

**(a) 4 分** 给 $n$ 个数添 $n$ 个零。任意等和划分都能用零补到每组 $n$ 项，反向删去零仍等和。例如 $(2,3,0)$ 与 $(5,0,0)$。只需添加线性个数的零。

**(b) 6 分** 令 $S=\sum_i a_i$，把每项替换为 $a_i+M$，其中 $M=S+1$。原来等人数、等和，变换后自然等和。反过来，若新两组等和但人数不同，则各自增加的总额至少相差 $M$，而原两组和最多相差 $S$，矛盾。故人数相等，抵消相同增量后原和也相等。$M$ 的位数至多比最大输入数的位数多 $O(\log(n+1))$，求和与逐项相加均为多项式时间。

**这一组的关键** 归约要把原问题的每个输入转成新问题的一个输入。算法沿箭头反向借用，困难性沿箭头正向传递。

**讲义与练习** L12 pp. 18–19, 29, 36–38 · L13 pp. 6–17, 33–34 · L14 pp. 11–12

## 10A | From clauses to an independent set　·　10 marks | 14 | 11
Given a simple graph and an integer $k\ge1$, INDEPENDENT SET asks whether it contains at least $k$ pairwise nonadjacent vertices. Take $k\ge1$. Assume 3-CNF-SAT with exactly three literals per clause is NP-complete.

**(a) [3 marks]** Give a polynomial-time verifier for INDEPENDENT SET.

**(b) [7 marks]** Reduce 3-CNF-SAT with $m$ clauses to INDEPENDENT SET. Give your graph and threshold, prove the equivalence, and bound the construction time.

### Solution
**怎么想到** 一个子句需要一个真文字。先保证每个子句至多选一个，再排除相互矛盾的文字。

**(a) 3 分** 证书为 $k$ 个顶点。若 $k>|V|$ 则拒绝，否则检查顶点合法、互异，再查每一对均无边。用邻接矩阵至多查 $O(k^2)$ 对，耗时为多项式。

**(b) 7 分** 每个文字的每次出现各建一点。同一子句的三点两两连边，不同子句中互为否定的文字也连边。设 $k=m$。共 $3m$ 点，检查 $O(m^2)$ 对即可建图。

若公式可满足，每个子句选一个真文字。它们来自不同子句且不会互为否定，故构成大小 $m$ 的独立集。反之，每个三角形至多选一点，选够 $m$ 点就恰好每个子句选一点。所选文字无冲突，可以同时置真，其余变量任取，每个子句都成立。

## 10B | Exactly half the vertices　·　10 marks | 14 | 11
HALF-INDEPENDENT-SET asks whether a graph of even order has an independent set containing exactly half its vertices.

**(a) [2 marks]** Show membership in NP.

**(b) [8 marks]** Prove NP-hardness by reducing from INDEPENDENT SET on $n$ vertices with $1\le k\le n$. Your reduction must work for both $2k\le n$ and $2k>n$.

### Solution
**怎么想到** 画出 $n$ 与 $2k$ 的差距。新增的点可以全部免费选入，也可以设计成几乎不能选。

**(a) 2 分** 核对顶点数为偶数、证书恰含一半的互异合法顶点，逐对查无边，耗时为多项式。

**(b) 8 分** 设 $\alpha$ 是原图最大独立集大小。能选至少一半时，删去多余点就能恰好选一半。

若 $2k\le n$，加 $r=n-2k$ 个孤点。最大独立集大小增为 $\alpha+r$，新图一半为 $(n+r)/2=k+r$，达标当且仅当 $\alpha\ge k$。

若 $2k>n$，加 $2k-n$ 个点，新点之间两两相连，每个新点还连到所有旧点。含新点的独立集只能有一个点，而 $\alpha\ge1$，故最大值仍为 $\alpha$。新图有 $2k$ 点，达标也恰好要求 $\alpha\ge k$。两种构造均至多 $2n$ 点，建图用 $O(n^2)$ 时间，故为 NP-hard，结合 (a) 得 NP-complete。

**这一组的关键** 第一题把“不能同时选”的条件变成边。第二题保留这个条件，只调整要选的点数与总点数之间的比例。

**讲义与练习** L13 pp. 17–19, 33 · L14 pp. 5–6, 12–15, 20–22, 28

## 11A | Bin packing　·　8 marks | 15 | 12
Pack items of sizes in $(0,1]$ in order into unit bins. Use any existing bin that fits, opening a new one only if necessary.

**(a) [3 marks]** Process $0.4,0.4,0.4,0.4,0.6,0.6,0.6,0.6$. Give both the greedy and optimal packings.

**(b) [5 marks]** Prove that on every nonempty input the algorithm uses at most $2\,\mathrm{OPT}-1$ bins, regardless of tie-breaking.

### Solution
**怎么想到** 回到第二个箱子刚打开的那一刻，检查第一个箱子还能否放下这件物品。

**(a) 3 分** 贪心把四个 $0.4$ 两两合放，再给每个 $0.6$ 单开一箱，共 6 箱。最优每箱放 $0.4+0.6$，共 4 箱，正好达到总体积下界。

**(b) 5 分** 任取先后开启的两箱。后一箱的首件当时放不进前箱，故两箱最终负载和大于 1。若共开 $b\ge2$ 箱、总体积为 $W$，把所有箱对相加得 $(b-1)W>\binom b2$。于是 $b<2W\le2\,\mathrm{OPT}$，取整数即得。$b=1$ 时也成立。

## 11B | Vertex cover　·　8 marks | 15 | 12
A vertex cover meets every edge. Repeatedly pick an uncovered edge and add both endpoints to the cover.

**(a) [3 marks]** On the cycle $a-b-c-d-a$, give the output starting with $ab$ and an optimal cover.

**(b) [5 marks]** Prove the tight worst-case approximation ratio for unweighted simple graphs with at least one edge.

### Solution
**怎么想到** 只数每轮主动挑中的那条边，检查它们能否共用一个顶点。

**(a) 3 分** 先取 $a,b$，只剩 $cd$，最终四点全选。最优取 $a,c$，两条不相交边 $ab,cd$ 也说明至少需两点。

**(b) 5 分** 每轮选完，两端的边全被覆盖，故各轮挑中的边互不共享端点。若有 $r$ 轮，任何覆盖至少需 $r$ 个点，算法取了 $2r$ 个点且覆盖所有边。近似比至多 2，(a) 达到 2。

## 11C | Shortcutting a tour　·　8 marks | 15 | 12
Double the edges of a minimum spanning tree, take an Euler tour, and shortcut repeated visits in order of first appearance.

**(a) [4 marks]** Prove a factor of 2 for metric TSP.

**(b) [4 marks]** Drop the triangle inequality. In a complete undirected graph, $ab,bc,cd$ cost 1 each, $ac,bd$ cost 2 each and $ad$ costs $M>3$. Start at $a$. Is any constant factor guaranteed?

### Solution
**怎么想到** 区分“树的代价不大”和“跳过重复顶点不会更贵”各需要什么条件。

**(a) 4 分** 最优回路删一边即为生成树，故最小生成树权重 $w\le\mathrm{OPT}$。双倍树的欧拉回路费用为 $2w$，由三角不等式，跳过重复点不会增费，结果至多 $2\,\mathrm{OPT}$。

**(b) 4 分** 唯一最小生成树为路径 $a-b-c-d$。捷径回路 $a,b,c,d,a$ 花 $3+M$，而 $a,b,d,c,a$ 只花 $6$。比值至少为 $(3+M)/6$，无常数上界。

**这一组的关键** 反例给出近似比的下界，通用证明给出上界。三题中用来估计最优值的量分别是总体积、互不相交的边数、最小生成树权重。

**讲义与练习** L15 pp. 8–13, 18–25 · L17 p. 4 · 2022 期末卷 Q6

## 12A | Random truth assignments　·　10 marks | 16 | 13
A formula consists of $m\ge1$ clauses. Each clause is an OR of three literals on distinct variables. Different clauses may share variables. Assign each variable independently and uniformly at random. Let $X$ count satisfied clauses.

**(a) [5 marks]** Compute $\mathbb E[X]$ and prove that some assignment satisfies at least $7m/8$ clauses. Must clause outcomes be independent?

**(b) [5 marks]** Show that $\Pr(X\ge3m/4)\ge1/2$. If we repeat independently until this target is met, bound the expected number of trials.

### Solution
**怎么想到** 先看一个子句怎样才会失败。要从期望反推成功率，再分别估计成功和失败时最多能满足几个子句。

**(a) 5 分** 令 $I_j$ 表示第 $j$ 个子句是否为真。三个不同变量独立，三个文字全假的概率为 $1/8$，故 $\mathbb E[I_j]=7/8$。由期望线性性，$\mathbb E[X]=\sum_j\mathbb E[I_j]=7m/8$，无需子句之间独立。若所有赋值都低于此数，平均值也会更低，矛盾。

**(b) 5 分** 令 $p=\Pr(X\ge3m/4)$。成功时至多满足 $m$ 个子句，失败时少于 $3m/4$ 个，故

$$
7m/8=\mathbb E[X]\le pm+(1-p)3m/4.
$$

解得 $p\ge1/2$。每次重新独立赋值，首次达标的轮数服从成功率 $p$ 的几何分布，期望为 $1/p\le2$。

## 12B | First visit or final position?　·　10 marks | 16 | 13
A random walk starts at $A$. From $A$ it goes to $B$ with probability $1/4$ and to $C$ otherwise. From $B$ it always goes to $C$, and from $C$ it always goes to $B$.

**(a) [4 marks]** Find the probability of having visited $C$ by step 2 and the probability of being at $C$ at step 2. Find the expected time of the first visit to $C$.

**(b) [6 marks]** For an arbitrary walk with a given start vertex, describe unbiased simulation estimators for both probabilities at time $t$. Can the same $N$ independent walks be used for both? Justify your answer.

### Solution
**怎么想到** 只要走出一条“到过又离开”的路径，就能看清两个事件的差别。

**(a) 4 分** 路径 $A,C,B$ 的概率为 $3/4$，路径 $A,B,C$ 的概率为 $1/4$。两条都在两步内到过 $C$，故到访概率为 1。只有后者第二步在 $C$，故终点概率为 $1/4$。首次到达时间的期望为 $(3/4)\cdot1+(1/4)\cdot2=5/4$。

**(b) 6 分** 每次从指定起点走 $t$ 步。记录 $H_i$ 表示从时刻 0 到 $t$ 是否到过 $C$，再记录 $J_i$ 表示时刻 $t$ 是否在 $C$。返回 $\sum_i H_i/N$ 和 $\sum_i J_i/N$。每个指示变量的期望就是对应事件的概率，所以两项均值分别无偏。可共用同一批轨迹，$H_i$ 与 $J_i$ 的相关性不影响各自的期望。

**这一组的关键** 每个指示变量对应一个具体事件。先写清它在什么条件下等于 1，再用期望线性性相加，即使这些事件相关也成立。

**讲义与练习** L16 pp. 3–5, 15–16 · L17 p. 5

## 13A | What do the moments guarantee?　·　8 marks | 16 | 14
**Provided bounds.** Write $\mu=\mathbb E[X]$ and let $t>0$.

- Markov, $X\ge0$ · $\Pr(X\ge t)\le\mu/t$.
- Chebyshev · $\Pr(|X-\mu|\ge t)\le\mathrm{Var}(X)/t^2$.
- Chernoff, independent Bernoulli sum, $\mu>0$, $0<\varepsilon<1$ · $\Pr(|X-\mu|\ge\varepsilon\mu)\le2e^{-\varepsilon^2\mu/3}$.
- Hoeffding, mean $\bar X$ of $N$ independent $[0,1]$ samples · $\Pr(|\bar X-\mathbb E[\bar X]|\ge t)\le 2e^{-2Nt^2}$.

You may leave answers in ceiling notation. For numerical work, $\ln 40\approx 3.68888$.

A randomized algorithm makes a nonnegative integer number $X$ of comparisons. Its mean is 40.

**(a) [4 marks]** Bound $\Pr(X\ge60)$ using only this information. Show that your bound is attainable by a distribution on two values.

**(b) [4 marks]** Now suppose the standard deviation is 4. Use Chebyshev's inequality to bound the same probability. Would your distribution in (a) still be admissible?

### Solution
**怎么想到** 第一问把比较次数集中在零和阈值上试试。第二问先找阈值离均值多远。

**(a) 4 分** $X\ge0$，可用 Markov 得 $\Pr(X\ge60)\le40/60=2/3$。让 $X$ 以 $2/3$ 的概率取 $60$，以 $1/3$ 的概率取 $0$。均值恰为 $40$，尾概率恰为 $2/3$，说明仅凭这些条件无法改进。

**(b) 4 分** 方差为 $4^2=16$。$X\ge60$ 蕴含 $|X-40|\ge20$，所以所求概率至多为 $16/20^2=0.04$。前一分布的方差为 $(2/3)60^2-40^2=800$，不符合新条件。

## 13B | Estimating a small probability　·　10 marks | 16 | 14
Each of $N$ independent Bernoulli trials has the same unknown success probability $p\ge1/8$. Let $\hat p$ be the sample mean. We require $\Pr(|\hat p-p|\ge p/4)\le0.05$.

**(a) [4 marks]** Derive a sufficient integer $N$ using the two-sided Chernoff bound.

**(b) [4 marks]** Derive another using Hoeffding's inequality. Which gives the smaller sufficient sample size?

**(c) [2 marks]** If $p$ may be any number in $(0,1]$, can a fixed finite $N$ guarantee this accuracy for all $p$?

### Solution
**怎么想到** 先把成功次数和成功比例分开。对同一个误差门槛，分别写出它占均值的比例和它离均值的绝对距离。

**(a) 4 分** 令 $X=N\hat p$，则 $\mu=Np$。坏事件等同于 $|X-\mu|\ge\mu/4$。代入 $\varepsilon=1/4$，上界为 $2e^{-Np/48}\le2e^{-N/384}$。令它至多为 $0.05$，可取 $N=\lceil384\ln40\rceil=1417$。

**(b) 4 分** 坏事件蕴含 $|\hat p-p|\ge1/32$。Hoeffding 给出上界 $2e^{-2N(1/32)^2}=2e^{-N/512}$，可取 $N=\lceil512\ln40\rceil=1889$。本题 Chernoff 给出的充分样本数更小。

**(c) 2 分** 不能。对任意固定 $N$，取 $p=1/(2N)$。样本均值只可能为零或至少 $1/N=2p$，两者与 $p$ 相差都至少为 $p$，失败概率为 1。

**这一组的关键** 均值、方差、独立性决定哪些界可用。相对误差换成绝对误差时要乘以真实均值，后者若接近零，所需精度也随之提高。

**讲义与练习** L16 pp. 8–13, 16–18, 23–27

## 14A | A mismatch and an overlapping match　·　10 marks | 19 | 15
Let $P=$ `abcab` and $T=$ `abcaabcabcab`. Indices start at 1. Let $\mathrm{next}[q]$ be the length of the longest proper prefix of $P[1..q]$ that is also its suffix.

**(a) [3 marks]** Compute $\mathrm{next}$ for $P$. Show each change of the matched length while KMP processes $T[5]$.

**(b) [4 marks]** Report all match positions. What match would be lost if the matched length were set to zero just after the first full match? Explain.

**(c) [3 marks]** Assuming the table is given, prove that scanning a text of length $n$ takes $O(n)$ time despite repeated failures.

### Solution
**怎么想到** 在已经匹配的 `abca` 下方对齐模式前缀。要继续匹配，保留下来的字符必须恰好位于这段文本末尾。

**(a) 3 分** 依次为 $(0,0,0,1,2)$。处理第 5 个字符 `a` 时，先与 $P[5]$ 的 `b` 失配，保留末尾 `a`。再与 $P[2]$ 的 `b` 失配，退到 0，最后匹配 $P[1]$。所以 $q$ 为 $4\to1\to0\to1$。

**(b) 4 分** 第一次在第 9 位结束，起点 $9-5+1=5$。末尾的 `ab` 也是模式前缀，令 $q=\mathrm{next}[5]=2$，再读 `cab` 就找到起点 8。清零会丢掉第 8、9 位，漏报第二次匹配。

**(c) 3 分** 每个文本字符至多使 $q$ 增加 1。每次回退至少减 1，且 $q$ 从 0 出发、始终非负。总回退次数不超过 $n$，加上 $n$ 次正常扫描仍为 $O(n)$。

## 14B | All cyclic shifts　·　10 marks | 19 | 15
Two strings $S$ and $P$ have the same length $n>0$. A left rotation by $k$ moves the first $k$ characters of $S$ to its end, preserving order.

**(a) [3 marks]** For $S=$ `abacabac` and $P=$ `acabacab`, find all $0\le k<n$ that turn $S$ into $P$.

**(b) [5 marks]** Use KMP to report all such shifts in $O(n)$ time. Prove that each valid shift is reported exactly once.

**(c) [2 marks]** What can go wrong if your search admits $k=n$? Give an example.

### Solution
**怎么想到** 把移到结尾的前缀从第二份原串里接上，旋转后的串就能从左到右连续读出来。

**(a) 3 分** $k=2,6$。把 `ab` 或 `abacab` 挪到结尾，均得到 `acabacab`。

**(b) 5 分** 在 $SS$ 的前 $2n-1$ 个字符中用 KMP 查找 $P$，每次匹配后保留可重叠的前缀。若起点为 $i$，就输出 $i-1$。从 $i$ 连读 $n$ 个字符，恰好取到 $S[i..n]$ 再接 $S[1..i-1]$，即左移 $i-1$ 位。合法起点 $1,\ldots,n$ 与移位量一一对应。建表及扫描总时间 $O(n)$。

**(c) 2 分** 若 $S=P=$ `abc`，在 `abcabc` 中搜完整串会得到移位 0 和 3。二者等效，3 超出规定范围。

**这一组的关键** 失配后保留已匹配部分的最长相等真前后缀，完整匹配后也一样。两次都只调整已匹配长度，文本指针无需回退。

**讲义与练习** L19 pp. 10–19, 21–23, 45

## 15A | Needleman–Wunsch alignment　·　10 marks | 19 | 16
Globally align $X=$ `GACT` and $Y=$ `ACTA`. A match scores $+2$, a mismatch $-1$ and a character paired with a gap $-2$. No column may contain two gaps.

**(a) [4 marks]** Define the dynamic programming state. Give the initial values and recurrence. Justify the alternatives in the recurrence.

**(b) [4 marks]** Fill the score table with $X$ along the rows. Give the optimal score and one optimal alignment.

**(c) [2 marks]** A student reports the largest entry in the table. Is this valid here? Explain.

### Solution
**怎么想到** 盯住最后一列。要么两串各消耗一个字符，要么只有一串消耗字符，另一串补空位。

**(a) 4 分** $V(i,j)$ 是两串长度为 $i,j$ 的前缀的最优全局分数。空串只能配空位，故 $V(i,0)=-2i$，$V(0,j)=-2j$。令 $s$ 在 $X_i=Y_j$ 时为 2，否则为 $-1$。按末列的三种可能取最大值，去掉末列后的比对也必须最优，否则可替换并提高总分。

$$
V(i,j)=\max\{V(i-1,j-1)+s,\ V(i-1,j)-2,\ V(i,j-1)-2\}.
$$

**(b) 4 分** 从右下角回溯得到 `GACT-` 与 `-ACTA`，总分 $-2+6-2=2$。

```
     -   A   C   T   A
-    0  -2  -4  -6  -8
G   -2  -1  -3  -5  -7
A   -4   0  -2  -4  -3
C   -6  -2   2   0  -2
T   -8  -4   0   4   2
```

**(c) 2 分** 不行。$V(4,3)=4$ 还没用完 `ACTA` 的最后一个 `A`，少扣了一个空位的分数。

## 15B | Smith–Waterman alignment　·　10 marks | 19 | 16
Locally align `GACT` and `ACTA`, scoring a match $+2$, a mismatch $-1$ and a character against a gap $-2$. Two gaps in one column are forbidden.

**(a) [4 marks]** Give the boundary values and recurrence. Explain how the algorithm can discard a bad starting segment.

**(b) [4 marks]** Fill the score table. Identify the cells where traceback starts and stops, and report both aligned substrings and the score.

**(c) [2 marks]** For lengths $n,m$, how much time and extra space are required if only the optimal score is needed?

### Solution
**怎么想到** 先看两串共享的 `ACT`。它前面的 `G` 和后面的 `A` 是否非得计入得分，决定了从哪里开始、在哪里结束。

**(a) 4 分** $H(i,j)$ 表示以当前两个前缀的末端为终点的最优局部比对分数，允许选空。第 0 行、第 0 列全为 0。沿用相同的字符得分 $s$。若延续旧比对只能得负分，就以 0 重新开始。

$$
H(i,j)=\max\{0,\ H(i-1,j-1)+s,\ H(i-1,j)-2,\ H(i,j-1)-2\}.
$$

**(b) 4 分** 从全表最大值 $H(4,3)=6$ 出发，沿左上回溯到 $H(1,0)=0$ 停止，得到 `ACT` 与 `ACT`。右下角的 4 强行计入了尾部空位。

```
     -   A   C   T   A
-    0   0   0   0   0
G    0   0   0   0   0
A    0   2   0   0   2
C    0   0   4   2   0
T    0   0   2   6   4
```

**(c) 2 分** 短串作列，只保留当前行和上一行，随时更新全表最大值。时间 $O(nm)$，额外空间 $O(\min(n,m))$。

**这一组的关键** 全局比对必须用完两个串，开头和结尾的空位都要扣分。局部比对可以舍去两端，只保留得分最高的连续区段。

**讲义与练习** L19 pp. 25–30, 38–45

## 16A | A dictionary with shared prefixes　·　8 marks | 20 | 17
Consider the words `to`, `tea`, `team`, `tear`, `ten` and `in`.

**(a) [5 marks]** Draw their compressed trie and mark every word end.

**(b) [3 marks]** Classify `i`, `te` and `tea` as complete words, proper prefixes of stored words, both or neither. What changes when `tea` alone is removed?

### Solution
**怎么想到** 压缩前先圈出词尾和分叉，再合并其余单孩子路径。

**(a) 5 分** 实心点标出词尾。根到节点沿途读到的字符组成对应前缀。

![Compressed trie](classic-trie.png)

**(b) 3 分** `i` 停在边中间，`te` 停在分叉，均只是真前缀。`tea` 既是单词又是真前缀。删除时去掉 `a` 节点的词尾标记即可，仍须保留通向 `team` 和 `tear` 的分叉。

## 16B | All occurrences in a text　·　8 marks | 20 | 17
**(a) [5 marks]** Draw the suffix tree for `tatata$` with 1-based suffix positions at its leaves. The end marker `$` is unique.

**(b) [3 marks]** Locate `tat` in the tree. Report its starting positions. Explain how to report all $k$ occurrences of a pattern of length $m$ in $O(m+k)$ time over a fixed alphabet.

### Solution
**怎么想到** 先按每个后缀的首字符分组。模式读到一条边的中间时，也能确定对应的叶子。

**(a) 5 分** 每片叶子的数字是后缀起点。沿根到叶的路径拼接标签可还原该后缀。

![Suffix tree](classic-suffix.png)

**(b) 3 分** 先读 `ta`，再读下一条 `ta` 边的首字符，下面的叶子是 1、3。逐字匹配花 $O(m)$，失配则报告无解，成功则遍历匹配位置下方的子树。每个内节点至少两个孩子，故 $k$ 片叶子至多对应 $k-1$ 个内节点，报告花 $O(k)$。

## 16C | Can two copies overlap?　·　10 marks | 20 | 17
**(a) [4 marks]** Find a longest repeated substring of `tatata`, first allowing overlap and then forbidding it. Give two starting positions in each case.

**(b) [6 marks]** Given the suffix tree of $S$ with edge labels stored as intervals, find a longest substring having two non-overlapping occurrences in $O(|S|)$ time. Justify your algorithm. Return length zero if none exists.

### Solution
**怎么想到** 两段子串既要相同，又不能覆盖对方的起点。把这两项要求各自能允许的最大长度写出来。

**(a) 4 分** 可重叠取 `tata`，起点 1、3。不可重叠取 `ta`，起点 1、3。长度 3 若要错开只能从 1、4 开始，`tat` 与 `ata` 不同。

**(b) 6 分** 遍历时累计字符深度 $d$，回溯时合并子树叶子的最小、最大起点 $l,r$。每个内节点取 $L=\min(d,r-l)$。这两个后缀共享前 $d$ 个字符，取前 $L$ 个必不重叠。反过来，任取长度 $k$ 的合法重复串，两处起点对应叶子的最近公共祖先深度至少为 $k$，其子树起点跨度也至少为 $k$，故所有 $L$ 的最大值必为最优。初值为 0，记录最优起点 $l$ 和长度即可。每条边只处理常数次，总时间 $O(|S|)$。

**这一组的关键** 字典树用词尾标记确认完整单词，后缀树用叶子记录出现位置。判断两次出现能否错开，还要比较起点距离和子串长度。

**讲义与练习** L20 pp. 5–10, 12–19 · L25 p. 6

## 17A | Rank and path compression　·　10 marks | 21 | 18
Start with eight singleton sets of rank zero. Use union by rank and full path compression. On a tie, the root of the second argument becomes the new root. Perform the following unions in order.

$$
(1,2),\ (3,4),\ (2,4),\ (5,6),\ (7,8),\ (6,8),\ (4,8).
$$

**(a) [4 marks]** Give the parent array in vertex order and the rank of the final root. Each root points to itself.

**(b) [3 marks]** Execute $\mathrm{Find}(1)$. Give the new parent array. Does the rank of the root change? Is it equal to the new height in edges?

**(c) [3 marks]** Prove that a root of rank $r$ represents at least $2^r$ elements.

### Solution
**怎么想到** 只在等秩的两棵树合并时给新根加秩。做 Find 时，先沿旧指针找到根，再改沿途指针。

**(a) 4 分** 两两合并后，2、4、6、8 的秩均为 1。再让 2 指向 4，6 指向 8，得到两个秩为 2 的根。最后 4 指向 8，根 8 的秩为 3。父数组为 $(2,4,4,8,6,8,8,8)$。

**(b) 3 分** 查找路径 $1\to2\to4\to8$，压缩后父数组为 $(8,8,4,8,6,8,8,8)$。秩仍为 3。最长路径如 $3\to4\to8$ 只剩两条边，实际高度为 2。

**(c) 3 分** 秩 0 至少有一个元素。秩由 $r$ 增至 $r+1$ 需要两个秩为 $r$ 的根合并。按归纳假设，合并后至少有 $2^r+2^r=2^{r+1}$ 个元素。其他合并不减小集合，压缩也不移走元素。

## 17B | A required edge　·　11 marks | 21 | 18
A connected undirected graph has vertices $A,B,C,D,E$ and weighted edges $AB(2)$, $BC(4)$, $AC(5)$, $BD(6)$, $CD(7)$, $DE(8)$, $CE(9)$ and $AE(10)$.

**(a) [4 marks]** Run Kruskal's algorithm until the tree is complete. List accepted and rejected edges in order, give the total weight and state the time bound for a graph with $m$ edges using comparison sorting.

**(b) [3 marks]** Suppose the tree must contain $AE$. Find a minimum-weight tree subject to this requirement. Show the exchange you make.

**(c) [4 marks]** Prove that the same exchange rule works for any required edge outside a given minimum spanning tree.

### Solution
**怎么想到** 把指定边加进树后只会出现一个环。先找出这个环，再想删哪条边最省。

**(a) 4 分** 收 $AB,BC$，拒 $AC$，收 $BD$，拒 $CD$，收 $DE$。拒绝时两端已在同一集合。总权 $2+4+6+8=20$。用并查集判环，排序主导时间 $O(m\log m)$。

**(b) 3 分** 加入 $AE$，环为 $A,B,D,E,A$。保留指定边，删掉环上其余边中最重的 $DE$，得到 $\{AB,BC,BD,AE\}$，权重 $20+10-8=22$。

**(c) 4 分** 设原树为 $T$，指定边为 $e$，$T$ 中连接其两端的路径上最重边为 $f$。任取含 $e$ 的树 $U$，删 $e$ 得两部分。上述路径必有一条边 $g$ 跨过这两部分。$U-e+g$ 是生成树，故 $w(T)\le w(U)-w(e)+w(g)$。由 $w(g)\le w(f)$ 得 $w(T)+w(e)-w(f)\le w(U)$，所以换边所得树最优。

**这一组的关键** 并查集只记录哪些点已经连通，路径压缩可以改变父指针。要找生成树上的路径或替换图中的边，必须另存 Kruskal 接受的边。

**讲义与练习** L21 pp. 4–5, 12–19, 21–28 · L25 p. 4

## 18A | All fixed points　·　10 marks | 25 | 19
Let $A[1..n]$ be a strictly increasing array of integers. A fixed point is an index $i$ with $A[i]=i$.

**(a) [3 marks]** Find all fixed points of $[-4,1,3,4,5,8,9]$. Prove that whenever two indices are fixed points, every index between them is also a fixed point.

**(b) [5 marks]** Give an $O(\log n)$ algorithm returning the first and last fixed points, or NONE if no fixed point exists. Justify your search boundaries.

**(c) [2 marks]** Does the claim in (a) still hold for strictly increasing real numbers? Give a proof or counterexample.

### Solution
**怎么想到** 把两个都会变的量 $A[i]$ 和 $i$ 相减，看看下标向右移一步时，差值能不能变小。

**(a) 3 分** 固定点为 $3,4,5$。令 $D(i)=A[i]-i$。整数严格递增保证 $A[i+1]-A[i]\ge1$，故 $D(i+1)-D(i)\ge0$。两个零之间的每个值都被夹在 0 与 0 之间，只能等于 0。

**(b) 5 分** 分别找第一个 $D(i)\ge0$ 的位置 $L$ 和第一个 $D(i)>0$ 的位置 $R$。每次从 $l=1,r=n+1$ 开始，$n+1$ 表示不存在。只要 $l<r$，取 $m=\lfloor(l+r)/2\rfloor$。若条件成立，首个满足者至迟是 $m$，令 $r=m$。否则左边连同 $m$ 都失败，令 $l=m+1$。结束时返回 $l$。

若 $L=R$，没有零，返回 NONE。否则返回 $(L,R-1)$，本例为 $(3,5)$。每轮区间约减半，两次二分共 $O(\log n)$，按需计算差值即可。

**(c) 2 分** 不成立。$[1,1.5,3]$ 的第 1、3 位是固定点，第 2 位却不是。实数相邻增幅可以小于 1。

## 18B | Two middle keys　·　10 marks | 25 | 19
Insert $11,5,13,2,8,1,4,9$ into an empty binary search tree without rebalancing. For even $n$, the two middle keys have 1-based ranks $n/2$ and $n/2+1$.

**(a) [4 marks]** Identify both middle keys. Delete the smaller one using its in-order successor and give the resulting preorder traversal.

**(b) [4 marks]** Given only the root of any nonempty such tree with an unknown even number of distinct keys, describe how to return both middle keys and delete the smaller one. Each node stores just its key and child pointers. Do not copy the keys into an array.

**(c) [2 marks]** Analyze time and auxiliary space in terms of the node count $n$ and height $h$.

### Solution
**怎么想到** 沿搜索树往左或往右走，只能判断大小。换成中序遍历，就能把“第几个”变成一次计数。

**(a) 4 分** 中序为 $1,2,4,5,8,9,11,13$，中间两个键为 5 和 8。用 8 覆盖 5，再让原来 8 的右孩子 9 接替它。新树前序为 $11,8,2,1,4,9,13$。

**(b) 4 分** 第一遍数节点。第二遍中序遍历，按访问次序记下第 $n/2$ 和第 $n/2+1$ 个键，先保存两值再删除。中序按键升序排列，所以排名正确。按键查到较小者，若至多一个孩子，用孩子或空指针替代它。若有两个孩子，用右子树最小键覆盖它，再把后继的右孩子接到后继原位。若替换树根，更新根指针。

**(c) 2 分** 两遍遍历加一次 $O(h)$ 的删除，总时间 $\Theta(n)$，递归栈占 $O(h)$。树退化成链时，栈空间可达 $O(n)$。

**这一组的关键** 数组下标直接给出排名，二分所需的单调性仍要证明。搜索树只保证左小右大，若未记录子树大小，就不能把树根直接当成中位数。

**讲义与练习** Assignment 1 p. 1 Q2 · L20 pp. 26–27 · L25 p. 5

## 19A | One cut or any cut?　·　10 marks | 22 | 20
Run Karger's algorithm on the cycle $a-b-c-d-e-a$. At each step choose a remaining edge uniformly, keep parallel edges and delete self-loops. Stop at two supervertices.

![Cycle](classic-cycle.png)

**(a) [4 marks]** Give the global minimum cut value. If the first two contractions are $ab$ and $de$, draw the remaining multigraph and list all possible final cuts from there.

**(b) [6 marks]** Starting from the original cycle, compute the probability of returning the particular cut $\{a,b\}\mid\{c,d,e\}$. What is the probability of returning any minimum cut? Explain the difference.

### Solution
**怎么想到** 先在环上圈出不能收缩的两条边。收缩其他边之后，数一数还剩多少条可选边。

**(a) 4 分** 断开环至少要切两条边，隔开一个点恰好切两条，故最小值为 2。令 $X=\{a,b\},Y=\{d,e\}$，余下三条边是 $Xc,cY,YX$，形成三角形。最后一次收缩会留下一个单独的超级点，故三种割分别隔开 $X$、$\{c\}$、$Y$。

**(b) 6 分** 指定割的跨边是 $bc,ea$。一旦收缩其中之一，两侧就永久混在一起。在前面都避开的条件下，三步分别有 5、4、3 条边可选，其中始终有两条不能碰。成功概率为
$$
\frac35\cdot\frac24\cdot\frac13=\frac1{10}.
$$
每一步收缩都把环缩短，最后一定剩两个超级点和两条平行边，割值恒为 2。因此返回任一最小割的概率为 1。

## 19B | A guarantee without knowing the graph　·　10 marks | 22 | 20
In a connected undirected multigraph on $n\ge3$ vertices, fix one minimum cut of size $\lambda$. Use the same contraction rule.

**(a) [6 marks]** Conditional on this cut surviving until $r$ supervertices remain, bound the probability of destroying it at the next step. Deduce a lower bound on the probability that it survives to the end.

**(b) [4 marks]** For $n=10$, give a sufficient number of independent runs to make the probability of missing all minimum cuts at most $0.01$. State what to return. You may use $1-x\le e^{-x}$ and $\ln 100<4.606$.

### Solution
**怎么想到** 不知道图的形状时，单独切出一个超级点。这个割仍是原图的割，所以它不会比最小割更小。

**(a) 6 分** 每个超级点的度至少为 $\lambda$。度数求和把每条边数了两次，故当前边数至少为 $r\lambda/2$。会破坏指定割的边仍有 $\lambda$ 条，下一步破坏概率至多 $2/r$。逐步相乘的是条件概率，无需假设各步独立。
$$
\Pr(\text{survival})\ge\prod_{r=3}^{n}\frac{r-2}{r}=\frac{2}{n(n-1)}.
$$

**(b) 4 分** 保住这个指定割就足以成功，故单次成功率至少 $1/45$。返回历次中最小的割，独立重复 $R$ 次的失败概率至多 $(1-1/45)^R\le e^{-R/45}$。取 $R=208$ 满足 $R\ge45\ln 100$。这是充分次数，实际可能更少。

**这一组的关键** 指定割存活是一个具体事件，算法成功可能包含许多互斥的事件。推一般下界时，只要保住其中一个就够了。

**讲义与练习** L22 pp. 3–6, 9–16, 20–29

## 20A | Undoing a poor first augmentation　·　10 marks | 23 | 21
The diagram shows capacities. Starting from zero, a student sends 3 units along $s\to a\to b\to t$ and then stops.

![Capacities](classic-flow.png)

**(a) [5 marks]** Draw the residual graph at this point. Give an augmenting path, its bottleneck capacity and the meaning of each backward step.

**(b) [5 marks]** Give the flow on each original edge in a maximum flow. Certify its value by a minimum cut. List all minimum cuts by their source sides.

### Solution
**怎么想到** 检查第二条路能否让已经到达中间点的一部分货物改走另一条出口。

**(a) 5 分** 已用满的三条边各给出一条容量为 3 的反向弧。另两条未用边各保留 2。正残量弧如下。

![Residual graph](classic-res.png)

取 $s\to b\to a\to t$，可增广 $\min(2,3,2)=2$。走 $ba$ 表示撤回 $ab$ 上的 2 单位旧流。

**(b) 5 分** 按 $(sa,sb,ab,at,bt)$ 排列，最终流为 $(3,2,1,2,3)$，值为 5。割 $\{s\}$ 的容量也是 5，所以已经最优。四个可能的源侧 $\{s\},\{s,a\},\{s,b\},\{s,a,b\}$ 的容量依次为 $5,7,6,5$。首尾两项是全部最小割。

## 20B | One upgrade versus two　·　10 marks | 23 | 21
The capacities of $(sa,sb,ab,at,bt)$ are $(3,2,3,2,3)$ in a directed network on $s,a,b,t$. Here $uv$ denotes $u\to v$.

**(a) [5 marks]** Find the new maximum flow value if you add 1 to $sa$ alone, to $bt$ alone, or to both. Justify all three values with flows or cuts.

**(b) [5 marks]** Given any integral maximum flow in an integer-capacity network, design an $O(|V|+|E|)$ algorithm to update it when one edge capacity increases by 1. Why is a single search enough?

### Solution
**怎么想到** 先找一个扩容后仍然有效的旧上界。如果所有原来的上界都被抬高，再找一条实际增广路。

**(a) 5 分** 原流值 5 可以保留。只增加 $sa$，进入 $t$ 的总容量仍为 5。只增加 $bt$，离开 $s$ 的总容量仍为 5。两边一起加时可沿 $sabt$ 再送 1，得到 $(4,2,2,2,4)$，达到源点总容量 6。三个答案依次为 $5,5,6$。

**(b) 5 分** 原流依然可行。将相应正向残量加 1，从 $s$ 做一次 BFS。不可达 $t$ 就返回旧流。可达则按父指针沿路增广 1，正向加、反向减。整数残量保证至少能送 1，原最小割容量至多增加 1，故不必再搜。建图、搜索和回溯共用 $O(|V|+|E|)$ 时间。

**这一组的关键** 一次增广可以撤销原有安排。判断扩容有没有用，既可以在新残量图里找路，也可以看是否提高了所有旧最小割的容量。

**讲义与练习** L23 pp. 10–11, 15–25 · L25 p. 7 · 2022 年期末卷第 4 题

## 21A | Students and laboratory seats　·　10 marks | 23 | 22
Five students each need one seat. Sessions $X,Y,Z$ have capacities $1,1,3$ respectively. Students $a,b,c$ can attend either $X$ or $Y$. Student $d$ can attend $Y$ or $Z$, and $e$ can attend only $Z$.

**(a) [5 marks]** Build a flow network and show that an integral flow of value $k$ corresponds to an assignment of $k$ students and conversely.

**(b) [5 marks]** Find an optimal assignment and a cut of the same value. If one seat is moved from $Z$ to $X$, can everyone be assigned?

### Solution
**怎么想到** 座位总数够不够只是第一关。先圈出只能去少数几个时段的那群人，再从他们的可选范围找上界。

**(a) 5 分** 从 $s$ 向每个学生连容量 1 的边。学生到可选时段的边容量也为 1。每个时段到 $t$ 的容量为座位数。一项安排沿对应路径送 1。反过来，整数流使每个被选中的学生恰好流向一个时段，且时段不超额。整数容量保证可取整数最大流。

**(b) 5 分** 取 $aX,bY,dZ,eZ$ 共 4 人。源侧 $\{s,a,b,c,X,Y\}$ 只向外跨出 $sd,se,Xt,Yt$，容量为 4，故最优。调座位后可取 $aX,bX,cY,dZ,eZ$，五人全能安排。

## 21B | Routes that cannot share a station　·　10 marks | 23 | 22
A directed network has arcs $sa,sb,ax,bx,xc,xd,ct,dt$. In the internally vertex-disjoint version, routes may share only $s$ and $t$. Here $uv$ denotes a directed arc from $u$ to $v$.

**(a) [4 marks]** Compare the maximum number of edge-disjoint $s$-$t$ paths with the maximum number of internally vertex-disjoint paths. Exhibit the obstruction.

**(b) [6 marks]** For a general directed graph without a direct $s\to t$ arc, reduce the internally vertex-disjoint path problem to maximum flow. Prove correctness and state the network size.

### Solution
**怎么想到** 把每条边用一次，仍可能有两条路线同时经过同一站。想办法让这个站有一个所有路线必经的入口。

**(a) 4 分** $saxct$ 与 $sbxdt$ 不共边，源点仅有两条出边，所以边不交最多 2 条。两条路都经过 $x$，且删去 $x$ 就断开 $s,t$，故内部点不交最多 1 条，一条显然可行。

**(b) 6 分** 把每个内部点 $v$ 拆为 $v_{\mathrm{in}}\to v_{\mathrm{out}}$，容量 1。原边从起点出口连到终点入口，容量 1，$s,t$ 不拆。每组点不交路径可各送 1。反过来，整数最大流去掉环后能拆成单位路径，每条内部边最多经过一次，还原后不共享内部点。若原图有 $n$ 个点、$m$ 条边，新图有 $2n-2$ 个点和 $m+n-2$ 条边。

**这一组的关键** 让所有使用同一资源的路径都经过同一条限容边。正向要能把可行方案送成流，反向要能从整数流读回真实方案。

**讲义与练习** L23 pp. 9, 24–25, 40–41

## 22A | Peeling and the 2-core　·　8 marks | 24 | 23
Let $D(U)=|E(U)|/|U|$ for a nonempty vertex set $U$. Consider two triangles $abc$ and $cde$ sharing only $c$, and an extra edge $ef$.

![Two triangles](classic-bow.png)

**(a) [5 marks]** Repeatedly remove a vertex of minimum current degree, breaking ties alphabetically. List the densities before the removals and identify the set returned by the peeling algorithm.

**(b) [3 marks]** Find the 2-core and the 3-core. Does the 2-core necessarily have density at least 2? Explain.

### Solution
**怎么想到** 每删一个点，就从边数中扣除它当时的度。比较所有中间结果，别只看最后剩下的点。

**(a) 5 分** 顺序为 $f,a,b,c,d,e$。删去 $a$ 后 $b$ 只剩邻居 $c$，因此必须先删 $b$。密度依次为
$$
7/6,\quad 6/5,\quad 4/4,\quad 3/3,\quad 1/2,\quad 0/1.
$$
返回删掉 $f$ 后的 $\{a,b,c,d,e\}$，密度为 $6/5$。

**(b) 3 分** 2-core 正是这五点。3-core 为空，反复删除度小于 3 的点后没有点留下。2-core 只保证平均度至少为 2，密度至少为 1。本图 $6/5<2$。

## 22B | Why does peeling guarantee a factor of two?　·　10 marks | 24 | 23
Let $U^*$ be the vertex set of a densest induced subgraph of a simple graph with at least one edge, with density $D^*=|E(U^*)|/|U^*|$.

**(a) [4 marks]** Prove that every vertex of $U^*$ has degree at least $D^*$ inside $U^*$.

**(b) [6 marks]** Peeling removes a minimum-degree vertex at each step and returns the densest set it visits. Prove that its output has density at least $D^*/2$.

### Solution
**怎么想到** 抓住第一次删到最优集合内顶点的前一刻。此时最优集合还完整，被选中的点又是全场度数最小的点。

**(a) 4 分** 令 $k=|U^*|\ge2$。删去内部度为 $d$ 的一点后，密度不可能更大，所以 $(kD^*-d)/(k-1)\le D^*$，移项即 $d\ge D^*$。

**(b) 6 分** 设首次将被删的最优集合内顶点是 $v$，删除前剩余集合为 $H$。因 $U^*\subseteq H$，故 $\deg_H(v)\ge D^*$。它又是 $H$ 的最小度点，所以 $H$ 的平均度至少为 $D^*$。由握手定理，$D(H)\ge D^*/2$。算法保存的最高密度至少等于这次的密度。

## 22C | A strict threshold　·　8 marks | 24 | 23
In the lecture's flow network for an $n$-vertex, $m$-edge graph, the cut with source side $\{s\}\cup U$ costs $C(U)=mn+2g|U|-2|E(U)|$. Use the graph with triangles $abc,cde$ and edge $ef$, so $m=7,n=6$.

**(a) [4 marks]** At $g=7/6$, compare the cuts for $U=\varnothing$, all six vertices and the five triangle vertices. Which conclusion follows about the optimum density?

**(b) [4 marks]** Prove in general that the minimum cut costs less than $mn$ exactly when some density exceeds $g$. What does equality tell you?

### Solution
**怎么想到** 先单独计算空集的割，再看非空集合比它省了多少。

**(a) 4 分** 三者分别为 $42,42,42+2(35/6-6)=125/3$。第三个割低于 42，说明最优密度严格大于 $7/6$，二分下界可以上移。

**(b) 4 分** 对非空 $U$，$C(U)-mn=2|U|(g-D(U))$，左边为负恰好说明 $D(U)>g$。空集代价恒为 $mn$。最小割等于 $mn$ 仅说明最优密度至多为 $g$，可能恰好相等。

**这一组的关键** 平均度是密度的两倍。剥离法靠最小度控制平均度，精确算法则把超过给定密度的条件写成割容量严格小于基准。

**讲义与练习** L24 pp. 3–4, 10–16, 21–28

## 23A | Independent channels　·　10 marks | 7 | 24
In a directed graph each channel succeeds independently with probability $0<p_e\le1$. The probability that a route succeeds is the product of its edge probabilities. There is at least one $s$-$t$ path.

**(a) [3 marks]** For $p_{sa}=0.8$, $p_{at}=0.8$, $p_{sb}=0.95$, $p_{bt}=0.6$, $p_{st}=0.63$ and no other edges, find the best route. Does always taking the most reliable outgoing edge work?

**(b) [7 marks]** Design an efficient algorithm for general graphs. Explain correctness, give pseudocode that recovers a path and analyze the running time.

### Solution
**怎么想到** 路径上要连乘好几个小数，而熟悉的最短路算法处理的是加法。找一个既能把乘法变加法、又能让最大化变最小化的函数。

**(a) 3 分** 经 $a$、经 $b$、直达的成功率依次为 $0.64,0.57,0.63$，最优为 $sat$。第一步只挑最大概率会进入 $b$，错过最优路径。

**(b) 7 分** 给每条边设 $w_e=-\ln p_e\ge0$。任意路径 $P$ 的长度为 $-\ln\prod_{e\in P}p_e$，负对数严格递减，故最短路就是最可靠路径。非负边权允许用 Dijkstra 算法。每次确定暂定距离最小的未定点，用它的出边更新距离和前驱。

    for each edge e: w[e] = -ln(p[e])
    dist, pred = Dijkstra(G, w, s)
    return reverse(trace(t, pred, s)), exp(-dist[t])

用邻接表与二叉堆，时间 $O((|V|+|E|)\log |V|)$。概率为 1 的边对应零权，仍然适用。

## 23B | At most two transmissions　·　10 marks | 7 | 24
A packet must reach $t$ from $s$ in at most two edges. The independent channel probabilities are $p_{sa}=0.9$, $p_{ab}=0.9$, $p_{sb}=0.7$, $p_{bt}=0.9$, $p_{st}=0.5$. There are no other edges.

**(a) [4 marks]** Find the best route with and without the limit. Why can retaining only the most reliable prefix to each vertex lose the constrained optimum?

**(b) [6 marks]** For a general bound $k\ge1$, give a dynamic program for the optimal probability, returning 0 if no route exists. Give the base cases, recurrence, time and space bounds.

### Solution
**怎么想到** 到达同一顶点时，成功率高的路线也许已经用光跳数。试着先找两条到达 $b$ 的路线。

**(a) 4 分** 不限边数时 $sabt$ 的成功率为 $0.9^3=0.729$。限制两条边时，$sbt$ 的 $0.63$ 优于直达的 $0.5$。到 $b$ 的 $0.81$ 前缀已用两条边，若丢掉只有一条边的 $0.7$ 前缀，就没法得到最优解。

**(b) 6 分** 令 $D_i(v)$ 为至多用 $i$ 条边到 $v$ 的最大概率。设 $D_0(s)=1$，其余为 0。保留已可行的路线，或枚举最后一条边，
$$
D_i(v)=\max\left(D_{i-1}(v),\ \max_{uv\in E}\{D_{i-1}(u)p_{uv}\}\right).
$$
无入边时内层取 0。两类覆盖所有可行路线，且删环只会使成功率不降。每轮先复制上一层，再用上一层的值扫描所有边，返回 $D_k(t)$。时间 $O(k(|V|+|E|))$，两层空间 $O(|V|)$。

**这一组的关键** 延伸一条路径时，概率不会增加，这让贪心选择成立。限制边数后，抵达同一个点的两条路径可能还剩不同的机会，需要额外记录已用边数。

**讲义与练习** 2022 年期末卷第 2 题 · L5 pp. 8–10 · L7 pp. 3–6
