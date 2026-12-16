# 复杂度分析综合练习 | More Examples of Complexity Analysis

## Exercise 1 | DOUBLE-SAT | 从一份解构造两份解 | 2–3

**资料说明。** 此讲原文件标为 incomplete，共 6 页。第 2 页列出三道练习，第 3–5 页给出题面。以下证明及算法均为 AI 补充，原题按原编号另收在习题页。

DOUBLE-SAT is the language of nonempty Boolean formulas having at least two distinct satisfying assignments. It is NP-complete.

先用最简单的 $\varphi=x$ 试。它只有一份满足赋值。加上新条件 $\land z$ 会把 $z$ 固定住，仍只有一份。改成 $\lor z$ 则会让原先无解的 $x\land\neg x$ 也通过。需要让原式照常生效，同时允许一个新变量自由取两个值。

```
REDUCE(φ)
  z ← a variable absent from φ
  return φ AND (z OR NOT z)
```

不要把新子句化简掉，要让新变量真的出现在公式里。若原公式有 $r$ 份解，输出恰有 $2r$ 份解。扫描最大变量编号后加一即可得到新变量，构造时间与含输出的空间都为输入长度的线性量级。

### Proof

A certificate gives two assignments to the variables appearing in the formula. Verify that the formula is nonempty, both assignments are well formed, at least one variable receives different values, and both evaluations are true. The certificate has two bits per variable and evaluation is polynomial, proving membership in NP.

Reduce SAT to DOUBLE-SAT. SAT is NP-hard because a polynomial verifier can be encoded by polynomially many Boolean gates for its successive configurations, with certificate bits free, a constraint equating every gate output to its operation and a required true output. An accepting certificate extends to consistent gate values, and consistency forces any satisfying assignment to encode acceptance.

Given $\varphi$, choose a fresh variable $z$ and output $\psi=\varphi\land(z\lor\neg z)$. This requires one scan and a short appended expression. A satisfying assignment of $\varphi$ extends to two distinct satisfying assignments of $\psi$ by assigning zero or one to $z$. Conversely, if $\psi$ has two satisfying assignments, restricting either to the old variables satisfies $\varphi$ because it is a conjunct. Therefore the transformation preserves yes and no instances and proves NP-hardness. Together these facts establish NP-completeness.

## Exercise 2 · Algorithm | Bin packing and Next Fit | 装箱的两倍近似 | 4

For items of sizes $s_i\in(0,1]$, each assigned whole to one bin of capacity one, minimize the number of bins. Next Fit uses at most $2\,\mathrm{OPT}-1$ bins on a nonempty instance.

课件九件物品按顺序为 0.5、0.1、0.1、0.1、0.5、0.4、0.5、0.4、0.4。总大小为 3。每箱各装一个 0.5、0.4、0.1，三箱正好装满，故最优值为 3。Next Fit 按给定顺序只保留一个当前箱。

```
B ← 0
load ← 0
for size s in input order
  if B = 0 or load + s > 1
    B ← B + 1
    load ← 0
  place s into bin B
  load ← load + s
return B
```

依次得到四箱载荷 0.8、0.9、0.9、0.4。单箱可能不到一半，证明应利用“开启新箱的第一件放不进旧箱”。时间 $\Theta(n)$，除记录每件去向的输出外辅助空间 $O(1)$。

### Proof

Every item fits either in the current bin or in a new empty bin because its size is at most one. No bin exceeds capacity. Let $B$ be the number of bins and $S$ the total item size. For consecutive bins $i$ and $i+1$, the first item placed in bin $i+1$ did not fit in bin $i$. Their final loads therefore sum to more than one. Pair the bins disjointly as $(1,2),(3,4),\ldots$. Thus $S>\lfloor B/2\rfloor$, also true for one nonempty bin. Every feasible packing has at least $\lceil S\rceil$ bins, so $\mathrm{OPT}\ge\lfloor B/2\rfloor+1$. Consequently $B\le2\,\mathrm{OPT}-1$. The empty input uses zero bins. Each item is processed once.

## Exercise 3 · Algorithm | Random walk and transition matrix | 列随机矩阵与精确分布 | 5

Use the lecture's column convention $P_{ji}=\Pr(X_{s+1}=j\mid X_s=i)$. If the walk starts at vertex $i$, its distribution after exactly $t$ steps is $q_t=P^t e_i$ for integers $t\ge0$.

先看原图从 1 出发的一步。各有一半去 2 和 3，所以读第一列。其他边是 2→3、3→4、4→1，概率均为 1。原矩阵按行列出如下。

```
P =
  0    0  0  1
  0.5  0  0  0
  0.5  1  0  0
  0    0  1  0
```

第 5 页框中的 $Pe_i$ 只描述一步。从 1 出发，一步后为 $(0,1/2,1/2,0)^\top$，两步后为 $(0,0,1/2,1/2)^\top$，三步后为 $(1/2,0,0,1/2)^\top$。

```
q ← unit vector at i
repeat t times
  r ← zero vector
  for each transition u → v of probability p
    r[v] ← r[v] + p × q[u]
  q ← r
return q
```

稀疏图按边转移，计单位算术时间 $O(n+t(n+m))$，其中 $n$ 为点数、$m$ 为非零转移数。工作空间 $O(n)$。每轮用新数组，避免同一份概率在一轮中走多步。

### Proof

Initially $q_0=e_i$. If $q_s$ is the distribution after $s$ steps, conditioning on the current state gives $\Pr(X_{s+1}=v)=\sum_u P_{vu}q_s(u)$. This is exactly the new vector computed by the loop, so $q_{s+1}=Pq_s$. Induction yields $P^t e_i$. Column sums equal one, so the update preserves total probability.

## Exercise 3 · Algorithm | Monte Carlo endpoint estimation | 同时估计所有终点概率 | 5

For $n$ vertices, $0<\epsilon,\delta<1$, use $M=\lceil\ln(2n/\delta)/(2\epsilon^2)\rceil$ independent walks from $i$. Their endpoint frequencies estimate all $n$ probabilities simultaneously within additive error $\epsilon$ with probability at least $1-\delta$.

每次样本是一条完整的路径。沿一条路径把访问次数全部算进去会估计访问频率。题目只关心第 $t$ 步，所以每次只记录终点。

```
N ← n zero counters
repeat M times
  u ← i
  repeat t times
    u ← independent sample from column P[:,u]
  N[u] ← N[u] + 1
return N / M
```

若每次转移已有常数时间采样器，时间 $O(n+M(t+1))$，额外空间 $O(n)$。若为每个点预存累计概率并二分，则加上 $O(n+m)$ 预处理时间和空间，每次转移 $O(\log(1+d_{\max}))$。原图从 1 走两步，若 8 次试验的终点为 3、4、4、3、3、4、3、3，则估计值为 $(0,0,5/8,3/8)^\top$。

### Proof

Fix a vertex $v$. The indicator $I_j$ that walk $j$ ends there is Bernoulli with mean $p_v=(P^te_i)_v$. Restarting with fresh randomness makes these indicators independent across trials. The average $\hat p_v$ is unbiased. For $h(s)=\ln E[e^{s(I_j-p_v)}]$, direct differentiation gives $h(0)=h'(0)=0$ and $h''(s)=q(1-q)\le1/4$, where $q=p_ve^s/(1-p_v+p_ve^s)$. Hence $h(s)\le s^2/8$.

The exponential moment of the centered sum is at most $e^{Ms^2/8}$ by independence. On the event $\hat p_v-p_v\ge\epsilon$, choosing $s=4\epsilon$ makes the exponential at least $e^{sM\epsilon}$. Dividing gives probability at most $e^{-2M\epsilon^2}$. Choosing $s=-4\epsilon$ gives the same bound for the other tail. Summing both tails over $n$ vertices gives at most $2n e^{-2M\epsilon^2}\le\delta$. No independence across vertices is required.
