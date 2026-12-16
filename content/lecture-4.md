# 递推关系与主定理 | Recurrence Relations
## Method | From recurrence to recursion tree | 从递推式读出递归树 | 3–9
A recurrence specifies a cost through smaller instances and base cases. In $T(n)\le aT(n/b)+O(n^d)$, $a$ counts recursive children, $b$ is the shrink factor, and the final term bounds all nonrecursive work at a node.

例如 $T(n)=2T(n/2)+n$。把根的 $n$ 记在第一层，下一层是两份 $n/2$，再下一层是四份 $n/4$。每个节点只记自己的工作，否则就把子树算了两次。$O(n^d)$ 只对足够大的 $n$ 担保，可把阈值以内的情况一起当作基础区间。

**树的读法** 第 $t$ 层节点数为 $a^t$，每个规模 $n/b^t$，因此本层至多 $cn^d(a/b^d)^t$。若 $n=b^h$ 且到 1 停止，叶子有 $a^h=n^{\log_b a}$ 个。

### Proof
The root has size $n$. If level $t$ has $a^t$ nodes of size $n/b^t$, replacing each by $a$ children of one $b$th its size gives the next level. Multiplying the node count by its local cost proves the bound. Stopping at $n/b^h=1$ yields $h=\log_b n$. For threshold $n_0>1$, the height changes by at most $\log_b n_0+1$, a constant. The finite base costs can be bounded by a single maximum.

## Result | Logarithms and geometric sums | 对数换底与等比求和 | 10
For $b>1$, $a,n>0$, $\log_b(n^x)=x\log_b n$ and $a^{\log_b n}=n^{\log_b a}$. For integer $h\ge0$, $\sum_{i=0}^h r^i=(r^{h+1}-1)/(r-1)$ if $r\ne1$, and $h+1$ if $r=1$.

当 $0<r<1$，总和不超过 $1/(1-r)$。当 $r>1$，总和介于 $r^h$ 和 $r^{h+1}/(r-1)$。这正是树中根或叶子主导的依据。

### Proof
Write $u=\log_b n$ and $v=\log_b a$. Then $n^x=b^{ux}$ and $a^u=b^{vu}=n^v$. For $S=1+r+\cdots+r^h$, subtract $S$ from $rS$ to obtain $(r-1)S=r^{h+1}-1$. If $r=1$ count the terms directly. Dropping the negative term in the numerator after putting the denominator in positive form gives the stated upper bounds.

## Theorem | Master theorem, Cases 1–3 | 主定理的完整证明 | 4–14
Assume fixed $a\ge1,b>1,d\ge0$, positive constant base cost, and equal-size children. For $T(n)=aT(n/b)+\Theta(n^d)$, the tight bounds in the order used on the slides are

- **Case 1** $a=b^d$ gives $\Theta(n^d\log n)$.
- **Case 2** $a<b^d$ gives $\Theta(n^d)$.
- **Case 3** $a>b^d$ gives $\Theta(n^{\log_b a})$.

若只给 $T(n)\le aT(n/b)+O(n^d)$，只能保证相应的 $O$ 上界。课堂按整齐递归树证明；作业若规定 $b\ge2$，应按题面允许的版本。看相邻层成本比 $a/b^d$，等于 1 时各层同阶，小于 1 看根，大于 1 看叶。

### Proof open
Take $n=b^h$ with unit-size leaves first. The $a^t$ nodes at level $t$ each pay between constant multiples of $(n/b^t)^d$. The same comparison holds at $t=h$ since the leaves cost positive constants. Thus $T(n)$ lies between fixed positive multiples of $n^d S$, where $S=\sum_{t=0}^h r^t$ and $r=a/b^d$.

**Case 1.** When $r=1$, $S=h+1=\log_b n+1$. This gives the stated logarithmic factor.

**Case 2.** When $r<1$, $(1-r)S=1-r^{h+1}$ by cancellation, so $1\le S\le1/(1-r)$. The root alone gives the matching lower bound.

**Case 3.** When $r>1$, $(r-1)S=r^{h+1}-1$, so $r^h\le S\le r^h r/(r-1)$. Now $n^d r^h=a^h$ because $b^h=n$. Finally $a^h=(b^{\log_b a})^h=n^{\log_b a}$.

A fixed stopping threshold changes $h$ by $O(1)$ and the leaf size by only a constant factor. With just an upper inequality the upper estimates remain valid, but the lower estimates need not hold.

## Method | Applicability and guessing a bound | 什么题不能直接套主定理 | 14–15, 31
The stated theorem needs a fixed multiplicative shrink factor common to all recursive calls and a pure polynomial bound for the nonrecursive work. Expand a few levels, inspect small values or draw a recursion tree to conjecture a solution. Prove it with fixed constants.

- $T(n)=aT(n-1)+c$ 每次只减 1。$T(1)=1$ 时，$a=1$ 得 $1+(n-1)c$；$a>1$ 得 $a^{n-1}+c(a^{n-1}-1)/(a-1)$。
- $T(n)=T(n/5)+T(7n/10)+n$ 的子问题大小不同，下一层总规模只剩九成。
- 若合并成本为 $n\log n$，拿更粗的 $O(n^2)$ 代入只能给松上界。要紧界可直接求各层之和。

### Proof
For the subtract-one recurrence, expanding $j$ times gives $a^jT(n-j)+c\sum_{t=0}^{j-1}a^t$. One more substitution multiplies the subproblem coefficient by $a$ and adds $ca^j$, proving the pattern. Put $j=n-1$. The sum has $n-1$ ones if $a=1$, and multiplying it by $a-1$ gives $a^{n-1}-1$ otherwise. For the unequal split the total child size is $n/5+7n/10=9n/10$, but no common divisor $b$ gives both sizes.

## Example 1 | Substitution method | 代入法与精确解 | 15–17, 23–24
For $n=2^h$, $T(1)=1$ and $T(n)=2T(n/2)+n$, one has $T(n)=n\log_2 n+n$.

展开 $j$ 层看出 $2^jT(n/2^j)+jn$。直接写“假设 $T(n)=O(n)$”无法在某个规模上代入具体数值。若改猜 $T(n)\le Cn$，代入只得到 $Cn+n$，还需进一步证明猜测是否真的过小。

### Proof open
At $n=1$, $1=1\log_2 1+1$. Assume the formula at $n/2$. Substitution gives $T(n)=2[(n/2)(\log_2 n-1)+n/2]+n=n\log_2 n+n$, completing the induction. The ratio $T(n)/n=\log_2 n+1$ grows without bound. Hence the linear guess is false, independently of the failed attempt to close the induction.

## Example 2 | Unequal subproblems | 不等分支与线性上界 | 18–22
Let $T(n)=1$ for $1\le n\le10$ and $T(n)=T(n/5)+T(7n/10)+n$ for $n>10$. Then $T(n)\le10n$ and $T(n)=\Theta(n)$.

先留常数 $C$，递归部分最多花 $0.9Cn$，要留给本层 $n$，所以 $0.1C\ge1$。基础区间不能只检验 1。

### Proof open
Induct on the remaining recursion height. For every $1\le n\le10$, $1\le10n$. For $n>10$ both children have smaller height and are at least 1 in size. Thus $T(n)\le10(n/5)+10(7n/10)+n=10n$. Since the root alone costs $n$ for $n>10$, this bound is tight in order.

## Practice | Strengthening an induction hypothesis | 减去低阶项 | 25–28
For nonnegative $T(1)=O(1)$ and $T(n)=4T(n/2)+100n$ on powers of two, $T(n)=\Theta(n^2)$. The stronger hypothesis $T(n)\le Cn^2-Dn$ closes the proof for $D\ge100$ and $C\ge T(1)+D$.

猜三次上界能通过，但太松。直接把二次上界代进去又多出 $100n$。每个子问题提前减去 $Dn/2$，合计减去 $2Dn$，就有余量补本层的 $100n$。

### Proof open
A cubic bound works because $4C(n/2)^3+100n\le Cn^3$ for $C\ge200$ large enough to cover the base. For the sharper claim, $T(1)\le C-D$. Under the stronger induction hypothesis, $T(n)\le4[C(n/2)^2-Dn/2]+100n=Cn^2-2Dn+100n\le Cn^2-Dn$. At depth $\log_2 n-1$ there are $4^{\log_2 n-1}=n^2/4$ calls of size 2, each paying at least 200. This proves the lower bound as well.

## Example 3 | Unbalanced recursion tree | 不齐树的上下界 | 29–30
For fixed $c>0$, $T(n)=T(n/3)+T(2n/3)+cn$ when $n\ge3$, with $T(n)=1$ for $1\le n<3$, one has $T(n)=\Theta(n\log n)$.

最长路径反复乘 $2/3$，最短路径反复乘 $1/3$。早期每层规模总和为 $n$，开始有叶子后只能说活动节点总规模至多 $n$。第 30 页只用 $dn\log_2 n$，在 $n=1$ 不能盖住 1，补一个线性项即可。

### Proof open
Put $\alpha=\log_2 3-2/3>0$ and choose $d\ge c/\alpha$. We prove $T(n)\le dn\log_2 n+n$ by induction on tree height. For $1\le n<3$, the right side is at least 1. For larger $n$, the child linear terms sum to $n$ and the logarithmic terms sum to $dn\log_2 n-dn[(1/3)\log_2 3+(2/3)\log_2(3/2)]=dn\log_2 n-dn\alpha$. Adding $cn$ preserves the desired inequality. For the lower bound, every node through depth $\lfloor\log_3(n/3)\rfloor$ has size at least 3 and expands. Each such level pays $cn$, since both child sizes add to the parent size. There are $\Theta(\log n)$ such levels.
