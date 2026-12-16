# 摊还分析 | Amortized Analysis

## Definition | Amortized analysis | 从整段操作看最坏代价 | 3–9

For a fixed initial state and **every** legal sequence of $n$ operations, bound the total actual cost by $T(n)$. A uniform amortized bound is $T(n)/n$ per operation. Individual costs may be much larger.

空栈先压入 100 个元素，再一次全弹出。最后一次做了 100 次删除，前面却必须先付出 100 次插入。要分清四个问题。

- Worst case 问固定规模的输入中最慢要多久。
- Average case 给定输入分布，对输入取期望。
- Probabilistic analysis 在这里固定输入，对算法自己的随机选择取期望。
- Amortized analysis 对任意合法序列作保证，允许一次很贵。无需假设输入随机，资源也可以是写入次数、搬移次数等。

若事先已有 $m$ 个元素，第一步就能删掉 $m$ 个。记得交代初始状态和是否计入每次调用的固定开销。

## Example #1 · Algorithm | Stack operations and MULTIPOP | 栈与批量弹出 | 4–8

With unit cost per element pushed or popped, PUSH and a successful POP cost one each. MULTIPOP removes $r=\min(k,|S|)$ elements for integer $k\ge0$. Its running time including the test is $\Theta(1+r)$.

```
MULTIPOP(S, k)
  while S is nonempty and k > 0
    POP(S)
    k ← k − 1
```

单次最坏可达线性。把 $n$ 次都当作线性得到 $O(n^2)$，但同一个元素不能重复弹出。空栈出发总时间为 $\Theta(n)$，栈至多占 $O(n)$ 空间，循环另用 $O(1)$。可用链表或预留足够空间的数组。

### Proof

After $j$ iterations the last $j$ original elements have been removed and the remaining quota is $k-j$, with $k$ denoting the original quota. The loop stops exactly when one of the two resources is exhausted. Each removed element corresponds to a distinct earlier PUSH. Thus at most $n$ removals occur in the entire sequence, in addition to at most $n$ insertions and $n$ constant call costs. The calls themselves require $\Omega(n)$ time.

## Method | Aggregate method | 聚集法 | 9–12

Bound the total first and assign the same average bound to all operations. For a stack initially empty, at most $2n$ element actions occur in $n$ calls.

不数 MULTIPOP 的调用次数，数每次循环真正弹出了多少元素。先求整段代价，再除以操作次数，这个思路也适合按位统计和等比扩容。

### Proof

Let $p$ be the number of pushes and $q$ the total number of elements removed by POP and MULTIPOP together. The final size is $p-q\ge0$, so $p+q\le 2p\le 2n$. Dividing by $n$ gives a bound of two element actions per call. A fixed additive call cost preserves the constant bound.

## Method | Accounting method | 核算法与信用不变量 | 13–15

Assign a charge $\hat c_i$ to each operation of actual cost $c_i$. Starting with zero credit, show that every prefix leaves a nonnegative balance. Then the sum of the charges bounds the total actual cost.

把未来的删除费存在刚入栈的元素上。PUSH 收 2，支付本次 1，留下 1。POP 和 MULTIPOP 收 0，每个出栈元素用自己的 1。哪怕序列提前结束也不会透支。这里和课件一样只数元素动作。

### Proof

After $j$ calls the balance is $\sum_{i=1}^j(\hat c_i-c_i)$. Nonnegativity gives the required upper bound for every $j$. On the stack, maintain one credit on each live element. A push creates exactly that credit. Removing any $r$ elements consumes exactly their $r$ credits and preserves the invariant on all others. Thus the total actual cost is at most twice the number of pushes.

## Method | Potential method | 势能法与望远镜求和 | 16–19

Let $D_i$ be the data structure after operation $i$. Define $\hat c_i=c_i+\Phi(D_i)-\Phi(D_{i-1})$. If $\Phi(D_j)\ge\Phi(D_0)$ for every prefix $j$, the total amortized cost bounds the actual cost for each prefix.

先找出昂贵操作会消耗什么，令它决定势能。栈用高度，计数器用 1 的个数，动态表用上次扩容后积累的搬移费。若初始势能不为零且只知道势能非负，实际总成本还要加上初始势能。

### Proof

Summing the definition cancels each intermediate potential once with each sign. Therefore

$$\sum_{i=1}^j c_i=\sum_{i=1}^j\hat c_i+\Phi(D_0)-\Phi(D_j).$$

The last difference is nonpositive under the stated condition. For a stack set $\Phi(D)=|S|$. It starts at zero and never becomes negative. A push costs $1+1=2$ amortized. A pop costs $1-1=0$. A batch of $r$ pops costs $r-r=0$, even when $r=0$. Hence every sequence has total cost at most $2n$ in this model.

## Example #2 · Algorithm | Binary counter | 二进制计数器的三种分析 | 20–25

For a zero-initialized $k$-bit counter, $k\ge1$, the first $n$ increments modulo $2^k$ flip exactly $\sum_{j=0}^{k-1}\lfloor n/2^j\rfloor$ bits, fewer than $2n$ for $n>0$.

```
INCREMENT(A)
  k ← length(A)
  i ← 0
  while i < k and A[i] = 1
    A[i] ← 0
    i ← i + 1
  if i < k
    A[i] ← 1
```

从低位起连续的 1 全部归零，再把第一个 0 变成 1。课件的 $LSB_0$ 数的是末尾连续的 1，例如 01011011 有 2 个，01011111 有 5 个。四位计数器从 0 数到 8 的累计翻转数为 1、3、4、7、8、10、11、15。

单次最坏 $\Theta(k)$，若刚好为前 $n$ 次计数预留位数，则 $k=\Theta(\log(n+1))$。从已清零的计数器开始，$n$ 次自增总时间 $\Theta(n)$，摊还每次 $\Theta(1)$。计数器占 $k$ 位，辅助空间 $O(1)$ 个工作字。若计入逐位清零初始化，另需 $\Theta(k)$ 时间。

### Proof

**Correctness.** Clearing $r$ trailing ones subtracts $2^r-1$. Setting bit $r$ adds $2^r$, a net increase of one. If all bits were one, clearing them gives zero as required modulo $2^k$.

**Aggregate.** Bit $j$ flips at positive multiples of $2^j$. The sum of its flip counts over all bits is bounded by $n\sum_{j=0}^{k-1}2^{-j}=2n(1-2^{-k})<2n$.

**Accounting.** Charge two for setting a bit and zero for clearing it. Each set pays for itself and saves one credit on that bit, enough to clear it later. An increment sets at most one bit.

**Potential.** Let $\Phi$ count ones, initially zero and always nonnegative. For $r$ trailing ones without overflow, actual cost is $r+1$ and potential changes by $1-r$, giving two. On overflow the cost is $k$ and the change is $-k$, giving zero. Cancellation of successive potential changes bounds total flips by total charges.

## Exercise · Algorithm | Dynamic table doubling | 仅插入的动态表 | 26–28

An initially empty table allocates one slot on its first insertion and doubles whenever a further insertion would exceed capacity. The first $n>0$ insertions cost fewer than $3n$ elementary writes in total, counting each copied item once.

```
TABLE-INSERT(T, x)
  if T.size = 0
    allocate one slot
    T.size ← 1
  if T.num = T.size
    allocate 2 × T.size slots
    copy T.num items in order
    replace old storage and free it
    T.size ← 2 × T.size
  T[T.num] ← x
  T.num ← T.num + 1
```

插入第 1 至 9 个元素时的写入数为 1、2、3、1、5、1、1、1、9。触发扩容的是第 $2^j+1$ 次。$n$ 次插入的总时间 $\Theta(n)$，单次最坏 $\Theta(n)$，摊还 $\Theta(1)$，含临时缓冲区峰值空间 $O(n)$。

### Proof

Copying preserves the previous prefix, and after allocation there is always space for the next item. Thus each operation appends exactly its input. Let $M$ be the final capacity. It is the smallest power of two at least $n$, so $M<2n$. The old capacities copied sum to $1+2+\cdots+M/2=M-1$, interpreted as zero for $M=1$. There are also $n$ new writes, giving $n+M-1<3n$.

## Appendix (optional) | Credits and potential for TABLE-INSERT | 扩容核算与势能图 | 30–34

For insertion only, a charge of three suffices. The potential $\Phi(T)=2\,\mathrm{num}[T]-\mathrm{size}[T]$ is nonnegative at every completed operation.

图 17.3 中容量呈阶梯，元素数每次加一。刚搬完旧元素时新表恰好半满、势能为零，写入这次新元素后势能变为 2。表满时势能等于元素数，够支付一次搬移。若允许删除，半满条件可能失效，不能直接套用。

### Proof

**Accounting.** Charge three per insertion. One pays for the new write. The first insertion leaves enough to copy the sole element on the next expansion. Whenever a table of capacity $2m$ has just received $m$ old items, there are $m$ new insertions before it is full, counting the insertion that triggered the expansion. Each saves two credits, one for its own move and one for a different old item. These $2m$ credits pay for every move at the next expansion.

**Potential.** Write $q$ for occupancy and $s$ for capacity. Initially both are zero. Later $s/2\le q\le s$ because growth occurs only at fullness. The first insertion costs $1+(2-1)=2$ amortized. With fixed capacity it costs $1+2=3$. When growing from $q=s=m$ to $q=m+1,s=2m$, it costs $(m+1)+(2-m)=3$. Summing these bounds and subtracting final nonnegative potential gives total actual cost at most $3n$.
