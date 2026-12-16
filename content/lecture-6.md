# 动态规划与背包问题 | Dynamic Programming: Knapsack
## Method | Optimal substructure and state design | 状态要保留哪些信息 | 3–5, 7–8, 22–24
A dynamic programming state must retain enough information to determine which continuations are feasible and what they contribute. Overlapping requests can share a stored answer. For optimization, each transition must combine compatible optimal subsolutions.

假设容量为 4，已经取了重量 2 的物品。还能放多少是一个问题，这件物品能否再次取用是另一个问题。无限件时知道容量就够了；每件限取一次时，还要知道哪些物品可用。求完最大值后若还要清单，就得保留选择或能据以回溯的数据。

## Algorithm | Unbounded knapsack | 完全背包的最后一件 | 6–10
Given integer capacity $W\ge0$ and unlimited copies of each of $n$ types with positive integer weights $w_i$ and nonnegative benefits $b_i$, maximize $\sum_i b_i x_i$ subject to $\sum_i w_i x_i\le W$ and integer $x_i\ge0$. Let $B[w]$ denote the optimal benefit at capacity $w$.

$B[0]=0$。对 $w\ge1$，取 0 与所有可放物品对应的 $B[w-w_i]+b_i$ 的最大值。权重为正才保证每次回到更小的状态。若有可无限取的零重正收益物品，则答案无界。

```text
B[0..W] ← 0
choice[0..W] ← none
for w = 1 to W
    for i = 1 to n
        if w[i] ≤ w
            v ← B[w−w[i]]+b[i]
            if v > B[w]
                B[w] ← v
                choice[w] ← i
return B[W], choice
```

每个容量试 $n$ 种最后一件，正容量下时间 $\Theta(nW)$，额外空间 $O(W+1)$。

### Proof
An empty pack has value zero. Every nonempty optimum at capacity $w$ contains some item $i$ with $w_i\le w$. After removing it the remainder is feasible for $w-w_i$. If the remainder were suboptimal, replacing it by a better packing and restoring $i$ would improve the optimum. Conversely every candidate adds one allowed copy to a feasible smaller packing. Taking the maximum therefore gives the optimum by induction on $w$. Each state is scanned once over all types.

## Example | Recovering an unbounded packing | 由选择记录恢复多重集 | 11–16
The slide uses $W=4$ with weight-benefit pairs $(1,1),(2,4),(3,6)$. The optimum is 8, attained by two copies of type 2.

```text
w        0  1  2  3  4
B[w]     0  1  4  6  8
choice   –  1  2  3  2
```

最后一格比较 $6+1$、$4+4$、$1+6$。从 4 回到 2，再回到 0，两次取的都是 2。课件用 ITEMS 表示清单，必须保留重复物品。保存最后选择即可省去复制整份清单的开销。

```text
w ← W
while choice[w] exists
    i ← choice[w]
    emit i
    w ← w−w[i]
```

### Proof
Every recorded choice satisfies $B[w]=b_i+B[w-w_i]$. The selected weights decrease remaining capacity strictly. When no choice is recorded, the remaining value is zero. Summing the equalities telescopes to total benefit $B[W]$ and total weight at most $W$. The number of recovery steps is at most $\lfloor W/\min_i w_i\rfloor$ when there are items. Only constant additional working storage is needed to stream the result.

## Definition | 0-1 knapsack and brute force | 物品只能取一次 | 17–23
Given $n$ distinct items with positive integer weights and nonnegative benefits, choose a subset $T$ maximizing $\sum_{i\in T}b_i$ under $\sum_{i\in T}w_i\le W$. Each item is either taken whole or omitted. Exhaustive enumeration with a fresh scan per subset takes $\Theta(n2^n)$ time and $O(n)$ working space.

只存前 $k$ 件在最大容量下的最佳子集不够。课件容量 20，物品依次为 $(2,3),(3,4),(4,5),(5,8),(9,10)$。前四件可全取，重 14、值 20。加入第五件后，最优改为第 1、3、4、5 件，重 20、值 26，原来的第 2 件得舍掉。

```text
best ← 0
for each n-bit selection vector
    sum selected weights and benefits
    if weight ≤ W then update best
return best
```

### Proof
Each binary decision vector corresponds to one subset and every subset occurs once. Checking feasibility and retaining the largest feasible benefit is therefore exact. There are $2^n$ vectors with $n$ positions each. For the example, all five weigh 23 and give 30, so at least three units of weight must be removed. Dropping item 2 loses 4 and suffices. Any loss below 4 would remove at most item 1, which saves only two units. Hence 26 is optimal.

## Algorithm | 0-1 knapsack recurrence | 二维状态与正确性 | 24–26
$B[k,w]$ is the largest benefit using a subset of the first $k$ items with total weight **at most** $w$. Initialize $B[0,w]=B[k,0]=0$. If $w_k>w$, copy $B[k-1,w]$. Otherwise take the maximum of $B[k-1,w]$ and $B[k-1,w-w_k]+b_k$. Return $B[n,W]$.

```text
initialize row 0 to zero
for k = 1 to n
    for w = 0 to W
        B[k,w] ← B[k−1,w]
        if w[k] ≤ w
            v ← B[k−1,w−w[k]]+b[k]
            B[k,w] ← max(B[k,w],v)
return B[n,W]
```

**Correction** 第 24 页写了 “exact weight”，但第 20 页要求不超过容量，第 25、28 页也把首行全设为 0。按这些条件应理解为“至多”。恰好装满需要另一种初始化。正整数 $n,W$ 时完整表时间与空间均为 $\Theta(nW)$。

### Proof
No items or zero capacity allows only value zero. For $k>0$, an optimum omitting item $k$ has value at most $B[k-1,w]$. If it includes $k$, the remaining items lie among the first $k-1$ and weigh at most $w-w_k$, so its value is at most $B[k-1,w-w_k]+b_k$. This second case is impossible when $w_k>w$. Each retained candidate is attainable by taking a corresponding optimal subset and optionally adding $k$. Induction on $k$ proves the recurrence. There are $(n+1)(W+1)$ cells and constant work per cell.

## Example | Reconstructing a subset | 读表与回溯 | 27–29
For capacity 5 and items $(2,3),(3,4),(4,5),(5,6)$, the maximum benefit is 7, attained by items 1 and 2.

```text
k/w  0 1 2 3 4 5
 0   0 0 0 0 0 0
 1   0 0 3 3 3 3
 2   0 0 3 4 4 7
 3   0 0 3 4 5 7
 4   0 0 3 4 5 7
```

从右下角上看，连续两个 7 都可以不拿该行物品。到第 2 行，不拿只能得 3，故取第 2 件，容量从 5 变为 2。再拿第 1 件。

```text
w ← W
for k = n down to 1
    if B[k,w] > B[k−1,w]
        emit k
        w ← w−w[k]
```

### Proof
Equality with the previous row certifies an equally good subset omitting $k$. A strict increase can only come from including $k$, which leaves target value $B[k,w]-b_k$ at capacity $w-w_k$ in row $k-1$. Thus each step preserves feasibility and accounts for the exact outstanding value. Row zero ends the process. The scan uses $O(n)$ time and $O(1)$ extra working space after the table has been computed.

## Method | Exact fill and one-dimensional compression | 必须装满与循环方向 | 24–25, 29
For exact fill, set $D[0]=0$ and $D[w]=-\infty$ for $w>0$. Process capacities downwards for 0-1 items and upwards for unbounded items, with the item loop outermost. Return $D[W]$ or report infeasibility if it is $-\infty$.

```text
for each item i
    if 0-1: use W down to w[i]
    if unlimited: use w[i] up to W
    for w in that order
        if D[w−w[i]] is reachable
            D[w] ← max(D[w], D[w−w[i]]+b[i])
```

只有重量 2、价值 3 的物品时，容量 3 至多能取到价值 3，但无法正好装满。若目标改为至多容量，所有位置初始化为 0 即可。时间 $O(nW)$、空间 $O(W+1)$。

### Proof
Before processing any items, exactly weight zero is attainable. At each item one may skip it, retaining the old entry, or add it to a reachable packing of the residual weight. In descending order the residual entry has not yet changed in this pass, so the item appears at most once. In ascending order that entry already permits any number of copies of the same item. Induction on the item and capacity order therefore covers exactly the intended packings. Unreachable weights cannot generate fictitious candidates.

## Algorithm | Fractional knapsack | 分数背包的单位价值贪心 | 29
When each item can be taken in any fraction $x_i\in[0,1]$ with proportional benefit and weight, positive weights and nonnegative benefits, taking by nonincreasing $b_i/w_i$ is optimal for an at-most capacity constraint.

```text
sort items by decreasing b[i]/w[i]
R ← W
for i in sorted order
    x[i] ← min(1,R/w[i])
    R ← R−x[i]·w[i]
return x
```

可把低收益物品切下一小块，换成等重的高收益物品，所以比较单位重量收益有意义。排序耗时 $O(n\log n)$，归并排序和输出数组都只需 $O(n)$ 空间。

### Proof
Take an optimal solution agreeing with the greedy amounts on the longest possible prefix. If the next greedy amount is larger, first fill available slack with that item. Replace enough weight of later items by the same weight of the current item to reach the greedy amount. This is possible because the prefix is fixed and the greedy amount fits the remaining capacity. Each replacement changes value by the moved weight times a nonnegative density difference. The resulting optimal solution agrees on a longer prefix, a contradiction. An amount larger than the greedy amount would violate capacity or availability.

## Result | Pseudo-polynomial time | 伪多项式与输入位数 | 30
The capacity-table algorithm is pseudo-polynomial. Its running time is polynomial in $n$ and the numeric capacity $W$, but can be exponential in the binary encoding length of $W$. A general polynomial-time exact algorithm for NP-hard 0-1 knapsack would imply $P=NP$.

**Correction** NP-hard 本身不能无条件推出不存在多项式算法。$W$ 需要的位数是 $\lfloor\log_2 W\rfloor+1$（$W\ge1$），而表有 $W+1$ 列，不能把二者互换。

### Proof
For $W=2^k$, the capacity uses $k+1$ bits, yet even a single item makes the full table visit $2^k+1$ capacity positions. Taking one item of weight $2^k$ and benefit one keeps the entire encoding length $O(k)$, proving the exponential dependence. An exact optimum also answers whether the benefit reaches any given threshold. Since every problem in NP reduces in polynomial time to the NP-hard decision version, a polynomial-time solver would put every NP problem in P. Deterministic polynomial algorithms are also verifiable in polynomial time by running them, giving the reverse inclusion.
