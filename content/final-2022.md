# DDA6050/CSC6001: Analysis of Algorithms
Final Exam (close book)

Time: 18:30 pm - 20:20 pm, December 15, 2022

## 1 | 渐近与递推 | 15 | 1 | 2,4
1\. [15 marks] Asymptotic notations and recurrence relation.

### 1
(1) [4 marks] Explain the definitions of the asymptotic notations O and Ω.
#### Short
For eventually nonnegative functions, $f=O(g)$ iff there exist $c>0,n_0$ such that $f(n)\le c g(n)$ for all $n\ge n_0$. For $f=\Omega(g)$ replace $\le$ by $\ge$.
#### Detail
In full, $0\le f(n)\le c_1 g(n)$ must hold eventually for the upper bound, and $0\le c_2g(n)\le f(n)$ must hold eventually for the lower bound. Each bound may use its own positive constant and threshold, fixed independently of $n$. If both hold, then $f=\Theta(g)$.
### 2
(2) [11 marks] Given a recurrence $T(n)=T(n/2)+T(n/4)+T(n/8)+n$, solve it by giving a tight upper bound of the form $T(n)=O(f(n))$ for an appropriate function $f$, as if you are using Θ notation, but you do not need to prove it.
#### Short
$T(n)=O(n)$, tightly $\Theta(n)$.
#### Detail
Take constant positive base costs below a fixed cutoff. The root alone costs $n$. At any level, children have at most $1/2+1/4+1/8=7/8$ of their parents' total size. Thus internal work is at most $n\sum_{j\ge0}(7/8)^j=8n$. Each internal node has cost at least a positive constant, so there are $O(n)$ internal nodes. A tree with three children per internal node has $2I+1$ leaves for $I$ internal nodes, by counting edges. Leaves therefore cost $O(n)$ as well.

## 2 | 最可靠路径 | 15 | 1 | 7,5
2\. [15 marks] Given a directed graph $G=(V,E)$, where each edge $(u,v)$ is associated value $r(u,v)$, which is a real number in the range $(0,1]$ that represents the reliability of a communication channel from vertex $u$ to vertex $v$. We can interpret $r(u,v)$ as the probability that the channel from $u$ to $v$ will not fail, and assume that these probabilities are independent. Design an efficient algorithm to find the most reliable path between two arbitrary vertices $x$ and $y$.
### 1
(1) [8 marks] Show your key ideas using a few sentences.
#### Short
Independence gives $R(P)=\prod_{e\in P}r(e)$. Set $w(e)=-\ln r(e)\ge0$. Since $\sum_{e\in P}w(e)=-\ln R(P)$, a shortest path from $x$ to $y$ under $w$, found by Dijkstra's algorithm, maximizes reliability.
#### Detail
Deleting cycles cannot decrease a path's reliability, since each discarded factor is at most one. It thus suffices to consider simple paths. Taking negative logarithms reverses the product order and makes every edge length nonnegative.

Every finite tentative distance is the length of an actual path. Suppose the next extracted vertex $u$ had a shorter path. Take the first unsettled vertex $v$ on that path. Its predecessor was settled with the correct distance by induction, so relaxing their edge gave $v$ a key at most the length through $v$. Nonnegative remaining lengths make this less than the key of $u$, contradicting minimum extraction. Initially $x$ has distance zero, so induction proves the claim. The predecessor chain realizes the computed distance.
### 2
(2) [5 marks] Write the pseudocodes of your algorithm.
#### Short
~~~
d[*] ← ∞, pred[*] ← nil
d[x] ← 0
Q ← indexed min-heap(V,d)
while Q is not empty:
  u ← extractMin(Q)
  if d[u] = ∞ or u = y: break
  for (u,v) in out[u] with v in Q:
    z ← d[u] − ln r(u,v)
    if z < d[v]:
      pred[v] ← u
      decreaseKey(Q,v,z)  // updates d[v]
if d[y] = ∞: return NO PATH
return reverse(chain(y,pred))
~~~
#### Detail
The chain starts at $y$ and follows predecessors until reaching $x$. Reversing it produces the directed path. The reliability, if requested, is $\exp(-d[y])$. The empty path at $x=y$ has reliability 1. Strict improvement and relaxing only to unsettled vertices avoid predecessor cycles even on edges with reliability 1.
### 3
(3) [2 marks] Analyze the time complexity using O notation.
#### Short
$O((|V|+|E|)\log |V|)$ time with adjacency lists and an indexed binary heap.
#### Detail
Building the heap costs $O(|V|)$. There are at most $|V|$ extractions and $|E|$ key decreases, each costing $O(\log |V|)$. Edge scans are linear and reconstruction takes at most $|V|$ steps. Auxiliary space is $O(|V|)$ beyond the graph, assuming constant-time edge arithmetic.

## 3 | 两种树与反向子串 | 15 | 1 | 20
3\. [15 marks] String processing by using the trie tree and suffix tree.
### 1
(1) [4 marks] Given a string $S_1=$ `yabcxycba$`, draw the suffix tree for it.
#### Short
Edge labels with 1-based leaf indices:

~~~text
root
├─ $           [10]
├─ a
│  ├─ $         [9]
│  └─ bcxycba$  [2]
├─ b
│  ├─ a$        [8]
│  └─ cxycba$   [3]
├─ c
│  ├─ ba$       [7]
│  └─ xycba$    [4]
├─ xycba$       [5]
└─ y
   ├─ abcxycba$ [1]
   └─ cba$      [6]
~~~
#### Detail
Group suffixes by the first character. Only `$` and `x` start a single suffix each. The pairs beginning with `a`, `b`, `c` and `y` split immediately after the first character because their second characters differ. Compress every remaining unary chain into one edge. Concatenating the labels down to leaf $i$ gives exactly $S_1[i..10]$.
### 2
(2) [4 marks] Given a string $S_2=$ `abcabab$`, draw the compressed trie tree for all its prefixes.
#### Short
~~~
root
 └ a*
   └ b*
     └ c*
       └ a*
         └ b*
           └ a*
             └ b*
               └ $*
~~~

Each star marks a word end. Mark the root too if the empty prefix is included.
#### Detail
The dictionary is `a`, `ab`, `abc`, `abca`, `abcab`, `abcaba`, `abcabab`, `abcabab$`. Every proper nonempty prefix is both a word and an ancestor. No unary **nonterminal** remains to compress. An alternative representation stores a single edge `abcabab$` with terminal offsets 1 through 8.
### 3
(3) [7 marks] Given a string $S$ of length $n$, describe an $O(n)$-time algorithm to find the longest substring $T$ that occurs both forwards and backwards in $S$. For example, for the above string $S_1$, it should return $T=$ `abc` since it occurs both forwards and backwards in $S_1$ and no longer such string exists. Your algorithm must use suffix trees or generalized suffix trees. You can assume that a suffix tree for a string of $n$ characters can be built in $O(n)$ time.
#### Short
Build a generalized suffix tree for $S$ and its reversal with distinct fresh terminators. Color leaves by source and union the colors bottom-up. Return the path label of a two-color node of maximum **string depth**. A match in the reversal is a reversed occurrence in $S$. An interior point of an edge has the same leaves as its lower endpoint, so a longest match ends at a node. Time and space are $O(n)$.
#### Detail
Write $R=\operatorname{rev}(S)$. The equality $T=R[i..j]$ holds exactly when $\operatorname{rev}(T)=S[n-j+1..n-i+1]$. We therefore seek a longest common substring, with no requirement that its two occurrences coincide.

Build a suffix tree of the concatenation with a fresh separator and a different final marker. Ignore leaves starting at a marker. Mark the remaining suffixes by their starting string. A shared path cannot contain a unique marker. During DFS add each edge's interval length to the parent depth, propagate two Boolean flags upward, and keep one start in $S$ for each possible answer. Every common substring is a prefix of two differently colored suffixes. Moving from an implicit locus to the lower endpoint preserves these suffixes, hence the deepest mixed node gives an optimum. Return the indicated slice of $S$ once. There are linearly many edges and each is processed in constant time. For the sample, positions 2–4 give `abc` and 7–9 give `cba`.

## 4 | 最大流与瓶颈边 | 25 | 1–2 | 23,25
4\. [25 marks] Consider the following flow network (the numbers are edge capacities).

![S→A 7, S→B 6, A→C 4, A→D 2, B→C 2, B→D 3, C→T 9, D→T 5](network.svg)

$SA=7,\ SB=6,\ AC=4,\ AD=2,$ $BC=2,\ BD=3,\ CT=9,\ DT=5$.
### 1
(1) [5 marks] Find the maximum flow $f$ and a minimum cut.
#### Short
$(f_{SA},f_{SB},f_{AC},f_{AD})=(6,5,4,2)$ and $(f_{BC},f_{BD},f_{CT},f_{DT})=(2,3,6,5)$. The flow value and the capacity of the cut $\{S,A,B\}\mid\{C,D,T\}$ both equal 11, proving optimality.
#### Detail
The four arcs leaving $\{S,A,B\}$ have capacity $4+2+2+3=11$. Summing flow conservation on the source side cancels internal edges, so the net flow across any cut is the flow value and cannot exceed that cut's capacity. Saturate these four edges. The required inflows at $A,B$ are $4+2=6$ and $2+3=5$, within 7 and 6. The required outflows at $C,D$ are $4+2=6$ and $2+3=5$, within 9 and 5. This feasible flow attains the upper bound.
### 2
(2) [5 marks] Based on the above maximum flow, please draw the residual graph $G_f$ (along with its edge capacities).
#### Short
![Positive residual capacities](2022-residual-network.svg)

$SA:1,\ AS:6,\ SB:1,\ BS:5,$ $CA:4,\ DA:2,\ CB:2,\ DB:3,$ $CT:3,\ TC:6,\ TD:5$.
#### Detail
For each original edge $uv$, insert a forward residual arc of capacity $c_{uv}-f_{uv}$ and a reverse arc of capacity $f_{uv}$, omitting zeroes. For instance, $SA$ contributes 1 forward and 6 backward. Each middle edge and $DT$ contribute only a reverse arc. The source now reaches $A$ and $B$ but neither can move forward to $C$ or $D$.
### 3
(3) [5 marks] An edge of a network is called a bottleneck edge if increasing its capacity results in an increase in the maximum flow. List all bottleneck edges in the above network.
#### Short
$A\to C$ and $B\to C$ only. The residual vertices reachable from $S$ are $\{S,A,B\}$ and those able to reach $T$ are $\{C,T\}$.
#### Detail
There is one unit of spare capacity from $S$ to each of $A,B$ and three units from $C$ to $T$. Increasing either listed capacity by one enables a unit augmentation. Increasing $AD$ or $BD$ does not help because $D$ cannot reach $T$ along residual arcs. For all other arcs either the tail is unreachable or the head cannot reach $T$, so no augmenting path is created.
### 4
(4) [5 marks] Give a very simple example (with at most five vertices) of a network which has no bottleneck edges.
#### Short
$s\xrightarrow{1}u\xrightarrow{1}t$. Increasing either capacity alone leaves the other at 1, so the maximum remains 1.
#### Detail
The unit flow on both edges is feasible. The cuts with source sides $\{s\}$ and $\{s,u\}$ each have capacity 1 and share no crossing edge. Any single increase leaves one of these bounds unchanged.
### 5
(5) [5 marks] Given an efficient algorithm to identify all bottleneck edges in a network.
#### Short
Compute a maximum flow. In its positive residual graph, find $R$ reachable from $s$ and $B$ reaching $t$ by forward and reverse searches. Output each original $uv$ with $u\in R,v\in B$. An increase enables augmentation exactly when the new arc joins such a prefix and suffix. Extra time is $O(|V|+|E|)$.
#### Detail
There is no old augmenting path, since sending its minimum positive residual capacity would improve the flow. Increasing $c(u,v)$ changes only the forward residual capacity for that edge. Any new simple augmenting path must use it, so both surrounding paths already existed. Conversely, joining the two old paths with the new capacity gives a positive residual walk from $s$ to $t$, which contains an augmenting path. If none exists, all original edges leaving the new reachable set are saturated and all entering flows are zero. The unchanged flow then equals a cut capacity and remains optimal.

Build both adjacency directions, run two graph searches and scan the original edges once. This takes linear time and space in addition to one maximum-flow computation.

## 5 | 复杂度类与双向归约 | 15 | 2 | 12,13
5\. [15 marks] Consider the definitions of two well-known NP-complete problems:

**Knapsack**: Given a set $\{a_1,\ldots,a_n\}$ of non-negative integers, and an integer $K$, decide if there is a subset $P\subseteq[1,n]$ such that $\sum_{i\in P} a_i=K$.

**Partition**: Given a set of $n$ non-negative integers $\{a_1,\ldots,a_n\}$, decide if there is a subset $P\subseteq[1,n]$ such that $\sum_{i\in P} a_i=\sum_{i\notin P} a_i$.
### 1
(1) [5 marks] What are P class and NP class? If P != NP, please use several circles to show the relationships between the classes of P, NP, NP-hard and NP-complete.
#### Short
P consists of decision problems solvable in deterministic polynomial time. NP consists of decision problems whose yes-instances have polynomial-length certificates verifiable in deterministic polynomial time. If P ≠ NP, $\mathrm{P}\subsetneq\mathrm{NP}$ and $\mathrm{NP\text{-}complete}=\mathrm{NP}\cap\mathrm{NP\text{-}hard}$, disjoint from P.

![P inside NP and outside NP-hard, with NP-complete in the intersection](complexity-classes.svg)
#### Detail
A verifier accepts some certificate exactly on yes-inputs. A polynomial-time decider can ignore the certificate, hence P is contained in NP. NP-hard means that every language in NP reduces to the problem by a polynomial-time many-one reduction. An NP-hard problem in P would let us decide every NP language in polynomial time by first reducing and then deciding, contrary to the assumption. Hardness alone does not require membership in NP.
### 2
(2) [10 marks] Show that the Knapsack problem can be reduced to the Partition problem in polynomial time, and the Partition problem can also be reduced to the Knapsack problem in polynomial time.
#### Short
Let $S=\sum_i a_i$. For Knapsack, map $K\notin[0,S]$ to the no-instance $[1]$. Otherwise append $S+1$ and $2K+1$. The half-sum is $S+K+1$. Both new items together exceed it, so they split. The side containing $S+1$ needs exactly $K$ in old items, and any such subset works.

For Partition, output the same items with target $S/2$ if $S$ is even, and a fixed no-instance $([2],1)$ otherwise. A half-sum subset and its complement have equal sum. All operations take polynomial bit time.
#### Detail
The problem called Knapsack here is exact subset sum on indexed items. The additions yield total $2S+2K+2$. If the original subset sums to $K$, put it with $S+1$ and put its complement with $2K+1$. Both sides sum to $S+K+1$. Conversely, the added items sum to $S+2K+2>S+K+1$. Since all entries are nonnegative, these items cannot lie together. Removing the first added item from its side leaves exactly the required subset. This handles $K=0$, $K=S$ and equal added values as separate indices.

For the other direction an equal partition implies an even total and a half-sum subset. Any such subset leaves the other half to its complement. With maximum input bit length $b$, a sum needs at most $b+\lceil\log_2(n+1)\rceil+O(1)$ bits. Neither reduction iterates up to the numerical sum.

## 6 | 装箱与近似比 | 15 | 2 | 15,17
6\. [15 marks] Given a set $S$ with $n$ items where each item $i$ has $size(i)\in(0,1]$, compute the minimum number of unit-sized (size 1) bins that can hold all $n$ items. Of course, for each bin, the summarized size of its items will be at most 1.
### 1
(1) [3 marks] Given a set $S$ of items whose sizes are $\{0.5,0.1,0.1,0.1,0.5,0.4,0.5,0.4,0.4\}$, what is the minimum number of unit-sized bins to hold these items? Please show the items in each bin (you can draw a figure).
#### Short
Bins 1, 2 and 3 each contain $(0.5,0.4,0.1)$. Total size is 3, so three bins are necessary and sufficient.
#### Detail
Use indices $(1,6,2)$, $(5,8,3)$ and $(7,9,4)$. Every index occurs exactly once and each load is one. A unit bin cannot hold more than one unit of total size, so two bins cannot suffice.
### 2
(2) [12 marks] The following is an algorithm, which processes items one-by-one, creating new bins if an item cannot fit into existing bins. Will it give the optimal solution to the above problem?

(a) If yes, please explain why in details.

(b) If no, please give a counter example and analyze its approximation ratio.

~~~
B → ∅  ▷ Collection of bins
for i ∈ {1,…,n} do
  if size(i) ≤ size(b) for some bin b ∈ B then
    size(b) ← size(b) − size(i)    ▷ Put item i to existing bin b
  else
    B ← B ∪ {b′}, where size(b′) = 1 − size(xᵢ)
  ▷ Put item i into a fresh bin b′
  end if
end for
return B
~~~
#### Correction
Read the initialization as $B\gets\varnothing$ and $size(x_i)$ as $size(i)$. For a bin, `size` denotes remaining capacity. No rule for choosing among fitting bins is specified.
#### Short
**No (b).** In the given order the loads are $0.8,0.9,0.9,0.4$, so the algorithm uses 4 bins instead of 3. For any two final bins $i<j$, the first item in $j$ did not fit in $i$, hence $L_i+L_j>1$. Summing over all pairs gives $(m-1)W>m(m-1)/2$ for $m\ge2$. Thus $m<2W\le2\,OPT$, a factor-2 guarantee. One bin is trivial.
#### Detail
The first four items share a bin. The next two pairs each fill a new bin to 0.9. The final 0.4 fits none of the three. This gives ratio $4/3$ on the sample.

Let $W$ be the total size. Loads never decrease. Each pair inequality holds even if several earlier bins could have been selected on other steps, because a new bin is opened only when **none** fits. Each load occurs in exactly $m-1$ pairs, proving the bound. For nonempty inputs the integer bound is $m\le 2OPT-1$.

The uniform factor is tight over the choices permitted. Present $2k$ repetitions of $(1/2,1/(2k))$, $k\ge2$. Always choose a fitting bin with the most space. Each half opens a new bin, and each small item enters that newest bin. Earlier bins have less than half a unit left. This uses $2k$ bins. Pair the halves in $k$ bins and put all the small items in one bin. Total size is $k+1$, proving optimality. The ratio tends to 2. This does not claim tightness for each fixed tie rule.
