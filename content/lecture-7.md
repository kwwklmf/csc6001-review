# 贪心算法、活动选择与调度 | Greedy Algorithms
## Definition | Greedy-choice property and optimal substructure | 贪心正确的两个条件 | 3–4, 7–9
A greedy algorithm commits to a locally preferred feasible choice at each step. The **greedy-choice property** says that some optimal solution contains the proposed choice. **Optimal substructure** means that after fixing the choice, the remaining part of an optimum solves the induced subproblem optimally.

分治解几个较独立的问题并合并。动态规划比较多个候选子问题的结果。贪心先作决定，再解剩下的一个问题。课件列举 Prim、Kruskal、活动选择、调度和 Huffman 等例子。要证明自己的选择规则可靠，必须明确局部排序依据和全局目标。

### Proof
Suppose each nonempty instance admits a greedy choice belonging to an optimum, leaves a strictly smaller instance, and extending an optimal residual solution by that choice is feasible and attains the original optimum. The empty instance is immediate. By induction the algorithm solves the residual instance optimally. The extension property then makes its entire solution optimal. It is sufficient that one optimum agrees with the choice, even if other optima disagree.

## Counterexample | Greedy unbounded knapsack | 单位价值最高为何会吃亏 | 5–6
Choosing a feasible item with the largest benefit-to-weight ratio need not maximize total benefit in unbounded integer knapsack.

容量 10，课件中的五种物品按重量、收益写为牛油果 $(6,20)$、磁铁 $(2,8)$、葡萄 $(4,14)$、考拉 $(3,13)$、汽车 $(11,35)$。考拉单位价值最高，但第三只会留下一格无法利用。要比较方案时，注意剩余空间能否被填上。

### Proof
The ratio $13/3$ exceeds every competing ratio. Three koalas weigh 9 and yield 39, with no item fitting the remaining unit. Two koalas and two magnets weigh 10 and yield $26+16=42$. In fact, with $k=0,1,2,3$ koalas all other feasible items have ratio at most 4, so the value is at most $13k+4(10-3k)=40+k$. For $k\le2$ this is at most 42, and for $k=3$ the value is 39. Hence 42 is optimal and the ratio rule fails.

## Problem | Activity selection | 最多可兼容活动与反例 | 10–13
Given $n$ equally valuable activities with half-open intervals $[s_i,f_i)$ and $s_i<f_i$, select as many pairwise nonoverlapping activities as possible on one resource. An activity starting when the previous one finishes is compatible.

最早开始可能占用太久，最短活动可能恰好挡住前后两场。比较三种规则时，每次都要在还可选的活动中作决定。

### Proof
Earliest start fails on $[0,10),[1,2),[2,3)$ because the first activity excludes the other two, which are compatible. Shortest duration fails on $[0,3),[3,6),[2,4)$ because the unique shortest activity overlaps both others, which can be taken together. Thus neither rule guarantees the maximum count.

## Algorithm | Earliest finish time | 最早结束优先与交换证明 | 14–21
Choosing the earliest-finishing currently compatible activity and repeating gives a maximum-cardinality schedule. Arbitrary ties among equal finish times are safe under the stated positive-duration model.

```text
sort activities by nondecreasing finish
busy_until ← −∞
for activity a in sorted order
    if a.start ≥ busy_until
        output a
        busy_until ← a.finish
```

第 14 页高亮顺序为 Work on homework → Wash dishes → Make hats → Eat dinner → Sleep。课件将初始时间设为 0，适合非负开始时间。一般情形用负无穷。归并排序时间 $O(n\log n)$、辅助空间 $O(n)$，已排序则扫描 $\Theta(n)$ 时间、$O(1)$ 工作空间。

证明要保留的事实是**每一段已选前缀都能扩展成某个最优解**。谁结束早，谁就能给后面留下至少同样多的时间。若活动有不同价值，这个交换可能损失收益。例如 $[0,1),[1,2)$ 各值 1，$[0,2)$ 值 10。

### Proof open
We induct on the number of greedy selections. An empty prefix extends to an optimum. Suppose an optimal schedule begins with the first $k-1$ selections in chronological order. Let $g$ be the next greedy activity. The optimum must have a next activity, since otherwise appending $g$ would improve it. Call that next activity $o$. If $g=o$ there is nothing to prove. Otherwise $f_g\le f_o$ by the rule. The activity $g$ cannot occur later in this schedule since later activities finish strictly after $f_o$. Replacing $o$ by $g$ respects the prefix and all subsequent start times, and preserves the count. This gives an optimum with the first $k$ choices. When no remaining activity can follow the greedy prefix, its optimal extension contains nothing more. Sorting once suffices because incompatibility with the last finish time persists as that time increases.

## Problem | Scheduling and weighted completion time | 理解等待费与总成本 | 22–24
All jobs are available at time zero on one machine. Job $i$ needs $t_i>0$ hours and incurs $c_i\ge0$ per hour until completion. In a nonpreemptive order $\pi$, minimize $\sum_i c_i C_i$, where $C_{\pi(k)}=\sum_{j=1}^k t_{\pi(j)}$ for a schedule without idle time.

清洁、讲座、维修的 $(t,c)$ 分别是 $(2,1),(4,5),(1,2)$。按此顺序完成时刻为 2、6、7，费用 $2+30+14=46$。讲座→维修→清洁花 37，讲座→清洁→维修花 40。收费一直持续到完成，所以只算每项自己的工时会漏掉等待费。

### Proof
Removing idle time never delays a job, so a no-idle optimum exists. In such a schedule the machine has processed exactly the first $k$ durations when job $\pi(k)$ finishes. This establishes the displayed objective. Fix any prefix of duration $S$. The suffix cost equals $S$ times the sum of its rates plus the cost obtained by starting the suffix at zero. The first term is independent of suffix order. A cheaper suffix would lower the entire objective, proving optimal substructure.

## Simplified versions #1–2 | Equal durations or equal rates | 两个特例与错误打分 | 25–31
If all durations equal one, process higher-cost jobs first. If all rates equal one, process shorter jobs first. With varying positive durations and rates, decreasing $c_i-t_i$ need not be optimal.

课件 #1 费率为 5, 2, 1, 10，先 D 再 A、B、C。#2 时长为 5, 2, 1, 10，先 C 再 B、A、D。两个因素并存时不要凭直觉把费用与时间相减。

### Proof
For neighboring unit jobs A then B, the order-dependent cost is $c_A+2c_B$ compared with $c_B+2c_A$ in reverse, so larger rate goes first. With unit rates the two costs are $2t_A+t_B$ and $2t_B+t_A$, so shorter goes first. Swapping adjacent inverted pairs never changes other completion times and terminates in the stated order. For $(t_A,c_A)=(3,5)$ and $(t_B,c_B)=(1,2)$, the difference scores are 2 and 1. They give AB with cost $3\cdot5+4\cdot2=23$, whereas BA costs $1\cdot2+4\cdot5=22$.

## Algorithm | Scheduling by cost-to-time ratio | 按费率与时长之比排序 | 29–33
On a single machine with simultaneous release, positive durations and nonnegative holding rates, sorting by nonincreasing $c_i/t_i$ minimizes total weighted completion time. Equal ratios may be ordered arbitrarily.

```text
sort jobs with A before B when
    c[A]·t[B] > c[B]·t[A]
time ← 0, cost ← 0
for each job i
    time ← time + t[i]
    cost ← cost + c[i]·time
return order, cost
```

为什么用比值？先做 A 会让 B 多等 $t_A$，代价为 $t_Ac_B$。先做 B 同理。比较两种等待代价，交叉相乘就得到排序依据。上例比值为 $1/2,5/4,2$，顺序维修→讲座→清洁，最低成本 $2\cdot1+5\cdot5+1\cdot7=34$。归并排序需 $O(n\log n)$ 时间、$O(n)$ 空间。

### Proof
Consider adjacent jobs A and B starting after a prefix of duration $S$. The contribution in order AB is $c_A(S+t_A)+c_B(S+t_A+t_B)$. In order BA it is $c_B(S+t_B)+c_A(S+t_B+t_A)$. The difference AB minus BA is $t_Ac_B-t_Bc_A$. Because durations are positive, AB costs no more exactly when $c_A/t_A\ge c_B/t_B$. The remaining completion times are unchanged. Starting from any optimum, swapping adjacent inversions cannot increase cost and reduces the inversion count. Repetition produces a ratio-sorted optimum. Swapping tied ratios changes nothing, proving the claim for any tie rule.
