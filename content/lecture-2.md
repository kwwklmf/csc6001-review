# 渐近记号与复杂度 | Asymptotic Notations
## Definition | Basic operations and worst-case analysis | 基本操作与最坏情况 | 2–4
In the unit-cost model, each primitive operation on a machine word takes constant time. If $t(x)$ counts primitive operations on input $x$, the worst-case cost is $T(n)=\max_{|x|=n} t(x)$. The best case takes a minimum. The average case takes an expectation under a specified distribution.

实验只覆盖测过的样本，且受机器、语言、实现影响。理论分析先选输入规模和操作单位，再统计同一规模的不同输入。数组按可访问元素数计，传一个指针并没有把数组缩成一个元素。单次赋值、下标访问、比较、调用和返回开销通常为常数，被调用函数内部仍需计费。

## Example | Sum and LinearSearch | 循环计数与输入依赖 | 5–6
For $n$ array entries, Sum takes $4n+4$ operations under the slide convention. LinearSearch takes $\Theta(1)$ time on a first-position hit and $\Theta(n)$ in the worst case. Both need $O(1)$ auxiliary space.

```text
Sum(A,n)
    s ← 0
    for i = 0 to n−1
        s ← s + A[i]
    return s
LinearSearch(A,n,x)
    for i = 0 to n−1
        if A[i] = x return i
    return −1
```

例子中数组为 3, 7, 9, 12, 13, 18, 20, 23, 27。找 3 比较一次，找 20 比较七次。循环条件在最后失败时还会检查一次。

### Proof
At the start of iteration $i$, $s$ is the sum of the first $i$ elements. Adding the next element maintains this invariant and yields the full sum on termination. Initialization and return cost two operations. The loop uses one initialization, $n$ increments and $n+1$ tests. Each of $n$ bodies uses two operations, so the count is $2+(2n+2)+2n=4n+4$. Search only skips entries known to differ from the target. Thus a hit returns its first index and exhausting the array certifies absence. A miss requires exactly $n$ key comparisons.

## Algorithm 5 | maxSubArraySum | 连续区间的操作次数 | 7
For a nonempty array, enumerating every starting index and extending a running sum over each possible end index finds the largest nonempty subarray sum in $\Theta(n^2)$ time and $O(1)$ space.

```text
best ← A[0]
for i = 0 to n−1
    s ← 0
    for j = i to n−1
        s ← s + A[j]
        if s > best then best ← s
return best
```

内层依次做 $n,n-1,\ldots,1$ 轮。**Correction** 第 7 页的 $3n^2+8n+5$ 为逐行取上界之和。第一次检查用的是 $A[0]>A[0]$，所以赋值行无法每次执行。精确计数见习题页。

### Proof
After adding $A[j]$, the sum is exactly that of $A[i..j]$. All nonempty intervals occur once, so taking the running maximum is correct. There are $N=n(n+1)/2$ iterations, each with constant work even if the update is skipped. With $u$ successful updates the line counts sum to $2+(2n+2)+n+(2N+2n)+2N+N+u+1=5N+5n+5+u$. Since $0\le u<N$, the tight order is quadratic.

## Definition | Big-Oh and small-oh | 上界与严格低阶 | 8–10, 19–20
Assume throughout that $g$ is eventually nonnegative and $f$ eventually positive. We write $g=O(f)$ if there exist constants $c>0$ and $n_0>0$ such that $g(n)\le cf(n)$ for every $n\ge n_0$. We write $g=o(f)$ if **for every** $c>0$ there exists $n_0>0$ such that $g(n)<cf(n)$ whenever $n\ge n_0$.

大 O 只需找到一个倍数，小 o 连任意小的正倍数都能满足。$2n$ 同时属于 $O(n)$ 和 $O(n^2)$。写 $g=O(f)$ 表示属于一个函数集合，不应把等号倒过来消去。上界、下界都可用于最坏时间函数。

### Proof open
For $a,b\ge0$, $an+b\le(a+b+1)n$ when $n\ge1$. For bases $a,b>1$, $a^{\log_a n}=n$ implies $\log_b n=(\log_a n)\log_b a$, giving a constant ratio. Thus changing a fixed logarithm base does not change its order.

The inequality $2n\le2n^2$ holds for $n\ge1$. For every $c>0$, $n>2/c$ also gives $2n<cn^2$, so $2n=o(n^2)$. By contrast $2n^2$ fails this strict bound at $c=1$. Dividing the defining inequalities for little-oh by positive $f$ shows exactly that $g/f$ tends to zero.

## Rule (i) | Polynomial rule | 最高次项决定增长阶 | 11–12, 24
If $g(n)=\sum_{i=0}^d a_i n^i$ has fixed real coefficients with $a_d>0$, then $g(n)=\Theta(n^d)$. The same conclusion holds for a finite sum of distinct real powers with positive leading coefficient.

先合并同次项，再取最高幂。$n^4-n^3+n^2$ 是四次阶。即使线性项系数为一百万，$1+1000000n+n^{1.5}$ 仍为 $\Theta(n^{1.5})$。

### Proof open
For $n\ge1$, $g(n)\le(\sum_i |a_i|)n^d$. For every exponent $i<d$, $n^{i-d}=1/n^{d-i}\to0$. With only finitely many lower terms, their total after division by $n^d$ eventually has absolute value at most $a_d/2$. Hence $g(n)\ge(a_d/2)n^d$. The argument uses only positive exponent differences.

## Rules (ii)–(iii) | Product and sum properties | 乘积、固定项求和与误区 | 13–15, 24
For eventually nonnegative functions $g_i=O(f_i)$, $g_1g_2=O(f_1f_2)$ and $g_1+g_2=O(\max(f_1,f_2))$. Replacing all $O$ symbols by $\Omega$ or all by $\Theta$ gives valid rules too. The number of terms must stay fixed.

例子中 $(n^3+n^2+1)(n^7+n^{12})$ 的阶为 $n^{15}$。两个多项式相加，最高次数分别为 3 和 30，正首项保留，结果为 30 次阶。若把 $n$ 个 1 相加，得到 $n$，不能只保留一个 1。

### Proof
Beyond the larger threshold both $g_i\le c_i f_i$ hold. Multiply to obtain the constant $c_1c_2$, or add to get the bound $(c_1+c_2)\max(f_1,f_2)$. For lower bounds $g_i\ge b_i f_i$, multiplication gives constant $b_1b_2$ and the sum is at least $\min(b_1,b_2)\max(f_1,f_2)$. Combining both proves the tight versions. Repetition a fixed number of times preserves fixed constants. A growing number of terms may introduce a growing factor.

## Rules (iv)–(v) | Logarithms, powers and exponentials | 对数、幂和指数的次序 | 16–18, 25
For fixed $a,b>0$ and $q>1$, $(\log n)^a=o(n^b)$ and $n^a=o(q^n)$. For $1<p<q$, $p^n=o(q^n)$.

从慢到快为 $1,\log n,n,n\log n,n^2,n^3,2^n$。即使是 $(\log n)^2+n^{0.0001}$，最终也由后项主导。$2^n+n^{10000}$ 为 $\Theta(2^n)$，$2^n+3^n$ 为 $\Theta(3^n)$。这些结论只比较充分大的输入。

### Proof
Choose an integer $k>a$. For $t>0$ and $\lambda>0$, the exponential series has nonnegative terms, so $e^{\lambda t}\ge(\lambda t)^k/k!$. Thus $t^a/e^{\lambda t}\le k!t^{a-k}/\lambda^k\to0$. Set $t=\ln n,\lambda=b$ for logarithms and $t=n,\lambda=\ln q$ for powers. Finally $(p/q)^n\to0$ since $0<p/q<1$.

## Definition | Big-Omega and small-omega | 下界与严格高阶 | 21–27
For eventually positive $f$ and eventually nonnegative $g$, $g=\Omega(f)$ means there exist $c,n_0>0$ such that $g(n)\ge cf(n)$ for all $n\ge n_0$. For $g=\omega(f)$, every $c>0$ must admit an $n_0>0$ with $g(n)>cf(n)$ for all $n\ge n_0$.

上界和下界可以互换比较对象。$g=\Omega(f)$ 等价于 $f=O(g)$。例如 $n^2$ 属于 $\omega(n)$ 却不属于 $\omega(n^2)$。写 $\Omega(n)$ 仅保证至少线性增长。

### Proof open
For positive $c$, $g(n)\ge cf(n)$ is equivalent to $f(n)\le(1/c)g(n)$ with the same threshold. Reciprocals of all positive constants also range over all positive constants, so the strict version works identically when both functions are eventually positive. For $4n+4\ge4n$, take $c=4,n_0=1$. An eventual inequality $2n\ge cn^2$ would require $n\le2/c$ for arbitrarily large $n$, a contradiction. Finally $n^2>cn$ holds for $n>c$, whereas $n^2>cn^2$ fails at $c=1$.

## Definition | Big-Theta and asymptotic comparison | 紧确界和算法比较 | 28–31
$g=\Theta(f)$ if there exist $c_1,c_2,n_0>0$ such that $c_1 f(n)\le g(n)\le c_2 f(n)$ for all $n\ge n_0$. Equivalently, $g=O(f)$ and $g=\Omega(f)$.

同阶不保证实际时间相同，$10000n$ 与 $9n$ 都是线性。比较相同问题时，若 $T_A=o(T_B)$，就能说 A 渐近更快。例如已排序且可随机访问的数组，二分查找的最坏时间为对数阶，顺序查找为线性阶。只给两个松上界不足以严格排序。

### Proof
The two-sided inequality directly gives both one-sided bounds. Conversely use the lower and upper constants and the maximum of their thresholds. If $T_A=o(T_B)$, then for any positive ratio, however small, the time of A eventually falls below that ratio times the time of B. For example $\log n/n$ tends to zero since for $t=\ln n>0$ the inequality $e^t\ge t^2/2$ gives $t/e^t\le2/t$.
