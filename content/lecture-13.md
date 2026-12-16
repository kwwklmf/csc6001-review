# 多项式时间归约 | Polynomial-Time Reduction

## Definition | Formal languages and many-one reduction | 语言与归约的方向 | 6–7, 32–34

For an alphabet $\Sigma$, the set $\Sigma^*$ consists of all finite strings, including the empty string. A language $L$ is a subset of $\Sigma^*$. A decider halts on every input, accepting exactly the strings in $L$.

$A\le_p B$ means that a deterministic polynomial-time computable function $f$ satisfies $x\in A\iff f(x)\in B$ for **every** input $x$.

把判定题的 Yes 实例收成一个集合。箭头从手里的输入指向准备调用的求解器。英文 “reduce A to B” 和 “B is reduced from A” 都表示 $A\le_p B$。只把 Yes 变成 Yes 还不够，要排除 No 被变为 Yes。

```
DECIDE-A(x)
  y ← f(x)
  return DECIDE-B(y)
```

若变换用时上界为 $p(n)$，求解器用时与空间上界为非递减函数 $T_B,S_B$，则组合时间至多 $O(p(n)+T_B(p(n)))$，空间 $O(p(n)+S_B(p(n)))$。

### Proof

The definition gives equivalence of acceptance on $x$ and $f(x)$, so the algorithm decides $A$. Since each output symbol takes time to write, $|f(x)|\le p(n)$ up to a constant factor. A polynomial bound for $B$ therefore yields a polynomial bound for $A$. Likewise, if $B\le_p C$ via $g$, then $x\in A$ iff $f(x)\in B$ iff $g(f(x))\in C$. The composition has polynomial time and proves transitivity.

## Result | Transferring hardness | 什么能沿箭头传递 | 7–8, 17–20, 33–34

If $A\le_p B$, then $B\in\mathrm P$ implies $A\in\mathrm P$, while NP-hardness of $A$ implies NP-hardness of $B$. NP-completeness of $A$ alone does **not** establish membership of $B$ in NP.

第 8 页三问依次为 Yes、不能推出、Yes。判断方向时，把自己放在想解 $A$ 的位置。如果变换本身要指数时间，即使右边给你免费答案，也得不到左边的多项式算法。

### Proof

A solver for $B$ decides $A$ after the polynomial transformation, and its input length is polynomially bounded. Conversely, if $A$ is NP-hard, every $X$ in NP reduces to $A$. Composing its map with the map to $B$ takes polynomial time and preserves yes and no instances, so $B$ is NP-hard.

For the missing membership implication, take any nontrivial NP-complete $A$ and define $B$ to contain strings $0x$ with $x\in A$ and strings $1y$ with $y$ encoding a halting program-input pair. Prefixing zero reduces $A$ to $B$. A decider for $B$ would decide halting by prefixing one. Such a decider cannot exist, since a program that loops exactly when predicted to halt on its own code contradicts the prediction when run on itself. Every NP problem is decidable by enumerating all polynomially bounded certificates. Hence $B$ need not be in NP.

## Example · Algorithm | PARTITION to KNAPSACK | 等和划分转精确子集和 | 9–12

For nonnegative integers $a_1,\ldots,a_n$ indexed by position, PARTITION asks for two complementary index sets with equal sum. The lecture's **KNAPSACK** asks for an index subset summing exactly to integer $K$, usually called **SUBSET-SUM**.

第 12 页的 “equal-size” 在这里指和相等，两个集合的元素个数可以不同。设 $S=\sum_i a_i$。若为奇数，输出固定的 No 实例（一个元素 2，目标 1）。否则沿用原数组并设 $K=S/2$。例如 5、6、7、8 的总和 26，目标 13，取 5 与 8，余下 6 与 7。

```
PARTITION-TO-KNAPSACK(A)
  S ← sum(A)
  if S is odd
    return ([2], 1)
  return (A, S/2)
```

按每次整数操作计，求和及拷贝输出的时间为 $O(n)$，辅助空间 $O(1)$ 个整数字，计入输出为 $O(n)$ 个字。若每个输入数至多 $b$ 位，每个工作字只需 $O(b+\log(n+1))$ 位。

### Proof open

If the total is odd, two integer sums cannot be equal and the fixed output is a no instance. Otherwise, an equal partition has one side summing to $S/2$. Conversely, a subset summing to $S/2$ leaves exactly $S-S/2=S/2$ on the other side. The empty subset is allowed. The construction takes $O(n)$ additions and output operations, plus constant arithmetic on the sum. A running sum needs at most the largest input bit length plus $O(\log(n+1))$ bits. Time and space are polynomial in the input length.

## Example · Algorithm | KNAPSACK to PARTITION | 用两个大数强制分组 | 13–16

Let $S=\sum_i a_i=2H$. Append $a_{n+1}=2H+2K$ and $a_{n+2}=4H$. Each side must then sum to $4H+K$.

目标是让装有 $4H$ 的那一边还差 $K$。若 $K<0$ 或 $K>S$，先输出固定 No 划分实例 [1]。若 $S=K=0$，输出 [1,1]。其他情况都用下列构造，即使 $S$ 是奇数，也只需算整数。

```
S ← sum(A)
if K < 0 or K > S
  return [1]
if S = 0
  return [1,1]
return A followed by S+2K and 2S
```

原例 $S=26,K=11$，附加 48、52，目标 63。两组为 5、6、52 和 7、8、48。第 15 页示意图把 $a_2,a_3$ 放到和为 $K$ 的一侧，那是一般示意，数值例要用 $5+6$。

计算和及拷贝输出的时间为 $O(n)$ 次整数操作，辅助空间 $O(1)$ 个整数字，计入输出为 $O(n)$ 个字。若原数与目标至多 $b$ 位，所有中间量均可用 $O(b+\log(n+1))$ 位表示。

### Proof open

The exceptional cases have the prescribed answers. Otherwise $S>0$ and $0\le K\le S$. The augmented total is $4S+2K$, so the target is $2S+K$. Given an original subset of sum $K$, pair it with $2S$. Pair its complement with $S+2K$, obtaining $(S-K)+(S+2K)=2S+K$.

Conversely, the two added items cannot be together because their sum $3S+2K$ exceeds the target. The side containing $2S$ must therefore contain original items summing to exactly $K$. Computing the sum and appending two integers uses $O(n)$ arithmetic and copying operations with a constant number of additional integer registers. The extra integers have $O(\log(S+1))$ bits, so this is a polynomial-time reduction.

## Method | Proving NP-completeness | 证明 NP 完全性的四步 | 17–20, 33

To prove a decision problem $L$ NP-complete, give a polynomial verifier with a polynomial certificate bound, choose a known NP-hard source $C$, construct $f$ from $C$ to $L$, and prove the equivalence and polynomial running time.

1. **Membership.** 交什么证书，长度多少，怎样验证，为什么真假都判对。
2. **Construction.** 保留源问题的什么信息，目标实例的参数、阈值如何确定。
3. **Correctness.** 从原解构造新解，再从任意可行新解还原原解。
4. **Cost.** 计输出规模和构造用时，数字还要计编码长度。

### Proof

For any $X\in\mathrm{NP}$, hardness of $C$ supplies a polynomial map $g$ satisfying $x\in X\iff g(x)\in C$. Correctness of the proposed transformation gives $g(x)\in C\iff f(g(x))\in L$. Polynomial running time bounds intermediate length, so $f\circ g$ is polynomial. Hence $L$ is NP-hard. The separately proved verifier condition puts $L$ in NP. These are precisely the two requirements.

## Theorem | Circuit satisfiability | 电路可满足性与验证器展开 | 21–22

CIRCUIT-SAT asks whether some assignment to the inputs of an acyclic Boolean circuit of AND, OR and NOT gates makes its designated output one. It is NP-complete.

验证给定输入时，按拓扑序计算所有门即可。对 $g$ 个门、$w$ 条连线，时间和空间均为 $O(g+w)$（计入输入端）。课件把难度证明留给课本。下方补上为什么任意多项式验证器都能变成多项式规模电路。

### Proof

For membership, the input bits form a polynomial certificate. Computing each gate after its predecessors gives its unique correct value by induction over the order. Accept exactly when the output is one.

For hardness, let $A$ be any NP language. Fix a deterministic verifier with a polynomial time bound $T(n)$ and polynomial witness bound. Encode a shorter witness by its length and padded bits, rejecting invalid lengths, so the witness input has fixed polynomial size. Enlarge $T$ to cover input lengths. A fixed single-tape verifier suffices. Multiple tapes can be stored in separate tracks with head markers and scanned in polynomial time per step.

For a fixed instance $x$, build one layer per time step, with $O(T)$ cells per layer including room for every possible head move. Each cell records its symbol and, when the head is there, the current state. The initial layer fixes $x$, leaves the witness bits free, and initializes all other cells. The next record for a cell depends only on that cell and its two neighbors since the head moves by at most one position. This fixed finite truth table has a constant-size Boolean circuit, using an OR of ANDs of literals for its true rows. Make halting states persist.

Induction on layers gives exactly the verifier computation. The final output tests for an accepting state anywhere. The circuit has $O(T^2)$ local blocks and can be written in polynomial time. It has a satisfying input exactly when $x$ has an accepted witness. This gives the reduction for every $A$ in NP.

## Definition | Formula satisfiability (SAT) | 布尔公式与赋值 | 5, 26–28

SAT asks whether some truth assignment makes a given Boolean formula true. The connectives $\land,\lor,\neg,\to,\leftrightarrow$ mean AND, OR, NOT, implication and equivalence. An implication is false only on input $(1,0)$.

第 5 页的 $(x\lor y\lor z)\land(x\lor\neg y\lor\neg z)\land(\neg x\lor y)$ 可取 $x=y=1$。第 26 页令 $x_1,x_2,x_3,x_4$ 分别为 $0,0,1,1$，则

$$((x_1\to x_2)\lor\neg((\neg x_1\leftrightarrow x_3)\lor x_4))\land\neg x_2$$

左支的蕴含为真，最外层还要求的 $\neg x_2$ 也为真。给定赋值自底向上验证，只需对每个语法树节点计算一次。

### Proof

List one bit per distinct variable. A leaf obtains its value from the certificate. At each internal node apply its Boolean operation to the child values. By structural induction the resulting value equals the truth value of the represented subformula. The root is true exactly for a satisfying assignment. This takes linear time and space in the tree size with indexed variables, proving SAT is in NP.

## Theorem · Algorithm | CIRCUIT-SAT to SAT | 每条线一个变量 | 21, 27–30

SAT is NP-complete. A circuit is satisfiable if and only if the conjunction of all gate equivalences and the output literal is satisfiable.

```
give each wire a Boolean variable
F ← output variable
for each gate with output z and operation g
  F ← F AND (z ↔ g(input variables))
return F
```

共享导线只写一次定义，防止复制整段子电路。课件左图的约束如下，最后另加单独的 $x_{10}$。

- $x_4\leftrightarrow\neg x_3$，$x_5\leftrightarrow(x_1\lor x_2)$。
- $x_6\leftrightarrow\neg x_4$，$x_7\leftrightarrow(x_1\land x_2\land x_4)$。
- $x_8\leftrightarrow(x_5\lor x_6)$，$x_9\leftrightarrow(x_6\lor x_7)$。
- $x_{10}\leftrightarrow(x_7\land x_8\land x_9)$。

左图输入 1、1、0 时后七个值为 1、1、0、1、1、1、1。右图把 $x_8$ 的 OR 改成 AND，输出 1 同时要求 $x_7=1$ 与 $x_6=1$，即 $x_4$ 既是 1 又是 0，不可满足。

设电路有 $g$ 个门、$w$ 条连线。为导线编号，构造公式时用节点引用旧子式，避免每次追加都复制整棵树。按编号为一字计，构造时间和含输出的空间均为 $O(g+w)$。

### Proof open

An assignment to the input variables verifies SAT in polynomial time by evaluating the formula bottom up. For hardness, start with a Boolean circuit. Such circuits can encode any polynomial verifier on fixed input and free certificate bits by laying out its polynomially many time steps, each with polynomially many tape cells and fixed local transition gates.

Given accepting circuit inputs, extend them to every wire by evaluating the gates. All equivalences hold and the output is one. Conversely, a satisfying assignment must give every wire its true computed value by induction in topological order. The output literal forces the circuit to accept. Each gate definition refers only to its input wires, so construction time and formula storage are linear in gates and wires measured in variable occurrences, polynomial including index bits. This proves hardness. A polynomial algorithm for SAT would therefore decide all NP languages in polynomial time.

## Reference | Karp's NP-complete problems | 课件中的 21 个问题 | 23–25

The arrows in the reduction network point from a known source problem to a target whose hardness is to be established. Each target still needs its own verifier for NP-completeness.

第 24 页从 Satisfiability 分到 3-SAT、0–1 Programming 和 Clique 等分支。第 23 页列的是判定版本，原序号如下，供识别归约来源。

1. CNF-SAT · 合取范式可满足性
2. 0–1 Integer Programming · 0–1 整数规划
3. Clique · 团
4. Set Packing · 集合打包
5. Vertex Cover · 顶点覆盖
6. Set Covering · 集合覆盖
7. Feedback Arc Set · 反馈弧集
8. Feedback Node Set · 反馈顶点集
9. Directed Hamiltonian Circuit · 有向哈密顿回路
10. Undirected Hamiltonian Circuit · 无向哈密顿回路
11. 3-SAT · 三文字可满足性
12. Chromatic Number · 色数
13. Clique Cover · 团覆盖
14. Exact Cover · 精确覆盖
15. 3-Dimensional Matching · 三维匹配
16. Steiner Tree · 斯坦纳树
17. Hitting Set · 击中集
18. Knapsack · 背包
19. Job Sequencing · 作业排序
20. Partition · 等和划分
21. Max-Cut · 最大割
