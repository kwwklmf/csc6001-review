Code 90% · Report 10%. Each problem has separately scored subtask groups (20%, 30%, 50%). A group's points are awarded only if every test in that group passes. Group 3 has no additional constraints.

**Report (10%).** For each problem, explain the following.

- What are the possible solutions for the problem?
- How do you solve this problem?
- Why is your solution better than others?
- Why is your algorithm correct, and what are its time and space complexities?

The maximum length is 5 pages in total.

## A4 Q1 | Iris’s Broadcast Markers · KMP 与前缀和 | 19 | 1
Programming points: 25

**1.1 Description** Iris has a broadcast transcript $T$ and a marker string $P$. Both strings use lowercase English letters. Let $n=|T|$ and $m=|P|$. Positions in $T$ are numbered from 1 to $n$.

An occurrence of $P$ starting at position $s$ occupies positions $s$ through $s+m-1$. There may be overlapping occurrences, and occurrences with different starting positions are counted separately. For each query $[L,R]$, count the occurrences that lie entirely within the inclusive interval $[L,R]$. An occurrence contributes only if its first position is at least $L$ and its last position is at most $R$.

**1.2 Input Format** The first line contains $T$, the second line contains $P$, and the third line contains the number of queries $q$. Each of the next $q$ lines contains two integers $L$ and $R$.

**1.3 Output Format** Print $q$ lines. On line $i$, print the number of occurrences entirely within the $i$-th query interval.

~~~text
Sample Input 1
abababaa
aba
5
1 8
2 6
2 4
3 5
5 6
Sample Output 1
3
1
0
1
0
~~~

**Explanation 1.** The three occurrences start at positions 1, 3, and 5. For [2,6], only the occurrence at positions 3 through 5 fits. In [2,4], neither overlapping occurrence is fully contained.

~~~text
Sample Input 2
aaaaa
aa
3
2 5
3 3
1 2
Sample Output 2
3
0
1
~~~

**Explanation 2.** Within [2,5], the occurrences start at positions 2, 3, and 4. An interval of length one cannot contain the marker.

**1.4 Data Constraints and Subtasks** $1\le n,m,q\le2\times10^5$ and $1\le L\le R\le n$. The marker may be longer than the transcript. Group 1: $n,m,q\le200$. Group 2: $n,m\le3000$ and $q\le2000$.
### Solution
**思路** 直接每次查询扫描整个文本会重复比较。每次查询都重新匹配会重复工作。先标出所有匹配的起点，再把“整段落入”翻译成起点的范围。

1. 计算模式各前缀最长相等真前后缀长度 $\pi$。逐字符扫描文本，失配时按 $\pi$ 退回。若在 $i$ 处完全匹配，给 $i-m+1$ 标 1，再退到 $\pi[m]$ 而非清零，这样允许重叠。
2. 令 $C[j]$ 是前 $j$ 个位置标记的总数，$C[0]=0$。
3. 合格起点满足 $L\le s\le R-m+1=b$。若 $b<L$ 返回 0，否则返回 $C[b]-C[L-1]$。例如第一例 $[2,6]$ 只接纳 $[2,4]$ 内的起点 3。

**答案** 预处理与扫描每次回退都消耗一次此前的增长，合计线性。总时间 $O(n+m+q)$，空间 $O(n+m)$。

## A4 Q2 | Rowan’s Label Registry · 前缀查询 | 20 | 2–3
Programming points: 25

**2.1 Description** Rowan maintains an initially empty collection of labels. Each label is a nonempty string of lowercase English letters. The collection can contain multiple copies of the same label. Process the following operations in the given order.

- `+ s` inserts one copy of $s$.
- `- s` removes one copy of $s$. A copy of $s$ is guaranteed to be present.
- `? p` queries the string $p$. For each copy of a label currently in the collection, let $s$ be that label's string. Count the copy once if $s$ is a prefix of $p$ or $p$ is a prefix of $s$.

A string is a prefix of itself. Thus when $s=p$, each stored copy contributes once. For example, suppose the collection contains one copy of `a`, one copy of `ab`, and two copies of `abc`. For the query `? ab`, `a` counts because it is a prefix of `ab`, `ab` counts because it equals the query string, and both copies of `abc` count because they start with `ab`. The answer is $1+1+2=4$.

**2.2 Input Format** The first line contains $q$. Each of the next $q$ lines gives an operation symbol, one space, and a nonempty string of lowercase English letters. At least one operation is a query.

**2.3 Output Format** Print one integer for each query on its own line, in the order of the queries.

~~~text
Sample Input 1
12
? star
+ star
+ start
+ star
+ sta
? star
? starlight
- star
? star
? startle
- start
? start
Sample Output 1
0
4
3
3
3
2
~~~

**Explanation 1.** At the first `? star` the registry is empty. At the second, `sta`, two copies of `star`, and `start` contribute. For `? starlight`, only `sta` and the two copies of `star` contribute.

~~~text
Sample Input 2
7
+ a
+ abc
+ ab
- ab
? ab
- abc
? abc
Sample Output 2
2
1
~~~

**Explanation 2.** After removing `ab`, the labels `a` and `abc` still contribute to `? ab`. After removing `abc`, only `a` remains.

**2.4 Data Constraints and Subtasks** $1\le q\le10^5$. Let $S$ be the sum of the string lengths over all operations. Then $q\le S\le10^5$. Group 1: $S\le3000$. Group 2: There are no removal operations.
### Solution
**思路** 逐个比较所有存储副本会反复读到同一前缀。把两种前缀关系拆成互斥的“严格祖先”和“自己及子树”，相等时就不会数两遍。

1. Trie 的节点存终止于此的副本数 $E$ 和经此或止于此的副本数 $P$。每次插入沿路给 $P$ 加一，末节点 $E$ 加一。删除反向操作。
2. 查询时在走下一条边**之前**累加当前的 $E$，根贡献 0。遇到缺边就返回当前和，因为没有任何词以完整查询为前缀。
3. 走完全串只加终点的 $P$。这样终点的 $E$ 也仅贡献一次。

**答案** 每个副本恰属于两类之一或都不属于。固定字母表时每次 $O(|s|)$，总时间与最坏空间 $O(S)$。

## A4 Q3 | Kei’s Emergency Power Grid · 离线并查集 | 21 | 3–4
Programming points: 30

**3.1 Description** An island has $n$ power stations, numbered 1 through $n$. Station $i$ can supply $c_i$ units of power. There are $m$ undirected cables. Each cable has a safety rating. Several cables may connect the same pair of stations, and some stations may be isolated.

For a query $(v,k)$, a cable is usable exactly when its rating is at least $k$. A station is reachable from $v$ if there is a path from $v$ to that station using only usable cables. Station $v$ is also reachable from itself. Report the number of reachable stations and the sum of their power capacities. Count each reachable station once. Each query uses the same cable network and its own rating threshold.

**3.2 Input Format** The first line contains three integers $n,m$, and $q$. The second line contains $c_1,\ldots,c_n$. Each of the next $m$ lines contains $u,v$, and $w$, representing a cable between stations $u$ and $v$ with rating $w$. Each of the next $q$ lines contains a starting station $v$ and a threshold $k$, in that order.

**3.3 Output Format** Print $q$ lines in query order. Each line contains two space-separated integers, the number of reachable stations and their total capacity. The total capacity can exceed the signed 32-bit range.

~~~text
Sample Input 1
5 6 5
4 10 0 6 8
1 2 7
2 3 5
3 1 5
3 4 3
4 5 6
1 2 8
1 5
4 7
5 3
2 9
5 6
Sample Output 1
3 14
1 6
5 28
1 10
2 14
~~~

**Explanation 1.** The figure shows the first query, $(v,k)=(1,5)$. Edge labels give safety ratings, and solid cables have ratings of at least 5. The dashed cable between stations 3 and 4 has rating 3, so only the three shaded stations are reachable from station 1. Their total capacity is $4+10+0=14$, giving `3 14`. At threshold 3, all five stations are connected. At threshold 6, station 5 can reach station 4 through the cable rated exactly 6.

~~~text
Sample Input 2
3 0 2
0 9 1000000000
3 1
1 1000000000
Sample Output 2
1 1000000000
1 0
~~~

**Explanation 2.** With no cables, each query includes only its starting station.

**3.4 Data Constraints and Subtasks** $1\le n,q\le10^5,\ 0\le m\le10^5$, and $0\le c_i\le10^9$. All station indices lie in $[1,n]$. Each cable has different endpoints. Ratings and thresholds lie in $[1,10^9]$. Group 1: $n,m,q\le200$. Group 2: At most 8 distinct query thresholds.
### Solution
**思路** 每个查询独立跑 BFS 最坏要 $O(q(n+m))$。下面用按大小合并与路径压缩。阈值越低，可用边越多。倒序处理就把删边变成只加边。

1. 电缆按 $w$ 降序，查询带原编号按 $k$ 降序。每个点单独成组，根上存大小 1 与容量 $c_i$。
2. 处理 $(v,k)$ 前，加入所有未处理且 $w\ge k$ 的边。仅在根不同时合并，两组大小、容量分别求和。同组平行边不会重复累计。
3. 写入 $v$ 所在根的两项统计，按查询原序输出。每加一条边，并查集恰好更新相应连通块。到达查询时处理的边集正好等于可用边集，故结果正确。

**答案** 总时间 $O(n+m\log(m+1)+q\log(q+1)+(m+q)\alpha(n))$，空间 $O(n+m+q)$。总容量用 64 位整数。

## A4 Q4 | Island Separation Trials · 收缩试验 | 21,22 | 4–5
Programming points: 20

**4.1 Description** A connected network has $n$ towns and $m$ undirected links, numbered 1 to $m$ in input order. Parallel links have separate IDs. A cut splits the towns into two nonempty groups. Its size is the number of original links between those groups.

For each trial, start with one group per town and visit the links in the given order. Merge the two endpoint groups whenever they differ. Skip links within a group. Stop once two groups remain. If $n=2$, stop before visiting any links.

Among the $t$ trials specified in the input, select the trial with the smallest cut size. If several trials have that size, select the earliest one.

**4.2 Input Format** The first line contains $n,m$, and $t$. Each of the next $m$ lines gives the two distinct endpoints $u_i$ and $v_i$ of link $i$. Each of the next $t$ lines contains a permutation of $1,\ldots,m$ specifying one trial.

**4.3 Output Format** On the first line, print the smallest cut size and the 1-based index of its trial. On the second line, print the number of towns in the selected group that contains town 1, followed by those town IDs in increasing order.

~~~text
Sample Input 1
6 7 3
1 2
2 3
1 3
3 4
4 5
5 6
4 6
4 1 2 5 6 3 7
1 2 3 5 6 4 7
7 6 5 3 2 4 1
Sample Output 1
1 2
3 1 2 3
~~~

**Explanation 1.** The figure shows the two groups at the end of trial 2. Edge labels are link IDs. Links 1 and 2 form $\{1,2,3\}$. Link 3 is skipped because its endpoints are already in that group. Links 5 and 6 form $\{4,5,6\}$, and the trial stops. Of the original links, only link 4 (dashed) joins the two groups, so the cut size is 1. The trial cut sizes are 2, 1, 1. Trial 2 wins the tie, giving `1 2`. The group containing town 1 gives `3 1 2 3`.

~~~text
Sample Input 2
3 4 1
1 2
1 2
1 2
2 3
4 1 2 3
Sample Output 2
3 1
1 1
~~~

**Explanation 2.** The trial merges towns 2 and 3 first and stops. Each of the three parallel links crosses the resulting cut.

**4.4 Data Constraints and Subtasks** $2\le n\le2\times10^5,\ n-1\le m\le2\times10^5,\ 1\le t\le10^4$, and $tm\le6\times10^5$. Town IDs lie in $[1,n]$. Group 1: $n\le40,m\le200,t\le5$. Group 2: $n\le600,t\le20$.
### Solution
**思路** 每次合并时把全体点重标一遍可能每轮花二次时间。下面用按大小合并与路径压缩。这里的边序已经给出，只模拟这 $t$ 次，不额外随机生成顺序。既要保存原边，也要保存最佳试验中包含 1 的一侧。

1. 每轮重建 $n$ 个单点集合。按排列读边，仅当组数大于 2 且端点不同根时合并，组数减一。剩两组后读完本轮输入但不再合并。
2. 给与 1 同根的点打标记。扫描所有原边，两个端点标记不同就加 1，每个平行边 ID 单独计数。
3. 严格小于当前最佳才更新编号、割值和标记副本，最后按编号升序输出。并查集每次执行的正是题目要求的合并，由归纳知最终两组一致。

**答案** 样例一各轮为 2、1、1，保留第 2 轮，输出 `1 2` 和 `3 1 2 3`。每轮扫描与并查集合计 $O((n+m)\alpha(n))$，总时间 $O(t(n+m)\alpha(n))$，空间 $O(n+m)$。
