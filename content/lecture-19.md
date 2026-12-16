# 字符串匹配与比对 | String Matching and Alignment

## Definition | Exact matching, shift, prefix and suffix | 精确匹配、位移、前缀与后缀 | 3–6

Given a text $T[1..n]$ and a nonempty pattern $P[1..m]$ over the same alphabet, report every shift $s$ such that $0\le s\le n-m$ and $T[s+1..s+m]=P[1..m]$. A string $w$ is a prefix of $x$ if $x=wy$ for some string $y$, and a suffix if $x=yw$. It is proper if $w\ne x$.

课件从 1 开始编号。位移是模式左边跳过的字符数，起点要再加 1。在 `bacabcabca` 中，`cabc` 的位移为 2 和 5。允许重叠。空串既是前缀又是后缀。文档检索通常要求精确匹配，比较有插入或缺失的序列则需要比对。

## Algorithm | Brute-force string matching | 逐位试探 | 7–8

Compare the pattern from left to right at each valid shift. Stop the current comparison at the first mismatch.

```
for s = 0 .. n-m:
    j = 1
    while j ≤ m and P[j] = T[s+j]:
        j = j + 1
    if j > m: report s
```

在 `cacab` 找 `cab` 时，先匹配 `ca`，第三个字符失败，再从第二个位置试，最终在第三个位置找到。慢在先前匹配过的部分会被反复检查。对于 $1\le m\le n$，最坏时间 $\Theta((n-m+1)m)$，逐个报告时额外空间 $O(1)$。

### Proof

The loop tries every possible start exactly once. At shift $s$, the first $j-1$ characters agree at the top of each iteration. A mismatch rules out that shift, while $j=m+1$ certifies an occurrence. For $1\le m\le n$ the worst case is $\Theta((n-m+1)m)$ comparisons, attained by two strings consisting only of the same letter. Auxiliary space is $O(1)$ when results are streamed.

## Definition | KMP border and next function | 最长真前后缀与安全位移 | 9–17

For $1\le q\le m$, $\mathrm{next}[q]$ is the largest $k$ with $0\le k<q$ such that $P[1..k]$ is a suffix of $P[1..q]$. After matching $q>0$ characters, the smallest positive shift consistent with those characters is $q-\mathrm{next}[q]$.

想让新模式最靠左，就应保留最长的重合部分。`ababab` 的最长真前后缀是 `abab`，所以保留 4 位，向右移 2 位。对 `ababababca`，从左到右的 next 表是 `0 0 1 2 3 4 5 6 0 1`。第 9 位 `c` 破坏了所有非空重合。

**Correction · p.17** 完整匹配后设 $q=\mathrm{next}[m]$。这是保留长度，实际位移为 $m-\mathrm{next}[m]$。例如 `aaa` 匹配后仅右移 1 格。

### Proof

Assume $T[s+1..s+q]=P[1..q]$. For a shift increment $d$ with $1\le d\le q$, the overlap has length $q-d$. A new match is consistent with this block exactly when $P[1..q-d]=P[d+1..q]$. Maximizing the overlap minimizes $d$. If that candidate subsequently fails, every shorter valid border is a border of the longest border, because that border is both a prefix and a suffix. Iterating next therefore considers all candidates in decreasing order.

## Algorithm | Knuth–Morris–Pratt search | KMP 扫描与摊还分析 | 12–19

KMP reports all occurrences, including overlapping ones, in $O(n+m)$ time and $O(m)$ extra space including preprocessing. Keep $q$ equal to the matched prefix length.

```
next = ComputeNext(P)
q = 0
for i = 1 .. n:
    while q > 0 and P[q+1] ≠ T[i]:
        q = next[q]
    if P[q+1] = T[i]: q = q + 1
    if q = m:
        report i-m
        q = next[m]
```

失配时只退模式，当前文本字符留着重试。p.12 的 `xyabcxabcxadcdqfeg` 对 `abcxabcde`，从第 3 位开始匹配 `abcxabc` 后遇到 `x`，保留 `abc`，用同一字符与模式第 4 位比较。p.19 的 `abababc` 已匹配 5 位时遇到 `k`，依次回退 $5\to3\to1\to0$。

### Proof

Before reading $T[i]$, $q$ is the length of the longest proper pattern prefix ending at $i-1$, initially zero. Any shorter possible prefix ending there is a border of the length-$q$ match. Its longest proper border is next[q], and repeating this step lists all shorter candidates because each is also a suffix of every longer candidate. The first successful extension is thus the longest possible match ending at $i$. A full match is reported exactly when its length is $m$. Resetting to its longest proper border restores the invariant without missing overlaps.

Each text character increases $q$ at most once. Each fallback decreases it by at least one, and it never becomes negative. Hence there are at most $n$ fallbacks. Constructing next uses the same argument on $m$ pattern characters, giving the stated bound.

## Algorithm | ComputeNext | 线性计算前缀表 | 20–23

The longest proper border of the prefix ending at $q$ is the longest extendible border of $P[1..q-1]$ followed by the new character, or the empty string if no extension exists.

```
next[1] = 0
k = 0
for q = 2 .. m:
    while k > 0 and P[k+1] ≠ P[q]:
        k = next[k]
    if P[k+1] = P[q]: k = k + 1
    next[q] = k
return next
```

直接对每个前缀枚举所有候选长度并逐字比较至多花 $O(m^3)$。改用已算好的表，等于用模式匹配自己。不能把整个前缀当成自己的真前后缀。构表时间 $O(m)$，表占 $O(m)$ 空间，另用常数个变量。

### Proof

Removing the last character of any positive-length proper border at position $q$ leaves a proper border at $q-1$, possibly empty. Conversely such a border of length $k$ extends exactly when $P[k+1]=P[q]$. Every shorter border is a border of the longest one, so trying the next chain in decreasing order finds the maximum. The base value for one character is zero, proving the recurrence by induction. There are at most $m-1$ increases of $k$ and therefore at most as many decreases. Time is $O(m)$, with $O(m)$ table space and $O(1)$ further variables.

## Definition | Edit distance and similarity score | 编辑距离与相似度 | 25–27

The edit distance is the minimum number of single-character insertions, deletions and substitutions transforming one string into the other. An alignment inserts gaps, preserving character order, to obtain equal lengths without a gap–gap column. Its score is the sum of $\delta(a,b)$ over aligned columns. Global alignment maximizes this sum over both complete strings.

`interestingly` 到 `bioinformatics` 的单位编辑距离为 11。课件后面的相似度规则为匹配 $+2$、错配或空位 $-1$。例如

```
A_CAATCC
AGCA_TGC
```

五次匹配，一次错配，一次插入和一次删除，总分 $5\times2-3=7$。求最少操作时改用匹配代价 0、其余代价 1 并取最小值。

### Proof

Reading the columns from left to right, a first-row gap inserts the second character, a second-row gap deletes the first, and two letters either agree or require substitution. Conversely, track original letters through an edit script. Surviving original letters retain order. Align these with their descendants, pair deleted originals with gaps, and pair surviving inserted letters with gaps in the original. Each differing surviving pair needed at least one substitution. This alignment therefore uses no more unit-cost edits than the script. The two minima agree.

## Algorithm | Needleman–Wunsch global alignment | 全局比对动态规划 | 28–30

Let $V(i,j)$ be the best global score for prefixes $S[1..i]$ and $T[1..j]$. With additive column scores and gap symbol “_”, use the following recurrence.

```
V[0,0] = 0
for i = 1 .. n: V[i,0] = V[i-1,0] + δ(S[i],_)
for j = 1 .. m: V[0,j] = V[0,j-1] + δ(_,T[j])
for i = 1 .. n:
    for j = 1 .. m:
        a = V[i-1,j-1] + δ(S[i],T[j])
        b = V[i-1,j] + δ(S[i],_)
        c = V[i,j-1] + δ(_,T[j])
        V[i,j] = max(a,b,c)
        save one maximizing direction
return V[n,m]
```

先从小到大填首列和首行，再填内部。每格看左上、上、左，对应一对字符、删除、插入。从右下沿最佳方向回到原点，逆序读出比对。课件 `ACAATCC` 与 `AGCATGC` 的 $V(3,4)=5$，$V(7,7)=7$。完整表用 $O(nm)$ 时间和空间，单求分数可滚动至 $O(\min(n,m))$ 空间。

### Proof

If one prefix is empty, every letter of the other must be aligned with a gap, giving the boundary sums. Otherwise the last column consumes either both final characters, just the first, or just the second. Removing it leaves an optimal alignment of the corresponding shorter prefixes, since replacing a suboptimal remainder would increase the total. Conversely each candidate is attainable by appending its last column. Induction on $i+j$ proves the recurrence. Each cell takes constant work and only the previous row and current row are needed for scoring. Traceback takes at most $n+m$ moves.

## Appendix 1 · Algorithm | Boyer–Moore matching | 逆向比较与两种位移规则 | 32–37

Boyer–Moore moves the pattern to the right but tests characters from right to left. If $P[j]$ mismatches $c=T[s+j]$, shift by the larger safe displacement from the bad-character and good-suffix rules.

- **Bad character**. Let last[c] be its rightmost pattern index, or zero if absent. Use $\max(1,j-\mathrm{last}[c])$. 找不到坏字符就移 $j$，若计算结果向左则至少右移一位。
- **Good suffix**. Reuse the rightmost earlier occurrence of the matched suffix. If none exists, retain its longest suffix that is also a pattern prefix. 没匹配任何尾部时这条规则只给 1。全匹配时保留最长真前后缀。

```
set every last[c] to 0
for i = 1 .. m: last[P[i]] = i
next = ComputeNext(P)
for d = 1 .. m:
    L[d] = 0
    while L[d] < m-d and P[m-L[d]] = P[m-d-L[d]]:
        L[d] += 1
for j = 1 .. m:
    good[j] = first d in 1..m with L[d] ≥ min(m-j,m-d)
s = 0
while s ≤ n-m:
    j = m
    while j > 0 and P[j] = T[s+j]: j -= 1
    if j = 0:
        report s
        s += m-next[m]
    else:
        s += max(1, j-last[T[s+j]], good[j])
```

`device` 在第 5 位遇到 `h` 要移 5 位，遇到 `d` 要移 4 位。`honeymoon` 已匹配 `on` 后遇到 `e`，坏字符给 3，好后缀给 6，取 6。大字母表较容易大步跳过。上述直接构表需 $O(m^2+|\Sigma|)$ 时间。基础版本最坏搜索 $O(nm)$，若反复首比即失配并跳 $m$ 格，比较次数可低至约 $n/m$。表空间 $O(m+|\Sigma|)$。

### Proof

A shift $d<j-\mathrm{last}[c]$ would align the mismatching text character with an index $j-d$ strictly after its last possible occurrence. A shift smaller than the first compatible good-suffix shift would disagree with at least one already matched character in the overlap. Thus each rule excludes every smaller shift, so their maximum is safe. After a full match any overlap must be a proper border. Each alignment tests at most $m$ letters and advances by at least one.

One direct preprocessing method computes, for each shift $d=1,\ldots,m$, the common suffix length of $P[1..m-d]$ and $P$ by scanning backwards. A shift is compatible at $j$ exactly when this length is at least $\min(m-j,m-d)$. Taking the first compatible shift for each $j$ costs $O(m^2)$ total time and $O(m)$ words, in addition to initializing last.

## Appendix 2 · Algorithm | Smith–Waterman local alignment | 局部比对与从零重启 | 38–45

Given additive scores with nonpositive gap scores, find substrings of $S,T$ whose global alignment has the highest score, allowing empty substrings. Define $V(i,j)$ as the best alignment of any two suffixes of $S[1..i],T[1..j]$. The answer is $\max_{i,j}V(i,j)$.

```
set first row and column to zero
best = 0, end = (0,0)
for i = 1 .. n:
    for j = 1 .. m:
        a = V[i-1,j-1] + δ(S[i],T[j])
        b = V[i-1,j] + δ(S[i],_)
        c = V[i,j-1] + δ(_,T[j])
        V[i,j] = max(0,a,b,c)
        save a maximizing direction if V[i,j] > 0
        if V[i,j] > best:
            best = V[i,j], end = (i,j)
trace back from end until zero
return best and reversed traceback
```

局部比对可以扔掉拖低分数的前缀。p.42 的两个前缀长 4 和 6，计入空串就有 $5\times7=35$ 对后缀。p.44 的 `ACAATCG` 与 `CTCATGC`，右下角是 5，全表最大为 6。例如 `CAATCG` 对 `C_AT_G`。完整表耗时和空间都是 $O(nm)$。求分可滚动两行，恢复方案可用线性空间分治。

### Proof

Every pair of substrings ends at some pair of positions. At fixed endpoints the empty alignment scores zero. A nonempty optimum ends in a character pair or a character and a gap. Its remainder must be optimal among suffix pairs at the corresponding predecessor, or replacing it improves the score. Conversely every extension in the recurrence is legal. The empty boundary is optimal when one string is empty because gaps cannot score positively. Taking the maximum over endpoints covers all substrings. Enumerating substring pairs and aligning each separately takes $O(n^3m^3)$ time. The table uses $O(nm)$ time and space, or $O(\min(n,m))$ score space.
