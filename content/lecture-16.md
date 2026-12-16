# 随机算法与概率界 | Randomized Algorithms

## Definition · Algorithm | Randomized algorithm and expected cost | 固定输入，随机运行 | 3–4

For a fixed input, the running cost $X$ of a randomized algorithm is a random variable determined by its random choices. Its expected running cost is $E[X]$.

同一个输入可能对应不同执行过程。期望时间要加权所有运行路径，非确定性只问是否存在接受路径。课件每次抽一个独立公平比特，直到第一次为 1。

```
flipCoin()
  r ← RANDOM(0,1)
  while r ≠ 1
    r ← RANDOM(0,1)
```

一次抽取加一次判断算两步。第一次成功概率 $1/2$，成本 2。第二次才成功概率 $1/4$，成本 4。没有有限的最坏次数上界，但永不停止的概率为 0。期望成本 4，即期望时间 $\Theta(1)$，辅助空间 $O(1)$。

### Proof

Let $T$ be the index of the first one. For $i\ge1$, $T=i$ requires $i-1$ zeros followed by a one, so $\Pr(T=i)=2^{-i}$. The probability of still running after $m$ trials is $2^{-m}$, tending to zero. With $S=\sum_{i\ge1} i/2^i$, subtracting $S/2$ leaves $\sum_{i\ge1}2^{-i}=1$, hence $S=2$. Since $X=2T$, the expected cost is four. For every finite $m$ the first $m$ trials can all fail, proving the absence of a finite worst-case bound.

## Method | Probabilistic method and union bound | 用概率证明存在 | 5–7, 15, 22

**Principle 1.** If an event has positive probability, at least one outcome realizes it.

**Principle 2.** A finite random experiment with objective $Y$ has some outcome of value at least $E[Y]$ and some outcome of value at most $E[Y]$.

**Union bound.** For any events $B_1,\ldots,B_m$,

$$\Pr\left(\bigcup_i B_i\right)\le\sum_i\Pr(B_i).$$

要证明存在能同时满足多个条件的方案，可以随机生成，逐一界定各个坏事件，再把概率相加。只要和严格小于 1，就有成功方案。坏事件之间允许重叠。集中不等式（concentration inequality）估计离均值很远的尾部概率，通常不需要精确分布。

### Proof

The empty event has probability zero. An event of positive probability is therefore nonempty. A finite expectation is a weighted average, so it cannot exceed the largest supported value or fall below the smallest. Finally, the indicator of a union is at most the sum of the event indicators on each outcome. Taking expectations proves the bound without independence. If this sum is less than one, the complementary good event has positive probability.

## Theorem | Markov's inequality | 马尔可夫不等式 | 8–10, 27

For a nonnegative random variable $X$ of finite mean and any $\alpha>0$,

$$\Pr(X\ge\alpha)\le E[X]/\alpha.$$

只知道非负和均值，要控制变量本身的上尾时使用。第 10 页广告数均值为 25。至少 75 条的概率不超过 $25/75=1/3$。至少 20 条只得到 $25/20=1.25$，结合概率至多为 1，只剩平凡上界。不能把 1.25 当作概率。

### Proof open

On the event $X\ge\alpha$, the variable contributes at least $\alpha$ per outcome. Elsewhere it is nonnegative. Thus $X\ge\alpha\,\mathbf1_{\{X\ge\alpha\}}$ pointwise. Taking expectations gives $E[X]\ge\alpha\Pr(X\ge\alpha)$. Divide by the positive threshold.

## Theorem | Chebyshev's inequality | 切比雪夫不等式 | 11–14, 27

For a real random variable with mean $\mu$ and finite variance $\sigma^2=E[(X-\mu)^2]$, and any $\alpha>0$,

$$\Pr(|X-\mu|\ge\alpha)\le\sigma^2/\alpha^2.$$

阈值是离均值的距离。1000 次独立公平抛币，正面数均值 500，方差 250。至少 600 次意味着偏差至少 100，故概率至多 $250/100^2=0.025$。这是上界。只用均值和非负性得到 $500/600=5/6$。

**Correction.** 第 14 页的正态尾概率是粗略示意。正态分布超出 1、2、3、4 个标准差的双侧概率约为 31.73%、4.55%、0.27%、0.0063%。仅用 Chebyshev 时，上界依次是 1、$1/4$、$1/9$、$1/16$，后两个不能严格写成至多 11% 与 6%。

### Proof open

The event $|X-\mu|\ge\alpha$ is exactly $(X-\mu)^2\ge\alpha^2$. The nonnegative square is at least $\alpha^2$ on that event, so

$$E[(X-\mu)^2]\ge\alpha^2\Pr(|X-\mu|\ge\alpha).$$

Substituting the variance and dividing gives the stated result. A one-sided deviation event is contained in the corresponding two-sided event, so the same upper bound applies.

## Result | Bernoulli sums and pairwise independence | 成功次数为何集中 | 15–16

Let $X_1,\ldots,X_n$ be pairwise independent Bernoulli variables with common success probability $p>0$, and let $Y=\sum_iX_i$. Then $E[Y]=np$, $\operatorname{Var}(Y)=np(1-p)$ and for $\epsilon>0$,

$$\Pr(|Y-np|\ge\epsilon np)\le\frac{1-p}{\epsilon^2 np}.$$

指示变量取 0 或 1，所以平方等于自己。均值相加不要求独立。这里方差相加只用两两独立。要将许多指数的期望拆成乘积，通常需要相互独立。

### Proof

Since $X_i^2=X_i$, the variance of each variable is $p-p^2$. Linearity gives mean $np$. Expanding $E[(\sum_i(X_i-p))^2]$, every cross term vanishes because $E[X_iX_j]=p^2$ for distinct indices. Thus the variance is $np(1-p)$. On the specified event the squared deviation is at least $\epsilon^2 n^2p^2$. Dividing its expectation by this amount yields the bound.

## Theorem | Chernoff bound, original form | 相对偏差的单尾界 | 17–19

Let $Y=\sum_i X_i$ be a sum of mutually independent Bernoulli variables with $p_i=\Pr(X_i=1)$ and $\mu=\sum_i p_i>0$. In the lecture $p_i=p$ and $\mu=np$.

For $\epsilon>0$,

$$\Pr(Y\ge(1+\epsilon)\mu)\le\left(\frac{e^\epsilon}{(1+\epsilon)^{1+\epsilon}}\right)^\mu.$$

For $0<\epsilon<1$,

$$\Pr(Y\le(1-\epsilon)\mu)\le\left(\frac{e^{-\epsilon}}{(1-\epsilon)^{1-\epsilon}}\right)^\mu.$$

先把题目数字写成均值的倍数。上尾用正的指数参数，下尾用负的，这样都可以估计一个非负变量的上尾。指数还有一个好处，和变成了积，能利用独立性。

### Proof open

For any real $t$, independence gives

$$E[e^{tY}]=\prod_i(1+p_i(e^t-1))\le\exp((e^t-1)\mu).$$

Here $1+z\le e^z$ because the convex exponential lies above its tangent at zero. For $t>0$, the event $Y\ge a$ implies $e^{tY}\ge e^{ta}$. The expectation of this nonnegative variable is at least $e^{ta}$ times the event probability. Thus the upper tail is at most $\exp((e^t-1)\mu-ta)$. Substitute $a=(1+\epsilon)\mu$ and $t=\ln(1+\epsilon)$ to obtain the first expression.

For $t<0$, the event $Y\le a$ also implies $e^{tY}\ge e^{ta}$. The same expectation inequality applies. Set $a=(1-\epsilon)\mu$ and $t=\ln(1-\epsilon)<0$. The exponent becomes $\mu[-\epsilon-(1-\epsilon)\ln(1-\epsilon)]$, proving the second expression.

## Corollary | Simplified Chernoff bounds | 常用上下尾与双尾合并 | 18–21, 27

For independent Bernoulli trials, $Y$ their sum, $\mu=E[Y]>0$ and $0<\epsilon<1$,

- Upper tail $\Pr(Y\ge(1+\epsilon)\mu)\le e^{-\epsilon^2\mu/3}$.
- Lower tail $\Pr(Y\le(1-\epsilon)\mu)\le e^{-\epsilon^2\mu/2}$.
- Two tails $\Pr(|Y-\mu|\ge\epsilon\mu)\le2e^{-\epsilon^2\mu/3}$.

**AI 例。** 100 次独立试验成功率均为 $1/5$，均值 20。要求成功数至多 10，写 $10=(1-1/2)20$，所以下尾概率至多 $e^{-2.5}$。若题目问直到第 $r$ 次成功的轮数 $T$，则 $T>m$ 等价于前 $m$ 次成功数严格小于 $r$。

### Proof open

For real $t$, the product of the independent exponential moments satisfies $E[e^{tY}]\le e^{(e^t-1)\mu}$ because each factor is $1+p_i(e^t-1)\le e^{p_i(e^t-1)}$. On the upper-tail event choose $t=\ln(1+\epsilon)>0$. Then $e^{tY}$ is at least $e^{t(1+\epsilon)\mu}$ there. Dividing the moment bound by this threshold gives exponent $\mu[\epsilon-(1+\epsilon)\ln(1+\epsilon)]$.

Let $f(x)=x-(1+x)\ln(1+x)+x^2/3$. On $[0,1]$, $\ln(1+x)\ge 2x/(2+x)\ge 2x/3$. The first inequality follows since the derivative of the difference is $x^2/((1+x)(2+x)^2)\ge0$ and its value at zero is zero. Hence $f'(x)\le0$ and $f(x)\le f(0)=0$.

For the lower tail choose $t=\ln(1-\epsilon)<0$. The same argument with threshold $e^{t(1-\epsilon)\mu}$ gives exponent $\mu[-\epsilon-(1-\epsilon)\ln(1-\epsilon)]$. The function $g(x)=-x-(1-x)\ln(1-x)+x^2/2$ has $g(0)=0$ and $g'(x)=\ln(1-x)+x\le0$, since the derivative of $\ln(1-x)+x$ is nonpositive. This proves the lower bound on the rate of decay. Adding the two tail probabilities and using the weaker exponent gives the two-sided inequality.

## Exercise · Algorithm | Two-coloring subsets | 集合可重叠时如何同时平衡 | 22

For $m\ge 2$ subsets of size $\ell>12\ln m$, a red/blue coloring exists in which every red count $X_i$ satisfies $|X_i-\ell/2|<\sqrt{3\ell\ln m}$.

**Correction.** 第 22 页原句含 “no set”，按字面想让每个集合都失衡，若不要求两色都出现可全部染红。下方推导实际要求每个集合都近似平衡。这里按推导作答。

```
for each element of U independently
  choose red or blue with equal probability
count red elements in each set
if any set violates the bound, try again
otherwise return the coloring
```

期望轮数为常数，每轮及期望总时间均为 $O(|U|+m\ell)$，染色和计数空间 $O(|U|+m)$。先固定一组元素求尾界，再对所有组取并。不同集合共用元素不妨碍最后相加。

### Proof

Each $X_i$ sums $\ell$ independent fair indicators with mean $\mu=\ell/2$. Put $\epsilon=\sqrt{12\ln(m)/\ell}$, so $0<\epsilon<1$ and $\epsilon\mu=\sqrt{3\ell\ln m}$. The independent exponential moment is at most $\exp(\mu(e^t-1))$ by multiplying $1+(e^t-1)/2\le\exp((e^t-1)/2)$. For $t=\ln(1\pm\epsilon)$ the exponential is at least $e^{t(1\pm\epsilon)\mu}$ on the corresponding tail. Dividing gives exponents $\mu[\pm\epsilon-(1\pm\epsilon)\ln(1\pm\epsilon)]$. Integrating $\ln(1+x)\ge2x/(2+x)\ge2x/3$ and $-\ln(1-x)\ge x$ from zero to $\epsilon$ bounds both by $-\epsilon^2\mu/3$.

Thus each failure probability is at most $2/m^2$. The probability of any failure is at most their sum $2/m<1$ for $m>2$, regardless of overlap. For $m=2$, the displayed estimate alone is insufficient. Split the intersection and each of the two exclusive parts as evenly as possible, assigning any odd extra in the exclusive parts opposite to the intersection's odd extra. Each set then differs from half by at most $1/2$. For the randomized procedure, the sharper fair-bit bound follows from $E[e^{t(X_i-\mu)}]=\cosh(t/2)^\ell\le e^{\ell t^2/8}$ by comparing the series using $(2j)!\ge2^j j!$. Taking $t=\pm4\sqrt{3\ell\ln m}/\ell$ gives total failure at most $2/m^5$ for all $m\ge2$. Independent retries therefore need a constant expected number of rounds. For $m=1$ simply split as evenly as possible.

## Theorem | Hoeffding's inequality | 有界独立变量的加性偏差 | 23–24, 27

Let $X_i\in[a_i,b_i]$ be independent real random variables, $Y=\sum_{i=1}^n X_i$, $R_i=b_i-a_i$ and $D=\sum_iR_i^2>0$. For $\alpha>0$,

$$\Pr(|Y-E[Y]|\ge n\alpha)\le 2\exp(-2n^2\alpha^2/D).$$

变量可以离散也可以连续，不要求同分布。若 $D=0$，和为常数，正偏差概率为 0。若都在 $[0,1]$，样本均值误差至少 $\alpha$ 的概率至多 $2e^{-2n\alpha^2}$。右边不需要知道均值，适合估计未知比例。下方是正文强界的 AI 补证，课件附录证明较弱版本。

### Proof

For a single centered variable $Z=X-E[X]$ in an interval of length $R$, define $h(t)=\ln E[e^{tZ}]$. Boundedness permits differentiation. Then $h(0)=h'(0)=0$ and

$$h''(t)=\frac{E[Z^2e^{tZ}]}{E[e^{tZ}]}-\left(\frac{E[Ze^{tZ}]}{E[e^{tZ}]}\right)^2.$$

This is the variance under weights proportional to $e^{tZ}$. Under any such weighting the support remains in the same interval. Variance is at most the mean squared distance to its midpoint, since the mean minimizes squared distance. That distance is at most $R^2/4$. Integrating twice gives $h(t)\le t^2R^2/8$ for $t\ge0$.

Independence therefore bounds $E[e^{t(Y-E[Y])}]$ by $e^{t^2D/8}$. On the upper-tail event the exponential is at least $e^{tn\alpha}$, so its probability is at most $\exp(t^2D/8-tn\alpha)$. Choosing $t=4n\alpha/D$ gives $\exp(-2n^2\alpha^2/D)$. Replacing all variables by their negatives bounds the other tail identically. Adding proves the claim.

## Exercise · Algorithm | Estimating the fraction of red balls | 未知红球比例与样本量 | 25–26

For unknown red fraction $p$ and $0<\epsilon,\delta<1$, independent uniform sampling with replacement estimates $p$ to additive error at most $\epsilon$ with failure probability at most $\delta$ using

$$T=\left\lceil\frac{\ln(2/\delta)}{2\epsilon^2}\right\rceil.$$

```
T ← ceil(ln(2/δ) / (2 × ε²))
count ← 0
repeat T times
  draw a uniformly random ball
  if it is red, increment count
  replace the ball
return count / T
```

误差减半，样本量约乘四。$\epsilon=0.1,\delta=0.05$ 时取 185 次。假设每次抽样为常数时间，总时间 $\Theta(T)$，辅助空间 $O(1)$ 个计数字，每个计数器需 $O(\log(T+1))$ 位。

### Proof

Let $X_i$ indicate red. Then $E[X_i]=p$ and the sample mean is unbiased. For $h(t)=\ln E[e^{t(X_i-p)}]$, differentiation gives $h(0)=h'(0)=0$ and $h''(t)=q(1-q)\le1/4$ where $q=pe^t/(1-p+pe^t)$. Thus $h(t)\le t^2/8$. By independence, the exponential moment of the centered sum is at most $e^{Tt^2/8}$. On the event of overestimation by at least $\epsilon$, the exponential with $t=4\epsilon$ is at least $e^{tT\epsilon}$, giving probability at most $e^{-2T\epsilon^2}$. Taking $t=-4\epsilon$ bounds underestimation identically. Requiring $2e^{-2T\epsilon^2}\le\delta$ and taking logarithms gives the displayed ceiling.

## Appendix (optional) | Weaker Hoeffding bound | 附录的对称区间证明 | 29–32

With independent $X_i\in[a_i,b_i]$, $R_i=b_i-a_i$, $D=\sum_iR_i^2>0$, $Y=\sum_i X_i$ and $\alpha>0$, the appendix proves

$$\Pr(|Y-E[Y]|\ge n\alpha)\le 2\exp(-n^2\alpha^2/(2D)).$$

中心化后把变量范围放宽到 $[-R_i,R_i]$。用两端点的连线压住凸函数，再选使指数最小的参数。放宽区间使指数系数从正文的 2 变成 $1/2$。

### Proof open

Put $Z_i=X_i-E[X_i]$. Then $E[Z_i]=0$ and $|Z_i|\le R_i$. Ignore zero ranges. For $-R_i\le z\le R_i$, convexity bounds $e^{tz}$ by the chord joining the endpoint values, with weights $(R_i+z)/(2R_i)$ and $(R_i-z)/(2R_i)$ on $e^{tR_i}$ and $e^{-tR_i}$. At $z=Z_i$ the expected weights are each $1/2$. Hence

$$E[e^{tZ_i}]\le\cosh(tR_i)\le e^{t^2R_i^2/2},$$

where comparing series uses $(2j)!\ge2^j j!$. Multiplying independent moments gives an upper bound $e^{t^2D/2}$. On $\sum_iZ_i\ge n\alpha$, the exponential is at least $e^{tn\alpha}$ for $t>0$, so the probability is at most $e^{t^2D/2-tn\alpha}$. The quadratic is minimized at $t=n\alpha/D$. Substitution yields $e^{-n^2\alpha^2/(2D)}$. Apply the same argument to $-Z_i$ and add the two probabilities.
