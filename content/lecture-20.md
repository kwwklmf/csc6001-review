# 字典树与后缀树 | Trie Tree and Suffix Tree

## Definition | Trie, digital tree or prefix tree | 前缀树与自动补全 | 3–6

For a fixed alphabet $\Sigma$, a trie stores a set of strings. Each node represents the string spelled by the root-to-node path, stores a terminal bit indicating membership, and has at most one outgoing edge per character. The root represents the empty string.

一条路径代表一个前缀，终止标记才说明它本身是词。例图中的 `stock` 与 `stop` 共享 `sto`。查 `sto` 时，沿路径能到达并不代表集合里有这个单词。自动补全先走到这个节点，再遍历子树中所有带终止标记的节点。

### Proof

Each next character chooses at most one child, so a prefix determines a unique path. All descendants extend that path and hence share the prefix. Every stored extension must pass through that node. Enumerating its terminal descendants, including the node itself when marked, reports exactly the completions. For a fixed alphabet the work is linear in the prefix length, the visited subtree size and the output length, with a stack bounded by tree height.

## Algorithm | Trie lookup, insertion and deletion | 查找、插入、删除 | 7–8

With direct child arrays and fixed alphabet, all three operations take $O(|w|+1)$ time for a key $w$. A trie of $N$ nodes uses $\Theta(N|\Sigma|)$ words in this representation.

```
Walk(w, create):
    v = root
    for c in w:
        if child[v,c] is missing:
            if not create: return null
            child[v,c] = new node
        v = child[v,c]
    return v
Lookup(w): v = Walk(w,false)
           return v ≠ null and v.terminal
Insert(w): Walk(w,true).terminal = true
Delete(w):
    v = Walk(w,false)
    if v is null or not v.terminal: return
    v.terminal = false
    while v ≠ root and v has no children and not v.terminal:
        remove v and move to its former parent
```

查找只与词长有关。删 `stock` 可以剪去 `k`、`c`，到 `sto` 必须停下，因为 `stop` 还在。若某节点本身代表另一个完整单词，即使已无子节点也不能删。

### Proof

After reading each character, Walk is at the node spelling the consumed prefix or has detected that no stored key has this prefix. Insertion creates exactly the missing part and marks only its endpoint. Deletion unmarks only the requested key and removes only nodes serving no remaining key. Each path edge is traversed at most twice. Parent pointers allow constant temporary space, otherwise storing the return path takes $O(|w|)$ space. Initializing each new child array costs $O(|\Sigma|)$, constant under the stated assumption.

## Method | Compressed trie | 压缩单分支路径 | 9–10

Replace a maximal chain of nonterminal single-child nodes by one edge carrying the concatenated label. Retain all branching, root and key-end positions. Outgoing labels still begin with distinct characters.

```
pick the edge by its first letter
compare its label with the remaining key
if inserting and a mismatch or key end occurs inside:
    split at the common prefix
    retain the old tail and add the new end
```

例图 `s` 之后可以直接写 `ell`，也可走 `to` 再分为 `ck`、`p`。若把 `sto` 插入，必须在对应位置留下终止标记。查整词时停在边中间不算命中，查前缀则可以。

### Proof

A removed node admits only one continuation and cannot end a key. Concatenation therefore preserves every complete key and creates none. Splitting reverses this transformation before a new branch or terminal is needed. Successful comparisons consume input characters once and the first mismatch stops lookup, so time is $O(|w|+1)$ for fixed alphabet. For $k$ stored keys, at most $k$ terminal nodes and fewer than $k$ branching nodes are needed, plus the root. Edge labels must be counted separately unless represented by constant-size references into retained strings.

## Definition | Suffix trie, suffix tree and generalized suffix tree | 后缀索引、终止符与广义树 | 11–16

Append a unique terminator to the text and count it in $n$. The suffix trie stores all $n$ nonempty suffixes as keys with their starting positions as values. Its compressed form is the suffix tree. The path-label of a node is the concatenation of the edge labels from the root. Its **string depth** counts characters, not edges.

课件示例用 `$` 作终止符。`acacag$` 的后缀依次为 `acacag$`、`cacag$`、`acag$`、`cag$`、`ag$`、`g$`、`$`。经过标签 `a` 和 `ca` 到达路径标签 `aca`，下面的叶子是 1、3。

A generalized suffix tree stores the suffixes of several strings with distinct terminators. Label each leaf by both the document and the offset. 例如 `acgat#` 与 `cgt$` 可共用前缀节点，遇到结束符便停止，避免把跨文档的片段当成匹配。

### Proof

No two suffixes coincide or stand in a proper prefix relation because each ends in a symbol occurring only at its end. Thus each suffix ends at a distinct leaf. In a generalized tree, distinct terminators enforce the same separation across documents.

## Result | Suffix-tree size and representation | 节点上界与存储成本 | 12–15, 23

For a terminated text with $n\ge2$, a suffix tree has $n$ leaves, at most $n-1$ internal nodes and at most $2n-2$ edges. Each edge label can be represented by two text indices. Fixed-array transitions use $O(n|\Sigma|)$ words, linear for a constant alphabet.

叶边一直延伸到终止符，只记起点就够了。线性空间的常数也很重要。p.23 用约 28 亿个字符估算，仅约 56 亿个 4 字节指针就需约 22 GB，另有边标签、后缀链接和叶编号。若实际复制边上的长串，不能再用节点个数推断总空间。

### Proof

Let $I$ count internal nodes. The tree has $I+n-1$ edges since every nonroot node has one parent. Every internal node has at least two children after compression, so $I+n-1\ge2I$. This gives $I\le n-1$ and at most $2n-2$ edges. Each label occurs on a suffix path and hence is a text interval. Storing its endpoints requires constant words. Providing one pointer per character at each node yields the stated space.

## Algorithm | Suffix-tree construction | 逐条插入后缀 | 17

The lecture's direct construction inserts suffixes in order $n,n-1,\ldots,1$ into a compressed trie. It takes $O(n^2)$ time and $O(n)$ words for a fixed alphabet and interval labels.

```
create a root
for i = n down to 1:
    follow the longest matching part of S[i..n]
    split an edge at the first mismatch if needed
    attach the remaining interval as a leaf edge
    label the leaf i
```

逐条从根比较最易手算。终止符保证每次都能分出新叶。课件另列 Weiner、McCreight、Ukkonen 等线性构造方法，Ukkonen 支持在线处理。使用线性建树时间时要写明采用了更快的构造法。

### Proof

Inductively the tree initially represents precisely the previously inserted suffixes. Splitting an edge preserves all old path-labels. Attaching the unmatched tail adds exactly the new suffix. Every comparison either consumes a character or ends the insertion, and each split uses constant-size labels. Summing the lengths gives at most $1+2+\cdots+n=n(n+1)/2$ character examinations up to constant factors. Each insertion adds a leaf and at most one branch, so the space is linear.

## Method · AI 补充 | Linear construction by suffix links | 线性建树为什么可行 | 17

For a constant alphabet, a McCreight-style construction inserts suffixes in increasing order of start and reuses their overlap. A suffix link maps an internal path-label $aX$ to $X$, where $a$ is its first letter. The root links to itself.

```
insert suffix 1
for i = 1 .. n-1:
    u = parent of leaf i
    if u has no link:
        v = parent of u
        start at link[v]
        skip the label of edge (v,u)
        omit its first letter if v is root
        split an edge if the target lies inside it
        set link[u] to the target
    continue suffix i+1 at link[u]
    compare until mismatch, split if needed, add leaf
```

“跳过”指已知这段存在，所以按首字母选边、按边长跳过中间字符。只有越过已知部分才逐字比较。此处补足 p.17 提及的线性上界，手算时仍可用上一节方法。

### Proof

Let $u$ be the parent of leaf $i$. If nonroot, its label $aX$ is shared with some earlier suffix $j<i$. Thus $X$ already occurs on suffix $j+1\le i$, and suffix $i+1$ shares it. If the endpoint is implicit, the continuations of suffixes $j+1$ and $i+1$ differ there, so splitting creates a real branch. After each insertion all internal nodes except possibly the new leaf's parent have links. This holds initially and the algorithm supplies the only missing old link before adding a new branch.

Let $h_i$ and $b_i$ be the character depth and edge depth of the parent of leaf $i$ immediately after insertion. Explicit comparisons on the next suffix start at character depth at least $h_i-1$ and end at $h_{i+1}$, costing at most $h_{i+1}-h_i+O(1)$. For skipping, the parent of $u$ has edge depth $b_i-1$. Dropping one character from the labels of its nonroot ancestors, including itself, gives distinct nested linked ancestors, losing at most one to the root. Skipping thus starts at depth at least $b_i-2$ and ends no deeper than $b_{i+1}$. The cost is at most $b_{i+1}-b_i+O(1)$. Both sums telescope to $O(n)$. Links, node pointers and interval labels use $O(n)$ words.

## Algorithm | Pattern matching with a suffix tree | 查询所有出现位置 | 11, 18, 22

On an indexed text with constant-time transitions, report every occurrence of a nonempty terminator-free pattern $P$ in $O(|P|+\mathrm{occ})$ time, where occ is the number of matches.

```
walk from root following P, comparing edge labels
if a comparison or transition fails: return empty
if P ends inside an edge: x = its lower endpoint
else: x = the node reached
report all leaf labels under x
```

`acacag$` 中查 `aca` 返回 1、3。单次查询若计入线性建树，与 KMP 同阶，常数和空间开销可能更大。固定长文档的大量短查询才适合重复使用索引。固定字母表下索引占 $O(n)$ 空间，报告时深度优先遍历另需至多 $O(1+\mathrm{occ})$ 的栈空间。

### Proof

An occurrence at $i$ is equivalent to the suffix at $i$ having prefix $P$. Exactly the leaves below the matched locus have that prefix, even if the locus lies inside an edge. Matching consumes at most $|P|$ characters. If there are $r$ leaves below the locus, there are at most $r-1$ internal nodes because each branches at least twice. Enumeration takes $O(r)$ time and an ordinary traversal stack takes $O(r)$ words in the worst case, excluding output.

## Algorithm | Longest repeated substring | 最长重复子串 | 11, 19

A longest substring occurring at least twice, allowing overlap, is the path-label of an internal node of maximum string depth. Return the empty string if there is no nonempty repeat.

```
build the suffix tree with a fresh terminator
depth[root] = 0, best = root
for each edge (u,v) in DFS order:
    depth[v] = depth[u] + length(u,v)
    if v is internal and depth[v] > depth[best]: best = v
if best = root: return empty string
i = index of any leaf below best
return S[i .. i+depth[best]-1]
```

`acacag$` 的答案为 `aca`，出现位置 1、3，允许共用第 3 个字符。若题目要求不重叠，还需比较最左和最右起点之差与候选长度。固定字母表、线性建树时，总时间和空间均为 $O(n)$。

### Proof

Every internal node has at least two descendant leaves, so its label repeats. Every repeat is a common prefix of two different suffixes, hence ends at or above their lowest common ancestor. That ancestor's label is at least as long. A traversal uses $O(n)$ time and up to $O(n)$ stack space. With linear construction the total time is optimal for explicit input: on an all-equal string, changing an unread character can change the longest repeat, forcing a linear number of inspections in the worst case.

## Algorithm | Longest common substring | 多串最长公共连续子串 | 20

For a fixed number of strings with total length $N$, build a generalized suffix tree. The deepest node containing a descendant suffix from every string spells a longest common substring.

```
build a generalized tree with distinct terminators
compute string depths by summing edge lengths from root
best = root
mark each leaf with its source bit
for each internal node v in postorder:
    mask[v] = bitwise OR of child masks
    if mask[v] covers all sources and depth[v] > depth[best]:
        best = v
return the path-label of best
```

连续子串可以直接作为某条后缀的开头。例如 `acgat` 和 `cgt` 的最长公共子串为 `cg`。若允许跳过字符，那是 longest common subsequence，问题已经改变。至少两个字符串、串数和字母表固定且线性建树时，总时间和空间均为 $O(N)$。

### Proof

A node containing every source represents a prefix of at least one suffix per source, so its label occurs in every string. Conversely a common substring is a common prefix of these selected suffixes. Their lowest common ancestor has all source colors and a label at least as long. Distinct terminators cannot appear in a shared label. A fixed-size mask costs constant work per edge, yielding $O(N)$ time and space with linear construction. If the number of strings grows, mask storage and combination must be charged separately.

## Method | Longest common extension and LCA | 给定起点的最长公共延伸 | 21

$\mathrm{LCE}(i,j)$ is the length of the longest common prefix of $S[i..]$ and $T[j..]$. In the generalized suffix tree it equals the string depth of the lowest common ancestor (LCA) of the corresponding leaves. Return an offset and length for constant-time substring access.

```
build the tree and a map from offsets to leaves
preprocess LCA queries
u = LCA(leafS[i], leafT[j])
return depthInCharacters[u]
```

起点固定后，只看两条路径从根起能一起走多远。预处理后查询可达 $O(1)$。若真正输出所有字符，还需计入答案长度。

### Proof

Both suffix paths share exactly the edges down to their LCA, since different outgoing edges begin with different letters. The sum of shared label lengths is their longest common prefix.

A concrete LCA implementation records the Euler walk of the tree and the first visit of each node. Between two first visits the walk reaches their LCA and cannot move above it before visiting the second node. Hence the minimum edge depth in this interval identifies the LCA. Store minima of all power-of-two intervals by combining adjacent halves. Two overlapping intervals of the largest power of two fitting the query cover it, and taking their minimum gives the answer. With precomputed integer logarithms this costs $O(N\log N)$ preprocessing time and space and $O(1)$ per query. Use character depth only for the final length.

## Optional · Definition | Suffix array and inverse rank | 后缀数组与逆排名 | 24–25

For text $T[1..n]$, $\mathrm{SA}[i]=j$ means suffix $T[j..n]$ is the $i$-th suffix in lexicographic order. Its inverse satisfies $\mathrm{SA}^{-1}[j]=i$. The array takes $O(n)$ words.

课件例 `acaaccg$`，终止符最小。排序后的起点依次为 `8 3 1 4 2 5 6 7`。因此第 3 小的后缀从 1 开始，而起点 3 的后缀排第 2。可以按出边首字母顺序深度优先遍历后缀树，依次记录叶编号。

### Proof

All suffixes below an edge share that edge's first letter after the common path. This letter orders the entire subtree relative to each sibling. Recursively visiting children in that order therefore lists suffixes in lexicographic order. Each suffix has exactly one leaf, so the resulting list is a permutation. With fixed alphabet, ordered traversal and inverse rank assignment each take $O(n)$ time and space.

## Optional · Algorithm | Binary search on a suffix array | 二分确定匹配区间 | 26–28

Compare each suffix with $P$ only up to $m=|P|$ characters. Return zero when $P$ is a prefix of the suffix. Find the first rank with comparison $\ge0$ and the first rank with comparison $>0$.

```
bound(strict):
    L = 1, R = n+1
    while L < R:
        M = floor((L+R)/2)
        c = comparePrefix(T[SA[M]..], P)
        if c > 0 or (c = 0 and not strict):
            R = M
        else: L = M+1
    return L
report SA[bound(false) .. bound(true)-1]
```

在 `acaaccg$` 中找 `ac`，排名区间为 $[3,5)$，返回起点 1、4。二分找的是排序后的区间边界，输出位置并不保证按原文升序。若两端相同则无匹配。总查询时间 $O(m\log n+\mathrm{occ})$，以索引逐字比较且逐个输出时，额外空间 $O(1)$。

### Proof

Lexicographic sorting places all suffixes with the same first $m$ letters together. The comparison signs therefore consist of a negative block, a zero block and a positive block, with possible empty blocks. Each binary search preserves the first satisfying rank in its closed candidate interval and halves the interval until one rank remains. Two searches use $O(m\log n)$ time, reporting adds $O(\mathrm{occ})$, and auxiliary space is $O(1)$ without copying substrings.

## Optional · Method | Compressed suffix array and Psi | 压缩后缀数组与秩转移 | 29

Let $\Psi[i]=\mathrm{SA}^{-1}[\mathrm{SA}[i]+1]$ if $\mathrm{SA}[i]<n$, and use $\mathrm{SA}^{-1}[1]$ when $\mathrm{SA}[i]=n$. The terminal suffix is first when the terminator is smallest.

给出一个后缀的**排名**，去掉第一个字符后，新后缀排第几？`acaaccg$` 的 $\Psi$ 为 `3 4 5 6 2 7 8 1`。例如排名 2 的起点是 3，向后移到起点 4，查逆排名得到 4。终止符单独成串时循环回整个文本。课件的 $O(n)$ **bits** 指常数字母表下的压缩结构，直接存整型数组仍需 $O(n\log n)$ 位。

### Proof

For suffixes sharing a first symbol, deleting that common symbol preserves their relative lexicographic order. Thus Psi is increasing on each first-symbol block. A block can be represented by an $n$-bit vector marking its image ranks, with the $j$-th set position giving the $j$-th image. There are constantly many blocks for a fixed alphabet, so these vectors and block boundaries use $O(n)$ bits. Starting at the terminal suffix and following Psi visits suffixes in cyclic text order, allowing their starting positions to be recovered. This space argument alone does not promise constant-time access to an arbitrary SA entry.
