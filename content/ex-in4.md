## L25 Q1 | 开方递推 · 换元 | 25,4 | 2
Find the asymptotic complexity of the following recurrence. Express your answer using Θ-notation and give a brief justification. Note that $n^{1/\log n}=2=\Theta(1)$.

$$T(n)=T(\sqrt n)+\Theta(1)$$
### Solution
**思路** 每次开方，对数就除以二。取以 2 为底的对数，令 $m=\log_2 n$。

1. $F(m)=T(2^m)$ 满足 $F(m)=F(m/2)+\Theta(1)$。
2. 以规模不超过 2 为例，做 $k$ 次后 $m/2^k\le1$ 就停止，故需 $\lceil\log_2 m\rceil$ 次。其他固定阈值 $b>1$ 仅相差常数层。
3. 每层正的常数工作量相加，**答案**为 $\Theta(\log\log n)$。

## L25 Q2 | Zig-zag · 双状态动态规划 | 25,5,9 | 3
A sequence of numbers is called a zig-zag sequence, if the differences between successive numbers strictly alternate between positive and negative. In other words, if $[x_1,x_2,\cdots,x_n]$ is a zig-zag sequence, then it must satisfy $x_1<x_2>x_3<x_4\cdots$, or $x_1>x_2<x_3>x_4\cdots$. For example, the longest zig-zag subsequence of $[1,10,15,5,30,25,20]$ is $[1,10,5,30,25]$ and the length is 5.

- [10 marks] Given a sequence of integers, show the recursive formulation for computing the length of its longest dancing subsequence.
- [5 marks] Design a dynamic programming algorithm that computes the length of the longest dancing subsequence.
### Solution
**思路** 题中的 dancing 就是上文的 zig-zag。要知道新数能否接上，需同时记末项和最后一步的方向。

**第 1 问** 以上升、下降结束的长度分别记为 $U_i,D_i$。单个数初始化为 1。删掉上升序列的末项后，前一项更小且之前是下降或单个数。反过来这些候选都可接入。下降同理，因此

$$U_i=\max(\{1\}\cup\{D_j+1:j<i,\ x_j<x_i\}),$$
$$D_i=\max(\{1\}\cup\{U_j+1:j<i,\ x_j>x_i\}).$$

**第 2 问** 从左到右计算，依赖项都已最优。相同数不构成严格差。

~~~
ans ← 0
for i = 1..n:
    U[i] ← D[i] ← 1
    for j = 1..i−1:
        if x[j] < x[i]: U[i] ← max(U[i],D[j]+1)
        if x[j] > x[i]: D[i] ← max(D[i],U[j]+1)
    ans ← max(ans,U[i],D[i])
return ans
~~~

**答案** 示例中 $U=(1,2,2,2,4,4,4)$，$D=(1,1,1,3,1,5,5)$，最大为 5。时间 $\Theta(n^2)$，空间 $\Theta(n)$，空序列返回 0。

## L25 Q3 | 并查集 · 最早全连通 | 25,21 | 4
Given a social network containing $N$ members and a log file containing $M$ timestamps at which times pairs of members formed friendships, design an algorithm to determine the earliest time at which all members are connected (i.e., every member is a friend of a friend of a friend … of a friend). Assume that the log file is sorted by timestamp and that friendship is an equivalence relation. The running time of your algorithm should be $O(M\log N)$ or better and use extra space proportional to $N$.
### Solution
**思路** 日志只加边，不删边。只需知道不同连通块还剩几个。

1. $N=1$ 初始连通。$M<N-1$ 时不可能，因为每条边最多合并两个分量。
2. 初始化 $N$ 个单点集合。按时间处理 $(t,u,v)$，找到根，若不同则把小树连向大树，计数减一。同根时跳过。
3. 每次处理都与加边引起的分量变化一致，第一次数到 1 就返回 $t$。同一时戳内的顺序不影响返回的时间。

**答案** 首次剩一组的时间，扫完仍有多组则返回 NEVER。节点深度每增 1，所属树至少翻倍，高度至多 $\log_2 N$。预检后总时间 $O(M\log N)$，空间 $O(N)$。

## L25 Q4 | BST 的中位数与删除 | 25 | 5
Given a binary search tree with root node $T$ where the total number of nodes is an odd number, find which value is the **median** value, and delete that value. Assume that for each node $p$, we can access its left child and right child by `p.leftChild` and `p.rightChild` respectively, and access its key value by `p.key`. Design an algorithm to solve the above problem and show its main steps.
### Solution
**思路** 题目没给子树大小。中序遍历本身就按大小输出，所以不需要排序或保存整个数组。

1. 遍历计数得 $n$。再按左、根、右访问，第 $(n+1)/2$ 个节点 $p$ 左右各有 $(n-1)/2$ 个中序位置。保存其旧键，并保留父链接。
2. 若最多有一个孩子，用该孩子或空指针替换 $p$，必要时更新根。
3. 若有两个孩子，找到右子树最左节点 $q$，复制其键给 $p$，将 $q$ 的父链接换成 $q$ 的右孩子。$q$ 没有左孩子，且是比原中位数大的最小键，替换后仍有序。

**答案** 返回旧键和新根，时间 $O(n)$、栈空间 $O(h)$。只有一个节点时新根为空。

## L25 Q5 | 压缩字典树、后缀树与重复子串 | 25,20 | 6
String processing:

(1) Given a set of strings $S=\{abc,abd,ca,ab\}$, please draw the compressed trie tree including all the strings in $S$.

(2) Given a string $S=$ “`xabxa$`”, please draw the suffix tree for it.

(3) Given a string $S$ (say, human genome) with $n$ characters, how to efficiently find all the substrings appearing at least $c$ times ($c$ is a constant larger than 2)?
### Solution
**(1)** 共同开头 `ab` 可以共享一条边，但它本身也是一个词，要标记词尾。星号表示词尾。

~~~
root
├─ ab*
│  ├─ c*
│  └─ d*
└─ ca*
~~~

**(2)** 每片叶子是一个起点。第 1、4 个后缀共享 `xa`，第 2、5 个后缀共享 `a`。按下一字符分开，其余一路压缩。

~~~
root
├─ $       [6]
├─ a
│  ├─ $    [5]
│  └─ bxa$ [2]
├─ bxa$    [3]
└─ xa
   ├─ $    [4]
   └─ bxa$ [1]
~~~

**(3)** 每次出现对应一个以后缀起点标记的叶子。添加唯一结束符后建树，后序计算每个节点的叶数、任一叶的位置 $i$，并记录根到节点的字符深度 $d$。边 $(u,v)$ 途中没有分支。若 $v$ 的叶数至少为 $c$，就输出起点 $i$ 以及长度区间 $[d(u)+1,d(v)]$。区间中每个长度对应一个不同的合格串，反之每个合格串恰落在一段中。

**答案** 固定字母表、线性建树时，压缩输出 $O(n)$ 时间空间。若要逐串列出 $K$ 个起点长度对则需 $O(n+K)$ 时间，逐字符打印还需加上总长度。

## L25 Q6 | 最大流 · 单边容量增加 1 | 25,23 | 7
Let $G=(V,E)$ be a flow network with source $s$, sink $t$ and integer capacities. Given a maximum flow in $G$, suppose that the capacity of a single edge $(u,v)$ in $G$ is increased by 1. Give an $O(V+E)$ time algorithm to update the maximum flow.
### Solution
**思路** 旧流仍可行，旧最小割最多贵 1。原来若流值是 $F$，现在的上界就是 $F+1$。

1. 用旧流构建残量图，正向余量 $c-f$，反向余量 $f$。给 $u\to v$ 的正向余量加 1。
2. BFS 从源到汇，仅走正残量弧。若无路，可达集出边全满、入边流为零，旧流等于该割容量，仍最优。
3. 若找到路且给的是整数最大流，每条余量至少 1。沿路正向加 1、反向减 1，保持内部流守恒，达到上界。

**答案** 一次建图、一次搜索、一次回溯，时间空间均 $O(|V|+|E|)$。**条件补充** 整数容量保证存在整数最大流，常规从零开始的整数增广满足这一点。若给的是任意分数流，找到路径仍足以判定最优值增 1，但单条路径容量可能不到 1，不能直接全加 1。

**反例** 所有容量为 1。两条支路 $s\to a\to u$ 和 $s\to b\to u$ 各送半单位，共用 $u\to t$ 送 1。末边扩到 2 后，仍需两条路各增半单位才能达到 2。
