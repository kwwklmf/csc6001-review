# 算法导论与整数乘法 | Introduction
## Course note | Assessment and teaching plan | 复习范围与作业提示 | 5, 23–24
**课件原文** “In each quiz/exam, at least one or two questions will be selected from assignments.”

课件列出的成绩占比为作业 39%、两次测验合计 20%、期末 40%、CTE 1%。建议把每道作业都练到能独立写出算法、正确性与复杂度。选自作业不保证保留所有数字或限制。

**暂定进度** 复杂度分析、算法设计范式、字符串与树、图与网络。第 9、17、25 次课为习题课，第 10、18 次为 Quiz 1、Quiz 2，第 26–27 次为复习答疑，第 28 次为期末考试。第 24 页注明安排可能调整。

## Definition | Algorithm | 算法与输入规模 | 17–22
An algorithm is a finite sequence of well-defined, computer-implementable instructions for solving a class of problems or performing a computation. A correct algorithm terminates on every valid input and produces an output satisfying the specification.

例如乘法题要求对任意合法的两整数返回它们的乘积。要比较两种乘法，应先说明规模是每个数的**位数** $n$，再数单个数字的操作。若把任意长整数相乘直接算成一步，就看不出改进在哪里。

## Algorithm | Grade-school multiplication | 竖式乘法 | 25–27
For two nonnegative $n$-digit integers in a fixed base, long multiplication takes $\Theta(n^2)$ digit operations. Accumulation into a $2n$-digit array uses $O(n)$ storage.

先看 $12\times34$。把 34 分成 4 和 30，得到 $48+360=408$。每个乘数位都要乘上被乘数的每一位。下面令 $y_j$ 从个位起算。

```text
z ← 0
for j = 0 to n−1
    row ← x times digit y[j], with carries
    add row shifted by j places to z
return z
```

### Proof
After $j$ iterations the accumulated value is $x\sum_{i=0}^{j-1} y_i10^i$. It is zero initially. The next row adds precisely $xy_j10^j$, preserving the invariant. After $n$ rows this is $xy$. There are $n^2$ single-digit products. Each row and its addition, including carry propagation, cost $O(n)$, proving the matching upper bound.

## Algorithm | Divide-and-conquer multiplication | 四次递归乘法 | 28–35
For $n$ a power of two, split $x=aB+b$, $y=cB+d$ at $B=10^{n/2}$. The four-product method still needs $n^2$ single-digit multiplications and $\Theta(n^2)$ time.

例如 $1234\times5678$ 拆成 $12\times56$、$12\times78$、$34\times56$、$34\times78$。位移只是把各块放回正确数位，原来每对数字仍然见面一次。第 32 页的两个八位数需要 $4^3=64$ 次个位乘法。

```text
Multiply(x,y,n)
    if n = 1 return x times y
    split x,y into halves a,b and c,d
    p,q,r,s ← recursively multiply
              (a,c),(a,d),(b,c),(b,d)
    return p·B² + (q+r)·B + s
```

可在开头补零到最近的二次幂。依次执行递归、及时释放临时结果时，总辅助空间 $O(n)$，其中调用栈深度 $O(\log n)$。

### Proof
A one-digit product is exact. Assuming the four smaller products are correct, expansion gives $(aB+b)(cB+d)=acB^2+(ad+bc)B+bd$, which is precisely the returned value. Termination follows by halving the digit count. Level $i$ contains $4^i$ calls of length $n/2^i$. The leaves number $4^{\log_2 n}=n^2$. The internal work is bounded by a constant times $n\sum_{i=0}^{\log_2 n-1}2^i=n(n-1)$. Along one active path the storage is proportional to at most $n+n/2+\cdots<2n$.

## Algorithm | Karatsuba integer multiplication | 三次递归乘法 | 36–40
With $x=aB+b$, $y=cB+d$, compute $p=ac$, $q=bd$, $r=(a+b)(c+d)$. Then $xy=pB^2+(r-p-q)B+q$. The running time is $\Theta(n^{\log_2 3})$ in the digit model.

为什么能省一次？只需要中间系数的**和**，不必分别求出 $ad$ 和 $bc$。上例 $p=672$，$q=2652$，$r=46\times134=6164$，中项为 $2840$，答案 $6\,720\,000+284\,000+2652=7\,006\,652$。

```text
K(x,y)
    n ← larger allocated width, including zeros
    if n ≤ 3 return direct product
    B ← 10 raised to floor(n/2)
    (a,b) ← quotient and remainder of x by B
    (c,d) ← quotient and remainder of y by B
    p ← K(a,c)
    q ← K(b,d)
    r ← K(a+b,c+d)  // reserve a carry digit
    return p·B² + (r−p−q)·B + q
```

**精度提示** 第 38 页把指数写成 1.6，是画图用的近似。准确指数为 $\log_2 3\approx1.585$。深度优先执行并复用工作区需要 $O(n)$ 额外位、$O(\log n)$ 层栈。

### Proof
Direct multiplication handles the base. For $n>3$ every subproblem has at most $\lceil n/2\rceil+1<n$ digits. By induction its result is exact. Expanding $r$ and subtracting $p+q$ leaves $ad+bc$, so the reconstruction equals the product.

In the equal-half model, the work on level $i$ is $\Theta(n(3/2)^i)$. Summing this geometric progression through height $\log_2 n$ gives $\Theta(n^{\log_2 3})$, including the leaves. For the carry digit, a child of size $m$ satisfies $m-3\le(n-3)/2$. Thus the actual height is at most $\log_2 n+O(1)$ and the size at depth $i$ is at most $3+n/2^i$. Summing $O(3^i(3+n/2^i))$ over these levels gives the same upper bound. For the matching lower bound, retain leading zeros in each half and allocate one carry digit for a sum. Every child then has at least $\lfloor n/2\rfloor$ places, so there are at least $3^{\lfloor\log_2 n\rfloor-1}$ calls near the bottom. The space bound follows by summing the decreasing block sizes along the active path.
