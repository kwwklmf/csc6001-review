# 贪心算法与哈夫曼编码 | Greedy Algorithms: Huffman Coding
## Definition | Fixed-length and variable-length codes | 定长码与变长码 | 3–9
A fixed-length binary code assigns distinct bit strings of the same length $\ell$ to all $k\ge2$ symbols. The minimum such length is $\lceil\log_2 k\rceil$ and $N$ symbols require $N\ell$ bits. A variable-length code may assign shorter codewords to more frequent symbols. Payload costs here exclude the codebook.

ASCII 使用 7 位，EBCDIC 使用 8 位。若字母表只有 A、B、C，定长码可用 00、01、10。第 8 页一百万个字符中，A 出现 999000 次，B、C 各 500 次。改用 A=0、B=10、C=11，只需 1001000 位，相比原来的 2000000 位节省 49.95%。

### Proof
There are $2^\ell$ binary strings of length $\ell$. Distinct codewords require $2^\ell\ge k$ and assigning any $k$ such strings suffices, giving the ceiling. Each occurrence contributes its own codeword length. The example therefore uses $999000+500\cdot2+500\cdot2=1001000$ bits. Dividing the saving of 999000 by 2000000 gives 0.4995.

## Definition | Prefix code and decoding | 前缀码与逐位解码 | 9–14
A string $x$ is a prefix of $y$ if $y=xw$ for some string $w$. A binary prefix code assigns distinct words such that no word is a prefix of another. Its tree has symbols at leaves, with a left edge labeled 0 and a right edge labeled 1.

第 10–11 页用 A=0、B=10、C=11。读到 0 可以立刻报 A；读到 1 需再等一位。下行的空格只用于核对，实际写入时不需分隔符。

```text
A A A B  B  C  C  C
0 0 0 10 10 11 11 11
B  C  B  A A C  C
10 11 10 0 0 11 11
```

第 13 页四个叶子对应 A=0、B=10、C=110、D=111。编码时串联每个字符的码字，解码时到叶子就回根。

```text
node ← root
for bit in stream
    node ← child(node,bit)
    if missing then reject
    if node is a leaf
        emit node.symbol
        node ← root
if node ≠ root then reject incomplete word
```

已知码树时，一段 $B$ 位的合法编码需 $\Theta(B)$ 解码时间，除输出外只需 $O(1)$ 工作空间。单字符字母表若允许空码字，需另存消息长度。

### Proof
A codeword ending at an internal ancestor of another symbol would be its prefix. Conversely distinct leaves cannot be ancestors of each other, so their root-to-leaf paths form a prefix code. In a valid stream the first leaf reached must be the first word's endpoint. A shorter valid word would have ended at an earlier leaf, and a longer one would have a leaf as an internal node. Removing this first word and repeating proves unique decoding. Each bit advances along exactly one edge.

## Result | Weighted external path length | 码树成本与满二叉树 | 12–14, 27–30
For positive symbol frequencies $f_\sigma$ and leaf depths $d_\sigma$, minimize $B(T)=\sum_\sigma f_\sigma d_\sigma$ among binary prefix trees. If the frequencies sum to one, $B(T)$ is average code length. An optimal tree with at least two symbols has exactly two children at every internal node.

深度就是码长。越常出现的字符每缩短一位，整个文件收益越大。这里的 full binary tree 只要求内部节点各有两个孩子，叶子不必等深。

### Proof open
The path to leaf $\sigma$ contains $d_\sigma$ bits and is emitted $f_\sigma$ times for frequency counts. Summation gives the cost. If an internal node had only one child, replace it by that child. Every leaf below it shortens by one bit and the other leaves are unchanged. The new tree remains a prefix tree and its cost decreases by a positive total frequency, contradicting optimality. Also, if $f_a>f_b$ yet $d_a>d_b$, swapping their labels saves $(f_a-f_b)(d_a-d_b)>0$. Such a pair cannot occur in an optimum.

## Algorithm | Huffman coding with a priority queue | 每次合并两个最小频数 | 15–26
Given $k\ge2$ symbols with positive frequencies, repeatedly joining the two lightest current trees under a new root of their combined weight produces a minimum-cost binary prefix tree. Ties may be broken arbitrarily.

```text
Q ← min-heap of one leaf per symbol
while size(Q) > 1
    a ← extract_min(Q)
    b ← extract_min(Q)
    z ← node(weight(a)+weight(b),a,b)
    insert(Q,z)
return extract_min(Q)
```

初始只有单字符树。合并后的子树也参与下一轮竞争，所以每次都要重新比较最小的两项。每轮净少一棵树，共 $k-1$ 轮。二叉堆建树时间 $O(k\log k)$，堆和 $2k-1$ 个树节点用 $O(k)$ 空间。若把所有码字显式抄出，还需计入码字总长度。

### Proof
A one-leaf tree is optimal for the reduced one-symbol problem with empty codeword. For larger alphabets, take an optimal tree. No internal node is unary, since bypassing it would shorten every descendant's code. A deepest leaf therefore has a sibling leaf. Put the two least frequent symbols in those two slots. Moving a lighter symbol from depth $d$ to a deepest depth $D$ in exchange for a heavier symbol changes cost by $(f_{\mathrm{light}}-f_{\mathrm{heavy}})(D-d)\le0$. Already correctly placed symbols may be left in place. Thus some optimum makes the chosen pair siblings.

Contract the pair to a leaf of weight $f_a+f_b$. This decreases cost by exactly $f_a+f_b$. A cheaper reduced tree could be expanded at that leaf to obtain a cheaper original tree, a contradiction. The greedy merge therefore leaves an optimal reduced problem. By induction all subsequent merges minimize its cost, and expansion gives an optimum for the original instance. The heap operations climb or descend at most logarithmically many levels per merge.

## Example | Huffman encoding of A–F | 六字符手算与两种验算 | 16–25
For frequencies $10,20,30,40,50,60$ of A through F, the slide tree uses 510 bits for 210 letters. A shortest fixed-length code requires 630 bits.

```text
A10 + B20  → X30
X30 + C30  → Y60
D40 + E50  → Z90
Y60 + F60  → W120
Z90 + W120 → V210

A 1000    D 00
B 1001    E 01
C 101     F 11
```

先按从根到叶的方向读码，再按各自频数乘深度。也可以直接加五个合并结果。两数应完全相同。左右子树相反或平手时顺序不同，码字可以不同。

### Proof
The path calculation gives $10\cdot4+20\cdot4+30\cdot3+40\cdot2+50\cdot2+60\cdot2=510$. Every merge increases the depth of each participating leaf by one, so its contribution to weighted depth is exactly the sum of the merged weights. Adding $30+60+90+120+210$ again gives 510. Two bits provide only four words, whereas three provide eight, so six symbols require three bits apiece in a fixed code, for $210\cdot3=630$ bits.

## Correction | Uniform frequencies | 等频时一定等长吗 | 25
For $k\ge2$ equally frequent symbols, optimal binary prefix coding has the same cost as shortest fixed-length coding **if and only if** $k$ is a power of two.

第 25 页提问假定所有等频情形都等价。三个等频符号即可反驳。码长 1、2、2 的总成本为 5，固定两位则需 6。这里比较的是码长成本，不要求每个二进制码字相同。

### Proof
For $k=2^h$ equal weights, Huffman pairs leaves of identical minimum weight until all are paired, since each new node weighs twice as much. The reduced problem again has equal weights and half as many nodes. Repeating yields every depth equal to $h$. To see that a better prefix tree is impossible, any binary tree satisfies $\sum_i2^{-d_i}\le1$ because a node's unit mass is split equally between its children at each branching. For integer $z$, $2^{-z}\ge1-z$. This is immediate for $z\ge0$, and for negative $z$ it follows by doubling $2^j\ge1+j$ successively from $j=0$. Apply it to $z=d_i-h$ and sum. We get $k\ge\sum_i2^{h-d_i}\ge k+kh-\sum_i d_i$, hence the average depth is at least $h$.

For $2^{h-1}<k<2^h$, start with a complete depth-$h$ tree. Replace $2^h-k$ disjoint sibling pairs by their parents as leaves. This gives exactly $k$ leaves and at least one codeword shorter than $h$, none longer. It strictly improves the fixed-length cost. Thus the optimal prefix cost is strictly smaller than the fixed-length cost.

## Lemma | Greedy choice: deepest siblings | 最小频数可放在最深兄弟位置 | 27–31
For any two chosen least frequent symbols $a,b$ among at least two positive-frequency symbols, some optimal binary prefix tree places $a,b$ as sibling leaves at maximum depth.

要证明的是存在一棵满足要求的最优树。先挑最深的两个兄弟位置，再交换标签。若选中的一个符号本来就在其中，就只换另一个。

### Proof open
Let $T$ be an optimum. A unary node could be removed to reduce the weighted depth of its descendants, so $T$ is full. Pick a leaf at maximum depth $D$. Its sibling cannot be internal because that would create a deeper leaf. If a selected symbol $a$ lies outside this pair, choose an unselected occupant $y$ of one of the two slots. We have $d_a\le D$ and $f_a\le f_y$. The old cost minus the swapped cost is $f_ad_a+f_yD-f_aD-f_yd_a=(f_y-f_a)(D-d_a)\ge0$. The tree stays optimal. Perform the same exchange for $b$ if needed, leaving $a$ in place. The resulting optimum has the required pair.

## Lemma | Optimal substructure by contraction | 缩并与还原的反证法 | 32–39
Replace two least frequent symbols $a,b$ by a new symbol $x$ of weight $f_x=f_a+f_b$. Expanding $x$ in any optimal reduced tree into the two children $a,b$ gives an optimal tree for the original alphabet.

设缩小后的树为 $T^*$，展开后为 $T$。其他字符路径不变，新增的成本恒为 $f_x$。若另一棵原问题的树更好，把它调整成这两个字符互为兄弟，再缩并即可与 $T^*$ 公平比较。

### Proof open
Expanding the leaf $x$ at depth $d$ replaces $f_xd$ by $(f_a+f_b)(d+1)$, so $B(T)=B(T^*)+f_x$. Suppose an optimum $U$ had $B(U)<B(T)$. Remove any unary nodes to reduce cost, so an optimum is full. A deepest leaf has a sibling leaf. Move $a,b$ to these slots, keeping any selected occupant already there. Each exchange with a heavier or equally weighted occupant at deepest depth $D$ changes the cost by $(f_{\mathrm{small}}-f_{\mathrm{occupant}})(D-d_{\mathrm{small}})\le0$. This preserves optimality and gives a sibling pair. Contract them to $x$ in $U$ to obtain $U^*$. Then $B(U^*)=B(U)-f_x<B(T)-f_x=B(T^*)$, contradicting reduced optimality.
