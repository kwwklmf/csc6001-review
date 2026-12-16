Code 90% · Report 10%. Each programming problem has three scoring groups (20%, 30%, 50%). All tests in a group must pass. Group 3 has no additional constraints.

**Report (10%).** For each problem, explain the following.

- What are the possible solutions for the problem?
- How do you solve this problem?
- Why is your solution better than others?
- Why is your algorithm correct, and what are its time and space complexities?

The maximum length is 5 pages in total.

## A2 Q1 | Mira’s Crystal Manifest · 归并统计 | 3 | 1–2
Programming points: 20

**1.1 Description**

Mira is the customs officer at a floating harbor. A merchant’s shipment contains $n$ crystals, recorded in their arrival order. The $i$-th crystal has an integer grade $a_i$. The harbor expects lower-grade crystals to appear before higher-grade ones, so an out-of-order pair requires an additional inspection. A conflict is a pair of positions (i, j) such that $1\le i<j\le n$ and $a_i>a_j$. Its inspection loss is $a_i-a_j+B$, where $B$ is a fixed handling fee, the same for every conflicting pair. Every conflicting pair contributes independently, including pairs that are not adjacent. A crystal may participate in several conflicts. Two crystals of equal grade do not conflict, even when $B>0$. Help Mira calculate the total inspection loss of the original manifest: $\mathrm{Loss}=\sum_{i<j,\ a_i>a_j}(a_i-a_j+B)$. You are not asked to rearrange the manifest or minimize its loss. If there are no conflicts, the total loss is 0. 

**1.2 Input Format**

The first line contains two integers $n$ and $B$. The second line contains $n$ integers $a_1,a_2,\ldots,a_n$ in arrival order. Each input contains one test case. 

**1.3 Output Format**

Print one integer: the total inspection loss. Print the exact value, without taking it modulo any number. A signed 64-bit integer is sufficient.

**Sample Input 1 → Output 1**

~~~
3 2
4 1 3
→ 8
~~~

The only conflicting pairs are (1,2) and (1,3). Their losses are 4−1 + 2 = 5 and 4−3 + 2 = 3, respectively. The total is 5 + 3 = 8.

**Sample Input 2 → Output 2**

~~~
4 5
2 2 2 2
→ 0
~~~

All grades are equal, so no pair is a conflict. The handling fee does not apply to equal grades.

**Sample Input 3 → Output 3**

~~~
3 0
5 3 1
→ 8
~~~

All three pairs conflict. Their losses are 5−3 = 2, 5−1 = 4, and 3−1 = 2. The total is 8, even though the handling fee is zero.

**1.4 Data Constraints and Subtasks**

$1\le n\le 2\cdot10^5,\ 1\le a_i\le 10^6$ (repeated grades allowed), $0\le B\le10^6$. Groups 1 / 2: $n\le200$ / $n\le5000$.

### Solution
**思路** 逐对比较要二次时间，归并可以一次处理整块逆序对。普通逆序对只需计数。这里每对还要算差，故归并时同时维护左半剩余元素的个数 $k$ 与和 $T$。

1. 递归处理两半，得到各自损失和有序列表。归并开始时初始化 $k,T$。
2. 若左首不大于右首，取走左首 $x$，更新 $k\gets k-1,T\gets T-x$。相同等级不计费。
3. 否则右首 $v$ 比左边全部剩余元素小。取走它并增加 $T-kv+kB$。一边空后直接拼接另一边。
4. 每对冲突在两下标首次分属左右子树时计入且只计入一次。样例 1 中 $5+3=8$。

**答案** 返回两半损失与跨半损失之和，64 位整数。每层线性归并，总时间 $O(n\log n)$，空间 $O(n)$。

## A2 Q2 | Lyra’s Signal Relays · 区间贪心 | 7 | 3–4
Programming points: 25

**2.1 Description**

Captain Lyra is restoring communication along a straight railway on a remote moon. Model the railway as a horizontal number line, with coordinates increasing from left to right: left means toward smaller coordinates, and right means toward larger coordinates. There are $n$ signal relays at fixed coordinates $x_1<x_2<\cdots<x_n$. The railway extends indefinitely in both directions. Each relay has an antenna that can be deployed to one side, but its left and right deployment lengths need not be equal. For each relay $i$, choose exactly one of the following final states: 

- Undeployed: it occupies only its anchor point $\{x_i\}$. 

- Deployed left: it occupies the closed interval $[x_i-L_i,x_i]$. 

- Deployed right: it occupies the closed interval $[x_i,x_i+R_i]$.

A relay cannot be moved, removed, shortened, or deployed in both directions. Only the final occupied positions matter; the motion used to deploy an antenna is not part of the problem.

For safety, the shortest distance between the occupied sets of any two different relays must be strictly greater than $d$. This condition also applies to undeployed relays. For example, if two non-overlapping occupied intervals are [a, b] and [c, e] with $b<c$, their distance is $c-b$, and they are compatible exactly when $c-b>d$. Overlapping or touching intervals have distance 0 and are never compatible, even if $d=0$. The input guarantees $x_{i+1}-x_i>d$ for every $1\le i<n$, so leaving every relay undeployed is always feasible. Antennas may extend to negative coordinates or beyond $10^9$; the input coordinate bounds do not restrict their final extent. Determine the maximum number of deployed relays. Each deployed relay counts as one, regardless of its direction or length. You only need to output the maximum count, not the chosen directions. 

**2.2 Input Format**

The first line contains two integers $n$ and $d$. The next $n$ lines describe relays in strictly increasing coordinate order. The $i$-th of these lines contains three integers $x_i,L_i$, and $R_i$. Each input contains one test case. 

**2.3 Output Format**

Print one integer: the maximum number of relays that can be deployed while satisfying all safety conditions.

**Sample Input 1 → Output 1**

~~~
3 1
2 2 3
6 3 4
11 5 1
→ 2
~~~

Relay 2 cannot deploy: its left interval [3,6] or right interval [6,10] would have distance exactly 1 to a neighboring anchor. Deploy relays 1 and 3 to [0,2] and [11,12], leaving relay 2 at {6}. This feasible plan deploys the maximum of two relays.

**Sample Input 2 → Output 2**

~~~
1 0
5 10 2
→ 1
~~~

There is only one relay, so there are no pairwise safety conditions. It may deploy left to [−5,5] or right to [5,7]. Either choice gives a count of 1.

**Sample Input 3 → Output 3**

~~~
4 1
2 2 1
5 3 2
10 5 2
13 4 1
→ 3
~~~

One optimal plan is left, right, undeployed, right. The occupied sets are [0,2], [5,7],{10}, and [13,14]; each consecutive gap is 3. Relay 3 can never deploy: deploying it left reaches relay 2’s anchor at 5, while deploying it right ends at 12, only distance 1 from relay 4’s anchor. Therefore a count of 3 is optimal.

**2.4 Data Constraints and Subtasks**

$1\le n\le10^5,\ 0\le d\le10^9,\ 1\le x_i,L_i,R_i\le10^9$. $x_1<\cdots<x_n$ and $x_{i+1}-x_i>d$ for $1\le i<n$. Use signed 64-bit integers for coordinate arithmetic, including expressions that add a deployment length and the safety distance. Groups 1 / 2: $n\le10$ / $n\le2000$.

### Solution
**思路** 枚举所有方向要看 $3^n$ 种配置。从左向右扫描，只需记住上一段被占用的最右端 $e$。向左打开若可行，不会比保持不动占用更多右侧空间。

1. 从 $e=-\infty$ 开始。若 $x_i-L_i-e>d$，向左开，$e=x_i$，计数加一。
2. 否则，若是最后一个或 $x_{i+1}-(x_i+R_i)>d$，向右开，令 $e=x_i+R_i$，加一。
3. 否则不展开，令 $e=x_i$。等号也不安全。
4. 证明时固定与贪心相同的前缀。左开可行就可替换当前选择而不影响后面。仅能右开时，若最优方案让当前闲置，改为右开最多挡住下一根的左开。把被挡的下一根改为闲置，至多损失一个，且它的右端点不变。于是仍有最优方案与新增前缀一致。若两侧都不可行则只能闲置。相邻区间均安全也保证更远区间安全。

**答案** 返回计数。只需向前看一根，时间 $O(n)$、额外空间 $O(1)$。三组结果分别为 2、1、3。

## A2 Q3 | Neris’s Mirror Archive · 双状态 DP | 5 | 5–6
Programming points: 25

**3.1 Description**

Neris maintains an archive with $n$ small display tablets permanently fixed in slots 1,2, . . . , n, from left to right. Tablet $i$ displays a name $s_i$, a nonempty string of lowercase English letters read from left to right. To activate the archive, the names in slot order must be lexicographically nondecreasing. Neris cannot move, swap, or remove tablets. For each tablet $i$, choose one of two processing modes: 

- Normal mode ($b_i=0$): display $s_i$ unchanged and pay no individual processing cost. 

- Mirror mode ($b_i=1$): rewrite the name with its characters in reverse order and pay $c_i$. For example, `cab` becomes `bac`.

This operation changes only the character order within one name. It neither changes the shape of a letter nor reverses the order of the tablets. For example, starting with names (ca,bb,ad) in slots (1,2,3), mirroring tablets 1 and 3 produces (ac,bb,da) in the same slots.

The apparatus processes tablets in slot order. Starting mirror processing costs $F$; it can continue across consecutive mirror-mode tablets without another startup fee. A normal-mode tablet interrupts this run. Equivalently, pay $F$ once per maximal consecutive block of mirror-mode tablets. For example, modes (0,1,1,0,1) contain two runs, [2,3] and [5,5], so their startup fees total 2F. Mirroring all tablets incurs one startup fee; leaving all tablets in normal mode incurs none.

Even when $s_i$ is a palindrome (equal to its reversal), its mode is still a choice. Assigning it mirror mode pays $c_i$ and lets it belong to the same mirror block as neighboring mirror-mode tablets. You cannot skip a normal-mode tablet while keeping a mirror block connected.

For a chosen mode sequence $b_1,\ldots,b_n$, the total cost is $\sum_{i=1}^n b_i c_i+F\cdot k$, where $k$ is the number of maximal consecutive mirror-mode blocks. Find the minimum total cost that makes the displayed strings lexicographically nondecreasing. If this is impossible, output −1. Lexicographic order. Compare two strings at their first differing character, using $a<b<\cdots<z$. If one string is a proper prefix of the other, the shorter string is smaller; for example, $ab<aba$. Equal strings are allowed next to each other. Reversing a tablet changes its characters only, not its position. 

**3.2 Input Format**

The first line contains two integers $n$ and $F$. The second line contains $n$ integers $c_1,c_2,\ldots,c_n$. The next $n$ lines contain $s_1,s_2,\ldots,s_n$, one string per line. Each input contains one test case. 

**3.3 Output Format**

Print one integer: the minimum total cost, or −1 if no valid choice of modes exists. A signed 64-bit integer is sufficient for every finite answer.

**Sample Input 1 → Output 1**

~~~
3 5
1 1 1
ca
bb
ad
→ 8
~~~

Both the first and last tablets must use mirror mode, producing ac, bb, da. Modes (1,0,1) cost 1 + 1 + 2×5 = 12. Instead, also process the palindromic middle tablet in mirror mode. Modes (1,1,1) produce the same displayed strings but cost only 1 + 1 + 1 + 5 = 8. These are the only two feasible mode sequences, so 8 is optimal.

**Sample Input 2 → Output 2**

~~~
2 4
2 3
aaa
aa
→ -1
~~~

Both strings are palindromes, so neither can change. The second  string aa is a proper prefix of aaa and is smaller. The order is therefore invalid for every choice of modes.

**Sample Input 3 → Output 3**

~~~
3 7
5 2 4
abc
abc
abd
→ 0
~~~

The original strings are already nondecreasing; the two occurrences of abc may be adjacent. Choose normal mode for all tablets. No individual cost or startup fee is charged, and costs cannot be negative.

**3.4 Data Constraints and Subtasks**

Let $S=\sum_i |s_i|$ be the total number of input characters. $1\le n\le10^5,\ n\le S\le10^5$. Every $s_i$ is nonempty and contains only lowercase English letters. $0\le c_i,F\le10^9$. A valid ordering is not guaranteed to exist. Groups 1 / 2: $n\le16,S\le200$ / $n\le2000,S\le10^4$.

### Solution
**思路** 逐个枚举模式要看 $2^n$ 种配置。反转回文串虽然不改变字符，但能连接两个镜像区间。不能只记当前显示内容，还要记付费状态。

1. 记 $t_i^0=s_i$，$t_i^1$ 为逆串。$D_i(b)$ 是合法前缀以模式 $b$ 结束的最小费用。初值 $D_1(0)=0,D_1(1)=c_1+F$。
2. 试前后两位模式 $a,b\in\{0,1\}$。仅当 $t_{i-1}^a\le t_i^b$，用下式更新，空集最小值为无穷。
   
   $$D_i(b)=\min_{a\ \mathrm{legal}}\{D_{i-1}(a)+bc_i+F[\,a=0\land b=1\,]\}.$$
3. 每个可行前缀必来自合法的前一状态，反过来相邻有序保证全局有序。只有从普通进入镜像才新增启动费，因此枚举最小值不漏不重。样例 1 用 111 比 101 少一次启动，多一次单价，费用由 12 降为 8。

**答案** $\min_b D_n(b)$，若无穷则为 $-1$。每对相邻串最多比较四次，时间 $O(S)$。DP 滚动空间 $O(1)$，保留费用与相邻串共 $O(n+\ell_{\max})$。

## A2 Q4 | Orin’s Clockwork Workshop · 分段 DP | 6 | 7–8
Programming points: 30

**4.1 Description**

Master Orin is preparing a row of $N$ clockwork stations for a festival order. Station $i$ has a positive integer ability $s_i$ and a positive integer workload $w_i$. A synchronization controller lets stations in its group share the best ability in that group. However, Orin has only $G$ controllers, and starting each controller costs $C$. Partition all stations, in their original order, into nonempty consecutive groups. The partition must satisfy both limits: 

- Every group contains at most $K$ stations. 

- Every group requires its own controller, so there are at most $G$ groups in total.

Each station belongs to exactly one group. Stations cannot be reordered, skipped, or split across groups. All groups operate simultaneously, so a controller cannot be shared or reused between groups. You may leave controllers unused: $G$ is an upper bound, not a required group count. The limit $K$ counts stations, not their total workload.

For a group consisting of stations $l,l+1,\ldots,r$, its total workload is $\sum_{j=l}^r w_j$, and its shared ability is $\max_{l\le j\le r}s_j$. Its net output is $V(l,r)=(\sum_{j=l}^r w_j)\max_{l\le j\le r}s_j-C$. The startup fee $C$ is charged once per group, not per station. Groups operate independently: their abilities and workloads do not affect other groups, and sharing ability does not change any station’s input value.

Find the maximum total net output among all partitions satisfying both limits. The maximum may be negative; all stations must still be assigned, and you must output that negative value. The input guarantees $N\le KG$, so at least one valid partition exists. 

**4.2 Input Format**

The first line contains four integers $N,K,G$, and $C$. The next $N$ lines describe the stations in their fixed order. The $i$-th of these lines contains two integers $s_i$ and $w_i$. Each input contains one test case. 

**4.3 Output Format**

Print one integer: the maximum total net output. Print the exact value, without taking it modulo any number. Use a signed 64-bit integer.

**Sample Input 1 → Output 1**

~~~
4 2 2 1
1 1
4 1
1 3
1 1
→ 10
~~~

The only valid partition is [1,2]|[3,4]: four stations must fit into two groups of size at most two. Its net output is ((1 + 1)×4−1) + ((3 + 1)×1−1) = 7 + 3 = 10. The partition [1]|[2,3]|[4] would give 15, but it requires three controllers and is not allowed. Bracketed numbers denote station indices.

**Sample Input 2 → Output 2**

~~~
4 2 3 1
1 1
4 1
1 3
1 1
→ 15
~~~

There is now one more controller. Choose [1]|[2,3]|[4], giving (1×1−1)+((1+3)×4−1)+(1×1−1) = 0 + 15 + 0 = 15. The other valid partitions score 6, 9, and 10, so 15 is optimal.

**Sample Input 3 → Output 3**

~~~
1 1 1 5
1 1
→ -4
~~~

The only station must use one controller. Its net output is 1×1−5 =−4. Leaving the station unassigned to obtain 0 is not permitted.

**4.4 Data Constraints and Subtasks**

$1\le N\le2000,\ 1\le K\le\min(N,100),\ 1\le G\le\min(N,50),\ N\le KG,\ 1\le s_i\le10^5,\ 1\le w_i\le10^3,\ 0\le C\le10^9$. Groups 1 / 2: $N\le14$ / $N\le300,K\le30,G\le20$.

### Solution
**思路** 枚举所有切点集合有 $2^{N-1}$ 种可能。限制是最多 $G$ 段，每段最多 $K$ 个。先按恰好几段记录，最后才在可用段数里选最大值。

1. 令 $D_g(i)$ 为前 $i$ 个位置恰分 $g$ 段的最优值，$D_0(0)=0$，其余不可行状态置 $-\infty$。
2. 枚举最后一段长度 $1\le h\le\min(K,i)$，从 $i$ 往前走，顺手更新重量和 $W$、最大能力 $M$。每步令 $D_g(i)$ 与 $D_{g-1}(i-h)+WM-C$ 取大值。
3. 每个分法有唯一末段。去掉它后若前缀还能改进，整体就不是最优。反向拼接任一可行前缀都给出合法方案。因此转移正确。

**答案** $\max_{1\le g\le G} D_g(N)$。不能用 0 截断负解，第三个样例必须返回 $-4$。时间 $O(GNK)$，按段数滚动并现场维护末段值时空间 $O(N)$。

